# -*- coding: utf-8 -*-
from base import page, crumbs, phero, cta, ARR, EXT, ORANGE_URL, GROUP_URL, TEL, ADDR, EMAIL, CEO, BIZNO, LEGAL_NAME
from draw import unit_svg, UNITS


def video_panel(name, poster, label, right, cap_b, cap_s, cls=""):
    return f'''<div class="vwrap {cls}">
  <div class="vpanel">
    <video data-auto muted loop playsinline preload="metadata" poster="/assets/video/{poster}"
           aria-label="{cap_b}">
      <source src="/assets/video/{name}-sm.mp4" type="video/mp4" media="(max-width:760px)">
      <source src="/assets/video/{name}.mp4" type="video/mp4">
    </video>
    <div class="vbar" aria-hidden="true"><span class="dot"></span>{label}<span class="r">{right}</span></div>
    <button class="vtoggle" type="button" aria-label="영상 일시정지"></button>
  </div>
  <div class="vcap"><b>{cap_b}</b><span>{cap_s}</span></div>
</div>'''


HOME = '''<main id="main">
<section class="hero">
  <div class="hero-in">
    <div>
      <span class="eyebrow">HMK STORAGE</span>
      <h1>비어 있는 층을<br>사람 없이 돌아가는<br><span class="accent">보관 시설</span>로 바꿉니다.</h1>
      <p class="lead">HMK 스토리지는 공실 상가와 유휴 지하층을 무인 공유창고 ‘오렌지’로 전환하고 운영하는 법인입니다. 입지 검토부터 유닛 설계와 시공, 오픈 이후의 출입·환경·보안 관제까지 외부에 맡기지 않고 직접 합니다.</p>
      <div class="hero-cta">
        <a class="btn btn-primary" href="/partners/landlord/">공간 검토 요청하기 ''' + ARR + '''</a>
        <a class="btn btn-ghost" href="/business/">사업구조 보기</a>
      </div>
      <p class="hero-note">보유하신 상가나 지하층의 활용을 고민하고 계신가요? 도면과 층 정보만 주시면 전환 가능 여부를 먼저 검토해 회신드립니다.</p>
    </div>
    ''' + video_panel("facility", "facility-poster.jpg", "ORANGE STORAGE · B1", "24H UNMANNED",
                      "무인으로 운영되는 유닛 구역",
                      "출입·환경·보안이 하나의 관제 시스템으로 묶여 있습니다") + '''
  </div>
  <div class="hero-steps"><ol>
    <li><span class="n">STEP 01</span><b>입지 검토</b><span>배후 수요와 층 조건 확인</span></li>
    <li><span class="n">STEP 02</span><b>설계 · 시공</b><span>유닛 배치와 설비 표준 시공</span></li>
    <li><span class="n">STEP 03</span><b>오픈</b><span>비대면 계약·결제 개시</span></li>
    <li><span class="n">STEP 04</span><b>무인 운영</b><span>24시간 관제와 유지보수</span></li>
  </ol></div>
</section>

<section class="sec" style="padding-top:clamp(56px,6vw,84px);padding-bottom:0">
  <div class="wrap"><div class="facts rv">
    <div class="fact"><div class="num">1,000<small>㎡ 미만</small></div><div class="lb">제2종 근린생활시설 기준</div><div class="sb">2025년 8월 26일 건축법 시행령 개정으로 공유보관시설이 용도에 명시됐습니다</div><span class="chip">제도 기준</span></div>
    <div class="fact"><div class="num">120<small>개 이상</small></div><div class="lb">매장당 설치 유닛 수</div><div class="sb">가변형 배치로 자투리 공간을 남기지 않습니다</div><span class="chip">시공 기준</span></div>
    <div class="fact"><div class="num">3<small>건</small></div><div class="lb">전환을 진행 중인 자산</div><div class="sb">일산 · 화성 · 강동</div><span class="chip">2026.08 기준</span></div>
    <div class="fact"><div class="num">24<small>시간</small></div><div class="lb">무인 운영 시간</div><div class="sb">출입통제 · 환경제어 · 영상 관제 통합</div><span class="chip">운영 체계</span></div>
  </div></div>
</section>

<section class="sec" style="padding-top:clamp(56px,6vw,84px)">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">WHAT WE DO</span><h2>공간을 나누는 일이 아니라<br>운영까지 끝내는 일입니다</h2></div>
      <p class="lead">유닛만 넣어두고 손을 떼면 시설은 금방 무너집니다. 저희는 설계 단계부터 10년 뒤의 유지보수를 계산해서 짓고, 오픈 이후에도 같은 조직이 관리합니다.</p>
    </div>
    <div class="grid g4">
      <div class="card rv"><span class="card-no">01</span><h3>전환 설계</h3><p>층 높이, 기둥 간격, 소방 동선을 실측해 유닛을 배치합니다. 통로 폭과 카트 회전 반경까지 도면에 반영합니다.</p></div>
      <div class="card rv"><span class="card-no">02</span><h3>표준 시공</h3><p>철제 구조물 유닛으로 전 구역을 시공하고, 전기·소방·공조·통신을 같은 사양으로 맞춥니다.</p></div>
      <div class="card rv"><span class="card-no">03</span><h3>무인 운영</h3><p>계약과 결제, 출입까지 모바일에서 끝납니다. 현장에 상주 인력을 두지 않습니다.</p></div>
      <div class="card rv"><span class="card-no">04</span><h3>관제와 유지보수</h3><p>온·습도와 화재 감지, 영상 관제를 하나의 화면에서 보고 이상이 잡히면 바로 조치합니다.</p></div>
    </div>
  </div>
</section>

<section class="sec sec-steel">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">UNIT SPEC</span><h2>세 가지 규격으로<br>같은 면적을 더 쓰게 합니다</h2></div>
      <p class="lead">기둥 폭 900mm를 기준으로 위아래를 나눕니다. 도어를 몇 개 두느냐만 달라질 뿐, 구조물과 잠금장치 사양은 전 유닛이 같습니다.</p>
    </div>
    <div class="units">''' + "".join(
    f'''<article class="unit rv"><div class="unit-draw">{unit_svg(k)}</div>
      <div class="unit-bd"><span class="unit-code">{code}</span><h3>{name}</h3>
      <div class="unit-dim">{dim}</div><p>{desc}</p>
      <div class="unit-use"><b>주로 이런 짐</b><br>{use}</div></div></article>'''
    for k, code, name, dim, desc, use in UNITS) + '''</div>
    <div class="rail rv" aria-label="현장 유닛 인덱스 예시">
      <span class="g">A01–21</span><span class="g">B01–21</span><span>L101–L120</span><span>L131–L150</span><span>S50–S100</span><span>R009</span>
      <span style="border-style:dashed;color:var(--ink-mute)">매장별 배치에 따라 부여</span>
    </div>
    <p class="lead rv" style="margin-top:22px;max-width:44em">유닛 구역은 알파벳과 번호로 나눕니다. 처음 온 고객도 벽면 사이니지만 보고 자기 유닛을 찾을 수 있도록 통로마다 구역 코드를 크게 붙입니다.</p>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">A DAY IN OPERATION</span><h2>직원이 없어도<br>하루가 그대로 굴러갑니다</h2></div>
      <p class="lead">고객이 오는 시간은 저마다 다릅니다. 사람이 지키고 있어야 하는 시설이라면 24시간 운영은 불가능합니다.</p>
    </div>
    <div class="split">
      ''' + video_panel("usage", "usage-poster.jpg", "ACCESS · QR AUTH", "NO STAFF ON SITE",
                        "예약한 고객이 직접 들어와 짐을 넣는 과정",
                        "결제가 유효한 고객만 자동으로 인증됩니다") + '''
      <div class="rv">
        <div class="floors">
          <div class="floor"><div class="lv">01</div><div><b>모바일로 유닛을 고르고 계약합니다</b><span>지점과 크기를 고른 뒤 본인 인증과 결제까지 앱에서 끝납니다. 방문 예약이나 서류 작성이 없습니다.</span></div></div>
          <div class="floor"><div class="lv">02</div><div><b>QR 코드로 출입문이 열립니다</b><span>결제가 유효한 기간에만 인증이 통과합니다. 출입 기록은 개인별로 자동 저장됩니다.</span></div></div>
          <div class="floor"><div class="lv">03</div><div><b>공용 카트로 유닛까지 옮깁니다</b><span>통로 폭과 회전 반경을 카트 기준으로 설계했습니다. 승강기에서 유닛까지 한 번에 이동합니다.</span></div></div>
          <div class="floor core"><div class="lv">24H</div><div><b>그동안 관제는 계속 돌아갑니다</b><span>온·습도, 화재 감지, 영상 관제가 멈추지 않습니다. 이상 신호가 잡히면 담당자에게 즉시 통보됩니다.</span></div></div>
        </div>
        <a class="btn btn-ghost" style="margin-top:24px" href="/orange/aiot/">AIoT 운영 체계 보기 ''' + ARR + '''</a>
      </div>
    </div>
  </div>
</section>

<section class="sec sec-navy">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">FOR BUILDING OWNERS</span><h2>공실이 길어진 층,<br>먼저 검토해 드립니다</h2></div>
      <p class="lead">수익을 약속드리지는 않습니다. 대신 이 공간이 보관 시설로 맞는지, 맞지 않는다면 왜 그런지를 검토 결과로 정확히 말씀드립니다.</p>
    </div>
    <div class="grid g3">
      <div class="card navy rv"><span class="card-no">검토 항목 01</span><h3>층과 구조</h3><p>층고, 기둥 간격, 바닥 하중, 승강기와 하역 동선을 봅니다. 지하층과 저층부가 특히 잘 맞습니다.</p></div>
      <div class="card navy rv"><span class="card-no">검토 항목 02</span><h3>용도와 면적</h3><p>해당 용도로 쓰는 바닥면적 합계가 1,000㎡ 미만인지, 용도변경이 필요한지를 확인합니다.</p></div>
      <div class="card navy rv"><span class="card-no">검토 항목 03</span><h3>배후 수요</h3><p>반경 내 주거 세대 수와 1인 가구 비중, 인근 사업체의 재고·문서 보관 수요를 함께 봅니다.</p></div>
    </div>
    <div class="rv" style="margin-top:28px;display:flex;gap:12px;flex-wrap:wrap">
      <a class="btn btn-white" href="/partners/landlord/">건물주 제안 절차 보기</a>
      <a class="btn btn-outline-w" href="/contact/?type=landlord">공간 정보 보내기</a>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">NETWORK</span><h2>전환을 진행 중인 자산</h2></div>
      <a class="link-more rv" href="/network/">전체 보기 ''' + ARR + '''</a>
    </div>
    <div class="grid g3">
      <a class="site-card rv" href="/network/#ilsan">
        <div class="ph"><img src="/assets/photo/corridor.jpg" alt="유닛 구역 통로 조성 예시" loading="lazy" width="1600" height="815"><span class="st st-build">조성 중</span></div>
        <div class="bd"><h3>일산 엠시티타워</h3><div class="addr">경기 고양시 일산동구 장항동 869<br>일산호수공원 인접</div>
          <dl><div><dt>Area</dt><dd>분양 179평</dd></div><div><dt>Exclusive</dt><dd>전용 71평</dd></div></dl>
          <ul class="pts"><li>단지 950세대와 오피스텔 646세대가 자체 배후</li><li>정발산역·마두역 도보권</li></ul>
          <span class="link-more" style="margin-top:16px">자세히 보기 ''' + ARR + '''</span></div>
      </a>
      <a class="site-card rv" href="/network/#hwaseong">
        <div class="ph"><img src="/assets/photo/signage.jpg" alt="유닛 구역 사이니지 예시" loading="lazy" width="1200" height="1196"><span class="st st-plan">계획</span></div>
        <div class="bd"><h3>화성 송산시티 L-Tower</h3><div class="addr">경기 화성시 새솔동<br>송산그린시티 중심상권 3층</div>
          <dl><div><dt>Area</dt><dd>분양 91.4평</dd></div><div><dt>Exclusive</dt><dd>전용 57.7평</dd></div></dl>
          <ul class="pts"><li>아파트 5개 단지 8,700세대 배후</li><li>1인·신혼 가구가 밀집한 세대 구성</li></ul>
          <span class="link-more" style="margin-top:16px">자세히 보기 ''' + ARR + '''</span></div>
      </a>
      <a class="site-card rv" href="/network/#gangdong">
        <div class="ph"><img src="/assets/photo/lounge.jpg" alt="라운지와 유닛 구역 조성 예시" loading="lazy" width="1600" height="941"><span class="st st-plan">계획</span></div>
        <div class="bd"><h3>강동 로데오팰리스</h3><div class="addr">서울 강동구 천호동 453-5<br>지하 1층 B103</div>
          <dl><div><dt>Area</dt><dd>분양 90평</dd></div><div><dt>Exclusive</dt><dd>전용 60평</dd></div></dl>
          <ul class="pts"><li>천호역 5·8호선 생활권</li><li>지하 단일 공간으로 유닛 배치 효율이 높음</li></ul>
          <span class="link-more" style="margin-top:16px">자세히 보기 ''' + ARR + '''</span></div>
      </a>
    </div>
  </div>
</section>

<section class="sec sec-soft">
  <div class="wrap">
    <div class="split">
      <div class="rv">
        <span class="eyebrow">ORANGE</span>
        <h2 style="margin:18px 0 18px">고객이 만나는 이름은<br>‘공유창고 오렌지’입니다</h2>
        <p class="lead">HMK 스토리지가 짓고 운영하는 시설의 브랜드입니다. 지점 찾기와 유닛 예약, 계약과 결제는 오렌지 고객 사이트에서 진행됩니다.</p>
        <ul class="prose" style="margin-top:22px"><li>0.25평 큐브부터 대형 룸까지 짐 양에 맞춰 고를 수 있습니다</li><li>라운지와 패킹 테이블을 두어 짐을 정리하고 갈 수 있게 했습니다</li><li>구역 코드와 바닥 유도선으로 처음 와도 길을 헤매지 않습니다</li></ul>
        <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:26px">
          <a class="btn btn-primary" href="''' + ORANGE_URL + '''" target="_blank" rel="noopener">오렌지 이용 사이트 ''' + EXT + '''</a>
          <a class="btn btn-ghost" href="/orange/">브랜드 소개</a>
        </div>
      </div>
      <figure class="figure rv">
        <img src="/assets/photo/facade.jpg" alt="공유창고 오렌지 매장 파사드와 라운지 컨셉" loading="lazy" width="1600" height="1182">
        <figcaption>매장 파사드 컨셉 — 유닛 구역과 무인 카페·라운지를 한 층에 배치합니다</figcaption>
      </figure>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">NEWS</span><h2>소식</h2></div>
      <a class="link-more rv" href="/news/">전체 보기 ''' + ARR + '''</a>
    </div>
    <div class="grid g3">
      <a class="post-card rv" href="/news/"><div class="post-meta"><span class="post-cat">법인 소식</span><span class="post-date">2026.08.20</span></div>
        <h3>HMK 스토리지 법인 홈페이지를 새로 열었습니다</h3><p>사업 소개와 파트너 문의 창구를 한곳으로 정리했습니다.</p></a>
      <a class="post-card rv" href="/news/"><div class="post-meta"><span class="post-cat">지점</span><span class="post-date">2026.08.12</span></div>
        <h3>일산 엠시티타워 공유창고 조성에 들어갔습니다</h3><p>복합 상가의 공실 구간을 무인 보관 시설로 전환합니다.</p></a>
      <a class="post-card rv" href="/news/"><div class="post-meta"><span class="post-cat">제도</span><span class="post-date">2026.07.28</span></div>
        <h3>공유보관시설, 무엇이 달라졌나</h3><p>건축법 시행령 개정 이후 설치 기준을 정리했습니다.</p></a>
    </div>
  </div>
</section>
''' + cta("보유하신 공간, 한번 보내주시겠습니까",
          "층·면적·도면만 주시면 보관 시설로 맞는 조건인지 검토해 회신드립니다. 검토 결과는 무료이며, 진행 여부는 그다음에 판단하셔도 됩니다.",
          ("/contact/?type=landlord", "공간 정보 보내기"), ("/partners/landlord/", "검토 절차 보기")) + '''
</main>'''


def build():
    return [
        ("index.html",
         page("/", "HMK 스토리지 — 무인 공유창고 조성·운영",
              "공실 상가와 유휴 지하층을 무인 공유창고 오렌지로 전환하고 운영하는 법인. 입지 검토·설계·시공부터 24시간 AIoT 관제까지 직접 수행합니다.",
              "", HOME,
              extra_head='''<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Organization","name":"HMK 스토리지","legalName":"''' + LEGAL_NAME + '''","alternateName":"HMK Storage","url":"https://hmkstorage.com","logo":"https://hmkstorage.com/assets/logo.png","parentOrganization":{"@type":"Organization","name":"HMK 홀딩스그룹","url":"''' + GROUP_URL + '''"},"address":{"@type":"PostalAddress","streetAddress":"논현동 203, 3층","addressLocality":"강남구","addressRegion":"서울특별시","addressCountry":"KR"},"contactPoint":{"@type":"ContactPoint","telephone":"+82-''' + TEL + '''","contactType":"customer service","availableLanguage":"Korean"},"taxID":"''' + BIZNO + '''"}
</script>
'''))]
