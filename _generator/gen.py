# -*- coding: utf-8 -*-
"""HMK 스토리지 홈페이지 정적 빌드 — python3 _generator/gen.py"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import base  # noqa: E402
import p_home, p_company, p_business, p_orange, p_network, p_misc  # noqa: E402

MODULES = [p_home, p_company, p_business, p_orange, p_network, p_misc]

PAGES_FOR_SITEMAP = [
    ("/", "1.0"), ("/company/message/", "0.8"), ("/company/vision/", "0.7"),
    ("/company/organization/", "0.7"), ("/company/location/", "0.6"),
    ("/business/", "0.9"), ("/business/process/", "0.8"), ("/business/market/", "0.7"),
    ("/orange/", "0.9"), ("/orange/units/", "0.8"), ("/orange/aiot/", "0.8"),
    ("/network/", "0.8"), ("/partners/affiliate/", "0.9"),
    ("/partners/vendor/", "0.7"),
    ("/faq/", "0.8"), ("/news/", "0.6"), ("/careers/", "0.6"), ("/contact/", "0.8"),
    ("/policy/privacy/", "0.3"), ("/policy/terms/", "0.3"),
]


def write(rel, text):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    count = 0
    for mod in MODULES:
        for rel, html in mod.build():
            write(rel, html)
            count += 1
            print("  ✓", rel)

    # sitemap.xml
    import datetime
    today = datetime.date.today().isoformat()
    urls = "".join(
        f"<url><loc>{base.SITE}{'' if p == '/' else p}</loc><lastmod>{today}</lastmod>"
        f"<changefreq>monthly</changefreq><priority>{pr}</priority></url>"
        for p, pr in PAGES_FOR_SITEMAP)
    write("sitemap.xml",
          '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + urls + "</urlset>")

    # robots.txt
    write("robots.txt", f"""# HMK 스토리지 — 모든 검색로봇 수집 허용
User-agent: *
Allow: /

# 네이버 검색로봇
User-agent: Yeti
Allow: /

# 구글
User-agent: Googlebot
Allow: /
User-agent: Googlebot-Image
Allow: /

# 다음
User-agent: daum
Allow: /

# 빙
User-agent: bingbot
Allow: /

Sitemap: {base.SITE}/sitemap.xml
""")

    # Cloudflare Pages 설정
    write("_headers", """/*
  X-Content-Type-Options: nosniff
  X-Frame-Options: SAMEORIGIN
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: geolocation=(), microphone=(), camera=()

/assets/*
  Cache-Control: public, max-age=31536000, immutable

/css/*
  Cache-Control: public, max-age=604800

/js/*
  Cache-Control: public, max-age=604800
""")
    write("_redirects", """# 내부 경로 정리
/index.html            /                       301
/company/              /company/message/       301
/partners/             /partners/affiliate/    301
/partners/landlord/    /partners/affiliate/    301

# 기존 아임웹 홈페이지에서 넘어오는 주소 (네이버·구글에 색인돼 있던 URL 보존)
/about                 /company/message/       301
/about/                /company/message/       301
/company               /company/message/       301
/intro                 /company/message/       301
/ceo                   /company/message/       301
/greeting              /company/message/       301
/vision                /company/vision/        301
/business              /business/              301
/service               /business/              301
/storage               /orange/                301
/storage/              /orange/                301
/product               /orange/units/          301
/partner               /partners/affiliate/    301
/partners              /partners/affiliate/    301
/support               /contact/               301
/cs                    /contact/               301
/inquiry               /contact/               301
/recruit               /careers/               301
/career                /careers/               301
/notice                /news/                  301
/news                  /news/                  301
/location              /company/location/      301
/map                   /company/location/      301
/privacy               /policy/privacy/        301
/terms                 /policy/terms/          301
""")
    print(f"\n총 {count}개 페이지 + sitemap/robots/_headers/_redirects 생성 완료")


if __name__ == "__main__":
    main()
