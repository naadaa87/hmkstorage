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
│   ├── landlord/               건물주 제안
│   ├── vendor/                 시공·공급 파트너
│   └── affiliate/              제휴 법인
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
| `p_network.py` | 지점 네트워크, 파트너십 3개 페이지 |
| `p_misc.py` | 뉴스·채용·문의·정책·404 |

회사 정보(대표이사, 주소, 전화, 이메일)는 `base.py` 상단 상수만 고치면
21개 페이지 전체에 한 번에 반영됩니다.

HTML 파일을 직접 고쳐도 동작하지만, 다음번에 `gen.py`를 실행하면
덮어쓰기 되므로 생성기 쪽을 고치는 편이 안전합니다.

---

## 4. 디자인 기준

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

## 5. 표기 원칙

배포 전 내용을 수정할 때 아래 기준을 지켜 주세요.

- 지점 상태는 **오픈 / 조성 중 / 계획**으로 구분해 표기합니다.
  계획 단계 지점을 운영 중인 것처럼 쓰지 않습니다.
- `국내 최초`, `국내 최대` 등 최상급 표현을 쓰지 않습니다.
- 수익률·배당·발행 규모 등 투자 관련 수치는 이 사이트에 넣지 않습니다.
  법인 홈페이지는 투자 권유를 목적으로 하지 않습니다.
- 건물주 제안은 `수익보장` 대신 검토 프로세스·적합조건·운영체계 중심으로
  설명합니다.
- 수치를 인용할 때는 기준일과 산정 근거를 함께 적습니다.

---

## 6. 아직 연결되지 않은 것

- **문의 폼 접수** : 현재 입력값 검증과 접수 안내까지만 동작합니다.
  실제 메일 발송이나 CRM 연동은 Cloudflare Pages Functions 또는
  외부 폼 서비스 연결이 필요합니다.
- **뉴스룸 CMS** : 게시글이 `p_misc.py`에 하드코딩되어 있습니다.
  글이 늘어나면 별도 관리 방식을 검토해야 합니다.
- **지점 실시간 현황** : 오픈 이후 유닛 가동률 등을 연동하려면
  운영 시스템과의 API 연결이 필요합니다.

---

## 7. 회사 정보

| 항목 | 내용 |
|---|---|
| 법인명 | 에이치엠케이스토리지 주식회사 |
| 대표이사 | 김성룡 |
| 사업자등록번호 | 229-87-03308 |
| 주소 | 서울특별시 강남구 논현동 203, 3층 |
| 대표전화 | 1555-5335 |
| 이메일 | hmkholdings@hmkholdings.com |
