/* HMK 스토리지 관리자 */
(function () {
  'use strict';
  const $ = (s, r = document) => r.querySelector(s), esc = HS.esc, api = (p, b) => HS.api('admin/' + p, b);
  const TYPES = { partner: '스토리지 파트너십', vendor: '시공·공급', doc: '자료 요청', etc: '기타' };
  const STATUS = { new: ['신규', 'o'], contact: ['연락 중', 'y'], meeting: ['미팅', 'y'], hold: ['보류', ''], won: ['성사', 'g'], closed: ['종결', ''] };
  const CHANNEL = { web: '홈페이지', phone: '전화', visit: '방문', mail: '이메일', intro: '소개' };
  const ROLES = { super: '총괄 관리자', manager: '실무 담당', viewer: '열람' };
  const BR = { open: ['오픈', 'g'], build: ['조성 중', 'y'], plan: ['계획', ''] };
  const NAV = [['dashboard', 'KPI 대시보드', 1], ['inquiries', '문의 관리', 1], ['members', '회원 관리', 1], ['materials', '자료실', 1], ['branches', '지점·운영 실적', 1], ['settings', '설정', 2], ['team', '관리자 계정', 3]];
  const RANK = { viewer: 1, manager: 2, super: 3 };
  let S, month = HS.day(new Date().toISOString()).slice(0, 7).replace('.', '-');
  const can = n => RANK[S.me.role] >= n;
  const num = n => Math.round(n || 0).toLocaleString('ko-KR');
  const tag = ([t, c]) => `<span class="tag ${c}">${esc(t)}</span>`;
  const opt = (o, v) => Object.entries(o).map(([k, t]) => `<option value="${esc(k)}"${String(k) === String(v ?? '') ? ' selected' : ''}>${esc(Array.isArray(t) ? t[0] : t)}</option>`).join('');
  const admins = v => `<option value="">미배정</option>` + S.admins.map(a => `<option value="${a.id}"${a.id === v ? ' selected' : ''}>${esc(a.name)}${a.dept ? ' · ' + esc(a.dept) : ''}</option>`).join('');
  const toast = t => { const e = $('#toast'); e.textContent = t; e.className = 'on'; clearTimeout(toast.t); toast.t = setTimeout(() => e.className = '', 2600); };
  const inp = (n, l, v = '', a = '', w = '') => `<label class="${w}">${l}<input name="${n}" value="${esc(v)}" ${a}></label>`;
  const chk = (n, l, v) => `<label class="k w"><input type="checkbox" name="${n}"${v ? ' checked' : ''}>${l}</label>`;

  /* 폼 공통 */
  function form(f, fn) {
    if (!f) return;
    f.addEventListener('submit', async e => {
      e.preventDefault();
      const b = $('button[type=submit]', f), er = $('.err', f), v = {};
      f.querySelectorAll('[name]').forEach(x => v[x.name] = x.type === 'checkbox' ? x.checked : x.type === 'file' ? x.files[0] : x.value);
      b.disabled = true; er.textContent = '';
      try { await fn(v, f); } catch (x) { er.textContent = x.message; if (x.code === 'LOGIN') location.reload(); }
      b.disabled = false;
    });
  }
  const dlg = $('#dlg');
  function open(title, html) {
    dlg.innerHTML = `<div class="dh"><h1>${title}</h1><button type="button" class="x" aria-label="닫기">✕</button></div>${html}`;
    $('.x', dlg).onclick = () => dlg.close();
    if (!dlg.open) dlg.showModal();
    dlg.scrollTop = 0;
  }
  dlg.addEventListener('click', e => { if (e.target === dlg && e.offsetX < 0) dlg.close(); });
  dlg.addEventListener('close', () => { if (/^#inquiries\//.test(location.hash)) history.replaceState(null, '', '#inquiries'); });
  const done = t => { dlg.close(); toast(t); route(); };
  function showLink(title, text, url) {
    open(title, `<p>${text}</p><div class="copy"><input readonly value="${esc(url)}" aria-label="링크"><button type="button" class="btn p">복사</button></div><p class="muted" style="margin-top:12px">링크는 지금 한 번만 표시됩니다. 받는 사람에게만 전달해 주세요.</p>`);
    $('.copy button', dlg).onclick = async () => { const i = $('.copy input', dlg); i.select(); try { await navigator.clipboard.writeText(url); toast('링크를 복사했습니다'); } catch { toast('선택된 링크를 직접 복사해 주세요'); } };
  }
  async function csv(name, head, rows) {
    await api('export', { what: name, n: rows.length });
    const c = v => { v = String(v ?? ''); if (/^[=+\-@\t\r]/.test(v)) v = "'" + v; return '"' + v.replace(/"/g, '""') + '"'; };
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob(['\ufeff' + [head, ...rows].map(r => r.map(c).join(',')).join('\r\n')], { type: 'text/csv' }));
    a.download = `HMK스토리지_${name}_${HS.day(new Date().toISOString()).replace(/\./g, '')}.csv`; a.click();
  }

  /* 차트 */
  function bars(list, unit, fmt = num) {
    const W = 600, H = 190, top = 18, base = 164, max = Math.max(1, ...list.map(d => d.n || 0)), bw = W / list.length, w = Math.min(26, bw * .62), many = list.length > 8;
    return `<svg class="ch" viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(list.map(d => d.k + ' ' + (d.n == null ? '입력 없음' : fmt(d.n))).join(', '))}"><line class="g" x1="0" x2="${W}" y1="${base}" y2="${base}"/><line class="g" x1="0" x2="${W}" y1="${top}" y2="${top}"/>${many ? `<text x="0" y="${top - 5}">${fmt(max)}</text>` : ''}` +
      list.map((d, i) => {
        const x = i * bw + bw / 2, h = d.n ? Math.max(2, (d.n / max) * (base - top)) : 0, r = Math.min(4, h);
        return `<g data-tip="${esc(d.k)} · ${d.n == null ? '입력 없음' : fmt(d.n) + unit}"><rect class="hit" x="${i * bw}" y="0" width="${bw}" height="${base}"/>${h ? `<rect class="c" x="${x - w / 2}" y="${base - h}" width="${w}" height="${h}" rx="${r}"/>` : ''}${many ? '' : `<text x="${x}" y="${base - h - 6}" text-anchor="middle">${d.n == null ? '-' : fmt(d.n)}</text>`}${!many || (i % 5 === 0) ? `<text x="${x}" y="${H - 8}" text-anchor="middle">${esc(d.s || d.k)}</text>` : ''}</g>`;
      }).join('') + '</svg>';
  }
  const hbars = (list, empty) => { const m = Math.max(1, ...list.map(d => d.n)); return list.length ? list.map(d => `<div class="hb"><span title="${esc(d.k)}">${esc(d.k)}</span><span class="t"><i style="width:${d.n / m * 100}%"></i></span><b>${num(d.n)}</b></div>`).join('') : `<p class="empty">${empty}</p>`; };
  document.addEventListener('mousemove', e => {
    const g = e.target.closest?.('[data-tip]'), t = $('#tip'); t.hidden = !g;
    if (g) { t.textContent = g.dataset.tip; t.style.left = Math.min(e.clientX + 12, innerWidth - t.offsetWidth - 8) + 'px'; t.style.top = e.clientY - 38 + 'px'; }
  });

  /* ── 화면 ── */
  const V = {};
  const PATHS = { '/account/': '마이페이지', '/account/login/': '로그인', '/account/signup/': '회원가입', '/account/reset/': '비밀번호 설정', '/news/press/': '언론보도', '/': '홈', '/contact/': '문의하기', '/network/': '지점 네트워크', '/business/': '사업구조', '/business/process/': '조성 프로세스', '/business/market/': '시장과 제도', '/orange/': '오렌지 브랜드', '/orange/units/': '유닛과 공간', '/orange/aiot/': 'AIoT 운영', '/partners/affiliate/': '제휴 법인', '/partners/vendor/': '시공·공급 파트너', '/faq/': '자주 묻는 질문', '/news/': '뉴스룸', '/careers/': '채용', '/company/message/': '대표 인사말', '/company/organization/': '조직과 사람', '/company/location/': '오시는 길', '/company/vision/': '비전과 약속' };
  const METRICS = [
    ['visitors', '방문자', '명', '날짜별 방문자를 더한 수'], ['network', '지점 페이지 조회', '회', '지점 네트워크 조회'], ['orange', '오렌지 사이트 이동', '회', '고객 사이트로 이동한 클릭'], ['signups', '신규 회원', '명', '회원가입 완료'],
    ['inquiries', '문의 접수', '건', '홈페이지와 직접 등록 합계'], ['sla', '회신 기한 준수', '%', '기한 안에 첫 응대한 비율'], ['won', '성사', '건', '이달 접수된 문의 기준'], ['occupancy', '유닛 가동률', '%', '지점 운영 실적 기준'], ['revenue', '이용료 매출', '원', '지점 운영 실적 합계']];
  V.dashboard = async el => {
    const d = await api('dashboard?month=' + month), cur = d.months[5], prev = d.months[4], T = d.targets, t = d.todo;
    const fmt = (k, v) => v == null ? '-' : ['sla', 'occupancy'].includes(k) ? v.toFixed(1) : num(v);
    const tile = ([k, l, un, note]) => {
      const v = cur[k], p = prev[k], pct = ['sla', 'occupancy'].includes(k); let s = note;
      if (v != null && p != null && (v || p)) { const g = v - p; s = `지난달 ${fmt(k, p)}${un}` + (g ? ` (${g > 0 ? '+' : '−'}${fmt(k, Math.abs(g))}${pct ? '%p' : ''})` : ' (변동 없음)'); }
      const r = T[k] ? (v || 0) / T[k] * 100 : null;
      return `<div class="card kpi" title="${note}"><div class="l">${l}</div><div class="v">${fmt(k, v)}<small>${v == null ? '' : un}</small></div><div class="s">${s}</div>${r == null ? '' : `<div class="bar"><i style="width:${Math.min(100, r)}%"></i></div><div class="s">목표 ${num(T[k])}${un} 중 ${r.toFixed(0)}% 달성</div>`}</div>`;
    };
    const days = new Date(+month.slice(0, 4), +month.slice(5), 0).getDate(), dm = Object.fromEntries(d.daily.map(x => [x.d, x.n]));
    const daily = [...Array(days)].map((_, i) => { const k = month + '-' + String(i + 1).padStart(2, '0'); return { k: `${+month.slice(5)}월 ${i + 1}일`, s: i + 1, n: dm[k] || 0 }; });
    const series = k => d.months.map(m => ({ k: m.m, s: +m.m.slice(5) + '월', n: m[k] }));
    const steps = [['홈페이지 방문', cur.visitors], ['문의 페이지 방문', cur.contact], ['홈페이지 문의 접수', cur.web]];
    const todo = [['회신 기한 지남', t.late, 'late', 1], ['오늘까지 회신', t.today, 'today', 1], ['신규 문의', t.fresh, 'new'], ['담당자 미배정', t.free, 'free']];
    const guide = [[d.setup.signup, '회원가입 열기', '설정에서 켜면 홈페이지에 회원가입 메뉴가 나타납니다.', 'settings', 3], [d.setup.routing, '문의 담당자 자동 배정', '유형별 담당자를 정하면 접수 즉시 배정됩니다.', 'settings', 3], [d.sum.targets > 0, '이달 KPI 목표 입력', '목표를 넣으면 달성률이 표시됩니다.', '', 2], [d.sum.materials > 0, '자료실에 첫 자료 올리기', '법인 소개서, 유닛 사양서 등을 등록하세요.', 'materials', 2]].filter(g => !g[0] && can(g[4]));
    el.innerHTML = `<div class="head"><div><h1>KPI 대시보드</h1><p class="muted">방문 집계는 이 기능을 배포한 날부터 쌓입니다.</p></div><div class="acts"><input type="month" id="mon" value="${month}" aria-label="조회 월">${can(2) ? '<button class="btn p" id="goal">목표 설정</button>' : ''}</div></div>
      ${guide.length ? `<div class="card setup"><h2>먼저 해 두면 좋은 설정</h2><ul>${guide.map(g => `<li><span><b>${g[1]}</b><br><span class="muted">${g[2]}</span></span>${g[3] ? `<a class="link" href="#${g[3]}">바로 가기</a>` : '<button class="link" data-goal>바로 가기</button>'}</li>`).join('')}</ul></div>` : ''}
      <div class="card todo">${todo.map(x => `<a href="#inquiries?f=${x[2]}" class="${x[3] && x[1] ? 'hot' : ''}">${x[0]}<b>${num(x[1])}</b></a>`).join('')}</div>
      <div class="grid g4" style="margin-top:16px">${METRICS.slice(0, 4).map(tile).join('')}</div>
      <div class="grid ${'g4'}">${METRICS.slice(4, 7).map(tile).join('')}<div class="card kpi"><div class="l">첫 응대까지 평균</div><div class="v">${cur.hours == null ? '-' : cur.hours < 1 ? Math.max(1, Math.round(cur.hours * 60)) + '<small>분</small>' : cur.hours.toFixed(1) + '<small>시간</small>'}</div><div class="s">상태를 바꾸거나 답변을 저장한 시점 기준</div></div></div>
      <div class="grid g2"><div class="card"><h2>일별 방문자</h2>${bars(daily, '명')}</div><div class="card"><h2>월별 문의 접수</h2>${bars(series('inquiries'), '건')}</div></div>
      <div class="grid g3"><div class="card"><h2>방문에서 문의까지</h2>${steps.map((s, i) => `<div class="hb"><span>${s[0]}</span><span class="t"><i style="width:${cur.visitors ? Math.min(100, s[1] / cur.visitors * 100) : 0}%"></i></span><b>${num(s[1])}</b></div>${i && steps[i - 1][1] >= s[1] && s[1] ? `<p class="muted" style="text-align:right">앞 단계의 ${(s[1] / steps[i - 1][1] * 100).toFixed(1)}%</p>` : ''}`).join('')}<p class="muted" style="margin-top:10px">이달 접수 문의 중 미팅 이상 ${num(cur.meeting)}건, 성사 ${num(cur.won)}건 · 전화 클릭 ${num(cur.tel)}회</p></div>
        <div class="card"><h2>유입 경로<small>방문자</small></h2>${hbars(d.sources, '방문 기록이 아직 없습니다.')}</div><div class="card"><h2>많이 본 페이지<small>조회</small></h2>${hbars(d.pages.map(p => ({ k: PATHS[p.k] || p.k, n: p.n })), '방문 기록이 아직 없습니다.')}</div></div>
      <div class="grid g2"><div class="card"><h2>문의 유형</h2>${hbars(d.types, '이달 접수된 문의가 없습니다.')}</div><div class="card"><h2>담당자별 처리</h2>${d.staff.length ? `<div class="scroll"><table style="min-width:0"><tr><th>담당자<th class="n">접수<th class="n">완료<th class="n">기한 지남</tr>${d.staff.map(s => `<tr><td>${esc(s.k)}<td class="n">${s.n}<td class="n">${s.done}<td class="n">${s.late ? `<span class="tag r">${s.late}</span>` : 0}</tr>`).join('')}</table></div>` : '<p class="empty">이달 접수된 문의가 없습니다.</p>'}</div></div>
      <div class="head" style="margin:34px 0 14px"><div><h2 style="font-size:19px">지점 운영</h2><p class="muted">지점·운영 실적 메뉴에 입력한 월별 숫자를 합산합니다.</p></div><a class="link" href="#branches">실적 입력</a></div>
      <div class="grid g4">${METRICS.slice(7).map(tile).join('')}<div class="card kpi"><div class="l">신규 계약 / 해지</div><div class="v">${cur.started == null ? '-' : num(cur.started) + ' / ' + num(cur.ended)}</div><div class="s">이용 중 ${cur.used == null ? '-' : num(cur.used) + '개, 전체 ' + num(cur.units) + '개'}</div></div><div class="card kpi"><div class="l">유닛당 이용료</div><div class="v">${cur.used ? num(cur.revenue / cur.used) + '<small>원</small>' : '-'}</div><div class="s">이용료 매출 ÷ 이용 중 유닛 · 설비 알람 ${cur.alarms == null ? '-' : num(cur.alarms) + '건'}</div></div></div>
      <div class="grid g2"><div class="card"><h2>월별 가동률</h2>${bars(series('occupancy'), '%', v => v.toFixed(0))}</div><div class="card"><h2>월별 이용료 매출<small>만원</small></h2>${bars(series('revenue').map(x => ({ ...x, n: x.n == null ? null : x.n / 1e4 })), '만원')}</div></div>
      <div class="card"><h2>최근 6개월 표</h2><div class="scroll"><table><tr><th>월${METRICS.map(m => `<th class="n">${m[1]}`).join('')}</tr>${[...d.months].reverse().map(m => `<tr><td>${m.m}${METRICS.map(([k]) => `<td class="n">${fmt(k, m[k])}`).join('')}</tr>`).join('')}</table></div></div>
      <p class="muted" style="margin-top:14px">누적 회원 ${num(d.sum.members)}명(파트너 ${num(d.sum.partners)}명) · 이달 자료 받기 ${num(d.sum.downloads)}회</p>`;
    $('#mon').onchange = e => { if (e.target.value) { month = e.target.value; route(); } };
    const goal = () => {
      open(`${month} 목표`, `<form><div class="f">${METRICS.map(([k, l, un]) => inp(k, `${l} (${un})`, T[k] ?? '', 'type="number" min="0" step="any" inputmode="decimal"')).join('')}</div><p class="muted" style="margin-top:12px">비워 두면 목표 없이 실적만 표시합니다.</p><p class="err" role="alert"></p><div class="fa"><button class="btn p" type="submit">저장</button></div></form>`);
      form($('form', dlg), async v => { await api('targets', { month, values: v }); done('목표를 저장했습니다'); });
    };
    el.querySelectorAll('#goal,[data-goal]').forEach(b => b.onclick = goal);
  };

  const late = r => r.status === 'new' && r.due_at < new Date().toISOString();
  V.inquiries = async (el, id, q) => {
    const d = await api('inquiries'), rows = d.rows, today = HS.day(new Date().toISOString());
    const F = { '': '전체 상태', late: '회신 기한 지남', today: '오늘까지 회신', free: '담당자 미배정', mine: '내 담당', ...Object.fromEntries(Object.entries(STATUS).map(([k, v]) => [k, v[0]])) };
    el.innerHTML = `<div class="head"><div><h1>문의 관리</h1><p class="muted">회신 기한은 영업일 기준입니다. 파트너십·시공 3일, 자료·기타 2일.</p></div><div class="acts">${can(2) ? '<button class="btn" id="csv">엑셀 내려받기</button><button class="btn p" id="add">직접 등록</button>' : ''}</div></div>
      <div class="card"><div class="filters"><input id="s" type="search" placeholder="이름, 회사, 연락처, 내용 검색" aria-label="검색"><select id="fs" aria-label="상태">${opt(F, q.get('f'))}</select><select id="ft" aria-label="유형">${opt({ '': '전체 유형', ...TYPES })}</select></div><div class="scroll" id="list"></div></div>${d.total > rows.length ? '<p class="muted" style="margin-top:12px">최근 3,000건까지 표시합니다.</p>' : ''}`;
    let shown = [];
    const draw = () => {
      const s = $('#s').value.trim().toLowerCase(), f = $('#fs').value, t = $('#ft').value;
      shown = rows.filter(r => (!t || r.type === t) && (!s || [r.id, r.name, r.company, r.phone, r.email, r.message].join(' ').toLowerCase().includes(s)) &&
        (!f || (f === 'late' ? late(r) : f === 'today' ? r.status === 'new' && !late(r) && HS.day(r.due_at) === today : f === 'free' ? !r.assignee_id && !['won', 'closed'].includes(r.status) : f === 'mine' ? r.assignee_id === S.me.id : r.status === f)));
      $('#list').innerHTML = shown.length ? `<table><tr><th>번호<th>접수<th>유형<th>문의한 분<th>내용<th>담당<th>상태</tr>${shown.map(r => `<tr class="row" data-id="${r.id}" tabindex="0"><td>#${r.id}<td>${HS.day(r.created_at)}<span class="sub">${CHANNEL[r.channel]}</span><td>${TYPES[r.type]}<td>${esc(r.name)}<span class="sub">${esc(r.company || r.phone)}</span><td><span class="cut">${esc(r.message)}</span><td>${esc(r.assignee || '-')}<td>${tag(STATUS[r.status])}${late(r) ? ' <span class="tag r">기한 지남</span>' : r.status === 'new' ? `<span class="sub">${HS.day(r.due_at).slice(5)}까지</span>` : ''}</tr>`).join('')}</table>` : `<p class="empty">${rows.length ? '조건에 맞는 문의가 없습니다.' : '접수된 문의가 없습니다. 홈페이지 문의 폼으로 들어온 내용이 여기에 표시됩니다.'}</p>`;
    };
    draw(); ['s', 'fs', 'ft'].forEach(i => $('#' + i).oninput = draw);
    pick($('#list'), inquiry);
    if (id) inquiry(id);
    if (!can(2)) return;
    $('#csv').onclick = () => csv('문의', ['번호', '접수일', '경로', '유입', '유형', '성함', '회사', '연락처', '이메일', '내용', '추가 정보', '상태', '담당', '회신 기한', '첫 응대'], shown.map(r => [r.id, HS.day(r.created_at, 1), CHANNEL[r.channel], r.source, TYPES[r.type], r.name, r.company, r.phone, r.email, r.message, Object.entries(JSON.parse(r.detail)).map(x => x.join(': ')).join(' / '), STATUS[r.status][0], r.assignee, HS.day(r.due_at), r.first_response_at ? HS.day(r.first_response_at, 1) : ''])).catch(e => toast(e.message));
    $('#add').onclick = () => {
      open('문의 직접 등록', `<form><p class="muted" style="margin-bottom:14px">전화나 방문으로 받은 문의도 함께 등록하면 KPI에 반영됩니다. 연락처를 저장한다는 점을 문의한 분께 안내해 주세요.</p><div class="f"><label>접수 경로<select name="channel">${opt({ phone: '전화', visit: '방문', mail: '이메일', intro: '소개' })}</select></label><label>유형<select name="type">${opt(TYPES)}</select></label>${inp('name', '성함', '', 'required')}${inp('company', '회사·소속')}${inp('phone', '연락처', '', 'type="tel" required')}${inp('email', '이메일', '', 'type="email"')}<label class="w">내용<textarea name="msg" required></textarea></label></div><p class="err" role="alert"></p><div class="fa"><button class="btn p" type="submit">등록</button></div></form>`);
      form($('form', dlg), async v => { await api('inquiry/create', v); done('문의를 등록했습니다'); });
    };
  };
  function pick(box, fn) {
    const go = e => { const r = e.target.closest('[data-id]'); if (r && !e.target.closest('a,button')) fn(Number(r.dataset.id)); };
    box.addEventListener('click', go); box.addEventListener('keydown', e => { if (e.key === 'Enter') go(e); });
  }
  async function inquiry(id) {
    let d; try { d = await api('inquiry?id=' + id); } catch (e) { return toast(e.message); }
    const r = d.row, ed = can(2);
    open(`#${r.id} ${TYPES[r.type]}`, `<dl class="dl"><dt>성함<dd>${esc(r.name)}${r.company ? ' · ' + esc(r.company) : ''}${r.member_id ? ' <span class="tag">회원</span>' : ''}<dt>연락처<dd>${ed ? `<a href="tel:${esc(r.phone)}">${esc(r.phone)}</a>` : esc(r.phone)}<dt>이메일<dd>${r.email ? ed ? `<a href="mailto:${esc(r.email)}?subject=${encodeURIComponent('[HMK 스토리지] 문의 주신 내용에 답변드립니다')}">${esc(r.email)}</a>` : esc(r.email) : '-'}${Object.entries(JSON.parse(r.detail)).map(([k, v]) => `<dt>${esc(k)}<dd>${esc(v)}`).join('')}<dt>접수<dd>${HS.day(r.created_at, 1)} · ${CHANNEL[r.channel]}${r.source ? ' · ' + esc(r.source) : ''}<dt>회신 기한<dd>${HS.day(r.due_at)} ${r.first_response_at ? `<span class="tag ${r.first_response_at <= r.due_at ? 'g">기한 안에 응대' : 'r">기한 지나 응대'}</span>` : late(r) ? '<span class="tag r">기한 지남</span>' : ''}</dl><div class="msg">${esc(r.message)}</div>` +
      (ed ? `<form><div class="f"><label>진행 상태<select name="status">${opt(STATUS, r.status)}</select></label><label>담당자<select name="assignee_id">${admins(r.assignee_id)}</select></label><label class="w">내부 메모 추가<textarea name="note" placeholder="통화 내용, 다음 할 일 등. 회원에게 보이지 않습니다."></textarea></label>${r.member_id ? `<label class="w">회원에게 보이는 답변<textarea name="reply">${esc(r.reply || '')}</textarea><small>마이페이지에 표시됩니다. 메일은 따로 발송되지 않습니다.</small></label>` : ''}</div><p class="err" role="alert"></p><div class="fa"><button class="btn p" type="submit">저장</button>${can(3) ? '<button type="button" class="btn d" id="del">삭제</button>' : ''}</div></form>` : '') +
      (d.logs.length ? `<div class="logs"><h2>처리 기록</h2><ul>${d.logs.map(l => `<li><span>${HS.day(l.at, 1)} · ${esc(l.admin_name)}</span>${esc(l.body)}</li>`).join('')}</ul></div>` : ''));
    if (!ed) return;
    form($('form', dlg), async v => { await api('inquiry/update', { ...v, id: r.id }); done('저장했습니다'); });
    const x = $('#del', dlg); if (x) x.onclick = async () => { if (confirm('이 문의와 처리 기록을 삭제할까요? 되돌릴 수 없습니다.')) try { await api('inquiry/delete', { id: r.id }); done('삭제했습니다'); } catch (e) { toast(e.message); } };
  }

  V.members = async el => {
    const { rows } = await api('members'); let shown = rows;
    const G = { member: ['일반', ''], partner: ['파트너', 'o'] }, ST = { active: ['이용 중', 'g'], blocked: ['중지', 'r'] };
    el.innerHTML = `<div class="head"><div><h1>회원 관리</h1><p class="muted">파트너 등급으로 바꾸면 파트너 전용 자료를 볼 수 있습니다.</p></div>${can(2) ? '<div class="acts"><button class="btn" id="csv">엑셀 내려받기</button></div>' : ''}</div><div class="card"><div class="filters"><input id="s" type="search" placeholder="이름, 회사, 이메일, 연락처 검색" aria-label="검색"><select id="fg" aria-label="등급">${opt({ '': '전체 등급', ...G })}</select><select id="fk" aria-label="유형">${opt({ '': '전체 유형', partner: '제휴 파트너', vendor: '시공·공급사', company: '기업·기관', person: '개인' })}</select></div><div class="scroll" id="list"></div></div>`;
    const draw = () => {
      const s = $('#s').value.trim().toLowerCase(), g = $('#fg').value, k = $('#fk').value;
      shown = rows.filter(r => (!g || r.grade === g) && (!k || r.kind === k) && (!s || [r.name, r.company, r.email, r.phone].join(' ').toLowerCase().includes(s)));
      $('#list').innerHTML = shown.length ? `<table><tr><th>성함<th>이메일·연락처<th>유형<th>등급<th>상태<th class="n">문의<th class="n">자료<th>가입<th>최근 로그인</tr>${shown.map(r => `<tr class="row" tabindex="0" data-id="${r.id}"><td>${esc(r.name)}<span class="sub">${esc(r.company || '')}</span><td>${esc(r.email)}<span class="sub">${esc(r.phone)}</span><td>${esc(r.kindName)}<td>${tag(G[r.grade])}<td>${tag(ST[r.status])}<td class="n">${r.inquiries}<td class="n">${r.downloads}<td>${HS.day(r.created_at)}<td>${HS.day(r.last_login)}</tr>`).join('')}</table>` : `<p class="empty">${rows.length ? '조건에 맞는 회원이 없습니다.' : '가입한 회원이 없습니다. 설정에서 회원가입을 열면 홈페이지에 메뉴가 표시됩니다.'}</p>`;
    };
    draw(); ['s', 'fg', 'fk'].forEach(i => $('#' + i).oninput = draw);
    if (!can(2)) return;
    $('#csv').onclick = () => csv('회원', ['이메일', '성함', '연락처', '회사', '유형', '등급', '상태', '소식 수신', '가입일'], shown.map(r => [r.email, r.name, r.phone, r.company, r.kindName, G[r.grade][0], ST[r.status][0], r.marketing_at ? '동의' : '미동의', HS.day(r.created_at)])).catch(e => toast(e.message));
    pick($('#list'), id => {
      const r = rows.find(x => x.id === id);
      open(esc(r.name), `<dl class="dl"><dt>이메일<dd>${esc(r.email)}<dt>연락처<dd>${esc(r.phone)}<dt>회사·소속<dd>${esc(r.company || '-')}<dt>유형<dd>${esc(r.kindName)}<dt>소식 수신<dd>${r.marketing_at ? HS.day(r.marketing_at) + ' 동의' : '미동의'}<dt>약관 동의<dd>${HS.day(r.agreed_at, 1)}</dl><form><div class="f"><label>등급<select name="grade">${opt(G, r.grade)}</select></label><label>이용 상태<select name="status">${opt(ST, r.status)}</select></label><label class="w">내부 메모<textarea name="memo">${esc(r.memo || '')}</textarea></label></div><p class="err" role="alert"></p><div class="fa"><button class="btn p" type="submit">저장</button><button type="button" class="btn" id="rs">비밀번호 재설정 링크</button>${can(3) ? '<button type="button" class="btn d" id="del">삭제</button>' : ''}</div></form>`);
      form($('form', dlg), async v => { await api('member/update', { ...v, id }); done('저장했습니다'); });
      $('#rs', dlg).onclick = async () => { if (confirm('회원 본인이 맞는지 확인하셨나요? 이 링크를 받은 사람은 비밀번호를 바꿀 수 있습니다.')) try { showLink('재설정 링크', '24시간 동안 유효합니다.', (await api('member/reset', { id })).url); } catch (e) { toast(e.message); } };
      const x = $('#del', dlg); if (x) x.onclick = async () => { if (confirm('회원 정보를 삭제할까요? 되돌릴 수 없습니다.')) try { await api('member/delete', { id }); done('삭제했습니다'); } catch (e) { toast(e.message); } };
    });
  };

  V.materials = async el => {
    const { rows } = await api('materials'), L = { member: '회원 전체', partner: '파트너 전용' };
    el.innerHTML = `<div class="head"><div><h1>자료실</h1><p class="muted">공개한 자료는 로그인한 회원의 마이페이지에 표시됩니다.</p></div>${can(2) ? '<button class="btn p" id="add">자료 등록</button>' : ''}</div><div class="card"><div class="scroll" style="margin-top:-22px" id="list">${rows.length ? `<table><tr><th>자료<th>형식<th>공개 범위<th>상태<th class="n">받은 횟수<th>수정일</tr>${rows.map(r => `<tr class="row" tabindex="0" data-id="${r.id}"><td><b>${esc(r.title)}</b><span class="sub">${esc(r.summary || '')}</span><td>${r.url ? '링크' : r.file_name ? esc(r.file_name) + `<span class="sub">${HS.size(r.file_size)}</span>` : '파일 없음'}<td>${L[r.level]}<td>${tag(r.published ? ['공개', 'g'] : ['비공개', ''])}<td class="n">${r.downloads}<td>${HS.day(r.updated_at)}</tr>`).join('')}</table>` : '<p class="empty">등록한 자료가 없습니다. 법인 소개서나 유닛 시공 사양서부터 올려 보세요.</p>'}</div></div>`;
    if (!can(2)) return;
    const edit = r => {
      open(r ? '자료 수정' : '자료 등록', `<form><div class="f">${inp('title', '자료 이름', r?.title, 'required', 'w')}<label class="w">설명<textarea name="summary">${esc(r?.summary || '')}</textarea></label><label class="w">파일 (10MB까지)<input type="file" name="file"><small>${r?.file_name ? '현재 파일: ' + esc(r.file_name) + '. 새 파일을 고르면 바뀝니다.' : 'PDF, 이미지, 문서 등을 올릴 수 있습니다.'}</small></label>${inp('url', '또는 링크', r?.url, 'placeholder="https://"', 'w')}<label>공개 범위<select name="level">${opt(L, r?.level)}</select></label><div></div>${chk('published', '회원에게 공개', r ? r.published : true)}</div><p class="muted" style="margin-top:10px">투자 권유로 읽힐 수 있는 자료는 이 홈페이지에 올리지 마세요.</p><p class="err" role="alert"></p><div class="fa"><button class="btn p" type="submit">저장</button>${r && (r.parts || r.url) ? '<button type="button" class="btn" id="get">열어 보기</button>' : ''}${r ? '<button type="button" class="btn d" id="del">삭제</button>' : ''}</div></form>`);
      let id = r?.id;
      form($('form', dlg), async (v, f) => {
        const file = v.file, b = $('button[type=submit]', f); delete v.file;
        if (file && file.size > 10485760) throw new Error('파일은 10MB까지 올릴 수 있습니다. 더 큰 파일은 링크로 등록해 주세요.');
        if (file && !file.size) throw new Error('빈 파일입니다. 다른 파일을 골라 주세요.');
        if (!file && v.published && !v.url && !r?.parts) throw new Error('파일을 올리거나 링크를 입력해 주세요.');
        id = (await api('material/save', { ...v, id, published: file && !r?.parts && !v.url ? false : v.published })).id;
        if (file) {
          const buf = new Uint8Array(await file.arrayBuffer()), step = 720000, n = Math.ceil(buf.length / step);
          for (let i = 0; i < n; i++) {
            b.textContent = `올리는 중 ${i + 1}/${n}`;
            let bin = ''; const p = buf.subarray(i * step, (i + 1) * step);
            for (let j = 0; j < p.length; j += 32768) bin += String.fromCharCode.apply(null, p.subarray(j, j + 32768));
            try { await api('material/part', { id, n: i, data: btoa(bin) }); } catch (e) { b.textContent = '저장'; throw e; }
          }
          await api('material/part', { id, n: -1, parts: n, name: file.name, type: file.type, size: file.size, published: v.published });
        }
        done('자료를 저장했습니다');
      });
      const g = $('#get', dlg), x = $('#del', dlg);
      if (g) g.onclick = () => HS.download('admin/material/file', id).catch(e => toast(e.message));
      if (x) x.onclick = async () => { if (confirm('이 자료를 삭제할까요?')) try { await api('material/delete', { id }); done('삭제했습니다'); } catch (e) { toast(e.message); } };
    };
    $('#add').onclick = () => edit(); pick($('#list'), id => edit(rows.find(r => r.id === id)));
  };

  V.branches = async el => {
    const { rows, months } = await api('branches'), name = Object.fromEntries(rows.map(r => [r.id, r.name]));
    el.innerHTML = `<div class="head"><div><h1>지점·운영 실적</h1><p class="muted">기존 세 지점의 상태를 저장하면 홈페이지 메인과 지점 네트워크에 바로 반영됩니다.</p></div>${can(2) ? '<div class="acts"><button class="btn" id="addb">지점 추가</button><button class="btn p" id="addm">월 실적 입력</button></div>' : ''}</div>
      <div class="grid g3" id="bl">${rows.map(r => { const m = months.find(x => x.branch_id === r.id); return `<div class="card"${can(2) ? ` data-id="${r.id}" tabindex="0" style="cursor:pointer"` : ''}><h2>${esc(r.name)}</h2><p>${tag(BR[r.status])} ${r.slug ? '' : '<span class="tag">내부 관리용</span>'}</p><p style="margin-top:8px">${esc(r.stage || '')}</p><p class="muted" style="margin-top:8px">${r.basis ? r.basis + ' 기준 · ' : ''}${m ? `${m.month} 가동률 ${(m.used / m.units * 100).toFixed(1)}%` : '입력한 운영 실적 없음'}</p></div>`; }).join('')}</div>
      <div class="card"><h2>월별 운영 실적</h2><div class="scroll" id="ml">${months.length ? `<table><tr><th>월<th>지점<th class="n">가동률<th class="n">이용/전체<th class="n">신규<th class="n">해지<th class="n">이용료 매출<th class="n">설비 알람<th>메모</tr>${months.map((m, i) => `<tr class="${can(2) ? 'row' : ''}" tabindex="0" data-id="${i}"><td>${m.month}<td>${esc(name[m.branch_id])}<td class="n">${(m.used / m.units * 100).toFixed(1)}%<td class="n">${num(m.used)}/${num(m.units)}<td class="n">${num(m.started)}<td class="n">${num(m.ended)}<td class="n">${num(m.revenue)}원<td class="n">${num(m.alarms)}<td><span class="cut">${esc(m.memo || '')}</span></tr>`).join('')}</table>` : '<p class="empty">입력한 실적이 없습니다. 지점이 문을 열면 매달 한 번 입력해 주세요.</p>'}</div></div>`;
    if (!can(2)) return;
    const branch = r => {
      open(r ? esc(r.name) : '지점 추가', `<form><div class="f">${inp('name', '지점 이름', r?.name, 'required', 'w')}<label>상태<select name="status">${opt(BR, r?.status || 'plan')}</select></label>${inp('basis', '기준 월', r?.basis || month, 'type="month"')}${inp('stage', '현재 단계', r?.stage, 'placeholder="예) 유닛 시공 진행"', 'w')}${inp('units', '전체 유닛 수', r?.units || 0, 'type="number" min="0"')}</div><p class="muted" style="margin-top:12px">${r?.slug ? '상태, 현재 단계, 기준 월이 홈페이지에 표시됩니다. 실제 진행 상태만 입력해 주세요.' : '추가한 지점은 실적 관리에만 쓰이며 홈페이지에는 표시되지 않습니다.'}</p><p class="err" role="alert"></p><div class="fa"><button class="btn p" type="submit">저장</button>${r && !r.slug && can(3) ? '<button type="button" class="btn d" id="del">삭제</button>' : ''}</div></form>`);
      form($('form', dlg), async v => { await api('branch/save', { ...v, id: r?.id }); done('저장했습니다'); });
      const x = $('#del', dlg); if (x) x.onclick = async () => { if (confirm('지점과 입력한 실적을 모두 삭제할까요?')) try { await api('branch/delete', { id: r.id }); done('삭제했습니다'); } catch (e) { toast(e.message); } };
    };
    const perf = m => {
      open(m ? `${esc(name[m.branch_id])} ${m.month}` : '월 실적 입력', `<form><div class="f"><label>지점<select name="branch_id">${opt(name, m?.branch_id)}</select></label>${inp('month', '월', m?.month || month, 'type="month" required')}${[['units', '전체 유닛 수'], ['used', '월말 이용 중 유닛'], ['started', '신규 계약'], ['ended', '해지'], ['revenue', '이용료 매출 (원)'], ['alarms', '설비 알람 건수']].map(([k, l]) => inp(k, l, m?.[k] ?? '', 'type="number" min="0" inputmode="numeric"')).join('')}<label class="w">메모<textarea name="memo">${esc(m?.memo || '')}</textarea></label></div><p class="muted" style="margin-top:10px">같은 지점과 월로 저장하면 기존 숫자를 바꿉니다.</p><p class="err" role="alert"></p><div class="fa"><button class="btn p" type="submit">저장</button>${m ? '<button type="button" class="btn d" id="del">삭제</button>' : ''}</div></form>`);
      const f = $('form', dlg), fill = () => { const b = rows.find(r => r.id === +f.elements.branch_id.value); if (!m && b.units) f.elements.units.value = b.units; };
      fill(); f.elements.branch_id.onchange = fill;
      if (m) f.querySelectorAll('[name=branch_id],[name=month]').forEach(x => x.disabled = true);
      form(f, async v => { await api('branch/month', v); done('실적을 저장했습니다'); });
      const x = $('#del', dlg); if (x) x.onclick = async () => { if (confirm('이 달의 실적을 삭제할까요?')) try { await api('branch/month', { branch_id: m.branch_id, month: m.month, remove: true }); done('삭제했습니다'); } catch (e) { toast(e.message); } };
    };
    $('#addb').onclick = () => branch(); $('#addm').onclick = () => perf();
    pick($('#bl'), id => branch(rows.find(r => r.id === id))); pick($('#ml'), i => perf(months[i]));
  };

  V.settings = async el => {
    const { settings: s, expired } = await api('settings'), dis = can(3) ? '' : 'disabled';
    const save = '<p class="err" role="alert"></p>' + (can(3) ? '<div class="fa"><button class="btn p" type="submit">저장</button></div>' : '');
    el.innerHTML = `<div class="head"><div><h1>설정</h1>${can(3) ? '' : '<p class="muted">총괄 관리자만 바꿀 수 있습니다.</p>'}</div></div><div class="grid g2">
      <div class="card"><h2>회원가입</h2><p>${tag(s.signup_open ? ['열림', 'g'] : ['닫힘', ''])} ${s.signup_open ? '홈페이지에 로그인·회원가입 메뉴가 표시됩니다.' : '홈페이지에 회원 메뉴가 표시되지 않습니다.'}</p><p class="muted" style="margin-top:8px">바뀐 개인정보처리방침의 시행일은 2026년 12월 30일입니다. 그날부터 여는 것을 권합니다.</p>${can(3) ? `<div class="fa"><button class="btn ${s.signup_open ? '' : 'o'}" id="sw">${s.signup_open ? '회원가입 닫기' : '회원가입 열기'}</button></div>` : ''}</div>
      <div class="card"><h2>공지 띠</h2><form id="fn"><div class="f">${inp('text', '문구 (120자까지)', s.notice.text, dis + ' maxlength="120"', 'w')}${inp('url', '누르면 이동할 주소 (선택)', s.notice.url, dis + ' placeholder="/news/"', 'w')}${chk('on', '모든 페이지 위쪽에 표시', s.notice.on)}</div>${save}</form></div>
      <div class="card"><h2>문의 담당자 자동 배정</h2><form id="fr"><div class="f">${Object.entries(TYPES).map(([k, l]) => `<label>${l}<select name="${k}" ${dis}>${admins(s.routing[k])}</select></label>`).join('')}</div>${save}</form></div>
      <div class="card"><h2>휴무일</h2><form id="fh"><label class="muted">회신 기한을 계산할 때 주말과 함께 제외합니다. 공휴일을 한 줄에 하나씩 적어 주세요.<textarea name="h" placeholder="2027-01-01" ${dis}>${esc(s.holidays.join('\n'))}</textarea></label>${save}</form></div>
      <div class="card"><h2>이메일 알림</h2><p>${tag(S.mailReady ? ['연결됨', 'g'] : ['연결 안 됨', ''])}</p><p class="muted" style="margin-top:8px">${S.mailReady ? '새 문의 알림과 회원 비밀번호 재설정 메일이 발송됩니다.' : '연결 전에도 문의는 모두 저장됩니다. 연결 방법은 저장소의 README에 적어 두었습니다.'}</p></div>
      <div class="card"><h2>개인정보 파기</h2><p>처리 완료 후 3년이 지난 문의 <b>${num(expired)}건</b></p><p class="muted" style="margin-top:8px">개인정보처리방침에 정한 보관기간입니다. 파기하면 되돌릴 수 없습니다.</p>${can(3) && expired ? '<div class="fa"><button class="btn d" style="margin:0" id="pg">파기하기</button></div>' : ''}</div></div>`;
    if (!can(3)) return;
    const put = async (b, t) => { await api('settings', b); toast(t); route(); };
    $('#sw').onclick = () => { if (s.signup_open || confirm('홈페이지에 회원가입 메뉴를 표시할까요?')) put({ signup_open: !s.signup_open }, s.signup_open ? '회원가입을 닫았습니다' : '회원가입을 열었습니다').catch(e => toast(e.message)); };
    form($('#fn'), v => put({ notice: v }, '공지를 저장했습니다')); form($('#fr'), v => put({ routing: v }, '담당자를 저장했습니다')); form($('#fh'), v => put({ holidays: v.h.split(/\s+/) }, '휴무일을 저장했습니다'));
    if ($('#pg')) $('#pg').onclick = async () => { if (confirm(`${expired}건을 완전히 삭제할까요?`)) try { toast((await api('purge', {})).n + '건을 파기했습니다'); route(); } catch (e) { toast(e.message); } };
  };

  V.team = async el => {
    const [{ rows }, a] = await Promise.all([api('admins'), api('audits')]);
    el.innerHTML = `<div class="head"><div><h1>관리자 계정</h1><p class="muted">총괄: 전체 / 실무: 문의·회원·자료·실적 처리 / 열람: 개인정보를 가린 상태로 보기</p></div><button class="btn p" id="add">관리자 추가</button></div>
      <div class="card"><div class="scroll" style="margin-top:-22px" id="list"><table><tr><th>이름<th>이메일<th>부서<th>권한<th>상태<th>최근 로그인</tr>${rows.map(r => `<tr class="row" tabindex="0" data-id="${r.id}"><td>${esc(r.name)}<td>${esc(r.email)}<td>${esc(r.dept || '-')}<td>${ROLES[r.role]}<td>${tag(r.active ? ['사용', 'g'] : ['중지', 'r'])}<td>${r.last_login ? HS.day(r.last_login, 1) : '-'}</tr>`).join('')}</table></div></div>
      <div class="card"><h2>활동 기록<small>최근 300건</small></h2><div class="scroll"><table style="min-width:520px"><tr><th>시각<th>관리자<th>작업<th>대상</tr>${a.rows.map(r => `<tr><td>${HS.day(r.at, 1)}<td>${esc(r.admin_name)}<td>${esc(r.action)}<td>${esc(r.target || '')}</tr>`).join('')}</table></div></div>`;
    const edit = r => {
      open(r ? '관리자 수정' : '관리자 추가', `<form><div class="f">${r ? '' : inp('email', '이메일', '', 'type="email" required', 'w')}${inp('name', '이름', r?.name, 'required')}${inp('dept', '부서', r?.dept)}<label class="w">권한<select name="role">${opt(ROLES, r?.role || 'manager')}</select></label>${r ? chk('active', '사용 (끄면 바로 로그아웃됩니다)', r.active) : ''}</div><p class="err" role="alert"></p><div class="fa"><button class="btn p" type="submit">${r ? '저장' : '추가하고 링크 받기'}</button>${r ? '<button type="button" class="btn" id="rs">비밀번호 설정 링크</button>' : ''}</div></form>`);
      form($('form', dlg), async v => { const d = await api('admin/save', { ...v, id: r?.id }); if (r) return done('저장했습니다'); await route(); showLink('비밀번호 설정 링크', `${esc(v.name)}님께 이 링크를 전달해 주세요. 72시간 안에 비밀번호를 정하면 로그인할 수 있습니다.`, d.url); });
      if (r) $('#rs', dlg).onclick = async () => { try { showLink('비밀번호 설정 링크', '72시간 동안 유효합니다.', (await api('admin/reset', { id: r.id })).url); } catch (e) { toast(e.message); } };
    };
    $('#add').onclick = () => edit(); pick($('#list'), id => edit(rows.find(r => r.id === id)));
  };

  /* 이동 */
  let seq = 0;
  async function route() {
    const [p, qs] = location.hash.slice(1).split('?'), [name, id] = p.split('/');
    const n = NAV.find(x => x[0] === name && can(x[2])) || NAV[0], me = ++seq;
    S = await HS.api('admin/state').catch(() => S);
    if (!S.me) return gate();
    if (me !== seq) return;
    $('#nav').innerHTML = NAV.filter(x => can(x[2])).map(x => `<a href="#${x[0]}"${x === n ? ' class="on" aria-current="page"' : ''}>${x[1]}</a>`).join('');
    const el = document.createElement('div'), view = $('#view');
    if (view.dataset.n !== n[0]) { view.innerHTML = '<p class="muted">불러오고 있습니다…</p>'; scrollTo(0, 0); }
    view.dataset.n = n[0];
    const old = [...view.childNodes]; view.append(el); el.style.display = 'contents';
    old.forEach(x => x.remove());
    try { await V[n[0]](el, id && Number(id), new URLSearchParams(qs)); }
    catch (e) { if (me !== seq) return; if (e.code === 'LOGIN') return location.reload(); el.innerHTML = `<div class="card empty">${esc(e.message)}<br><br><button class="btn" onclick="location.reload()">다시 불러오기</button></div>`; }
  }
  addEventListener('hashchange', () => { if (S && S.me) route(); });

  /* 로그인 */
  async function gate(recover) {
    $('#app').hidden = true; $('#gate').hidden = false;
    const g = $('#gate-body');
    try { S = await HS.api('admin/state'); } catch (e) {
      g.innerHTML = e.code === 'NO_DB' ? '<h1>데이터베이스 연결이 필요합니다</h1><ol><li>Cloudflare에서 D1 데이터베이스 <b>hmk-storage</b>를 만듭니다.</li><li>Pages 프로젝트의 Settings → Bindings에 이름 <b>DB</b>로 연결합니다.</li><li>Variables and Secrets에 <b>SETUP_KEY</b>를 12자 이상으로 등록합니다.</li><li>Deployments에서 다시 배포한 뒤 이 화면을 새로고침합니다.</li></ol>' : `<h1>연결하지 못했습니다</h1><p class="muted">${esc(e.message)}</p>`;
      return;
    }
    if (S.me) { $('#gate').hidden = true; $('#app').hidden = false; $('#who').textContent = S.me.name; $('#who-role').textContent = ROLES[S.me.role]; return route(); }
    const pw = `<label class="w">비밀번호<input type="password" name="pw" required autocomplete="new-password"><small>10자 이상, 글자와 숫자(또는 기호)를 섞어 주세요.</small></label><label class="w">비밀번호 확인<input type="password" name="pw2" required autocomplete="new-password"></label>`;
    if (S.needSetup || recover) {
      g.innerHTML = `<h1>${recover ? '총괄 관리자 비밀번호 복구' : '첫 관리자 만들기'}</h1><p class="muted">${S.keyReady ? 'Cloudflare에 등록한 SETUP_KEY를 입력해 주세요.' : 'Cloudflare Pages의 Variables and Secrets에 SETUP_KEY(12자 이상)를 등록하고 다시 배포해 주세요.'}</p><form><div class="f"><label class="w">설정 키<input type="password" name="setup" required autocomplete="off"></label>${recover ? '' : inp('name', '이름', '', 'required') + inp('dept', '부서')}${inp('email', '이메일', '', 'type="email" required autocomplete="username"', 'w')}${pw}</div><p class="err" role="alert"></p><div class="fa"><button class="btn o" type="submit">${recover ? '비밀번호 바꾸기' : '만들고 시작하기'}</button></div></form>`;
      form($('form', g), async v => { const w = HS.weak(v.pw); if (w) throw new Error(w); if (v.pw !== v.pw2) throw new Error('비밀번호 확인이 일치하지 않습니다.'); await api('setup', { setup: v.setup, name: v.name, dept: v.dept, email: v.email, key: await HS.key(v.email, v.pw) }); await gate(); });
    } else {
      g.innerHTML = `<h1>관리자 로그인</h1><form><div class="f">${inp('email', '이메일', '', 'type="email" required autocomplete="username"', 'w')}<label class="w">비밀번호<input type="password" name="pw" required autocomplete="current-password"></label></div><p class="err" role="alert"></p><div class="fa"><button class="btn o" type="submit">로그인</button></div></form><p class="muted" style="margin-top:18px">비밀번호를 잊으셨다면 총괄 관리자에게 설정 링크를 요청하세요. <button type="button" class="link" id="rc">총괄 관리자 복구</button></p>`;
      form($('form', g), async v => { await api('login', { email: v.email, key: await HS.key(v.email, v.pw) }); await gate(); });
      $('#rc').onclick = () => gate(true);
    }
  }
  $('#logout').onclick = async () => { await api('logout', {}).catch(() => {}); location.hash = ''; location.reload(); };
  $('#my-pw').onclick = () => {
    open('비밀번호 변경', `<form><div class="f"><label class="w">현재 비밀번호<input type="password" name="old" required autocomplete="current-password"></label><label class="w">새 비밀번호<input type="password" name="pw" required autocomplete="new-password"></label><label class="w">새 비밀번호 확인<input type="password" name="pw2" required autocomplete="new-password"></label></div><p class="err" role="alert"></p><div class="fa"><button class="btn p" type="submit">변경</button></div></form>`);
    form($('form', dlg), async v => { const w = HS.weak(v.pw); if (w) throw new Error(w); if (v.pw !== v.pw2) throw new Error('비밀번호 확인이 일치하지 않습니다.'); await api('password', { old: await HS.key(S.me.email, v.old), key: await HS.key(S.me.email, v.pw) }); done('비밀번호를 바꿨습니다'); });
  };
  gate();
})();
