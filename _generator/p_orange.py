# -*- coding: utf-8 -*-
from base import page, crumbs, phero, cta, ARR, EXT, ORANGE_URL
from draw import unit_svg, UNITS

CB = [("/orange/", "공유창고 오렌지")]

# ---------------------------------------------------------------- 브랜드
BRANDP = crumbs(CB + [(None, "브랜드 소개")]) + phero(
    "ORANGE / BRAND", "공유창고 오렌지",
    "HMK 스토리지가 짓고 운영하는 무인 보관 시설의 브랜드입니다. 예약과 계약은 오렌지 고객 사이트에서 진행됩니다."
) + '''
<section class="sec">
  <div class="wrap">
    <div class="split">
      <div class="rv">
        <span class="eyebrow">BRAND STATEMENT</span>
        <h2 style="margin:18px 0 20px">공간은 넓히고<br>짐은 가볍게</h2>
        <p class="lead">집을 넓힐 수는 없습니다. 대신 짐이 갈 곳을 만들면 사는 공간이 넓어집니다. 오렌지는 그 자리를 도심 안에, 걸어갈 수 있는 거리에 두는 것을 목표로 합니다.</p>
        <p class="lead" style="margin-top:16px">이름은 단순합니다. 창고는 어둡고 차가운 곳이라는 인상을 바꾸고 싶었습니다. 밝고, 눈에 잘 띄고, 한 번 보면 기억에 남는 색을 골랐습니다.</p>
        <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:28px">
          <a class="btn btn-primary" href="''' + ORANGE_URL + '''" target="_blank" rel="noopener">지점·유닛 보러 가기 ''' + EXT + '''</a>
          <a class="btn btn-ghost" href="/orange/units/">유닛 규격 보기</a>
        </div>
      </div>
      <figure class="figure rv">
        <img src="/assets/photo/lounge.jpg" alt="공유창고 오렌지 유닛 구역과 라운지" loading="lazy" width="1600" height="941">
        <figcaption>유닛 구역과 라운지를 한 층에 둡니다 — 조성 예시</figcaption>
      </figure>
    </div>
  </div>
</section>

<section class="sec sec-steel">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">CUSTOMER VALUE</span><h2>고객이 실제로<br>겪게 되는 것</h2></div>
      <p class="lead">브랜드는 문장이 아니라 경험에서 만들어집니다. 오렌지에서 달라지는 부분을 적었습니다.</p>
    </div>
    <div class="grid g3">
      <div class="card rv"><div class="card-ic"><svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 10h18M9 4v16"/></svg></div>
        <h3>짐 양에 맞춰 고릅니다</h3><p>0.25평 큐브부터 대형 룸까지 있습니다. 필요 이상으로 큰 칸을 빌리고 빈자리를 놀릴 이유가 없습니다.</p></div>
      <div class="card rv"><div class="card-ic"><svg viewBox="0 0 24 24"><rect x="4.5" y="10" width="15" height="10" rx="2"/><path d="M8 10V7a4 4 0 018 0v3"/></svg></div>
        <h3>내 짐은 나만 엽니다</h3><p>유닛마다 개별 잠금장치가 있고, 출입은 결제가 유효한 기간에만 인증됩니다. 이력은 개인별로 남습니다.</p></div>
      <div class="card rv"><div class="card-ic"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5"/><path d="M12 7v5l3.4 2"/></svg></div>
        <h3>시간에 매이지 않습니다</h3><p>영업시간을 기다릴 필요가 없습니다. 밤이든 새벽이든 필요할 때 가서 꺼내면 됩니다.</p></div>
      <div class="card rv"><div class="card-ic"><svg viewBox="0 0 24 24"><path d="M4 18V8.5L12 4l8 4.5V18"/><path d="M4 18h16M9.5 18v-5h5v5"/></svg></div>
        <h3>정리하고 갈 자리가 있습니다</h3><p>패킹 테이블과 라운지를 둡니다. 박스를 정리하거나 잠깐 쉬었다 갈 수 있습니다.</p></div>
      <div class="card rv"><div class="card-ic"><svg viewBox="0 0 24 24"><path d="M12 3l7.5 3.6v5.2c0 4.3-3.1 7.6-7.5 9.2-4.4-1.6-7.5-4.9-7.5-9.2V6.6z"/><path d="M9 12.2l2.2 2.2 4-4.3"/></svg></div>
        <h3>보관 환경을 관리합니다</h3><p>온·습도를 조절하고 청결 상태를 정기 점검합니다. 의류와 서적, 취미 장비를 오래 두어도 상하지 않게 합니다.</p></div>
      <div class="card rv"><div class="card-ic"><svg viewBox="0 0 24 24"><path d="M4 7h11v9H4z"/><path d="M15 10h3.4l2.1 3v3H15z"/><circle cx="7.5" cy="18" r="1.8"/><circle cx="17.5" cy="18" r="1.8"/></svg></div>
        <h3>옮기는 것도 돕습니다</h3><p>공용 카트를 두고, 필요하시면 이사·운반 업체 연계를 안내합니다. 짐을 옮기는 부담부터 줄이는 것이 먼저입니다.</p></div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">WHO USES IT</span><h2>어떤 분들이 쓰시나요</h2></div>
    </div>
    <div class="grid g3">
      <div class="card rv"><span class="card-no">개인 고객</span><h3>집이 좁아졌을 때</h3>
        <ul class="pts"><li>계절 옷과 이불, 난방·냉방 가전</li><li>캠핑·스키·보드·낚시 장비</li><li>이사 사이의 임시 보관</li><li>아이 물건, 추억이 담긴 짐</li></ul>
        <p style="margin-top:16px">집안 공간이 부족한 분, 이사를 앞두고 짐 둘 곳이 필요한 분께 맞습니다.</p></div>
      <div class="card rv"><span class="card-no">기업 고객</span><h3>사무실 밖에 둘 곳이 필요할 때</h3>
        <ul class="pts"><li>보관 의무가 있는 서류와 장부</li><li>온라인 판매 재고와 포장 자재</li><li>사무용품, 행사 비품</li><li>소규모 물류 거점</li></ul>
        <p style="margin-top:16px">별도 창고를 임차하기에는 물량이 적은 중소기업과 온라인 셀러에게 맞습니다.</p></div>
      <div class="card rv"><span class="card-no">특수 보관</span><h3>환경 관리가 필요할 때</h3>
        <ul class="pts"><li>온·습도 관리가 필요한 물품</li><li>악기, 예술품, 수집품</li><li>와인 등 보관 조건이 까다로운 품목</li><li>중요 서류와 데이터 백업 자료</li></ul>
        <p style="margin-top:16px">일반 유닛과 분리해 별도 환경으로 관리하는 구역을 둡니다. 지점별로 운영 여부가 다릅니다.</p></div>
    </div>
  </div>
</section>

<section class="sec sec-soft">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">SPACE DESIGN</span><h2>매장을 이렇게 만듭니다</h2></div>
      <p class="lead">색과 사이니지, 동선을 통일합니다. 어느 지점에 가도 같은 방식으로 길을 찾을 수 있어야 합니다.</p>
    </div>
    <div class="gal">
      <figure class="rv"><img src="/assets/photo/facade.jpg" alt="매장 파사드와 라운지 컨셉" loading="lazy"><figcaption>파사드 — 밖에서 안이 보이도록 열어 둡니다</figcaption></figure>
      <figure class="rv"><img src="/assets/photo/signage.jpg" alt="유닛 구역 벽면 사이니지" loading="lazy"><figcaption>구역 사이니지 — 벽면에 코드를 크게 붙입니다</figcaption></figure>
      <figure class="rv"><img src="/assets/photo/wayfinding2.jpg" alt="바닥 유도선과 방향 안내" loading="lazy"><figcaption>바닥 유도선 — 통로마다 방향을 표시합니다</figcaption></figure>
      <figure class="rv"><img src="/assets/photo/corridor.jpg" alt="알파벳으로 나뉜 유닛 구역" loading="lazy"><figcaption>구역 구분 — 알파벳으로 블록을 나눕니다</figcaption></figure>
      <figure class="rv"><img src="/assets/photo/entrance.jpg" alt="매장 입구 안내" loading="lazy"><figcaption>입구 — 이용 방법을 벽면에 정리해 둡니다</figcaption></figure>
      <figure class="rv"><img src="/assets/photo/lounge.jpg" alt="라운지와 커뮤니티 공간" loading="lazy"><figcaption>라운지 — 자투리 공간을 쉬는 자리로 돌립니다</figcaption></figure>
    </div>
    <p class="note-plain rv" style="margin-top:20px">위 이미지는 인테리어 기본 컨셉 자료입니다. 지점별 면적과 층 조건에 따라 실제 구성은 달라집니다.</p>
  </div>
</section>
''' + cta("가까운 지점을 찾고 계신가요",
          "지점 위치와 유닛 크기, 이용 요금은 오렌지 고객 사이트에서 확인하실 수 있습니다.",
          (ORANGE_URL, "오렌지 사이트 열기"), ("/network/", "지점 네트워크 보기"))

# ---------------------------------------------------------------- 유닛과 공간
UNITSP = crumbs(CB + [(None, "유닛과 공간")]) + phero(
    "ORANGE / UNITS", "유닛과 공간",
    "기둥 폭 900mm를 기준으로 위아래를 나눕니다. 도어 수만 달라질 뿐, 구조물과 잠금 사양은 전 유닛이 같습니다."
) + '''
<section class="sec">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">UNIT TYPES</span><h2>세 가지 기본 규격</h2></div>
      <p class="lead">모든 유닛은 바닥에서 2,000mm 높이로 맞춰집니다. 그 안을 몇 칸으로 나누느냐가 타입을 결정합니다.</p>
    </div>
    <div class="units">''' + "".join(
    f'''<article class="unit rv"><div class="unit-draw">{unit_svg(k)}</div>
      <div class="unit-bd"><span class="unit-code">{code}</span><h3>{name}</h3>
      <div class="unit-dim">{dim}</div><p>{desc}</p>
      <div class="unit-use"><b>주로 이런 짐</b><br>{use}</div></div></article>'''
    for k, code, name, dim, desc, use in UNITS) + '''</div>
    <div class="note-box rv" style="margin-top:24px"><b>가변형 배치</b> 위 세 가지를 기본으로 하되, 매장 면적과 기둥 위치에 따라 조합을 바꿉니다. 자투리가 남지 않도록 배치하는 것이 설계의 목표입니다. 대형 짐을 위한 룸 타입은 지점별로 별도 구성합니다.</div>
  </div>
</section>

<section class="sec sec-steel">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">SPECIFICATION</span><h2>시공 사양</h2></div>
      <p class="lead">전 지점 동일 사양으로 시공합니다. 오래 쓰는 시설이라 초기 자재 선택이 가장 중요합니다.</p>
    </div>
    <div class="tbl-wrap rv"><div class="tbl-scroll"><table class="tbl">
      <tbody>
        <tr><th scope="row">기본 치수</th><td>가로 900 × 세로 900 × 높이 2,000 <span class="mono">(mm)</span></td></tr>
        <tr><th scope="row">단 구성</th><td>1단(2,000) · 2단(1,000 × 2) · 3단(670 + 665 + 665)</td></tr>
        <tr><th scope="row">다리 높이</th><td><span class="mono">70mm</span> — 바닥과 띄워 습기와 청소 문제를 줄입니다</td></tr>
        <tr><th scope="row">상부 마감</th><td><span class="mono">130mm</span> — 천장과의 간격을 마감재로 처리합니다</td></tr>
        <tr><th scope="row">구조</th><td>고내구성 철제 구조물 100% 시공</td></tr>
        <tr><th scope="row">조명</th><td>하부 각파이프에 자석 LED 바 설치 · 간접조명 배선 별도 인입</td></tr>
        <tr><th scope="row">잠금</th><td>유닛별 개별 잠금 · 출입문은 QR 인증 연동</td></tr>
        <tr><th scope="row">환경</th><td>온·습도 센서 설치 · 특수 보관 구역은 항온항습 별도 운영</td></tr>
      </tbody>
    </table></div></div>
    <p class="note-plain rv" style="margin-top:16px">치수는 인테리어 기본 컨셉 기준입니다. 층고와 기둥 조건에 따라 지점별로 조정될 수 있습니다.</p>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">WAYFINDING</span><h2>길을 찾는 방식</h2></div>
      <p class="lead">무인 시설에서 안내 직원은 없습니다. 대신 벽과 바닥이 안내를 대신합니다.</p>
    </div>
    <div class="split">
      <div class="rv">
        <div class="floors">
          <div class="floor"><div class="lv">01</div><div><b>구역을 알파벳으로 나눕니다</b><span>A, B, C… 블록 단위로 나누고 통로 입구 벽면에 크게 표시합니다.</span></div></div>
          <div class="floor"><div class="lv">02</div><div><b>유닛마다 번호를 붙입니다</b><span>L101, S50, R009처럼 타입과 번호를 조합합니다. 예약할 때 받은 번호를 그대로 찾으면 됩니다.</span></div></div>
          <div class="floor"><div class="lv">03</div><div><b>바닥에 유도선을 깝니다</b><span>구역별로 다른 선을 따라가면 자기 유닛 앞에 도착합니다.</span></div></div>
          <div class="floor core"><div class="lv">04</div><div><b>입구에 이용 방법을 붙입니다</b><span>처음 오신 분이 안내 없이 이용할 수 있도록 절차를 벽면에 정리해 둡니다.</span></div></div>
        </div>
        <div class="rail" aria-label="유닛 코드 표기 예시">
          <span class="g">A01–21</span><span class="g">B01–21</span><span>L101–L120</span><span>L131–L150</span><span>S50–S100</span><span>R009</span>
        </div>
      </div>
      <figure class="figure rv">
        <img src="/assets/photo/signage.jpg" alt="벽면 구역 사이니지와 유닛 번호 표기" loading="lazy" width="1200" height="1196">
        <figcaption>구역 코드는 통로 어디에서 보아도 읽히도록 크게 붙입니다</figcaption>
      </figure>
    </div>
  </div>
</section>

<section class="sec sec-soft">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">BEYOND STORAGE</span><h2>보관 말고도<br>쓰이는 공간</h2></div>
      <p class="lead">유닛 사이의 애매한 자리는 유닛으로 쓸 수 없습니다. 그 자리를 놀리지 않고 고객 공간으로 돌립니다.</p>
    </div>
    <div class="grid g4">
      <div class="card rv"><h3 style="font-size:18px">라운지</h3><p>짐을 정리하거나 잠시 쉬었다 갈 수 있는 자리입니다.</p></div>
      <div class="card rv"><h3 style="font-size:18px">패킹 테이블</h3><p>박스를 열고 다시 싸는 작업을 유닛 앞에서 하지 않아도 됩니다.</p></div>
      <div class="card rv"><h3 style="font-size:18px">파우더룸</h3><p>옷을 보관하고 갈아입는 고객을 위한 공간입니다. 지점별로 운영합니다.</p></div>
      <div class="card rv"><h3 style="font-size:18px">무인 카페</h3><p>24시간 열려 있는 음료 데스크를 둡니다. 지점별로 운영합니다.</p></div>
    </div>
  </div>
</section>
''' + cta("유닛 크기와 요금이 궁금하시다면",
          "지점별 유닛 현황과 이용 요금은 오렌지 고객 사이트에서 확인하실 수 있습니다.",
          (ORANGE_URL, "오렌지 사이트 열기"), ("/orange/aiot/", "운영 체계 보기"))

# ---------------------------------------------------------------- AIoT
AIOT = crumbs(CB + [(None, "AIoT 운영·관제")]) + phero(
    "ORANGE / AIoT", "AIoT 운영·관제",
    "예약과 결제, 출입통제, 환경제어, 영상 관제를 하나의 시스템으로 묶습니다. 사람이 없어도 운영 품질이 흔들리지 않게 하는 장치입니다."
) + '''
<section class="sec">
  <div class="wrap">
    <div class="grid g4">
      <div class="card rv"><div class="card-ic"><svg viewBox="0 0 24 24"><rect x="3.5" y="3.5" width="7" height="7" rx="1"/><rect x="13.5" y="3.5" width="7" height="7" rx="1"/><rect x="3.5" y="13.5" width="7" height="7" rx="1"/><path d="M13.5 13.5h3v3h-3zM18 18h2.5v2.5H18z"/></svg></div>
        <h3>출입통제</h3><p>QR 코드 기반 비대면 인증으로 출입을 관리합니다. 결제가 유효한 고객만 통과하고, 출입 이력은 개인별로 자동 저장됩니다.</p></div>
      <div class="card rv"><div class="card-ic"><svg viewBox="0 0 24 24"><path d="M10 13.5V5.2a2.2 2.2 0 114.4 0v8.3"/><circle cx="12.2" cy="16.6" r="3.6"/><path d="M6 8h2.4M6 11h2.4"/></svg></div>
        <h3>환경 제어</h3><p>온도와 습도를 자동으로 조절합니다. 의류와 서적, 취미 장비를 오래 두어도 상태가 유지되도록 관리합니다.</p></div>
      <div class="card rv"><div class="card-ic"><svg viewBox="0 0 24 24"><path d="M2.5 12S6 5.8 12 5.8 21.5 12 21.5 12 18 18.2 12 18.2 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="3"/></svg></div>
        <h3>보안 관제</h3><p>CCTV 실시간 모니터링과 이상 감지로 도난·침입 위험에 대응합니다. 화재 감지와 자동 소화 설비도 함께 연동합니다.</p></div>
      <div class="card rv"><div class="card-ic"><svg viewBox="0 0 24 24"><rect x="6.5" y="2.5" width="11" height="19" rx="2.4"/><path d="M10.5 5.5h3M12 18.2h.01"/></svg></div>
        <h3>전용 앱</h3><p>예약부터 결제, 이용, 해지까지 모바일에서 처리됩니다. 계약 만료일과 결제일 알림도 앱으로 안내합니다.</p></div>
    </div>
  </div>
</section>

<section class="sec sec-navy">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">CONTROL ROOM</span><h2>관제 화면에서<br>보는 것</h2></div>
      <p class="lead">지점 단위로 상태를 봅니다. 위험도에 따라 색이 달라지고, 조치가 필요한 항목만 위로 올라옵니다.</p>
    </div>
    <div class="grid g3">
      <div class="card navy rv"><span class="card-no">MONITOR 01</span><h3>유닛 현황</h3><p>평면도 위에 유닛별 계약 상태를 표시합니다. 어떤 크기가 먼저 차는지, 어느 구역이 비어 있는지 한눈에 보입니다.</p></div>
      <div class="card navy rv"><span class="card-no">MONITOR 02</span><h3>알람 센터</h3><p>화재 감지, 침입, 설비 이상, 온·습도 이탈을 한 곳에 모읍니다. 위험도 순으로 정렬되고 담당자에게 즉시 통보됩니다.</p></div>
      <div class="card navy rv"><span class="card-no">MONITOR 03</span><h3>출입 이력</h3><p>누가 언제 어느 유닛에 접근했는지 기록됩니다. 무인 시설에서 신뢰는 이 기록에서 나옵니다.</p></div>
    </div>
    <div class="rv" style="margin-top:28px">
      <div class="rail" style="margin-top:0" aria-label="관제 상태 표기">
        <span style="background:rgba(255,255,255,.1);border-color:rgba(255,255,255,.24);color:#fff">정상 · 중립색 표기</span>
        <span style="background:rgba(255,255,255,.1);border-color:rgba(255,255,255,.24);color:#F3C46E">주의 · 확인 필요</span>
        <span style="background:rgba(255,255,255,.1);border-color:rgba(255,255,255,.24);color:#F58A6E">위험 · 즉시 조치</span>
      </div>
      <p class="lead" style="margin-top:18px;max-width:44em">붉은색과 주황색은 위험도에만 씁니다. 정상 상태를 색으로 강조하면 경고가 눈에 들어오지 않습니다.</p>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">WHY UNMANNED</span><h2>사람을 두지 않는 이유</h2></div>
      <p class="lead">비용을 줄이기 위해서만은 아닙니다. 사람에 의존하는 운영은 지점이 늘어날수록 품질이 벌어집니다.</p>
    </div>
    <div class="spec">
      <div class="spec-row rv"><div class="spec-key"><span class="no">01</span><span class="t">24시간 운영이 가능해집니다</span></div>
        <div class="spec-val"><p>상주 인력을 두면 영업시간이 생깁니다. 고객이 짐을 찾아야 하는 시간은 저마다 다른데, 그 시간을 시설이 정하게 됩니다. 무인 운영은 이 제약을 없앱니다.</p></div></div>
      <div class="spec-row rv"><div class="spec-key"><span class="no">02</span><span class="t">지점마다 같은 수준을 유지합니다</span></div>
        <div class="spec-val"><p>절차가 시스템 안에 들어 있으면 담당자가 바뀌어도 처리 방식이 달라지지 않습니다. 지점이 늘어날 때 가장 먼저 무너지는 것이 이 일관성입니다.</p></div></div>
      <div class="spec-row rv"><div class="spec-key"><span class="no">03</span><span class="t">기록이 남습니다</span></div>
        <div class="spec-val"><p>출입, 알람, 조치 내역이 모두 시스템에 남습니다. 분쟁이 생겼을 때 기억이 아니라 기록으로 확인할 수 있습니다.</p></div></div>
      <div class="spec-row rv"><div class="spec-key"><span class="no">04</span><span class="t">데이터가 다음 판단을 만듭니다</span></div>
        <div class="spec-val"><p>지점별 가동률과 유닛 크기별 계약 추이가 실시간으로 모입니다. 다음 지점의 유닛 구성을 감이 아니라 실적으로 정할 수 있습니다.</p></div></div>
    </div>
  </div>
</section>

<section class="sec sec-steel">
  <div class="wrap">
    <div class="note-box rv"><b>기능 표기 기준</b> 이 페이지에 적힌 기능은 도입 완료된 항목과 개발·연동을 진행 중인 항목이 함께 있습니다. 지점별 실제 적용 범위는 조성 시점에 따라 다르며, 구체적인 사양이 필요하시면 문의해 주시면 현황 기준으로 안내드립니다.</div>
  </div>
</section>
''' + cta("시스템 사양이 필요하시다면",
          "장비 공급이나 시스템 연동을 검토 중이신 파트너께는 연동 규격 자료를 별도로 안내드립니다.",
          ("/partners/vendor/", "파트너 등록 안내"), ("/contact/?type=vendor", "문의하기"))


def build():
    return [
        ("orange/index.html",
         page("/orange/", "공유창고 오렌지 브랜드 소개 | HMK스토리지",
              "HMK스토리지가 짓고 운영하는 무인 공유창고 브랜드 ‘오렌지’. 개인·기업·특수보관 서비스와 라운지·사이니지 등 매장 공간 구성을 소개합니다.",
              "ORANGE", BRANDP, keywords="공유창고 오렌지,오렌지 스토리지,무인 창고 브랜드,짐보관 서비스,개인 창고")),
        ("orange/units/index.html",
         page("/orange/units/", "공유창고 유닛 크기·시공 사양 | 오렌지",
              "900×900×2,000mm 기준 세 가지 유닛 규격과 단 구성, 잠금·조명·환경 사양. 짐 양에 맞춰 고르는 창고 크기와 구역 사이니지 안내.",
              "ORANGE", UNITSP, keywords="공유창고 크기,창고 유닛 사이즈,셀프스토리지 규격,짐보관 창고 크기,창고 시공 사양")),
        ("orange/aiot/index.html",
         page("/orange/aiot/", "AIoT 무인 운영·관제 | 공유창고 오렌지",
              "QR 출입통제, 온·습도 환경제어, CCTV 보안 관제, 전용 앱을 하나로 묶은 24시간 무인 운영 체계와 관제 기준을 설명합니다.",
              "ORANGE", AIOT, keywords="무인 창고 운영,스마트 스토리지,IoT 출입통제,무인 관제 시스템,공유창고 보안")),
    ]
