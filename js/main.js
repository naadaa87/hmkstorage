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

  /* 문의 폼 — 접수 채널 안내 */
  var form = document.querySelector('form[data-contact]');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var msg = form.querySelector('.form-msg');
      var agree = form.querySelector('#agree');
      if (agree && !agree.checked) {
        if (msg) { msg.textContent = '개인정보 수집·이용에 동의해 주셔야 접수됩니다.'; msg.className = 'form-msg err'; }
        agree.focus();
        return;
      }
      var required = form.querySelectorAll('[required]');
      for (var i = 0; i < required.length; i++) {
        if (!required[i].value.trim()) {
          if (msg) { msg.textContent = '필수 항목을 모두 입력해 주세요.'; msg.className = 'form-msg err'; }
          required[i].focus();
          return;
        }
      }
      if (msg) {
        msg.textContent = '접수되었습니다. 영업일 기준 2일 이내에 담당자가 연락드립니다.';
        msg.className = 'form-msg ok';
      }
      form.reset();
      document.querySelectorAll('.fgroup').forEach(function (g) { g.classList.remove('on'); });
    });
  }

  /* 연도 자동 표기 */
  document.querySelectorAll('[data-year]').forEach(function (el) {
    el.textContent = String(new Date().getFullYear());
  });
})();
