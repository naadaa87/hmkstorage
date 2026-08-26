# -*- coding: utf-8 -*-
from base import page, crumbs, phero, cta, ARR, EXT, ORANGE_URL, GROUP_URL

# ---------------------------------------------------------------- 지점 네트워크
NETWORK = crumbs([(None, "지점 네트워크")]) + phero(
    "NETWORK", "지점 네트워크",
    "전환을 진행 중인 자산과 조성 상태입니다. 지점 상태는 오픈·조성 중·계획으로 나눠 표시합니다."
) + '''
<section class="sec">
  <div class="wrap">
    <div class="rail rv" style="margin-top:0;margin-bottom:28px" aria-label="상태 구분">
      <span class="g">오픈 — 계약·이용 가능</span>
      <span style="color:var(--build);border-color:#EBD9AE;background:var(--build-soft)">조성 중 — 시공 진행</span>
      <span style="color:var(--plan)">계획 — 전환 검토·설계 단계</span>
    </div>

    <article class="rv" id="ilsan" style="margin-bottom:clamp(48px,6vw,76px);scroll-margin-top:calc(var(--top-h) + 20px)">
      <div class="figure" style="position:relative">
        <img src="/assets/photo/corridor.jpg" alt="일산 엠시티타워 공유창고 조성 예시" style="height:clamp(210px,30vw,340px);object-fit:cover" width="1600" height="815">
      </div>
      <div style="display:flex;align-items:center;gap:14px;flex-wrap:wrap;margin-top:20px">
        <h2 style="font-size:clamp(23px,2.6vw,30px)">일산 엠시티타워</h2><span class="st st-build">조성 중</span>
      </div>
      <p class="lead" style="margin-top:8px">경기 고양시 일산동구 장항동 869 · 일산호수공원 인접</p>
      <div class="tbl-wrap" style="margin-top:20px"><div class="tbl-scroll"><table class="tbl">
        <tbody>
          <tr><th scope="row">면적</th><td>분양 179평 · 전용 71평</td></tr>
          <tr><th scope="row">배후 수요</th><td>일산 엠시티 950세대 · 주거용 오피스텔 646세대 · 오피스 약 70개사 입주</td></tr>
          <tr><th scope="row">생활권</th><td>정발산역 · 마두역 도보권 · 반경 2km 내 인구 10만 명 이상</td></tr>
          <tr><th scope="row">개발 여건</th><td>MBC 일산 드림센터 인접 · 일산테크노밸리 · GTX-A 수혜권</td></tr>
          <tr><th scope="row">현재 단계</th><td>공유창고 오렌지 전환 조성 착수 <span class="mono">(2026.08)</span></td></tr>
        </tbody>
      </table></div></div>
      <div class="grid g2" style="margin-top:20px">
        <div class="card flat"><h3 style="font-size:17px">이 자리를 고른 이유</h3><p>같은 건물 안에 주거와 오피스가 함께 있어 개인 짐과 사업장 재고 수요가 동시에 발생합니다. 배후를 밖에서 찾지 않아도 되는 구조입니다.</p></div>
        <div class="card flat"><h3 style="font-size:17px">조성 방향</h3><p>주거 세대의 계절용품 보관을 기준으로 중소형 유닛 비중을 높이고, 오피스 입주사를 위한 문서 보관 구역을 별도로 둡니다.</p></div>
      </div>
    </article>

    <article class="rv" id="hwaseong" style="margin-bottom:clamp(48px,6vw,76px);scroll-margin-top:calc(var(--top-h) + 20px)">
      <div class="figure" style="position:relative">
        <img src="/assets/photo/signage.jpg" alt="화성 송산시티 L-Tower 공유창고 조성 예시" style="height:clamp(210px,30vw,340px);object-fit:cover" width="1200" height="1196">
      </div>
      <div style="display:flex;align-items:center;gap:14px;flex-wrap:wrap;margin-top:20px">
        <h2 style="font-size:clamp(23px,2.6vw,30px)">화성 송산시티 L-Tower</h2><span class="st st-plan">계획</span>
      </div>
      <p class="lead" style="margin-top:8px">경기 화성시 새솔동 · 송산그린시티 중심상권 3층</p>
      <div class="tbl-wrap" style="margin-top:20px"><div class="tbl-scroll"><table class="tbl">
        <tbody>
          <tr><th scope="row">면적</th><td>분양 91.4평 · 전용 57.7평</td></tr>
          <tr><th scope="row">배후 수요</th><td>송산그린시티 아파트 5개 단지 8,700세대 · 약 2.5만 명 거주</td></tr>
          <tr><th scope="row">세대 구성</th><td>1인·신혼 가구 밀집 — 수납 수요가 구조적으로 발생하는 구성</td></tr>
          <tr><th scope="row">개발 여건</th><td>신세계그룹 국제테마파크 조성 예정 · 상권 확장 구간</td></tr>
          <tr><th scope="row">현재 단계</th><td>전환 검토 및 배치 설계</td></tr>
        </tbody>
      </table></div></div>
      <div class="grid g2" style="margin-top:20px">
        <div class="card flat"><h3 style="font-size:17px">이 자리를 고른 이유</h3><p>신도시 초기 상권이라 경쟁 시설이 아직 없습니다. 1인·신혼 가구 비중이 높아 수납 부족이 곧바로 수요로 이어지는 지역입니다.</p></div>
        <div class="card flat"><h3 style="font-size:17px">조성 방향</h3><p>소형 큐브 비중을 높이고, 유아용품과 계절가전을 오래 보관하는 수요에 맞춰 환경 관리 구역을 넓게 잡습니다.</p></div>
      </div>
    </article>

    <article class="rv" id="gangdong" style="scroll-margin-top:calc(var(--top-h) + 20px)">
      <div class="figure" style="position:relative">
        <img src="/assets/photo/lounge.jpg" alt="강동 로데오팰리스 공유창고 조성 예시" style="height:clamp(210px,30vw,340px);object-fit:cover" width="1600" height="941">
      </div>
      <div style="display:flex;align-items:center;gap:14px;flex-wrap:wrap;margin-top:20px">
        <h2 style="font-size:clamp(23px,2.6vw,30px)">강동 로데오팰리스</h2><span class="st st-plan">계획</span>
      </div>
      <p class="lead" style="margin-top:8px">서울 강동구 천호동 453-5 · 지하 1층 B103</p>
      <div class="tbl-wrap" style="margin-top:20px"><div class="tbl-scroll"><table class="tbl">
        <tbody>
          <tr><th scope="row">면적</th><td>분양 90평 · 전용 60평</td></tr>
          <tr><th scope="row">배후 수요</th><td>천호역 5·8호선 생활권 · 반경 500m~1km 주거 배후권</td></tr>
          <tr><th scope="row">상권</th><td>로데오거리 · 현대백화점 천호점 인접 — 주거와 상업 수요 동시 흡수</td></tr>
          <tr><th scope="row">층 조건</th><td>지하 1층 단일 공간 · 유닛 배치 효율이 높은 구조</td></tr>
          <tr><th scope="row">현재 단계</th><td>전환 검토</td></tr>
        </tbody>
      </table></div></div>
      <div class="grid g2" style="margin-top:20px">
        <div class="card flat"><h3 style="font-size:17px">이 자리를 고른 이유</h3><p>지하 단일 공간은 기둥과 벽에 방해받지 않고 유닛을 배치할 수 있습니다. 지상보다 임대료 부담이 낮아 보관 시설에 적합한 층입니다.</p></div>
        <div class="card flat"><h3 style="font-size:17px">조성 방향</h3><p>상권 특성상 인근 점포의 재고·비품 보관 수요가 함께 발생합니다. 사업자용 중형 유닛 구성을 늘려 잡습니다.</p></div>
      </div>
    </article>

    <div class="note-plain rv" style="margin-top:32px">지점 정보는 2026년 8월 기준입니다. 상태는 조성 진행에 따라 갱신되며, 오픈 지점의 유닛 현황과 이용 요금은 <a href="''' + ORANGE_URL + '''" target="_blank" rel="noopener" style="color:var(--orange-deep);font-weight:700">오렌지 고객 사이트</a>에서 확인하실 수 있습니다.</div>
  </div>
</section>

<section class="sec sec-steel">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">EXPANSION</span><h2>다음 지점을 찾고 있습니다</h2></div>
      <p class="lead">아래 조건에 해당하는 공간이라면 검토 대상입니다. 정확한 판단은 현장 실측 이후에 말씀드립니다.</p>
    </div>
    <div class="grid g4">
      <div class="card rv"><span class="card-no">조건 01</span><h3 style="font-size:18px">지하 1층 또는 저층</h3><p>층고 2.7m 이상, 하역이 가능한 승강기가 있는 층</p></div>
      <div class="card rv"><span class="card-no">조건 02</span><h3 style="font-size:18px">전용 50평 이상</h3><p>유닛 배치와 통로 확보가 가능한 최소 면적</p></div>
      <div class="card rv"><span class="card-no">조건 03</span><h3 style="font-size:18px">주거 배후 확보</h3><p>반경 1km 내 주거 세대가 충분한 생활권</p></div>
      <div class="card rv"><span class="card-no">조건 04</span><h3 style="font-size:18px">용도 요건 충족</h3><p>공유보관시설 면적 기준을 만족하거나 용도변경이 가능한 건물</p></div>
    </div>
  </div>
</section>
''' + cta("보유하신 공간을 검토해 드립니다",
          "건축물대장과 평면도, 층 현황 사진이 있으면 1차 검토가 가능합니다. 검토 비용은 받지 않습니다.",
          ("/contact/?type=landlord", "공간 정보 보내기"), ("/partners/landlord/", "제안 절차 보기"))

# ---------------------------------------------------------------- 건물주 제안
LANDLORD = crumbs([("/partners/landlord/", "파트너십"), (None, "건물주 제안")]) + phero(
    "PARTNERSHIP / BUILDING OWNERS", "건물주 제안",
    "공실이 길어진 상가나 지하층을 보관 시설로 전환할 수 있는지 검토해 드립니다. 검토 결과는 있는 그대로 회신드립니다."
) + '''
<section class="sec">
  <div class="wrap">
    <div class="split top">
      <div class="prose rv">
        <h2 style="margin-top:0">수익을 약속드리지 않습니다</h2>
        <p>보관 시설로 전환한다고 모든 공간이 잘되는 것은 아닙니다. 층고가 낮으면 유닛을 쌓을 수 없고, 하역 동선이 없으면 고객이 짐을 들고 계단을 오르내려야 합니다. 배후 세대가 부족하면 시설을 잘 지어도 채워지지 않습니다.</p>
        <p>그래서 저희는 검토 단계에서 <strong>가능 여부와 그 근거</strong>를 먼저 말씀드립니다. 맞지 않는 공간이라면 왜 맞지 않는지 정리해 드립니다. 진행 여부는 그 결과를 보고 판단하셔도 됩니다.</p>
        <h2>어떤 방식으로 진행되나요</h2>
        <p>공간의 조건과 소유 관계에 따라 협력 방식이 달라집니다. 임대차로 진행하는 경우가 가장 많고, 매각을 원하시면 그룹의 부동산 매입·투자본부가 검토합니다. 어느 쪽이든 첫 단계는 같습니다.</p>
      </div>
      <div class="rv">
        <div class="aside-box">
          <h3>보내주시면 좋은 자료</h3>
          <dl>
            <div><dt>필수</dt><dd><b>건축물대장</b> · 해당 층 <b>평면도</b><br>층·전용면적·용도 확인에 필요합니다</dd></div>
            <div><dt>권장</dt><dd>층 현황 사진 · 층고 정보<br>승강기 규격과 하역 동선</dd></div>
            <div><dt>참고</dt><dd>희망하시는 임대 조건 또는 매각 조건</dd></div>
          </dl>
          <a class="btn btn-primary btn-sm" style="margin-top:20px" href="/contact/?type=landlord">공간 정보 보내기 ''' + ARR + '''</a>
        </div>
        <div class="aside-box">
          <h3>검토 결과는 언제 오나요</h3>
          <p style="font-size:15px;color:var(--ink-soft);line-height:1.8">자료를 받은 뒤 영업일 기준 5일 이내에 1차 검토 의견을 회신드립니다. 현장 실측이 필요한 경우 일정을 별도로 협의합니다.</p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="sec sec-steel">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">PROCEDURE</span><h2>제안부터 계약까지</h2></div>
      <p class="lead">각 단계에서 무엇을 확인하고 무엇을 알려드리는지 미리 밝혀 둡니다.</p>
    </div>
    <div class="flow">
      <div class="flow-row rv"><div class="flow-no">01</div>
        <div class="flow-main"><h3>자료 접수</h3><p>문의 양식이나 이메일로 건축물대장과 평면도를 보내주시면 됩니다. 담당자가 접수 확인 연락을 드립니다.</p></div>
        <div class="flow-side"><b>소요</b>접수 후 1영업일 이내 확인 연락</div></div>
      <div class="flow-row rv"><div class="flow-no">02</div>
        <div class="flow-main"><h3>1차 서면 검토</h3><p>용도와 면적 기준, 층 조건, 배후 수요를 자료 기준으로 판단합니다. 이 단계에서 맞지 않는다고 판단되면 그 이유를 정리해 회신드립니다.</p></div>
        <div class="flow-side"><b>소요</b>영업일 기준 5일 이내 회신</div></div>
      <div class="flow-row rv"><div class="flow-no">03</div>
        <div class="flow-main"><h3>현장 실측</h3><p>가능성이 있다고 판단되면 담당자가 방문해 층고와 기둥 간격, 하중, 소방 시설을 직접 확인합니다. 도면과 현황이 다른 경우가 많아 반드시 거치는 단계입니다.</p></div>
        <div class="flow-side"><b>준비</b>출입 협조 · 관리사무소 연락처</div></div>
      <div class="flow-row rv"><div class="flow-no">04</div>
        <div class="flow-main"><h3>배치 계획과 조건 협의</h3><p>실측을 반영한 유닛 배치 계획과 예상 일정을 정리해 드립니다. 임대 조건 또는 매각 조건은 이 단계에서 협의합니다.</p></div>
        <div class="flow-side"><b>산출물</b>유닛 배치 계획 · 공사 일정 · 조건 제안서</div></div>
      <div class="flow-row rv"><div class="flow-no">05</div>
        <div class="flow-main"><h3>계약과 착공</h3><p>조건이 정리되면 계약을 체결하고 인허가 절차와 시공에 들어갑니다. 공사 중 반입 동선과 소음 관련 사항은 사전에 협의합니다.</p></div>
        <div class="flow-side"><b>이후</b>오픈 이후 운영·관제는 HMK 스토리지가 담당</div></div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head rv"><div><span class="eyebrow">FAQ</span><h2>자주 받는 질문</h2></div></div>
    <div class="spec">
      <div class="spec-row rv"><div class="spec-key"><span class="no">Q1</span><span class="t">공사 기간에 다른 임차인에게 피해가 가지 않나요</span></div>
        <div class="spec-val"><p>유닛 시공은 대부분 조립 방식이라 대규모 타공이나 구조 변경이 적습니다. 소음이 발생하는 작업은 관리사무소와 시간대를 협의해 진행합니다.</p></div></div>
      <div class="spec-row rv"><div class="spec-key"><span class="no">Q2</span><span class="t">용도변경이 꼭 필요한가요</span></div>
        <div class="spec-val"><p>현재 용도와 면적에 따라 다릅니다. 같은 건축물에서 공유보관시설로 쓰는 바닥면적 합계가 1,000㎡ 미만이면 제2종 근린생활시설에 해당합니다. 검토 단계에서 필요 여부와 예상 소요 기간을 함께 안내드립니다.</p></div></div>
      <div class="spec-row rv"><div class="spec-key"><span class="no">Q3</span><span class="t">계약 기간은 보통 어떻게 되나요</span></div>
        <div class="spec-val"><p>시설 투자가 들어가는 사업이라 단기 계약은 어렵습니다. 구체적인 기간과 조건은 공간 조건에 따라 협의합니다.</p></div></div>
      <div class="spec-row rv"><div class="spec-key"><span class="no">Q4</span><span class="t">건물을 매각하고 싶은 경우에도 검토가 되나요</span></div>
        <div class="spec-val"><p>가능합니다. 그룹의 부동산 매입·투자본부가 검토합니다. 권리관계가 복잡한 물건도 검토 대상에 포함됩니다.</p></div></div>
      <div class="spec-row rv"><div class="spec-key"><span class="no">Q5</span><span class="t">지식산업센터도 가능한가요</span></div>
        <div class="spec-val"><p>입주 업종이 법으로 제한되어 있어 어려운 경우가 많습니다. 개별 조례와 관리 규약을 확인한 뒤 판단하므로, 우선 자료를 보내주시면 검토해 드립니다.</p></div></div>
    </div>
  </div>
</section>
''' + cta("자료를 보내주시면 검토해 드립니다",
          "건축물대장과 평면도만 있으면 시작할 수 있습니다. 검토 비용은 받지 않으며, 결과를 보고 판단하셔도 됩니다.",
          ("/contact/?type=landlord", "공간 정보 보내기"), ("/business/process/", "조성 프로세스 보기"))

# ---------------------------------------------------------------- 시공·공급 파트너
VENDOR = crumbs([("/partners/landlord/", "파트너십"), (None, "시공·공급 파트너")]) + phero(
    "PARTNERSHIP / VENDORS", "시공·공급 파트너",
    "유닛 구조물부터 전기·소방·IoT 장비까지, 지점이 늘어날수록 함께 갈 파트너가 필요합니다."
) + '''
<section class="sec">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">CATEGORIES</span><h2>찾고 있는 분야</h2></div>
      <p class="lead">전 지점 동일 사양으로 시공하기 때문에, 한 번 정한 파트너와 오래 갑니다.</p>
    </div>
    <div class="grid g3">
      <div class="card rv"><span class="card-no">CATEGORY 01</span><h3>유닛 구조물</h3><p>철제 유닛 제작과 설치. 900mm 모듈 기준으로 단 구성을 조합할 수 있어야 합니다.</p>
        <ul class="pts"><li>도어·힌지·잠금 브래킷</li><li>상부 마감재·다리 구조</li><li>표면 도장과 색상 관리</li></ul></div>
      <div class="card rv"><span class="card-no">CATEGORY 02</span><h3>전기 · 조명</h3><p>유닛 구역 배선과 간접조명. 자석 LED 바 설치를 전제로 한 배선 설계가 필요합니다.</p>
        <ul class="pts"><li>구역별 분전 설계</li><li>센서·잠금장치 전원 인입</li><li>비상 조명·유도등</li></ul></div>
      <div class="card rv"><span class="card-no">CATEGORY 03</span><h3>소방 설비</h3><p>화재 감지와 자동 소화 설비. 유닛으로 구획된 공간의 감지기 배치 경험이 있으면 좋습니다.</p>
        <ul class="pts"><li>감지기·스프링클러</li><li>피난 동선·유도 표시</li><li>소방 완비 증명 절차</li></ul></div>
      <div class="card rv"><span class="card-no">CATEGORY 04</span><h3>IoT 장비</h3><p>출입통제, 온·습도 센서, CCTV. 자체 관제 플랫폼과 연동할 수 있는 규격이어야 합니다.</p>
        <ul class="pts"><li>QR·생체 인증 단말</li><li>환경 센서·게이트웨이</li><li>영상 장비·저장 장치</li></ul></div>
      <div class="card rv"><span class="card-no">CATEGORY 05</span><h3>공조 · 환경</h3><p>온·습도 제어와 환기. 지하층 결로와 곰팡이 문제를 다뤄 본 경험을 중요하게 봅니다.</p>
        <ul class="pts"><li>항온항습 설비</li><li>환기·제습 계획</li><li>특수 보관 구역 설계</li></ul></div>
      <div class="card rv"><span class="card-no">CATEGORY 06</span><h3>사이니지 · 마감</h3><p>구역 코드 사이니지와 바닥 유도선, 파사드 마감. 전 지점 동일한 디자인 기준을 지켜야 합니다.</p>
        <ul class="pts"><li>벽면·바닥 그래픽</li><li>파사드 사인</li><li>라운지 가구·마감</li></ul></div>
    </div>
  </div>
</section>

<section class="sec sec-steel">
  <div class="wrap">
    <div class="split top">
      <div class="rv">
        <span class="eyebrow">HOW TO REGISTER</span>
        <h2 style="margin:18px 0 20px">등록 절차</h2>
        <div class="floors">
          <div class="floor"><div class="lv">01</div><div><b>회사 소개와 실적 제출</b><span>문의 양식으로 회사 소개서와 유사 실적 자료를 보내주시면 됩니다.</span></div></div>
          <div class="floor"><div class="lv">02</div><div><b>사양 검토와 견적 요청</b><span>담당자가 사양서를 보내드리고 견적을 요청합니다.</span></div></div>
          <div class="floor"><div class="lv">03</div><div><b>샘플 또는 시범 시공</b><span>필요한 경우 일부 구간에 시범 적용해 품질을 확인합니다.</span></div></div>
          <div class="floor core"><div class="lv">04</div><div><b>협력사 등록</b><span>등록 이후에는 신규 지점 조성 시 견적 요청 대상에 포함됩니다.</span></div></div>
        </div>
      </div>
      <div class="rv">
        <div class="aside-box">
          <h3>이런 점을 봅니다</h3>
          <dl>
            <div><dt>01</dt><dd><b>사양 준수</b><br>전 지점 동일 사양을 유지할 수 있는지</dd></div>
            <div><dt>02</dt><dd><b>일정 대응</b><br>4~8주 시공 일정에 맞출 수 있는지</dd></div>
            <div><dt>03</dt><dd><b>사후 관리</b><br>하자 발생 시 대응 체계가 있는지</dd></div>
            <div><dt>04</dt><dd><b>확장 대응</b><br>지점이 늘어날 때 물량을 감당할 수 있는지</dd></div>
          </dl>
          <a class="btn btn-primary btn-sm" style="margin-top:20px" href="/contact/?type=vendor">파트너 등록 문의 ''' + ARR + '''</a>
        </div>
      </div>
    </div>
  </div>
</section>
''' + cta("함께 일할 파트너를 기다립니다",
          "회사 소개서와 실적 자료를 보내주시면 담당자가 검토 후 연락드립니다.",
          ("/contact/?type=vendor", "파트너 등록 문의"), ("/orange/units/", "시공 사양 보기"))

# ---------------------------------------------------------------- 제휴 법인
AFFILIATE = crumbs([("/partners/landlord/", "파트너십"), (None, "제휴 법인")]) + phero(
    "PARTNERSHIP / AFFILIATES", "제휴 법인",
    "고객이 짐을 맡기기까지의 과정에는 여러 회사가 관여합니다. 그 접점을 함께 만들 파트너를 찾습니다."
) + '''
<section class="sec">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">PARTNER TYPES</span><h2>이런 분들과 함께합니다</h2></div>
      <p class="lead">보관 수요는 대개 다른 일과 함께 발생합니다. 이사할 때, 집을 옮길 때, 사업장을 정리할 때입니다.</p>
    </div>
    <div class="grid g3">
      <div class="card rv"><div class="card-ic"><svg viewBox="0 0 24 24"><path d="M4 18V8.5L12 4l8 4.5V18"/><path d="M4 18h16M9.5 18v-5h5v5"/></svg></div>
        <h3>부동산 중개법인</h3><p>이사와 입주 과정에서 보관이 필요한 고객을 연결합니다. 고객에게는 이용 혜택을, 파트너께는 협력 조건을 제공합니다.</p></div>
      <div class="card rv"><div class="card-ic"><svg viewBox="0 0 24 24"><path d="M3 7h11v9H3z"/><path d="M14 10h3.6l2.9 3.4V16H14z"/><circle cx="7" cy="18.4" r="1.8"/><circle cx="17" cy="18.4" r="1.8"/></svg></div>
        <h3>이사 · 운반 업체</h3><p>이사 사이의 임시 보관은 가장 흔한 수요입니다. 고객이 짐을 옮기고 맡기는 과정을 하나로 이어 드립니다.</p></div>
      <div class="card rv"><div class="card-ic"><svg viewBox="0 0 24 24"><path d="M12 3.5l9 4.2-9 4.2-9-4.2z"/><path d="M6.5 10.2v5c0 1.6 2.5 2.9 5.5 2.9s5.5-1.3 5.5-2.9v-5"/></svg></div>
        <h3>학원 · 교육기관</h3><p>교재와 비품, 행사 물품을 보관할 자리가 필요한 곳이 많습니다. 단체 이용 조건으로 협의합니다.</p></div>
      <div class="card rv"><div class="card-ic"><svg viewBox="0 0 24 24"><rect x="3" y="6" width="18" height="13" rx="2"/><path d="M8 6V4.5A1.5 1.5 0 019.5 3h5A1.5 1.5 0 0116 4.5V6M3 12h18"/></svg></div>
        <h3>기업 · 기관</h3><p>서류 보관 의무가 있는 기업, 계절 비품을 두어야 하는 기관과 단체 계약을 협의합니다.</p></div>
      <div class="card rv"><div class="card-ic"><svg viewBox="0 0 24 24"><rect x="3" y="7" width="18" height="12" rx="2"/><path d="M3 11h18M7 15h4"/></svg></div>
        <h3>온라인 셀러</h3><p>재고를 둘 자리와 포장 공간이 필요한 셀러를 위해 소규모 물류 거점으로 쓸 수 있는 조건을 만듭니다.</p></div>
      <div class="card rv"><div class="card-ic"><svg viewBox="0 0 24 24"><circle cx="9" cy="8" r="3"/><circle cx="16.5" cy="9.5" r="2.4"/><path d="M3.5 19c0-3 2.5-5 5.5-5s5.5 2 5.5 5M15 14.2c2.6.2 4.5 2.1 4.5 4.8"/></svg></div>
        <h3>운영 협력</h3><p>청소·유지보수·고객 응대 등 지점 운영을 함께 맡아 주실 지역 파트너를 찾습니다.</p></div>
    </div>
  </div>
</section>

<section class="sec sec-steel">
  <div class="wrap">
    <div class="split top">
      <div class="prose rv">
        <h2 style="margin-top:0">제휴 조건은 이렇게 정합니다</h2>
        <p>정해진 표준안을 일방적으로 내밀지 않습니다. 파트너마다 고객을 만나는 방식이 다르기 때문에, 어떤 형태의 협력이 서로에게 남는지를 먼저 이야기합니다.</p>
        <ul>
          <li>고객 연결 방식 — 추천, 공동 프로모션, 시스템 연동 중 무엇이 맞는지</li>
          <li>혜택 구조 — 고객에게 갈 혜택과 파트너께 갈 조건을 나눠 설계합니다</li>
          <li>운영 범위 — 정산 주기와 문의 응대 창구를 미리 정합니다</li>
          <li>계약 기간 — 시범 기간을 두고 결과를 보고 연장하는 방식도 가능합니다</li>
        </ul>
        <p>구체적인 조건은 협의 단계에서 확정합니다. 우선 어떤 고객을 만나고 계신지 알려주시면, 어떤 협력이 가능한지 정리해 드리겠습니다.</p>
      </div>
      <div class="rv">
        <div class="aside-box">
          <h3>담당</h3>
          <dl>
            <div><dt>Team</dt><dd><b>제휴·파트너십</b><br>송선경 · 한슬기 매니저</dd></div>
            <div><dt>Contact</dt><dd>문의 양식으로 접수해 주시면 담당자가 연락드립니다</dd></div>
          </dl>
          <a class="btn btn-primary btn-sm" style="margin-top:20px" href="/contact/?type=partner">제휴 제안하기 ''' + ARR + '''</a>
        </div>
        <div class="aside-box">
          <h3>그룹 차원의 제휴</h3>
          <p style="font-size:15px;color:var(--ink-soft);line-height:1.8">유통·커머스 분야의 제휴는 그룹의 다른 계열사가 담당합니다. 어느 쪽인지 애매하시면 문의 양식으로 보내주시면 담당 조직으로 연결해 드립니다.</p>
          <a class="btn btn-ghost btn-sm" style="margin-top:16px" href="''' + GROUP_URL + '''" target="_blank" rel="noopener">HMK 홀딩스그룹 ''' + EXT + '''</a>
        </div>
      </div>
    </div>
  </div>
</section>
''' + cta("어떤 협력이 가능한지 함께 찾아보겠습니다",
          "어떤 고객을 만나고 계신지, 어떤 접점이 있는지 알려주시면 그에 맞는 제안을 준비하겠습니다.",
          ("/contact/?type=partner", "제휴 제안하기"), ("/orange/", "브랜드 소개 보기"))


def build():
    return [
        ("network/index.html",
         page("/network/", "지점 네트워크", "HMK 스토리지가 전환을 진행 중인 자산과 조성 상태. 일산·화성·강동 지점 정보와 다음 지점 검토 조건.", "NETWORK", NETWORK)),
        ("partners/landlord/index.html",
         page("/partners/landlord/", "건물주 제안", "공실 상가·지하층의 보관시설 전환 검토 절차와 필요 자료, 자주 받는 질문.", "PARTNERSHIP", LANDLORD)),
        ("partners/vendor/index.html",
         page("/partners/vendor/", "시공·공급 파트너", "유닛 구조물·전기·소방·IoT·공조·사이니지 분야 협력사 등록 안내와 절차.", "PARTNERSHIP", VENDOR)),
        ("partners/affiliate/index.html",
         page("/partners/affiliate/", "제휴 법인", "중개법인·이사업체·교육기관·기업 등 제휴 파트너 유형과 협력 조건 협의 방식.", "PARTNERSHIP", AFFILIATE)),
    ]
