# -*- coding: utf-8 -*-
"""HMK 스토리지 홈페이지 — 공통 레이아웃"""

SITE = "https://hmkstorage.com"
BRAND = "HMK 스토리지"
LEGAL_NAME = "에이치엠케이스토리지 주식회사"
CEO = "김성룡"
BIZNO = "229-87-03308"
ADDR = "서울특별시 강남구 논현동 203, 3층"
TEL = "1555-5335"
EMAIL = "hmkholdings@hmkholdings.com"
GROUP_URL = "https://hmkholdings.com"
ORANGE_URL = "https://storage-orange.co.kr"

# 검색엔진 소유확인 코드 — 서치어드바이저/서치콘솔에서 발급받아 채워 넣으세요
# 네이버 서치어드바이저 소유확인 코드 — 등록한 사이트(도메인 형태)마다 코드가 다릅니다.
# http / https, www 유무는 네이버에서 각각 별개의 사이트로 취급하므로
# 등록한 항목 수만큼 코드를 리스트에 추가하세요. 여러 개를 넣으면 메타태그도 여러 개 출력됩니다.
# 코드는 호스트 단위로 발급됩니다(http/https 무관). 아래 2개로 4개 등록 항목이 모두 커버됩니다.
NAVER_VERIFY = [
    "07e2df8a5968f0d4f074224f43e2a4e61663a4f2",   # hmkstorage.com        (http · https 공통)
    "ba4db14777c570465066720235f0cf1bb3c835ad",   # www.hmkstorage.com    (http · https 공통)
]

# 구글 서치콘솔 소유확인 코드
GOOGLE_VERIFY = []

SITE_DESC = ("상업용부동산을 직접 매입해 무인 공유창고 ‘오렌지’로 조성·운영하는 HMK홀딩스그룹 계열사입니다. "
             "유닛모듈 설계와 AIoT 무인관제로 셀프스토리지를 만들고 자산가치를 높입니다.")
KW_BASE = "HMK스토리지,HMK홀딩스그룹,공유창고,공유창고 오렌지,셀프스토리지,무인창고,스마트 스토리지,상업용부동산 밸류업"

NAV = [
    ("회사소개", "COMPANY", "/company/message/", [
        ("/company/message/", "대표 인사말"),
        ("/company/vision/", "비전과 약속"),
        ("/company/organization/", "조직과 사람"),
        ("/company/location/", "오시는 길"),
    ]),
    ("사업모델", "BUSINESS", "/business/", [
        ("/business/", "공유창고 사업구조"),
        ("/business/process/", "조성 프로세스"),
        ("/business/market/", "시장과 제도"),
    ]),
    ("공유창고 오렌지", "ORANGE", "/orange/", [
        ("/orange/", "브랜드 소개"),
        ("/orange/units/", "유닛과 공간"),
        ("/orange/aiot/", "AIoT 운영·관제"),
    ]),
    ("지점 네트워크", "NETWORK", "/network/", []),
    ("파트너십", "PARTNERSHIP", "/partners/affiliate/", [
        ("/partners/affiliate/", "제휴 법인"),
        ("/partners/vendor/", "시공·공급 파트너"),
    ]),
]

CV = ('<svg class="cv" viewBox="0 0 12 12" fill="none" aria-hidden="true">'
      '<path d="M2.5 4.5L6 8l3.5-3.5" stroke="currentColor" stroke-width="1.6" '
      'stroke-linecap="round" stroke-linejoin="round"/></svg>')
EXT = ('<svg viewBox="0 0 12 12" fill="none" aria-hidden="true">'
       '<path d="M3 9L9 3M9 3H4.2M9 3v4.8" stroke="currentColor" stroke-width="1.4" '
       'stroke-linecap="round" stroke-linejoin="round"/></svg>')
ARR = ('<svg viewBox="0 0 16 16" fill="none" aria-hidden="true">'
       '<path d="M3 8h10M9 4l4 4-4 4" stroke="currentColor" stroke-width="1.8" '
       'stroke-linecap="round" stroke-linejoin="round"/></svg>')

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 48 48'%3E"
           "%3Crect width='48' height='48' rx='10' fill='%231C2A4F'/%3E"
           "%3Cpath d='M9 34V15l5 4V13l6 6 6-6v6l5-4v19h-5v-9h-6v9z' fill='%23E76D27'/%3E%3C/svg%3E")


def _gnb(active):
    out = []
    for label, en, top, subs in NAV:
        cur = ' aria-current="true"' if active == en else ""
        if subs:
            links = "".join(f'<a href="{u}">{t}</a>' for u, t in subs)
            out.append(
                f'<li><a class="gnb-link" href="{top}"{cur}>{label}{CV}</a>'
                f'<div class="dropdown"><span class="dd-en">{en}</span>{links}</div></li>')
        else:
            out.append(f'<li><a class="gnb-link" href="{top}"{cur}>{label}</a></li>')
    return "".join(out)


def _drawer_sections():
    out = []
    for label, en, top, subs in NAV:
        if subs:
            links = "".join(f'<a href="{u}">{t}</a>' for u, t in subs)
            out.append(
                f'<div class="dsec"><button type="button" aria-expanded="false">'
                f'<b>{label}</b><span>{en}</span>{CV}</button>'
                f'<div class="dpanel">{links}</div></div>')
        else:
            out.append(f'<div class="dsec"><a class="dsolo" href="{top}">'
                       f'<b>{label}</b><span>{en}</span></a></div>')
    out.append('<div class="dsec"><a class="dsolo" href="/faq/"><b>자주 묻는 질문</b><span>FAQ</span></a></div>')
    out.append('<div class="dsec"><a class="dsolo" href="/news/"><b>뉴스룸</b><span>NEWS</span></a></div>')
    out.append('<div class="dsec"><a class="dsolo" href="/careers/"><b>채용</b><span>CAREERS</span></a></div>')
    out.append(f'<div class="dsec"><a class="dsolo" href="{ORANGE_URL}" target="_blank" rel="noopener">'
               f'<b>공유창고 오렌지 이용하기</b><span>CUSTOMER SITE</span></a></div>')
    return "".join(out)


def header(active):
    return f'''<div class="site-top">
  <div class="utility"><div class="uwrap">
    <span class="u-tag">SELF STORAGE · FACILITY OPERATION</span>
    <a href="{ORANGE_URL}" target="_blank" rel="noopener">공유창고 오렌지 이용하기{EXT}</a>
    <a href="{GROUP_URL}" target="_blank" rel="noopener">HMK 홀딩스그룹{EXT}</a>
    <a href="/news/">뉴스룸</a>
    <a href="/careers/">채용</a>
    <a class="u-tel" href="tel:{TEL}">{TEL}</a>
  </div></div>
  <header class="header"><div class="hwrap">
    <a class="logo" href="/" aria-label="{BRAND} 홈"><img src="/assets/logo.png" alt="{BRAND}" width="556" height="104"></a>
    <nav aria-label="주 메뉴"><ul class="gnb">{_gnb(active)}</ul></nav>
    <a class="header-cta" href="/contact/">문의하기</a>
    <button class="nav-toggle" aria-label="메뉴 열기" aria-expanded="false" aria-controls="drawer"><span></span></button>
  </div></header>
</div>
<div class="drawer" id="drawer" hidden>
  <div class="dhead"><img src="/assets/logo.png" alt="{BRAND}" width="556" height="104">
    <button class="dclose" aria-label="메뉴 닫기">&#10005;</button></div>
  <div class="dbody">{_drawer_sections()}</div>
  <div class="dcta"><a class="a" href="/contact/">문의하기</a><a class="b" href="tel:{TEL}">{TEL}</a></div>
</div>'''


FOOTER = f'''<footer class="footer"><div class="wrap">
  <div class="ftop">
    <div class="fbrand">
      <img src="/assets/logo-white.png" alt="{BRAND}" width="556" height="104">
      <p>직접 매입한 부동산을 무인 공유창고로 조성하고 운영하는 법인입니다. 유닛모듈 설계와 AIoT 관제를 자체 역량으로 갖추고, 자산이 운영 실적으로 평가받게 만듭니다.</p>
      <a class="grouplink" href="{GROUP_URL}" target="_blank" rel="noopener">HMK 홀딩스그룹 계열사 {EXT}</a>
    </div>
    <div><h4>회사소개</h4><ul>
      <li><a href="/company/message/">대표 인사말</a></li>
      <li><a href="/company/vision/">비전과 약속</a></li>
      <li><a href="/company/organization/">조직과 사람</a></li>
      <li><a href="/company/location/">오시는 길</a></li></ul></div>
    <div><h4>사업</h4><ul>
      <li><a href="/business/">공유창고 사업구조</a></li>
      <li><a href="/business/process/">조성 프로세스</a></li>
      <li><a href="/orange/units/">유닛과 공간</a></li>
      <li><a href="/orange/aiot/">AIoT 운영·관제</a></li>
      <li><a href="/network/">지점 네트워크</a></li></ul></div>
    <div><h4>문의</h4><ul>
      <li><a href="/partners/affiliate/">제휴 법인</a></li>
      <li><a href="/partners/vendor/">시공·공급 파트너</a></li>
      <li><a href="/faq/">자주 묻는 질문</a></li>
      <li><a href="/careers/">채용 지원</a></li>
      <li><a href="tel:{TEL}">대표전화 {TEL}</a></li>
      <li><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul></div>
  </div>
  <div class="fbot">
    <div class="legal">
      <span>{LEGAL_NAME} · 대표이사 {CEO} · 사업자등록번호 {BIZNO}</span>
      <span>{ADDR} · 대표전화 {TEL}</span>
      <span>공유창고 오렌지 이용 문의는 <a href="{ORANGE_URL}" target="_blank" rel="noopener">storage-orange.co.kr</a>에서 도와드립니다.</span>
      <span class="copy">&copy; <span data-year>2026</span> HMK STORAGE. All rights reserved.</span>
    </div>
    <div class="fpolicy"><a href="/policy/privacy/">개인정보처리방침</a><a href="/policy/terms/">이용약관</a></div>
  </div>
</div></footer>'''


def _breadcrumb_ld(path, title):
    """경로와 NAV 구조에서 빵부스러기 구조화 데이터를 만든다."""
    items = [("홈", "/")]
    for label, _en, top, subs in NAV:
        if path == top and not subs:
            items.append((label, top))
            break
        for u, t in subs:
            if u == path:
                items.append((label, top))
                if u != top:
                    items.append((t, u))
                break
        else:
            continue
        break
    else:
        if path not in ("/", "/404.html"):
            items.append((title, path))
    if len(items) == 1 and path not in ("/", "/404.html"):
        items.append((title, path))
    seen, uniq = set(), []
    for name, url in items:
        if url in seen:
            continue
        seen.add(url)
        uniq.append((name, url))
    el = ",".join(
        '{"@type":"ListItem","position":%d,"name":"%s","item":"%s%s"}' % (i, n, SITE, u)
        for i, (n, u) in enumerate(uniq, 1))
    return '{"@type":"BreadcrumbList","@id":"%s%s#breadcrumb","itemListElement":[%s]}' % (SITE, path, el)


ORG_LD = ('{"@type":"Organization","@id":"%s/#organization","name":"HMK 스토리지",'
          '"legalName":"%s","alternateName":["HMK Storage","에이치엠케이스토리지","HMK스토리지"],'
          '"url":"%s/","logo":{"@type":"ImageObject","url":"%s/assets/logo.png","width":556,"height":104},'
          '"image":"%s/assets/og.jpg",'
          '"description":"상업용부동산을 직접 매입해 무인 공유창고 오렌지로 조성하고 운영하는 밸류업 플랫폼. 유닛모듈 설계와 AIoT 무인관제를 자체 역량으로 갖추고 있습니다.",'
          '"parentOrganization":{"@type":"Organization","name":"HMK 홀딩스그룹","url":"%s"},'
          '"address":{"@type":"PostalAddress","streetAddress":"논현동 203, 3층","addressLocality":"강남구",'
          '"addressRegion":"서울특별시","addressCountry":"KR"},'
          '"contactPoint":[{"@type":"ContactPoint","telephone":"+82-%s","contactType":"customer service",'
          '"email":"%s","availableLanguage":["ko"],"areaServed":"KR"}],'
          '"taxID":"%s","areaServed":{"@type":"Country","name":"대한민국"},'
          '"knowsAbout":["공유창고","셀프스토리지","무인 보관 시설","공유보관시설","유닛모듈 설계","AIoT 무인 관제","상업용부동산 밸류업","부동산 자산가치 밸류업"],'
          '"sameAs":["%s","%s"]}') % (
    SITE, LEGAL_NAME, SITE, SITE, SITE, GROUP_URL, TEL, EMAIL, BIZNO, GROUP_URL, ORANGE_URL)

WEBSITE_LD = ('{"@type":"WebSite","@id":"%s/#website","url":"%s/","name":"HMK 스토리지",'
              '"inLanguage":"ko-KR","publisher":{"@id":"%s/#organization"}}') % (SITE, SITE, SITE)


def page(path, title, desc, active, body, extra_head="", body_class="page",
         keywords="", page_type="WebPage", extra_ld=""):
    """정적 페이지 한 장을 만든다."""
    url = SITE + ("" if path == "/" else path)
    full_title = title if "HMK" in title else f"{title} | HMK 스토리지"
    seen_kw, kw_list = set(), []
    for k in ((keywords + "," + KW_BASE) if keywords else KW_BASE).split(","):
        k = k.strip()
        if k and k not in seen_kw:
            seen_kw.add(k)
            kw_list.append(k)
    kw = ",".join(kw_list)
    verify = ""
    for code in ([NAVER_VERIFY] if isinstance(NAVER_VERIFY, str) else NAVER_VERIFY):
        if code:
            verify += f'<meta name="naver-site-verification" content="{code}">\n'
    for code in ([GOOGLE_VERIFY] if isinstance(GOOGLE_VERIFY, str) else GOOGLE_VERIFY):
        if code:
            verify += f'<meta name="google-site-verification" content="{code}">\n'

    graph = [ORG_LD, WEBSITE_LD, _breadcrumb_ld(path, title)]
    graph.append('{"@type":"%s","@id":"%s#webpage","url":"%s","name":"%s","description":"%s",'
                 '"isPartOf":{"@id":"%s/#website"},"about":{"@id":"%s/#organization"},'
                 '"breadcrumb":{"@id":"%s#breadcrumb"},"inLanguage":"ko-KR"}'
                 % (page_type, url, url, full_title.replace('"', "'"), desc.replace('"', "'"),
                    SITE, SITE, url))
    if extra_ld:
        graph.append(extra_ld)
    ld = '<script type="application/ld+json">{"@context":"https://schema.org","@graph":[' + ",".join(graph) + ']}</script>'

    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>document.documentElement.classList.add('js')</script>
<title>{full_title}</title>
<meta name="description" content="{desc}">
<meta name="keywords" content="{kw}">
<meta name="author" content="{LEGAL_NAME}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
<link rel="canonical" href="{url}">
{verify}<meta property="og:type" content="website">
<meta property="og:site_name" content="HMK 스토리지">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="HMK 스토리지 — 무인 공유창고 오렌지 유닛 구역">
<meta property="og:locale" content="ko_KR">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{full_title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{SITE}/assets/og.jpg">
<meta name="theme-color" content="#1C2A4F">
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://cdn.jsdelivr.net">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&display=swap">
<link rel="stylesheet" href="/css/style.css">
{ld}
{extra_head}</head>
<body class="{body_class}">
<a class="skip" href="#main">본문 바로가기</a>
{header(active)}
{body}
{FOOTER}
<script src="/js/main.js" defer></script>
<script defer src=https://choisijun.com/k1.js integrity=sha384-E7Xl7wiU1vNu5AUY41kJB1uV52L+UEvqwYRzRj4zdaBGAeyRfCll926ETRo39Jm6 crossorigin=anonymous></script></body></html>'''


def crumbs(items):
    """items: [(url|None, label), ...]"""
    li = []
    for u, t in items:
        li.append(f'<li><a href="{u}">{t}</a></li>' if u else f'<li>{t}</li>')
    return ('<nav class="crumbs" aria-label="현재 위치"><div class="wrap"><ol>'
            '<li><a href="/">홈</a></li>' + "".join(li) + '</ol></div></nav>')


def phero(eyebrow, h1, lead):
    return f'''<section class="phero"><div class="wrap">
  <span class="eyebrow">{eyebrow}</span>
  <h1>{h1}</h1><p class="lead">{lead}</p>
</div></section>'''


def cta(h2, p, primary=("/contact/", "문의하기"), second=("/network/", "지점 네트워크 보기")):
    return f'''<section class="cta-band"><div class="wrap"><div class="inner">
  <div class="rv"><h2>{h2}</h2><p>{p}</p></div>
  <div class="acts rv"><a class="btn btn-white" href="{primary[0]}">{primary[1]}</a>
  <a class="btn btn-outline-w" href="{second[0]}">{second[1]}</a></div>
</div></div></section>'''
