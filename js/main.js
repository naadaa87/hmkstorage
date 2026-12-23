/* HMK 스토리지 — 공통 스크립트 */
(function () {
  'use strict';

  /* 스크롤에 따른 헤더 축소 */
  var onScroll = function () {
    document.body.classList.toggle('stuck', window.scrollY > 40);
  };
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  /* PC 드롭다운 — 키보드 접근 */
  document.querySelectorAll('.gnb > li').forEach(function (li) {
    var link = li.querySelector('.gnb-link');
    var dd = li.querySelector('.dropdown');
    if (!dd || !link) return;
    link.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown') {
        e.preventDefault();
        li.classList.add('open');
        var first = dd.querySelector('a');
        if (first) first.focus();
      }
    });
    li.addEventListener('focusout', function () {
      setTimeout(function () {
        if (!li.contains(document.activeElement)) li.classList.remove('open');
      }, 0);
    });
  });

  /* 모바일 드로어 */
  var drawer = document.querySelector('.drawer');
  var toggle = document.querySelector('.nav-toggle');
  var close = document.querySelector('.dclose');
  var openDrawer = function (on) {
    if (!drawer) return;
    drawer.hidden = !on;
    document.body.style.overflow = on ? 'hidden' : '';
    if (toggle) toggle.setAttribute('aria-expanded', String(on));
    if (on && close) close.focus();
    else if (!on && toggle) toggle.focus();
  };
  if (toggle) toggle.addEventListener('click', function () { openDrawer(true); });
  if (close) close.addEventListener('click', function () { openDrawer(false); });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && drawer && !drawer.hidden) openDrawer(false);
  });
  document.querySelectorAll('.dsec > button').forEach(function (b) {
    b.addEventListener('click', function () {
      var sec = b.parentElement;
      var on = sec.classList.toggle('open');
      b.setAttribute('aria-expanded', String(on));
    });
  });

  /* 스크롤 리빌 */
  var rv = document.querySelectorAll('.rv');
  if (rv.length) {
    if (!('IntersectionObserver' in window)) {
      rv.forEach(function (el) { el.classList.add('in'); });
    } else {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
        });
      }, { rootMargin: '0px 0px -8% 0px', threshold: 0.06 });
      rv.forEach(function (el, i) {
        el.style.transitionDelay = (Math.min(i % 4, 3) * 70) + 'ms';
        io.observe(el);
      });
    }
  }

  /* 배경 영상 — 화면 밖이면 정지, 데이터 절약·모션 최소화 설정 존중 */
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var saveData = navigator.connection && navigator.connection.saveData;
  document.querySelectorAll('video[data-auto]').forEach(function (v) {
    var wrap = v.closest('.vpanel');
    var btn = wrap ? wrap.querySelector('.vtoggle') : null;

    var setIcon = function (playing) {
      if (!btn) return;
      btn.innerHTML = playing
        ? '<svg viewBox="0 0 16 16" aria-hidden="true"><rect x="3.5" y="2.5" width="3.4" height="11" rx="1"/><rect x="9.1" y="2.5" width="3.4" height="11" rx="1"/></svg>'
        : '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4.5 2.6l8.4 5.4-8.4 5.4z"/></svg>';
      btn.setAttribute('aria-label', playing ? '영상 일시정지' : '영상 재생');
    };

    if (reduce || saveData) {
      v.removeAttribute('autoplay');
      v.pause();
      setIcon(false);
    } else {
      setIcon(true);
    }

    if (btn) {
      btn.addEventListener('click', function () {
        if (v.paused) { v.play(); setIcon(true); }
        else { v.pause(); setIcon(false); }
      });
    }

    if ('IntersectionObserver' in window && !reduce && !saveData) {
      var vio = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          if (en.isIntersecting) { if (v.dataset.paused !== '1') v.play().catch(function () {}); }
          else v.pause();
        });
      }, { threshold: 0.15 });
      vio.observe(v);
      if (btn) btn.addEventListener('click', function () { v.dataset.paused = v.paused ? '1' : '0'; });
    }
  });

  /* 문의 유형 전환 */
  document.querySelectorAll('.ftype input').forEach(function (input) {
    input.addEventListener('change', function () {
      var type = input.value;
      document.querySelectorAll('.fgroup').forEach(function (g) {
        g.classList.toggle('on', g.dataset.for === type);
      });
    });
  });
  var params = new URLSearchParams(location.search);
  var preset = params.get('type');
  if (preset) {
    var target = document.querySelector('.ftype input[value="' + preset.replace(/"/g, '') + '"]');
    if (target) { target.checked = true; target.dispatchEvent(new Event('change')); }
  }

  /* 서버 연결 — 방문 집계, 회원 메뉴, 공지, 지점 상태 */
  var post = function (path, body) {
    return fetch('/api/' + path, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body), keepalive: true })
      .then(function (r) { return r.json(); });
  };
  var source = (function () {
    var v = '';
    try { v = sessionStorage.getItem('hs_source') || ''; } catch (e) {}
    if (v) return v;
    var utm = params.get('utm_source'), host = '';
    try { host = document.referrer ? new URL(document.referrer).hostname : ''; } catch (e) {}
    var known = [[/naver\./, '네이버'], [/google\./, '구글'], [/daum\.|kakao/, '다음·카카오'], [/bing\./, '빙'], [/instagram/, '인스타그램'], [/facebook/, '페이스북'],
      [/youtube/, '유튜브'], [/chatgpt|openai|perplexity|claude\.ai|gemini/, 'AI 검색'], [/hmkholdings/, 'HMK 홀딩스그룹'], [/hmkpartner/, 'HMK 파트너'], [/storage-orange/, '공유창고 오렌지']];
    if (utm) v = utm.slice(0, 40);
    else if (!host || host === location.hostname) v = '직접 방문';
    else { var k = known.find(function (x) { return x[0].test(host); }); v = k ? k[1] : host.replace(/^www\./, ''); }
    try { sessionStorage.setItem('hs_source', v); } catch (e) {}
    return v;
  })();
  var hit = function (kind) { return post('hit', { kind: kind, path: location.pathname, source: source }); };

  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a) return;
    var h = a.getAttribute('href');
    var kind = /storage-orange\.co\.kr/.test(h) ? 'orange' : /^tel:/.test(h) ? 'tel' : /^mailto:/.test(h) ? 'mail' : '';
    if (kind) hit(kind).catch(function () {});
  });

  var link = function (href, label) { var a = document.createElement('a'); a.href = href; a.textContent = label; return a; };
  hit('view').then(function (d) {
    if (!d.ok) throw 0;
    document.dispatchEvent(new CustomEvent('hs:state', { detail: d }));
    var menu = d.member ? [['/account/', '마이페이지']] : [['/account/login/', '로그인']].concat(d.signup ? [['/account/signup/', '회원가입']] : []);
    if (!d.member && !d.signup) menu = [];
    var tel = document.querySelector('.uwrap .u-tel'), body = document.querySelector('.dbody');
    menu.forEach(function (m) {
      if (tel) { var a = link(m[0], m[1]); a.className = 'u-acc'; tel.parentNode.insertBefore(a, tel); }
      if (body) { var s = document.createElement('div'); s.className = 'dsec'; var b = link(m[0], ''); b.className = 'dsolo'; b.appendChild(document.createElement('b')).textContent = m[1]; s.appendChild(b); body.appendChild(s); }
    });
    if (d.notice) {
      var n = d.notice.url ? link(d.notice.url, d.notice.text) : document.createElement('p');
      n.textContent = d.notice.text; n.className = 'notice-bar';
      document.querySelector('.drawer').insertAdjacentElement('afterend', n);
    }
    var ST = { open: ['오픈', 'st-live'], build: ['조성 중', 'st-build'], plan: ['계획', 'st-plan'] };
    (d.branches || []).forEach(function (x) {
      document.querySelectorAll('[data-branch="' + x.slug + '"] .st').forEach(function (el) { el.textContent = ST[x.status][0]; el.className = 'st ' + ST[x.status][1]; });
      var el = document.querySelector('[data-branch="' + x.slug + '"] [data-stage]');
      if (el && x.stage) el.textContent = x.stage + (x.basis ? ' (' + x.basis.replace('-', '.') + ' 기준)' : '');
    });
  }).catch(function () { document.dispatchEvent(new CustomEvent('hs:state', { detail: null })); });

  /* 문의 폼 */
  var form = document.querySelector('form[data-contact]');
  if (form) {
    var started = false;
    form.addEventListener('input', function () { if (!started) { started = true; hit('form').catch(function () {}); } });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var msg = form.querySelector('.form-msg'), btn = form.querySelector('button[type=submit]');
      var say = function (t, ok) { msg.textContent = t; msg.className = 'form-msg ' + (ok ? 'ok' : 'err'); };
      var agree = form.querySelector('#agree');
      if (!agree.checked) { say('개인정보 수집·이용에 동의해 주셔야 접수됩니다.'); agree.focus(); return; }
      var miss = Array.from(form.querySelectorAll('[required]')).find(function (x) { return !x.value.trim(); });
      if (miss) { say('필수 항목을 모두 입력해 주세요.'); miss.focus(); return; }
      var v = { agree: true, source: source, type: form.querySelector('[name=type]:checked').value };
      ['name', 'company', 'phone', 'email', 'msg', 'website'].forEach(function (k) { v[k] = form.elements[k] ? form.elements[k].value : ''; });
      form.querySelectorAll('.fgroup.on input,.fgroup.on select').forEach(function (x) { v[x.name] = x.value; });
      btn.disabled = true; say('보내고 있습니다…', true);
      post('inquiry', v).then(function (d) {
        if (!d.ok) { say(d.error === 'NO_DB' || d.error === 'SERVER' ? '지금은 온라인 접수가 어렵습니다. 대표전화 1555-5335 또는 hmkholdings@hmkholdings.com으로 연락해 주세요.' : d.message); return; }
        say('접수되었습니다' + (d.no ? ' (접수번호 ' + d.no + ')' : '') + '. 담당자가 확인한 뒤 연락드립니다.', true);
        form.reset();
        form.querySelector('[name=type]:checked').dispatchEvent(new Event('change'));
      }).catch(function () { say('전송하지 못했습니다. 대표전화 1555-5335 또는 hmkholdings@hmkholdings.com으로 연락해 주세요.'); })
        .then(function () { btn.disabled = false; });
    });
  }

  /* 연도 자동 표기 */
  document.querySelectorAll('[data-year]').forEach(function (el) {
    el.textContent = String(new Date().getFullYear());
  });
})();
