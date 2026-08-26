# -*- coding: utf-8 -*-
"""유닛 정면 도면 SVG — 실제 시공 규격(900×900×2,000)을 그대로 그린다."""

X0, X1 = 62, 172          # 폭 900mm
Y0, Y1 = 26, 206          # 높이 2,000mm
DIMX = 196                # 세로 치수선 x
DIMY = 224                # 가로 치수선 y


def _dim_v(label):
    return f'''<path class="d-dim" d="M{DIMX} {Y0}h-8M{DIMX} {Y1}h-8M{DIMX} {Y0}V{Y1}"/>
<path class="d-dim" d="M{DIMX-3} {Y0+6}l3-6 3 6M{DIMX-3} {Y1-6}l3 6 3-6"/>
<text class="d-txt" x="{DIMX+7}" y="{(Y0+Y1)/2+3}">{label}</text>'''


def _dim_h(label):
    return f'''<path class="d-dim" d="M{X0} {DIMY}v-8M{X1} {DIMY}v-8M{X0} {DIMY}H{X1}"/>
<path class="d-dim" d="M{X0+6} {DIMY-3}l-6 3 6 3M{X1-6} {DIMY-3}l6 3-6 3"/>
<text class="d-txt" x="{(X0+X1)/2}" y="{DIMY+14}" text-anchor="middle">{label}</text>'''


def _handle(cx, cy):
    return f'<rect x="{cx-2}" y="{cy-6}" width="4" height="12" rx="1.4" fill="#16223F" opacity=".8"/>'


def unit_svg(kind):
    """kind: 'a' 1.0룸 · 'b' 큐브1(3단) · 'c' 큐브2(2단)"""
    w = X1 - X0
    h = Y1 - Y0
    parts = []

    # 상부 마감 · 다리 (현장 시공 사양)
    parts.append(f'<rect class="d-top" x="{X0-3}" y="{Y0-7}" width="{w+6}" height="7" rx="1.5"/>')
    parts.append(f'<path class="d-line" d="M{X0+6} {Y1}v6M{X1-6} {Y1}v6"/>')
    parts.append(f'<path class="d-dim" d="M{X0-10} {Y1+6}H{X1+10}"/>')

    if kind == "a":
        parts.append(f'<rect class="d-side" x="{X0}" y="{Y0}" width="{w}" height="{h}" rx="2"/>')
        parts.append(f'<rect class="d-body" x="{X0+5}" y="{Y0+5}" width="{w-10}" height="{h-10}" rx="2"/>')
        parts.append(_handle(X1 - 15, (Y0 + Y1) / 2))
        parts.append(f'<text class="d-txt" x="{X0+11}" y="{Y0+22}" fill="#fff">R009</text>')
        seg_label = "1단 · 도어 1"
    elif kind == "b":
        parts.append(f'<rect class="d-side" x="{X0}" y="{Y0}" width="{w}" height="{h}" rx="2"/>')
        ratios = [670, 665, 665]
        total = sum(ratios)
        y = Y0
        for i, r in enumerate(ratios):
            seg = h * r / total
            parts.append(f'<rect class="d-body" x="{X0+5}" y="{y+4}" width="{w-10}" height="{seg-8:.1f}" rx="2"/>')
            parts.append(_handle(X1 - 15, y + seg / 2))
            y += seg
        parts.append(f'<text class="d-txt" x="{X0+11}" y="{Y0+20}" fill="#fff">S50</text>')
        seg_label = "3단 · 도어 3"
    else:
        parts.append(f'<rect class="d-side" x="{X0}" y="{Y0}" width="{w}" height="{h}" rx="2"/>')
        y = Y0
        for i in range(2):
            seg = h / 2
            parts.append(f'<rect class="d-body" x="{X0+5}" y="{y+4}" width="{w-10}" height="{seg-8:.1f}" rx="2"/>')
            parts.append(_handle(X1 - 15, y + seg / 2))
            y += seg
        parts.append(f'<text class="d-txt" x="{X0+11}" y="{Y0+20}" fill="#fff">L101</text>')
        seg_label = "2단 · 도어 2"

    parts.append(_dim_v("2,000"))
    parts.append(_dim_h("900"))
    parts.append(f'<text class="d-txt" x="{X0-8}" y="{Y1+4}" text-anchor="end">D 900</text>')

    return (f'<svg viewBox="0 0 240 244" role="img" aria-label="{seg_label} 유닛 정면 도면, '
            f'가로 900 세로 900 높이 2,000밀리미터">' + "".join(parts) + "</svg>")


UNITS = [
    ("a", "TYPE A", "1.0 룸", "900 × 900 × 2,000 mm",
     "가장 큰 단일 도어 유닛입니다. 이삿짐이나 계절가전처럼 부피가 큰 짐을 한 칸에 그대로 넣을 수 있습니다.",
     "이사 임시보관 · 캠핑·스키 장비 · 가구 · 사업장 재고"),
    ("c", "TYPE C", "큐브 2 (2단)", "900 × 900 × 1,000 mm",
     "같은 기둥 폭을 위아래 두 칸으로 나눈 유닛입니다. 서서 꺼내 쓰기 편한 높이라 손이 자주 가는 짐에 맞습니다.",
     "의류·이불 · 서류 박스 · 취미 장비 · 소규모 재고"),
    ("b", "TYPE B", "큐브 1 (3단)", "900 × 900 × 670 mm",
     "가장 작은 단위로 나눈 유닛입니다. 짐이 많지 않은 1인 가구나 문서 보관이 목적인 사업자에게 적합합니다.",
     "문서·장부 · 개인 소장품 · 소형 가전 · 재고 샘플"),
]
