// 모든 /api/* 요청의 입구. 로그인·권한·요청 출처를 여기서 한 번에 확인합니다.
import { ensureSchema } from '../_lib/db.js';
import { Fail, json, sessionUser } from '../_lib/util.js';
import { routes as pub } from '../_lib/public.js';
import { routes as adm, ROLES } from '../_lib/admin.js';

export async function onRequest(ctx) {
  const { request, env } = ctx, url = new URL(request.url), method = request.method;
  try {
    if (!env.DB) throw new Fail(503, 'NO_DB', '데이터베이스가 아직 연결되지 않았습니다.');
    const path = url.pathname.replace(/^\/api\/|\/$/g, ''), isAdmin = path.startsWith('admin/');
    const key = method + ' ' + (isAdmin ? path.slice(6) : path), table = isAdmin ? adm : pub;
    if (!Object.hasOwn(table, key)) throw new Fail(404, 'NOT_FOUND', '없는 주소입니다.');
    let body = {};
    if (method === 'POST') {
      const o = request.headers.get('Origin');
      if (o && o !== url.origin) throw new Fail(403, 'ORIGIN', '허용되지 않은 요청입니다.');
      if (!(request.headers.get('Content-Type') || '').startsWith('application/json')) throw new Fail(415, 'TYPE', '허용되지 않은 형식입니다.');
      body = await request.json().catch(() => null);
      if (!body || typeof body !== 'object') throw new Fail(400, 'JSON', '요청 형식이 올바르지 않습니다.');
    }
    await ensureSchema(env);
    const c = { request, env, body, query: url.searchParams, origin: url.origin, waitUntil: p => ctx.waitUntil(p) };
    if (!isAdmin) return await table[key](c);
    const [level, run] = table[key];
    if (level) {
      c.admin = await sessionUser(request, env, 'admin');
      if (!c.admin) throw new Fail(401, 'LOGIN', '로그인이 필요합니다.');
      if (ROLES[c.admin.role] < level) throw new Fail(403, 'ROLE', '이 작업을 할 권한이 없습니다.');
    }
    return await run(c);
  } catch (e) {
    if (e instanceof Fail) return json({ ok: false, error: e.code, message: e.message }, e.status);
    console.error(e);
    return json({ ok: false, error: 'SERVER', message: '처리 중 오류가 발생했습니다. 잠시 뒤 다시 시도해 주세요.' }, 500);
  }
}
