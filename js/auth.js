/* 회원·관리자 화면 공용: API 호출, 비밀번호 변환 */
window.HS = (function () {
  'use strict';
  var hex = function (b) { return Array.from(new Uint8Array(b), function (x) { return x.toString(16).padStart(2, '0'); }).join(''); };
  return {
    api: async function (path, body) {
      var r, d;
      try {
        r = await fetch('/api/' + path, body === undefined ? { cache: 'no-store' } : { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
        d = await r.json();
      } catch (e) { d = { ok: false, error: 'NETWORK', message: '서버에 연결하지 못했습니다. 잠시 뒤 다시 시도해 주세요.' }; }
      if (!d.ok) { var err = new Error(d.message || '처리하지 못했습니다.'); err.code = d.error; throw err; }
      return d;
    },
    /* 비밀번호 원문은 서버로 보내지 않습니다. */
    key: async function (email, pw) {
      var e = new TextEncoder();
      var k = await crypto.subtle.importKey('raw', e.encode(pw.normalize('NFC')), 'PBKDF2', false, ['deriveBits']);
      return hex(await crypto.subtle.deriveBits({ name: 'PBKDF2', hash: 'SHA-256', salt: e.encode('hmkstorage:' + email.trim().toLowerCase()), iterations: 600000 }, k, 256));
    },
    weak: function (pw) {
      if (pw.length < 10) return '비밀번호는 10자 이상으로 정해 주세요.';
      if (!/[A-Za-z가-힣]/.test(pw) || !/[^A-Za-z가-힣]/.test(pw)) return '비밀번호에 글자와 숫자(또는 기호)를 섞어 주세요.';
      return '';
    },
    esc: function (v) { return String(v == null ? '' : v).replace(/[&<>"']/g, function (c) { return '&#' + c.charCodeAt(0) + ';'; }); },
    day: function (iso, time) {
      if (!iso) return '-';
      var t = new Date(Date.parse(iso) + 324e5).toISOString();
      return t.slice(0, 10).replace(/-/g, '.') + (time ? ' ' + t.slice(11, 16) : '');
    },
    size: function (n) { return n >= 1048576 ? (n / 1048576).toFixed(1) + 'MB' : Math.max(1, Math.round(n / 1024)) + 'KB'; },
    download: async function (path, id) {
      var d = await this.api(path, { id: id, part: 0 });
      if (d.url) { window.open(d.url, '_blank', 'noopener'); return; }
      var parts = [], n = d.parts, add = function (b64) { parts.push(Uint8Array.from(atob(b64), function (c) { return c.charCodeAt(0); })); };
      add(d.data);
      for (var i = 1; i < n; i++) add((await this.api(path, { id: id, part: i })).data);
      var a = document.createElement('a');
      a.href = URL.createObjectURL(new Blob(parts, { type: 'application/octet-stream' }));
      a.download = d.name; document.body.appendChild(a); a.click(); a.remove();
      setTimeout(function () { URL.revokeObjectURL(a.href); }, 60000);
    }
  };
})();
