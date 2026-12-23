// D1 테이블 정의. 처음 접속할 때 자동으로 만들어지므로 SQL을 따로 실행할 필요가 없습니다.
const TABLES = [
  `CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT NOT NULL)`,
  `CREATE TABLE IF NOT EXISTS admins (
    id INTEGER PRIMARY KEY AUTOINCREMENT, email TEXT NOT NULL UNIQUE, name TEXT NOT NULL, dept TEXT,
    role TEXT NOT NULL DEFAULT 'manager', pw TEXT NOT NULL, active INTEGER NOT NULL DEFAULT 1,
    created_at TEXT NOT NULL, last_login TEXT)`,
  `CREATE TABLE IF NOT EXISTS members (
    id INTEGER PRIMARY KEY AUTOINCREMENT, email TEXT NOT NULL UNIQUE, name TEXT NOT NULL, phone TEXT NOT NULL,
    company TEXT, kind TEXT NOT NULL, grade TEXT NOT NULL DEFAULT 'member', status TEXT NOT NULL DEFAULT 'active',
    pw TEXT NOT NULL, marketing_at TEXT, agreed_at TEXT NOT NULL, memo TEXT,
    created_at TEXT NOT NULL, last_login TEXT)`,
  `CREATE TABLE IF NOT EXISTS sessions (
    token TEXT PRIMARY KEY, realm TEXT NOT NULL, user_id INTEGER NOT NULL, expires INTEGER NOT NULL)`,
  `CREATE TABLE IF NOT EXISTS resets (
    token TEXT PRIMARY KEY, realm TEXT NOT NULL, user_id INTEGER NOT NULL, expires INTEGER NOT NULL)`,
  `CREATE TABLE IF NOT EXISTS inquiries (
    id INTEGER PRIMARY KEY AUTOINCREMENT, created_at TEXT NOT NULL, type TEXT NOT NULL,
    name TEXT NOT NULL, company TEXT, phone TEXT NOT NULL, email TEXT, detail TEXT NOT NULL DEFAULT '{}',
    message TEXT NOT NULL, channel TEXT NOT NULL DEFAULT 'web', source TEXT, member_id INTEGER,
    status TEXT NOT NULL DEFAULT 'new', assignee_id INTEGER, due_at TEXT NOT NULL,
    first_response_at TEXT, closed_at TEXT, reply TEXT)`,
  `CREATE INDEX IF NOT EXISTS ix_inq_created ON inquiries (created_at)`,
  `CREATE INDEX IF NOT EXISTS ix_inq_member ON inquiries (member_id)`,
  `CREATE TABLE IF NOT EXISTS inquiry_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT, inquiry_id INTEGER NOT NULL, at TEXT NOT NULL,
    admin_name TEXT NOT NULL, kind TEXT NOT NULL, body TEXT NOT NULL)`,
  `CREATE INDEX IF NOT EXISTS ix_log_inq ON inquiry_logs (inquiry_id)`,
  `CREATE TABLE IF NOT EXISTS events (
    id INTEGER PRIMARY KEY AUTOINCREMENT, day TEXT NOT NULL, kind TEXT NOT NULL, path TEXT, source TEXT, visitor TEXT NOT NULL)`,
  `CREATE INDEX IF NOT EXISTS ix_ev_day ON events (day, kind)`,
  `CREATE INDEX IF NOT EXISTS ix_ev_vis ON events (visitor)`,
  `CREATE TABLE IF NOT EXISTS materials (
    id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, summary TEXT, level TEXT NOT NULL DEFAULT 'member',
    published INTEGER NOT NULL DEFAULT 0, file_name TEXT, file_type TEXT, file_size INTEGER, parts INTEGER NOT NULL DEFAULT 0,
    url TEXT, created_at TEXT NOT NULL, updated_at TEXT NOT NULL)`,
  `CREATE TABLE IF NOT EXISTS material_parts (
    material_id INTEGER NOT NULL, n INTEGER NOT NULL, data TEXT NOT NULL, PRIMARY KEY (material_id, n))`,
  `CREATE TABLE IF NOT EXISTS downloads (
    id INTEGER PRIMARY KEY AUTOINCREMENT, material_id INTEGER NOT NULL, member_id INTEGER, at TEXT NOT NULL)`,
  `CREATE TABLE IF NOT EXISTS branches (
    id INTEGER PRIMARY KEY AUTOINCREMENT, slug TEXT UNIQUE, name TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'plan',
    stage TEXT, basis TEXT, units INTEGER NOT NULL DEFAULT 0, sort INTEGER NOT NULL DEFAULT 0, updated_at TEXT)`,
  `CREATE TABLE IF NOT EXISTS branch_months (
    branch_id INTEGER NOT NULL, month TEXT NOT NULL, units INTEGER NOT NULL, used INTEGER NOT NULL,
    started INTEGER NOT NULL DEFAULT 0, ended INTEGER NOT NULL DEFAULT 0, revenue INTEGER NOT NULL DEFAULT 0,
    alarms INTEGER NOT NULL DEFAULT 0, memo TEXT, updated_at TEXT NOT NULL, PRIMARY KEY (branch_id, month))`,
  `CREATE TABLE IF NOT EXISTS targets (
    month TEXT NOT NULL, metric TEXT NOT NULL, value REAL NOT NULL, PRIMARY KEY (month, metric))`,
  `CREATE TABLE IF NOT EXISTS audits (
    id INTEGER PRIMARY KEY AUTOINCREMENT, at TEXT NOT NULL, admin_id INTEGER, admin_name TEXT NOT NULL,
    action TEXT NOT NULL, target TEXT)`,
  `CREATE TABLE IF NOT EXISTS hits (key TEXT NOT NULL, at INTEGER NOT NULL)`,
  `CREATE INDEX IF NOT EXISTS ix_hits ON hits (key, at)`,
  `INSERT OR IGNORE INTO branches (slug,name,status,stage,sort) VALUES
    ('ilsan','일산 엠시티타워','build','공유창고 오렌지 전환 조성 착수',1),
    ('hwaseong','화성 송산시티 L-Tower','plan','전환 검토 및 배치 설계',2),
    ('gangdong','강동 로데오팰리스','plan','전환 검토',3)`,
];

let ready = false;
export async function ensureSchema(env) {
  if (ready) return;
  const v = await env.DB.prepare(`SELECT value FROM settings WHERE key='schema'`).first().catch(() => null);
  if (!v) {
    const salt = [...crypto.getRandomValues(new Uint8Array(24))].map(b => b.toString(16).padStart(2, '0')).join('');
    await env.DB.batch([
      ...TABLES.map(q => env.DB.prepare(q)),
      env.DB.prepare(`INSERT OR IGNORE INTO settings VALUES ('salt', ?)`).bind(salt),
      env.DB.prepare(`INSERT OR IGNORE INTO settings VALUES ('holidays', '["2026-12-25","2027-01-01"]')`),
      env.DB.prepare(`INSERT OR IGNORE INTO settings VALUES ('schema', '1')`),
    ]);
  }
  ready = true;
}

export async function getSettings(env) {
  const { results } = await env.DB.prepare(`SELECT key, value FROM settings`).all();
  const o = Object.fromEntries(results.map(r => [r.key, r.value]));
  const parse = (k, d) => { try { return JSON.parse(o[k]); } catch { return d; } };
  return {
    salt: o.salt,
    signup_open: o.signup_open === '1',
    notice: parse('notice', { on: false, text: '', url: '' }),
    routing: parse('routing', {}),
    holidays: parse('holidays', []),
  };
}
export const setSetting = (env, k, v) =>
  env.DB.prepare(`INSERT INTO settings VALUES (?1,?2) ON CONFLICT(key) DO UPDATE SET value=?2`)
    .bind(k, typeof v === 'string' ? v : JSON.stringify(v)).run();
