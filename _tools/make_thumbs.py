# -*- coding: utf-8 -*-
"""SmartStayLog magazine thumbnails — deep navy + mint, Korean system font."""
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
    ("yearend-tax-2026.png", "시사·경제", ["2026년 귀속 연말정산", "달라진 공제 4가지"], "2027년 2월 정산 대비"),
    ("minimum-wage-2027.png", "생활정보", ["2027년 최저임금", "월 2,236,300원"], "달라지는 복지 제도까지"),
    ("winter-energy.png", "생활정보", ["12월 난방비", "고지서 줄이는 순서"], "에너지캐시백·복지할인"),
    ("generative-ai-2027.png", "IT·AI", ["생성형 AI 활용법", "저작권·표시 의무"], "실수 줄이는 5가지"),
    ("bali-entry-2027.png", "여행·꿀팁", ["발리 출국 준비", "e-VOA·관광세"], "통합신고 3단계"),
    ("child-allowance-2026.png", "생활정보", ["아동수당 9세 미만", "월 10만~13만 원"], "지역별 추가지급"),
    ("ai-privacy-2026.png", "IT·AI", ["생성형 AI 개인정보", "넣기 전 4가지 점검"], "개인정보위 가이드"),
    ("thailand-tdac-2026.png", "여행·꿀팁", ["태국 TDAC", "3일 안에 무료 제출"], "가족 10명 한 번에"),
    ("break-time-2026.png", "시사·경제", ["4시간 근무 휴게시간", "요청하면 바로 퇴근"], "12월 10일 시행"),
    ("pg-settlement-2026.png", "시사·경제", ["쇼핑몰 정산대금", "PG사가 따로 맡깁니다"], "12월 17일 시행 · 60%→100%"),
    ("kpass-2027.png", "시사·경제", ["2027년 모두의카드", "확정 8,720억·미정"] , "환급률은 아직 공고 전"),
    ("monthly-rent-tax-credit-2026.png", "생활정보", ["월세 세액공제", "서류 3장이면 끝"], "집주인 동의서는 없습니다"),
    ("dependent-deduction-guide-2026.png", "생활정보", ["부양가족 공제", "탈락은 소득에서 갈린다"], "100만 원 → 2027년 300만 원"),
    ("card-deduction-strategy-2026.png", "시사·경제", ["카드 소득공제", "25% 넘긴 뒤의 순서"], "2026 한도 확대 · 2027 개편"),
    ("pension-account-structure-2026.png", "시사·경제", ["연금계좌 세 층", "잠기는 조건"], "148만 5천 원 환급 · 12월 31일 마감"),
    ("parental-leave-pay-2026.png", "생활정보", ["2027년 육아휴직 급여", "250만 원은 그대로"], "구간별 250 · 200 · 160만 원"),
    ("pipe-freeze-repair-2026.png", "생활정보", ["수도계량기 동파", "채우고 틀고 녹이기"], "수리비는 누구 몫일까"),
    ("travel-card-fx-2026.png", "여행·꿀팁", ["환전 수수료 0원", "세 카드의 다른 조건"], "58종 · 46종 · 17종"),
    ("travel-esim-roaming-2026.png", "여행·꿀팁", ["해외여행 데이터", "로밍·eSIM·유심"], "하루 11,000원, 300MB vs 1GB"),
    ("ai-voice-phishing-2026.png", "IT·AI", ["AI 보이스피싱", "끊고 직접 확인"], "안심차단 3종 · 신고 번호"),
    ("dual-income-deduction-owner-2026.png", "시사·경제", ["맞벌이 공제", "가져올 것과 못 가져올 것"], "배우자 소득 100만 원이 갈림길"),
    ("arrival-cards-4-countries-2027.png", "여행·꿀팁", ["입국 전 전자신고서", "네 나라, 모두 무료"], "발리·태국·싱가포르·말레이시아"),
    ("youth-future-savings-2027.png", "시사·경제", ["청년미래적금", "우대형 15%·지방 25%"], "2027년 3차 모집 1분기"),
    ("minimum-wage-net-pay-2027.png", "생활정보", ["2027년 최저임금", "실수령액 201만 원대"], "4대보험 22만 원 공제"),
    ("energy-cashback-2027.png", "생활정보", ["전기·가스 캐시백", "신청한 달부터 계산"], "12월 검침분이 확대 마지막"),
    ("multi-child-support-2027.png", "생활정보", ["2027 다자녀 지원", "2자녀와 3자녀 사이"], "아이맞이지원금 1,000만~2,000만"),
]

for name, cat, lines, kicker in CARDS:
    make(name, cat, lines, kicker)

# --- OG image (1200x630) ---
og = Image.new("RGB", (1200, 630), NAVY)
d = ImageDraw.Draw(og)
d.rectangle([0, 0, 1199, 629], outline=(45, 212, 191, 60), width=2)
d.rectangle([80, 96, 170, 101], fill=MINT)
f1 = ImageFont.truetype(FONT, 40)
f2 = ImageFont.truetype(FONT, 74)
f3 = ImageFont.truetype(FONT, 28)
spaced(d, (80, 126), "SMARTSTAYLOG", f1, MINT, tracking=4)
bold_text(d, (78, 226), "오늘의 인사이트", f2, WHITE, weight=3)
d.text((80, 320), "시사 · 경제 · 생활정보 · 실전 꿀팁", font=ImageFont.truetype(FONT, 36), fill=(212, 228, 234))
d.rectangle([80, 520, 1120, 522], fill=(255, 255, 255, 30))
spaced(d, (80, 542), "숫자와 근거로 확인한 생활 정보 매거진", f3, MUTED, tracking=1)
og.save("assets/images/og-default.png", "PNG", optimize=True)
print("saved og-default.png", og.size)
