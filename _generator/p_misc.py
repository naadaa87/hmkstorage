# -*- coding: utf-8 -*-
from base import (page, crumbs, phero, cta, ARR, EXT, TEL, EMAIL, ADDR, CEO,
                  BIZNO, LEGAL_NAME, ORANGE_URL, GROUP_URL)

# ---------------------------------------------------------------- 뉴스룸
POSTS = [
    ("법인 소식", "2026.08.20", "HMK 스토리지 법인 홈페이지를 새로 열었습니다",
     "사업 소개와 파트너십 문의 창구를 한곳으로 정리했습니다. 고객 예약과 이용은 기존과 같이 공유창고 오렌지 사이트에서 진행됩니다."),
    ("자산", "2026.08.12", "일산 엠시티타워 공유창고 조성에 들어갔습니다",
     "그룹이 확보한 복합 상가를 무인 보관 시설로 조성합니다. 주거 세대와 오피스 입주사의 수요를 함께 고려해 유닛을 구성합니다."),
    ("제도", "2026.07.28", "공유보관시설, 무엇이 달라졌나",
     "2025년 8월 건축법 시행령 개정으로 공유보관시설이 제2종 근린생활시설에 명시됐습니다. 설치 기준과 면적 요건을 정리했습니다."),
    ("시설", "2026.07.15", "유닛 시공 사양을 표준화했습니다",
     "900mm 모듈을 기준으로 1단·2단·3단 구성을 확정하고, 조명과 잠금장치 사양을 전 지점 동일하게 맞췄습니다."),
    ("파트너", "2026.06.30", "시공·공급 협력사를 모집합니다",
     "유닛 구조물, 전기·소방, IoT 장비, 공조 분야에서 함께할 파트너를 찾고 있습니다. 등록 절차를 안내드립니다."),
    ("운영", "2026.06.10", "무인 관제 시스템 시범 운영을 시작했습니다",
     "출입통제와 환경제어, 영상 관제를 하나의 화면에서 관리하는 체계를 시범 적용하고 있습니다."),
]

NEWS = crumbs([(None, "뉴스룸")]) + phero(
    "NEWSROOM", "뉴스룸",
    "법인과 브랜드, 지점 조성에 관한 소식입니다."
) + '''
<section class="sec">
  <div class="wrap">
    <div class="grid g3">''' + "".join(
    f'''<article class="post-card rv"><div class="post-meta"><span class="post-cat">{c}</span><span class="post-date">{d}</span></div>
      <h3>{t}</h3><p>{b}</p></article>''' for c, d, t, b in POSTS) + '''</div>
    <div class="note-plain rv" style="margin-top:32px">보도자료 및 취재 문의는 <a href="mailto:''' + EMAIL + '''" style="color:var(--orange-deep);font-weight:700">''' + EMAIL + '''</a> 또는 대표전화 ''' + TEL + '''로 연락 주시면 담당자가 안내드립니다.</div>
  </div>
</section>
''' + cta("사업 자료가 필요하시다면", "법인 소개서와 시설 사양서, 파트너 제안 자료를 준비해 두었습니다.",
          ("/contact/", "자료 요청하기"), ("/business/", "사업구조 보기"))

# ---------------------------------------------------------------- 채용
JOBS = [
    ("공유창고 사업본부", "시설 조성 매니저", "정규직", "서울 강남",
     "매입한 자산의 조성을 처음부터 끝까지 맡습니다. 현장 실측과 유닛모듈 배치 설계, 시공사 관리, 오픈 준비까지 한 사람이 하나의 지점을 책임집니다. 인테리어나 시설 시공 경험이 있으면 좋습니다."),
    ("AI 플랫폼 개발연구소", "백엔드 개발자", "정규직", "서울 강남",
     "예약·계약·결제와 출입통제, 관제 데이터를 다루는 서버를 개발합니다. IoT 장비 연동 경험이 있으면 도움이 되지만 필수는 아닙니다."),
    ("AI 플랫폼 개발연구소", "프론트엔드 개발자", "정규직", "서울 강남",
     "고객이 쓰는 예약 화면과 운영자가 쓰는 관제 대시보드를 만듭니다. 데이터 밀도가 높은 화면을 다뤄 본 경험을 중요하게 봅니다."),
    ("공유창고 사업본부", "운영 매니저", "정규직", "서울 강남",
     "지점의 가동률과 알람, 민원 처리 이력을 관리합니다. 무인 시설이라 사람이 직접 하는 일은 판단과 조치입니다."),
    ("제휴·파트너십", "사업개발 담당", "정규직", "서울 강남",
     "제휴 법인과 시공·공급 파트너를 발굴하고 협력 조건을 설계합니다. 부동산이나 프랜차이즈 사업개발 경험이 있으면 좋습니다."),
]

CAREERS = crumbs([(None, "채용")]) + phero(
    "CAREERS", "채용",
    "시설 하나를 처음부터 끝까지 만들어 보는 경험은 흔치 않습니다. 그 경험을 나눌 분을 찾습니다."
) + '''
<section class="sec">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">CULTURE</span><h2>이렇게 일합니다</h2></div>
      <p class="lead">규모가 크지 않은 조직입니다. 그만큼 맡은 일의 범위가 넓고, 결정이 빠릅니다.</p>
    </div>
    <div class="grid g3">
      <div class="card rv"><span class="card-no">01</span><h3>하나를 끝까지 맡습니다</h3><p>지점 하나를 여러 사람이 나눠 맡지 않습니다. 검토부터 오픈까지 한 사람이 이어서 봅니다.</p></div>
      <div class="card rv"><span class="card-no">02</span><h3>현장을 직접 봅니다</h3><p>도면과 실제는 다릅니다. 판단이 필요한 일은 현장에 가서 확인하고 결정합니다.</p></div>
      <div class="card rv"><span class="card-no">03</span><h3>기록으로 남깁니다</h3><p>왜 그렇게 결정했는지를 남깁니다. 다음 지점에서 같은 고민을 반복하지 않기 위해서입니다.</p></div>
    </div>
  </div>
</section>

<section class="sec sec-steel">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">OPEN POSITIONS</span><h2>모집 중인 직무</h2></div>
      <p class="lead">지원은 이메일로 받습니다. 이력서에 개인정보는 필요한 만큼만 적어 주시면 됩니다.</p>
    </div>
    <div class="grid" style="gap:16px">''' + "".join(
    f'''<div class="job rv"><div><h3>{title}</h3>
      <div class="meta"><span class="chip">{dept}</span><span class="chip">{emp}</span><span class="chip">{loc}</span></div>
      <p>{desc}</p></div>
      <a class="btn btn-ghost btn-sm" href="mailto:{EMAIL}?subject=[채용 지원] {title}">지원하기 {ARR}</a></div>'''
    for dept, title, emp, loc, desc in JOBS) + '''</div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="split top">
      <div class="prose rv">
        <h2 style="margin-top:0">지원 방법</h2>
        <p>이력서와 간단한 자기소개를 <strong>''' + EMAIL + '''</strong>로 보내주시면 됩니다. 제목에 지원 직무를 적어 주시면 담당자에게 바로 전달됩니다.</p>
        <ul>
          <li>서류 검토 후 영업일 기준 7일 이내에 결과를 회신드립니다</li>
          <li>면접은 실무 담당자와 1차, 임원과 2차로 진행합니다</li>
          <li>직무에 따라 사전 과제가 있을 수 있으며, 사전에 안내드립니다</li>
        </ul>
        <p>모집 중인 직무에 딱 맞지 않더라도 관심 있는 분야가 있으시면 보내주셔도 좋습니다. 자리가 생기면 먼저 연락드리겠습니다.</p>
      </div>
      <div class="rv">
        <div class="aside-box">
          <h3>지원 시 개인정보 안내</h3>
          <p style="font-size:15px;color:var(--ink-soft);line-height:1.8">채용 절차에 필요한 항목만 수집하며, 채용이 종료되면 관계 법령에 따른 보관 기간 이후 지체 없이 파기합니다. 주민등록번호 등 민감정보는 요구하지 않습니다.</p>
          <a class="btn btn-ghost btn-sm" style="margin-top:16px" href="/policy/privacy/">개인정보처리방침</a>
        </div>
      </div>
    </div>
  </div>
</section>
''' + cta("궁금한 점이 있으시면", "채용 절차나 직무에 대해 더 알고 싶으시면 편하게 문의해 주세요.",
          ("/contact/", "문의하기"), ("/company/organization/", "조직 보기"))

# ---------------------------------------------------------------- 문의
CONTACT = crumbs([(None, "문의하기")]) + phero(
    "CONTACT", "문의하기",
    "문의 유형을 골라 주시면 담당 조직으로 바로 전달됩니다. 영업일 기준 2일 이내에 회신드립니다. 유닛 예약·이용 문의는 오렌지 고객 사이트에서 처리됩니다."
) + '''
<section class="sec">
  <div class="wrap"><div class="contact-grid">
    <div class="rv">
      <form data-contact novalidate>
        <fieldset style="border:0">
          <legend class="skip">문의 유형</legend>
          <div class="form-types">
            <div class="ftype"><input type="radio" name="type" id="t-partner" value="partner" checked>
              <label for="t-partner">스토리지 파트너십<small>제휴·고객 연결</small></label></div>
            <div class="ftype"><input type="radio" name="type" id="t-vendor" value="vendor">
              <label for="t-vendor">시공·공급<small>협력사 등록</small></label></div>
            <div class="ftype"><input type="radio" name="type" id="t-doc" value="doc">
              <label for="t-doc">자료 요청<small>소개서·사양서</small></label></div>
            <div class="ftype"><input type="radio" name="type" id="t-etc" value="etc">
              <label for="t-etc">기타<small>매각 문의 등</small></label></div>
          </div>
        </fieldset>

        <div class="form-grid">
          <div class="field"><label for="name">성함 <span class="req">*</span></label>
            <input id="name" name="name" type="text" required autocomplete="name"></div>
          <div class="field"><label for="company">회사·소속</label>
            <input id="company" name="company" type="text" autocomplete="organization"></div>
          <div class="field"><label for="phone">연락처 <span class="req">*</span></label>
            <input id="phone" name="phone" type="tel" required autocomplete="tel" placeholder="010-0000-0000"></div>
          <div class="field"><label for="email">이메일 <span class="req">*</span></label>
            <input id="email" name="email" type="email" required autocomplete="email"></div>


          <div class="fgroup" data-for="vendor">
            <div class="field"><label for="cat">공급·시공 분야</label>
              <select id="cat" name="cat">
                <option value="">선택해 주세요</option>
                <option>유닛 구조물</option><option>전기·조명</option><option>소방 설비</option>
                <option>IoT 장비</option><option>공조·환경</option><option>사이니지·마감</option><option>기타</option>
              </select></div>
            <div class="field"><label for="career">주요 실적</label>
              <input id="career" name="career" type="text" placeholder="예) 셀프스토리지 3개 지점 시공"></div>
          </div>
          <div class="fgroup on" data-for="partner">
            <div class="field"><label for="ptype">제휴 분야</label>
              <select id="ptype" name="ptype">
                <option value="">선택해 주세요</option>
                <option>부동산 중개법인</option><option>이사·운반 업체</option><option>학원·교육기관</option>
                <option>기업·기관 단체계약</option><option>온라인 셀러</option><option>운영 협력</option><option>기타</option>
              </select></div>
            <div class="field"><label for="scale">규모·고객층</label>
              <input id="scale" name="scale" type="text" placeholder="예) 강동권 중개 20개 지점"></div>
          </div>
          <div class="fgroup" data-for="doc">
            <div class="field full"><label for="docs">필요하신 자료</label>
              <input id="docs" name="docs" type="text" placeholder="예) 법인 소개서, 유닛 시공 사양서"></div>
          </div>

          <div class="field full"><label for="msg">문의 내용 <span class="req">*</span></label>
            <textarea id="msg" name="msg" required placeholder="상황을 자세히 적어 주실수록 정확하게 답변드릴 수 있습니다."></textarea>
            <span class="hint">도면·사진 등 첨부가 필요하시면 접수 후 회신 메일에 첨부해 주시면 됩니다.</span></div>
        </div>

        <div class="consent">
          문의 접수와 회신을 위해 성함, 연락처, 이메일, 문의 내용을 수집합니다. 수집한 정보는 문의 처리 목적으로만 이용하며, 처리 완료 후 3년간 보관한 뒤 파기합니다. 동의를 거부하실 수 있으나 이 경우 문의 접수가 어렵습니다. 자세한 내용은 <a href="/policy/privacy/" style="color:var(--orange-deep);font-weight:700">개인정보처리방침</a>을 확인해 주세요.
          <label for="agree"><input type="checkbox" id="agree" name="agree"> 개인정보 수집·이용에 동의합니다. <span class="req">*</span></label>
        </div>

        <div class="form-actions">
          <button class="btn btn-primary" type="submit">문의 보내기 ''' + ARR + '''</button>
          <span class="form-msg" role="status" aria-live="polite"></span>
        </div>
      </form>
      <div class="note-plain" style="margin-top:22px">현재 이 양식은 접수 확인만 안내드립니다. 급하신 문의는 대표전화 <a href="tel:''' + TEL + '''" style="color:var(--orange-deep);font-weight:700">''' + TEL + '''</a> 또는 <a href="mailto:''' + EMAIL + '''" style="color:var(--orange-deep);font-weight:700">''' + EMAIL + '''</a>로 연락 주시면 더 빠릅니다.</div>
    </div>

    <div class="rv">
      <div class="aside-box">
        <h3>연락처</h3>
        <dl>
          <div><dt>Tel</dt><dd><b>''' + TEL + '''</b><br>평일 09:00 – 18:00</dd></div>
          <div><dt>Email</dt><dd><a href="mailto:''' + EMAIL + '''">''' + EMAIL + '''</a></dd></div>
          <div><dt>Address</dt><dd>''' + ADDR + '''</dd></div>
        </dl>
      </div>
      <div class="aside-box">
        <h3>이용 문의는 이쪽으로</h3>
        <p style="font-size:15px;color:var(--ink-soft);line-height:1.8">유닛 예약, 계약, 결제, 출입 등 공유창고 오렌지 <b>이용에 관한 문의</b>는 고객 사이트에서 처리됩니다.</p>
        <a class="btn btn-primary btn-sm" style="margin-top:16px" href="''' + ORANGE_URL + '''" target="_blank" rel="noopener">오렌지 사이트 ''' + EXT + '''</a>
      </div>
      <div class="aside-box">
        <h3>회신까지 걸리는 시간</h3>
        <dl>
          <div><dt>파트너십</dt><dd>담당자 확인 후 <b>영업일 3일 이내</b></dd></div>
          <div><dt>시공·공급</dt><dd>사양서 회신 <b>영업일 3일 이내</b></dd></div>
          <div><dt>자료·기타</dt><dd><b>영업일 2일 이내</b></dd></div>
        </dl>
      </div>
    </div>
  </div></div>
</section>
'''

# ---------------------------------------------------------------- 자주 묻는 질문
FAQ_ITEMS = [
    ("HMK 스토리지는 어떤 회사인가요?",
     "무인 공유창고(셀프스토리지)를 직접 짓고 운영하는 법인입니다. HMK 홀딩스그룹의 계열사이며, 그룹이 확보한 부동산 가운데 지하층과 저층부를 공유창고로 조성하는 일을 맡고 있습니다. 고객이 만나는 브랜드 이름은 ‘공유창고 오렌지’입니다."),
    ("다른 셀프스토리지 회사와 무엇이 다른가요?",
     "부동산을 빌려서 운영하는 것이 아니라 직접 매입해 운영합니다. 매입, 유닛모듈 설계, 시공, 무인 운영, 관제까지 한 조직 안에서 처리하기 때문에 지점마다 품질이 갈리지 않습니다. 가맹점을 두지 않고 전부 직영으로 운영합니다."),
    ("공유창고와 셀프스토리지는 다른 건가요?",
     "같은 시설을 부르는 다른 이름입니다. 해외에서는 셀프스토리지(Self Storage)라고 부르고, 국내 법령에서는 2025년 8월 26일 개정된 건축법 시행령에서 ‘공유보관시설’이라는 용어로 건축물 용도에 명시됐습니다."),
    ("공유창고 오렌지는 어디서 이용하나요?",
     "지점 찾기, 유닛 크기 확인, 예약과 계약, 결제는 오렌지 고객 사이트(storage-orange.co.kr)에서 진행됩니다. 이 홈페이지는 법인 소개와 파트너십 안내를 위한 곳입니다."),
    ("보관할 수 있는 창고 크기는 어떻게 되나요?",
     "가로·세로 900mm를 기준으로 세 가지 규격을 씁니다. 높이 2,000mm의 1.0 룸(단일 도어), 1,000mm씩 두 칸으로 나눈 큐브 2, 670mm 안팎으로 세 칸으로 나눈 큐브 1입니다. 매장 면적과 기둥 위치에 따라 대형 룸 타입을 추가로 구성하기도 합니다."),
    ("사람이 없는데 짐이 안전한가요?",
     "유닛마다 개별 잠금장치가 있고, 출입문은 결제가 유효한 기간에만 QR 인증이 통과합니다. 출입 이력은 개인별로 자동 저장되며 CCTV 실시간 모니터링, 화재 감지, 온·습도 관리가 24시간 돌아갑니다."),
    ("파트너십 문의는 어떻게 하나요?",
     "고객을 연결해 주실 중개법인·이사업체·교육기관·기업은 ‘스토리지 파트너십’으로, 유닛 구조물이나 전기·소방·IoT 장비를 공급하실 분은 ‘시공·공급 파트너’로 문의해 주시면 됩니다. 문의 양식이나 대표전화 1555-5335로 접수하실 수 있습니다."),
    ("투자 관련 문의도 받나요?",
     "이 홈페이지는 회사의 사업 방식을 설명하기 위한 곳이며 투자 권유나 청약의 유인을 목적으로 하지 않습니다. 자산 매각이나 그 밖의 제안은 문의 양식의 ‘기타’로 접수해 주시면 그룹의 담당 조직으로 연결해 드립니다."),
    ("지점은 몇 개나 있나요?",
     "2026년 8월 기준 직접 보유한 자산은 세 곳입니다. 일산 엠시티타워가 조성 중이고, 화성 송산시티 L-Tower와 강동 로데오팰리스가 계획 단계입니다. 지점 상태는 오픈·조성 중·계획으로 나눠 표시하고 있습니다."),
    ("회사 위치와 연락처를 알려주세요.",
     "서울특별시 강남구 논현동 203, 3층입니다. 대표전화는 1555-5335, 이메일은 hmkholdings@hmkholdings.com입니다. 방문 상담은 이틀 전까지 연락 주시면 담당자가 자료를 준비해 두겠습니다."),
]

FAQ = crumbs([(None, "자주 묻는 질문")]) + phero(
    "FAQ", "자주 묻는 질문",
    "HMK 스토리지가 어떤 회사인지, 공유창고 오렌지는 무엇인지, 파트너십 문의는 어디로 하면 되는지 한곳에 정리했습니다."
) + '''
<section class="sec">
  <div class="wrap" style="max-width:960px">
    <div class="spec">''' + "".join(
    f'''<div class="spec-row rv"><div class="spec-key"><span class="no">Q{i}</span><span class="t">{q}</span></div>
        <div class="spec-val"><p>{a}</p></div></div>'''
    for i, (q, a) in enumerate(FAQ_ITEMS, 1)) + '''</div>
  </div>
</section>
''' + cta("찾으시는 답이 없으신가요",
          "문의 양식으로 보내주시면 담당 조직이 확인해 영업일 기준 2일 이내에 회신드립니다.",
          ("/contact/", "문의하기"), ("/business/", "사업구조 보기"))

FAQ_LD = ('{"@type":"FAQPage","@id":"https://hmkstorage.com/faq/#faq","mainEntity":[' + ",".join(
    '{"@type":"Question","name":"%s","acceptedAnswer":{"@type":"Answer","text":"%s"}}'
    % (q.replace('"', "'"), a.replace('"', "'"))
    for q, a in FAQ_ITEMS) + ']}')

# ---------------------------------------------------------------- 개인정보처리방침
PRIVACY = crumbs([(None, "개인정보처리방침")]) + phero(
    "POLICY / PRIVACY", "개인정보처리방침",
    LEGAL_NAME + "는 이용자의 개인정보를 소중히 다루며 관계 법령을 준수합니다."
) + '''
<section class="sec">
  <div class="wrap" style="max-width:900px">
    <div class="prose rv">
      <h2>1. 수집하는 개인정보 항목</h2>
      <p>회사는 문의 접수와 회신, 채용 절차 진행을 위해 아래 항목을 수집합니다.</p>
      <ul>
        <li>문의하기 — 성함, 연락처, 이메일, 회사·소속, 문의 내용</li>
        <li>공간 검토 요청 — 위 항목에 더해 공간 주소, 면적·층 정보, 소유 관계</li>
        <li>채용 지원 — 성명, 연락처, 이메일, 학력·경력 등 이력서 기재 사항</li>
        <li>자동 수집 — 서비스 이용 과정에서 접속 로그, 접속 IP, 브라우저 정보가 생성될 수 있습니다</li>
      </ul>
      <h2>2. 개인정보의 수집·이용 목적</h2>
      <ul>
        <li>문의 사항 확인 및 회신</li>
        <li>사업 제휴·협력 검토 및 관련 자료 제공</li>
        <li>채용 절차 진행 및 결과 안내</li>
        <li>서비스 개선을 위한 통계 분석 — 개인을 식별할 수 없는 형태로만 이용합니다</li>
      </ul>
      <h2>3. 보유 및 이용 기간</h2>
      <p>수집한 개인정보는 이용 목적이 달성되면 지체 없이 파기합니다. 다만 관계 법령에 따라 보존이 필요한 경우 해당 기간 동안 보관합니다.</p>
      <ul>
        <li>문의 기록 — 처리 완료 후 3년</li>
        <li>채용 지원 서류 — 채용 절차 종료 후 관계 법령이 정한 기간</li>
        <li>계약 또는 청약철회 등에 관한 기록 — 5년 (전자상거래법)</li>
        <li>소비자 불만 또는 분쟁 처리에 관한 기록 — 3년 (전자상거래법)</li>
      </ul>
      <h2>4. 개인정보의 제3자 제공</h2>
      <p>회사는 이용자의 개인정보를 제3자에게 제공하지 않습니다. 다만 이용자가 사전에 동의한 경우, 또는 법령에 따라 수사기관의 적법한 요구가 있는 경우에 한해 제공할 수 있습니다.</p>
      <h2>5. 개인정보 처리의 위탁</h2>
      <p>회사는 서비스 운영을 위해 필요한 범위에서 개인정보 처리 업무를 외부에 위탁할 수 있습니다. 위탁이 발생하는 경우 위탁받는 자와 위탁 업무 내용을 이 방침에 공개하고, 수탁자가 개인정보를 안전하게 처리하도록 관리·감독합니다.</p>
      <h2>6. 정보주체의 권리와 행사 방법</h2>
      <p>이용자는 언제든지 자신의 개인정보에 대해 열람, 정정, 삭제, 처리정지를 요구할 수 있습니다. 아래 연락처로 요청해 주시면 지체 없이 조치하겠습니다.</p>
      <h2>7. 개인정보의 파기 절차와 방법</h2>
      <ul>
        <li>전자적 파일 — 복구할 수 없는 기술적 방법으로 영구 삭제합니다</li>
        <li>종이 문서 — 분쇄하거나 소각합니다</li>
      </ul>
      <h2>8. 개인정보의 안전성 확보 조치</h2>
      <ul>
        <li>개인정보 취급자를 최소한으로 지정하고 접근 권한을 관리합니다</li>
        <li>개인정보가 포함된 자료는 암호화하여 저장·전송합니다</li>
        <li>접속 기록을 보관하고 위·변조를 방지합니다</li>
      </ul>
      <h2>9. 개인정보 보호책임자</h2>
      <div class="tbl-wrap" style="margin:16px 0"><table class="tbl">
        <tr><th scope="row">회사명</th><td>''' + LEGAL_NAME + '''</td></tr>
        <tr><th scope="row">대표전화</th><td><span class="mono">''' + TEL + '''</span></td></tr>
        <tr><th scope="row">이메일</th><td><a href="mailto:''' + EMAIL + '''">''' + EMAIL + '''</a></td></tr>
        <tr><th scope="row">주소</th><td>''' + ADDR + '''</td></tr>
      </table></div>
      <p>개인정보 침해와 관련한 상담이 필요하신 경우 아래 기관에 문의하실 수 있습니다.</p>
      <ul>
        <li>개인정보침해신고센터 — privacy.kisa.or.kr / 국번없이 118</li>
        <li>개인정보 분쟁조정위원회 — kopico.go.kr / 1833-6972</li>
        <li>대검찰청 사이버수사과 — spo.go.kr / 국번없이 1301</li>
        <li>경찰청 사이버수사국 — ecrm.police.go.kr / 국번없이 182</li>
      </ul>
      <h2>10. 개인정보처리방침의 변경</h2>
      <p>이 방침의 내용이 추가·삭제·수정되는 경우 시행 7일 전부터 홈페이지를 통해 공지합니다.</p>
      <div class="note-plain" style="margin-top:24px">시행일 · 2026년 8월 20일</div>
    </div>
  </div>
</section>
'''

# ---------------------------------------------------------------- 이용약관
TERMS = crumbs([(None, "이용약관")]) + phero(
    "POLICY / TERMS", "이용약관",
    "이 홈페이지의 이용에 관한 조건을 안내드립니다."
) + '''
<section class="sec">
  <div class="wrap" style="max-width:900px">
    <div class="prose rv">
      <h2>제1조 (목적)</h2>
      <p>이 약관은 ''' + LEGAL_NAME + '''(이하 "회사")가 운영하는 홈페이지(이하 "사이트")의 이용 조건과 절차, 회사와 이용자의 권리·의무 및 책임 사항을 정하는 것을 목적으로 합니다.</p>
      <h2>제2조 (약관의 효력과 변경)</h2>
      <ul>
        <li>이 약관은 사이트에 게시함으로써 효력이 발생합니다.</li>
        <li>회사는 필요한 경우 관계 법령을 위반하지 않는 범위에서 약관을 변경할 수 있으며, 변경 시 시행일과 변경 내용을 사이트에 공지합니다.</li>
      </ul>
      <h2>제3조 (사이트의 성격)</h2>
      <ul>
        <li>사이트는 회사의 사업 내용과 시설 정보, 파트너십 안내를 제공하는 기업 홈페이지입니다.</li>
        <li>공유창고 오렌지의 유닛 예약·계약·결제 등 이용 서비스는 별도의 고객 사이트에서 제공되며, 해당 서비스의 이용 조건은 그 사이트의 약관을 따릅니다.</li>
      </ul>
      <h2>제4조 (서비스의 제공과 변경)</h2>
      <ul>
        <li>회사는 사이트를 통해 사업 정보 제공, 문의 접수, 자료 제공 등의 서비스를 제공합니다.</li>
        <li>회사는 시스템 점검, 설비 보수, 기타 운영상 필요한 경우 서비스의 전부 또는 일부를 일시 중단할 수 있습니다.</li>
      </ul>
      <h2>제5조 (게시 정보의 성격)</h2>
      <ul>
        <li>사이트에 게시된 시설 사양, 조성 일정, 지점 상태 등의 정보는 게시 시점을 기준으로 하며, 사업 진행에 따라 변경될 수 있습니다.</li>
        <li>지점 상태는 오픈·조성 중·계획으로 구분해 표시하며, 계획 단계의 지점은 확정된 사항이 아닙니다.</li>
        <li>사이트의 정보는 투자 권유나 청약의 유인을 목적으로 하지 않습니다.</li>
      </ul>
      <h2>제6조 (이용자의 의무)</h2>
      <p>이용자는 다음 행위를 하여서는 안 됩니다.</p>
      <ul>
        <li>타인의 정보를 도용하거나 허위 정보를 입력하는 행위</li>
        <li>사이트의 운영을 방해하거나 정보를 무단으로 수집·복제하는 행위</li>
        <li>회사 또는 제3자의 지식재산권을 침해하는 행위</li>
        <li>법령이나 공서양속에 반하는 행위</li>
      </ul>
      <h2>제7조 (지식재산권)</h2>
      <p>사이트에 게시된 문서, 이미지, 도면, 상표, 브랜드 요소 등에 대한 권리는 회사 또는 정당한 권리자에게 있습니다. 회사의 사전 서면 동의 없이 이를 복제·배포·전송·출판하거나 상업적으로 이용할 수 없습니다.</p>
      <h2>제8조 (책임의 제한)</h2>
      <ul>
        <li>회사는 천재지변, 정전, 통신 장애 등 불가항력으로 인해 서비스를 제공할 수 없는 경우 책임을 지지 않습니다.</li>
        <li>회사는 이용자가 사이트의 정보를 근거로 내린 판단이나 그 결과에 대해 책임을 지지 않습니다. 구체적인 사업 조건은 개별 협의와 계약으로 확정됩니다.</li>
        <li>사이트에 포함된 외부 링크의 내용에 대해서는 회사가 책임지지 않습니다.</li>
      </ul>
      <h2>제9조 (준거법과 관할)</h2>
      <p>이 약관은 대한민국 법령에 따라 해석되며, 회사와 이용자 사이에 분쟁이 발생한 경우 민사소송법에 따른 관할 법원에 제기합니다.</p>
      <div class="note-plain" style="margin-top:24px">시행일 · 2026년 8월 20일</div>
    </div>
  </div>
</section>
'''

# ---------------------------------------------------------------- 404
NOTFOUND = '''<main id="main"><div class="wrap err-wrap">
  <span class="err-code">ERROR 404 · UNIT NOT FOUND</span>
  <h1 style="margin:18px 0 16px">찾으시는 페이지가 없습니다</h1>
  <p class="lead" style="max-width:30em;margin:0 auto">주소가 바뀌었거나 삭제된 페이지일 수 있습니다. 아래에서 필요한 곳으로 이동해 주세요.</p>
  <div style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap;margin-top:32px">
    <a class="btn btn-primary" href="/">홈으로</a>
    <a class="btn btn-ghost" href="/business/">사업모델 보기</a>
    <a class="btn btn-ghost" href="/contact/">문의하기</a>
  </div>
</div></main>'''


def build():
    return [
        ("faq/index.html",
         page("/faq/", "HMK스토리지 자주 묻는 질문 | 회사·사업·파트너십 안내",
              "HMK스토리지는 어떤 회사인지, 공유창고 오렌지는 무엇인지, 창고 크기와 파트너십·문의 창구까지 한 번에 정리했습니다.",
              "", FAQ, keywords="HMK스토리지 어떤 회사,공유창고란,셀프스토리지 뜻,공유보관시설,창고 크기",
              extra_ld=FAQ_LD)),
        ("news/index.html",
         page("/news/", "뉴스룸 | HMK스토리지 소식",
              "HMK스토리지 법인과 공유창고 오렌지 브랜드, 지점 조성과 제도 변화에 관한 소식·보도자료를 모았습니다. 취재 문의도 함께 안내합니다.",
              "", NEWS, keywords="HMK스토리지 뉴스,공유창고 오렌지 소식,HMK스토리지 보도자료")),
        ("careers/index.html",
         page("/careers/", "채용 정보 | HMK스토리지 인재 채용",
              "시설 조성 매니저, 백엔드·프론트엔드 개발자, 운영 매니저, 사업개발 등 모집 직무와 지원 방법, 일하는 방식을 안내합니다.",
              "", CAREERS, keywords="HMK스토리지 채용,공유창고 채용,셀프스토리지 취업,스토리지 개발자 채용")),
        ("contact/index.html",
         page("/contact/", "문의하기 1555-5335 | HMK스토리지",
              "스토리지 파트너십, 시공·공급 파트너 등록, 자료 요청 등 문의 유형별 접수 창구. 대표전화 1555-5335, 영업일 2일 이내 회신드립니다.",
              "", CONTACT, keywords="HMK스토리지 문의,HMK스토리지 연락처,공유창고 제휴 문의,스토리지 파트너 문의")),
        ("policy/privacy/index.html",
         page("/policy/privacy/", "개인정보처리방침 | HMK스토리지",
              "에이치엠케이스토리지 주식회사가 수집하는 개인정보 항목과 이용 목적, 보유 기간, 파기 절차, 정보주체의 권리를 안내합니다.",
              "", PRIVACY)),
        ("policy/terms/index.html",
         page("/policy/terms/", "이용약관 | HMK스토리지",
              "HMK스토리지 홈페이지의 이용 조건과 절차, 게시된 시설·지점 정보의 성격, 지식재산권과 책임의 범위, 준거법과 관할을 안내합니다.",
              "", TERMS)),
        ("404.html",
         page("/404.html", "페이지를 찾을 수 없습니다 | HMK스토리지",
              "주소가 바뀌었거나 삭제된 페이지입니다. HMK스토리지 홈에서 사업구조, 공유창고 오렌지, 지점 네트워크, 파트너십 안내를 확인하실 수 있습니다.", "", NOTFOUND)),
    ]
