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
    ("파트너십", "PARTNERSHIP", "/partners/landlord/", [
        ("/partners/landlord/", "건물주 제안"),
        ("/partners/vendor/", "시공·공급 파트너"),
        ("/partners/affiliate/", "제휴 법인"),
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
      <p>비어 있는 상가와 유휴 지하층을 24시간 무인 보관 시설로 바꾸고 직접 운영하는 법인입니다. 입지 검토부터 설계·시공, 오픈 이후 관제까지 한 조직 안에서 처리합니다.</p>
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
      <li><a href="/partners/landlord/">건물주 제안</a></li>
      <li><a href="/partners/vendor/">시공·공급 파트너</a></li>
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


def page(path, title, desc, active, body, extra_head="", body_class="page"):
    """정적 페이지 한 장을 만든다."""
    url = SITE + path
    full_title = title if title.startswith(BRAND) else f"{title} | {BRAND}"
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>document.documentElement.classList.add('js')</script>
<title>{full_title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og.jpg">
<meta property="og:locale" content="ko_KR">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1C2A4F">
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://cdn.jsdelivr.net">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&display=swap">
<link rel="stylesheet" href="/css/style.css">
{extra_head}</head>
<body class="{body_class}">
<a class="skip" href="#main">본문 바로가기</a>
{header(active)}
{body}
{FOOTER}
<script src="/js/main.js" defer></script>
</body></html>'''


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
