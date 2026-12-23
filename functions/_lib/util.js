export class Fail extends Error {
  constructor(status, code, message) { super(message); this.status = status; this.code = code; }
}
export const json = (o, status = 200, headers = {}) => new Response(JSON.stringify(o), {
  status, headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store', ...headers },
});
export const text = (v, max = 200) => (v == null ? '' : String(v)).trim().slice(0, max);
export const need = (v, label, max) => {
  const t = text(v, max);
  if (!t) throw new Fail(400, 'REQUIRED', `${label} 항목을 입력해 주세요.`);
  return t;
};
export const oneOf = (v, list, label) => {
  if (!list.includes(v)) throw new Fail(400, 'INVALID', `${label} 값이 올바르지 않습니다.`);
  return v;
};
export const email = v => {
  const t = text(v, 120).toLowerCase();
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(t)) throw new Fail(400, 'EMAIL', '이메일 주소를 확인해 주세요.');
  return t;
};
export const phone = v => {
  const t = text(v, 20);
  if (t.replace(/\D/g, '').length < 8) throw new Fail(400, 'PHONE', '연락처를 확인해 주세요.');
  return t;
};
export const count = (v, label) => {
  const n = Number(v === '' || v == null ? 0 : v);
  if (!Number.isInteger(n) || n < 0 || n > 1e12) throw new Fail(400, 'NUMBER', `${label}은(는) 0 이상의 정수로 입력해 주세요.`);
  return n;
};
export const month = v => {
  if (!/^20\d\d-(0[1-9]|1[0-2])$/.test(v || '')) throw new Fail(400, 'MONTH', '월을 선택해 주세요.');
  return v;
};
export const link = v => {
  const t = text(v, 500);
  if (!t) return '';
  if (!/^https?:\/\/\S+$/i.test(t) && !/^\/(?!\/)\S*$/.test(t)) throw new Fail(400, 'URL', '링크는 https:// 또는 / 로 시작해야 합니다.');
  return t;
};

/* 한국 시간 */
const KST = 9 * 3600e3;
export const now = () => new Date().toISOString();
export const kstDay = (d = new Date()) => new Date(+new Date(d) + KST).toISOString().slice(0, 10);
export const kstMonth = d => kstDay(d).slice(0, 7);
export const addMonths = (m, n) => { const [y, k] = m.split('-').map(Number); return new Date(Date.UTC(y, k - 1 + n, 1)).toISOString().slice(0, 7); };

/* 영업일 n일 뒤 자정(한국 시간)까지. 주말과 등록한 휴무일은 건너뜁니다. */
export function dueDate(from, days, holidays) {
  let t = Date.parse(kstDay(from) + 'T00:00:00Z');
  while (days > 0) {
    t += 864e5;
    const d = new Date(t);
    if (d.getUTCDay() % 6 && !holidays.includes(d.toISOString().slice(0, 10))) days--;
  }
  return new Date(t + 864e5 - KST - 1000).toISOString();
}

/* 암호화 */
const enc = new TextEncoder();
export const hex = b => [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
export const randomToken = () => hex(crypto.getRandomValues(new Uint8Array(32)));
export const sha256 = async s => hex(await crypto.subtle.digest('SHA-256', enc.encode(s)));

// 비밀번호는 브라우저에서 PBKDF2 60만 회로 변환한 값만 전송되고, 서버가 임의 salt로 다시 해시해 저장합니다.
async function derive(key, salt) {
  const k = await crypto.subtle.importKey('raw', enc.encode(key), 'PBKDF2', false, ['deriveBits']);
  return hex(await crypto.subtle.deriveBits({ name: 'PBKDF2', hash: 'SHA-256', salt: enc.encode(salt), iterations: 10000 }, k, 256));
}
export async function hashKey(key) {
  if (!/^[0-9a-f]{64}$/.test(key || '')) throw new Fail(400, 'PASSWORD', '비밀번호를 다시 입력해 주세요.');
  const salt = randomToken().slice(0, 32);
  return salt + '$' + await derive(key, salt);
}
export function same(a, b) {
  if (a.length !== b.length) return false;
  let d = 0;
  for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return d === 0;
}
export async function verifyKey(key, stored) {
  const [salt, h] = (stored || 'x'.repeat(32) + '$').split('$');
  return same(await derive(String(key || ''), salt), h);
}

/* 요청 횟수 제한 */
export async function limit(env, name, id, max, minutes) {
  const key = name + ':' + await sha256(name + id), t = Date.now(), from = t - minutes * 6e4;
  const r = await env.DB.prepare(`SELECT count(*) n FROM hits WHERE key=? AND at>?`).bind(key, from).first();
  if (r.n >= max) throw new Fail(429, 'TOO_MANY', '요청이 많아 잠시 제한되었습니다. 조금 뒤 다시 시도해 주세요.');
  await env.DB.batch([
    env.DB.prepare(`INSERT INTO hits VALUES (?,?)`).bind(key, t),
    env.DB.prepare(`DELETE FROM hits WHERE at<?`).bind(t - 864e5),
  ]);
}

/* 로그인 세션 */
const COOKIE = { admin: 'hs_admin', member: 'hs_member' };
const HOURS = { admin: 12, member: 24 * 14 };
export async function startSession(env, realm, userId) {
  const token = randomToken(), exp = Date.now() + HOURS[realm] * 3600e3;
  await env.DB.batch([
    env.DB.prepare(`DELETE FROM sessions WHERE expires<?`).bind(Date.now()),
    env.DB.prepare(`INSERT INTO sessions VALUES (?,?,?,?)`).bind(await sha256(token), realm, userId, exp),
  ]);
  return { 'Set-Cookie': `${COOKIE[realm]}=${token}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=${HOURS[realm] * 3600}` };
}
const readCookie = (req, realm) =>
  ((req.headers.get('Cookie') || '').match(new RegExp(`(?:^|;\\s*)${COOKIE[realm]}=([0-9a-f]{64})`)) || [])[1];
export async function sessionUser(req, env, realm) {
  const c = readCookie(req, realm);
  if (!c) return null;
  const where = realm === 'admin' ? 'u.active=1' : `u.status='active'`;
  return env.DB.prepare(`SELECT u.* FROM sessions s JOIN ${realm}s u ON u.id=s.user_id
    WHERE s.token=? AND s.realm=? AND s.expires>? AND ${where}`).bind(await sha256(c), realm, Date.now()).first();
}
export async function endSession(req, env, realm) {
  const c = readCookie(req, realm);
  if (c) await env.DB.prepare(`DELETE FROM sessions WHERE token=?`).bind(await sha256(c)).run();
  return { 'Set-Cookie': `${COOKIE[realm]}=; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=0` };
}
export const dropSessions = (env, realm, id) => env.DB.batch([
  env.DB.prepare(`DELETE FROM sessions WHERE realm=? AND user_id=?`).bind(realm, id),
  env.DB.prepare(`DELETE FROM resets WHERE realm=? AND user_id=?`).bind(realm, id),
]);
export async function resetLink(env, origin, realm, id, hours) {
  const token = randomToken();
  await env.DB.batch([
    env.DB.prepare(`DELETE FROM resets WHERE realm=? AND user_id=?`).bind(realm, id),
    env.DB.prepare(`INSERT INTO resets VALUES (?,?,?,?)`).bind(await sha256(token), realm, id, Date.now() + hours * 3600e3),
  ]);
  return `${origin}/account/reset/#${token}`;
}

/* 메일 (RESEND_API_KEY가 있을 때만 발송) */
export const escapeHtml = v => String(v ?? '').replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`);
export async function sendMail(env, to, subject, rows, button, replyTo) {
  to = [...new Set(to.filter(Boolean))];
  if (!env.RESEND_API_KEY || !to.length) return false;
  const html = `<div style="font-family:'Malgun Gothic',sans-serif;max-width:600px;margin:auto;color:#26303F">
    <div style="border-top:4px solid #E76D27;padding:24px 4px"><h2 style="color:#1C2A4F;font-size:20px;margin:0 0 16px">${escapeHtml(subject)}</h2>
    <table style="width:100%;border-collapse:collapse;font-size:14px">${rows.map(([k, v]) =>
      `<tr><td style="padding:10px;background:#F6F8FB;border-bottom:1px solid #E3E7ED;width:100px">${escapeHtml(k)}</td><td style="padding:10px;border-bottom:1px solid #E3E7ED;white-space:pre-wrap">${escapeHtml(v)}</td></tr>`).join('')}</table>
    ${button ? `<p style="margin-top:20px"><a href="${escapeHtml(button[1])}" style="background:#E76D27;color:#fff;padding:12px 22px;border-radius:8px;text-decoration:none;font-weight:700">${escapeHtml(button[0])}</a></p>` : ''}</div></div>`;
  try {
    const r = await fetch('https://api.resend.com/emails', {
      method: 'POST', headers: { Authorization: `Bearer ${env.RESEND_API_KEY}`, 'Content-Type': 'application/json' },
      body: JSON.stringify({ from: env.NOTIFY_FROM || 'HMK 스토리지 <onboarding@resend.dev>', to, subject, html, ...(replyTo ? { reply_to: replyTo } : {}) }),
    });
    if (!r.ok) console.log('[메일] 발송 실패', r.status, await r.text());
    return r.ok;
  } catch (e) { console.log('[메일] 오류', String(e)); return false; }
}
