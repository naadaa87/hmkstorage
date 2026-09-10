# -*- coding: utf-8 -*-
from base import page, cta, ARR, EXT, ORANGE_URL, GROUP_URL, TEL, LEGAL_NAME, BIZNO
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
      <h1>공간의 가치를 높이다,<br><span class="accent">Value-Up Storage</span></h1>
      <p class="lead">AI · IoT 기술과 혁신으로 만들어가는 국내 최대 스마트 스토리지 솔루션. HMK 스토리지는 직접 매입한 상업용부동산을 무인 공유창고 ‘오렌지’로 조성하고 운영하는 HMK 홀딩스그룹 계열사입니다. 그 자산이 스스로 값을 증명하게 만듭니다.</p>
      <div class="hero-cta">
        <a class="btn btn-primary" href="/partners/affiliate/">스토리지 파트너십 ''' + ARR + '''</a>
        <a class="btn btn-ghost" href="/business/">사업구조 보기</a>
      </div>
      <p class="hero-note">부동산 확보부터 유닛모듈 설계와 시공, 오픈 이후의 무인 관제까지 한 조직 안에서 처리합니다. 소유와 운영이 분리되지 않기 때문에 가능한 구조입니다.</p>
    </div>
    ''' + video_panel("facility", "facility-poster.jpg", "ORANGE STORAGE · B1", "24H UNMANNED",
                      "무인으로 운영되는 유닛 구역",
                      "출입·환경·보안이 하나의 관제 시스템으로 묶여 있습니다") + '''
  </div>
  <div class="hero-steps"><ol>
    <li><span class="n">STEP 01</span><b>직접 매입</b><span>저평가 자산 확보</span></li>
    <li><span class="n">STEP 02</span><b>유닛모듈 조성</b><span>공간효율 설계·시공</span></li>
    <li><span class="n">STEP 03</span><b>무인 운영</b><span>AIoT 관제로 24시간</span></li>
    <li><span class="n">STEP 04</span><b>자산가치 밸류업</b><span>운영 실적으로 재평가</span></li>
  </ol></div>
</section>

<section class="sec" style="padding-top:clamp(56px,6vw,84px);padding-bottom:0">
  <div class="wrap"><div class="facts rv">
    <div class="fact"><div class="num">3<small>건</small></div><div class="lb">직접 보유한 자산</div><div class="sb">일산 · 화성 · 강동 — 직접 매입해 조성을 진행 중입니다</div><span class="chip">2026.08 기준</span></div>
    <div class="fact"><div class="num">120<small>개 이상</small></div><div class="lb">매장당 설치 유닛 수</div><div class="sb">유닛모듈 설계로 자투리 공간을 남기지 않습니다</div><span class="chip">시공 기준</span></div>
    <div class="fact"><div class="num">24<small>시간</small></div><div class="lb">무인 운영 시간</div><div class="sb">출입통제 · 환경제어 · 영상 관제 통합</div><span class="chip">운영 체계</span></div>
    <div class="fact"><div class="num">1,000<small>㎡ 미만</small></div><div class="lb">제2종 근린생활시설 기준</div><div class="sb">2025년 8월 26일 건축법 시행령 개정으로 공유보관시설이 용도에 명시됐습니다</div><span class="chip">제도 기준</span></div>
  </div></div>
</section>

<section class="sec sec-soft" style="padding-top:clamp(56px,6vw,84px)">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">AT A GLANCE</span><h2>한눈에 보는<br>HMK 스토리지</h2></div>
      <p class="lead">처음 오셨다면 이 네 가지만 보셔도 됩니다. 더 자세한 내용은 각 항목의 링크에서 이어집니다.</p>
    </div>
    <dl class="glance">
      <div class="gl rv"><dt>어떤 회사인가요</dt>
        <dd>무인 공유창고(셀프스토리지)를 직접 짓고 운영하는 법인입니다. <b>HMK 홀딩스그룹</b>의 계열사로, 그룹이 확보한 건물의 지하층과 저층부를 보관 시설로 만듭니다.</dd>
        <a class="link-more" href="/company/message/">회사소개 ''' + ARR + '''</a></div>
      <div class="gl rv"><dt>무엇을 하나요</dt>
        <dd><b>상업용부동산</b>을 직접 매입하고, 900mm <b>유닛모듈</b>로 나누고, <b>AIoT 관제</b>로 사람 없이 24시간 운영합니다. 매입부터 운영까지 한 조직 안에서 처리합니다.</dd>
        <a class="link-more" href="/business/">사업구조 ''' + ARR + '''</a></div>
      <div class="gl rv"><dt>브랜드 이름은요</dt>
        <dd>고객이 만나는 이름은 <b>공유창고 오렌지</b>입니다. 0.25평 큐브부터 대형 룸까지 짐 양에 맞춰 고를 수 있고, 예약과 계약은 모바일에서 끝납니다.</dd>
        <a class="link-more" href="/orange/">브랜드 소개 ''' + ARR + '''</a></div>
      <div class="gl rv"><dt>왜 이렇게 하나요</dt>
        <dd>운영 실적이 쌓이면 자산은 산 가격이 아니라 <b>벌어들이는 수익</b>으로 평가받습니다. 소유와 운영이 한 법인 안에 있어 그 결과가 그대로 남습니다.</dd>
        <a class="link-more" href="/network/">보유 자산 ''' + ARR + '''</a></div>
    </dl>
  </div>
</section>

<section class="sec" style="padding-top:clamp(56px,6vw,84px)">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">WHAT WE DO</span><h2>HMK의 유닛모듈 노하우와<br>운영관리 솔루션</h2></div>
      <p class="lead">공간을 나누는 기술과 사람 없이 돌리는 기술, 두 가지가 함께 있어야 보관 시설이 자산으로 남습니다. 저희는 이 두 축을 직접 개발하고 직접 운영합니다.</p>
    </div>
    <div class="grid g4">
      <div class="card rv"><span class="card-no">01</span><h3>유닛모듈 설계</h3><p>층 높이와 기둥 간격, 소방 동선을 실측해 900mm 모듈로 배치합니다. 통로 폭과 카트 회전 반경까지 도면에 반영합니다.</p></div>
      <div class="card rv"><span class="card-no">02</span><h3>표준 시공</h3><p>철제 구조물 유닛으로 전 구역을 시공하고, 전기·소방·공조·통신을 같은 사양으로 맞춥니다. 지점이 늘어도 품질이 갈리지 않습니다.</p></div>
      <div class="card rv"><span class="card-no">03</span><h3>무인 운영</h3><p>계약과 결제, 출입까지 모바일에서 끝납니다. 현장에 상주 인력을 두지 않아 운영비가 고정되지 않습니다.</p></div>
      <div class="card rv"><span class="card-no">04</span><h3>관제와 유지보수</h3><p>온·습도와 화재 감지, 영상 관제를 하나의 화면에서 보고 이상이 잡히면 바로 조치합니다.</p></div>
    </div>
  </div>
</section>

<section class="sec sec-steel">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">UNIT MODULE</span><h2>최적화 유닛모듈 설계를 통한<br>공간효율화</h2></div>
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
    <p class="lead rv" style="margin-top:22px;max-width:46em">넓은 면적 하나를 통으로 임대하면 임대 단위는 하나입니다. 같은 면적을 120개가 넘는 칸으로 나누면 수요의 폭 자체가 달라집니다. 유닛모듈 설계는 그 차이를 만드는 작업입니다.</p>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">AIoT OPERATION</span><h2>AIoT 솔루션을 활용한<br>무인관제 운영관리</h2></div>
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
      <div><span class="eyebrow">ASSET VALUE-UP</span><h2>직접 매입한 자산의<br>가치를 저희가 올립니다</h2></div>
      <p class="lead">남의 건물을 채워드리는 사업이 아닙니다. HMK가 직접 매입한 상업용부동산을 공유창고로 조성하고 운영해, 매입 시점의 가격이 아니라 운영 실적으로 평가받는 자산으로 바꿉니다.</p>
    </div>
    <div class="grid g3">
      <div class="card navy rv"><span class="card-no">CYCLE 01</span><h3>확보</h3><p>그룹의 소싱 체계가 걸러낸 저평가 자산 중에서 보관 시설에 맞는 층을 직접 매입합니다. 층고와 하역 동선, 배후 세대 수를 매입 전에 확인합니다.</p></div>
      <div class="card navy rv"><span class="card-no">CYCLE 02</span><h3>조성과 운영</h3><p>유닛모듈로 임대 단위를 최대한 확보하고, AIoT 관제로 상주 인력 없이 운영합니다. 임대 수입은 늘고 운영비는 고정되지 않습니다.</p></div>
      <div class="card navy rv"><span class="card-no">CYCLE 03</span><h3>재평가</h3><p>운영 실적이 쌓이면 자산은 매입가가 아니라 벌어들이는 수익으로 평가받습니다. 소유와 운영이 한 법인 안에 있어 그 결과가 그대로 남습니다.</p></div>
    </div>
    <div class="rv" style="margin-top:28px;display:flex;gap:12px;flex-wrap:wrap">
      <a class="btn btn-white" href="/business/">사업구조 자세히 보기</a>
      <a class="btn btn-outline-w" href="/network/">보유 자산 보기</a>
    </div>
    <p class="lead rv" style="margin-top:24px;max-width:54em;font-size:14px">이 페이지는 회사의 사업 방식을 설명하기 위한 것이며, 투자 권유나 청약의 유인을 목적으로 하지 않습니다.</p>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">NETWORK</span><h2>직접 보유한 자산</h2></div>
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
      <div><span class="eyebrow">GROUP</span><h2>한 건물, 세 개의 사업</h2></div>
      <p class="lead">HMK 홀딩스그룹은 확보한 건물을 층별로 나눠 씁니다. HMK 스토리지는 그중 지하층의 공유창고를 맡습니다.</p>
    </div>
    <div class="split top">
      <div class="rv"><div class="floors">
        <div class="floor"><div class="lv">2F</div><div><b>HMK 라이브커머스</b><span>방송 제작·송출과 셀러 통합관리</span></div></div>
        <div class="floor"><div class="lv">1F</div><div><b>HMK 오렌지마켓</b><span>창고형 할인매장과 공동구매</span></div></div>
        <div class="floor core"><div class="lv">B1</div><div><b>HMK 스토리지 — 공유창고 오렌지</b><span>무인 보관 시설의 조성과 운영을 맡습니다</span></div></div>
      </div></div>
      <div class="rv">
        <p class="lead">한 건물에서 세 가지 수익이 동시에 발생합니다. 층마다 다른 임차인을 찾는 대신, 그룹이 직접 세 개의 사업을 넣어 건물 전체의 운영 실적을 만듭니다.</p>
        <p class="lead" style="margin-top:14px">공유창고는 유동 인구에 기대지 않는 사업이라 임대료가 낮은 지하층에서 오히려 효율이 좋습니다. 지상층은 매출이 나오는 사업이 쓰고, 지하층은 보관 시설이 채우는 구조입니다.</p>
        <a class="btn btn-ghost" style="margin-top:24px" href="''' + GROUP_URL + '''" target="_blank" rel="noopener">HMK 홀딩스그룹 ''' + EXT + '''</a>
      </div>
    </div>
  </div>
</section>

<section class="sec sec-steel">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">NEWS</span><h2>소식</h2></div>
      <a class="link-more rv" href="/news/">전체 보기 ''' + ARR + '''</a>
    </div>
    <div class="grid g3">
      <a class="post-card rv" href="/news/"><div class="post-meta"><span class="post-cat">법인 소식</span><span class="post-date">2026.08.20</span></div>
        <h3>HMK 스토리지 법인 홈페이지를 새로 열었습니다</h3><p>사업 소개와 파트너십 문의 창구를 한곳으로 정리했습니다.</p></a>
      <a class="post-card rv" href="/news/"><div class="post-meta"><span class="post-cat">자산</span><span class="post-date">2026.08.12</span></div>
        <h3>일산 엠시티타워 공유창고 조성에 들어갔습니다</h3><p>그룹이 확보한 복합 상가를 무인 보관 시설로 조성합니다.</p></a>
      <a class="post-card rv" href="/news/"><div class="post-meta"><span class="post-cat">제도</span><span class="post-date">2026.07.28</span></div>
        <h3>공유보관시설, 무엇이 달라졌나</h3><p>건축법 시행령 개정 이후 설치 기준을 정리했습니다.</p></a>
    </div>
  </div>
</section>
''' + cta("함께 만들 파트너를 찾고 있습니다",
          "고객을 연결해 주실 제휴 법인, 시설을 함께 지을 시공·공급 파트너 모두 환영합니다. 어떤 협력이 가능한지 함께 찾아보겠습니다.",
          ("/partners/affiliate/", "스토리지 파트너십"), ("/business/", "사업구조 보기")) + '''
</main>'''


def build():
    return [
        ("index.html",
         page("/", "HMK스토리지 | 무인공유창고 부동산 밸류업 플랫폼 · 셀프스토리지",
              "상업용부동산을 직접 매입해 무인 공유창고 ‘오렌지’로 조성·운영하는 HMK홀딩스그룹 계열사. 유닛모듈 설계와 AIoT 무인관제로 셀프스토리지를 만들고 자산가치를 높입니다.",
              "", HOME,
              keywords="HMK스토리지,HMK스토리지 회사,무인공유창고,부동산 밸류업,상업용부동산 밸류업,상업용부동산 플랫폼,공유창고 오렌지,무인 공유창고,셀프스토리지 회사,스마트 스토리지,Value-Up Storage",
              ))]

