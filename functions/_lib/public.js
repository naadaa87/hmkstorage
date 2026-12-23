import { getSettings } from './db.js';
import * as u from './util.js';
const { Fail, json } = u;

export const TYPES = { partner: '스토리지 파트너십', vendor: '시공·공급', doc: '자료 요청', etc: '기타' };
export const SLA = { partner: 3, vendor: 3, doc: 2, etc: 2 };   // 홈페이지에 안내한 회신 기한(영업일)
const DETAIL = { cat: '공급·시공 분야', career: '주요 실적', ptype: '제휴 분야', scale: '규모·고객층', docs: '필요하신 자료' };
export const KINDS = { partner: '제휴 파트너', vendor: '시공·공급사', company: '기업·기관', person: '개인' };
const EVENTS = ['view', 'orange', 'tel', 'mail', 'form'];

const ip = req => req.headers.get('CF-Connecting-IP') || 'local';
const pubMember = m => m && ({ name: m.name, email: m.email, phone: m.phone, company: m.company, kind: m.kind, kindName: KINDS[m.kind], grade: m.grade, marketing: !!m.marketing_at, created_at: m.created_at });
const me = async ({ request, env }) => {
  const m = await u.sessionUser(request, env, 'member');
  if (!m) throw new Fail(401, 'LOGIN', '로그인이 필요합니다.');
  return m;
};

export async function createInquiry(env, st, d, extra) {
  const type = u.oneOf(d.type, Object.keys(TYPES), '문의 유형');
  const detail = {};
  for (const k in DETAIL) if (u.text(d[k])) detail[DETAIL[k]] = u.text(d[k], 300);
  const at = u.now();
  const route = st.routing[type];
  const who = route ? await env.DB.prepare(`SELECT id,email FROM admins WHERE id=? AND active=1`).bind(route).first() : null;
  const row = {
    created_at: at, type, name: u.need(d.name, '성함', 40), company: u.text(d.company, 80) || null, phone: u.phone(d.phone),
    email: d.email || extra.channel === 'web' ? u.email(d.email) : null, detail: JSON.stringify(detail),
    message: u.need(d.msg, '문의 내용', 4000), channel: extra.channel, source: u.text(extra.source, 60) || null,
    member_id: extra.member_id || null, assignee_id: who?.id || null, due_at: u.dueDate(at, SLA[type], st.holidays),
  };
  const r = await env.DB.prepare(`INSERT INTO inquiries (${Object.keys(row)}) VALUES (${Object.keys(row).map(() => '?')})`)
    .bind(...Object.values(row)).run();
  return { id: r.meta.last_row_id, row, detail, assigneeEmail: who?.email };
}

export const routes = {
  /* 방문 집계 + 화면에 필요한 공개 상태. 쿠키를 쓰지 않고, 방문자 값은 날마다 바뀌는 익명 해시입니다. */
  async 'POST hit'({ request, env, body }) {
    const st = await getSettings(env);
    const kind = EVENTS.includes(body.kind) ? body.kind : 'view';
    const ua = request.headers.get('User-Agent') || '';
    const day = u.kstDay();
    if (ua && !/bot|crawl|spider|slurp|preview|headless|lighthouse|facebookexternalhit|yeti/i.test(ua)) {
      const visitor = (await u.sha256(st.salt + day + ip(request) + ua)).slice(0, 24);
      const path = u.text(body.path, 120).replace(/[?#].*$/, '') || '/';
      await env.DB.prepare(`INSERT INTO events (day,kind,path,source,visitor)
        SELECT ?1,?2,?3,?4,?5 WHERE (SELECT count(*) FROM events WHERE visitor=?5)<300`)
        .bind(day, kind, path.startsWith('/') ? path : '/', u.text(body.source, 60) || '직접 방문', visitor).run();
    }
    if (kind !== 'view') return json({ ok: true });
    const m = await u.sessionUser(request, env, 'member');
    const br = await env.DB.prepare(`SELECT slug,status,stage,basis FROM branches WHERE updated_at IS NOT NULL AND slug IS NOT NULL`).all();
    return json({ ok: true, signup: st.signup_open, member: m ? { name: m.name } : null, notice: st.notice.on && st.notice.text ? st.notice : null, branches: br.results });
  },

  async 'POST inquiry'(c) {
    const { request, env, body } = c;
    if (body.website) return json({ ok: true });
    if (body.agree !== true) throw new Fail(400, 'AGREE', '개인정보 수집·이용에 동의해 주셔야 접수됩니다.');
    await u.limit(env, 'inq', ip(request), 8, 60);
    const st = await getSettings(env);
    const m = await u.sessionUser(request, env, 'member');
    const q = await createInquiry(env, st, body, { channel: 'web', source: body.source, member_id: m?.id });
    c.waitUntil(u.sendMail(env, [...(env.NOTIFY_EMAIL || '').split(',').map(x => x.trim()), q.assigneeEmail],
      `[HMK 스토리지] ${TYPES[q.row.type]} 문의 — ${q.row.name}`,
      [['성함', q.row.name], ['회사·소속', q.row.company || '-'], ['연락처', q.row.phone], ['이메일', q.row.email], ...Object.entries(q.detail), ['내용', q.row.message], ['회신 기한', u.kstDay(q.row.due_at)]],
      ['관리자에서 보기', new URL(request.url).origin + '/admin/#inquiries/' + q.id], q.row.email));
    return json({ ok: true, no: q.id });
  },

  async 'POST signup'({ request, env, body }) {
    const st = await getSettings(env);
    if (!st.signup_open) throw new Fail(403, 'CLOSED', '현재 회원가입을 받지 않습니다.');
    if (body.website) return json({ ok: true });
    if (body.terms !== true || body.privacy !== true || body.age !== true) throw new Fail(400, 'AGREE', '필수 동의 항목을 확인해 주세요.');
    await u.limit(env, 'signup', ip(request), 5, 60);
    const mail = u.email(body.email), at = u.now();
    const vals = [mail, u.need(body.name, '성함', 40), u.phone(body.phone), u.text(body.company, 80) || null,
      u.oneOf(body.kind, Object.keys(KINDS), '회원 유형'), await u.hashKey(body.key), body.marketing ? at : null, at, at, at];
    const r = await env.DB.prepare(`INSERT OR IGNORE INTO members (email,name,phone,company,kind,pw,marketing_at,agreed_at,created_at,last_login) VALUES (?,?,?,?,?,?,?,?,?,?)`).bind(...vals).run();
    if (!r.meta.changes) throw new Fail(409, 'EXISTS', '이미 가입된 이메일입니다. 로그인하거나 비밀번호 재설정을 이용해 주세요.');
    return json({ ok: true }, 200, await u.startSession(env, 'member', r.meta.last_row_id));
  },

  async 'POST login'({ request, env, body }) {
    const mail = u.email(body.email);
    await u.limit(env, 'login', ip(request), 20, 15);
    await u.limit(env, 'login', mail, 10, 15);
    const m = await env.DB.prepare(`SELECT * FROM members WHERE email=?`).bind(mail).first();
    if (!await u.verifyKey(body.key, m?.pw) || !m) throw new Fail(401, 'INVALID', '이메일 또는 비밀번호가 맞지 않습니다.');
    if (m.status !== 'active') throw new Fail(403, 'BLOCKED', '이용이 중지된 계정입니다. 대표전화 1555-5335로 문의해 주세요.');
    await env.DB.prepare(`UPDATE members SET last_login=? WHERE id=?`).bind(u.now(), m.id).run();
    return json({ ok: true }, 200, await u.startSession(env, 'member', m.id));
  },
  async 'POST logout'({ request, env }) { return json({ ok: true }, 200, await u.endSession(request, env, 'member')); },

  async 'GET me'(c) {
    const m = await me(c), { env } = c;
    const inq = await env.DB.prepare(`SELECT id,created_at,type,message,status,reply FROM inquiries WHERE member_id=? ORDER BY id DESC LIMIT 50`).bind(m.id).all();
    const mat = await env.DB.prepare(`SELECT id,title,summary,level,file_name,file_size,url,parts FROM materials WHERE published=1 ORDER BY id DESC`).all();
    return json({
      ok: true, member: pubMember(m),
      inquiries: inq.results.map(r => ({ ...r, typeName: TYPES[r.type] })),
      materials: mat.results.map(({ url, parts, ...r }) => ({ ...r, link: !!url, locked: r.level === 'partner' && m.grade !== 'partner' })),
    });
  },
  async 'POST me/update'(c) {
    const m = await me(c), b = c.body;
    await c.env.DB.prepare(`UPDATE members SET name=?,phone=?,company=?,marketing_at=? WHERE id=?`)
      .bind(u.need(b.name, '성함', 40), u.phone(b.phone), u.text(b.company, 80) || null, b.marketing ? m.marketing_at || u.now() : null, m.id).run();
    return json({ ok: true });
  },
  async 'POST me/password'(c) {
    const m = await me(c);
    await u.limit(c.env, 'pw', m.email, 10, 15);
    if (!await u.verifyKey(c.body.old, m.pw)) throw new Fail(400, 'INVALID', '현재 비밀번호가 맞지 않습니다.');
    await c.env.DB.prepare(`UPDATE members SET pw=? WHERE id=?`).bind(await u.hashKey(c.body.key), m.id).run();
    await u.dropSessions(c.env, 'member', m.id);
    return json({ ok: true }, 200, await u.startSession(c.env, 'member', m.id));
  },
  async 'POST me/leave'(c) {
    const m = await me(c);
    await u.limit(c.env, 'pw', m.email, 10, 15);
    if (!await u.verifyKey(c.body.key, m.pw)) throw new Fail(400, 'INVALID', '비밀번호가 맞지 않습니다.');
    await removeMember(c.env, m.id);
    return json({ ok: true }, 200, await u.endSession(c.request, c.env, 'member'));
  },
  async 'POST me/material'(c) {
    const m = await me(c), { env, body } = c;
    const f = await env.DB.prepare(`SELECT * FROM materials WHERE id=? AND published=1`).bind(Number(body.id) || 0).first();
    if (!f) throw new Fail(404, 'NONE', '자료를 찾을 수 없습니다.');
    if (f.level === 'partner' && m.grade !== 'partner') throw new Fail(403, 'GRADE', '파트너 회원에게 공개된 자료입니다.');
    const n = Number(body.part) || 0;
    if (n === 0) await env.DB.prepare(`INSERT INTO downloads (material_id,member_id,at) VALUES (?,?,?)`).bind(f.id, m.id, u.now()).run();
    return readPart(env, f, n);
  },

  async 'POST forgot'(c) {
    const { request, env, body } = c, mail = u.email(body.email);
    await u.limit(env, 'forgot', ip(request), 5, 60);
    await u.limit(env, 'forgot', mail, 3, 60);
    if (!env.RESEND_API_KEY || !env.NOTIFY_FROM) return json({ ok: true, mail: false });
    const m = await env.DB.prepare(`SELECT id FROM members WHERE email=? AND status='active'`).bind(mail).first();
    if (m) {
      const url = await u.resetLink(env, new URL(request.url).origin, 'member', m.id, 1);
      c.waitUntil(u.sendMail(env, [mail], '[HMK 스토리지] 비밀번호 재설정 안내', [['안내', '아래 버튼을 눌러 새 비밀번호를 정해 주세요. 링크는 1시간 동안 유효합니다.\n요청하지 않으셨다면 이 메일을 무시하셔도 됩니다.']], ['비밀번호 재설정', url]));
    }
    return json({ ok: true, mail: true });
  },
  async 'POST reset/check'({ env, body }) { const r = await findReset(env, body.token); return json({ ok: true, email: r.email, realm: r.realm }); },
  async 'POST reset'({ env, body }) {
    const r = await findReset(env, body.token);
    await env.DB.prepare(`UPDATE ${r.realm}s SET pw=? WHERE id=?`).bind(await u.hashKey(body.key), r.user_id).run();
    await u.dropSessions(env, r.realm, r.user_id);
    return json({ ok: true, realm: r.realm });
  },
};

async function findReset(env, token) {
  const r = await env.DB.prepare(`SELECT realm,user_id FROM resets WHERE token=? AND expires>?`).bind(await u.sha256(String(token || '')), Date.now()).first();
  const a = r && await env.DB.prepare(`SELECT email FROM ${r.realm === 'admin' ? 'admins' : 'members'} WHERE id=?`).bind(r.user_id).first();
  if (!a) throw new Fail(400, 'EXPIRED', '링크가 만료되었거나 이미 사용되었습니다. 재설정을 다시 요청해 주세요.');
  return { ...r, email: a.email };
}
export const removeMember = (env, id) => env.DB.batch([
  env.DB.prepare(`UPDATE inquiries SET member_id=NULL WHERE member_id=?`).bind(id),
  env.DB.prepare(`UPDATE downloads SET member_id=NULL WHERE member_id=?`).bind(id),
  env.DB.prepare(`DELETE FROM sessions WHERE realm='member' AND user_id=?`).bind(id),
  env.DB.prepare(`DELETE FROM resets WHERE realm='member' AND user_id=?`).bind(id),
  env.DB.prepare(`DELETE FROM members WHERE id=?`).bind(id),
]);
export async function readPart(env, f, n) {
  if (f.url) return json({ ok: true, url: f.url });
  const p = await env.DB.prepare(`SELECT data FROM material_parts WHERE material_id=? AND n=?`).bind(f.id, n).first();
  if (!p) throw new Fail(404, 'NONE', '파일을 찾을 수 없습니다.');
  return json({ ok: true, name: f.file_name, type: f.file_type, parts: f.parts, data: p.data });
}
