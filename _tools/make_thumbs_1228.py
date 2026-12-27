# -*- coding: utf-8 -*-
"""SmartStayLog magazine thumbnails — deep navy + mint, Korean system font (2026-12-28 batch)."""
from PIL import Image, ImageDraw, ImageFont
import os

FONT = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"
FONT_SERIF = "/usr/share/fonts/pickle-hwp/NotoSerifCJKkr-Regular.ttf"
OUT = "assets/images/thumbs"
os.makedirs(OUT, exist_ok=True)

NAVY = (15, 44, 63)        # #0F2C3F
NAVY_DEEP = (10, 32, 46)
MINT = (45, 212, 191)      # #2DD4BF
WHITE = (245, 249, 250)
MUTED = (120, 158, 172)

W, H = 1600, 900


def band(img):
    """Very soft vertical wash so the card does not look flat (one blended layer)."""
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    grad = Image.new("RGBA", (1, img.size[1]))
    px = grad.load()
    for y in range(img.size[1]):
        t = y / (img.size[1] - 1)
        px[0, y] = (255, 255, 255, int(20 * (1 - t) ** 1.4))
    overlay = grad.resize(img.size)
    return Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")


def spaced(draw, xy, text, font, fill, tracking=0):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font) + tracking
    return x


def bold_text(draw, xy, text, font, fill, weight=2):
    """Fake a semibold weight with a same-colour stroke (only Regular is installed)."""
    draw.text(xy, text, font=font, fill=fill, stroke_width=weight, stroke_fill=fill)


def make(filename, category, lines, kicker=None):
    img = Image.new("RGB", (W, H), NAVY)
    img = band(img)
    d = ImageDraw.Draw(img)

    # faint oversized ring, bottom-right
    ring = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    rd = ImageDraw.Draw(ring)
    rd.ellipse([W - 520, H - 470, W + 180, H + 230], outline=(45, 212, 191, 26), width=3)
    rd.ellipse([W - 380, H - 330, W + 40, H + 90], outline=(45, 212, 191, 16), width=2)
    img = Image.alpha_composite(img.convert("RGBA"), ring)

    # thin mint frame
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W - 1, H - 1], outline=(45, 212, 191, 40), width=2)

    # mint accent rule
    d.rectangle([96, 118, 216, 124], fill=MINT)

    f_cat = ImageFont.truetype(FONT, 30)
    f_kick = ImageFont.truetype(FONT, 30)
    f_mark = ImageFont.truetype(FONT, 26)

    spaced(d, (96, 158), category, f_cat, MINT, tracking=6)
    if kicker:
        spaced(d, (96, 210), kicker, f_kick, MUTED, tracking=2)

    # title: auto-fit so every card reads at the same weight
    body = 104 if len(lines) == 2 else 92
    while body > 54:
        f_title = ImageFont.truetype(FONT, body)
        widest = max(d.textlength(t, font=f_title) for t in lines)
        if widest <= W - 200:
            break
        body -= 2
    f_title = ImageFont.truetype(FONT, body)
    line_h = int(body * 1.34)
    block_h = line_h * len(lines)
    top = 330 if len(lines) == 2 else 300
    top = min(top, H - 190 - block_h)
    y = top
    for line in lines:
        bold_text(d, (96, y), line, f_title, WHITE, weight=2)
        y += line_h

    # bottom rule + watermark
    d.rectangle([96, H - 128, W - 96, H - 126], fill=(255, 255, 255, 26))
    spaced(d, (96, H - 104), "SMARTSTAYLOG", f_mark, (150, 186, 198), tracking=5)
    d.text((W - 96 - d.textlength("인사이트 매거진", font=ImageFont.truetype(FONT, 24)), H - 100),
           "인사이트 매거진", font=ImageFont.truetype(FONT, 24), fill=MUTED)

    img.convert("RGB").save(os.path.join(OUT, filename), "PNG", optimize=True)
    print("saved", filename, img.size)


CARDS = [
    ("indoor-air-quality-measurement-report-2027.png", "시사·경제", ["실내공기질 측정결과 제출", "2027년 1월 8일부터"], "다중이용시설 · 미제출·거짓 제출 500만 원 이하 과태료 · 10년 기록·보존은 기존 의무"),
    ("national-technical-qualification-experience-2027.png", "생활정보", ["기술사·기능장 응시경력 1년 완화", "2027년 1월 1일부터"], "기능사→기술사 7년→6년 · 과정평가형 외부평가에 심층면접 추가"),
    ("game-content-production-tax-credit-2027.png", "생활정보", ["게임콘텐츠 제작비 10% 공제", "2027년 1월 1일부터"], "중소기업 국내 지출 · 2029년 말까지 · 처음 이용자에게 제공한 과세연도에 공제"),
    ("san-sebastian-tourist-tax-2027.png", "여행·꿀팁", ["산세바스티안 관광숙박세", "2027년 1월 1일부터"], "1인 1박 €1.25~€6.50 · IVA 10% 별도 · 여름 50% 할증 · 최대 6박"),
    ("domestic-production-tax-credit-2027.png", "시사·경제", ["국내생산세액공제 2027년 시행", "7개 분야 판매량 기준"], "지역 우대 100~150% · 2036년까지 단계 축소 · 수도권과밀억제권역 생산은 제외"),
]
for name, cat, lines, kicker in CARDS:
    make(name, cat, lines, kicker)
