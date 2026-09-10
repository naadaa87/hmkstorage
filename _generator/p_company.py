# -*- coding: utf-8 -*-
from base import (page, crumbs, phero, cta, ARR, EXT, TEL, ADDR, EMAIL, CEO,
                  BIZNO, LEGAL_NAME, GROUP_URL, ORANGE_URL)

CB = [("/company/message/", "회사소개")]

# ---------------------------------------------------------------- 대표 인사말
MESSAGE = crumbs(CB + [(None, "대표 인사말")]) + phero(
    "COMPANY / MESSAGE", "대표 인사말",
    "공간이 부족하다는 말은 오래된 이야기입니다. 저희는 그 말에 답하는 시설을 짓습니다."
) + '''
<section class="sec">
  <div class="wrap"><div class="msg-grid">
    <div class="msg-side rv">
      <div class="msg-card">
        <div class="top"></div>
        <div class="bd">
          <b>''' + CEO + '''</b><span>HMK 스토리지 대표이사</span>
          <ul>
            <li>매입 자산의 보관시설 조성 총괄</li>
            <li>유닛 설계·시공 표준화</li>
            <li>무인 운영·관제 체계 구축</li>
          </ul>
        </div>
      </div>
      <div class="note-plain" style="margin-top:20px">HMK 스토리지는 HMK 홀딩스그룹의 계열사로, 그룹이 확보한 자산의 보관시설 전환과 운영을 맡고 있습니다.</div>
    </div>
    <div class="prose rv">
      <p class="pull">공간을 빌려드리는 일이 아니라,<br>짐이 갈 곳을 만드는 일입니다.</p>
      <p>안녕하십니까. HMK 스토리지 대표이사 ''' + CEO + '''입니다.</p>
      <p>집에서든 사무실에서든 우리는 늘 공간이 모자랍니다. 계절마다 바뀌는 옷과 이불, 일 년에 몇 번 쓰지 않는 캠핑 장비, 버리기는 아까운 아이 물건, 사업장에 쌓인 재고와 서류. 이 짐들은 사라지지 않는데, 집과 사무실은 넓어지지 않습니다.</p>
      <p>공유창고는 이 간극을 메우는 시설입니다. 다만 창고를 만드는 일과 창고를 운영하는 일은 전혀 다른 문제입니다. 유닛을 넣어두는 것까지는 누구나 할 수 있습니다. 어려운 것은 그다음입니다. 사람이 없어도 출입이 안전하게 통제되어야 하고, 습기와 곰팡이가 생기지 않아야 하며, 문제가 생겼을 때 누가 언제 조치할지가 정해져 있어야 합니다.</p>
      <p>그래서 저희는 남의 건물을 빌려 채워드리는 방식을 택하지 않았습니다. <strong>부동산을 직접 사고, 직접 조성하고, 직접 운영합니다.</strong> 시설의 수준이 곧 자산의 값이 되는 구조라야 타협할 이유가 없어지기 때문입니다.</p>
      <h2>저희가 일하는 방식</h2>
      <p>HMK 스토리지는 <strong>매입부터 운영까지 한 조직 안에서</strong> 처리합니다. 어떤 물건을 살지 판단하는 것도, 유닛을 어떻게 배치할지 도면을 그리는 것도, 오픈한 뒤 온·습도를 들여다보는 것도 같은 사람들이 합니다. 시공을 맡긴 회사와 운영을 맡은 회사가 다르면 책임의 경계에서 문제가 새어 나갑니다.</p>
      <p>가맹점을 두지 않는 것도 같은 이유입니다. 지점마다 품질이 달라지면 브랜드는 의미가 없어집니다. 그만큼 초기 부담은 크지만, 대신 <strong>모든 지점에서 같은 수준을 약속</strong>드릴 수 있습니다. 그리고 그 수준이 쌓이면 자산은 산 가격이 아니라 벌어들이는 실적으로 평가받습니다. 저희가 말하는 ‘공간의 가치를 높인다’는 것은 그런 의미입니다.</p>
      <h2>제도가 만들어진 지금</h2>
      <p>2025년 8월 26일 건축법 시행령이 개정되면서 공유보관시설이 건축물 용도에 명확히 자리 잡았습니다. 그동안 애매한 지위에 있던 시설이 제도 안으로 들어온 것입니다. 설치 근거가 분명해졌다는 것은, 이제부터는 시설의 품질과 운영으로 평가받는다는 뜻이기도 합니다.</p>
      <p>저희는 그 평가를 받을 준비를 하고 있습니다. 짐을 맡기신 분이 몇 달 뒤에 찾으러 오셨을 때, 맡길 때 그대로여야 합니다. 그 당연한 약속을 지키는 것이 저희 일의 전부입니다.</p>
      <p>감사합니다.</p>
      <div class="sign">HMK 스토리지 대표이사<b>''' + CEO + '''</b></div>
    </div>
  </div></div>
</section>
''' + cta("사업에 대해 더 듣고 싶으시다면",
          "법인 소개 자료와 시설 사양서를 준비해 두었습니다. 필요하신 자료를 알려주시면 보내드립니다.",
          ("/contact/", "자료 요청하기"), ("/business/", "사업구조 보기"))

# ---------------------------------------------------------------- 비전과 약속
VISION = crumbs(CB + [(None, "비전과 약속")]) + phero(
    "COMPANY / VISION", "비전과 약속",
    "어떤 회사가 되고 싶은지, 그리고 누구에게 무엇을 지킬 것인지를 적었습니다."
) + '''
<section class="sec">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">MISSION</span><h2>도심 속 창고를<br>생활 인프라로 만듭니다</h2></div>
      <p class="lead">보관은 특별한 서비스가 아니라, 집 근처에 당연히 있어야 하는 시설이어야 합니다. 저희가 지향하는 지점입니다.</p>
    </div>
    <div class="grid g3">
      <div class="card rv"><span class="card-no">VISION 01</span><h3>고객 중심</h3>
        <p>짐의 양과 종류에 맞춰 고를 수 있어야 합니다. 크기와 가격을 미리 알 수 있어야 하고, 계약과 해지가 쉬워야 합니다.</p>
        <ul class="pts"><li>0.25평 큐브부터 대형 룸까지</li><li>가격과 조건을 결제 전에 모두 공개</li><li>24시간 언제든 이용</li></ul></div>
      <div class="card rv"><span class="card-no">VISION 02</span><h3>기술로 운영</h3>
        <p>사람이 지키는 대신 시스템이 지킵니다. 출입과 환경, 보안을 하나의 관제로 묶어 매장 수가 늘어도 품질이 유지되게 합니다.</p>
        <ul class="pts"><li>AIoT 플랫폼 자체 개발</li><li>비대면 계약·결제·출입</li><li>실시간 유닛·환경 관제</li></ul></div>
      <div class="card rv"><span class="card-no">VISION 03</span><h3>직영으로 확장</h3>
        <p>지점을 늘리는 속도보다 지점의 수준을 지키는 일이 먼저입니다. 가맹이 아닌 직영으로 넓혀갑니다.</p>
        <ul class="pts"><li>부동산 직접 확보 후 전환</li><li>전 지점 동일 사양 시공</li><li>운영 프로세스 표준화</li></ul></div>
    </div>
  </div>
</section>

<section class="sec sec-steel">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">OUR PROMISE</span><h2>네 분께 드리는 약속</h2></div>
      <p class="lead">회사가 커질수록 약속은 흐려지기 쉽습니다. 그래서 문장으로 적어 두었습니다.</p>
    </div>
    <div class="grid g2">
      <div class="card rv"><span class="card-no">고객에게</span><h3>언제 오셔도 같은 상태로</h3><p>맡기실 때와 찾으실 때가 달라지지 않게 합니다. 편리함보다 안전이 먼저입니다.</p></div>
      <div class="card rv"><span class="card-no">파트너에게</span><h3>함께 남는 조건으로</h3><p>한 번 거래하고 끝나는 관계가 아니라, 다음 지점에서도 같이 일할 수 있는 조건을 만듭니다.</p></div>
      <div class="card rv"><span class="card-no">구성원에게</span><h3>성장할 자리를</h3><p>시설 하나를 처음부터 끝까지 만들어 보는 경험은 흔치 않습니다. 그 경험을 나눠 갖습니다.</p></div>
      <div class="card rv"><span class="card-no">사회에</span><h3>이미 있는 건물을 다시 쓰게</h3><p>새로 짓지 않고 이미 선 건물을 고쳐 씁니다. 값이 낮게 매겨진 공간에 쓸모를 만들어 다시 돌게 하는 방식입니다.</p></div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head rv"><div><span class="eyebrow">HOW WE WORK</span><h2>일하는 기준</h2></div></div>
    <div class="spec">
      <div class="spec-row rv"><div class="spec-key"><span class="no">01</span><span class="t">과장하지 않습니다</span></div>
        <div class="spec-val"><p>지점 상태는 오픈·조성 중·계획으로 나눠 표시합니다. 계획 단계의 지점을 운영 중인 것처럼 쓰지 않습니다. 수치를 인용할 때는 기준일과 산정 근거를 함께 적습니다.</p></div></div>
      <div class="spec-row rv"><div class="spec-key"><span class="no">02</span><span class="t">맞지 않는 물건은 사지 않습니다</span></div>
        <div class="spec-val"><p>가격이 아무리 좋아도 층고가 낮거나 하역 동선이 없거나 용도상 제약이 걸리면 매입하지 않습니다. 자산을 저희가 소유하기 때문에, 조성이 성립하지 않는 물건은 곧 저희 손해입니다.</p></div></div>
      <div class="spec-row rv"><div class="spec-key"><span class="no">03</span><span class="t">고객 정보는 최소한만 받습니다</span></div>
        <div class="spec-val"><p>서비스 제공에 필요한 항목만 수집하고, 보유 기간이 끝나면 지체 없이 파기합니다. 처리 기준은 <a href="/policy/privacy/" style="color:var(--orange-deep);font-weight:700">개인정보처리방침</a>에 공개해 두었습니다.</p></div></div>
      <div class="spec-row rv"><div class="spec-key"><span class="no">04</span><span class="t">문제는 기록으로 남깁니다</span></div>
        <div class="spec-val"><p>출입 이력, 설비 알람, 조치 내역을 시스템에 남깁니다. 무인 시설에서 신뢰는 기록에서 나옵니다.</p></div></div>
    </div>
  </div>
</section>
''' + cta("같이 일할 분을 찾고 있습니다",
          "시설을 짓는 일, 시스템을 만드는 일, 파트너를 넓히는 일 모두 사람이 필요합니다.",
          ("/careers/", "채용 공고 보기"), ("/company/organization/", "조직 보기"))

# ---------------------------------------------------------------- 조직과 사람
ORG = crumbs(CB + [(None, "조직과 사람")]) + phero(
    "COMPANY / ORGANIZATION", "조직과 사람",
    "부동산 확보부터 시설 조성, 무인 운영까지 각 단계를 전담 조직이 맡습니다."
) + '''
<section class="sec">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">STRUCTURE</span><h2>조직 구성</h2></div>
      <p class="lead">외부 위탁 없이 내부 조직이 직접 수행합니다. 소유와 운영이 한 법인 안에 있기 때문에 가능한 구조입니다.</p>
    </div>
    <div class="org rv">
      <div class="org-node org-lead"><b>대표이사 ''' + CEO + '''</b><span>법인 총괄</span></div>
      <div class="org-line"></div>
      <div class="org-node org-lead"><b>최시준 상무</b><span>총괄기획본부 · 사업기획 총괄</span></div>
      <div class="org-line"></div>
      <div class="grid g4 org-row" style="gap:16px">
        <div class="org-node"><b>공유창고 사업본부</b><span>이환무 본부장 · 백호성 팀장<br>사업기획 · 인테리어 시공 · 운영관리</span></div>
        <div class="org-node"><b>부동산 매입·투자본부</b><span>장현성 이사<br>소싱 플랫폼 · 경공매 · 권리분석</span></div>
        <div class="org-node"><b>AI 플랫폼 개발연구소</b><span>야흐여존(헤리) 팀장<br>IoT 설계 · 무인 관제 시스템</span></div>
        <div class="org-node"><b>제휴·파트너십</b><span>송선경 · 한슬기 매니저<br>입점 제휴 · 파트너 관리</span></div>
      </div>
    </div>
  </div>
</section>

<section class="sec sec-steel">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">PEOPLE</span><h2>각 본부를 맡고 있는 사람들</h2></div>
      <p class="lead">공유창고와 무인 공간, 부동산과 플랫폼 개발 현장에서 실제로 사업을 만들어 본 사람들입니다.</p>
    </div>
    <div class="people">
      <div class="person rv"><div class="rolebar"><span class="t">BUSINESS PLANNING</span></div>
        <h3>최시준<small>상무</small></h3><div class="dept">총괄기획본부</div><div class="edu">중앙대학교 경영학부 학사</div>
        <ul><li>사업기획 총괄</li><li>공유창고 사업기획 총괄</li><li>토큰증권 사업기획·운영</li></ul>
        <div class="career">무인공간 쏘플 개발·경영 / 전국 340여 개 공간 기획 및 개발 / (주)블랭크 대표</div></div>
      <div class="person rv"><div class="rolebar"><span class="t">SELF STORAGE</span></div>
        <h3>이환무<small>본부장</small></h3><div class="dept">공유창고 사업본부</div><div class="edu">세종대학교 관광경영학 석사</div>
        <ul><li>공유창고 사업기획 총괄</li><li>인테리어 시설 기획</li><li>운영·관리 시스템 구축</li></ul>
        <div class="career">싱가포르 Extra Space · Stor Hub 총괄 매니저 / Self Storage 상품기획</div></div>
      <div class="person rv"><div class="rolebar"><span class="t">REAL ESTATE</span></div>
        <h3>장현성<small>이사</small></h3><div class="dept">부동산 매입·투자본부</div><div class="edu">서울디지털대학 부동산학 학사</div>
        <ul><li>부동산 소싱 플랫폼 기획·설계</li><li>경·공매 물건 소싱 및 권리분석</li><li>급매 물건 소싱·매입</li></ul>
        <div class="career">부동산 PropTech 기획·설계·개발 / 증권사 부동산 개발금융 주선 / 상권 분석</div></div>
      <div class="person rv"><div class="rolebar"><span class="t">AI · IoT PLATFORM</span></div>
        <h3>야흐여존 (헤리)<small>팀장</small></h3><div class="dept">AI 플랫폼 개발연구소</div><div class="edu">울산공대 컴퓨터공학(AI·IoT) 학사</div>
        <ul><li>AI 기반 IT 기획</li><li>IoT 플랫폼 설계·개발</li><li>무인 운영 관제 시스템 구축</li></ul>
        <div class="career">풀스택 개발자 · CI/CD 파이프라인 구축 / 무인 플랫폼 기획·개발</div></div>
      <div class="person rv"><div class="rolebar"><span class="t">OPERATION · MARKETING</span></div>
        <h3>백호성<small>팀장</small></h3><div class="dept">공유창고 사업본부</div><div class="edu">세종대학교 컴퓨터공학 학사</div>
        <ul><li>운영기획(IoT 플랫폼)·웹기획</li><li>인테리어 디자인 기획</li><li>온·오프라인 마케팅 기획·실행</li></ul>
        <div class="career">블랭크코퍼레이션 CPO(D2C 커머스) / 오프라인 공간 기반 온·오프 플랫폼 구축·운영</div></div>
      <div class="person rv"><div class="rolebar"><span class="t">STRATEGY · FINANCE</span></div>
        <h3>정종필<small>이사</small></h3><div class="dept">상품개발본부</div><div class="edu">고려대학교 사회학과 학사</div>
        <ul><li>사업기획·전략기획</li><li>금융 연계 상품 기획</li><li>발행·상장 실무 지원</li></ul>
        <div class="career">신한은행 인터넷뱅킹 선임(30년) / (주)셀리턴 렌탈부문 사장 / (주)금강테크 사장</div></div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="split">
      <div class="rv">
        <span class="eyebrow">AFFILIATION</span>
        <h2 style="margin:18px 0 18px">그룹 안에서의 자리</h2>
        <p class="lead">HMK 스토리지는 HMK 홀딩스그룹의 계열사입니다. 그룹이 확보한 자산에서 보관 시설 부분을 맡습니다. 같은 건물의 다른 층은 오렌지마켓과 라이브커머스가 맡습니다.</p>
        <a class="btn btn-ghost" style="margin-top:24px" href="''' + GROUP_URL + '''" target="_blank" rel="noopener">HMK 홀딩스그룹 ''' + EXT + '''</a>
      </div>
      <div class="rv"><div class="floors">
        <div class="floor"><div class="lv">2F</div><div><b>HMK 라이브커머스</b><span>방송 제작·송출과 셀러 통합관리</span></div></div>
        <div class="floor"><div class="lv">1F</div><div><b>HMK 오렌지마켓</b><span>창고형 할인매장과 공동구매</span></div></div>
        <div class="floor core"><div class="lv">B1</div><div><b>HMK 스토리지 — 공유창고 오렌지</b><span>무인 보관 시설의 조성과 운영을 맡습니다</span></div></div>
      </div></div>
    </div>
  </div>
</section>
''' + cta("함께 일할 분을 찾습니다", "시설 조성, 무인 운영, 플랫폼 개발 각 분야에서 사람을 모집하고 있습니다.",
          ("/careers/", "채용 정보"), ("/contact/", "문의하기"))

# ---------------------------------------------------------------- 오시는 길
LOCATION = crumbs(CB + [(None, "오시는 길")]) + phero(
    "COMPANY / LOCATION", "오시는 길",
    "본사 위치와 연락처입니다. 방문 상담은 미리 연락 주시면 담당자가 준비해 두겠습니다."
) + '''
<section class="sec">
  <div class="wrap">
    <div class="split top">
      <div class="rv">
        <div class="tbl-wrap"><table class="tbl">
          <caption class="skip">본사 정보</caption>
          <tr><th scope="row">법인명</th><td>''' + LEGAL_NAME + '''<br><span class="mono">HMK Storage Co., Ltd.</span></td></tr>
          <tr><th scope="row">대표이사</th><td>''' + CEO + '''</td></tr>
          <tr><th scope="row">사업자등록번호</th><td><span class="mono">''' + BIZNO + '''</span></td></tr>
          <tr><th scope="row">주소</th><td>''' + ADDR + '''</td></tr>
          <tr><th scope="row">대표전화</th><td><a href="tel:''' + TEL + '''" class="mono">''' + TEL + '''</a></td></tr>
          <tr><th scope="row">이메일</th><td><a href="mailto:''' + EMAIL + '''">''' + EMAIL + '''</a></td></tr>
          <tr><th scope="row">고객 이용 문의</th><td><a href="''' + ORANGE_URL + '''" target="_blank" rel="noopener">공유창고 오렌지 사이트 ''' + EXT + '''</a></td></tr>
        </table></div>
      </div>
      <div class="rv">
        <div class="aside-box">
          <h3>찾아오시는 방법</h3>
          <dl>
            <div><dt>Address</dt><dd><b>서울특별시 강남구 논현동 203, 3층</b><br>방문 전 연락 주시면 층·출입 안내를 드립니다</dd></div>
            <div><dt>Car</dt><dd>건물 주차장 이용 가능<br>주차 확인이 필요하니 방문 전 연락 부탁드립니다</dd></div>
            <div><dt>Hours</dt><dd>평일 09:00 – 18:00<br>점심시간 12:00 – 13:00</dd></div>
          </dl>
        </div>
        <div class="aside-box">
          <h3>방문 전 확인해 주세요</h3>
          <p style="font-size:15px;color:var(--ink-soft);line-height:1.8">파트너 미팅은 담당자가 사전에 자료를 준비해야 합니다. 방문 이틀 전까지 대표전화나 문의 양식으로 연락 주시면 시간을 맞춰 드리겠습니다.</p>
          <a class="btn btn-primary btn-sm" style="margin-top:18px" href="/contact/">방문 상담 요청 ''' + ARR + '''</a>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="sec sec-steel">
  <div class="wrap">
    <div class="sec-head rv"><div><span class="eyebrow">CONTACT ROUTING</span><h2>어디로 연락하면 되나요</h2></div>
      <p class="lead">문의 유형에 따라 담당 조직이 다릅니다. 아래 기준으로 접수해 주시면 더 빨리 회신드릴 수 있습니다.</p></div>
    <div class="grid g4">
      <div class="card rv"><h3 style="font-size:18px">스토리지 파트너십</h3><p>고객 연결·제휴 협력 등 파트너십 제안</p><a class="link-more" style="margin-top:14px;display:inline-flex" href="/contact/?type=partner">접수하기 ''' + ARR + '''</a></div>
      <div class="card rv"><h3 style="font-size:18px">시공·공급</h3><p>유닛·전기·소방·IoT 장비 공급 및 시공 협력</p><a class="link-more" style="margin-top:14px;display:inline-flex" href="/contact/?type=vendor">접수하기 ''' + ARR + '''</a></div>
      <div class="card rv"><h3 style="font-size:18px">자료 요청</h3><p>법인 소개서·시설 사양서 등 자료 요청</p><a class="link-more" style="margin-top:14px;display:inline-flex" href="/contact/?type=doc">접수하기 ''' + ARR + '''</a></div>
      <div class="card rv"><h3 style="font-size:18px">이용 문의</h3><p>유닛 예약·계약·결제 등 이용 관련 문의</p><a class="link-more" style="margin-top:14px;display:inline-flex" href="''' + ORANGE_URL + '''" target="_blank" rel="noopener">오렌지 사이트 ''' + EXT + '''</a></div>
    </div>
  </div>
</section>
'''


def build():
    return [
        ("company/message/index.html",
         page("/company/message/", "대표 인사말 | HMK스토리지 회사소개",
              "HMK스토리지 대표이사 김성룡 인사말. 부동산을 직접 사서 짓고 운영하는 이유, 무인 공유창고 사업이 지켜야 할 기준을 설명합니다.",
              "COMPANY", MESSAGE, keywords="HMK스토리지 대표,HMK스토리지 회사소개,김성룡,공유창고 회사")),
        ("company/vision/index.html",
         page("/company/vision/", "비전과 약속 | HMK스토리지",
              "도심 속 창고를 생활 인프라로 만드는 미션과 세 가지 비전, 고객·파트너·구성원·사회에 드리는 약속과 일하는 기준.",
              "COMPANY", VISION, keywords="HMK스토리지 비전,공유창고 미션,셀프스토리지 기업 가치")),
        ("company/organization/index.html",
         page("/company/organization/", "조직도·임원 소개 | HMK스토리지",
              "공유창고 사업본부, 부동산 매입·투자본부, AI 플랫폼 개발연구소, 제휴·파트너십으로 이뤄진 조직 구성과 각 본부 책임자 프로필.",
              "COMPANY", ORG, keywords="HMK스토리지 조직도,HMK스토리지 임원,공유창고 사업본부")),
        ("company/location/index.html",
         page("/company/location/", "오시는 길·회사 정보 | HMK스토리지",
              "HMK스토리지 본사 위치(서울 강남구 논현동 203, 3층)와 대표전화 1555-5335, 사업자등록번호 등 회사 정보 및 문의 창구 안내.",
              "COMPANY", LOCATION, keywords="HMK스토리지 위치,HMK스토리지 주소,HMK스토리지 연락처,HMK스토리지 사업자등록번호")),
    ]
