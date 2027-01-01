# -*- coding: utf-8 -*-
"""SmartStayLog magazine thumbnails — deep navy + mint, Korean system font (2027-01-02 batch)."""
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
    ("electronic-shareholders-meeting-2027.png", "시사·경제", ["상법 전자주주총회 도입", "자산 2조 원 이상 상장사는 의무"], "2027년 1월 1일 시행 · 정관에 없으면 이사회 결의로 개최 · 기록 5년 보존"),
    ("patient-framework-act-2027.png", "생활정보", ["환자기본법 2027년 4월 29일 시행", "환자 권리 12·의무 4, 환자안전법 폐지"], "환자정책위원회 · 5년 기본계획 · 의무보고 4가지 사고 · 환자의 날 5월 29일"),
    ("draft-beer-excise-relief-2027.png", "시사·경제", ["생맥주 주세 감면 20%→10%", "1킬로리터당 79만 7,100원"], "2027년 1월 1일 시행 · 8리터 이상 별도 추출장치 맥주 · 2029년 말까지"),
    ("china-ceta-pre-registration-2027.png", "여행·꿀팁", ["중국 무비자 입국 사전신고 C-ETA", "1월 4일 시행, 3월 말까지 과도기"], "한국·일본·뉴질랜드·페루 일반 여권 · consular.mfa.gov.cn/CETA/"),
    ("treasury-share-disposal-acquisition-gift-tax-2027.png", "시사·경제", ["자기주식 처분·취득에 증여세", "2027년 1월 1일부터 준용"], "처분은 증자 이익·취득은 감자 이익 규정 준용 · 대통령령으로 이익 계산"),
]
for name, cat, lines, kicker in CARDS:
    make(name, cat, lines, kicker)
