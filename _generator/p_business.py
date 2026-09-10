# -*- coding: utf-8 -*-
from base import page, crumbs, phero, cta, ARR, EXT, ORANGE_URL

CB = [("/business/", "사업모델")]

# ---------------------------------------------------------------- 사업구조
MODEL = crumbs(CB + [(None, "공유창고 사업구조")]) + phero(
    "BUSINESS / MODEL", "공유창고 사업구조",
    "부동산을 직접 사서 유닛모듈로 나누고, 사람 없이 돌아가게 만든 뒤 운영합니다. 매입부터 밸류업까지 네 단계가 한 조직 안에서 이어집니다."
) + '''
<section class="sec">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">WHY IT WORKS</span><h2>같은 면적에서<br>더 많은 칸이 나옵니다</h2></div>
      <p class="lead">넓은 면적을 통으로 임대하면 임대 단위는 하나입니다. 같은 면적을 120개가 넘는 칸으로 나누면 수요의 폭 자체가 달라집니다. 이것이 자산가치를 올리는 첫 번째 지렛대입니다.</p>
    </div>
    <div class="split">
      <div class="rv">
        <div class="floors">
          <div class="floor"><div class="lv">기존</div><div><b>단일 임차 구조</b><span>넓은 면적을 통으로 쓸 임차인 하나에 임대 수입 전체가 걸립니다. 그 임차인이 나가면 층 전체가 멈춥니다.</span></div></div>
          <div class="floor core"><div class="lv">전환</div><div><b>유닛 분할 구조</b><span>0.25평 큐브부터 대형 룸까지 나눕니다. 한 사람이 통째로 쓸 필요가 없으니 임차인을 찾는 방식 자체가 달라집니다.</span></div></div>
          <div class="floor"><div class="lv">운영</div><div><b>무인 운영</b><span>상주 인력이 없어 인건비가 들지 않습니다. 계약과 결제, 출입이 모두 자동으로 처리됩니다.</span></div></div>
        </div>
        <div class="note-plain" style="margin-top:20px">조성 효과는 층 조건과 배후 수요에 따라 달라집니다. 매입 전 실측과 상권 분석으로 자산별 유닛 구성을 따로 잡습니다.</div>
      </div>
      <figure class="figure rv">
        <img src="/assets/photo/corridor.jpg" alt="구역별로 나뉜 유닛 통로" loading="lazy" width="1600" height="815">
        <figcaption>구역을 알파벳으로 나누고 유닛마다 번호를 부여합니다 — 조성 예시</figcaption>
      </figure>
    </div>
  </div>
</section>

<section class="sec sec-steel">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">FOUR STAGES</span><h2>네 단계를 직접 합니다</h2></div>
      <p class="lead">확보, 조성, 운영, 확장. 어느 한 단계라도 밖으로 나가면 판단이 늦어지고 책임이 흐려집니다.</p>
    </div>
    <div class="grid g4">
      <div class="card rv"><span class="card-no">STAGE 01</span><h3>직접 매입</h3><p>그룹의 소싱 체계가 걸러낸 저평가 자산 중에서 보관 시설에 맞는 층을 직접 삽니다. 임차가 아니라 소유이기 때문에 조성과 운영을 저희 판단으로 결정합니다.</p>
        <ul class="pts"><li>경·공매, 급매 등 저평가 물건 중심</li><li>권리관계 정리까지 확인</li></ul></div>
      <div class="card rv"><span class="card-no">STAGE 02</span><h3>시설 조성</h3><p>실측 도면을 기준으로 유닛을 배치하고 전기·소방·공조를 표준 사양으로 시공합니다. 라운지와 카트 동선도 같이 설계합니다.</p>
        <ul class="pts"><li>철제 구조물 유닛 100% 시공</li><li>전 지점 동일 사양</li></ul></div>
      <div class="card rv"><span class="card-no">STAGE 03</span><h3>무인 운영</h3><p>비대면 계약·결제와 스마트 출입으로 상주 인력 없이 운영합니다. 관제는 24시간 돌아갑니다.</p>
        <ul class="pts"><li>월·연 정기 결제 구조</li><li>이상 알람 즉시 통보</li></ul></div>
      <div class="card navy rv"><span class="card-no">STAGE 04</span><h3>자산가치 밸류업</h3><p>운영 실적이 쌓이면 자산은 매입가가 아니라 벌어들이는 수익으로 평가받습니다. 그 결과는 자산을 소유한 저희에게 그대로 남습니다.</p>
        <ul class="pts"><li>운영 데이터로 다음 매입 판단</li><li>가맹 없이 직영으로 확장</li></ul></div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">OUR APPROACH</span><h2>싸게 사는 것보다<br>무엇으로 쓸지가 먼저입니다</h2></div>
      <p class="lead">가격만 보고 산 부동산은 임차가 채워지지 않으면 그대로 부담이 됩니다. 그래서 저희는 임대 상품을 먼저 정하고, 거기에 맞는 물건을 찾아 매입합니다.</p>
    </div>
    <div class="spec">
      <div class="spec-row rv"><div class="spec-key"><span class="no">01</span><span class="t">상품을 먼저 정합니다</span></div>
        <div class="spec-val"><p>무인 공유창고라는 임대 상품의 조건이 먼저 있습니다. 층고 2.7m 이상, 기둥 간격, 하역이 가능한 승강기, 소방 동선. 이 조건을 만족하는 공간만 후보가 됩니다.</p></div></div>
      <div class="spec-row rv"><div class="spec-key"><span class="no">02</span><span class="t">지하와 저층을 봅니다</span></div>
        <div class="spec-val"><p>보관 시설은 유동 인구에 기대지 않습니다. 창밖 풍경도, 간판 노출도 매출과 큰 관계가 없습니다. 그래서 매입 단가가 낮은 지하층에서 오히려 효율이 좋습니다. 같은 돈으로 더 넓은 면적을 확보할 수 있습니다.</p></div></div>
      <div class="spec-row rv"><div class="spec-key"><span class="no">03</span><span class="t">배후 수요를 셉니다</span></div>
        <div class="spec-val">
          <ul><li>반경 1km 내 주거 세대 수와 1인 가구 비중</li><li>오피스텔·도시형 생활주택 등 수납이 부족한 주거 형태</li><li>인근 사업체의 재고·문서 보관 수요</li><li>이사 수요가 반복해서 발생하는 상권인지</li></ul></div></div>
      <div class="spec-row rv"><div class="spec-key"><span class="no">04</span><span class="t">용도를 확인합니다</span></div>
        <div class="spec-val"><p>공유보관시설로 쓰는 바닥면적 합계가 같은 건축물 안에서 1,000㎡ 미만이면 제2종 근린생활시설로 분류됩니다. 이 기준과 용도변경 필요 여부를 매입 전에 확인하고, 기준을 넘는 물건은 후보에서 제외합니다.</p></div></div>
    </div>
  </div>
</section>

<section class="sec sec-soft">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">OPERATING PRINCIPLES</span><h2>운영에서 지키는 것</h2></div>
    </div>
    <div class="grid g3">
      <div class="card rv"><h3>소유와 운영을 한 법인에</h3><p>부동산을 직접 사서 직접 운영합니다. 임대인의 동의를 구할 일이 없으니 시설 개선도, 유닛 재배치도 필요할 때 바로 합니다.</p></div>
      <div class="card rv"><h3>자투리를 남기지 않습니다</h3><p>기둥과 벽 사이의 애매한 공간은 유닛으로 쓰기 어렵습니다. 그런 자리는 라운지나 패킹 테이블로 돌려 놀리지 않습니다.</p></div>
      <div class="card rv"><h3>오래 버티는 자재로</h3><p>철제 구조물로 시공합니다. 초기 비용은 더 들지만 10년, 20년 뒤 유지보수 부담과 리모델링 비용이 줄어듭니다.</p></div>
    </div>
  </div>
</section>
''' + cta("사업 자료가 필요하시다면",
          "법인 소개서와 시설 사양서, 파트너십 제안 자료를 준비해 두었습니다.",
          ("/contact/?type=doc", "자료 요청하기"), ("/business/process/", "조성 프로세스 보기"))

# ---------------------------------------------------------------- 프로세스
PROCESS = crumbs(CB + [(None, "조성 프로세스")]) + phero(
    "BUSINESS / PROCESS", "조성 프로세스",
    "자산 매입 검토부터 오픈까지의 표준 단계입니다. 단계마다 담당 조직과 확인 항목이 정해져 있습니다."
) + '''
<section class="sec">
  <div class="wrap">
    <div class="flow">
      <div class="flow-row rv"><div class="flow-no">STEP 01</div>
        <div class="flow-main"><h3>매입 검토</h3>
          <p>그룹 소싱 체계가 올린 물건의 조건을 확인합니다. 배후 세대 수와 1인 가구 비중, 경쟁 시설 분포를 보고, 이 상권에서 보관 수요가 실제로 발생하는지 판단합니다. 여기서 걸러지는 물건이 가장 많습니다.</p></div>
        <div class="flow-side"><b>확인 항목</b>배후 세대 수 · 1인 가구 비중 · 접근 동선 · 경쟁 시설 거리 · 매입 조건과 권리관계</div></div>
      <div class="flow-row rv"><div class="flow-no">STEP 02</div>
        <div class="flow-main"><h3>현장 실측과 도면 검토</h3>
          <p>층고, 기둥 간격, 바닥 하중, 소방 시설, 승강기 규격을 직접 재고 도면과 대조합니다. 등기부와 건축물대장에 나오지 않는 현황 차이가 흔하기 때문에 매입 확정 전에 반드시 현장을 봅니다.</p></div>
        <div class="flow-side"><b>확인 항목</b>층고 · 기둥 간격 · 바닥 하중 · 소방 동선 · 승강기 규격 · 전기 용량</div></div>
      <div class="flow-row rv"><div class="flow-no">STEP 03</div>
        <div class="flow-main"><h3>용도 검토와 인허가</h3>
          <p>공유보관시설로 쓰는 바닥면적이 1,000㎡ 미만인지 확인하고, 현재 용도에서 변경이 필요한지 검토합니다. 필요한 경우 관할 지자체 협의와 신고 절차를 진행합니다.</p></div>
        <div class="flow-side"><b>근거</b>건축법 시행령 별표1 제4호 — 제2종 근린생활시설(공유보관시설)</div></div>
      <div class="flow-row rv"><div class="flow-no">STEP 04</div>
        <div class="flow-main"><h3>유닛 배치 설계</h3>
          <p>실측 도면 위에 유닛을 배치합니다. 통로 폭은 카트 회전 반경을 기준으로 잡고, 소방 피난 동선을 확보한 뒤 남는 면적을 유닛으로 채웁니다. 구역 코드와 사이니지 계획도 이 단계에서 확정합니다.</p></div>
        <div class="flow-side"><b>산출물</b>유닛 배치도 · 구역 코드 계획 · 전기·소방 반영 도면 · 사이니지 도면</div></div>
      <div class="flow-row rv"><div class="flow-no">STEP 05</div>
        <div class="flow-main"><h3>시공</h3>
          <p>철제 구조물 유닛을 설치하고 전기, 소방, 공조, 통신을 함께 시공합니다. 도어 잠금장치와 조명, 온·습도 센서를 유닛 구역에 배선하고 라운지와 파사드를 마감합니다.</p></div>
        <div class="flow-side"><b>사양</b>유닛 900×900 기준 · 간접조명 · 스마트 잠금 · 온습도 센서 · CCTV</div></div>
      <div class="flow-row rv"><div class="flow-no">STEP 06</div>
        <div class="flow-main"><h3>시스템 연동과 시운전</h3>
          <p>출입통제, 환경제어, 영상 관제를 플랫폼에 연결하고 유닛별 상태를 시스템에 등록합니다. 결제와 출입이 실제로 맞물려 돌아가는지 시운전으로 확인한 뒤 오픈합니다.</p></div>
        <div class="flow-side"><b>확인 항목</b>QR 인증 · 결제 연동 · 알람 통보 경로 · 유닛 재고 등록</div></div>
      <div class="flow-row rv"><div class="flow-no">STEP 07</div>
        <div class="flow-main"><h3>오픈과 운영</h3>
          <p>오픈 이후에는 같은 조직이 관제와 유지보수를 맡습니다. 가동률과 이상 알람, 민원 처리 이력을 지점 단위로 관리하고, 여기서 나온 운영 실적이 그대로 자산 평가의 근거가 됩니다.</p></div>
        <div class="flow-side"><b>운영 지표</b>유닛 가동률 · 이상 알람 건수 · 조치 소요시간 · 계약 갱신률</div></div>
    </div>
  </div>
</section>

<section class="sec sec-steel">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">TIMELINE</span><h2>보통 이 정도 걸립니다</h2></div>
      <p class="lead">물건 조건과 인허가 여부에 따라 달라집니다. 아래는 별도 용도변경이 필요 없는 경우의 기준 일정입니다.</p>
    </div>
    <div class="tbl-wrap rv"><div class="tbl-scroll"><table class="tbl">
      <thead><tr><th scope="col">단계</th><th scope="col">기간</th><th scope="col">주 담당</th><th scope="col">확정해야 할 것</th></tr></thead>
      <tbody>
        <tr><td>매입 검토 · 현장 실측</td><td class="mono">1 – 2주</td><td>부동산 매입·투자본부</td><td>권리관계 · 층 현황 · 매입 조건</td></tr>
        <tr><td>용도 검토 · 협의</td><td class="mono">2 – 4주</td><td>공유창고 사업본부</td><td>관리단 규약 · 용도변경 필요 여부</td></tr>
        <tr><td>유닛모듈 배치 설계</td><td class="mono">2 – 3주</td><td>공유창고 사업본부</td><td>유닛 구성 · 시공 사양</td></tr>
        <tr><td>시공</td><td class="mono">4 – 8주</td><td>공유창고 사업본부</td><td>반입 동선 · 공정 일정</td></tr>
        <tr><td>시스템 연동 · 시운전</td><td class="mono">1 – 2주</td><td>AI 플랫폼 개발연구소</td><td>통신 회선 · 관제 연동 규격</td></tr>
      </tbody>
    </table></div></div>
    <div class="note-box rv" style="margin-top:20px"><b>용도변경이 필요한 경우</b> 관할 지자체 협의와 신고 절차에 추가 기간이 듭니다. 매입 검토 단계에서 이 일정까지 계산해 진행 여부를 판단합니다.</div>
  </div>
</section>
''' + cta("함께 지을 파트너를 찾습니다",
          "유닛 구조물부터 전기·소방·IoT까지, 다음 지점을 함께 만들 시공·공급 파트너를 모집하고 있습니다.",
          ("/partners/vendor/", "파트너 등록 안내"), ("/network/", "보유 자산 보기"))

# ---------------------------------------------------------------- 시장과 제도
MARKET = crumbs(CB + [(None, "시장과 제도")]) + phero(
    "BUSINESS / MARKET", "시장과 제도",
    "공유창고가 제도 안으로 들어온 시점과, 아직 채워지지 않은 국내 시장의 상황을 정리했습니다."
) + '''
<section class="sec">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">REGULATION</span><h2>2025년 8월,<br>공유보관시설이 용도에 들어왔습니다</h2></div>
      <p class="lead">그전까지 공유창고는 창고시설이나 근린생활시설 어딘가에 맞춰 넣어야 했습니다. 시행령 개정으로 근거가 분명해졌습니다.</p>
    </div>
    <div class="split top">
      <div class="rv">
        <div class="note-law">
          <span class="src">건축법 시행령 [별표 1] 용도별 건축물의 종류 (제3조의5 관련) · 대통령령 제35717호</span>
          <p>4. 제2종 근린생활시설<br>버. 공유보관시설로서 같은 건축물에 해당 용도로 쓰는 바닥면적의 합계가 1,000㎡ 미만인 것</p>
        </div>
        <div class="grid g3" style="margin-top:22px;gap:16px">
          <div class="card flat rv"><span class="card-no">변화 01</span><h3 style="font-size:17px">설치 근거</h3><p>건축물 용도에 명시되어 시설 설치의 법적 근거가 분명해졌습니다.</p></div>
          <div class="card flat rv"><span class="card-no">변화 02</span><h3 style="font-size:17px">입지 범위</h3><p>제2종 근린생활시설로 분류되어 주거지 인근 입점 가능성이 넓어졌습니다.</p></div>
          <div class="card flat rv"><span class="card-no">변화 03</span><h3 style="font-size:17px">진입 절차</h3><p>기준을 충족하면 신고로 설치할 수 있어 절차 부담이 줄었습니다.</p></div>
        </div>
      </div>
      <div class="rv">
        <div class="aside-box">
          <h3>기준을 못 맞추면</h3>
          <p style="font-size:15px;color:var(--ink-soft);line-height:1.8">같은 건축물에서 공유보관시설로 쓰는 바닥면적 합계가 1,000㎡ 이상이면 제2종 근린생활시설에 해당하지 않습니다. 이미 운영 중인 시설이라도 기준을 벗어나면 정리 대상이 될 수 있습니다.</p>
          <p style="font-size:15px;color:var(--ink-soft);line-height:1.8;margin-top:14px">저희는 매입 검토 단계에서 이 면적 기준을 먼저 확인합니다. 기준을 넘는 공간은 애초에 후보에서 제외합니다.</p>
        </div>
        <div class="aside-box">
          <h3>지식산업센터는 별도 확인</h3>
          <p style="font-size:15px;color:var(--ink-soft);line-height:1.8">지식산업센터처럼 입주 업종이 법으로 제한된 건축물은 보관시설 전환이 어려울 수 있습니다. 해당 유형은 개별 조례와 관리 규약까지 확인한 뒤 판단합니다.</p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="sec sec-steel">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">MARKET</span><h2>수요는 있는데<br>시설이 없습니다</h2></div>
      <p class="lead">국내 공유창고 시장은 이제 막 시작하는 단계입니다. 아래는 각국 업계 자료를 정리한 비교입니다.</p>
    </div>
    <div class="tbl-wrap rv"><div class="tbl-scroll"><table class="tbl">
      <thead><tr><th scope="col">구분</th><th scope="col">시장 규모</th><th scope="col">매장 수</th><th scope="col">가구당 이용률</th></tr></thead>
      <tbody>
        <tr><td><b>미국</b></td><td class="mono">약 70조 원</td><td class="mono">약 55,000개</td><td class="mono">10.3% · 10가구 중 1가구</td></tr>
        <tr><td><b>일본</b></td><td class="mono">약 2조 원</td><td class="mono">약 14,000개</td><td class="mono">2.1% · 100가구 중 2가구</td></tr>
        <tr><td><b>한국</b></td><td class="mono">약 2,000억 원</td><td class="mono">약 500 – 700개</td><td class="mono">0.1% · 1,000가구 중 1가구</td></tr>
      </tbody>
    </table></div></div>
    <p class="note-plain rv" style="margin-top:16px">각국 공유창고 업계 공개 자료와 시장 조사 자료를 정리한 수치입니다. 조사 기관과 집계 기준에 따라 차이가 있을 수 있습니다.</p>

    <div class="grid g3" style="margin-top:34px">
      <div class="card rv"><div class="card-ic"><svg viewBox="0 0 24 24"><path d="M3 21V9l9-6 9 6v12"/><path d="M9 21v-7h6v7"/></svg></div><h3>수납이 부족한 주거</h3><p>도시형 생활주택과 오피스텔 중심의 공급이 이어지면서, 짐을 둘 자리가 없는 집이 계속 늘고 있습니다.</p></div>
      <div class="card rv"><div class="card-ic"><svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="3.4"/><path d="M5 20c0-3.6 3.1-6 7-6s7 2.4 7 6"/></svg></div><h3>1인 가구 비중</h3><p>전체 가구의 3분의 1을 넘어섰습니다. 좁은 집에 사는 사람이 많아질수록 밖에 두어야 할 짐이 늘어납니다.</p></div>
      <div class="card rv"><div class="card-ic"><svg viewBox="0 0 24 24"><path d="M3 7h18v13H3z"/><path d="M3 7l3-4h12l3 4"/><path d="M9 12h6"/></svg></div><h3>소상공인 재고</h3><p>온라인 판매를 하는 소규모 사업자에게 별도 물류창고는 부담입니다. 필요한 만큼만 빌리는 방식이 맞습니다.</p></div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head rv"><div><span class="eyebrow">WHERE WE STAND</span><h2>이 시점에 저희가 하는 일</h2></div></div>
    <div class="spec">
      <div class="spec-row rv"><div class="spec-key"><span class="no">01</span><span class="t">제도 기준에 맞춘 시설을 짓습니다</span></div>
        <div class="spec-val"><p>면적 기준과 용도 요건을 매입 전에 확인하고, 소방과 전기 사양도 기준에 맞춰 시공합니다. 자산을 저희가 소유하기 때문에, 나중에 문제가 되는 시설은 곧 저희 손해입니다.</p></div></div>
      <div class="spec-row rv"><div class="spec-key"><span class="no">02</span><span class="t">공급이 없는 지역을 먼저 봅니다</span></div>
        <div class="spec-val"><p>배후 수요는 충분한데 근처에 시설이 없는 상권이 아직 많습니다. 경쟁 시설과의 거리도 매입 검토 항목에 넣고 있습니다.</p></div></div>
      <div class="spec-row rv"><div class="spec-key"><span class="no">03</span><span class="t">운영 데이터를 쌓습니다</span></div>
        <div class="spec-val"><p>어떤 크기의 유닛이 먼저 차는지, 어떤 계절에 계약이 몰리는지는 실제로 운영해 봐야 알 수 있습니다. 이 데이터가 다음 매입과 유닛 구성의 근거가 됩니다.</p></div></div>
    </div>
  </div>
</section>
''' + cta("자세한 자료가 필요하시다면",
          "법인 소개서와 시설 사양서, 제도 관련 정리 자료를 준비해 두었습니다.",
          ("/contact/", "자료 요청하기"), ("/business/", "사업구조 보기"))


def build():
    return [
        ("business/index.html",
         page("/business/", "공유창고 사업구조 | HMK스토리지 셀프스토리지 사업모델",
              "직접 매입 → 유닛모듈 조성 → AIoT 무인운영 → 자산가치 밸류업. 네 단계가 한 조직 안에서 이어지는 HMK스토리지의 셀프스토리지 사업구조.",
              "BUSINESS", MODEL, keywords="공유창고 사업,셀프스토리지 사업모델,무인창고 사업,공유창고 수익구조,부동산 밸류업")),
        ("business/process/index.html",
         page("/business/process/", "공유창고 조성 7단계 | HMK스토리지 프로세스",
              "자산 매입 검토, 현장 실측, 용도 검토, 유닛모듈 설계, 시공, 시스템 연동, 오픈까지 7단계 표준 절차와 단계별 소요 기간을 공개합니다.",
              "BUSINESS", PROCESS, keywords="공유창고 시공,셀프스토리지 시공 기간,무인창고 만드는 법,공유창고 인허가")),
        ("business/market/index.html",
         page("/business/market/", "공유보관시설 제도·셀프스토리지 시장 | HMK스토리지",
              "2025년 8월 건축법 시행령 개정으로 제2종 근린생활시설에 명시된 공유보관시설 기준(1,000㎡ 미만)과 한국·미국·일본 셀프스토리지 시장 비교.",
              "BUSINESS", MARKET, keywords="공유보관시설,건축법 시행령 공유창고,제2종 근린생활시설,셀프스토리지 시장,공유창고 규제")),
    ]
