import { getSettings, setSetting } from './db.js';
import * as u from './util.js';
import { TYPES, KINDS, createInquiry, removeMember, readPart } from './public.js';
const { Fail, json } = u;

export const ROLES = { viewer: 1, manager: 2, super: 3 };
const STATUS = { new: '신규', contact: '연락 중', meeting: '미팅', hold: '보류', won: '성사', closed: '종결' };
const DONE = ['won', 'closed'];
const TARGETS = ['visitors', 'inquiries', 'signups', 'orange', 'network', 'won', 'sla', 'occupancy', 'revenue'];
const M = col => `substr(datetime(${col},'+9 hours'),1,7)`;

const audit = (c, action, target) => c.env.DB.prepare(`INSERT INTO audits (at,admin_id,admin_name,action,target) VALUES (?,?,?,?,?)`)
  .bind(u.now(), c.admin?.id || null, c.admin?.name || '-', action, target == null ? null : String(target).slice(0, 200)).run();
const log = (c, id, kind, body) => c.env.DB.prepare(`INSERT INTO inquiry_logs (inquiry_id,at,admin_name,kind,body) VALUES (?,?,?,?,?)`)
  .bind(id, u.now(), c.admin.name, kind, body).run();
const one = async (c, table, id) => {
  const r = await c.env.DB.prepare(`SELECT * FROM ${table} WHERE id=?`).bind(Number(id) || 0).first();
  if (!r) throw new Fail(404, 'NONE', '항목을 찾을 수 없습니다. 이미 삭제되었을 수 있습니다.');
  return r;
};

/* 열람 권한에는 개인정보를 가려서 보냅니다. */
const mask = (c, r) => {
  if (c.admin.role !== 'viewer') return r;
  const o = { ...r };
  if (o.name) o.name = o.name[0] + '**';
  if (o.phone) o.phone = o.phone.replace(/\d(?=(?:\D*\d){0,3}$)/g, '*');
  if (o.email) o.email = o.email.replace(/^(.).*@/, '$1***@');
  if ('message' in o) o.message = '열람 권한에서는 문의 내용을 볼 수 없습니다.';
  for (const k of ['reply', 'memo']) if (o[k]) o[k] = '비공개';
  if ('detail' in o) o.detail = '{}';
  return o;
};

const adminLogin = async (c, a) => {
  await c.env.DB.prepare(`UPDATE admins SET last_login=? WHERE id=?`).bind(u.now(), a.id).run();
  return json({ ok: true }, 200, await u.startSession(c.env, 'admin', a.id));
};
const superCount = async env => (await env.DB.prepare(`SELECT count(*) n FROM admins WHERE role='super' AND active=1`).first()).n;

/* [필요 권한, 처리 함수] — 0은 로그인 전에도 호출할 수 있습니다. */
export const routes = {
  'GET state': [0, async c => {
    const n = (await c.env.DB.prepare(`SELECT count(*) n FROM admins`).first()).n;
    const a = await u.sessionUser(c.request, c.env, 'admin');
    const ops = a ? (await c.env.DB.prepare(`SELECT id,name,dept FROM admins WHERE active=1 ORDER BY name`).all()).results : [];
    return json({
      ok: true, needSetup: n === 0, keyReady: (c.env.SETUP_KEY || '').length >= 12, mailReady: !!(c.env.RESEND_API_KEY && c.env.NOTIFY_FROM),
      me: a && { id: a.id, name: a.name, email: a.email, role: a.role }, admins: ops,
    });
  }],
  'POST setup': [0, async c => {
    await u.limit(c.env, 'setup', c.request.headers.get('CF-Connecting-IP') || 'local', 8, 60);
    const key = c.env.SETUP_KEY || '';
    if (key.length < 12) throw new Fail(500, 'NO_KEY', 'Cloudflare에 SETUP_KEY(12자 이상)를 먼저 등록해 주세요.');
    if (!u.same(await u.sha256(String(c.body.setup || '')), await u.sha256(key))) throw new Fail(401, 'KEY', '설정 키가 맞지 않습니다.');
    const mail = u.email(c.body.email), pw = await u.hashKey(c.body.key);
    const n = (await c.env.DB.prepare(`SELECT count(*) n FROM admins`).first()).n;
    if (n === 0) {
      const r = await c.env.DB.prepare(`INSERT INTO admins (email,name,dept,role,pw,created_at) VALUES (?,?,?,'super',?,?)`)
        .bind(mail, u.need(c.body.name, '이름', 40), u.text(c.body.dept, 60) || null, pw, u.now()).run();
      c.admin = { id: r.meta.last_row_id, name: u.text(c.body.name, 40) };
      await audit(c, '최초 관리자 생성', mail);
      return adminLogin(c, c.admin);
    }
    const a = await c.env.DB.prepare(`SELECT * FROM admins WHERE email=? AND role='super' AND active=1`).bind(mail).first();
    if (!a) throw new Fail(404, 'NONE', '등록된 총괄 관리자 이메일이 아닙니다.');
    await c.env.DB.prepare(`UPDATE admins SET pw=? WHERE id=?`).bind(pw, a.id).run();
    await u.dropSessions(c.env, 'admin', a.id);
    c.admin = a; await audit(c, '설정 키로 비밀번호 복구', mail);
    return adminLogin(c, a);
  }],
  'POST login': [0, async c => {
    const mail = u.email(c.body.email);
    await u.limit(c.env, 'alogin', c.request.headers.get('CF-Connecting-IP') || 'local', 20, 15);
    await u.limit(c.env, 'alogin', mail, 10, 15);
    const a = await c.env.DB.prepare(`SELECT * FROM admins WHERE email=? AND active=1`).bind(mail).first();
    if (!await u.verifyKey(c.body.key, a?.pw) || !a) throw new Fail(401, 'INVALID', '이메일 또는 비밀번호가 맞지 않습니다.');
    c.admin = a; await audit(c, '로그인');
    return adminLogin(c, a);
  }],
  'POST logout': [0, async c => json({ ok: true }, 200, await u.endSession(c.request, c.env, 'admin'))],
  'POST password': [1, async c => {
    await u.limit(c.env, 'apw', c.admin.email, 10, 15);
    if (!await u.verifyKey(c.body.old, c.admin.pw)) throw new Fail(400, 'INVALID', '현재 비밀번호가 맞지 않습니다.');
    await c.env.DB.prepare(`UPDATE admins SET pw=? WHERE id=?`).bind(await u.hashKey(c.body.key), c.admin.id).run();
    await u.dropSessions(c.env, 'admin', c.admin.id);
    return json({ ok: true }, 200, await u.startSession(c.env, 'admin', c.admin.id));
  }],

  /* ── KPI ── */
  'GET dashboard': [1, async c => {
    const m = u.month(c.query.get('month') || u.kstMonth()), from = u.addMonths(m, -5), now = u.now(), DB = c.env.DB;
    const q = (sql, ...b) => DB.prepare(sql).bind(...b);
    const st = await getSettings(c.env);
    const r = await DB.batch([
      q(`SELECT substr(day,1,7) m, count(DISTINCT visitor) visitors, count(DISTINCT CASE WHEN path='/contact/' AND kind='view' THEN visitor END) contact,
           sum(kind='view') views, sum(kind='orange') orange, sum(kind='tel') tel, sum(kind='view' AND path='/network/') network
         FROM events WHERE day BETWEEN ? AND ? GROUP BY 1`, from + '-01', m + '-31'),
      q(`SELECT ${M('created_at')} m, count(*) inquiries, sum(channel='web') web, sum(status='won') won, sum(status IN ('meeting','won')) meeting,
           sum(first_response_at IS NOT NULL OR due_at<?1) judged, sum(first_response_at IS NOT NULL AND first_response_at<=due_at) ontime,
           avg((julianday(first_response_at)-julianday(created_at))*24) hours
         FROM inquiries WHERE ${M('created_at')} BETWEEN ?2 AND ?3 GROUP BY 1`, now, from, m),
      q(`SELECT ${M('created_at')} m, count(*) signups FROM members WHERE ${M('created_at')} BETWEEN ? AND ? GROUP BY 1`, from, m),
      q(`SELECT day d, count(DISTINCT visitor) n FROM events WHERE substr(day,1,7)=? GROUP BY 1`, m),
      q(`SELECT source k, count(DISTINCT visitor) n FROM events WHERE substr(day,1,7)=? AND kind='view' GROUP BY 1 ORDER BY 2 DESC LIMIT 8`, m),
      q(`SELECT path k, count(*) n FROM events WHERE substr(day,1,7)=? AND kind='view' GROUP BY 1 ORDER BY 2 DESC LIMIT 8`, m),
      q(`SELECT type k, count(*) n FROM inquiries WHERE ${M('created_at')}=? GROUP BY 1`, m),
      q(`SELECT coalesce(a.name,'미배정') k, count(*) n, sum(i.status IN ('won','closed')) done, sum(i.status='new' AND i.due_at<?1) late
         FROM inquiries i LEFT JOIN admins a ON a.id=i.assignee_id WHERE ${M('i.created_at')}=?2 GROUP BY 1 ORDER BY 2 DESC`, now, m),
      q(`SELECT sum(status='new') fresh, sum(status='new' AND due_at<?1) late, sum(status='new' AND due_at>=?1 AND substr(datetime(due_at,'+9 hours'),1,10)=?2) today,
           sum(assignee_id IS NULL AND status NOT IN ('won','closed')) free FROM inquiries`, now, u.kstDay()),
      q(`SELECT metric, value FROM targets WHERE month=?`, m),
      q(`SELECT month m, sum(units) units, sum(used) used, sum(revenue) revenue, sum(started) started, sum(ended) ended, sum(alarms) alarms FROM branch_months WHERE month BETWEEN ? AND ? GROUP BY 1`, from, m),
      q(`SELECT (SELECT count(*) FROM members) members, (SELECT count(*) FROM members WHERE grade='partner') partners,
           (SELECT count(*) FROM downloads WHERE ${M('at')}=?) downloads, (SELECT count(*) FROM materials) materials, (SELECT count(*) FROM targets) targets`, m),
      q(`DELETE FROM events WHERE day<?`, u.addMonths(u.kstMonth(), -14) + '-01'),
    ]);
    const [ev, inq, sign, daily, sources, pages, types, staff, todo, targets, ops, sum] = r.map(x => x.results);
    const months = [...Array(6)].map((_, i) => u.addMonths(from, i)).map(k => {
      const f = a => a.find(x => x.m === k) || {}, e = f(ev), i = f(inq), o = f(ops);
      return {
        m: k, visitors: e.visitors || 0, views: e.views || 0, contact: e.contact || 0, orange: e.orange || 0, tel: e.tel || 0, network: e.network || 0,
        inquiries: i.inquiries || 0, web: i.web || 0, meeting: i.meeting || 0, won: i.won || 0, sla: i.judged ? i.ontime / i.judged * 100 : null, hours: i.hours ?? null,
        signups: f(sign).signups || 0, occupancy: o.units ? o.used / o.units * 100 : null, revenue: o.units == null ? null : o.revenue,
        units: o.units ?? null, used: o.used ?? null, started: o.started ?? null, ended: o.ended ?? null, alarms: o.alarms ?? null,
      };
    });
    return json({
      ok: true, month: m, months, daily, sources, pages, types: types.map(t => ({ k: TYPES[t.k], n: t.n })), staff, todo: todo[0], sum: sum[0],
      targets: Object.fromEntries(targets.map(t => [t.metric, t.value])), setup: { signup: st.signup_open, routing: Object.keys(st.routing).length > 0 },
    });
  }],
  'POST targets': [2, async c => {
    const m = u.month(c.body.month), v = c.body.values || {}, ops = [];
    for (const k of TARGETS) {
      if (v[k] === '' || v[k] == null) ops.push(c.env.DB.prepare(`DELETE FROM targets WHERE month=? AND metric=?`).bind(m, k));
      else {
        const n = Number(v[k]);
        if (!(n >= 0) || (['sla', 'occupancy'].includes(k) && n > 100)) throw new Fail(400, 'NUMBER', '목표 숫자를 확인해 주세요. 비율은 0~100입니다.');
        ops.push(c.env.DB.prepare(`INSERT INTO targets VALUES (?1,?2,?3) ON CONFLICT(month,metric) DO UPDATE SET value=?3`).bind(m, k, n));
      }
    }
    await c.env.DB.batch(ops); await audit(c, 'KPI 목표 저장', m);
    return json({ ok: true });
  }],

  /* ── 문의 ── */
  'GET inquiries': [1, async c => {
    const { results } = await c.env.DB.prepare(`SELECT i.*, a.name assignee FROM inquiries i LEFT JOIN admins a ON a.id=i.assignee_id ORDER BY i.id DESC LIMIT 3000`).all();
    return json({ ok: true, rows: results.map(r => mask(c, r)), total: (await c.env.DB.prepare(`SELECT count(*) n FROM inquiries`).first()).n });
  }],
  'GET inquiry': [1, async c => {
    const r = await one(c, 'inquiries', c.query.get('id'));
    const logs = c.admin.role === 'viewer' ? [] : (await c.env.DB.prepare(`SELECT * FROM inquiry_logs WHERE inquiry_id=? ORDER BY id DESC`).bind(r.id).all()).results;
    return json({ ok: true, row: mask(c, r), logs });
  }],
  'POST inquiry/create': [2, async c => {
    const channel = u.oneOf(c.body.channel, ['phone', 'visit', 'mail', 'intro'], '접수 경로');
    const q = await createInquiry(c.env, await getSettings(c.env), c.body, { channel });
    await log(c, q.id, 'system', '직접 등록');
    return json({ ok: true, id: q.id });
  }],
  'POST inquiry/update': [2, async c => {
    const b = c.body, r = await one(c, 'inquiries', b.id), at = u.now(), notes = [];
    const status = u.oneOf(b.status ?? r.status, Object.keys(STATUS), '진행 상태');
    let who = r.assignee_id;
    if (b.assignee_id !== undefined) {
      who = Number(b.assignee_id) || null;
      if (who !== r.assignee_id) {
        const a = who && await one(c, 'admins', who);
        notes.push(['assign', '담당자: ' + (a ? a.name : '미배정')]);
      }
    }
    if (status !== r.status) notes.push(['status', `${STATUS[r.status]} → ${STATUS[status]}`]);
    const reply = b.reply === undefined ? r.reply : u.text(b.reply, 4000) || null;
    if (reply !== r.reply) notes.push(['reply', reply ? '회원에게 보이는 답변 저장' : '답변 삭제']);
    const responded = r.first_response_at || (status !== 'new' || (reply && reply !== r.reply) ? at : null);
    await c.env.DB.prepare(`UPDATE inquiries SET status=?,assignee_id=?,reply=?,first_response_at=?,closed_at=? WHERE id=?`)
      .bind(status, who, reply, responded, DONE.includes(status) ? r.closed_at || at : null, r.id).run();
    if (u.text(b.note)) notes.push(['note', u.text(b.note, 2000)]);
    for (const [k, t] of notes) await log(c, r.id, k, t);
    return json({ ok: true });
  }],
  'POST inquiry/delete': [3, async c => {
    const r = await one(c, 'inquiries', c.body.id);
    await c.env.DB.batch([c.env.DB.prepare(`DELETE FROM inquiry_logs WHERE inquiry_id=?`).bind(r.id), c.env.DB.prepare(`DELETE FROM inquiries WHERE id=?`).bind(r.id)]);
    await audit(c, '문의 삭제', '#' + r.id);
    return json({ ok: true });
  }],
  'POST export': [2, async c => { await audit(c, '엑셀 내려받기', `${u.oneOf(c.body.what, ['문의', '회원'], '대상')} ${Number(c.body.n) || 0}건`); return json({ ok: true }); }],

  /* ── 회원 ── */
  'GET members': [1, async c => {
    const { results } = await c.env.DB.prepare(`SELECT m.id,m.email,m.name,m.phone,m.company,m.kind,m.grade,m.status,m.marketing_at,m.agreed_at,m.memo,m.created_at,m.last_login,
      (SELECT count(*) FROM inquiries WHERE member_id=m.id) inquiries, (SELECT count(*) FROM downloads WHERE member_id=m.id) downloads FROM members m ORDER BY m.id DESC LIMIT 3000`).all();
    return json({ ok: true, rows: results.map(r => ({ ...mask(c, r), kindName: KINDS[r.kind] })) });
  }],
  'POST member/update': [2, async c => {
    const b = c.body, r = await one(c, 'members', b.id);
    const grade = u.oneOf(b.grade, ['member', 'partner'], '회원 등급'), status = u.oneOf(b.status, ['active', 'blocked'], '이용 상태');
    await c.env.DB.prepare(`UPDATE members SET grade=?,status=?,memo=? WHERE id=?`).bind(grade, status, u.text(b.memo, 2000) || null, r.id).run();
    if (status === 'blocked') await u.dropSessions(c.env, 'member', r.id);
    if (grade !== r.grade || status !== r.status) await audit(c, '회원 등급·상태 변경', `#${r.id} ${grade}/${status}`);
    return json({ ok: true });
  }],
  'POST member/reset': [2, async c => {
    const r = await one(c, 'members', c.body.id);
    await audit(c, '회원 비밀번호 재설정 링크 발급', '#' + r.id);
    return json({ ok: true, url: await u.resetLink(c.env, c.origin, 'member', r.id, 24) });
  }],
  'POST member/delete': [3, async c => {
    const r = await one(c, 'members', c.body.id);
    await removeMember(c.env, r.id); await audit(c, '회원 삭제', '#' + r.id);
    return json({ ok: true });
  }],

  /* ── 자료실 ── */
  'GET materials': [1, async c => json({ ok: true, rows: (await c.env.DB.prepare(`SELECT m.*, (SELECT count(*) FROM downloads WHERE material_id=m.id) downloads FROM materials m ORDER BY id DESC`).all()).results })],
  'POST material/save': [2, async c => {
    const b = c.body, at = u.now(), v = [u.need(b.title, '자료 이름', 120), u.text(b.summary, 500) || null, u.oneOf(b.level, ['member', 'partner'], '공개 범위'), b.published ? 1 : 0, u.link(b.url) || null];
    if (b.id) {
      const old = await one(c, 'materials', b.id);
      if (b.published && !v[4] && !old.parts) throw new Fail(400, 'FILE', '파일을 올리거나 링크를 입력한 뒤 공개해 주세요.');
      await c.env.DB.prepare(`UPDATE materials SET title=?,summary=?,level=?,published=?,url=?,updated_at=? WHERE id=?`).bind(...v, at, old.id).run();
      return json({ ok: true, id: old.id });
    }
    if (b.published && !v[4]) v[3] = 0;   // 파일 전송이 끝난 뒤 공개로 바뀝니다.
    const r = await c.env.DB.prepare(`INSERT INTO materials (title,summary,level,published,url,created_at,updated_at) VALUES (?,?,?,?,?,?,?)`).bind(...v, at, at).run();
    await audit(c, '자료 등록', v[0]);
    return json({ ok: true, id: r.meta.last_row_id });
  }],
  // 파일은 조각으로 나눠 받습니다. n = -1 이면 전송 완료 처리.
  'POST material/part': [2, async c => {
    const b = c.body, m = await one(c, 'materials', b.id), n = Number(b.n), DB = c.env.DB;
    if (n === -1) {
      const got = (await DB.prepare(`SELECT count(*) n FROM material_parts WHERE material_id=? AND n>=1000`).bind(m.id).first()).n;
      if (!got || got !== Number(b.parts)) throw new Fail(400, 'PARTS', '파일 전송이 끝나지 않았습니다. 다시 올려 주세요.');
      await DB.batch([
        DB.prepare(`DELETE FROM material_parts WHERE material_id=? AND n<1000`).bind(m.id),
        DB.prepare(`UPDATE material_parts SET n=n-1000 WHERE material_id=?`).bind(m.id),
        DB.prepare(`UPDATE materials SET file_name=?,file_type=?,file_size=?,parts=?,url=NULL,published=?,updated_at=? WHERE id=?`)
          .bind(u.need(b.name, '파일 이름', 200), u.text(b.type, 100) || 'application/octet-stream', u.count(b.size, '파일 크기'), got, b.published ? 1 : 0, u.now(), m.id),
      ]);
      return json({ ok: true });
    }
    if (!(Number.isInteger(n) && n >= 0 && n < 20) || typeof b.data !== 'string' || b.data.length > 1e6 || !/^[A-Za-z0-9+/=]+$/.test(b.data)) throw new Fail(400, 'PART', '파일은 10MB까지 올릴 수 있습니다.');
    if (n === 0) await DB.prepare(`DELETE FROM material_parts WHERE material_id=? AND n>=1000`).bind(m.id).run();
    await DB.prepare(`INSERT OR REPLACE INTO material_parts VALUES (?,?,?)`).bind(m.id, 1000 + n, b.data).run();
    return json({ ok: true });
  }],
  'POST material/file': [1, async c => readPart(c.env, await one(c, 'materials', c.body.id), Number(c.body.part) || 0)],
  'POST material/delete': [2, async c => {
    const m = await one(c, 'materials', c.body.id);
    await c.env.DB.batch(['material_parts WHERE material_id', 'downloads WHERE material_id', 'materials WHERE id'].map(t => c.env.DB.prepare(`DELETE FROM ${t}=?`).bind(m.id)));
    await audit(c, '자료 삭제', m.title);
    return json({ ok: true });
  }],

  /* ── 지점 ── */
  'GET branches': [1, async c => {
    const [a, b] = await c.env.DB.batch([c.env.DB.prepare(`SELECT * FROM branches ORDER BY sort,id`), c.env.DB.prepare(`SELECT * FROM branch_months ORDER BY month DESC LIMIT 600`)]);
    return json({ ok: true, rows: a.results, months: b.results });
  }],
  'POST branch/save': [2, async c => {
    const b = c.body, v = [u.need(b.name, '지점 이름', 80), u.oneOf(b.status, ['open', 'build', 'plan'], '지점 상태'), u.text(b.stage, 120) || null, b.basis ? u.month(b.basis) : null, u.count(b.units, '유닛 수'), u.now()];
    if (b.id) await c.env.DB.prepare(`UPDATE branches SET name=?,status=?,stage=?,basis=?,units=?,updated_at=? WHERE id=?`).bind(...v, (await one(c, 'branches', b.id)).id).run();
    else await c.env.DB.prepare(`INSERT INTO branches (name,status,stage,basis,units,updated_at,sort) VALUES (?,?,?,?,?,?,99)`).bind(...v).run();
    await audit(c, '지점 정보 저장', v[0]);
    return json({ ok: true });
  }],
  'POST branch/delete': [3, async c => {
    const r = await one(c, 'branches', c.body.id);
    if (r.slug) throw new Fail(400, 'FIXED', '홈페이지에 소개된 지점은 삭제할 수 없습니다.');
    await c.env.DB.batch([c.env.DB.prepare(`DELETE FROM branch_months WHERE branch_id=?`).bind(r.id), c.env.DB.prepare(`DELETE FROM branches WHERE id=?`).bind(r.id)]);
    await audit(c, '지점 삭제', r.name);
    return json({ ok: true });
  }],
  'POST branch/month': [2, async c => {
    const b = c.body, r = await one(c, 'branches', b.branch_id), m = u.month(b.month);
    if (b.remove) { await c.env.DB.prepare(`DELETE FROM branch_months WHERE branch_id=? AND month=?`).bind(r.id, m).run(); return json({ ok: true }); }
    const v = [u.count(b.units, '전체 유닛'), u.count(b.used, '이용 중 유닛'), u.count(b.started, '신규 계약'), u.count(b.ended, '해지'), u.count(b.revenue, '이용료 매출'), u.count(b.alarms, '설비 알람'), u.text(b.memo, 500) || null, u.now()];
    if (!v[0]) throw new Fail(400, 'UNITS', '전체 유닛 수를 입력해 주세요.');
    if (v[1] > v[0]) throw new Fail(400, 'UNITS', '이용 중 유닛이 전체 유닛보다 많습니다.');
    await c.env.DB.prepare(`INSERT OR REPLACE INTO branch_months (branch_id,month,units,used,started,ended,revenue,alarms,memo,updated_at) VALUES (?,?,?,?,?,?,?,?,?,?)`).bind(r.id, m, ...v).run();
    await audit(c, '지점 운영 실적 저장', `${r.name} ${m}`);
    return json({ ok: true });
  }],

  /* ── 설정 ── */
  'GET settings': [2, async c => {
    const { salt, ...st } = await getSettings(c.env);
    const old = (await c.env.DB.prepare(`SELECT count(*) n FROM inquiries WHERE closed_at<?`).bind(expiry()).first()).n;
    return json({ ok: true, settings: st, expired: old });
  }],
  'POST settings': [3, async c => {
    const b = c.body, e = c.env;
    if ('signup_open' in b) { await setSetting(e, 'signup_open', b.signup_open ? '1' : '0'); await audit(c, b.signup_open ? '회원가입 열기' : '회원가입 닫기'); }
    if (b.notice) { await setSetting(e, 'notice', { on: !!b.notice.on, text: u.text(b.notice.text, 120), url: u.link(b.notice.url) }); await audit(c, '공지 띠 저장'); }
    if (b.routing) {
      const o = {};
      for (const k in TYPES) if (Number(b.routing[k])) o[k] = (await one(c, 'admins', b.routing[k])).id;
      await setSetting(e, 'routing', o); await audit(c, '담당자 자동 배정 저장');
    }
    if (b.holidays) {
      const h = b.holidays.map(x => u.text(x, 10)).filter(Boolean);
      if (h.some(x => !/^20\d\d-\d\d-\d\d$/.test(x) || isNaN(Date.parse(x)))) throw new Fail(400, 'DATE', '휴무일은 2027-01-01 형식으로 한 줄에 하나씩 입력해 주세요.');
      await setSetting(e, 'holidays', [...new Set(h)].sort()); await audit(c, '휴무일 저장');
    }
    return json({ ok: true });
  }],
  'POST purge': [3, async c => {
    const t = expiry();
    const r = await c.env.DB.batch([
      c.env.DB.prepare(`DELETE FROM inquiry_logs WHERE inquiry_id IN (SELECT id FROM inquiries WHERE closed_at<?)`).bind(t),
      c.env.DB.prepare(`DELETE FROM inquiries WHERE closed_at<?`).bind(t),
    ]);
    await audit(c, '보관기간 지난 문의 파기', r[1].meta.changes + '건');
    return json({ ok: true, n: r[1].meta.changes });
  }],
  'GET admins': [3, async c => json({ ok: true, rows: (await c.env.DB.prepare(`SELECT id,email,name,dept,role,active,created_at,last_login FROM admins ORDER BY id`).all()).results })],
  'POST admin/save': [3, async c => {
    const b = c.body, name = u.need(b.name, '이름', 40), dept = u.text(b.dept, 60) || null, role = u.oneOf(b.role, Object.keys(ROLES), '권한');
    if (!b.id) {
      const mail = u.email(b.email);
      const r = await c.env.DB.prepare(`INSERT OR IGNORE INTO admins (email,name,dept,role,pw,created_at) VALUES (?,?,?,?,?,?)`).bind(mail, name, dept, role, await u.hashKey(u.randomToken()), u.now()).run();
      if (!r.meta.changes) throw new Fail(409, 'EXISTS', '이미 등록된 이메일입니다.');
      await audit(c, '관리자 추가', `${mail} (${role})`);
      return json({ ok: true, url: await u.resetLink(c.env, c.origin, 'admin', r.meta.last_row_id, 72) });
    }
    const a = await one(c, 'admins', b.id), active = b.active ? 1 : 0;
    if (a.role === 'super' && a.active && (role !== 'super' || !active) && await superCount(c.env) < 2) throw new Fail(400, 'LAST', '총괄 관리자는 한 명 이상 있어야 합니다.');
    await c.env.DB.prepare(`UPDATE admins SET name=?,dept=?,role=?,active=? WHERE id=?`).bind(name, dept, role, active, a.id).run();
    if (!active) await u.dropSessions(c.env, 'admin', a.id);
    await audit(c, '관리자 수정', `${a.email} (${role}${active ? '' : ', 중지'})`);
    return json({ ok: true });
  }],
  'POST admin/reset': [3, async c => {
    const a = await one(c, 'admins', c.body.id);
    await audit(c, '관리자 비밀번호 링크 발급', a.email);
    return json({ ok: true, url: await u.resetLink(c.env, c.origin, 'admin', a.id, 72) });
  }],
  'GET audits': [3, async c => json({ ok: true, rows: (await c.env.DB.prepare(`SELECT * FROM audits ORDER BY id DESC LIMIT 300`).all()).results })],
};
const expiry = () => { const d = new Date(); d.setFullYear(d.getFullYear() - 3); return d.toISOString(); };
