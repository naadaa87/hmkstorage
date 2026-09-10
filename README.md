# HMK 스토리지 홈페이지

에이치엠케이스토리지 주식회사(HMK Storage)의 법인 홈페이지입니다.
정적 사이트이며 GitHub 저장소를 Cloudflare Pages에 연결해 배포합니다.

- 서비스 주소 : https://hmkstorage.com
- 고객 이용 사이트(별도) : https://storage-orange.co.kr
- 그룹 홈페이지 : https://hmkholdings.com

---

## 1. Cloudflare Pages 배포 설정

GitHub 저장소를 연결한 뒤 아래와 같이 설정합니다.

| 항목 | 값 |
|---|---|
| Framework preset | **None** |
| Build command | (비워 둠) |
| Build output directory | **`/`** |
| Root directory | (비워 둠) |

빌드 과정이 없는 순수 정적 사이트라 그대로 배포됩니다.
`_headers`, `_redirects`는 Cloudflare Pages가 자동으로 인식합니다.

### 업로드 시 주의
GitHub 웹에서 파일을 올릴 때는 **폴더를 통째로 드래그 앤 드롭**해야 합니다.
`Add file → Upload files` 버튼으로 파일을 하나씩 고르면 폴더 경로가 사라져
`/company/message/` 같은 하위 경로가 만들어지지 않습니다.

---

## 2. 폴더 구조

```
/
├── index.html                  홈
├── 404.html
├── company/
│   ├── message/                대표 인사말
│   ├── vision/                 비전과 약속
│   ├── organization/           조직과 사람
│   └── location/               오시는 길
├── business/
│   ├── index.html              공유창고 사업구조
│   ├── process/                조성 프로세스
│   └── market/                 시장과 제도
├── orange/
│   ├── index.html              브랜드 소개
│   ├── units/                  유닛과 공간
│   └── aiot/                   AIoT 운영·관제
├── network/                    지점 네트워크
├── partners/
│   ├── affiliate/              스토리지 파트너십 (제휴 법인)
│   └── vendor/                 시공·공급 파트너
├── faq/                        자주 묻는 질문 (FAQPage 스키마)
├── news/                       뉴스룸
├── careers/                    채용
├── contact/                    문의하기
├── policy/
│   ├── privacy/                개인정보처리방침
│   └── terms/                  이용약관
├── assets/
│   ├── logo.png                로고 (컬러)
│   ├── logo-white.png          로고 (푸터용 흰색)
│   ├── og.jpg                  공유 미리보기 이미지
│   ├── photo/                  시설 사진 9장
│   └── video/                  배경 영상 4개 + 포스터 2장
├── css/style.css
├── js/main.js
├── _headers                    보안 헤더 · 캐시 정책
├── _redirects                  구 주소 리디렉션
├── robots.txt
├── sitemap.xml
└── _generator/                 페이지 생성 스크립트 (배포에 영향 없음)
```

---

## 3. 페이지 수정 방법

내용을 고칠 때는 `_generator/` 안의 파이썬 파일을 수정한 뒤 다시 빌드합니다.

```bash
python3 _generator/gen.py
```

| 파일 | 담당 |
|---|---|
| `base.py` | 회사 정보, 메뉴 구조, 헤더·푸터, 공통 레이아웃 |
| `draw.py` | 유닛 정면 도면 SVG, 유닛 규격 데이터 |
| `p_home.py` | 홈 |
| `p_company.py` | 회사소개 4개 페이지 |
| `p_business.py` | 사업모델 3개 페이지 |
| `p_orange.py` | 공유창고 오렌지 3개 페이지 |
| `p_network.py` | 지점 네트워크, 파트너십 2개 페이지 |
| `p_misc.py` | 뉴스·채용·문의·정책·404 |

회사 정보(대표이사, 주소, 전화, 이메일)는 `base.py` 상단 상수만 고치면
21개 페이지 전체에 한 번에 반영됩니다.

HTML 파일을 직접 고쳐도 동작하지만, 다음번에 `gen.py`를 실행하면
덮어쓰기 되므로 생성기 쪽을 고치는 편이 안전합니다.

---

## 4. 사업 구조 (사이트 전체를 관통하는 서사)

```
STEP 01  직접 매입      그룹 소싱 체계로 저평가 자산 확보
STEP 02  유닛모듈 조성   900mm 모듈 설계·시공으로 임대 단위 최대화
STEP 03  무인 운영      AIoT 관제로 상주 인력 없이 24시간 운영
STEP 04  자산가치 밸류업 운영 실적으로 자산이 재평가됨
```

메인화면의 `스토리지 파트너십` 버튼은 `/partners/affiliate/`로 연결됩니다.

---

## 5. 디자인 기준

| 항목 | 값 |
|---|---|
| 포인트 컬러 | 오렌지 `#E76D27` (강조 요소에만 사용) |
| 구조 컬러 | 네이비 `#1C2A4F` |
| 배경 | 흰색 · 스틸그레이 `#EEF1F6` |
| 상태 색상 | 운영중 `#1E8E5A` · 조성중 `#B8760B` · 계획 `#8892A3` |
| 본문 서체 | Pretendard Variable |
| 데이터·코드 서체 | IBM Plex Mono |
| 기본 본문 크기 | 17px |

제작기획서 `04-3` 지시에 따라 고객용 오렌지 톤보다 네이비·그레이 비중을
높여 법인 신뢰를 강조하는 구성입니다. 오렌지는 CTA, 강조 문구, 아이콘,
유닛 도면에만 제한적으로 사용합니다.

---

## 6. 표기 원칙

배포 전 내용을 수정할 때 아래 기준을 지켜 주세요.

- **사업 포지셔닝** : HMK 스토리지는 타인의 건물 공실을 채워주는 사업이
  아니라, **직접 매입한 부동산**을 공유창고로 조성·운영해 자산가치를
  높이는 구조입니다. `공실 해결`, `건물주 제안`, `임대인 검토` 류의
  표현을 쓰지 않습니다.
- 지점 상태는 **오픈 / 조성 중 / 계획**으로 구분해 표기합니다.
  계획 단계 지점을 운영 중인 것처럼 쓰지 않습니다.
- 수익률·배당·발행 규모 등 투자 관련 수치는 이 사이트에 넣지 않습니다.
  법인 홈페이지는 투자 권유를 목적으로 하지 않습니다.
- 수치를 인용할 때는 기준일과 산정 근거를 함께 적습니다.
- 메인 리드 문구의 `국내 최대` 표현은 발주 지침에 따라 사용 중입니다.
  표시광고법상 최상급 표현은 객관적 근거가 필요하므로, 대외 배포용
  보도자료 등에는 그대로 쓰지 않는 편이 안전합니다.

---

## 7. 검색 노출(SEO) 설정 — 배포 후 반드시 할 일

### 7-1. 소유확인 코드 입력

`_generator/base.py` 상단에서 관리합니다. **네이버는 `http`/`https`, `www` 유무를
각각 별개의 사이트로 취급**하므로, 등록한 항목 수만큼 코드를 리스트에 넣으세요.
여러 개를 넣으면 메타태그가 여러 줄 출력되며 서로 충돌하지 않습니다.

```python
# 코드는 호스트 단위로 발급됩니다(http/https 무관).
# 아래 2개로 네이버에 등록된 4개 항목이 모두 커버됩니다.
NAVER_VERIFY = [
    "07e2df8a5968f0d4f074224f43e2a4e61663a4f2",   # hmkstorage.com
    "ba4db14777c570465066720235f0cf1bb3c835ad",   # www.hmkstorage.com
]
GOOGLE_VERIFY = []
```

수정 후 `python3 _generator/gen.py` 를 실행하면 21개 페이지 전체에 반영됩니다.

**네이버 등록 항목 4개와 코드의 관계**

| 서치어드바이저 등록 항목 | 사용 코드 |
|---|---|
| `http://hmkstorage.com` | `07e2df8a…` |
| `https://hmkstorage.com` | `07e2df8a…` |
| `http://www.hmkstorage.com` | `ba4db147…` |
| `https://www.hmkstorage.com` | `ba4db147…` |

프로토콜(http/https)이 달라도 **호스트가 같으면 코드가 같습니다.**
따라서 메타태그 2개면 4개 항목 모두 소유확인이 통과합니다.

**대표 사이트는 `https://hmkstorage.com` 하나만 씁니다.**
사이트맵 제출과 웹페이지 수집 요청은 이 항목에서만 하세요.
나머지 3개는 소유확인만 해두고 비워 둡니다.

**발급 위치**
- 네이버 : searchadvisor.naver.com → 웹마스터 도구 → 사이트 등록 →
  소유확인 → **HTML 태그** → `content="…"` 안의 값만 복사
- 구글 : search.google.com/search-console → 속성 추가 → URL 접두어 → HTML 태그

> HTML 태그 방식은 **1년마다 재인증**이 필요합니다. 메타태그를 지우지 마세요.

**HTML 파일 방식을 함께 쓰려면** — 네이버에서 받은 `naver○○○○.html` 파일을
저장소 **최상위 폴더**에 그대로 넣으면 됩니다. `gen.py`는 이 파일을 건드리지
않으므로 다시 빌드해도 남아 있습니다. 파일 방식은 재인증 부담이 없어
장기적으로 더 안전합니다.

### 7-2. 사이트맵 제출

두 곳 모두 `https://hmkstorage.com/sitemap.xml`을 제출합니다.
네이버는 웹마스터 도구 → 요청 → 사이트맵 제출,
구글은 서치콘솔 → Sitemaps.

### 7-3. 대표 도메인 통일 (중요)

`http://hmkstorage.com`, `http://www.hmkstorage.com`, `https://hmkstorage.com`,
`https://www.hmkstorage.com` 은 검색엔진에서 **서로 다른 4개 사이트**입니다.
하나를 대표로 정하고 나머지는 리디렉션해야 평가가 분산되지 않습니다.

이 사이트의 canonical 태그는 **`https://hmkstorage.com`** (www 없음)으로
지정돼 있습니다. Cloudflare에서 아래와 같이 맞춰 주세요.

1. Pages → 프로젝트 → Custom domains 에 `hmkstorage.com` 과
   `www.hmkstorage.com` 을 **둘 다** 추가
2. Cloudflare 대시보드 → 해당 도메인 → Rules → Redirect Rules 에서
   `www.hmkstorage.com/*` → `https://hmkstorage.com/$1` (301) 규칙 생성
3. `http://` 접속은 Cloudflare가 자동으로 `https://` 로 301 처리합니다

`_redirects` 파일은 **경로만** 바꿉니다. 도메인(www) 전환은 위 Redirect Rules로
처리해야 합니다.

### 7-4. 수집까지 걸리는 시간

- 구글 : 보통 며칠 ~ 2주
- 네이버 : **약 14~16일**. 등록해도 노출이 보장되지는 않으며 네이버 자체
  품질 기준에 따라 결정됩니다.

### 7-5. 함께 해두면 좋은 것

- **네이버 스마트플레이스** 등록 — 회사명·주소·전화번호로 지도/플레이스 노출
- **네이버 블로그 또는 포스트** 운영 — 네이버는 자사 콘텐츠 노출 비중이 큽니다.
  뉴스룸 글을 블로그에도 올리고 홈페이지로 링크를 거는 방식이 효과적입니다.
- **구글 비즈니스 프로필** 등록
- 그룹 사이트(hmkholdings.com)와 오렌지 사이트(storage-orange.co.kr)에서
  상호 링크 — 세 사이트가 서로를 가리키면 신뢰도가 올라갑니다.

### 7-6. 이미 적용된 것

| 항목 | 내용 |
|---|---|
| title / description | 21개 페이지 개별 작성 (홈 37자, 그 외 36자 이내 · desc 60~95자) |
| keywords | 페이지 키워드 + 공통 키워드 자동 결합, 중복 자동 제거 |
| canonical | 전 페이지 지정, 중복 없음 |
| robots.txt | `Yeti`(네이버)·`Googlebot`·`daum`·`bingbot` 명시 허용 |
| sitemap.xml | 21개 URL + lastmod 자동 생성 |
| _redirects | 기존 아임웹 URL 29개 → 새 경로 301 매핑 |
| 구조화 데이터 | Organization · WebSite · BreadcrumbList · WebPage (전 페이지) |
| FAQPage 스키마 | `/faq/` 10문항 |
| Open Graph | title·description·image(1200×630)·alt·locale |
| robots 메타 | `max-image-preview:large`로 검색결과 큰 이미지 허용 |
| 이미지 alt | 전체 이미지 100% 작성 |
| H1 | 페이지당 정확히 1개 |

### 7-7. 페이지별 목표 키워드

| 페이지 | 노리는 검색어 |
|---|---|
| 홈 | HMK스토리지, 무인공유창고, 부동산 밸류업, 셀프스토리지 회사 |
| `/faq/` | HMK스토리지 어떤 회사, 공유창고란, 셀프스토리지 뜻 |
| `/business/` | 공유창고 사업, 셀프스토리지 사업모델, 부동산 밸류업 |
| `/business/market/` | 공유보관시설, 건축법 시행령 공유창고, 제2종 근린생활시설 |
| `/orange/units/` | 공유창고 크기, 창고 유닛 사이즈, 짐보관 창고 |
| `/orange/aiot/` | 무인 창고 운영, 스마트 스토리지, IoT 출입통제 |
| `/network/` | 일산 공유창고, 화성 공유창고, 강동 공유창고 |
| `/partners/affiliate/` | 공유창고 제휴, 셀프스토리지 파트너 |
| `/company/location/` | HMK스토리지 위치, 주소, 연락처 |

---

## 8. 아직 연결되지 않은 것

- **문의 폼 접수** : 현재 입력값 검증과 접수 안내까지만 동작합니다. 유형은
  스토리지 파트너십 / 시공·공급 / 자료 요청 / 기타 네 가지입니다.
  실제 메일 발송이나 CRM 연동은 Cloudflare Pages Functions 또는
  외부 폼 서비스 연결이 필요합니다.
- **뉴스룸 CMS** : 게시글이 `p_misc.py`에 하드코딩되어 있습니다.
  글이 늘어나면 별도 관리 방식을 검토해야 합니다.
- **지점 실시간 현황** : 오픈 이후 유닛 가동률 등을 연동하려면
  운영 시스템과의 API 연결이 필요합니다.

---

## 9. 회사 정보

| 항목 | 내용 |
|---|---|
| 법인명 | 에이치엠케이스토리지 주식회사 |
| 대표이사 | 김성룡 |
| 사업자등록번호 | 229-87-03308 |
| 주소 | 서울특별시 강남구 논현동 203, 3층 |
| 대표전화 | 1555-5335 |
| 이메일 | hmkholdings@hmkholdings.com |
