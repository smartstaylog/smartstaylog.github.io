# -*- coding: utf-8 -*-
"""SmartStayLog magazine thumbnails — deep navy + mint, Korean system font (2026-12-30 batch)."""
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
        ks = 30
    while ks > 18 and (d.textlength(kicker, font=ImageFont.truetype(FONT, ks)) + 2 * len(kicker)) > (W - 96 - 96):
        ks -= 1
    spaced(d, (96, 210), kicker, ImageFont.truetype(FONT, ks), MUTED, tracking=2)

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
    ("ev-used-battery-performance-evaluation-2027.png", "시사·경제", ["전기차 사용후 배터리 성능평가", "2027년 7월 1일부터"], "재제조·재사용·재활용 3등급 · 재제조 배터리 유통전 안전검사 · 법률 제21412호"),
    ("student-loan-repayment-standard-income-2027.png", "생활정보", ["학자금 대출 상환기준소득", "3,240만 원으로"], "2027년 1월부터 · 3,037만 원에서 6.7% 인상 · 의무상환액은 초과분의 20~25%"),
    ("small-car-fuel-tax-refund-extension-2027.png", "생활정보", ["경차 유류세 환급", "2029년 말까지 3년 연장"], "리터당 250원 · 연 30만 원 그대로 · 휘발유·경유 250원, LPG 전액"),
    ("fujiyoshida-fujikawaguchiko-accommodation-tax-2027.png", "여행·꿀팁", ["후지요시다·후지카와구치코", "숙박세 1박 200엔"], "2027년 4월 1일부터 · 체크인 기준 · 3월 31일→4월 1일 숙박은 제외"),
    ("late-filing-penalty-reduction-2027.png", "시사·경제", ["기한 후 신고 1주일이면", "무신고가산세 75% 감면"], "2027년 1월 1일부터 · 해외금융계좌 명단공개 30억 초과 · 포상금 상한 폐지"),
]
for name, cat, lines, kicker in CARDS:
    make(name, cat, lines, kicker)
