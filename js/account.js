/* 회원가입 · 로그인 · 재설정 · 마이페이지 */
(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); }, esc = HS.esc;
  var say = function (f, t, ok) { var m = $('.form-msg', f); m.textContent = t; m.className = 'form-msg ' + (ok ? 'ok' : 'err'); };
  var bind = function (id, fn) {
    var f = $(id); if (!f) return;
    f.addEventListener('submit', async function (e) {
      e.preventDefault();
      var b = $('button[type=submit]', f), v = {};
      f.querySelectorAll('input,select,textarea').forEach(function (x) { if (x.type === 'radio') { if (x.checked) v[x.name] = x.value; } else v[x.name] = x.type === 'checkbox' ? x.checked : x.value; });
      var miss = Array.from(f.querySelectorAll('[required]')).find(function (x) { return x.type === 'checkbox' ? !x.checked : !x.value.trim(); });
      if (miss) { say(f, miss.type === 'checkbox' ? '필수 동의 항목을 확인해 주세요.' : '필수 항목을 모두 입력해 주세요.'); miss.focus(); return; }
      b.disabled = true; say(f, '처리하고 있습니다…', true);
      try { await fn(v, f); } catch (err) { say(f, err.message); }
      b.disabled = false;
    });
  };
  var fresh = function (v) { var w = HS.weak(v.pw); if (w) throw new Error(w); if (v.pw !== v.pw2) throw new Error('비밀번호 확인이 일치하지 않습니다.'); };

  bind('#signup', async function (v) {
    fresh(v);
    await HS.api('signup', { email: v.email, name: v.name, phone: v.phone, company: v.company, kind: v.kind, website: v.website, terms: v.terms, privacy: v.privacy, age: v.age, marketing: v.marketing, key: await HS.key(v.email, v.pw) });
    location.href = '/account/?welcome=1';
  });
  if ($('#signup')) document.addEventListener('hs:state', function (e) {
    if (e.detail && e.detail.member) location.replace('/account/');
    else if (!e.detail || !e.detail.signup) { $('#signup').hidden = true; $('#signup-closed').hidden = false; }
  });
  bind('#login', async function (v) {
    await HS.api('login', { email: v.email, key: await HS.key(v.email, v.pw) });
    location.href = '/account/';
  });
  bind('#forgot', async function (v, f) {
    var d = await HS.api('forgot', { email: v.email });
    say(f, d.mail ? '가입된 이메일이면 재설정 링크를 보내 드렸습니다. 메일함을 확인해 주세요.' : '대표전화 1555-5335로 연락 주시면 본인 확인 후 재설정 링크를 보내 드립니다.', true);
  });

  if ($('#reset')) (async function () {
    var token = location.hash.slice(1), info;
    history.replaceState(null, '', location.pathname);
    try { info = await HS.api('reset/check', { token: token }); }
    catch (e) { $('#reset').hidden = true; $('#reset-bad').hidden = false; $('#reset-bad p').textContent = e.message; return; }
    $('#reset [name=email]').value = info.email;
    bind('#reset', async function (v, f) {
      fresh(v);
      await HS.api('reset', { token: token, key: await HS.key(info.email, v.pw) });
      say(f, '새 비밀번호로 바뀌었습니다. 로그인 화면으로 이동합니다.', true);
      setTimeout(function () { location.href = info.realm === 'admin' ? '/admin/' : '/account/login/'; }, 1200);
    });
  })();

  /* 마이페이지 */
  var my = $('#mypage'); if (!my) return;
  var STEP = { 'new': ['접수', 'st-plan'], contact: ['확인 중', 'st-build'], meeting: ['협의 중', 'st-build'], hold: ['검토 보류', 'st-plan'], won: ['완료', 'st-live'], closed: ['완료', 'st-live'] };
  var data;
  var draw = async function () {
    data = await HS.api('me');
    var m = data.member;
    $('#my-name').textContent = m.name + '님, 안녕하세요';
    $('#my-meta').textContent = m.email + ' · ' + m.kindName + ' · ' + (m.grade === 'partner' ? '파트너 회원' : '일반 회원');
    $('#my-inq').innerHTML = data.inquiries.length ? data.inquiries.map(function (q) {
      return '<article class="my-item"><div class="my-row"><b>' + esc(q.typeName) + '</b><span class="st ' + STEP[q.status][1] + '">' + STEP[q.status][0] + '</span><span class="idx">#' + q.id + ' · ' + HS.day(q.created_at) + '</span></div><p>' + esc(q.message) + '</p>' + (q.reply ? '<div class="my-reply"><b>답변</b><p>' + esc(q.reply) + '</p></div>' : '') + '</article>';
    }).join('') : '<p class="my-empty">로그인한 상태로 보내신 문의가 여기에 표시됩니다. <a href="/contact/">문의하기</a></p>';
    $('#my-mat').innerHTML = data.materials.length ? data.materials.map(function (f) {
      return '<article class="my-item"><div class="my-row"><b>' + esc(f.title) + '</b>' + (f.level === 'partner' ? '<span class="chip chip-goal">파트너 전용</span>' : '') + '</div>' + (f.summary ? '<p>' + esc(f.summary) + '</p>' : '') + '<div class="my-row" style="margin-top:12px">' +
        (f.locked ? '<span class="idx">파트너 회원에게 공개됩니다</span>' : '<button type="button" class="btn btn-ghost btn-sm" data-file="' + f.id + '">' + (f.link ? '열어 보기' : '내려받기') + '</button>' + (f.file_size && !f.link ? '<span class="idx">' + esc(f.file_name) + ' · ' + HS.size(f.file_size) + '</span>' : '')) + '</div></article>';
    }).join('') : '<p class="my-empty">공개된 자료가 아직 없습니다. 필요한 자료는 <a href="/contact/?type=doc">자료 요청</a>으로 보내 주세요.</p>';
    ['name', 'phone', 'company'].forEach(function (k) { $('#profile [name=' + k + ']').value = m[k] || ''; });
    $('#profile [name=marketing]').checked = m.marketing;
    my.hidden = false;
  };
  draw().catch(function (e) {
    if (e.code === 'LOGIN') location.replace('/account/login/');
    else { $('#my-name').textContent = '정보를 불러오지 못했습니다'; $('#my-meta').textContent = e.message; }
  });
  if (/welcome/.test(location.search)) { $('#my-welcome').hidden = false; history.replaceState(null, '', location.pathname); }
  $('#my-mat').addEventListener('click', async function (e) {
    var b = e.target.closest('[data-file]'); if (!b) return;
    var t = b.textContent; b.disabled = true; b.textContent = '받는 중…';
    try { await HS.download('me/material', Number(b.dataset.file)); b.textContent = t; } catch (err) { b.textContent = err.message; }
    b.disabled = false;
  });
  $('#logout').addEventListener('click', async function () { await HS.api('logout', {}).catch(function () {}); location.href = '/'; });
  bind('#profile', async function (v, f) { await HS.api('me/update', v); await draw(); say(f, '저장했습니다.', true); });
  bind('#password', async function (v, f) {
    fresh(v);
    await HS.api('me/password', { old: await HS.key(data.member.email, v.old), key: await HS.key(data.member.email, v.pw) });
    f.reset(); say(f, '비밀번호를 바꿨습니다. 다른 기기에서는 로그아웃됩니다.', true);
  });
  bind('#leave', async function (v) { await HS.api('me/leave', { key: await HS.key(data.member.email, v.pw) }); location.href = '/'; });
})();
