# -*- coding: utf-8 -*-
"""트래블코드 정적 사이트 빌드 스크립트.
   python3 build.py  →  ../travelcode/ 에 HTML·assets·sitemap 생성
"""
import os, re, json, shutil, html, hashlib
from datetime import datetime, timedelta, timezone
from urllib.parse import urlsplit, parse_qsl, urlencode, urlunsplit

import data as D

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(os.path.join(HERE, "..", "travelcode"))
BASE_URL = "https://smartstaylog.github.io/travelcode/"
KST = timezone(timedelta(hours=9))

def _asset_ver():
    h = hashlib.md5()
    for fn in ("data.py", "build.py", "assets/style.css", "assets/app.js"):
        with open(os.path.join(HERE, fn), "rb") as fh:
            h.update(fh.read())
    return h.hexdigest()[:8]

ASSET_VER = _asset_ver()

# Travelpayouts Drive 인증·수익화 스크립트 (트래블코드 전용, 모든 페이지 <head> 끝에 삽입)
TP_SCRIPT = """<script nowprocket data-noptimize="1" data-cfasync="false" data-wpfc-render="false" seraph-accel-crit="1" data-no-defer="1" data-cmp-ab="2">
  (function () {
      var script = document.createElement("script");
      script.async = 1;
      script.setAttribute("data-cmp-ab","2");
      script.src = 'https://emrld.ltd/NjIwMTg3.js?t=620187';
      document.head.appendChild(script);
  })();
</script>"""

BUILD_NOW = datetime.now(KST)
REF_NOW = datetime(2026, 12, 18, 23, 59, tzinfo=KST)  # 기준 시각(데이터 확인일)
ASOF = datetime(2026, 12, 18, 23, 59, tzinfo=KST)

CAT_LABELS = D.CAT_LABELS
REGION_LABELS = D.REGION_LABELS
OTAS = D.OTAS
OTA_ORDER = D.OTA_ORDER

CUR_LABELS = {"KRW": "KRW 결제", "USD": "USD 결제", "ANY": "통화 무관", "JPY": "JPY 결제", "CNY": "CNY 결제"}
KIND_TAGS = {
    "coupon": ("앱 쿠폰 받기", "tag-kind"),
    "auto": ("자동 할인", "tag-kind"),
    "payback": ("포인트 페이백", "tag-kind"),
}


# ----------------------------------------------------------------------------
# helpers
# ----------------------------------------------------------------------------
def esc(s):
    return html.escape(str(s), quote=True)


def parse_iso(dt_str):
    if not dt_str:
        return None
    return datetime.fromisoformat(dt_str)


def ago_label(dt_str, now=BUILD_NOW):
    dt = parse_iso(dt_str)
    if not dt:
        return "오늘 확인"
    diff = now - dt
    mins = int(diff.total_seconds() // 60)
    if mins < 1:
        return "방금 전"
    if mins < 60:
        return f"{mins}분 전"
    hours = mins // 60
    if hours < 24:
        return f"{hours}시간 전"
    days = hours // 24
    return f"{days}일 전"


def days_left(iso):
    if not iso:
        return None
    try:
        d = datetime.strptime(iso[:10], "%Y-%m-%d").replace(tzinfo=KST)
    except Exception:
        return None
    return (d.date() - ASOF.date()).days


def expiry_kr(e):
    if e.get("expiry_text"):
        return e["expiry_text"]
    iso = e.get("expiry")
    if not iso:
        return "미표기"
    y, m, d = [int(x) for x in iso[:10].split("-")]
    return ("" if y == 2026 else f"{y}년 ") + f"{m}월 {d}일까지"


def is_urgent(e):
    dl = days_left(e.get("expiry"))
    return dl is not None and 0 <= dl <= 3


def currency_label(cur):
    return CUR_LABELS.get(cur, cur)


def fmt_min(e):
    bits = []
    if e.get("min_krw"):
        bits.append(f"{e['min_krw']:,}원 이상")
    if e.get("min_usd"):
        bits.append(f"USD {e['min_usd']:,} 이상")
    if not bits:
        return "최소 결제 조건 없음"
    return " + ".join(bits)


def fmt_cap(e):
    bits = []
    if e.get("cap_krw"):
        bits.append(f"최대 {e['cap_krw']:,}원")
    if e.get("cap_usd"):
        bits.append(f"최대 USD {e['cap_usd']:,}")
    if e.get("cap_eur"):
        bits.append(f"최대 €{e['cap_eur']:,} 상당(약 {e['cap_krw']:,}원 환산)")
        return bits[-1]
    if bits:
        return " · ".join(bits)
    if e.get("region_rates"):
        return "할인금액 제한 없음"
    if e.get("pct") or e.get("fixed_krw") or e.get("fixed_usd") or e.get("tiers"):
        return "공식 페이지 표기 없음"
    return "—"


def region_label(e):
    rs = e.get("regions") or []
    if not rs:
        return None
    names = [REGION_LABELS.get(r, r) for r in rs]
    if len(names) <= 2:
        return "·".join(names) + " 한정"
    return f"{names[0]} 등 {len(names)}개 지역 한정"


def trip_aff(url, sub_id):
    parts = urlsplit(url)
    q = parse_qsl(parts.query, keep_blank_values=True)
    custom_sub = None
    kept = []
    for k, v in q:
        if k.lower() == "sub":
            custom_sub = v
            continue
        if k in ("Allianceid", "SID", "trip_sub1"):
            continue
        kept.append((k, v))
    sub = custom_sub if custom_sub else (D.TRIP_SUB1_PREFIX + sub_id)
    kept += [("Allianceid", D.TRIP_ALLIANCE_ID), ("SID", D.TRIP_SID), ("trip_sub1", sub)]
    return urlunsplit((parts.scheme, parts.netloc, parts.path, urlencode(kept), parts.fragment))


TP_MARKER = "825212"
TP_TRS = "620187"
TP_AFFILIATES = {
    "klook.com": {"campaign_id": "137", "p": "4110", "sub_id": "travelcode-klook"},
    "kkday.com": {"campaign_id": "633", "p": "9074", "sub_id": "travelcode-kkday"},
}


def tp_aff(url):
    """klook.com·kkday.com 목적지 URL을 Travelpayouts 제휴 리다이렉트 링크(tp.media/r)로 감싼다.
    Travelpayouts '제휴 링크' 도구에서 같은 목적지 URL로 생성한 링크의 x-url-full 형식 그대로:
    https://tp.media/r?campaign_id=..&marker=825212&p=..&sub_id=travelcode-..&trs=620187&u=<목적지>"""
    if not url:
        return url
    host = (urlsplit(url).hostname or "").lower()
    if host.startswith("www."):
        host = host[4:]
    for domain, cfg in TP_AFFILIATES.items():
        if host == domain or host.endswith("." + domain):
            q = urlencode([
                ("campaign_id", cfg["campaign_id"]),
                ("marker", TP_MARKER),
                ("p", cfg["p"]),
                ("sub_id", cfg["sub_id"]),
                ("trs", TP_TRS),
                ("u", url),
            ])
            return "https://tp.media/r?" + q
    return url


TP_AFFILIATES_EN = {
    "klook.com": {"campaign_id": "137", "p": "4110", "sub_id": "travelcode-en-klook"},
    "kkday.com": {"campaign_id": "633", "p": "9074", "sub_id": "travelcode-en-kkday"},
}
TP_TRIP_SUB1_EN = "travelcode-en"


def tp_aff_en(url):
    """영문 /en/ 페이지 전용 Travelpayouts 링크 — 목적지별 sub_id=travelcode-en-klook / travelcode-en-kkday."""
    if not url:
        return url
    host = (urlsplit(url).hostname or "").lower()
    if host.startswith("www."):
        host = host[4:]
    for domain, cfg in TP_AFFILIATES_EN.items():
        if host == domain or host.endswith("." + domain):
            q = urlencode([
                ("campaign_id", cfg["campaign_id"]),
                ("marker", TP_MARKER),
                ("p", cfg["p"]),
                ("sub_id", cfg["sub_id"]),
                ("trs", TP_TRS),
                ("u", url),
            ])
            return "https://tp.media/r?" + q
    return url


def trip_aff_en(url):
    """영문 /en/ 페이지 전용 Trip.com 파트너스 링크 — Allianceid·SID·trip_sub1=travelcode-en."""
    if not url:
        return url
    parts = urlsplit(url)
    q = parse_qsl(parts.query, keep_blank_values=True)
    kept = [(k, v) for k, v in q if k.lower() not in ("allianceid", "sid", "trip_sub1")]
    kept += [("Allianceid", D.TRIP_ALLIANCE_ID), ("SID", D.TRIP_SID), ("trip_sub1", TP_TRIP_SUB1_EN)]
    return urlunsplit((parts.scheme, parts.netloc, parts.path, urlencode(kept), parts.fragment))


def aff_en(url):
    """영문 페이지 제휴 링크 자동 변환: klook/kkday → Travelpayouts, trip.com → Trip.com 파트너스, 그 외 공식 URL은 그대로."""
    if not url:
        return url
    host = (urlsplit(url).hostname or "").lower()
    if host.startswith("www."):
        host = host[4:]
    if host == "trip.com" or host.endswith(".trip.com"):
        return trip_aff_en(url)
    return tp_aff_en(url)


def final_url(e_or_ota, url=None, sub=None):
    """트립닷컴은 제휴 파라미터 부착, 클룩·KKday는 Travelpayouts 링크, 다른 OTA는 공식 URL 그대로."""
    if isinstance(e_or_ota, dict):
        e = e_or_ota
        ota = e["ota"]
        u = url or e.get("url") or OTAS[ota]["home"]
        if ota == "trip":
            return trip_aff(u, sub or e["id"])
        return tp_aff(u)
    ota = e_or_ota
    u = url
    if ota == "trip":
        return trip_aff(u, sub or ("home-" + ota))
    return tp_aff(u)


def discount_badge(e, extra_class=""):
    """카드 왼쪽 할인율 배지 HTML."""
    cls = "code-discount " + extra_class
    pct = e.get("pct")
    if e.get("region_rates") and not pct:
        sp = e["region_rates"].get("special") or {}
        pct = max(sp.values()) if sp else e["region_rates"].get("default")
    if pct:
        return f'<div class="{cls.strip()}"><span class="num">{pct}</span><span class="unit">%</span><span class="lbl">할인</span></div>'
    if e.get("fixed_krw"):
        return f'<div class="{cls.strip()} is-wide"><span class="num">{e["fixed_krw"]:,}</span><span class="unit">원</span><span class="lbl">할인</span></div>'
    if e.get("fixed_usd"):
        return f'<div class="{cls.strip()} is-wide"><span class="num">${e["fixed_usd"]}</span><span class="unit"></span><span class="lbl">할인</span></div>'
    if e.get("tiers"):
        top = max(t.get("fixed_krw", 0) for t in e["tiers"])
        return f'<div class="{cls.strip()} is-wide"><span class="num">{top:,}</span><span class="unit">원</span><span class="lbl">최대</span></div>'
    return f'<div class="{cls.strip()} is-wide"><span class="num">혜택</span><span class="unit"></span><span class="lbl">확인</span></div>'


def feed_badge(e):
    """홈 피드 왼쪽 배지 (초록/블루 교차)."""
    pct = e.get("pct")
    if e.get("region_rates") and not pct:
        sp = e["region_rates"].get("special") or {}
        pct = max(sp.values()) if sp else e["region_rates"].get("default")
    green = "is-green" if (e["ota"] in ("trip", "agoda", "booking") or not pct) else ""
    if pct:
        return f'<div class="feed-badge {green}"><span class="num">{pct}</span><span class="unit">%</span><span class="lbl">할인</span></div>'
    if e.get("fixed_krw"):
        return f'<div class="feed-badge is-wide {green}"><span class="num">{e["fixed_krw"]:,}</span><span class="unit">원</span><span class="lbl">할인</span></div>'
    if e.get("tiers"):
        top = max(t.get("fixed_krw", 0) for t in e["tiers"])
        return f'<div class="feed-badge is-wide {green}"><span class="num">{top:,}</span><span class="unit">원</span><span class="lbl">최대 할인</span></div>'
    return f'<div class="feed-badge {green}"><span class="num">혜택</span><span class="lbl">확인</span></div>'


def tags_html(e, show_ota=True, verify=True):
    out = []
    if show_ota:
        out.append(f'<span class="tag tag-ota">{esc(OTAS[e["ota"]]["name"])}</span>')
    cat = e.get("cat", "all")
    if cat and cat != "all":
        out.append(f'<span class="tag tag-cat">{esc(CAT_LABELS.get(cat, cat))}</span>')
    if e.get("company"):
        out.append(f'<span class="tag tag-card">{esc(e["company"])}</span>')
    if e.get("kind") in KIND_TAGS:
        label, cls = KIND_TAGS[e["kind"]]
        out.append(f'<span class="tag {cls}">{esc(label)}</span>')
    rl = region_label(e)
    if rl:
        out.append(f'<span class="tag tag-region">{esc(rl)}</span>')
    if e.get("badge"):
        out.append(f'<span class="tag tag-hot">{esc(e["badge"])}</span>')
    if is_urgent(e):
        out.append('<span class="tag tag-urgent">마감 임박</span>')
    if e.get("scheduled") and not e.get("badge"):
        out.append('<span class="tag tag-urgent">시작 예정</span>')
    if e.get("verify") == "indirect":
        out.append('<span class="tag tag-indirect">카드사 안내 인용 · 간접 확인</span>')
    if verify:
        out.append('<span class="badge-verified">게시처 확인됨</span>')
    return "".join(out)


def specs_html(e):
    items = []
    items.append(f'<li><b>결제 통화</b> {esc(currency_label(e.get("currency", "ANY")))}</li>')
    items.append(f'<li><b>최소 결제</b> {esc(fmt_min(e))}</li>')
    items.append(f'<li><b>최대 할인 한도</b> {esc(fmt_cap(e))}</li>')
    exp = expiry_kr(e)
    urgent_cls = ' class="is-urgent"' if is_urgent(e) else ""
    items.append(f'<li{urgent_cls}><b>만료</b> {esc(exp)}</li>')
    items.append('<li><b>확인 시각</b> 2026-12-18 KST</li>')
    return '<ul class="code-specs">' + "".join(items) + "</ul>"


def conditions_html(e):
    conds = e.get("conditions") or []
    if not conds:
        return ""
    return '<ul class="cond-list">' + "".join(f"<li>{esc(c)}</li>" for c in conds) + "</ul>"


def note_html(e):
    if not e.get("note"):
        return ""
    return f'<p class="code-note">ℹ {esc(e["note"])}</p>'


def action_buttons(e, compact=False):
    """코드 복사 버튼 / 쿠폰 받기 버튼 + 사용 링크."""
    out = []
    url = final_url(e)
    ota_name = OTAS[e["ota"]]["name"]
    if e.get("code"):
        out.append(
            f'<button type="button" class="code-chip" data-code="{esc(e["code"])}" aria-label="{esc(e["code"])} 복사">'
            f'<span>{esc(e["code"])}</span><span class="code-copy">복사</span><span class="code-done">복사됨</span></button>'
        )
    elif e.get("kind") == "coupon":
        out.append(f'<span class="tag tag-kind">앱에서 쿠폰 받기</span>')
    elif e.get("kind") in ("auto", "payback"):
        out.append(f'<span class="tag tag-kind">코드 입력 없이 자동 적용</span>')
    if not compact:
        out.append(f'<a class="btn btn-primary btn-sm" href="{esc(url)}" target="_blank" rel="sponsored nofollow noopener">{esc(ota_name)}에서 사용 →</a>')
    return "".join(out)


def code_card_html(e):
    return f'''<article class="code-card" data-cat="{esc(e.get("cat", "all"))}">
  {discount_badge(e)}
  <div class="code-body">
    <div class="tag-row">{tags_html(e)}</div>
    <h3 class="code-title">{esc(e["title"])}</h3>
    <p class="code-benefit">{esc(e["benefit"])}</p>
    <div class="code-action-row">{action_buttons(e)}</div>
    {specs_html(e)}
    {conditions_html(e)}
    {note_html(e)}
  </div>
</article>'''


def expired_card_html(x, ota=None):
    code_html = f'<span class="expired-code">{esc(x["code"])}</span>' if x.get("code") else '<span class="expired-code" style="text-decoration:none">코드 미표시</span>'
    note = f' · {esc(x["note"])}' if x.get("note") else ""
    xurl = x.get("url") or ""
    if ota == "trip" and xurl:
        xurl = trip_aff(xurl, "expired-" + re.sub(r"[^a-z0-9]+", "-", (x.get("code") or x.get("title", ""))[:20].lower()).strip("-"))
    xurl = tp_aff(xurl)
    link = f'<a class="expired-link" href="{esc(xurl)}" target="_blank" rel="nofollow noopener">공식 페이지 ↗</a>' if xurl else ""
    return f'''<article class="expired-card">
  <div class="expired-badge">EXPIRED</div>
  <div class="expired-body">
    <h4>{esc(x["title"])}</h4>
    <p>{esc(x.get("benefit", ""))}{note}</p>
    {code_html}
  </div>
  <div class="expired-right">
    <span class="status-off">사용 종료</span>
    <span class="status-off" style="background:#f4f6f9;color:#6f7f92">{esc(x["status"])}</span>
    {link}
  </div>
</article>'''


def comparison_html(ota):
    comp = D.COMPARISON.get(ota)
    if not comp:
        return ""
    head = "".join(f'<th scope="col">{c}</th>' for c in comp["cols"])
    rows = []
    for row in comp["rows"]:
        cells = "".join(
            (f'<th scope="row">{row[0]}</th>' if i == 0 else f"<td>{c}</td>") for i, c in enumerate(row)
        )
        rows.append(f"<tr>{cells}</tr>")
    return f'<div class="table-wrap"><table class="compare"><thead><tr>{head}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>'


# ----------------------------------------------------------------------------
# layout
# ----------------------------------------------------------------------------
LOGO_SVG = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="트래블코드 로고">
  <defs>
    <linearGradient id="tcg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#1f6feb"/><stop offset="1" stop-color="#0d9f6e"/>
    </linearGradient>
  </defs>
  <rect width="64" height="64" rx="16" fill="url(#tcg)"/>
  <path d="M15 22.5A4.5 4.5 0 0 1 19.5 18h25A4.5 4.5 0 0 1 49 22.5v5.4a4.1 4.1 0 0 0 0 8.2v5.4A4.5 4.5 0 0 1 44.5 46h-25A4.5 4.5 0 0 1 15 41.5v-5.4a4.1 4.1 0 0 0 0-8.2v-5.4Z" fill="#ffffff"/>
  <circle cx="24" cy="28.2" r="3.1" fill="none" stroke="#1f6feb" stroke-width="2.6"/>
  <circle cx="40" cy="35.8" r="3.1" fill="none" stroke="#0d9f6e" stroke-width="2.6"/>
  <path d="M38.6 25.2 25.4 38.8" stroke="url(#tcg)" stroke-width="3.2" stroke-linecap="round"/>
</svg>'''

NAV_ITEMS = [("home", "홈", "index.html", "home")] + [
    (k, OTAS[k]["name"], f"{k}/index.html", k) for k in OTA_ORDER
] + [("about", "서비스 소개", "about/index.html", "about")]


def header_html(prefix, active):
    links = []
    for key, label, path, nav_key in NAV_ITEMS:
        cls = ' class="is-active"' if nav_key == active else ""
        aria = ' aria-current="page"' if nav_key == active else ""
        links.append(f'<a{cls}{aria} href="{prefix}{path}">{esc(label)}</a>')
    lang = f'<nav class="lang-switch" aria-label="언어 선택"><span class="is-active" aria-current="true">KR</span><a href="{prefix}en/index.html" hreflang="en" lang="en">EN</a></nav>'
    return f'''<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="{prefix}index.html" aria-label="트래블코드 홈">
      <img src="{prefix}assets/logo.svg" alt="" width="30" height="30">
      <span class="brand-name">트래블<b>코드</b></span>
      <span class="brand-sub">TravelCode</span>
    </a>
    <nav class="main-nav" aria-label="주요 서비스">{''.join(links)}</nav>
    {lang}
    <span class="header-badge"><span class="pulse" aria-hidden="true"></span>매일 확인한 코드만</span>
  </div>
</header>'''


def footer_html(prefix):
    ota_links = "".join(
        f'<li><a href="{prefix}{k}/index.html">{esc(OTAS[k]["name"])} 할인코드</a></li>' for k in OTA_ORDER
    )
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <div class="footer-brand"><img src="{prefix}assets/logo.svg" alt="" width="24" height="24"> 트래블코드 <span style="font-weight:600;font-size:12px;color:#7c8b9c">TravelCode</span></div>
        <p class="footer-tagline">매일 직접 확인한 살아있는 여행 할인코드만. 만료·미확인 쿠폰은 내리고, 숨은 조건은 접지 않습니다.</p>
      </div>
      <div>
        <p class="footer-title">여행사별 할인코드</p>
        <ul class="footer-links">{ota_links}</ul>
      </div>
      <div>
        <p class="footer-title">서비스</p>
        <ul class="footer-links">
          <li><a href="{prefix}about/index.html">서비스 소개 · 검증 원칙</a></li>
          <li><a href="{prefix}index.html#calc">결제 금액별 할인 계산기</a></li>
          <li><a href="{prefix}index.html#feed">최근 확인된 코드</a></li>
          <li><a href="{prefix}index.html#principles">4가지 약속</a></li>
        </ul>
      </div>
    </div>
    <div class="disclosure">
      <strong>제휴 마케팅 고지</strong> — 트래블코드는 트립닷컴 파트너스와 Travelpayouts(클룩·KKday) 제휴 프로그램에 참여하고 있으며, 사이트 내 트립닷컴·클룩·KKday 링크에는 각 제휴 파라미터(트립닷컴 Allianceid·SID·trip_sub1, 클룩·KKday Travelpayouts 추적 파라미터)가 포함되어 있습니다. 이를 통해 예약이 완료되면 운영자가 일정 수수료를 받을 수 있으며, 이용자에게 추가 비용은 발생하지 않습니다. 아고다·부킹닷컴·익스피디아·호텔스닷컴·알리익스프레스 링크는 현재 공식 페이지·카드사 이벤트 페이지로 연결되며, 향후 제휴 승인 시 별도 고지 후 제휴 링크로 교체될 수 있습니다. 본 사이트는 각 서비스의 공식 페이지에서 공개 확인한 정보를 정리한 독립 정보 포털이며, 상표는 각 소유자의 자산입니다. 최종 할인 적용 여부와 조건은 예약·결제 화면과 공식 약관이 기준입니다.
      <div class="footer-copy">© 2026 트래블코드 (TravelCode) · 기준일 2026-12-18 KST · 모든 금액·기간은 확인 시점 기준이며 변경될 수 있습니다.</div>
    </div>
  </div>
</footer>'''


def html_page(title, description, canonical_path, body, prefix, active, jsonld=None, og_type="website", alternates=None):
    canonical = BASE_URL + canonical_path
    og_img = BASE_URL + "assets/og.png"
    ld = ""
    if jsonld:
        ld = '<script type="application/ld+json">' + json.dumps(jsonld, ensure_ascii=False) + "</script>"
    alt = ""
    if alternates:
        alt = "".join(f'<link rel="alternate" hreflang="{esc(k)}" href="{esc(v)}">\n' for k, v in alternates)
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{esc(canonical)}">
{alt}<meta name="theme-color" content="#1f6feb">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="트래블코드">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{esc(canonical)}">
<meta property="og:image" content="{esc(og_img)}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="ko_KR">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(description)}">
<meta name="twitter:image" content="{esc(og_img)}">
<link rel="icon" type="image/svg+xml" href="{prefix}favicon.svg">
<link rel="apple-touch-icon" href="{prefix}assets/apple-touch-icon.png">
<link rel="stylesheet" href="{prefix}assets/style.css?v={ASSET_VER}">
{ld}
{TP_SCRIPT}
</head>
<body>
<a class="skip-link" href="#main-content">본문 바로가기 ↓</a>
{header_html(prefix, active)}
<main id="main-content">
{body}
</main>
{footer_html(prefix)}
<script src="{prefix}assets/data.js?v={ASSET_VER}"></script>
<script src="{prefix}assets/app.js?v={ASSET_VER}"></script>
</body>
</html>'''


# ----------------------------------------------------------------------------
# calculator block
# ----------------------------------------------------------------------------
def calc_block(ota_key, prefix=""):
    ota = OTAS[ota_key] if ota_key else None
    dest_opts = "".join(f'<option value="{k}">{esc(v)}</option>' for k, v in D.DESTS)
    card_opts = '<option value="all">선택 안 함 — 모든 카드 혜택 포함</option>' + "".join(
        f'<option value="{esc(c)}">{esc(c)}</option>' for c in D.CARDS
    )
    def_cur = "USD" if ota_key == "aliexpress" else "KRW"
    def_amt = "100" if ota_key == "aliexpress" else "100000"
    def_ph = "결제 예정 금액 (예: 100)" if def_cur == "USD" else "결제 예정 금액 (예: 100000)"
    krw_cls = ' class="is-active"' if def_cur == "KRW" else ""
    usd_cls = ' class="is-active"' if def_cur == "USD" else ""
    krw_press = "true" if def_cur == "KRW" else "false"
    usd_press = "true" if def_cur == "USD" else "false"
    if ota_key == "aliexpress":
        quick_html = '<button type="button" data-amt="50">$50</button><button type="button" data-amt="100">$100</button><button type="button" data-amt="200">$200</button>'
    else:
        quick_html = '<button type="button" data-amt="50000">50,000원</button><button type="button" data-amt="100000">100,000원</button><button type="button" data-amt="200000">200,000원</button>'
    if ota_key:
        ota_field = f'<span class="calc-field">여행사 <strong style="font-weight:800;color:var(--ink)">{esc(ota["name"])}</strong></span>'
        ota_select = ""
    else:
        ota_select = '<label class="calc-field">여행사 <select id="calcOta" class="calc-dest" aria-label="여행사 선택"><option value="all">전체 여행사</option>' + "".join(
            f'<option value="{k}">{esc(OTAS[k]["name"])}</option>' for k in OTA_ORDER
        ) + "</select></label>"
        ota_field = ota_select
    note = ota["calc_note"] if ota else "여행사·통화·여행지를 고르면 해당 조건의 유효 코드와 카드 혜택을 STEP 1 + STEP 2 조합으로 비교해 최대 절약 금액을 계산합니다. 카드를 선택하면 보유 카드에 맞는 혜택만 반영합니다."
    title = f'{ota["name"]} 결제 금액별 최대 할인 계산기' if ota else "결제 금액별 최대 할인 계산기"
    return f'''<section class="calc-box" id="calc" data-ota="{ota_key or 'all'}" aria-labelledby="calc-title">
  <div class="calc-head">
    <span class="calc-kicker">계산기</span>
    <h2 class="calc-title" id="calc-title">{esc(title)}</h2>
    <p class="calc-sub">내 결제 예정 금액: <strong>STEP 1 할인코드</strong> + <strong>STEP 2 결제수단</strong> 조합까지 한 번에 비교합니다.</p>
  </div>
  <form class="calc-form" id="calcForm" onsubmit="return false;">
    <div class="calc-row">
      {ota_field}
      <div class="cur-toggle" role="group" aria-label="결제 통화 선택">
        <button type="button" data-cur="KRW"{krw_cls} aria-pressed="{krw_press}">₩ 원</button>
        <button type="button" data-cur="USD"{usd_cls} aria-pressed="{usd_press}">$ 달러</button>
      </div>
      <input class="calc-amount" id="calcAmount" type="text" inputmode="numeric" autocomplete="off" placeholder="{def_ph}" aria-label="결제 예정 금액" value="{def_amt}">
      <button type="button" class="calc-clear" id="calcClear">지우기</button>
    </div>
    <div class="calc-quick" role="group" aria-label="빠른 금액 선택">
      {quick_html}
    </div>
    <div class="calc-row-2">
      <label class="calc-field">여행지 <select id="calcDest" class="calc-dest">{dest_opts}</select></label>
      <label class="calc-field">내 카드 <select id="calcCard" class="calc-card">{card_opts}</select></label>
    </div>
  </form>
  <div id="calcResult" class="calc-result" aria-live="polite"></div>
  <p class="calc-disclaimer">{esc(note)} 환율 환산은 참고용(USD 1 ≈ {D.RATE_KRW_PER_USD:,}원)이며, 계산 결과는 공개된 할인율·한도 기준 최대 예상 절약액입니다. 실제 적용 여부와 최종 금액은 예약·결제 화면에서 확인하세요. 선착순 쿠폰·앱 전용 쿠폰·카드사 전용 페이지 경유 조건은 별도로 충족해야 합니다.</p>
</section>'''


# ----------------------------------------------------------------------------
# data.js
# ----------------------------------------------------------------------------
def calc_entry(e):
    return {
        "id": e["id"], "ota": e["ota"], "title": e["title"], "code": e.get("code"),
        "kind": e.get("kind", "code"), "company": e.get("company"), "cat": e.get("cat", "all"),
        "benefit": e.get("benefit", ""), "pct": e.get("pct"),
        "cap_krw": e.get("cap_krw"), "cap_usd": e.get("cap_usd"),
        "fixed_krw": e.get("fixed_krw"), "fixed_usd": e.get("fixed_usd"),
        "min_krw": e.get("min_krw"), "min_usd": e.get("min_usd"),
        "currency": e.get("currency", "ANY"), "regions": e.get("regions"),
        "region_rates": e.get("region_rates"), "tiers": e.get("tiers"),
        "expiry": e.get("expiry"), "expiry_text": e.get("expiry_text"),
        "url": final_url(e), "calc": bool(e.get("calc")),
        "type": "card" if e.get("company") else "coupon",
        "stackable": e["ota"] in ("klook", "kkday"),
        "conditions": e.get("conditions") or [],
        "verify": e.get("verify", "official"),
    }


def build_data_js():
    entries = [calc_entry(e) for e in D.ENTRIES if e.get("calc")]
    for e in entries:
        # 중복 불가가 명시된 곳: 트립닷컴(모든 코드 중복 불가)·아고다/부킹(단일 카드 혜택)
        if e["ota"] in ("trip", "agoda", "booking"):
            e["stackable"] = False
    payload = {
        "updated": D.UPDATED,
        "rateKrwPerUsd": D.RATE_KRW_PER_USD,
        "otas": {k: {"name": v["name"], "path": v["path"], "color": v["brand_color"]} for k, v in OTAS.items()},
        "filterCards": D.CARDS,
        "destinations": D.DESTS,
        "affiliate": {
            "trip": {"allianceId": D.TRIP_ALLIANCE_ID, "sid": D.TRIP_SID, "sub1Prefix": D.TRIP_SUB1_PREFIX,
                     "note": "트립닷컴 파트너스 제휴 파라미터. 페이지의 정적 링크에도 동일 값이 박혀 있음"},
            "klook": {"network": "Travelpayouts", "campaignId": "137", "p": "4110", "marker": TP_MARKER, "trs": TP_TRS, "subId": "travelcode-klook", "officialBase": "https://www.klook.com/ko/", "note": "Travelpayouts tp.media/r 리다이렉트 규칙으로 모든 klook.com 목적지 URL을 제휴 링크로 변환"},
            "kkday": {"network": "Travelpayouts", "campaignId": "633", "p": "9074", "marker": TP_MARKER, "trs": TP_TRS, "subId": "travelcode-kkday", "officialBase": "https://www.kkday.com/ko/", "note": "Travelpayouts tp.media/r 리다이렉트 규칙으로 모든 kkday.com 목적지 URL을 제휴 링크로 변환"},
            "agoda": {"partnerId": None, "officialBase": "https://www.agoda.com/ko-kr/", "note": "카드사 전용 페이지 URL 구조 유지"},
            "booking": {"partnerId": None, "officialBase": "https://www.booking.com/", "note": "제휴 승인 후 link 교체"},
        },
        "entries": entries,
    }
    return "/* 자동 생성 파일 — tools/build.py 가 data.py에서 생성합니다. 직접 수정하지 마세요. */\nwindow.TC_DATA = " + json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + ";\n"


# ----------------------------------------------------------------------------
# pages
# ----------------------------------------------------------------------------
H1_HTML = {
    "trip": '12월 <span class="hl">트립닷컴 할인코드</span>· 프로모션 총정리',
    "klook": '12월 <span class="hl">클룩 할인코드</span>· 쿠폰코드 총정리',
    "kkday": '12월 <span class="hl">KKday 할인코드</span>· 쿠폰팩 총정리',
    "agoda": '12월 <span class="hl">아고다 카드사 제휴 할인</span> 총정리',
    "booking": '12월 <span class="hl">부킹닷컴 카드 제휴 혜택</span> 총정리',
    "expedia": '12월 <span class="hl">익스피디아 할인코드</span>· 카드 제휴 총정리',
    "hotels": '12월 <span class="hl">호텔스닷컴 할인코드</span>· 카드 제휴 총정리',
    "aliexpress": '12월 <span class="hl">알리익스프레스 할인코드</span>· 카드 즉시할인 총정리',
}


def ota_counts(ota_key):
    valid = [e for e in D.ENTRIES if e["ota"] == ota_key]
    codes = [e for e in valid if e.get("code")]
    return len(valid), len(codes), len(valid) - len(codes)


def upcoming_for(ota_key):
    return [u for u in D.UPCOMING if u.get("ota") == ota_key]


def feed_entries():
    feats = [e for e in D.ENTRIES if e.get("featured")]
    feats.sort(key=lambda x: (x.get("featured_rank", 99)))
    return feats[:12]


def feed_card_html(e):
    url = final_url(e)
    ota = OTAS[e["ota"]]
    action = ""
    if e.get("code"):
        action = (
            f'<button type="button" class="code-chip" data-code="{esc(e["code"])}" aria-label="{esc(e["code"])} 복사">'
            f'<span>{esc(e["code"])}</span><span class="code-copy">복사</span><span class="code-done">복사됨</span></button>'
        )
    elif e.get("kind") == "coupon":
        action = '<span class="tag tag-kind">앱에서 쿠폰 받기</span>'
    else:
        action = '<span class="tag tag-kind">코드 없이 자동 적용</span>'
    cond_bits = " · ".join((e.get("conditions") or [])[:1])
    ago = ago_label(ota["verified_dt"])
    return f'''<article class="feed-card">
  {feed_badge(e)}
  <div class="feed-body">
    <div class="feed-top">{tags_html(e)}</div>
    <h3 class="feed-title">{esc(e["title"])}</h3>
    <p class="feed-benefit">{esc(e["benefit"])}</p>
    <div class="feed-actions">
      {action}
      <a class="btn btn-primary btn-sm" href="{esc(url)}" target="_blank" rel="sponsored nofollow noopener">{esc(ota["name"])}에서 사용 →</a>
      <a class="section-link" href="{e["ota"]}/index.html">전체 보기 →</a>
    </div>
    <p class="feed-meta"><span class="ok">✓ {esc(ago)} 확인</span><span>·</span><span>{esc(expiry_kr(e))}</span>{('<span>·</span><span>' + esc(cond_bits) + '</span>') if cond_bits else ''}</p>
  </div>
</article>'''


def home_page():
    cards = []
    for k in OTA_ORDER:
        o = OTAS[k]
        total, codes, others = ota_counts(k)
        ago = ago_label(o["verified_dt"])
        count_txt = f"코드 {codes}개" if codes else f"혜택 {total}개"
        sub_count = f"+ 쿠폰·자동할인 {others}개" if codes and others else ""
        up = upcoming_for(k)
        if up:
            sub_count = (sub_count + " · " if sub_count else "") + f"12/21 예정 {len(up)}개"
        cards.append(f'''<a class="ota-card" href="{k}/index.html">
  <div class="ota-card-top">
    <span class="ota-name"><span class="ota-mark" style="background:{o["brand_color"]}" aria-hidden="true">{esc(o["initial"])}</span>{esc(o["name"])}<span style="font-weight:600;font-size:12px;color:#8a99ab">{esc(o["en"])}</span></span>
    <span class="ota-count">{count_txt}</span>
  </div>
  <p class="ota-label">최대 할인</p>
  <p class="ota-max">{esc(o["max_discount"])}</p>
  <p class="ota-sub">{esc(o["max_discount_note"])}{(" · " + sub_count) if sub_count else ""}</p>
  <div class="ota-card-foot"><span class="ota-time"><span class="pulse" aria-hidden="true"></span>{esc(ago)} 확인</span><span class="ota-go">코드 보기 →</span></div>
</a>''')
    cards.append('''<a class="ota-card" href="about/index.html" style="background:linear-gradient(135deg,#f2fbf7,#f1f6ff)">
  <div class="ota-card-top"><span class="ota-name">검증 원칙</span><span class="ota-count">About</span></div>
  <p class="ota-label">트래블코드는 이렇게 만듭니다</p>
  <p class="ota-max" style="font-size:26px;line-height:1.3">공식 원문만,<br>조건은 접지 않습니다</p>
  <p class="ota-sub">4단계 검증 프로세스와 3대 운영 원칙</p>
  <div class="ota-card-foot"><span class="ota-time"><span class="pulse" aria-hidden="true"></span>매일 재확인</span><span class="ota-go">소개 보기 →</span></div>
</a>''')

    feed = "".join(feed_card_html(e) for e in feed_entries())

    body = f'''
<section class="home-banner" aria-labelledby="home-banner-title">
  <div class="wrap">
    <h1 class="home-banner-title" id="home-banner-title">매일 확인하는 살아있는 여행 할인코드</h1>
    <p class="home-banner-sub">오늘({D.UPDATED}) 공식 페이지에서 직접 검증한 사용 가능한 코드만 매일 업데이트합니다.</p>
  </div>
</section>

<section class="ota-grid-section" aria-label="여행사별 할인코드">
  <div class="wrap">
    <div class="ota-grid">{''.join(cards)}</div>
  </div>
</section>

<section class="section" id="calc">
  <div class="wrap">
    {calc_block(None)}
  </div>
</section>

<section class="section" id="feed">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="section-kicker">RECENTLY VERIFIED</p>
        <h2 class="section-title">가장 최근에 확인한 코드</h2>
        <p class="section-desc">확인 시각 최신순 · 공식 페이지에서 직접 확인한 주요 코드입니다.</p>
      </div>
    </div>
    <div class="feed-list">{feed}</div>
  </div>
</section>

<section class="section" id="principles">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="section-kicker">OUR PROMISE</p>
        <h2 class="section-title">트래블코드가 약속하는 4가지</h2>
        <p class="section-desc">신뢰는 약속보다, 하지 않는 것으로 증명합니다.</p>
      </div>
      <a class="section-link" href="about/index.html">서비스 소개 →</a>
    </div>
    <div class="principles">
      <div class="p-card"><span class="p-num">01</span><h3>만료 쿠폰 제로</h3><p>종료·소진·대상 아님은 오늘 내립니다. 유효기간이 지나거나 공식 페이지에서 종료가 확인되면 즉시 '사용 가능' 목록에서 빼고 EXPIRED로 옮깁니다.</p></div>
      <div class="p-card"><span class="p-num">02</span><h3>조건 100% 공개</h3><p>결제 통화, 최소 결제 금액, 최대 할인 한도, 앱/웹 전용, 카드사 조건, 중복 가능 여부, 제외 조건을 한 화면에 전부 적습니다. 숨는 건 없습니다.</p></div>
      <div class="p-card"><span class="p-num">03</span><h3>공식 원문 검증</h3><p>플랫폼 공식 프로모션 페이지·쿠폰센터·카드사 이벤트 페이지를 원문으로 확인한 뒤 출처 링크와 확인 시각을 함께 표기합니다. 외부 블로그는 단서로만 씁니다.</p></div>
      <div class="p-card"><span class="p-num">04</span><h3>숨은 상태까지 솔직하게</h3><p>공식 페이지에서 끝까지 확인되지 않은 코드는 '공식 확인 불가'로 분리하고 복사 버튼을 없앱니다. 적용이 안 됐다는 제보가 오면 공식 페이지에서 다시 확인해 고칩니다.</p></div>
    </div>
  </div>
</section>
'''
    jsonld = {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": "트래블코드",
        "alternateName": "TravelCode",
        "url": BASE_URL,
        "description": "트립닷컴·클룩·KKday·아고다·부킹닷컴 공식 페이지에서 직접 확인한 여행 할인코드·쿠폰 포털",
        "inLanguage": "ko-KR",
    }
    return html_page(
        "트래블코드 | 매일 검증된 여행 할인코드·쿠폰 포털",
        "트립닷컴·클룩·KKday·아고다·부킹닷컴·익스피디아·호텔스닷컴·알리익스프레스의 공식 페이지에서 2026년 12월 18일 직접 확인한 여행 할인코드와 쿠폰. 만료·낚시 쿠폰은 빼고, 통화·최소금액·한도 같은 숨은 조건까지 100% 공개했습니다. 결제 금액별 최대 할인 자동 계산기 포함.",
        "", body, "", "home", jsonld,
        alternates=[("ko", BASE_URL), ("en", EN_URL), ("x-default", BASE_URL)],
    )


OTA_GROUPS = {
    "trip": [
        ("bank", "코드 입력형 · 카드사별 할인코드", "카드사 전용 페이지를 경유해 결제 통화를 맞춘 뒤 코드를 입력합니다."),
        ("general", "코드 입력형 · 공통·신규회원·공항픽업·렌터카", "카드사와 무관하게 쓸 수 있는 코드와 파트너 페이지 코드입니다."),
        ("coupon", "쿠폰 받기형 · 반값·트립타임·신규회원", "고정 코드 없이 트립닷컴 앱에서 쿠폰을 받아 계정에 담는 방식입니다."),
        ("region", "쿠폰 받기형 · 지역별 프로모션", "일본·태국·베트남·인도네시아·중국·호주·마카오 등 지역 한정 쿠폰입니다."),
    ],
    "klook": [
        ("common", "전 지역 공통 할인코드", "지역과 무관하게 쓸 수 있는 클룩 쿠폰센터 공통 코드입니다."),
        ("japan", "일본 전용 할인코드", "클룩 쿠폰센터 일본 탭(?coureg=1012)에서 확인한 코드입니다."),
        ("china", "중국 본토 전용 할인코드", "클룩 쿠폰센터 중국 본토 탭(?coureg=1020)에서 확인한 코드입니다."),
        ("korea", "대한민국 전용 할인코드", "클룩 쿠폰센터 대한민국 탭(?coureg=1010)에서 확인한 코드입니다."),
        ("taiwan", "대만 전용 할인코드", "클룩 쿠폰센터 대만 탭(?coureg=1014)에서 확인한 코드입니다."),
        ("singapore", "싱가포르 전용 할인코드", "클룩 쿠폰센터 싱가포르 탭(?coureg=1015)에서 확인한 코드입니다."),
        ("malaysia", "말레이시아 전용 할인코드", "클룩 쿠폰센터 말레이시아 탭(?coureg=1019)에서 확인한 코드입니다."),
        ("card", "결제수단(카드사) 쿠폰코드", "대부분 USD 결제 전용이며 '나중에 결제' 예약은 불가합니다. 다른 쿠폰코드와 함께 쓸 수 있지만 타 결제 쿠폰과는 중복 불가입니다."),
        ("card_official", "카드사 공식 페이지 확인 추가 혜택 · 쿠폰 다운로드형", "클룩 쿠폰센터 목록에는 없고 카드사 공식 이벤트 페이지에서 확인된 혜택입니다(공식 페이지에 개별 코드 문자열 미표시 — 쿠폰 다운로드 방식)."),
    ],
    "kkday": [
        ("newbie", "신규 회원 · 앱 전용", "KKday 공식 쿠폰팩과 공식 블로그에서 확인한 신규 회원 앱 전용 코드입니다."),
        ("gift", "연말선물 · 도메스틱 할인코드", "공식 쿠폰팩 페이지에 노출된 연말선물·국내 여행 코드입니다."),
        ("blog", "이달의 여행지 · 인기 상품 할인코드 (공식 블로그)", "KKday Korea 공식 블로그 「[공식] 12월 할인코드 총정리」(2026-12-01) 기준입니다."),
        ("card", "카드사 · 간편결제 제휴", "코드 입력이 아닌 결제수단 선택·사전 등록 방식의 혜택입니다."),
    ],
    "agoda": [
        ("card", "카드사 제휴 자동 할인 — 코드 입력 없음", "카드사 전용 아고다 페이지 → USD 결제 → '프로모션 상품' 객실 선결제 시 카드 번호 입력만으로 즉시 할인됩니다."),
    ],
    "booking": [
        ("card", "공식 확인 카드 제휴 — 2026-12-18 기준 1건", "부킹닷컴은 할인코드 입력 방식이 아닌 전용 페이지 경유 + 월렛포인트 페이백 방식입니다."),
    ],
    "expedia": [
        ("card", "카드·브랜드 제휴 할인코드 — 공식 확인", "카드사·브랜드사 공식 이벤트 페이지에서 교차 확인한 코드입니다. 모두 전용 링크 경유 + '지금 결제' 호텔 단독 예약이 조건입니다."),
    ],
    "hotels": [
        ("card", "카드사 제휴 즉시할인 코드 — 공식 확인", "카드사 공식 이벤트 페이지에서 확인한 코드입니다. 모두 '지금 결제' 선결제 · 호텔 단독 예약이 조건이고, 앱 예약이 불가한 코드가 많습니다."),
    ],
    "aliexpress": [
        ("card", "지금 바로 사용 가능한 카드 즉시할인", "2026-12-19 00시 기준 바로 적용할 수 있는 혜택입니다. 해외 배송 상품 + USD 결제 + 대상 카드 직접 결제 조건입니다."),
    ],
}

# FAQ: 기본 OTA별 질문 + 새로 도착한 공통 FAQ(클룩·KKday·아고다·부킹닷컴 3문항씩) 반영
EXTRA_FAQS = {
    "klook": [
        ("쿠폰마다 요구하는 결제 통화와 최소 결제 금액이 다른데, 어떻게 맞추나요?",
         "클룩은 사이트·앱 설정에서 표시·결제 통화(KRW·USD 등)를 바꿀 수 있고, 쿠폰 약관에는 적용 가능한 결제 통화가 정해져 있는 경우가 많습니다. 쿠폰 상세에서 <strong>결제 통화</strong>와 <strong>최소 결제 금액</strong>을 먼저 확인한 뒤 결제 화면의 통화를 그 통화로 맞추세요. 통화를 바꾸면 상품 가격과 적용 가능한 쿠폰이 달라지고, 카드사 환율·해외이용수수료에 따라 최종 원화 청구액이 달라질 수 있습니다."),
        ("쿠폰 코드 입력, 프로모션 링크, 앱 전용은 어떻게 다른가요?",
         "① <strong>코드 입력형</strong>은 결제 단계의 쿠폰/프로모션 코드 칸에 코드를 직접 입력합니다. ② <strong>받기·링크형</strong>은 프로모션 페이지의 '쿠폰 받기'로 계정에 담거나 전용 링크를 거쳐야 자동 적용됩니다. ③ <strong>앱 전용</strong>은 클룩 앱 로그인 후 예약할 때만 적용되며 웹에서는 코드를 입력해도 적용되지 않습니다."),
        ("할인받아 결제한 예약을 취소·환불하면 사용한 쿠폰이 다시 돌아오나요?",
         "일반적으로 환불은 쿠폰 할인을 제외한 실제 결제 금액 기준으로 처리되며, 사용한 쿠폰은 취소·환불 시 자동으로 복원되지 않습니다. 유효기간이 남아 있어도 재사용·재발급 여부는 쿠폰 약관이나 고객센터 안내에 따라 다르므로, 취소 전에 쿠폰 약관과 상품의 취소·환불 규정을 함께 확인하세요."),
    ],
    "kkday": [
        ("KKday 쿠폰 코드와 프로모션 링크는 어떻게 다른가요? 앱 전용 조건도 있나요?",
         "KKday도 ① 결제 단계에서 코드를 입력하는 <strong>쿠폰 코드형</strong>, ② 프로모션 페이지·전용 링크를 거쳐야 할인이 붙는 <strong>링크형</strong>, ③ 앱에서만 쓸 수 있는 <strong>앱 전용 쿠폰</strong>이 있습니다. 링크형은 그 링크를 통해 같은 상품·조건으로 예약해야 적용되며, 앱 전용 쿠폰은 웹에서 코드를 입력해도 적용되지 않습니다. 쿠폰 코드는 대소문자를 구분하는 경우가 있어 복사·붙여넣기 후 앞뒤 공백이 없는지 확인하세요."),
        ("결제 통화와 최소 결제 금액 조건은 어떻게 확인하나요?",
         "KKday는 사이트 상단 통화 설정에 따라 상품 가격과 적용 가능한 쿠폰이 달라집니다. 쿠폰 상세에서 <strong>지정 통화</strong>와 <strong>최소 결제 금액</strong>을 확인하고 사이트 통화를 맞춘 뒤 결제하세요. 최소 결제 금액이 할인 전 기준인지 할인 후 기준인지 약관에 따로 표기될 수 있으므로 결제 단계의 '최종 결제 금액'과 함께 확인하는 것이 안전합니다."),
        ("쿠폰으로 할인받은 상품을 취소·환불하면 할인과 쿠폰은 어떻게 되나요?",
         "환불은 쿠폰 할인을 제외한 실제 결제 금액을 기준으로 진행되며, 사용한 쿠폰은 보통 취소·환불 시 복원되지 않습니다(재발급·복원 여부는 쿠폰 약관과 고객센터 확인). 상품에 취소 수수료 규정이 있으면 쿠폰 할인 여부와 관계없이 상품 페이지의 취소 정책이 적용되므로, 취소 전에 상품 취소 규정과 쿠폰 약관을 모두 확인하세요."),
    ],
    "agoda": [
        ("아고다는 쿠폰 코드 입력보다 프로모션 링크·자동 적용이 많은데, 할인은 어떻게 확인하나요?",
         "아고다는 ① 프로모션 페이지·전용 링크로 접속해 검색·예약하면 요금에 자동 반영되는 <strong>링크형 프로모션</strong>, ② 로그인 계정·앱의 <strong>멤버 할인</strong>이 중심이고 일부 캠페인만 프로모션 코드 입력을 지원합니다. 링크형은 반드시 그 링크를 통해 같은 날짜·객실로 검색해 예약해야 하며, 결제 화면의 '할인 내역'에 프로모션이 반영됐는지 확인하는 것이 가장 확실합니다."),
        ("원화(KRW)로 표시된 요금을 봤는데 실제 청구 금액이 달라요. 최소 결제 금액 조건도 있나요?",
         "표시 통화는 계정·사이트 설정에 따라 환산된 값이며, 예약 방식에 따라 실제 청구 통화가 달라질 수 있습니다. '지금 결제(선결제)'는 화면에 표시된 통화로 결제가 진행되는 반면, '숙소에서 결제(현장 결제)'는 호텔이 현지 통화로 청구할 수 있어 카드사 환율·해외이용수수료에 따라 최종 원화 금액이 달라질 수 있습니다. 프로모션에는 최소 결제 금액·최소 숙박 조건이 붙을 수 있으니 프로모션 상세 조건과 결제 화면의 최종 금액을 함께 확인하세요."),
        ("프로모션으로 할인받아 예약한 숙소를 무료 취소하면 할인도 유지되나요?",
         "무료 취소 기간 안에 취소하면 결제한 금액은 결제 수단·정책에 따라 환불되지만, 그 예약에 적용된 프로모션·쿠폰 할인은 해당 예약에만 붙은 조건이라 새 예약에 자동 승계되지 않습니다. 다시 예약할 때는 그 시점에 프로모션이 진행 중이고 해당 객실·요금제에 적용 가능해야 같은 할인을 받을 수 있습니다. 취소 정책은 객실·요금제마다 다르므로 예약 전에 '무료 취소 기한'과 '프로모션 약관'을 함께 확인하세요."),
    ],
    "booking": [
        ("부킹닷컴은 쿠폰 코드 입력 칸이 잘 안 보이는데, 어떻게 할인받나요?",
         "부킹닷컴은 대부분 코드 입력이 아니라 ① 전용 프로모션 링크로 접속해 예약하면 요금에 자동 반영되는 <strong>링크형 프로모션</strong>, ② 로그인 계정의 <strong>Genius 등급·멤버 할인</strong>, ③ 앱에서 제공하는 모바일·앱 전용 특가로 할인을 제공하며, 일부 캠페인만 프로모션 코드 입력을 지원합니다. 링크형은 그 링크로 접속해 같은 숙소·날짜·객실을 예약해야 하며, 최종 화면의 '할인 내역'에 프로모션이 반영됐는지 확인하는 것이 가장 확실합니다."),
        ("원화(KRW)로 봤는데 숙소에서 결제하니 금액이 달라요. 최소 결제 금액 조건도 있나요?",
         "부킹닷컴의 표시 통화는 조회 시점 환율로 환산된 값이라, '숙소에서 결제'를 선택하면 숙소가 현지 통화로 청구하며 카드사 환율·해외이용수수료에 따라 최종 원화 청구액이 달라질 수 있습니다. '선결제' 상품은 표시된 통화·금액으로 결제가 처리되는지 결제 화면에서 확인하세요. 프로모션·특가에는 최소 결제 금액이나 최소 숙박 기간 조건이 붙을 수 있습니다."),
        ("프로모션·Genius 할인으로 예약한 뒤 무료 취소하고 다시 예약하면 할인이 그대로 유지되나요?",
         "무료 취소 기한 안에 취소하면 환불 규정에 따라 금액이 돌아오지만, 그 예약에 적용된 프로모션 할인은 새 예약에 자동으로 이어지지 않습니다. 다시 예약할 때 해당 프로모션이 진행 중이고 같은 객실에 적용 가능해야 동일한 혜택을 받을 수 있으며, Genius 할인도 재예약 시점의 계정 등급·조건으로 다시 계산됩니다."),
    ],
}


def ota_page(ota_key):
    o = OTAS[ota_key]
    valid = [e for e in D.ENTRIES if e["ota"] == ota_key]
    total = len(valid)
    ago = ago_label(o["verified_dt"])
    cats_present = []
    for e in valid:
        c = e.get("cat", "all")
        if c != "all" and c not in cats_present:
            cats_present.append(c)
    cat_order = ["hotel", "flight", "activity", "transport", "car", "airport", "insurance", "package"]
    cats_present.sort(key=lambda c: cat_order.index(c) if c in cat_order else 99)

    # group sections
    groups_html = ""
    group_counts = []
    for gkey, gtitle, gdesc in OTA_GROUPS[ota_key]:
        items = [e for e in valid if e.get("group") == gkey]
        if not items:
            continue
        group_counts.append((gkey, gtitle, len(items)))
        cards = "".join(code_card_html(e) for e in items)
        groups_html += f'''<section class="code-group" id="group-{gkey}">
  <h2 class="group-title">{esc(gtitle)} <span class="g-count">{len(items)}개</span></h2>
  <p class="group-desc">{gdesc}</p>
  <div class="code-list">{cards}</div>
</section>
'''

    upcoming = upcoming_for(ota_key)
    upcoming_html = ""
    if upcoming:
        up_cards = "".join(code_card_html(u) for u in upcoming)
        upcoming_html = f'''<section class="code-group" id="upcoming">
  <h2 class="group-title">곧 시작하는 프로모션 <span class="g-count">{len(upcoming)}개</span></h2>
  <p class="group-desc">공식 공지에서 확인된 <strong>12/21 00:00 시작 예정</strong> 프로모션입니다. 시작 전에는 코드가 적용되지 않으니, 시작 시각 이후에 사용하세요.</p>
  <div class="code-list">{up_cards}</div>
</section>
'''

    expired = D.EXPIRED_BY_OTA[ota_key]
    expired_html = "".join(expired_card_html(x, ota_key) for x in expired)

    guide = D.GUIDES[ota_key]
    steps_html = ""
    for stitle, sits in guide["steps"]:
        lis = "".join(f"<li>{s}</li>" for s in sits)
        steps_html += f'<div class="guide-card"><h3>{esc(stitle)}</h3><ol>{lis}</ol></div>'
    checks_html = "".join(
        f'<div class="guide-check"><strong>{esc(t)}</strong><span>{esc(d)}</span></div>' for t, d in guide["checks"]
    )

    faqs = list(D.FAQS[ota_key]) + list(EXTRA_FAQS.get(ota_key, []))
    faq_html = "".join(
        f'<details class="faq-item"><summary>{q}</summary><div class="faq-answer"><p>{a}</p></div></details>' for q, a in faqs
    )

    # quick menu & aside
    quick_links = [
        ("#codes", "진행 중인 할인코드·쿠폰", f"{total}개"),
        ("#calc", "결제 금액별 할인 계산기", ""),
    ]
    if upcoming:
        quick_links.append(("#upcoming", "곧 시작 예정 (12/21)", f"{len(upcoming)}개"))
    quick_links += [
        ("#expired", "EXPIRED · 지난 혜택", f"{len(expired)}개"),
        ("#compare", "카드사별 최고 할인율 비교", ""),
        ("#guide", "사용 안내 (GUIDE)", ""),
        ("#faq", "자주 묻는 질문", f"{len(faqs)}개"),
    ]
    quick_html = "".join(
        f'<li><a href="{href}"><span>{esc(label)}</span><span class="cnt">{esc(cnt)}</span></a></li>' for href, label, cnt in quick_links
    )
    other_otas = "".join(
        f'<a class="aside-ota{" is-current" if k == ota_key else ""}" href="../{k}/index.html"><span>{esc(OTAS[k]["name"])} 할인코드</span><span>{ota_counts(k)[0]}개</span></a>'
        for k in OTA_ORDER if k != ota_key
    )

    # CTA row
    ctas = []
    for key in ("cta_hotel", "cta_flight", "cta_deals"):
        val = o.get(key)
        if not val:
            continue
        label, url = val
        u = final_url(ota_key, url, "cta-" + key)
        cls = "btn btn-primary btn-sm" if key == "cta_hotel" else "btn btn-sm"
        ctas.append(f'<a class="{cls}" href="{esc(u)}" target="_blank" rel="sponsored nofollow noopener">{esc(label)}</a>')
    cta_row = f'<div class="ota-cta-row">{"".join(ctas)}</div>'

    filter_html = '<nav class="filter-bar" aria-label="쿠폰 카테고리 필터"><span class="filter-label">카테고리</span>' \
        + f'<button type="button" class="filter-chip is-active" data-filter="all" aria-pressed="true">전체 {total}</button>' \
        + "".join(
            f'<button type="button" class="filter-chip" data-filter="{c}" aria-pressed="false">{esc(CAT_LABELS.get(c, c))} {len([e for e in valid if e.get("cat") == c])}</button>'
            for c in cats_present
        ) + "</nav>"

    body = f'''
<div class="wrap">
  <nav class="breadcrumb" aria-label="현재 위치"><a href="../index.html">홈</a><span class="sep">›</span><span>{esc(o["name"])}</span></nav>
  <header class="page-head">
    <div class="page-head-row">
      <div>
        <h1>{H1_HTML[ota_key]}</h1>
        <p class="lead">{esc(o["description"])}</p>
      </div>
      <div class="page-head-actions">
        <button type="button" class="btn btn-sm" id="shareBtn">🔗 <span class="share-label">공유하기</span></button>
      </div>
    </div>
    <div class="summary-bar" role="group" aria-label="쿠폰 현황 요약">
      <div class="summary-box"><p class="summary-label">사용 가능</p><p class="summary-value">{total}개</p><div class="summary-note">공식 페이지 확인 코드·쿠폰{(" · 12/21 예정 " + str(len(upcoming)) + "개") if upcoming else ""}</div></div>
      <div class="summary-box is-accent"><p class="summary-label">최대 할인</p><p class="summary-value">{esc(o["max_discount"])}</p><div class="summary-note">{esc(o["max_discount_note"])}</div></div>
      <div class="summary-box"><p class="summary-label">마지막 확인</p><p class="summary-value"><span class="inline-dot" aria-hidden="true"></span>{esc(ago)}</p><div class="summary-note">2026-12-18 KST · 공식 페이지 직접 확인</div></div>
    </div>
    <div class="callout warn"><span class="callout-title">결제 전 꼭 확인하세요</span><p>{o["currency_callout"]}</p></div>
    {cta_row}
  </header>

  <div class="detail-layout">
    <div class="detail-main">
      {calc_block(ota_key)}
      <section id="codes" class="section" style="padding-top:28px">
        <div class="section-head">
          <div>
            <p class="section-kicker">ACTIVE CODES</p>
            <h2 class="section-title">진행 중인 {esc(o["name"])} 할인코드 및 쿠폰</h2>
            <p class="section-desc">2026-12-18 KST 공식 페이지에서 직접 확인 · 모든 카드에 통화·최소 결제·한도·만료·확인 시각을 표시합니다.</p>
          </div>
        </div>
        {filter_html}
        {groups_html}
        {upcoming_html}
      </section>

      <section id="expired" class="expired-sec" aria-labelledby="expired-title">
        <div class="section-head">
          <div>
            <p class="section-kicker">EXPIRED</p>
            <h2 class="section-title" id="expired-title">EXPIRED · 지난 혜택 <span style="font-size:15px;color:var(--muted);font-weight:700">(종료·소진·공식 확인 불가 {len(expired)}개)</span></h2>
            <p class="section-desc">만료·소진되었거나 공식 페이지에서 확인되지 않는 코드입니다. 복사 버튼을 제거하고 '사용 종료'로 표시했습니다.</p>
          </div>
        </div>
        <div class="code-list" style="gap:8px">{expired_html}</div>
      </section>

      <section id="compare" class="section" style="padding-top:34px">
        <div class="section-head">
          <div>
            <p class="section-kicker">COMPARE</p>
            <h2 class="section-title">카드사별 최고 할인율 비교</h2>
            <p class="section-desc">2026-12-18 공식 페이지 확인 기준 · 세부 조건은 위 코드 카드에서 확인하세요.</p>
          </div>
        </div>
        {comparison_html(ota_key)}
      </section>

      <section id="guide" class="section" style="padding-top:34px">
        <div class="section-head">
          <div>
            <p class="section-kicker">GUIDE</p>
            <h2 class="section-title">{esc(o["name"])} 할인코드 이용 안내</h2>
          </div>
        </div>
        <div class="guide-grid">{steps_html}</div>
        <div class="guide-checks">{checks_html}</div>
      </section>

      <section id="faq" class="section" style="padding-top:34px">
        <div class="section-head">
          <div>
            <p class="section-kicker">FAQ</p>
            <h2 class="section-title">자주 묻는 질문</h2>
          </div>
        </div>
        <div class="faq-list">{faq_html}</div>
      </section>
    </div>

    <aside class="detail-aside" aria-label="페이지 보조 메뉴">
      <div class="aside-card">
        <p class="aside-title">Quick Menu</p>
        <ul class="aside-nav">{quick_html}</ul>
      </div>
      <div class="aside-card">
        <p class="aside-title">원클릭 이용 꿀팁</p>
        <ol class="aside-tips">
          <li>원하는 쿠폰의 <strong>복사</strong> 클릭</li>
          <li>해당 상품 담고 결제 단계로 이동</li>
          <li>결제 시 쿠폰란에 붙여넣기</li>
        </ol>
      </div>
      <div class="aside-card">
        <p class="aside-title">다른 여행사 할인코드</p>
        <div class="aside-ota-list">{other_otas}</div>
      </div>
    </aside>
  </div>
</div>
'''
    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": re.sub("<[^>]+>", "", q), "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in faqs
        ],
    }
    return html_page(o["seo_title"], o["description"], f"{ota_key}/", body, "../", ota_key, faq_ld)


ABOUT_BODY = '''
<div class="wrap">
  <nav class="breadcrumb" aria-label="현재 위치"><a href="../index.html">홈</a><span class="sep">›</span><span>서비스 소개</span></nav>
  <header class="about-hero">
    <p class="hero-kicker">ABOUT TRAVELCODE · 서비스 소개</p>
    <h1>만료된 낚시 쿠폰에 지쳐서,<br>직접 만든 <span class="hl">실시간 검증 플랫폼</span></h1>
    <p>트래블코드는 블로그의 "더보기" 클릭 유도와, 눌러도 안 되는 만료 쿠폰에 지친 사람이 직접 만들기 시작한 독립 여행 할인코드 포털입니다. 트립닷컴·클룩·KKday·아고다·부킹닷컴·익스피디아·호텔스닷컴·알리익스프레스의 공식 페이지를 매일 직접 열어, 지금 결제창에서 실제로 쓸 수 있는 코드와 카드 혜택만 정리합니다.</p>
    <p>코드만 던져 놓고 끝내지 않습니다. 결제 통화·최소 결제 금액·최대 할인 한도·앱 전용 여부·카드사 조건·제외 대상까지 한 화면에 적고, 끝난 쿠폰은 미련 없이 내립니다.</p>
  </header>

  <section class="section" style="padding-top:22px">
    <div class="section-head">
      <div>
        <p class="section-kicker">3 PRINCIPLES</p>
        <h2 class="section-title">3대 운영 원칙</h2>
        <p class="section-desc">신뢰는 약속보다, 하지 않는 것으로 증명합니다.</p>
      </div>
    </div>
    <div class="principles-3">
      <div class="p-card"><span class="p-num">01</span><h3>가짜·만료 쿠폰 제로</h3><p>공식 페이지에서 종료·소진이 확인되거나 유효기간이 지난 코드는 '사용 가능' 목록에서 즉시 내리고 <strong>EXPIRED · 지난 혜택</strong>으로 옮깁니다. 복사 버튼도 없앱니다. 외부 블로그·커뮤니티에만 떠도는 코드는 유효 코드로 올리지 않습니다.</p></div>
      <div class="p-card"><span class="p-num">02</span><h3>솔직한 상태 분리</h3><p>모든 코드를 <strong>유효 · 만료/소진 · 공식 확인 불가</strong> 세 상태로 나눠 표시합니다. 카드사 안내를 간접 인용한 혜택에는 '간접 확인' 배지를 붙이고, 공식 페이지에 없는 수치는 지어내지 않고 '공식 페이지 표기 없음'이라고 적습니다.</p></div>
      <div class="p-card"><span class="p-num">03</span><h3>숨은 제약 조건 100% 공개</h3><p>결제 통화(KRW/USD), 최소 결제 금액, 최대 할인 한도, 앱/웹 전용, 카드사·브랜드 조건, 중복 적용 가능 여부, 제외 조건을 접지 않고 전부 노출합니다. 숨는 건 '더 자세히' 버튼뿐입니다.</p></div>
    </div>
  </section>

  <section class="section">
    <div class="section-head">
      <div>
        <p class="section-kicker">VERIFICATION PROCESS</p>
        <h2 class="section-title">모든 쿠폰은 이 순서를 통과합니다</h2>
        <p class="section-desc">공식 페이지에서 확인되지 않은 코드는 게시하지 않습니다.</p>
      </div>
    </div>
    <div class="process">
      <div class="step-card"><span class="step-num">01</span><h3>수집</h3><p>공식 프로모션 페이지, 공식 쿠폰센터, 공식 블로그, 카드사 이벤트 페이지에서 후보를 모읍니다. 외부 블로그·커뮤니티 글은 후보를 찾는 단서로만 사용합니다.</p></div>
      <div class="step-card"><span class="step-num">02</span><h3>원문 확인</h3><p>아래 10개 항목을 공식 원문에서 직접 확인합니다. 확인되지 않은 항목은 추정하지 않고 '확인 불가·표기 없음'으로 남깁니다.</p></div>
      <div class="step-card"><span class="step-num">03</span><h3>게시·표기</h3><p>확인된 항목만 게시하고 마지막 확인 시각(2026-12-18 KST)·공식 출처 링크·유효기간·확인 불가 항목을 함께 표시합니다. '사용 가능' 라벨은 최근 확인된 유효 룰에만 붙입니다.</p></div>
      <div class="step-card"><span class="step-num">04</span><h3>모니터링·정리</h3><p>종료·소진·조건 변경이 확인되면 즉시 내리거나 수정합니다. 유효기간이 지나면 종료 처리하고, 이용자 제보는 공식 페이지에서 재확인해 반영합니다.</p></div>
    </div>
    <div class="story-card">
      <h3 style="font-size:16px;font-weight:800;margin:0 0 10px">STEP 02 · 원문 확인 체크리스트 10항목</h3>
      <ol style="margin:0;padding-left:20px;color:var(--ink-2);font-size:13.5px;line-height:1.9">
        <li>할인코드 문자열 또는 프로모션 링크·적용 방식(코드 입력 / 링크 경유 / 자동 적용 / 쿠폰 받기)</li>
        <li>할인율(%) 또는 고정 할인액</li>
        <li>최대 할인 한도</li>
        <li>최소 결제 금액(할인 전 원금 기준인지, 이전 할인 후 잔액 기준인지)</li>
        <li>결제 통화(KRW / USD 등 — 통화 불일치 시 적용 불가)</li>
        <li>앱 전용 / 웹 전용 / 공통 여부</li>
        <li>적용 대상 상품·지역(호텔·액티비티·항공·렌터카·공항픽업 등)</li>
        <li>카드사·카드 브랜드·결제수단 조건</li>
        <li>중복 적용 가능 여부(다른 쿠폰, 카드 혜택과의 중복 가능 여부)</li>
        <li>유효기간(예약 기간·사용/숙박 기간)과 제외 조건</li>
      </ol>
    </div>
  </section>

  <section class="section">
    <div class="section-head">
      <div>
        <p class="section-kicker">WHAT WE DON'T DO</p>
        <h2 class="section-title">하지 않는 것들</h2>
        <p class="section-desc">신뢰는 약속보다, 하지 않는 것으로 증명합니다.</p>
      </div>
    </div>
    <div class="story-card">
      <ul style="margin:0;padding-left:20px;color:var(--ink-2);font-size:14px;line-height:2">
        <li>공식 페이지에서 확인되지 않은 코드를 게시하지 않습니다.</li>
        <li>코드를 추측하거나 임의로 만들어 등록하지 않습니다.</li>
        <li>종료·소진된 쿠폰을 '사용 가능'으로 남겨 두지 않습니다.</li>
        <li>'무조건 적용', '100% 보장', '최대 ○○원 확정' 같은 단정 표현을 쓰지 않습니다.</li>
        <li>제휴 링크가 있는 경우 고지 없이 일반 링크처럼 표기하지 않습니다.</li>
        <li>특정 이용자의 후기 한 건을 전체 적용률처럼 소개하지 않습니다.</li>
      </ul>
    </div>
  </section>

  <section class="section">
    <div class="section-head">
      <div>
        <p class="section-kicker">COVERAGE</p>
        <h2 class="section-title">지금 다루는 여행 서비스</h2>
        <p class="section-desc">2026-12-18 KST 공식 페이지 직접 확인 기준</p>
      </div>
    </div>
    <div class="about-ota-list">
      <a class="about-ota" href="../trip/index.html">트립닷컴<small>할인코드·프로모션</small></a>
      <a class="about-ota" href="../klook/index.html">클룩<small>쿠폰코드·카드 쿠폰</small></a>
      <a class="about-ota" href="../kkday/index.html">KKday<small>쿠폰팩·공식 블로그</small></a>
      <a class="about-ota" href="../agoda/index.html">아고다<small>카드사 제휴 할인</small></a>
      <a class="about-ota" href="../booking/index.html">부킹닷컴<small>카드 제휴 페이백</small></a>
      <a class="about-ota" href="../expedia/index.html">익스피디아<small>카드 제휴 할인코드</small></a>
      <a class="about-ota" href="../hotels/index.html">호텔스닷컴<small>카드 제휴 즉시할인</small></a>
      <a class="about-ota" href="../aliexpress/index.html">알리익스프레스<small>카드 즉시할인·코드</small></a>
    </div>
    <div class="callout" style="margin-top:18px">
      <span class="callout-title">고지</span>
      <p>쿠폰의 최종 적용 여부는 예약·결제 화면과 공식 약관이 기준입니다. 계산기의 결과는 최대 예상 절약액이며 실제 청구액을 보장하지 않습니다. 표시된 할인은 예약·결제 화면에서 조건이 달라질 수 있으니 최종 적용 여부와 금액은 결제 화면에서 확인하세요. 트래블코드는 트립닷컴 파트너스와 Travelpayouts(클룩·KKday) 제휴 프로그램에 참여하고 있으며, 제휴 링크를 통한 예약 시 운영자가 수수료를 받을 수 있습니다(이용자 추가 비용 없음).</p>
    </div>
  </section>
</div>
'''


def about_page():
    jsonld = {
        "@context": "https://schema.org",
        "@type": "AboutPage",
        "name": "서비스 소개 | 트래블코드",
        "url": BASE_URL + "about/",
        "description": "만료된 낚시 쿠폰에 지쳐서 직접 만든 실시간 검증 여행 할인코드 포털. 3대 운영 원칙과 4단계 검증 프로세스.",
    }
    return html_page(
        "서비스 소개 · 검증 원칙 | 트래블코드",
        "트래블코드는 트립닷컴·클룩·KKday·아고다·부킹닷컴 공식 페이지를 직접 확인해 유효한 할인코드만 올리는 독립 여행 할인코드 포털입니다. 3대 운영 원칙(가짜·만료 쿠폰 제로, 솔직한 상태 분리, 숨은 제약 조건 100% 공개)과 4단계 검증 프로세스를 소개합니다.",
        "about/", ABOUT_BODY, "../", "about", jsonld,
    )


NOT_FOUND_BODY = '''
<div class="wrap" style="padding:80px 20px;text-align:center">
  <p class="section-kicker">404</p>
  <h1 style="font-size:36px;letter-spacing:-.04em;margin:8px 0 10px">페이지를 찾을 수 없습니다</h1>
  <p style="color:var(--muted);margin:0 0 20px">주소가 바뀌었거나 삭제된 페이지입니다. 홈에서 지금 되는 할인코드를 확인하세요.</p>
  <a class="btn btn-primary" href="/travelcode/">트래블코드 홈으로 →</a>
</div>
'''


# ----------------------------------------------------------------------------
# English landing page: /en/ — Korea travel deals for international visitors
# ----------------------------------------------------------------------------
EN_URL = BASE_URL + "en/"
EN_CHECKED = "2026-12-19"
EN_CHECKED_LABEL = "19 Dec 2026 (KST)"

EN_PLAT_LABEL = {"klook": "Klook", "kkday": "KKday", "trip": "Trip.com", "official": "Official"}
EN_PLAT = {
    "klook": '<span class="plat plat-klook">Klook</span>',
    "kkday": '<span class="plat plat-kkday">KKday</span>',
    "trip": '<span class="plat plat-trip">Trip.com</span>',
    "official": '<span class="plat plat-official">Official</span>',
}


def en_rel(url):
    return "sponsored nofollow noopener" if aff_en(url) != url else "noopener"


def en_a(url, label, cls=""):
    href = aff_en(url)
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="{esc(href)}" target="_blank" rel="{en_rel(url)}">{label}</a>'


def en_pills(links, with_plat=False):
    """links: [(url, platform, label), ...] → pill links."""
    out = []
    for url, plat, label in links:
        href = aff_en(url)
        tag = EN_PLAT.get(plat, "") if with_plat else ""
        out.append(
            f'<a class="en-pill" href="{esc(href)}" target="_blank" rel="{en_rel(url)}">'
            f'{tag}{esc(label)} →</a>'
        )
    return '<div class="en-pill-row">' + "".join(out) + "</div>"


def en_deal_card(url, plat, title, desc):
    href = aff_en(url)
    go = EN_PLAT_LABEL.get(plat, "official")
    return f'''<a class="en-link-card" href="{esc(href)}" target="_blank" rel="{en_rel(url)}">
  {EN_PLAT.get(plat, "")}
  <span class="en-link-title">{esc(title)}</span>
  <span class="en-link-desc">{esc(desc)}</span>
  <span class="en-link-go">Open {esc(go)} page →</span>
</a>'''


def en_code_card(code, num, unit, lbl, tags, title, benefit, url, btn_label, specs, conds, source):
    href = aff_en(url)
    return f'''<article class="code-card" id="code-{esc(code.lower())}">
  <div class="code-discount is-blue"><span class="num">{esc(num)}</span><span class="unit">{esc(unit)}</span><span class="lbl">{esc(lbl)}</span></div>
  <div class="code-body">
    <div class="tag-row">{''.join(tags)}</div>
    <h3 class="code-title">{esc(title)}</h3>
    <p class="code-benefit">{esc(benefit)}</p>
    <div class="code-action-row">
      <button type="button" class="code-chip" data-code="{esc(code)}" aria-label="Copy {esc(code)}"><span>{esc(code)}</span><span class="code-copy">Copy</span><span class="code-done">Copied</span></button>
      <a class="btn btn-primary btn-sm" href="{esc(href)}" target="_blank" rel="{en_rel(url)}">{esc(btn_label)} →</a>
    </div>
    <ul class="code-specs">{''.join(specs)}</ul>
    <ul class="cond-list">{''.join(conds)}</ul>
    <p class="code-note">Source: {source}</p>
  </div>
</article>'''


EN_FAQ = [
    (
        "AREX or airport limousine — which is better for getting from Incheon Airport to Seoul?",
        "It depends on where you are staying. The <strong>AREX Express</strong> runs non-stop between Incheon Airport and Seoul Station in about 43 minutes from Terminal 1 (51 minutes from Terminal 2), with reserved seats and an adult fare of KRW 13,000 — best if your hotel is near Seoul Station or central Seoul. The <strong>AREX all-stop train</strong> costs about KRW 4,750 from Terminal 1 with a T-money card (about 59 minutes) and stops at Hongik Univ. (Hongdae), Gongdeok and Gimpo Airport, which the Express skips. The <strong>airport limousine bus</strong> (K-Limousine routes 6701, 6702, 6703, 6705A, plus night routes N6701 and N6703) stops near major hotels from City Hall to Gangnam and Jamsil, but travel time depends on traffic.",
        "It depends on where you are staying. The AREX Express runs non-stop between Incheon Airport and Seoul Station in about 43 minutes from Terminal 1 (51 minutes from Terminal 2), with reserved seats and an adult fare of KRW 13,000 — best if your hotel is near Seoul Station or central Seoul. The AREX all-stop train costs about KRW 4,750 from Terminal 1 with a T-money card (about 59 minutes) and stops at Hongik Univ. (Hongdae), Gongdeok and Gimpo Airport, which the Express skips. The airport limousine bus (K-Limousine routes 6701, 6702, 6703, 6705A, plus night routes N6701 and N6703) stops near major hotels from City Hall to Gangnam and Jamsil, but travel time depends on traffic.",
    ),
    (
        "Klook or KKday — which should I use for Korea?",
        "Both sell the same big Korea tickets — Everland, Lotte World, N Seoul Tower, AREX and the Busan Sky Capsule — and prices change by date and promotion, so compare the final price after any code on both. On 19 Dec 2026, Klook's English South Korea coupon page listed three public codes (NEWAID15OFFTNA, TNA10OFF2026AID and KLOOKWINTERRAIL), while KKday's English site listed Korea-specific codes on its Busan wellness promotion page (26BTOWELL and 26BTOWELL20). Check the product page for 'foreigners only' rules: KKday's Lotte World and Everland tickets, for example, are for non-Korean passport holders and you need your passport at the gate.",
        "Both sell the same big Korea tickets — Everland, Lotte World, N Seoul Tower, AREX and the Busan Sky Capsule — and prices change by date and promotion, so compare the final price after any code on both. On 19 Dec 2026, Klook's English South Korea coupon page listed three public codes (NEWAID15OFFTNA, TNA10OFF2026AID and KLOOKWINTERRAIL), while KKday's English site listed Korea-specific codes on its Busan wellness promotion page (26BTOWELL and 26BTOWELL20). Check the product page for foreigners-only rules: KKday's Lotte World and Everland tickets, for example, are for non-Korean passport holders and you need your passport at the gate.",
    ),
    (
        "Do I need a Korean phone number or an eSIM in Korea?",
        "Most travel eSIMs (Airalo, Saily, Yesim, GigSky) are data-only: they give you 4G/5G data but no Korean phone number, so you cannot make local calls or receive SMS on them. That is fine for maps, messaging apps and bookings by email, but some Korean apps, reservations and verification steps ask for a local number. If you need one, choose a 'native' SIM or eSIM that explicitly includes a Korean 010 number and SMS — for example, SKT native eSIM plans sold on Trip.com. Keep your home SIM active for bank and OTP texts, and set the travel eSIM as your data line.",
        "Most travel eSIMs (Airalo, Saily, Yesim, GigSky) are data-only: they give you 4G/5G data but no Korean phone number, so you cannot make local calls or receive SMS on them. That is fine for maps, messaging apps and bookings by email, but some Korean apps, reservations and verification steps ask for a local number. If you need one, choose a native SIM or eSIM that explicitly includes a Korean 010 number and SMS — for example, SKT native eSIM plans sold on Trip.com. Keep your home SIM active for bank and OTP texts, and set the travel eSIM as your data line.",
    ),
    (
        "T-money vs WOWPASS — what is the difference?",
        "T-money is a reloadable transit card (KRW 3,000–5,000 at convenience stores) for the subway, city buses and the all-stop AREX train, with transfer discounts. Top it up with cash in KRW 1,000 units at convenience stores and station machines, and refund the leftover balance before you leave (KRW 500 fee; the card price is not refunded). WOWPASS is a prepaid card issued at kiosks in subway stations, hotels and convenience stores that combines currency exchange (16 currencies) and card payments with a T-money transit function — useful if you want one card for spending and transport, and it works in shops that take cards but not cash.",
        "T-money is a reloadable transit card (KRW 3,000–5,000 at convenience stores) for the subway, city buses and the all-stop AREX train, with transfer discounts. Top it up with cash in KRW 1,000 units at convenience stores and station machines, and refund the leftover balance before you leave (KRW 500 fee; the card price is not refunded). WOWPASS is a prepaid card issued at kiosks in subway stations, hotels and convenience stores that combines currency exchange (16 currencies) and card payments with a T-money transit function — useful if you want one card for spending and transport, and it works in shops that take cards but not cash.",
    ),
    (
        "Are these promo codes real, and how do I use them?",
        "Yes — every code listed here was read on the brand's official English page on 19 Dec 2026 (KST), together with its conditions. Enter the code in the 'Promo code' or 'Coupon code' box at checkout (for KKday's Busan wellness codes, the discount is tied to the products on its promotion page). Codes are limited, first-come, first-served and can change without notice; if a code does not apply, the activity is not eligible or the usage limit has been reached — the checkout page is always final. We do not list affiliate-only codes or codes copied from Korean-language (KRW checkout) pages on this English page.",
        "Yes — every code listed here was read on the brand's official English page on 19 Dec 2026 (KST), together with its conditions. Enter the code in the Promo code or Coupon code box at checkout (for KKday's Busan wellness codes, the discount is tied to the products on its promotion page). Codes are limited, first-come, first-served and can change without notice; if a code does not apply, the activity is not eligible or the usage limit has been reached — the checkout page is always final. We do not list affiliate-only codes or codes copied from Korean-language (KRW checkout) pages on this English page.",
    ),
    (
        "Is the N Seoul Tower observatory open?",
        "Check the date. Both Klook and KKday listed the N Seoul Tower Observatory as closed for maintenance from 1 Jan 2027 to 31 Mar 2027 ('Observatory deck not available: 2027.01.01 ~ 2027.03.31' on Klook; 'closed from Jan 1, 2027 to Mar 31, 2027' on KKday) when we checked on 19 Dec 2026. The Namsan park area, love-lock terrace and Namsan cable car are separate from the observatory ticket — check the official N Seoul Tower notice before planning a visit in that period.",
        "Check the date. Both Klook and KKday listed the N Seoul Tower Observatory as closed for maintenance from 1 Jan 2027 to 31 Mar 2027 (Observatory deck not available: 2027.01.01 to 2027.03.31 on Klook; closed from Jan 1, 2027 to Mar 31, 2027 on KKday) when we checked on 19 Dec 2026. The Namsan park area, love-lock terrace and Namsan cable car are separate from the observatory ticket — check the official N Seoul Tower notice before planning a visit in that period.",
    ),
    (
        "Lotte World or Everland — which theme park should I pick?",
        "Lotte World is inside Seoul at Jamsil Station (Subway Line 2), with a large indoor zone that works on rainy or cold days. Everland is in Yongin, Gyeonggi-do, outside Seoul — mostly outdoor, with the T Express wooden coaster, Panda World and seasonal gardens; reach it by shuttle or express bus from Seoul, or by the EverLine light rail from Giheung Station. Both parks sell discounted e-tickets on Klook and KKday, and the foreign-visitor tickets require your passport at the gate.",
        "Lotte World is inside Seoul at Jamsil Station (Subway Line 2), with a large indoor zone that works on rainy or cold days. Everland is in Yongin, Gyeonggi-do, outside Seoul — mostly outdoor, with the T Express wooden coaster, Panda World and seasonal gardens; reach it by shuttle or express bus from Seoul, or by the EverLine light rail from Giheung Station. Both parks sell discounted e-tickets on Klook and KKday, and the foreign-visitor tickets require your passport at the gate.",
    ),
    (
        "Do these links cost me extra?",
        "No. TravelCode takes part in the Trip.com Partner Program and the Travelpayouts affiliate programs for Klook and KKday: if you book through our links we may earn a commission, at no extra cost to you. Prices and terms are set by the provider and shown on its checkout page. Airalo, Saily, Yesim, GigSky, AREX, T-money and WOWPASS links go to official pages and are not affiliate links.",
        "No. TravelCode takes part in the Trip.com Partner Program and the Travelpayouts affiliate programs for Klook and KKday: if you book through our links we may earn a commission, at no extra cost to you. Prices and terms are set by the provider and shown on its checkout page. Airalo, Saily, Yesim, GigSky, AREX, T-money and WOWPASS links go to official pages and are not affiliate links.",
    ),
]


def en_header_html():
    nav = [
        ("#codes", "Promo codes"),
        ("#klook", "Klook"),
        ("#kkday", "KKday"),
        ("#trip", "Trip.com"),
        ("#cities", "Cities"),
        ("#airport", "Airport"),
        ("#esim", "eSIM"),
        ("#faq", "FAQ"),
    ]
    links = "".join(f'<a href="{href}">{esc(label)}</a>' for href, label in nav)
    return f'''<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="index.html" aria-label="TravelCode Korea deals home">
      <img src="../assets/logo.svg" alt="" width="30" height="30">
      <span class="brand-name">Travel<b>Code</b></span>
      <span class="brand-sub">Korea</span>
    </a>
    <nav class="main-nav" aria-label="Main">{links}</nav>
    <nav class="lang-switch" aria-label="Language"><a href="../index.html" hreflang="ko" lang="ko">KR</a><span class="is-active" aria-current="true">EN</span></nav>
    <span class="header-badge"><span class="pulse" aria-hidden="true"></span>Checked 19 Dec 2026</span>
  </div>
</header>'''


def en_footer_html():
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <div class="footer-brand"><img src="../assets/logo.svg" alt="" width="24" height="24"> TravelCode <span style="font-weight:600;font-size:12px;color:#7c8b9c">Korea deals</span></div>
        <p class="footer-tagline">Verified travel deals for visitors to Korea — read on official pages, with the conditions in plain sight. No made-up codes, no expired coupons.</p>
      </div>
      <div>
        <p class="footer-title">ON THIS PAGE</p>
        <ul class="footer-links">
          <li><a href="#codes">Verified promo codes</a></li>
          <li><a href="#klook">Klook Korea</a></li>
          <li><a href="#kkday">KKday Korea</a></li>
          <li><a href="#trip">Trip.com Korea</a></li>
          <li><a href="#cities">Seoul · Busan · Jeju</a></li>
          <li><a href="#airport">Incheon Airport transfers</a></li>
          <li><a href="#esim">Korea eSIM tips</a></li>
          <li><a href="#money">T-money &amp; WOWPASS</a></li>
          <li><a href="#faq">FAQ</a></li>
        </ul>
      </div>
      <div>
        <p class="footer-title">TRAVELCODE</p>
        <ul class="footer-links">
          <li><a href="../index.html" hreflang="ko" lang="ko">트래블코드 홈 (Korean)</a></li>
          <li><a href="../klook/index.html" lang="ko">클룩 할인코드 (Korean)</a></li>
          <li><a href="../kkday/index.html" lang="ko">KKday 할인코드 (Korean)</a></li>
          <li><a href="../trip/index.html" lang="ko">트립닷컴 할인코드 (Korean)</a></li>
          <li><a href="../about/index.html" lang="ko">서비스 소개 (Korean)</a></li>
        </ul>
      </div>
    </div>
    <div class="disclosure">
      <strong>Affiliate disclosure</strong> — TravelCode takes part in the Trip.com Partner Program and the Travelpayouts affiliate programs for Klook and KKday. Klook, KKday and Trip.com links on this page are affiliate links (Klook and KKday via tp.media tracking links; Trip.com with Allianceid, SID and trip_sub1 parameters), so we may earn a commission when you book through them — at no extra cost to you. Links to Airalo, Saily, Yesim, GigSky, AREX, T-money, WOWPASS and VisitKorea point to official pages and are not affiliate links. Information was read on official pages on 19 Dec 2026 (KST) and can change; the provider's checkout page and terms are final. TravelCode is an independent information site and is not affiliated with these brands; all trademarks belong to their owners.
      <div class="footer-copy">© 2026 TravelCode · Last checked 19 Dec 2026 (KST) · KRW fares are from official sites; promotions are shown in USD as stated on the provider pages.</div>
    </div>
  </div>
</footer>'''


def en_page():
    # ---- Verified promo codes (all read on official EN pages, 2026-12-19 KST) ----
    klook_deals = "https://www.klook.com/en-US/deals/?coureg=1010"
    kkday_wellness = "https://www.kkday.com/en-us/promo/bto_wellness"
    src_klook = en_a(klook_deals, "Klook en-US South Korea promo code page", "en-inline-link") + ", checked 19 Dec 2026 (KST)."
    src_kkday = en_a(kkday_wellness, "KKday en-us Busan Wellness promo page", "en-inline-link") + ", checked 19 Dec 2026 (KST)."

    code_cards = [
        en_code_card(
            "NEWAID15OFFTNA", "15", "%", "off",
            ['<span class="tag tag-cat">Klook</span>', '<span class="tag tag-kind">Verified code</span>', '<span class="tag tag-region">South Korea</span>'],
            "15% off selected tours & activities",
            "15% off · max USD 10 · no minimum spend",
            klook_deals, "Use on Klook",
            ["<li><b>Max discount</b> USD 10</li>", "<li><b>Min. spend</b> None</li>", "<li><b>Limit</b> 1 use per Klook user</li>", "<li><b>Expires</b> 19 Mar 2027 (00:59 KST)</li>"],
            ["<li>Valid on selected tours and activities only — Klook shows the applicable activities for this code.</li>", "<li>First come, first served: coupons are limited and can run out.</li>", "<li>Each Klook user can redeem this promo code once.</li>"],
            src_klook,
        ),
        en_code_card(
            "TNA10OFF2026AID", "10", "%", "off",
            ['<span class="tag tag-cat">Klook</span>', '<span class="tag tag-kind">Verified code</span>', '<span class="tag tag-region">South Korea</span>'],
            "10% off selected tours & activities",
            "10% off · up to USD 30 off · no minimum spend",
            klook_deals, "Use on Klook",
            ["<li><b>Max discount</b> USD 30</li>", "<li><b>Min. spend</b> None</li>", "<li><b>Limit</b> 1 use per Klook user</li>", "<li><b>Expires</b> 31 Dec 2026</li>"],
            ["<li>Valid on selected tour and activity products; the actual discount is shown on the payment page.</li>", "<li>First come, first served: codes are limited.</li>", "<li>Each Klook user can use this code once.</li>"],
            src_klook,
        ),
        en_code_card(
            "KLOOKWINTERRAIL", "10", "%", "off",
            ['<span class="tag tag-cat">Klook</span>', '<span class="tag tag-kind">Verified code</span>', '<span class="tag tag-region">Korea trains</span>'],
            "10% off train tickets (including Korea trains)",
            "10% off · max USD 15 · no minimum spend",
            klook_deals, "Use on Klook",
            ["<li><b>Max discount</b> USD 15</li>", "<li><b>Min. spend</b> None</li>", "<li><b>Limit</b> Up to 2 uses per user</li>", "<li><b>Expires</b> 31 Dec 2026</li>"],
            ["<li>Valid on selected train tickets: Korea trains, Japan Shinkansen &amp; trains, Europe trains and China trains.</li>", "<li>Klook's terms: each user can use it 2 times; codes are limited and applied in checkout order.</li>", "<li>If checkout warns that the code is not applicable, the usage limit has been reached.</li>"],
            src_klook,
        ),
        en_code_card(
            "26BTOWELL", "70", "%", "off",
            ['<span class="tag tag-cat">KKday</span>', '<span class="tag tag-kind">Verified code</span>', '<span class="tag tag-region">Busan wellness</span>'],
            "Busan wellness — up to 70% off (up to USD 38 off)",
            "Use code 26BTOWELL for 70% off eligible Busan wellness products · up to USD 38 off",
            kkday_wellness, "See deal on KKday",
            ["<li><b>Booking</b> 5 Oct – 31 Dec 2026</li>", "<li><b>Use date</b> 5 Oct 2026 – 31 Mar 2027</li>", "<li><b>Max off</b> USD 38</li>", "<li><b>Products</b> 13 listed Busan wellness items</li>"],
            ["<li>Applies only to the 13 eligible products listed on the KKday promo page (surfing, yoga, yacht, spa, temple trekking, beauty and more).</li>", "<li>First come, first served; the promotion can end once the limit is reached.</li>", "<li>No reissue after cancellation; no refund if the code was not applied at checkout.</li>"],
            src_kkday,
        ),
        en_code_card(
            "26BTOWELL20", "20", "%", "off",
            ['<span class="tag tag-cat">KKday</span>', '<span class="tag tag-kind">Verified code</span>', '<span class="tag tag-region">Busan spa</span>'],
            "Busan spa & jjimjilbang — 20% off (up to USD 20 off)",
            "Use code 26BTOWELL20 for 20% off · up to USD 20 off",
            kkday_wellness, "See deal on KKday",
            ["<li><b>Booking</b> 5 Oct – 31 Dec 2026</li>", "<li><b>Use date</b> 5 Oct 2026 – 31 Mar 2027</li>", "<li><b>Max off</b> USD 20</li>", "<li><b>Products</b> 2 listed Busan spa items</li>"],
            ["<li>Valid on KKday's Busan Club D Oasis Spa &amp; Water Park Ticket and Hillspa Ocean View Jjimjilbang &amp; Sauna (Haeundae).</li>", "<li>First come, first served.</li>", "<li>No refund if the code was not applied at checkout.</li>"],
            src_kkday,
        ),
    ]

    # ---- Klook deal cards ----
    klook_cards = [
        en_deal_card("https://www.klook.com/en-US/destination/co1010-south-korea/1-things-to-do/", "klook", "Things to do in South Korea", "The full Klook catalogue for Korea — 999+ things to do listed on Klook."),
        en_deal_card("https://www.klook.com/en-US/destination/c13-seoul/1-things-to-do/", "klook", "Things to do in Seoul", "Palaces, DMZ tours, Han River cruises, food tours and city passes."),
        en_deal_card("https://www.klook.com/en-US/destination/c46-busan/1-things-to-do/", "klook", "Things to do in Busan", "Haeundae Sky Capsule, beach trains, yachts and day tours."),
        en_deal_card("https://www.klook.com/en-US/destination/c20544-jeju/1-things-to-do/", "klook", "Things to do in Jeju", "UNESCO day tours, aquariums, parks and island activities."),
        en_deal_card("https://www.klook.com/en-US/activity/252-everland-seoul/", "klook", "Everland Korea Ticket", "Everland 1-day ticket — e-ticket entry at Yongin, Gyeonggi-do."),
        en_deal_card("https://www.klook.com/en-US/activity/251-lotte-world-seoul/", "klook", "Lotte World Ticket in Seoul", "Indoor + outdoor theme park at Jamsil Station, Subway Line 2."),
        en_deal_card("https://www.klook.com/en-US/activity/412-n-seoul-tower-seoul/", "klook", "N Seoul Tower Observatory Ticket", "Note: the observatory is listed as unavailable 1 Jan – 31 Mar 2027 for maintenance."),
        en_deal_card("https://www.klook.com/en-US/activity/3819-discover-seoul-pass-seoul/", "klook", "Discover Seoul Pass", "70+ Seoul attractions; valid for non-Korean passport holders only."),
        en_deal_card("https://www.klook.com/en-US/activity/81576-visit-busan-pass/", "klook", "Visit Busan Pass", "40+ Busan attractions, including Lotte World Busan and Busan X the Sky."),
        en_deal_card("https://www.klook.com/en-US/activity/133293-haeundae-blueline-park-ticket-in-busan/", "klook", "Haeundae Blueline Park — Sky Capsule & Beach Train", "Coastal Sky Capsule and beach train tickets in Haeundae, Busan."),
        en_deal_card("https://www.klook.com/en-US/activity/1163-airport-to-seoul-city-center-arex-train-incheon/", "klook", "AREX Incheon Airport Express Voucher", "Non-stop airport train to Seoul Station — activate the ticket in the Klook app."),
        en_deal_card("https://www.klook.com/en-US/airport-transfers/city/13-seoul-airport/", "klook", "Seoul private airport transfers", "Pre-booked car transfers between Incheon Airport and Seoul."),
    ]

    # ---- KKday deal cards ----
    kkday_cards = [
        en_deal_card("https://www.kkday.com/en-us/destination/kr-seoul", "kkday", "Seoul travel guide", "KKday's Seoul hub — top 10 things to do, tickets and tours."),
        en_deal_card("https://www.kkday.com/en-us/destination/kr-busan", "kkday", "Busan travel guide", "Busan hub — Sky Capsule, spa, yacht and day tours."),
        en_deal_card("https://www.kkday.com/en-us/destination/kr-jeju", "kkday", "Jeju travel guide", "Jeju hub — island tours, Snoopy Garden, Arte Museum and more."),
        en_deal_card("https://www.kkday.com/en-us/category/kr-seoul/attraction-tickets/list", "kkday", "Seoul attraction tickets", "Lotte World, N Seoul Tower, Everland, Seoul Sky and more."),
        en_deal_card("https://www.kkday.com/en-us/category/kr-seoul/experiences/list", "kkday", "Seoul tours & experiences", "Hanbok rental, DMZ tours, Nami Island day trips and shows."),
        en_deal_card("https://www.kkday.com/en-us/category/kr-busan/attraction-tickets/list", "kkday", "Busan attraction tickets", "Sky Capsule & beach train, Visit Busan Pass, Lotte World Busan."),
        en_deal_card("https://www.kkday.com/en-us/category/kr-jeju/experiences/list", "kkday", "Jeju tours & experiences", "East, south and west Jeju day tours with English guides."),
        en_deal_card("https://www.kkday.com/en-us/product/2914-everland-theme-park-admission-ticket-korea", "kkday", "Everland E-Ticket", "Instant e-ticket with QR entry — foreign passport holders only."),
        en_deal_card("https://www.kkday.com/en-us/product/2948-lotte-world-ticket-seoul-korea", "kkday", "Lotte World Seoul Tickets: 1-Day Pass & Magic Pass", "QR entry with the 1-Day Pass; bring your passport or ARC."),
        en_deal_card("https://www.kkday.com/en-us/product/2768-n-seoul-tower-observatory-ticket-south-korea", "kkday", "N Seoul Tower Tickets | Namsan Tower Observatory", "Note: KKday lists the observatory as closed 1 Jan – 31 Mar 2027."),
        en_deal_card("https://www.kkday.com/en-us/product/123012-haeundae-blueline-park-sky-capsule-beach-train-ticket", "kkday", "Busan Sky Capsule & Beach Train Tickets", "Reserve a dated time slot for the Haeundae Blueline Park."),
        en_deal_card("https://www.kkday.com/en-us/product/2930-korea-ktx-train-discounted-korail-day-pass", "kkday", "KORAIL PASS — KTX Train Ticket", "Unlimited KTX rides for foreign visitors; e-voucher for seat reservations."),
    ]

    # ---- Trip.com deal cards ----
    trip_cards = [
        en_deal_card("https://www.trip.com/things-to-do/list/south-korea/", "trip", "Things to do in South Korea", "Tours, attraction tickets and experiences across Korea on Trip.com."),
        en_deal_card("https://www.trip.com/things-to-do/list/seoul/", "trip", "Things to do in Seoul", "Seoul attraction tickets, day tours and experiences."),
        en_deal_card("https://www.trip.com/things-to-do/list/busan/", "trip", "Things to do in Busan", "Busan tours, tickets and coastal experiences."),
        en_deal_card("https://www.trip.com/things-to-do/list/jeju/", "trip", "Things to do in Jeju", "Jeju tours, attraction tickets and activities."),
        en_deal_card("https://www.trip.com/hotels/seoul-hotels-list-274/", "trip", "Seoul hotels", "Compare Seoul hotels by area — Myeongdong, Dongdaemun, Gangnam and more."),
        en_deal_card("https://www.trip.com/things-to-do/experiences/southkorea-simcard/", "trip", "South Korea SIM cards & eSIM", "Prepaid SIM and eSIM plans for Korea, including SKT native eSIM with a 010 number."),
        en_deal_card("https://www.trip.com/guide/phone/esim-south-korea.html", "trip", "South Korea eSIM guide", "Trip.com's guide to Korea eSIM plans, coverage and prices."),
        en_deal_card("https://www.trip.com/airport-transfers/", "trip", "Airport transfers", "Book a private airport transfer between Incheon Airport and your hotel."),
    ]

    # ---- City cards ----
    def city_row(item, links):
        return f'<li><span class="en-city-item">{item}</span>{en_pills(links)}</li>'

    seoul_card = f'''<article class="en-city-card">
  <h3>Seoul <span class="en-city-sub" lang="ko">서울</span></h3>
  <p class="en-city-intro">Palaces, theme parks, city views and day trips — most of it reachable by Subway Line 2.</p>
  <ul class="en-city-list">
    {city_row("Things to do", [("https://www.klook.com/en-US/destination/c13-seoul/1-things-to-do/", "klook", "Klook"), ("https://www.kkday.com/en-us/category/kr-seoul/attraction-tickets/list", "kkday", "KKday"), ("https://www.trip.com/things-to-do/list/seoul/", "trip", "Trip.com")])}
    {city_row("Lotte World (Jamsil)", [("https://www.klook.com/en-US/activity/251-lotte-world-seoul/", "klook", "Klook"), ("https://www.kkday.com/en-us/product/2948-lotte-world-ticket-seoul-korea", "kkday", "KKday")])}
    {city_row("Everland (Yongin, outside Seoul)", [("https://www.klook.com/en-US/activity/252-everland-seoul/", "klook", "Klook"), ("https://www.kkday.com/en-us/product/2914-everland-theme-park-admission-ticket-korea", "kkday", "KKday")])}
    {city_row("N Seoul Tower (observatory closed 1 Jan – 31 Mar 2027)", [("https://www.klook.com/en-US/activity/412-n-seoul-tower-seoul/", "klook", "Klook"), ("https://www.kkday.com/en-us/product/2768-n-seoul-tower-observatory-ticket-south-korea", "kkday", "KKday")])}
    {city_row("Discover Seoul Pass (70+ attractions)", [("https://www.klook.com/en-US/activity/3819-discover-seoul-pass-seoul/", "klook", "Klook")])}
    {city_row("DMZ Tour from Seoul", [("https://www.klook.com/en-US/activity/216-dmz-tour-gyeonggi-do/", "klook", "Klook")])}
  </ul>
</article>'''

    busan_card = f'''<article class="en-city-card">
  <h3>Busan <span class="en-city-sub" lang="ko">부산</span></h3>
  <p class="en-city-intro">Coastal trains, beaches, a city pass and — until 31 Mar 2027 — the Busan wellness promo codes.</p>
  <ul class="en-city-list">
    {city_row("Things to do", [("https://www.klook.com/en-US/destination/c46-busan/1-things-to-do/", "klook", "Klook"), ("https://www.kkday.com/en-us/category/kr-busan/attraction-tickets/list", "kkday", "KKday"), ("https://www.trip.com/things-to-do/list/busan/", "trip", "Trip.com")])}
    {city_row("Visit Busan Pass (40+ attractions)", [("https://www.klook.com/en-US/activity/81576-visit-busan-pass/", "klook", "Klook")])}
    {city_row("Haeundae Sky Capsule &amp; Beach Train", [("https://www.klook.com/en-US/activity/133293-haeundae-blueline-park-ticket-in-busan/", "klook", "Klook"), ("https://www.kkday.com/en-us/product/123012-haeundae-blueline-park-sky-capsule-beach-train-ticket", "kkday", "KKday")])}
    {city_row("Busan wellness — 70% off code 26BTOWELL", [("https://www.kkday.com/en-us/promo/bto_wellness", "kkday", "KKday")])}
  </ul>
</article>'''

    jeju_card = f'''<article class="en-city-card">
  <h3>Jeju <span class="en-city-sub" lang="ko">제주</span></h3>
  <p class="en-city-intro">Volcanic coastlines, UNESCO day tours and family attractions on Korea's southern island.</p>
  <ul class="en-city-list">
    {city_row("Things to do", [("https://www.klook.com/en-US/destination/c20544-jeju/1-things-to-do/", "klook", "Klook"), ("https://www.kkday.com/en-us/category/kr-jeju/experiences/list", "kkday", "KKday"), ("https://www.trip.com/things-to-do/list/jeju/", "trip", "Trip.com")])}
    {city_row("Jeju Day Tour for First-Time Visitors (UNESCO sites)", [("https://www.klook.com/en-US/activity/346-eastern-jeju-discovery-jeju/", "klook", "Klook")])}
    {city_row("Aqua Planet Jeju Ticket [Foreigners Only]", [("https://www.klook.com/en-US/activity/1959-aqua-planet-jeju/", "klook", "Klook")])}
  </ul>
</article>'''

    # ---- Airport cards ----
    arex_express = f'''<article class="en-tip-card">
  <span class="tag tag-cat">AREX Express</span>
  <h3>Fastest: non-stop to Seoul Station</h3>
  <p>Best if your hotel is near Seoul Station or central Seoul. The Express skips every station between Incheon Airport and Seoul Station.</p>
  <ul class="en-facts">
    <li><b>Time</b> 43 min from Terminal 1 · 51 min from Terminal 2</li>
    <li><b>Fare</b> Adult KRW 13,000 · child (6–12) KRW 9,500</li>
    <li><b>Seats</b> Reserved · free Wi-Fi and city check-in at Seoul Station</li>
    <li><b>Stops</b> Incheon Airport T1 / T2 ↔ Seoul Station only</li>
    <li><b>Tickets</b> Separate ticket before boarding — T-money is not an Express ticket</li>
  </ul>
  {en_pills([("https://www.klook.com/en-US/activity/1163-airport-to-seoul-city-center-arex-train-incheon/", "klook", "Klook AREX voucher"), ("https://www.kkday.com/en-us/product/2878-arex-incheon-airport-express-train-one-way-nonstop-ticket-to-seoul-station-south-korea", "kkday", "KKday AREX ticket"), ("https://www.airportrailroad.com/train/express/introduce", "official", "Official AREX page")], with_plat=True)}
</article>'''

    arex_allstop = f'''<article class="en-tip-card">
  <span class="tag tag-cat">AREX All-stop train</span>
  <h3>Cheapest train — stops in the city</h3>
  <p>Tap a T-money card like the subway. Use it if you are staying around Hongik Univ. (Hongdae) or Gongdeok — the Express does not stop there.</p>
  <ul class="en-facts">
    <li><b>Time</b> about 59 min from Terminal 1 to Seoul Station (66 min from T2)</li>
    <li><b>Fare</b> KRW 4,750 from T1 · KRW 5,350 from T2 with a transport card</li>
    <li><b>Stops</b> Hongik Univ., Gongdeok, Gimpo Airport, Digital Media City and more</li>
    <li><b>Seats</b> No reservation — just tap and ride</li>
  </ul>
  {en_pills([("https://english.visitseoul.net/airport-to-seoul/1078", "official", "VisitSeoul airport guide"), ("https://english.visitkorea.or.kr/svc/contents/infoBscView.do?vcontsId=140663", "official", "T-money card guide")], with_plat=True)}
</article>'''

    limousine = f'''<article class="en-tip-card">
  <span class="tag tag-cat">Airport limousine bus</span>
  <h3>Door-to-hotel bus (K-Limousine)</h3>
  <p>K-Limousine routes stop near major hotels. Route 6701 runs to City Hall / Gwanghwamun, 6702 to Namsan / Dongdaemun, 6703 to Gangnam / COEX and 6705A to Jamsil / East Seoul — plus late-night N6701 and N6703.</p>
  <ul class="en-facts">
    <li><b>Boarding</b> ICN Terminal 1, 1st floor (outside arrivals) · Terminal 2, B1 bus terminal</li>
    <li><b>Luggage</b> Each adult ticket includes 2 checked bags, up to 40 kg in total</li>
    <li><b>Seats</b> First-come boarding — no seat reservation</li>
    <li><b>Traffic</b> Travel time depends on road traffic</li>
  </ul>
  {en_pills([("https://www.kkday.com/en-us/product/4052-airport-transfer-k-airport-limousine-bus-ticket-incheon-seoul", "kkday", "KKday K-Limousine ticket")], with_plat=True)}
</article>'''

    private_transfer = f'''<article class="en-tip-card">
  <span class="tag tag-cat">Private transfer</span>
  <h3>Pre-booked car to your door</h3>
  <p>Good with heavy luggage, small children or a late-night arrival. Compare the flat price for your group against the train fare before you book.</p>
  <ul class="en-facts">
    <li><b>Where</b> Driver meets you at the arrivals hall</li>
    <li><b>Price</b> Fixed per vehicle — depends on car size and area</li>
    <li><b>Book</b> Reserve online at least a day ahead in peak season</li>
  </ul>
  {en_pills([("https://www.trip.com/airport-transfers/", "trip", "Trip.com airport transfers"), ("https://www.klook.com/en-US/airport-transfers/city/13-seoul-airport/", "klook", "Klook Seoul transfers")], with_plat=True)}
</article>'''

    # ---- eSIM cards ----
    esim_cards = [
        en_deal_card("https://www.airalo.com/south-korea-esim", "official", "Airalo — South Korea eSIM", "South Korea eSIM plans from US$4.00 on Airalo's official store."),
        en_deal_card("https://saily.com/esim-south-korea/", "official", "Saily — South Korea eSIM", "Plans from US$3.99; Saily lists KT and SK Telecom (5G) and LG Uplus (4G)."),
        en_deal_card("https://yesim.app/", "official", "Yesim — eSIM for travellers", "Prepaid eSIM data plans; check the South Korea plan on the official site."),
        en_deal_card("https://www.gigsky.com/", "official", "GigSky — international eSIM", "Global and regional eSIM plans; see South Korea options on the official site."),
        en_deal_card("https://www.trip.com/things-to-do/experiences/southkorea-simcard/", "trip", "Trip.com — South Korea SIM cards & eSIM", "32 SIM and eSIM products, including a 5G eSIM and an SKT native eSIM with a 010 number."),
        en_deal_card("https://www.trip.com/guide/phone/esim-south-korea.html", "trip", "Trip.com — South Korea eSIM guide", "Plan types, data amounts and validity explained by Trip.com."),
    ]

    # ---- FAQ ----
    faq_html = "".join(
        f'''<details class="faq-item">
  <summary>{q}</summary>
  <div class="faq-answer"><p>{a_html}</p></div>
</details>'''
        for q, a_html, _ in EN_FAQ
    )
    faq_ld = {
        "@type": "FAQPage",
        "@id": EN_URL + "#faq",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a_text}}
            for q, _, a_text in EN_FAQ
        ],
    }

    title = "Korea Travel Deals & Promo Codes (Seoul, Busan, Jeju) | TravelCode"
    description = ("Verified Korea travel promo codes and official Seoul, Busan and Jeju tour, ticket and transit links from Klook, KKday and Trip.com — "
                   "AREX airport train, theme parks, eSIM and T-money tips. Checked 19 Dec 2026 (KST); real codes only.")
    jsonld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebPage",
                "@id": EN_URL + "#webpage",
                "url": EN_URL,
                "name": title,
                "description": description,
                "inLanguage": "en",
                "dateModified": EN_CHECKED,
                "datePublished": EN_CHECKED,
                "isPartOf": {"@type": "WebSite", "name": "TravelCode", "alternateName": "트래블코드", "url": BASE_URL},
                "about": {"@type": "Place", "name": "South Korea"},
                "publisher": {"@type": "Organization", "name": "TravelCode", "url": BASE_URL},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "TravelCode", "item": BASE_URL},
                    {"@type": "ListItem", "position": 2, "name": "Korea travel deals (English)", "item": EN_URL},
                ],
            },
            faq_ld,
        ],
    }

    body = f'''
<section class="hero en-hero" aria-labelledby="en-h1">
  <div class="wrap">
    <p class="hero-kicker">South Korea travel deals · Checked {esc(EN_CHECKED_LABEL)}</p>
    <h1 id="en-h1">Korea travel deals &amp; promo codes for visitors</h1>
    <p class="hero-desc">Verified promo codes and official <strong>Seoul, Busan and Jeju</strong> tour, ticket and transit links from <strong>Klook</strong>, <strong>KKday</strong> and <strong>Trip.com</strong> — the same English pages you see at checkout. No made-up codes, no hidden conditions.</p>
    <ul class="trust-chips">
      <li>5 verified promo codes</li>
      <li>Official Korea tour &amp; ticket pages</li>
      <li>AREX, eSIM &amp; T-money guide</li>
      <li>Checked 19 Dec 2026 (KST)</li>
    </ul>
    <div class="hero-actions">
      <a class="btn btn-primary" href="#codes">See verified promo codes ↓</a>
      <a class="btn" href="#cities">Seoul · Busan · Jeju ↓</a>
      <a class="btn" href="#airport">Airport transfer guide ↓</a>
      <a class="btn btn-ghost" href="#faq">FAQ ↓</a>
    </div>
  </div>
</section>

<section class="ota-grid-section" aria-label="Korea deals at a glance">
  <div class="wrap">
    <div class="ota-grid">
      <a class="ota-card" href="#codes">
        <div class="ota-card-top"><span class="ota-name"><span class="ota-mark" style="background:#ff5a1f" aria-hidden="true">K</span>Klook<span style="font-weight:600;font-size:12px;color:#8a99ab">English</span></span><span class="ota-count">3 verified codes</span></div>
        <p class="ota-label">Top verified code</p>
        <p class="ota-max">15%</p>
        <p class="ota-sub">15% tours &amp; activities · 10% tours · 10% train tickets (Korea trains)</p>
        <div class="ota-card-foot"><span class="ota-time"><span class="pulse" aria-hidden="true"></span>Checked {esc(EN_CHECKED)}</span><span class="ota-go">See codes →</span></div>
      </a>
      <a class="ota-card" href="#codes">
        <div class="ota-card-top"><span class="ota-name"><span class="ota-mark" style="background:#00a3a3" aria-hidden="true">K</span>KKday<span style="font-weight:600;font-size:12px;color:#8a99ab">English</span></span><span class="ota-count">2 verified codes</span></div>
        <p class="ota-label">Top verified code</p>
        <p class="ota-max">70%</p>
        <p class="ota-sub">Busan wellness code 26BTOWELL (up to USD 38 off) · 20% Busan spa code</p>
        <div class="ota-card-foot"><span class="ota-time"><span class="pulse" aria-hidden="true"></span>Checked {esc(EN_CHECKED)}</span><span class="ota-go">See codes →</span></div>
      </a>
      <a class="ota-card" href="#trip">
        <div class="ota-card-top"><span class="ota-name"><span class="ota-mark" style="background:#2f6fed" aria-hidden="true">T</span>Trip.com<span style="font-weight:600;font-size:12px;color:#8a99ab">English</span></span><span class="ota-count">Korea pages</span></div>
        <p class="ota-label">Official pages</p>
        <p class="ota-max" style="font-size:30px">Tours</p>
        <p class="ota-sub">Tours, Seoul hotels, SIM/eSIM and airport transfers</p>
        <div class="ota-card-foot"><span class="ota-time"><span class="pulse" aria-hidden="true"></span>Checked {esc(EN_CHECKED)}</span><span class="ota-go">See pages →</span></div>
      </a>
      <a class="ota-card" href="#cities">
        <div class="ota-card-top"><span class="ota-name"><span class="ota-mark" style="background:#e0398a" aria-hidden="true">S</span>Seoul<span style="font-weight:600;font-size:12px;color:#8a99ab">City guide</span></span><span class="ota-count">Tickets &amp; passes</span></div>
        <p class="ota-label">Things to do</p>
        <p class="ota-max" style="font-size:30px">Seoul</p>
        <p class="ota-sub">Lotte World, N Seoul Tower, Discover Seoul Pass, DMZ tour</p>
        <div class="ota-card-foot"><span class="ota-time"><span class="pulse" aria-hidden="true"></span>by city</span><span class="ota-go">See picks →</span></div>
      </a>
      <a class="ota-card" href="#cities">
        <div class="ota-card-top"><span class="ota-name"><span class="ota-mark" style="background:#1f6feb" aria-hidden="true">B</span>Busan<span style="font-weight:600;font-size:12px;color:#8a99ab">City guide</span></span><span class="ota-count">Tickets &amp; passes</span></div>
        <p class="ota-label">Things to do</p>
        <p class="ota-max" style="font-size:30px">Busan</p>
        <p class="ota-sub">Visit Busan Pass, Haeundae Sky Capsule, wellness codes</p>
        <div class="ota-card-foot"><span class="ota-time"><span class="pulse" aria-hidden="true"></span>by city</span><span class="ota-go">See picks →</span></div>
      </a>
      <a class="ota-card" href="#airport">
        <div class="ota-card-top"><span class="ota-name"><span class="ota-mark" style="background:#0d9f6e" aria-hidden="true">G</span>Airport &amp; eSIM<span style="font-weight:600;font-size:12px;color:#8a99ab">Guide</span></span><span class="ota-count">Travel guide</span></div>
        <p class="ota-label">Getting around</p>
        <p class="ota-max" style="font-size:30px">AREX</p>
        <p class="ota-sub">Airport train vs limousine bus, eSIM tips, T-money &amp; WOWPASS</p>
        <div class="ota-card-foot"><span class="ota-time"><span class="pulse" aria-hidden="true"></span>guide</span><span class="ota-go">Read guide →</span></div>
      </a>
    </div>
  </div>
</section>

<section class="section" id="codes">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="section-kicker">Live promo codes · checked 19 Dec 2026 (KST)</p>
        <h2 class="section-title">Verified Korea promo codes</h2>
        <p class="section-desc">Only codes we could read on Klook and KKday's official English pages for South Korea today. Codes are limited and first-come, first-served — confirm the discount on the checkout page.</p>
      </div>
    </div>
    <div class="code-list">{''.join(code_cards)}</div>
    <div class="callout" style="margin-top:16px">
      <span class="callout-title">Why these five — and only these</span>
      <p>We list a code only after seeing it on the brand's official English page for South Korea on the check date. Affiliate-only codes and codes copied from Korean-language (KRW checkout) pages are left out. For the current list, see {en_a(klook_deals, "Klook's South Korea promo code page", "en-inline-link")} and {en_a(kkday_wellness, "KKday's Busan wellness page", "en-inline-link")}.</p>
    </div>
  </div>
</section>

<section class="section" id="klook">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="section-kicker">Klook · English pages</p>
        <h2 class="section-title">Klook Korea: tours, tickets &amp; passes</h2>
        <p class="section-desc">Official Klook pages for South Korea in English. Apply a code above at checkout.</p>
      </div>
      <a class="section-link" href="#codes">Verified codes ↑</a>
    </div>
    <div class="en-link-grid">{''.join(klook_cards)}</div>
  </div>
</section>

<section class="section" id="kkday">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="section-kicker">KKday · English pages</p>
        <h2 class="section-title">KKday Korea: attraction tickets &amp; tours</h2>
        <p class="section-desc">Official KKday en-us pages for Seoul, Busan and Jeju. Foreign-visitor tickets on KKday require your passport at the gate.</p>
      </div>
      <a class="section-link" href="#codes">Verified codes ↑</a>
    </div>
    <div class="en-link-grid">{''.join(kkday_cards)}</div>
  </div>
</section>

<section class="section" id="trip">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="section-kicker">Trip.com · English pages</p>
        <h2 class="section-title">Trip.com Korea: tours, hotels &amp; SIM cards</h2>
        <p class="section-desc">Official Trip.com pages for South Korea — tours and tickets, Seoul hotels, airport transfers and Korea eSIM/SIM plans.</p>
      </div>
    </div>
    <div class="en-link-grid">{''.join(trip_cards)}</div>
  </div>
</section>

<section class="section" id="cities">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="section-kicker">By city</p>
        <h2 class="section-title">Seoul · Busan · Jeju — what to book first</h2>
        <p class="section-desc">The tickets most visitors book, with every brand side by side so you can compare the final price on each.</p>
      </div>
    </div>
    <div class="en-city-grid">
      {seoul_card}
      {busan_card}
      {jeju_card}
    </div>
  </div>
</section>

<section class="section" id="airport">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="section-kicker">Incheon Airport → Seoul</p>
        <h2 class="section-title">AREX vs airport limousine vs private transfer</h2>
        <p class="section-desc">Pick by where you are staying: Seoul Station (Express), Hongdae or Gongdeok (all-stop train), a hotel door (limousine bus), or your own car.</p>
      </div>
    </div>
    <div class="en-tip-grid">
      {arex_express}
      {arex_allstop}
      {limousine}
      {private_transfer}
    </div>
    <p class="en-source">Fares and times: {en_a("https://www.airportrailroad.com/train/express/introduce", "AREX official Express page", "en-inline-link")}, {en_a("https://english.visitseoul.net/airport-to-seoul/1078", "VisitSeoul's Airport to City guide", "en-inline-link")} and KKday's AREX / K-Limousine product pages, checked 19 Dec 2026. Fares can change — check the official timetable before you travel.</p>
  </div>
</section>

<section class="section" id="esim">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="section-kicker">Korea eSIM &amp; internet</p>
        <h2 class="section-title">Korea eSIM: what to know before you buy</h2>
        <p class="section-desc">Most travel eSIMs work well in Korea — the catch is whether you need a Korean phone number.</p>
      </div>
    </div>
    <div class="guide-card">
      <h3>Before you buy a Korea eSIM</h3>
      <div class="guide-checks">
        <div class="guide-check"><strong>Most travel eSIMs are data-only</strong><span>Airalo, Saily, Yesim and GigSky sell data plans without a Korean phone number — no local calls or SMS.</span></div>
        <div class="guide-check"><strong>Need a Korean phone number?</strong><span>Choose a "native" SIM or eSIM that explicitly includes a 010 number and SMS — for example, SKT native eSIM plans sold on Trip.com. Some Korean apps and booking steps ask for a local number.</span></div>
        <div class="guide-check"><strong>Check your phone first</strong><span>Your phone must be carrier-unlocked and eSIM-compatible. Install the eSIM on Wi-Fi before you fly, then turn on data roaming for that line on arrival.</span></div>
        <div class="guide-check"><strong>Keep your home SIM active</strong><span>Leave your usual line on for bank and OTP texts, and set the travel eSIM as the data line.</span></div>
        <div class="guide-check"><strong>Networks in Korea</strong><span>Saily lists KT and SK Telecom (5G) and LG Uplus (4G). Trip.com's Korea eSIM plans list LG U+ and SK Telecom as operators.</span></div>
        <div class="guide-check"><strong>Check fair use</strong><span>"Unlimited" plans often have hotspot or speed limits — read the plan details before buying.</span></div>
      </div>
    </div>
    <div class="en-link-grid" style="margin-top:12px">{''.join(esim_cards)}</div>
    <p class="en-source">Airalo, Saily, Yesim and GigSky links go to official pages and are not affiliate links. Trip.com links are affiliate links.</p>
  </div>
</section>

<section class="section" id="money">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="section-kicker">Money &amp; transit cards</p>
        <h2 class="section-title">T-money vs WOWPASS: paying and getting around</h2>
        <p class="section-desc">One is a transit card you top up with cash; the other is a prepaid card that also does currency exchange and T-money.</p>
      </div>
    </div>
    <div class="en-tip-grid">
      <article class="en-tip-card">
        <span class="tag tag-cat">T-money</span>
        <h3>Reloadable transit card</h3>
        <p>The simplest way to ride the subway and city buses. Tap on boarding and get a transfer discount within 30 minutes (up to 1 hour between 21:00 and 07:00).</p>
        <ul class="en-facts">
          <li><b>Buy</b> Convenience stores (GS25, CU, 7-Eleven, etc.) or subway station information centres — KRW 3,000–5,000</li>
          <li><b>Top up</b> Cash in KRW 1,000 units at convenience stores and station machines</li>
          <li><b>Use on</b> Seoul subway, city buses and the all-stop AREX train — not the AREX Express</li>
          <li><b>Refund</b> Leftover balance at card sales locations — KRW 500 fee; the card price is not refunded. Over KRW 50,000 only at T-money Town near Seoul Station Exit 10</li>
        </ul>
        {en_pills([("https://english.visitkorea.or.kr/svc/contents/infoBscView.do?vcontsId=140663", "official", "VisitKorea transportation cards"), ("https://tmoney.co.kr/aeb/biz/bridge/foreignTravel.dev", "official", "T-money Travel Card (KRW 4,000)")], with_plat=True)}
      </article>
      <article class="en-tip-card">
        <span class="tag tag-cat">WOWPASS</span>
        <h3>Exchange + prepaid card + T-money</h3>
        <p>An all-in-one card for visitors, issued and topped up at kiosks in subway stations, hotels and convenience stores. Use it as a prepaid card for payments and as a T-money transit card.</p>
        <ul class="en-facts">
          <li><b>Top up</b> Exchange 16 currencies at a kiosk, or top up by card or e-wallet in the app</li>
          <li><b>Pay</b> Card merchants across Korea — no foreign transaction fee per WOWPASS</li>
          <li><b>Withdraw</b> Remaining balance in KRW cash at kiosks — up to KRW 100,000 per withdrawal, KRW 1,000 fee</li>
          <li><b>Transit</b> Works as a T-money transportation card; check the balance in the app</li>
        </ul>
        {en_pills([("https://wowpass.io/?lang=en_US", "official", "WOWPASS official (English)"), ("https://tmoney.co.kr/aeb/biz/bridge/foreignTravel.dev", "official", "T-money Travel Card + (with WOWPASS)")], with_plat=True)}
      </article>
    </div>
    <p class="en-source">T-money terms: {en_a("https://english.visitkorea.or.kr/svc/contents/infoBscView.do?vcontsId=140663", "VisitKorea's Transportation Cards guide", "en-inline-link")} and {en_a("https://tmoney.co.kr/aeb/biz/bridge/foreignTravel.dev", "T-money Travel Card page", "en-inline-link")}. WOWPASS terms: {en_a("https://wowpass.io/?lang=en_US", "wowpass.io", "en-inline-link")}. Checked 19 Dec 2026.</p>
  </div>
</section>

<section class="section" id="faq">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="section-kicker">FAQ</p>
        <h2 class="section-title">Korea travel questions, answered</h2>
        <p class="section-desc">AREX vs limousine, Klook vs KKday, eSIM tips, T-money vs WOWPASS and more.</p>
      </div>
    </div>
    <div class="faq-list">{faq_html}</div>
  </div>
</section>

<section class="section" aria-labelledby="en-how">
  <div class="wrap">
    <div class="callout">
      <span class="callout-title" id="en-how">How TravelCode checks deals</span>
      <p>Every code on this page was read on the official English page named in its Source line on 19 Dec 2026 (KST), and the conditions are printed in full. When a code stops working or a promotion ends, it is removed at the next check. Prices and terms always come from Klook, KKday or Trip.com and are final on their checkout pages. <a class="en-inline-link" href="../index.html" hreflang="ko" lang="ko">트래블코드 (the Korean site)</a> covers Korea-market deals separately.</p>
    </div>
  </div>
</section>
'''
    return html_page_en(title, description, body, jsonld)


def html_page_en(title, description, body, jsonld=None):
    canonical = EN_URL
    og_img = BASE_URL + "assets/og.png"
    ld = ""
    if jsonld:
        ld = '<script type="application/ld+json">' + json.dumps(jsonld, ensure_ascii=False) + "</script>"
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{esc(canonical)}">
<link rel="alternate" hreflang="en" href="{esc(canonical)}">
<link rel="alternate" hreflang="ko" href="{esc(BASE_URL)}">
<link rel="alternate" hreflang="x-default" href="{esc(BASE_URL)}">
<meta name="theme-color" content="#1f6feb">
<meta property="og:type" content="website">
<meta property="og:site_name" content="TravelCode">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{esc(canonical)}">
<meta property="og:image" content="{esc(og_img)}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="en_US">
<meta property="og:locale:alternate" content="ko_KR">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(description)}">
<meta name="twitter:image" content="{esc(og_img)}">
<link rel="icon" type="image/svg+xml" href="../favicon.svg">
<link rel="apple-touch-icon" href="../assets/apple-touch-icon.png">
<link rel="stylesheet" href="../assets/style.css?v={ASSET_VER}">
{ld}
{TP_SCRIPT}
</head>
<body>
<a class="skip-link" href="#main-content">Skip to content ↓</a>
{en_header_html()}
<main id="main-content">
{body}
</main>
{en_footer_html()}
<script src="../assets/app.js?v={ASSET_VER}"></script>
</body>
</html>'''


# ----------------------------------------------------------------------------
# assets / static files / og image
# ----------------------------------------------------------------------------
def make_og_images():
    try:
        from PIL import Image, ImageDraw, ImageFont
    except Exception as exc:
        print("PIL unavailable, skip og image:", exc)
        return
    font_path = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"
    if not os.path.exists(font_path):
        print("Korean font not found, skip og image")
        return

    def F(size):
        return ImageFont.truetype(font_path, size)

    W, H = 1200, 630
    img = Image.new("RGB", (W, H), "#ffffff")
    d = ImageDraw.Draw(img)
    # top gradient bar
    for x in range(W):
        t = x / W
        r = int(0x1f + (0x0d - 0x1f) * t)
        g = int(0x6f + (0x9f - 0x6f) * t)
        b = int(0xeb + (0x6e - 0xeb) * t)
        d.line([(x, 0), (x, 14)], fill=(r, g, b))
    # soft blobs
    d.ellipse([880, -180, 1380, 320], fill="#eff6ff")
    d.ellipse([-160, 420, 340, 900], fill="#ecfaf4")
    # logo tile
    for y in range(72, 144):
        t = (y - 72) / 72
        r = int(0x1f + (0x0d - 0x1f) * t); g = int(0x6f + (0x9f - 0x6f) * t); b = int(0xeb + (0x6e - 0xeb) * t)
        d.line([(72, y), (144, y)], fill=(r, g, b))
    d.rounded_rectangle([72, 72, 144, 144], radius=18, fill="#1f6feb")
    d.ellipse([90, 90, 126, 126], outline="#ffffff", width=5)
    d.text((92, 136), "%", font=F(70), fill="#ffffff")
    d.text((162, 82), "트래블코드", font=F(36), fill="#0d1b2a", stroke_width=1, stroke_fill="#0d1b2a")
    d.text((340, 94), "TravelCode", font=F(22), fill="#63758a")
    d.text((72, 200), "지금 되는 할인코드만.", font=F(78), fill="#0d1b2a", stroke_width=2, stroke_fill="#0d1b2a")
    d.rectangle([72, 318, 660, 338], fill="#bfeedd")
    d.text((72, 368), "트립닷컴 · 클룩 · KKday · 아고다 · 부킹닷컴 · 익스피디아 · 호텔스닷컴 · 알리", font=F(25), fill="#26384d")
    d.text((72, 414), "공식 페이지에서 직접 확인한 살아있는 코드만 · 숨은 조건 100% 공개", font=F(24), fill="#63758a")
    # chips
    chips = ["✓ 2026-12-18 확인", "✓ 만료·낚시 쿠폰 제로", "✓ 할인 계산기"]
    x = 72
    for c in chips:
        w = d.textlength(c, font=F(20)) + 32
        d.rounded_rectangle([x, 492, x + w, 540], radius=24, fill="#f1f7ff" if "확인" in c else "#eaf8f2", outline="#d7e5ff" if "확인" in c else "#c9eedd", width=2)
        d.text((x + 16, 503), c, font=F(20), fill="#1558c4" if "확인" in c else "#0a7f58")
        x += w + 12
    d.text((72, 578), "smartstaylog.github.io/travelcode", font=F(18), fill="#94a2b3")
    img.save(os.path.join(OUT, "assets", "og.png"), optimize=True)

    # apple touch icon
    icon = Image.new("RGB", (180, 180), "#1f6feb")
    di = ImageDraw.Draw(icon)
    for y in range(180):
        t = y / 180
        r = int(0x1f + (0x0d - 0x1f) * t); g = int(0x6f + (0x9f - 0x6f) * t); b = int(0xeb + (0x6e - 0xeb) * t)
        di.line([(0, y), (180, y)], fill=(r, g, b))
    di.rounded_rectangle([22, 22, 158, 158], radius=30, fill="#ffffff")
    di.text((56, 46), "%", font=F(104), fill="#1f6feb", stroke_width=2, stroke_fill="#0d9f6e")
    icon.save(os.path.join(OUT, "assets", "apple-touch-icon.png"), optimize=True)


def write_static():
    with open(os.path.join(OUT, "assets", "logo.svg"), "w", encoding="utf-8") as f:
        f.write(LOGO_SVG)
    with open(os.path.join(OUT, "favicon.svg"), "w", encoding="utf-8") as f:
        f.write(LOGO_SVG)
    shutil.copyfile(os.path.join(HERE, "assets", "style.css"), os.path.join(OUT, "assets", "style.css"))
    shutil.copyfile(os.path.join(HERE, "assets", "app.js"), os.path.join(OUT, "assets", "app.js"))
    make_og_images()

    # sitemap
    urls = [("", "1.0"), ("en/", "0.9")] + [(k + "/", "0.9") for k in OTA_ORDER] + [("about/", "0.6")]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for path, prio in urls:
        block = f'  <url><loc>{BASE_URL}{path}</loc><lastmod>{D.UPDATED}</lastmod><changefreq>daily</changefreq><priority>{prio}</priority>'
        if path in ("", "en/"):
            block += (f'\n    <xhtml:link rel="alternate" hreflang="ko" href="{BASE_URL}"/>'
                      f'\n    <xhtml:link rel="alternate" hreflang="en" href="{BASE_URL}en/"/>'
                      f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE_URL}"/>')
        block += "</url>"
        sm.append(block)
    sm.append("</urlset>")
    with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(sm) + "\n")

    with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}sitemap.xml\n")

    with open(os.path.join(OUT, ".nojekyll"), "w", encoding="utf-8") as f:
        f.write("")

    readme = """# 트래블코드 (TravelCode)

매일 직접 확인한 여행 할인코드·쿠폰 포털 — 트립닷컴 · 클룩 · KKday · 아고다 · 부킹닷컴

- 라이브: https://smartstaylog.github.io/travelcode/
- 정적 사이트(HTML/CSS/JS) — 현재는 `smartstaylog/smartstaylog.github.io` 저장소의 `travelcode/` 폴더로 배포됩니다. (GitHub 연결 권한상 새 저장소 생성이 막혀 있어 동일 URL로 먼저 배포; 별도 `travelcode` 저장소를 만들면 이 폴더 내용을 그대로 루트에 push하면 됩니다)
- 모든 페이지는 상대경로로 연결되어 있어 개인 도메인을 연결해도 그대로 동작합니다. (canonical/og:url/sitemap만 새 주소로 바꾸면 됨)

## 구조

- `index.html` — 메인 허브 (히어로 · OTA 카드 · 할인 계산기 · 최근 확인한 코드 · 4가지 약속)
- `trip/`, `klook/`, `kkday/`, `agoda/`, `booking/` — 여행사별 상세 (요약 바 · 계산기 · 코드 카드 · EXPIRED · 카드사 비교 · GUIDE · FAQ)
- `about/` — 서비스 소개 · 3대 운영 원칙 · 4단계 검증 프로세스
- `en/` — 한국을 찾는 외국인 여행객용 영문 페이지(Klook·KKday·Trip.com 영문 공식 코드·공식 페이지, AREX·eSIM·T-money/WOWPASS 안내, 상단 KR/EN 전환)
- `assets/data.js` — 계산기·제휴 설정 데이터 (자동 생성)
- `assets/app.js` — 코드 복사 · 카테고리 필터 · 공유 · 할인 계산기 (STEP 1 할인코드 + STEP 2 결제수단 조합)
- `assets/style.css` — 디자인 토큰 (화이트 + 블루/에메랄드)
- `tools/data.py` · `tools/build.py` — 데이터 원본과 페이지 생성 스크립트

## 제휴 링크 교체 방법

- **트립닷컴**: `tools/data.py`의 `TRIP_ALLIANCE_ID` / `TRIP_SID` / `TRIP_SUB1_PREFIX` 값을 바꾸고 `python3 tools/build.py` 실행.
- **클룩 · KKday**: Travelpayouts(계정 825212, source 620187)의 `tp.media/r` 리다이렉트 규칙으로 `final_url()`·`tp_aff()`가 모든 klook.com·kkday.com 목적지 URL을 자동 변환합니다(`TP_AFFILIATES`의 campaign_id·p·sub_id).
- **영문 `/en/` 페이지**: 같은 Travelpayouts 규칙에 `sub_id`만 `travelcode-en-klook` / `travelcode-en-kkday`로 다른 `TP_AFFILIATES_EN`·`tp_aff_en()`을 쓰고, 트립닷컴은 `trip_aff_en()`으로 `trip_sub1=travelcode-en`을 붙입니다(`aff_en()`이 도메인별로 자동 분기).
- **아고다 · 부킹닷컴**: `assets/data.js`의 `affiliate` 객체에 `partnerId`가 준비되어 있고, 각 OTA 데이터의 `url`을 제휴 링크로 바꾼 뒤 `tools/build.py` 실행 (각 코드의 `url`은 `tools/data.py`에서 관리).
- 제휴 파라미터가 붙은 링크에는 `rel="sponsored nofollow noopener"`가 자동 부착됩니다.

## 갱신 방법

1. `tools/data.py`의 코드·조건·`UPDATED` 갱신
2. `python3 tools/build.py` → 이 저장소 루트에 정적 파일 재생성
3. 커밋·푸시 → GitHub Pages 자동 반영

## 고지

트래블코드는 트립닷컴 파트너스와 Travelpayouts(클룩·KKday) 제휴 프로그램에 참여하고 있습니다. 모든 정보는 공식 페이지에서 확인한 시점 기준이며, 최종 조건은 예약·결제 화면과 공식 약관이 기준입니다.
"""
    with open(os.path.join(OUT, "README.md"), "w", encoding="utf-8") as f:
        f.write(readme)


def write(rel, content):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", rel, f"({len(content):,} chars)")


def main():
    # OUT 재생성 (tools 폴더는 나중에 복사)
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)

    # EXPIRED_BY_OTA — data.py에서 각 항목에 기록한 ota 키로 분류
    D.EXPIRED_BY_OTA = {k: [x for x in D.EXPIRED if x.get("ota") == k] for k in OTA_ORDER}
    unmatched = [x.get("title") for x in D.EXPIRED if x.get("ota") not in OTA_ORDER]
    if unmatched:
        print("WARN unmatched expired:", unmatched)

    write_static()
    write("assets/data.js", build_data_js())
    write("index.html", home_page())
    for k in OTA_ORDER:
        write(f"{k}/index.html", ota_page(k))
    write("about/index.html", about_page())
    write("en/index.html", en_page())
    write("404.html", html_page("페이지를 찾을 수 없습니다 | 트래블코드", "요청하신 페이지를 찾을 수 없습니다.", "404.html", NOT_FOUND_BODY, "/travelcode/", "404"))
    # tools 복사 (재빌드용)
    os.makedirs(os.path.join(OUT, "tools"), exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "data.py"), os.path.join(OUT, "tools", "data.py"))
    shutil.copyfile(os.path.join(HERE, "build.py"), os.path.join(OUT, "tools", "build.py"))
    os.makedirs(os.path.join(OUT, "tools", "assets"), exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "assets", "style.css"), os.path.join(OUT, "tools", "assets", "style.css"))
    shutil.copyfile(os.path.join(HERE, "assets", "app.js"), os.path.join(OUT, "tools", "assets", "app.js"))
    # 요약 출력
    for k in OTA_ORDER:
        total, codes, others = ota_counts(k)
        print(f"{k}: valid={total} (codes={codes}, others={others}) expired={len(D.EXPIRED_BY_OTA[k])} calc={len([e for e in D.ENTRIES if e['ota']==k and e.get('calc')])}")


if __name__ == "__main__":
    main()
