# -*- coding: utf-8 -*-
"""트래블코드 데이터셋 — 2026-12-18 공식 페이지 조사 + 2026-12-22·2026-12-23·2026-12-24·2026-12-25·2026-12-26·2026-12-27·2026-12-28·2026-12-29·2026-12-30·2026-12-31·2027-01-01·2027-01-02 공식 페이지 재확인 결과 기반.
   모든 항목은 조사 원문(트립닷컴 / 클룩·KKday·아고다·부킹닷컴)에 기록된 값만 사용합니다.
"""

UPDATED = "2027-01-02"
VERIFIED = "2027-01-02"
TRIP_VERIFIED_DT = "2027-01-02T03:40:00+09:00"
OTHER_VERIFIED_DT = "2027-01-02T03:40:00+09:00"
RATE_KRW_PER_USD = 1346  # 조사 원문에 표시된 원화 환산액 기준(USD 10 ≈ 13,459원)

TRIP_ALLIANCE_ID = "11714396"
TRIP_SID = "338332849"
TRIP_SUB1_PREFIX = "travelcode-"

CAT_LABELS = {
    "hotel": "호텔·숙소", "flight": "항공권", "activity": "투어·액티비티",
    "transport": "교통·패스", "car": "렌터카", "airport": "공항픽업·샌딩",
    "insurance": "여행자보험", "package": "항공+호텔", "all": "전 상품",
}

REGION_LABELS = {
    "japan": "일본", "thailand": "태국", "vietnam": "베트남", "indonesia": "인도네시아(발리)",
    "china": "중국", "taiwan": "대만", "singapore": "싱가포르", "malaysia": "말레이시아",
    "hongkong": "홍콩", "macau": "마카오", "philippines": "필리핀", "australia": "호주",
    "usa": "미국", "switzerland": "스위스", "europe": "유럽", "korea": "국내(한국)",
}

DESTS = [
    ("", "선택 안 함 — 전 지역 공통 코드만"),
    ("japan", "일본"), ("thailand", "태국"), ("vietnam", "베트남"), ("indonesia", "인도네시아(발리)"),
    ("china", "중국"), ("taiwan", "대만"), ("singapore", "싱가포르"), ("malaysia", "말레이시아"),
    ("hongkong", "홍콩"), ("macau", "마카오"), ("philippines", "필리핀"), ("australia", "호주"),
    ("usa", "미국"), ("switzerland", "스위스"), ("europe", "유럽(프랑스·독일 등)"), ("korea", "국내(한국)"),
]

CARDS = ["신한카드", "KB국민카드", "삼성카드", "현대카드", "우리카드", "하나카드", "롯데카드", "NH농협카드", "BC카드", "마스터카드", "Visa", "유니온페이"]

OTAS = {
    "trip": {
        "key": "trip", "name": "트립닷컴", "en": "Trip.com", "path": "trip/",
        "brand_color": "#2f6fed", "initial": "T",
        "tagline": "반값 캠페인 · 카드사 코드 · 지역 한정 쿠폰",
        "home": "https://kr.trip.com/",
        "max_discount": "50%", "max_discount_note": "항공·호텔 최대 50% · 금요일 티켓 1+1 신년 회차",
        "verified_dt": TRIP_VERIFIED_DT,
        "cta_hotel": ("트립닷컴 호텔 검색 →", "https://kr.trip.com/hotels/?sub=trip-home-hotel"),
        "cta_flight": ("항공권 검색 →", "https://kr.trip.com/flights/?sub=trip-home-flight"),
        "cta_deals": ("전체 프로모션 보기 →", "https://kr.trip.com/sale/deals/?locale=ko-KR&sub=trip-home-deals"),
        "h1": "트립닷컴 할인코드·프로모션 총정리",
        "h1_date": "1월",
        "seo_title": "1월 트립닷컴 할인코드·프로모션 총정리 | 트래블코드",
        "description": "2027년 1월 2일 kr.trip.com 공식 페이지에서 직접 확인한 트립닷컴 할인코드와 프로모션. 오늘(1/2 토)은 「매주 금요일 티켓 1+1」 신년 회차 주말 진행(~1/3 23:59) — 1+1 판매는 1/1 00:00 시작·지정 테마파크 90% 할인은 1/1 낮 12시 회차·당일투어 반값(매주 목)·eSIM 50%(매주 수), 다음 정기 회차는 1/8(금). 1/3(일) 23:59 마감 D-1: 트리니티항공 얼리버드 라이브(쿠폰 5종)·국제선 인기 노선 빅세일·전라·충청 위클리 숙박 대전·조선호텔 브랜드위크. KB국민카드 2027 정식 연장 확인 — KB 공식 이벤트 페이지 기준 호텔 6% KBTPH8·항공 3% KBTP3·액티비티 4% KBTP4(USD·ID당 최대 10회·2027-01-01~12-31). NH농협 NHTRIP6/3/4는 공식 페이지 지난 이벤트로 종료, 신한카드는 공식 페이지 확인(예약 ~2027-01-31, 호텔 7%·항공 10%·액티비티 3%). 요즘은 다 트립이야(~2027-01-24)·시드니(~2027-02-14)·렌터카 8% TRIPCAR8(~2027-06-30)·삼성·BC·Visa 카드사 코드를 복사 한 번으로, 통화·최소 결제·한도까지 전부 공개합니다.",
        "currency_callout": "카드사 할인코드 가운데 <strong>신한카드·KB국민카드·Visa는 USD 결제 조건</strong>이고, <strong>삼성카드·BC카드는 KRW 결제 조건</strong>입니다. 신한카드 액티비티 3%는 공식 안내상 <strong>KRW 결제</strong> 기준입니다. 우리카드는 호텔은 모든 통화, 항공·액티비티는 USD 결제 조건입니다. 반값 캠페인·지역 쿠폰은 <strong>KRW 결제 조건</strong>입니다. 결제 화면에서 통화를 맞추지 않으면 코드가 적용되지 않습니다. (12/31 마감한 마스터카드·BC 7%·KB국민 Visa 코드는 EXPIRED. KB국민카드는 2027-01-01~12-31 정식 연장 확인(KBTPH8·KBTP3·KBTP4, 일부 제3자 KBTPH6 표기 주의). NH농협 NHTRIP은 공식 페이지 지난 이벤트로 종료. KB 공식 페이지는 앱 예약 제외를 안내해 웹 전용 링크 결제를 권장합니다.)",
        "calc_note": "항공 코드는 세금·유류할증료를 제외한 순수 운임 기준으로 할인이 계산됩니다. 쿠폰 받기형(반값·지역)은 앱에서 선착순으로 쿠폰을 받아야 적용됩니다.",
    },
    "klook": {
        "key": "klook", "name": "클룩", "en": "Klook", "path": "klook/",
        "brand_color": "#ff5a1f", "initial": "K",
        "tagline": "렌터카·헝친·일본 투어 코드 · 카드사 쿠폰코드",
        "home": "https://www.klook.com/ko/",
        "max_discount": "30%", "max_discount_note": "렌터카 30% · 신한 SOL트립앤샵 30% · 헝친 최대 USD 24",
        "verified_dt": OTHER_VERIFIED_DT,
        "cta_hotel": ("클룩 호텔 검색 →", "https://www.klook.com/ko/hotels/"),
        "cta_flight": ("클룩 투어·액티비티 →", "https://www.klook.com/ko/"),
        "cta_deals": ("쿠폰센터 전체 보기 →", "https://www.klook.com/ko/deals/"),
        "h1": "클룩 할인코드·쿠폰코드 총정리",
        "h1_date": "1월",
        "seo_title": "1월 클룩 할인코드·쿠폰코드 총정리 | 트래블코드",
        "description": "2027년 1월 2일 클룩 쿠폰센터 공식 페이지에서 확인한 클룩 할인코드와 결제수단(카드사) 쿠폰코드. 유로카 렌터카 30%(~2027-01-08)·대만 지항 렌터카 30%(~2027-01-11)·헝친 명소(HQATT24)·헝친 호텔(HQHOTEL24)(~2027-02-14)·일본 선택 투어·활동 10%(~2027-02-16)·다카야마 패스 3,000엔·JR 수하물 배송·가고시마 신칸센 코드, 신한 SOL트립앤샵 30%·삼성 Visa 카드 코드(~2027-01-31), USS 가격 인하. 12/31 23:59로 종료된 여행자보험 30%·한국 열차 10%·투어 10%·워터젯 페리 5%·우리카드·KB 트래블러스 체크·유니온페이·KB국민 마스터 코드는 EXPIRED로 옮겼습니다. 발리 아융강 급류 래프팅 ₩32,000 특가는 카운트다운 종료 시점이 지나 [미확인] — 대안 Pelago 우붓 픽업 포함 KRW 38,100~. 클룩 카드 프로모션 공식 URL(kbtravelall2027·shinhanvisa2612)은 비인증 curl HTTP 403 차단으로 오늘도 공식 본문 미확인. 제3자 1/1 검증분에는 우리 Visa WRVISA3010(전상품 $100↑ 20%·최대 $30·~1/31), 카카오페이 WNNWKKP27JAN(12만↑ 2%·최대 3,000원·~1/31)·WNNWKKP27HOTJAN(호텔 50만↑ 5%·최대 5만 원·~1/11 09:59)가 추가로 보이며, KB국민 트래블러스 체크 KOOKMIN*·홍콩/마카오 에디션도 제3자 표기 — 모두 결제창 재확인 필요. 삼성 Visa SSVISAHOT20은 최소 결제 금액(약 46.7만 원)과 배너($150) 표기가 달라 유의.",
        "currency_callout": "클룩 결제수단(카드사) 쿠폰코드는 대부분 <strong>USD(미화) 결제 시에만</strong> 적용되고 <strong>'나중에 결제' 예약 불가</strong>입니다. 일반 쿠폰코드는 다른 쿠폰코드와 함께 쓸 수 있지만 <strong>타 결제 쿠폰과는 중복 불가</strong>이며, 취득한 쿠폰은 계정당 1회 사용이 일반적입니다. 쿠폰 만료 시각은 홍콩시간(HKT) 23:59 기준이라 한국 시간(KST)으로 다음 날 00:59로 표시될 수 있습니다.",
        "calc_note": "상품별 한정 코드(특정 입장권·호텔 등)는 계산기에서 제외됩니다. USD 결제 조건 카드 쿠폰은 통화를 USD로 선택했을 때만 계산됩니다.",
    },
    "kkday": {
        "key": "kkday", "name": "KKday", "en": "KKday", "path": "kkday/",
        "brand_color": "#00a3a3", "initial": "K",
        "tagline": "KKday×롯데카드 1월 캐시백 · 간사이 조이패스 [1+1]",
        "home": "https://www.kkday.com/ko/",
        "max_discount": "52%", "max_discount_note": "간사이 조이패스 [1+1] 52% OFF · 롯데카드 9만 원 캐시백",
        "verified_dt": OTHER_VERIFIED_DT,
        "cta_hotel": ("KKday 체험·투어 보기 →", "https://www.kkday.com/ko/"),
        "cta_flight": ("이 달의 쿠폰팩 →", "https://www.kkday.com/ko/promo/couponpack"),
        "cta_deals": ("KKday×롯데카드 1월 행사 →", "https://www.kkday.com/ko/promo/lottecard"),
        "h1": "KKday 할인코드·쿠폰팩 총정리",
        "h1_date": "1월",
        "seo_title": "1월 KKday 할인코드·쿠폰팩 총정리 | 트래블코드",
        "description": "2027년 1월 2일 KKday 공식 페이지에서 확인한 KKday 할인코드·카드 혜택. KKday × 롯데카드 1월 행사(2027-01-01~01-31) — LOCA LIKIT 1.5/2.0·일반, 디지로카 Las Vegas/London으로 10만 원 이상 이용 시 9만 원 캐시백(직전 6개월 무실적·응모·선택동의 4종 필수, 2027-02-26 지급), 리볼빙 1만 원 추가·해외 가맹점 추가 캐시백·멤버십 구독 최대 3만 원 할인. 간사이 조이패스 [1+1] 3개 시설 옵션 ₩17,607(52% OFF·2장 총 ₩35,214·환불 불가)도 계속. 12월 쿠폰팩(신규회원 5%·연말선물 5~8%·어트랙션 50%)과 현대·신한·우리카드 12월 캐시백은 12/31 23:59로 종료해 EXPIRED로 옮겼습니다. 제3자 1/1 검증분의 1월 코드(겨울여행 투어 35% KSTOUR65 $100↑·신규 겨울여행 50% KSNEW50 $30↑·VISA 전용 26VISA10/26VISA05·테마파크 26NY10 ~1/31·연말선물 KKGIFT05/03 ~1/17, 공용 KKWINTER2K/5K/10K ~2/28·LINKPR264Q3K/087K/830K ~3/31, 신한 마이샵 5% 상향·우리 3%·현대 M포인트 10%·KB 최대 1만 원)는 공식 쿠폰팩 미확인(HTTP 403)으로 결제창 재확인 필요.",
        "currency_callout": "KKday 공식 쿠폰팩 페이지는 조사 환경에서 HTTP 403으로 열리지 않아 12월 쿠폰팩 구성만 확인된 상태입니다. 2027년 1월 쿠폰팩은 공식 확인 전이며, 제3자 집계의 1월 코드(겨울여행 투어 35% KSTOUR65 $100↑ · 신규 겨울여행 50% KSNEW50 $30↑ · VISA 26VISA10/26VISA05 · 테마파크 26NY10 ~1/31 · 연말선물 KKGIFT05/03 ~1/17 · KKWINTER2K/5K/10K ~2/28 · LINKPR264Q3K/087K/830K ~3/31)는 결제창 재확인 필요합니다. 카드 혜택은 코드 입력이 아닌 <strong>응모·결제수단 선택</strong> 방식입니다.",
        "calc_note": "한도·최소 결제 금액이 공개되지 않은 쿠폰은 과장된 계산을 막기 위해 계산기에서 제외했습니다. 카드사 캐시백·포인트는 결제 전 사전 조건(응모·앱 담기·쿠폰 등록)이 필요합니다.",
    },
    "agoda": {
        "key": "agoda", "name": "아고다", "en": "Agoda", "path": "agoda/",
        "brand_color": "#e0398a", "initial": "A",
        "tagline": "자체 특가 최대 30% · 버튼 쿠폰 · Payday Sale",
        "home": "https://www.agoda.com/ko-kr/",
        "max_discount": "30%", "max_discount_note": "해외 여행 특가 최대 30% · 국내 25% · Payday 20%",
        "verified_dt": OTHER_VERIFIED_DT,
        "cta_hotel": ("아고다 호텔 검색 →", "https://www.agoda.com/ko-kr/"),
        "cta_flight": (""),
        "cta_deals": (""),
        "h1": "아고다 카드사 제휴 할인 총정리",
        "h1_date": "1월",
        "seo_title": "1월 아고다 카드사 제휴 할인 총정리 | 트래블코드",
        "description": "2027년 1월 2일 기준 아고다 자체 쿠폰·캠페인. '오늘의 특별 혜택' 버튼 수령형 쿠폰(2026-12-31 페이지 표시 '3일 후 만료' — 1/1 동적 렌더링으로 갱신·만료 여부 미확인), 기간 한정 요금 할인 최대 15%·국내 숙소 최대 25%·해외 여행 특가 최대 30%·Payday Sale(일부 숙소 추가 20% · 매월 마지막 5일간 · 예약일로부터 90일 이내 체크인). 12월 카드사 제휴(신한·KB국민·NH농협·현대·하나·우리·롯데·BC 10%/7%)는 2026-12-31 예약 마감으로 EXPIRED로 옮겼습니다. 2027년 1월 프로모션 코드(제3자 집계: LP12AGD2·EARLY12AGD2·NEW12AGD2·LP12KOR1/2·AGODA5OFF·DRIVETRAVEL·LPAGDKR10·유니온페이 UPI25/18/6 ~1/31 USD·간편결제 최대 11% 최대 $100)는 전용 링크 경유 조건의 제3자 교차확인으로 결제창 재확인 필요(공식 deals 페이지 HTTP 200·동적 렌더링으로 본문 미확인).",
        "currency_callout": "아고다는 코드 입력 방식이 아닙니다. <strong>'오늘의 특별 혜택' 페이지</strong>의 버튼·링크로 쿠폰을 받거나 결제 화면의 '할인 내역'에서 프로모션을 확인하세요. 12월 카드사 제휴(카드사 전용 페이지 → USD 결제 → '프로모션 상품' 선결제 시 자동 할인)는 2026-12-31 예약 마감이며 2027년 1월 연장 공지는 확인되지 않았습니다. 제3자 집계의 1월 코드(해외 12% LP12AGD2·LP12AGD1 · 얼리버드 EARLY12AGD2 · 신규 NEW12AGD2 · 국내 12% LP12KOR1/2 · 전세계 5% DRIVETRAVEL · 유니온페이 UPI25/18/6 · 간편결제 최대 11% 등)는 전용 링크 경유 조건으로 공식 페이지에서 확인되지 않아 결제창 재확인 필요합니다.",
        "calc_note": "아고다 카드 제휴(지역별 10%/7%)는 12/31 예약 마감으로 계산기에서 빠졌습니다. 아고다 자체 쿠폰·캠페인은 코드형이 아니라 금액별 자동 계산 대상이 아닙니다.",
    },
    "booking": {
        "key": "booking", "name": "부킹닷컴", "en": "Booking.com", "path": "booking/",
        "brand_color": "#003580", "initial": "B",
        "tagline": "연말맞이 특가 최소 15% (~2027-01-07)",
        "home": "https://www.booking.com/",
        "max_discount": "15%", "max_discount_note": "연말맞이 특가 최소 15% (예약·숙박 ~2027-01-07)",
        "verified_dt": OTHER_VERIFIED_DT,
        "cta_hotel": ("KB국민카드 공식 이벤트 보기 →", "https://card.kbcard.com/BON/DVIEW/HBBMCXCRVNEC0001?eventNum=1000060&mainCC=a"),
        "cta_flight": (""),
        "cta_deals": ("부킹닷컴 열기 →", "https://www.booking.com/"),
        "h1": "부킹닷컴 카드 제휴 혜택 총정리",
        "h1_date": "1월",
        "seo_title": "1월 부킹닷컴 연말맞이 특가 최소 15% 총정리 | 트래블코드",
        "description": "2027년 1월 2일 기준 부킹닷컴 자체 '연말맞이 특가'(최소 15% 할인, 예약·숙박 모두 2027-01-07까지) 1건. KB국민 Visa 개인 신용카드 월렛포인트 10% 페이백은 2026-12-31 예약 마감으로 EXPIRED로 옮겼고 2027년 1월 신규 카드 제휴는 공식 확인되지 않았습니다부킹닷컴 특가 페이지는 자동 요청 HTTP 202·본문 0으로 실시간 최저가 미확인 — 제3자(1/1 업데이트)에는 「2027 새해맞이 특가」 최소 15%(~2027-04-01), Visa 최대 10% 캐시백(~2027-01-31)도 보이나 공식 확인 전입니다.",
        "currency_callout": "부킹닷컴은 할인코드 방식이 아닌 <strong>'연말맞이 특가' 페이지의 링크형 프로모션</strong>입니다. 참여 숙소를 해당 페이지에서 예약하면 최소 15% 할인이 적용되며(예약·숙박 모두 2027-01-07까지), 숙소별 할인율과 무료 취소 기한은 예약 화면에서 확인하세요. 12월 KB국민 Visa 10% 월렛포인트 페이백 카드 제휴는 2026-12-31 예약 마감으로 종료했습니다.",
        "calc_note": "부킹닷컴 카드 제휴 페이백(최대 €200 상당)은 12/31 예약 마감으로 계산기에서 빠졌습니다. 현재는 자체 연말맞이 특가(최소 15%, 숙소별 상이)만 진행 중입니다.",
    },
    "expedia": {
        "key": "expedia", "name": "익스피디아", "en": "Expedia", "path": "expedia/",
        "brand_color": "#f0a500", "initial": "E",
        "tagline": "카드 제휴 호텔 할인코드 · NH zgm 9% · Visa 8% · 삼성 7%",
        "home": "https://www.expedia.co.kr/",
        "max_discount": "9%", "max_discount_note": "NH농협 zgm 9% · Visa 8% · 삼성 7%",
        "verified_dt": OTHER_VERIFIED_DT,
        "cta_hotel": ("익스피디아 열기 →", "https://www.expedia.co.kr/"),
        "cta_flight": ("하나카드 이벤트 보기 →", "https://m.hanacard.co.kr/MKEVT1010M.web?EVN_SEQ=7655"),
        "cta_deals": ("Visa 공식 혜택 페이지 →", "https://www.visakorea.com/ko_kr/Visa-offers-and-perks/expedia/173476"),
        "h1": "익스피디아 할인코드·카드 제휴 총정리",
        "h1_date": "1월",
        "seo_title": "1월 익스피디아 할인코드·카드 제휴 총정리 | 트래블코드",
        "description": "2027년 1월 2일 기준 익스피디아 카드 제휴 할인코드. Visa VISAYRO 8%(~2027-12-31), NH농협 zgm.일본여행중 NH09 9%, 삼성카드 7% 할인쿠폰을 카드사·브랜드사 공식 페이지에서 교차 확인해 정리했습니다. 하나카드 HANA9 9%는 2026-12-31 예약 마감으로 EXPIRED로 옮겼습니다.",
        "currency_callout": "익스피디아 코리아 자체 사이트는 조사 환경에서 로봇 확인(캡차) 페이지·HTTP 429로 본문을 열지 못해, <strong>카드사·브랜드사 공식 이벤트 페이지(Visa Korea·NH농협카드·삼성카드)</strong>로 교차 확인한 내용만 실었습니다. 모든 제휴는 <strong>'지금 결제(Pay now)' 온라인 선결제 · 호텔 단독 예약</strong>이 조건이고, 할인은 세금·수수료를 뺀 객실 요금 기준입니다. 예약 1건당 쿠폰 1개만 적용됩니다.",
        "calc_note": "익스피디아 제휴는 전부 카드·브랜드 조건이 붙은 단일 코드라 STEP 1+2 조합 없이 단독 적용됩니다. 카드를 선택하면 해당 카드사 코드만 계상합니다.",
    },
    "hotels": {
        "key": "hotels", "name": "호텔스닷컴", "en": "Hotels.com", "path": "hotels/",
        "brand_color": "#d6395f", "initial": "H",
        "tagline": "카드 제휴 즉시할인 코드 · 신한 10% · KB×마스터 13% · 삼성 7%",
        "home": "https://kr.hotels.com/",
        "max_discount": "13%", "max_discount_note": "KB×Mastercard 13% · 신한 10% · 삼성 7%",
        "verified_dt": OTHER_VERIFIED_DT,
        "cta_hotel": ("호텔스닷컴 열기 →", "https://kr.hotels.com/"),
        "cta_flight": ("신한카드 이벤트 보기 →", "https://www.shinhancard.com/pconts/html/benefit/event/2015138_2239.html"),
        "cta_deals": ("KB국민×Mastercard 이벤트 보기 →", "https://card.kbcard.com/BON/DVIEW/HBBMCXCRVNEC0001?eventNum=1001757&mainCC=a"),
        "h1": "호텔스닷컴 할인코드·카드 제휴 총정리",
        "h1_date": "1월",
        "seo_title": "1월 호텔스닷컴 할인코드·카드 제휴 총정리 | 트래블코드",
        "description": "2027년 1월 2일 기준 호텔스닷컴 카드사 제휴 할인코드. 신한카드 SHINHAN10 10%(~2027-12-31), KB국민×마스터 MCKR13 13%·MCKR8 8%(~2027-01-31), 삼성카드 7% 할인쿠폰을 카드사 공식 이벤트 페이지에서 확인해 정리했습니다. KB국민 15KBCARD·10KBCARD, NH농협 NH10, 하나카드 HANACARD는 2026-12-31 예약 마감으로 EXPIRED로 옮겼습니다.",
        "currency_callout": "호텔스닷컴 자체 쿠폰 페이지는 조사 환경에서 직접 열지 못해 <strong>카드사 공식 이벤트 페이지</strong>로 교차 확인한 내용만 실었습니다. 모든 코드는 <strong>'지금 결제(Pay now)' 온라인 선결제 · 호텔 단독 예약(최소 1박)</strong>이 조건이고, 앱 예약이 불가한 코드가 많습니다. <strong>KB국민·KB Visa·마스터·우리카드는 USD 결제 전용</strong>입니다. 12/18 23:59 마감이던 KB국민 Visa×호텔스닷컴 30%와 12/31 마감한 KB국민 15%·10%, NH농협 10%, 하나 7%는 EXPIRED로 옮겼습니다.",
        "calc_note": "호텔스닷컴 카드 코드는 대부분 USD 결제 전용이라 통화를 USD로 선택해야 계산됩니다. 통화 조건이 없는 신한·삼성 코드는 KRW에서도 계산됩니다.",
    },
    "aliexpress": {
        "key": "aliexpress", "name": "알리익스프레스", "en": "AliExpress", "path": "aliexpress/",
        "brand_color": "#ff5a00", "initial": "A",
        "tagline": "복슬복슬 새해특가 1/1~1/7 · KRNY·KBTY 코드 · 네이버페이 7,000원",
        "home": "https://ko.aliexpress.com/",
        "max_discount": "60%", "max_discount_note": "복슬복슬 새해특가 최대 60% · 코드 최대 53,000원 할인",
        "verified_dt": OTHER_VERIFIED_DT,
        "cta_hotel": ("알리익스프레스 열기 →", "https://ko.aliexpress.com/"),
        "cta_flight": ("알리익스프레스 홈 →", "https://ko.aliexpress.com/"),
        "cta_deals": ("알리익스프레스 열기 →", "https://ko.aliexpress.com/"),
        "h1": "알리익스프레스 할인코드·결제 혜택 총정리",
        "h1_date": "1월",
        "seo_title": "1월 알리익스프레스 할인코드·카드 즉시할인 총정리 | 트래블코드",
        "description": "2027년 1월 2일 기준 알리익스프레스 할인코드·결제 혜택. 「복슬복슬 새해특가(1월 초이스데이)」 본 판매 2일차(2027-01-01 00:00~01-07 23:59, 최대 60% 할인). 달러 코드 KBTY04/09/16/40(알리 담당자 공식 커뮤니티 안내)·GONS04/09/16/40(제3자 표기), 원화 코드 KRNY04·KRNY09·KRNY16(제3자 실시간 집계에서 KRNY09·KRNY16은 재발급·재오픈 표기), KRNY23은 1/1 20:07 소진(대체 코드 없음), KRNY40은 소진 후 대체 코드 GONS40(50만 원↑ 53,000원) 안내 — 비공식 사이트 간 상태 차이(alicouponfind는 5종 모두 사용 가능 표기)로 결제창 확인 필수. 네이버페이 해외직구 10만 원↑ 7,000원 즉시할인(1/1~1/7, 코드 할인 후 최종 결제금액 10만 원 이상이어야 겹치기 적용) 유지. 알리 공식 행사 페이지는 404로 공식 본문 미확인. 12월 결제 혜택 3종(롯데 Visa USD 30·네이버페이 머니카드 USD 15·토스페이 Brand+)은 12/31 종료로 EXPIRED 이동.",
        "currency_callout": "<strong>「복슬복슬 새해특가」</strong> 할인코드는 주문당 1개 적용·일부 상품 제외·선착순입니다. 원화(KRW) 코드 KRNY*는 원화 결제, 달러(USD) 코드 KBTY*·GONS*는 USD 결제 기준(계정 설정 → 통화 → USD)입니다. 코드 할인 후 최종 결제 금액이 10만 원 이상이어야 <strong>네이버페이 해외직구 7,000원 즉시할인</strong>이 겹치기 적용됩니다(예: 102,900원에 KRNY09 적용 → 91,400원이면 미충족 · 최소 111,500원 이상 담아야 안전, 선착순·예산 소진 시 조기 종료). 알리 공식 행사 페이지는 404로 공식 본문을 확인하지 못했으며, KBTY는 알리 담당자 공식 커뮤니티 안내(클리앙 2026-12-29), KRNY·GONS는 제3자 쿠폰 정리 사이트 기준입니다 — 1/2 2일차 비공식 실시간 집계에서 KRNY23·KRNY40은 소진(대체 GONS40), KRNY09·KRNY16은 재발급·재오픈 표기로 사이트마다 상태가 달라 결제창에서 실사용 확인이 필요합니다.",
        "calc_note": "알리익스프레스 새해특가 코드(KRNY·KBTY·GONS)는 공식 행사 페이지가 404로 확인되지 않아 계산기에서 제외했습니다. 네이버페이 7,000원 즉시할인은 코드 할인 후 최종 결제금액 10만 원 이상 조건이 붙어 계산에서 제외했습니다.",
    },
}

OTA_ORDER = ["trip", "klook", "kkday", "agoda", "booking", "expedia", "hotels", "aliexpress"]


def e(**kw):
    d = dict(
        id="", ota="", group="", title="", kind="code", code=None, company=None, cat="all",
        benefit="", pct=None, cap_krw=None, cap_usd=None, cap_eur=None,
        fixed_krw=None, fixed_usd=None, min_krw=None, min_usd=None,
        currency="ANY", regions=None, region_rates=None, tiers=None,
        expiry=None, expiry_text=None, conditions=[], note=None,
        url="", source_url=None, verify="official",
        calc=False, featured=False, featured_rank=50, badge=None,
    )
    d.update(kw)
    return d


ENTRIES = []
EXPIRED = []


def add(*items):
    for it in items:
        ENTRIES.append(it)


CURRENT_OTA = "trip"
UPCOMING = []


def add_expired(*items):
    for it in items:
        it.setdefault("ota", CURRENT_OTA)
        EXPIRED.append(it)


def add_upcoming(*items):
    for it in items:
        it["scheduled"] = True
        UPCOMING.append(it)


# =====================================================================
# 1) TRIP.COM  (조사 시각 2026-12-18 19:55~20:05 KST, kr.trip.com 공식 페이지)
# =====================================================================
T_WINTER = "https://kr.trip.com/sale/w/thatmjkjur01u3bj/2026-winterbranding.html"
T_WINTER_HOTEL = "https://kr.trip.com/sale/w/d92k51fffvgmyi1u/2026-winterbranding-hotel.html"
T_DOMESTIC = "https://kr.trip.com/sale/w/grwbcyrpmykknqy3/26winterbrandingkr.html"
T_TRIPTIME = "https://kr.trip.com/sale/w/35086/kr-triptime.html"
T_GOJAPAN = "https://kr.trip.com/sale/w/37676/gojapan.html"
T_GOTHAI = "https://kr.trip.com/sale/w/ved0mtcubgifoxpx/go-thailand-r8.html"
T_VN = "https://kr.trip.com/sale/w/8ob6e2sz7q9je8ry/hello-vn-kr.html"
T_ID = "https://kr.trip.com/sale/w/bf4fts3tnmx2a3xy/dec-super-destination-exploreindonesia.html"
T_CN = "https://kr.trip.com/sale/w/min2ostcf7emnqum/gochina.html"
T_SYD = "https://kr.trip.com/sale/w/3eu2ezrc2pfahott/tourism-australia-37be14.html"
T_MACAU = "https://kr.trip.com/sale/w/ys1qve8u7elmtqlg/macau-tourism-promotion-8ff343.html"
T_PROMO = "https://kr.trip.com/hot/promotions/Trip.com+%ED%95%A0%EC%9D%B8.html"
T_DEALS = "https://kr.trip.com/sale/deals/?locale=ko-KR"
T_HOTEL_GUIDE = "https://kr.trip.com/guide/stay/hotel-deals.html"
T_SALE_CODE = "https://kr.trip.com/sale/w/11363/tripsalecode.html"
T_AIRPORT = "https://kr.trip.com/airport-transfers/"
T_CAR = "https://kr.trip.com/carhire/"
T_KE_LIVE = "https://kr.trip.com/sale/w/mj1iqfayjdyq81fk/26winterbrandingke.html"
T_KE_BIG = "https://kr.trip.com/sale/w/7bsvouppshokgud6/branding-flight-ke.html"
T_WEEKLY_SEOUL = "https://kr.trip.com/sale/w/24649/2025weeklyhealingchance.html"
T_JOSUN = "https://kr.trip.com/sale/w/rnih7exgozajsnqy/brand-hotel-josun.html"
T_POOLVILLA = "https://kr.trip.com/sale/w/bkg4mdzlpsjehkzq/winter-heat-poolvilla.html"
T_MEMBERSDAY = "https://kr.trip.com/sale/w/gdosspmbbp1re3fx/2026krmemberday.html"
T_FRIDAY = "https://kr.trip.com/sale/w/15871/happyfriday.html"
T_JEJU_ONE = "https://kr.trip.com/sale/w/11531/2024krjejuair.html"
T_JINAIR_ONE = "https://kr.trip.com/sale/w/5307/2023krjinair.html"
T_TRINITY_ONE = "https://kr.trip.com/sale/w/fyhant5xvhm4dgrc/2026-kr-trinity.html"
T_TRINITY_LIVE = "https://kr.trip.com/sale/w/tohcpwz8pbucm15l/26winterbrandingtw.html"
T_TRINITY_BIG = "https://kr.trip.com/sale/w/9gjibjlrixcrpcqe/branding-flight-tw.html"
T_WEEKLY_JJ = "https://kr.trip.com/sale/w/24628/2025weeklyhealingchance.html"
T_EASTER_ONE = "https://kr.trip.com/sale/w/16522/2025kreasterjet1day.html"

# --- 카드사별 코드 입력형 ---
SHINHAN_CONDS = ["신한카드 전용 페이지 경유", "신한카드 회원 · 트립닷컴 회원", "USD 결제 한정", "다른 할인·트립코인 중복 불가", "예산 소진 시 조기 종료"]
add(
    e(id="trip-shinhan7", ota="trip", group="bank", title="신한카드 국내외 호텔 7% 할인", code="SHINHAN7",
      company="신한카드", cat="hotel", benefit="7% 할인", pct=7, currency="USD", expiry="2027-01-31",
      expiry_text="예약 ~2027-01-31 · 호텔 숙박(체크인) 기간 제한 없음",
      url="https://kr.trip.com/sale/w/4231/shinhancard.html", calc=True, featured=True, featured_rank=15,
      note="2027-01-02 신한카드 공식 이벤트 페이지(2013463_2239, HTTP 200) 확인 — 예약 ~2027-01-31 · 호텔 7% · 항공 10% · 액티비티 3% · 항공 출발 ~2027-03-31 · USD 결제(액티비티는 KRW) · 제3자 집계의 '호텔 ~2027-03-31' 표기와 달라 공식 기준(1/31)으로 정정",
      conditions=SHINHAN_CONDS + ["일부 객실 제외", "공식 페이지 예약 기간 ~2027-01-31"]),
    e(id="trip-shflt10", ota="trip", group="bank", title="신한카드 국내외 항공 10% 할인", code="SHFLT10",
      company="신한카드", cat="flight", benefit="10% 할인 · 최대 USD 100", pct=10, cap_usd=100, currency="USD",
      expiry="2027-01-31", expiry_text="예약 ~2027-01-31 · 항공 출발 ~2027-03-31", url="https://kr.trip.com/sale/w/4231/shinhancard.html", calc=True, featured=True, featured_rank=8,
      note="2027-01-02 신한카드 공식 이벤트 페이지(2013463_2239, HTTP 200) 확인 — 예약 ~2027-01-31 · 항공 10% 할인(세금·유류세 제외 운임 기준 · 최대 USD 100) · 항공 출발 ~2027-03-31 · 호텔 7% · 액티비티 3%(KRW 결제) · USD 결제 전용(액티비티는 KRW)",
      conditions=SHINHAN_CONDS + ["세금·유류세 제외 순수 운임 기준", "중국 내 이동 노선 제외", "항공 예약 ~2027-01-31 · 탑승 ~2027-03-31"]),
    e(id="trip-shinhan4", ota="trip", group="bank", title="신한카드 국내외 항공 4% 할인", code="SHINHAN4",
      company="신한카드", cat="flight", benefit="4% 할인", pct=4, currency="USD", expiry="2027-03-31",
      url="https://kr.trip.com/sale/w/4231/shinhancard.html", calc=False,
      note="제3자 표기(SHINHAN4 · ~2027-03-31) — 2027-01-02 신한카드 공식 페이지 본문에는 호텔 7%·항공 10%·액티비티 3%만 표기되어 공식 확인 안 됨 · 결제창 재확인 필요",
      conditions=SHINHAN_CONDS + ["세금·유류세 제외 순수 운임 기준"]),
    e(id="trip-shinhan3", ota="trip", group="bank", title="신한카드 국내외 액티비티 3% 할인", code="SHINHAN3",
      company="신한카드", cat="activity", benefit="3% 할인", pct=3, currency="KRW", expiry="2027-01-31",
      expiry_text="예약 ~2027-01-31 · 액티비티 사용일: 지정한 일자",
      url="https://kr.trip.com/sale/w/4231/shinhancard.html", calc=True,
      note="2027-01-02 신한카드 공식 이벤트 페이지(HTTP 200) 확인 — 액티비티 3%는 원화(KRW) 결제 시 적용(호텔·항공은 USD 결제 시) · 예약 ~2027-01-31",
      conditions=["신한카드 전용 페이지 경유", "신한카드 회원 · 트립닷컴 회원", "KRW 결제 한정(액티비티)", "다른 할인·트립코인 중복 불가", "예산 소진 시 조기 종료", "일부 액티비티 제외"]),
)
SAMSUNG_CONDS = ["삼성카드 여행 내 트립닷컴 경유", "삼성 개인 신용카드만(가족카드 포함)", "법인·체크·선불·충전·기프트카드 제외", "선착순 소진 · 다른 할인코드 중복 불가"]
add(
    e(id="trip-samh3", ota="trip", group="bank", title="삼성카드 전 세계 호텔 3% 할인", code="SAMH3",
      company="삼성카드", cat="hotel", benefit="3% 할인 · 최대 10,000원", pct=3, cap_krw=10000, currency="KRW",
      expiry="2027-06-30", url="https://kr.trip.com/sale/w/2433/samsungcard.html", calc=True,
      note="2027-01-02 kr.trip.com 삼성카드 페이지(HTTP 200) 재확인 — 호텔 3%(최대 10,000원) 2027-06-30까지 · 항공 3%(최대 12,000원) 2027-06-30까지 · 투어&티켓 5% 2027-12-31까지 · KRW 결제",
      conditions=SAMSUNG_CONDS + ["호텔 예약 2027-06-30까지 · 출발 기간 제한 없음", "일부 객실 제외"]),
    e(id="trip-samf3", ota="trip", group="bank", title="삼성카드 전 세계 항공권 3% 할인", code="SAMF3",
      company="삼성카드", cat="flight", benefit="3% 할인 · 최대 12,000원", pct=3, cap_krw=12000, currency="KRW",
      expiry="2027-06-30", url="https://kr.trip.com/sale/w/2433/samsungcard.html", calc=True,
      note="2027-01-02 kr.trip.com 삼성카드 페이지(HTTP 200) 재확인 — 항공 3%(최대 12,000원) 2027-06-30까지 · 출발 ~2028-12-31 · 호텔 3%(최대 10,000원) 2027-06-30까지 · 투어&티켓 5% 2027-12-31까지",
      conditions=SAMSUNG_CONDS + ["항공 예약 2027-06-30까지 · 항공 출발 ~2028-12-31", "유류할증료·세금 제외 순수 운임 기준", "일부 노선 제외"]),
)
KB_CONDS = ["KB국민카드 전용 링크 경유", "KB국민카드 회원 · 트립닷컴 회원", "USD 결제 한정", "ID당 최대 10회", "다른 할인·트립코인 중복 불가", "예산 소진 시 조기 종료", "KB국민카드 공식 페이지 안내: 앱 예약 제외(웹 전용 링크 결제 권장)"]
add(
    e(id="trip-kbtph8", ota="trip", group="bank", title="KB국민카드 국내외 호텔 6% 할인", code="KBTPH8",
      company="KB국민카드", cat="hotel", benefit="6% 할인", pct=6, currency="USD", expiry="2027-12-31",
      expiry_text="예약 2027-01-01~2027-12-31 · 호텔 체크인 제한 없음", featured=True, featured_rank=3,
      url="https://kr.trip.com/sale/w/5921/kbkookmincard.html", calc=True,
      note="2027-01-02 KB국민카드 공식 이벤트 페이지(eventNum=1002999, HTTP 200)에서 2027년 정식 연장 확인 — 2027-01-01~12-31 · 국내외 호텔 6% KBTPH8 · 국내외 항공 3% KBTP3 · 액티비티 4% KBTP4 · USD 결제 · ID당 최대 10회 · 일부 제3자 사이트의 KBTPH6 표기와 다르므로 공식 페이지 코드(KBTPH8) 기준 · KB 공식 페이지는 '트립닷컴 앱 예약 제외' 안내(트립닷컴 페이지는 한국어 웹·모바일 앱으로 표기 차이) → 웹 전용 링크 접속 결제가 가장 안전",
      conditions=KB_CONDS + ["온라인 결제 가능 호텔만", "일부 객실 제외", "호텔 체크인 제한 없음"]),
    e(id="trip-kbtp3", ota="trip", group="bank", title="KB국민카드 국내외 항공 3% 할인", code="KBTP3",
      company="KB국민카드", cat="flight", benefit="3% 할인", pct=3, currency="USD", expiry="2027-12-31",
      expiry_text="예약 2027-01-01~2027-12-31 · 항공 출발 ~2028-12-31",
      url="https://kr.trip.com/sale/w/5921/kbkookmincard.html", calc=True,
      note="2027-01-02 KB국민카드 공식 이벤트 페이지(eventNum=1002999, HTTP 200) 확인 — KBTP3(KBTPH8·KBTP3·KBTP4) · 2027-01-01~12-31 · USD 결제 · ID당 최대 10회",
      conditions=KB_CONDS + ["항공 출발 ~2028-12-31", "세금·유류세 제외 순수 운임 기준"]),
    e(id="trip-kbtp4", ota="trip", group="bank", title="KB국민카드 국내외 액티비티 4% 할인", code="KBTP4",
      company="KB국민카드", cat="activity", benefit="4% 할인", pct=4, currency="USD", expiry="2027-12-31",
      expiry_text="예약 2027-01-01~2027-12-31",
      url="https://kr.trip.com/sale/w/5921/kbkookmincard.html", calc=True,
      note="2027-01-02 KB국민카드 공식 이벤트 페이지(eventNum=1002999, HTTP 200) 확인 — KBTP4(KBTPH8·KBTP3·KBTP4) · 2027-01-01~12-31 · USD 결제 · ID당 최대 10회",
      conditions=KB_CONDS + ["액티비티 USD 결제 전용", "일부 액티비티 제외"]),
)
MC_CONDS = ["마스터카드 전용 페이지 경유", "한국 발급 Mastercard World·World Elite 개인 회원(법인 제외)", "USD 결제 한정", "온라인 사전결제(지금결제) 호텔만", "트립코인 사용 불가 · 일부 객실 제외"]
add(
    e(id="trip-maph15", ota="trip", group="bank", title="마스터카드 World·World Elite 호텔 15% 할인", code="MAPH15",
      company="마스터카드", cat="hotel", benefit="15% 할인 · 최대 USD 100", pct=15, cap_usd=100, currency="USD",
      expiry="2026-12-31", url="https://kr.trip.com/sale/w/6167/mastercardworld-worldelite.html", calc=True,
      featured=True, featured_rank=2,
      conditions=MC_CONDS + ["World·World Elite 고객 전용", "ID당 최대 3회", "호텔 체크인 ~2027-02-28"]),
    e(id="trip-map6", ota="trip", group="bank", title="마스터카드 호텔 6% 할인", code="MAP6",
      company="마스터카드", cat="hotel", benefit="6% 할인 · 최대 USD 100", pct=6, cap_usd=100, currency="USD",
      expiry="2026-12-31", url="https://kr.trip.com/sale/w/6167/mastercardworld-worldelite.html", calc=True,
      conditions=MC_CONDS + ["호텔 체크인 ~2027-02-28"]),
    e(id="trip-map3", ota="trip", group="bank", title="마스터카드 항공권 3% 할인", code="MAP3",
      company="마스터카드", cat="flight", benefit="3% 할인", pct=3, currency="USD", expiry="2026-12-31",
      url="https://kr.trip.com/sale/w/6167/mastercardworld-worldelite.html", calc=True,
      conditions=MC_CONDS + ["세금 제외 순수 요금 기준", "호텔 체크인 ~2027-02-28"]),
    e(id="trip-matrip5", ota="trip", group="bank", title="마스터카드 액티비티 5% 할인", code="MATRIP5",
      company="마스터카드", cat="activity", benefit="5% 할인", pct=5, currency="USD", expiry="2026-12-31",
      url="https://kr.trip.com/sale/w/6167/mastercardworld-worldelite.html", calc=True,
      conditions=MC_CONDS),
)
VISA_CONDS = ["비자 전용 페이지 경유 · USD 결제 기준", "Visa 카드 회원 · 트립닷컴 회원", "온라인 사전결제 가능 상품만", "트립코인·다른 할인 중복 불가", "예산 소진 시 조기 종료"]
add(
    e(id="trip-visahotel06", ota="trip", group="bank", title="Visa 국내외 호텔 6% 할인", code="VISAHOTEL06",
      company="Visa", cat="hotel", benefit="6% 할인", pct=6, currency="USD", expiry="2027-12-31",
      url="https://kr.trip.com/sale/w/3226/visa.html", calc=True,
      conditions=VISA_CONDS + ["호텔 숙박 제한 없음", "일부 상품 제외"]),
    e(id="trip-visaf3", ota="trip", group="bank", title="Visa 국내외 항공 3% 할인", code="VISAF3",
      company="Visa", cat="flight", benefit="3% 할인", pct=3, currency="USD", expiry="2027-12-31",
      url="https://kr.trip.com/sale/w/3226/visa.html", calc=True,
      conditions=VISA_CONDS + ["항공 출발 ~2028-12-31", "세금·유류세 제외 운임 기준"]),
    e(id="trip-visatour4", ota="trip", group="bank", title="Visa 국내외 액티비티 4% 할인", code="VISATOUR4",
      company="Visa", cat="activity", benefit="4% 할인", pct=4, currency="USD", expiry="2027-12-31",
      url="https://kr.trip.com/sale/w/3226/visa.html", calc=True,
      conditions=VISA_CONDS + ["액티비티 USD 결제 전용"]),
)
WOORI_CONDS = ["우리카드 전용 페이지 경유", "트립닷컴 및 우리카드 회원", "온라인 사전결제 호텔만", "다른 할인·트립코인 중복 불가", "일부 객실·상품 제외"]
add(
    e(id="trip-wooricard06", ota="trip", group="bank", title="우리카드 호텔 6% 할인", code="WOORICARD06",
      company="우리카드", cat="hotel", benefit="6% 할인", pct=6, currency="ANY", expiry="2027-06-30",
      url="https://kr.trip.com/sale/w/3553/krwoori.html", calc=True,
      conditions=WOORI_CONDS + ["모든 통화 결제 가능", "호텔 체크인 제한 없음"]),
    e(id="trip-wooricard03", ota="trip", group="bank", title="우리카드 항공권 3% 할인", code="WOORICARD03",
      company="우리카드", cat="flight", benefit="3% 할인", pct=3, currency="USD", expiry="2027-06-30",
      url="https://kr.trip.com/sale/w/3553/krwoori.html", calc=True,
      conditions=WOORI_CONDS + ["USD 결제 한정", "항공 출발 ~2028-06-30", "세금 등 제외 순수 운임 기준"]),
    e(id="trip-wooricardnt4", ota="trip", group="bank", title="우리카드 액티비티(입장권) 4% 할인", code="WOORICARDTNT4",
      company="우리카드", cat="activity", benefit="4% 할인 · 최대 USD 25", pct=4, cap_usd=25, currency="USD",
      expiry="2027-06-30", url="https://kr.trip.com/sale/w/3553/krwoori.html", calc=True,
      conditions=WOORI_CONDS + ["입장권 및 USD 결제 한정"]),
)
BC_CONDS = ["BC카드 전용 페이지 경유", "BC카드 및 트립닷컴 회원", "KRW 결제 한정", "온라인 사전결제(지금결제) 호텔만", "트립코인 등 기타 결제와 함께 사용 불가"]
add(
    e(id="trip-bctrip7", ota="trip", group="bank", title="BC카드 호텔 7% 할인", code="BCTRIP7",
      company="BC카드", cat="hotel", benefit="7% 할인", pct=7, currency="KRW", expiry="2026-12-31",
      url="https://kr.trip.com/sale/w/1148/bcpaybooc.html", calc=True, featured=True, featured_rank=10,
      conditions=BC_CONDS + ["예약 기준 12/31까지 (카드 표기)", "일부 객실 제외"]),
    e(id="trip-bctrip6", ota="trip", group="bank", title="BC카드 호텔 6% 할인", code="BCTRIP6",
      company="BC카드", cat="hotel", benefit="6% 할인", pct=6, currency="KRW", expiry="2027-12-31",
      url="https://kr.trip.com/sale/w/1148/bcpaybooc.html", calc=True,
      conditions=BC_CONDS + ["호텔 체크인 ~2027-12-31"]),
    e(id="trip-bctrip3", ota="trip", group="bank", title="BC카드 항공권 3% 할인", code="BCTRIP3",
      company="BC카드", cat="flight", benefit="3% 할인", pct=3, currency="KRW", expiry="2027-12-31",
      url="https://kr.trip.com/sale/w/1148/bcpaybooc.html", calc=True,
      conditions=BC_CONDS + ["항공 출발 ~2027-12-31", "세금 등 제외 순수 운임 기준"]),
    e(id="trip-bcactivity3", ota="trip", group="bank", title="BC카드 액티비티 3% 할인", code="BCACTIVITY3",
      company="BC카드", cat="activity", benefit="3% 할인", pct=3, currency="KRW", expiry="2027-12-31",
      url="https://kr.trip.com/sale/w/1148/bcpaybooc.html", calc=True,
      conditions=BC_CONDS + ["일부 액티비티 제외"]),
)

# --- 공통·신규회원·공항픽업·렌터카 코드 ---
add(
    e(id="trip-flight26kr", ota="trip", group="general", title="항공권 첫 예약 할인 (22만 원↑ 5,000원 / 55만 원↑ 22,000원)", code="TRIPFLIGHT26KR",
      cat="flight", benefit="22만 원↑ 5,000원 · 55만 원↑ 22,000원", currency="KRW", expiry="2026-12-31",
      tiers=[dict(min_krw=220000, fixed_krw=5000), dict(min_krw=550000, fixed_krw=22000)], calc=True,
      url=T_PROMO, conditions=["항공권 첫 예약(신규 고객)", "코드 입력형 · 최소 22만 원", "다른 할인 중복 불가"]),
    e(id="trip-naver", ota="trip", group="general", title="투어&티켓 6% 할인 (신규회원 안내 코드 · 네이버 블로그 채널 전용)", code="TRIPNAVER",
      cat="activity", benefit="6% 할인 · 최대 10,000원", pct=6, cap_krw=10000, currency="KRW", expiry=None,
      expiry_text="종료일 별도 표기 미확인 · 2026-12-31 업데이트 허브에 신규회원 안내 코드로 유지", url=T_PROMO, calc=False,
      note="2027-01-02 03시 kr.trip.com 항공권 할인코드 허브(2026-12-31 업데이트본, HTTP 200) 확인 — '신규회원 투어&티켓 6% TRIPNAVER · 렌터카 8% TRIPCAR8' 안내 유지 · 개별 종료일은 허브에 미표기",
      conditions=["네이버 블로그 채널(SEO Naver blog) 경유 전용", "트립닷컴 투어·티켓 상품", "종료일 미표기 — 결제 화면에서 확인"]),
    e(id="trip-airport", ota="trip", group="general", title="공항픽업·샌딩 10% 할인코드", code="TRIPAIRPORT",
      cat="airport", benefit="10% 할인 · 최대 13,000원", pct=10, cap_krw=13000, currency="KRW", expiry="2027-03-31",
      url=T_SALE_CODE, calc=True,
      conditions=["파트너 전용 페이지(KR-11363) 경유", "KRW 결제 · 즉시 결제 건만", "일부 상품 제외", "쿠폰별 예약기간 상이 — 결제 화면 확인"]),
    e(id="trip-car8", ota="trip", group="general", title="렌터카 신규 고객 최대 8% 할인코드", code="TRIPCAR8",
      cat="car", benefit="최대 8% 할인", pct=8, currency="ANY", expiry="2027-06-30",
      expiry_text="2027-06-30까지 (영문 Trip.com 공식 블로그 2026-12-31 업데이트)", url=T_PROMO, calc=True,
      note="2027-01-02 확인 — 영문 Trip.com 공식 블로그(2026-12-31 업데이트) 'Car Rental TRIPCAR8 (8% OFF) Until 2027-06-30' + 국문 할인코드 허브(2026-12-31 업데이트) 신규회원 안내 코드 유지 · 전일까지 2026-12-31로 표기하던 종료일 연장",
      conditions=["트립닷컴 첫 렌터카 예약 고객", "코드 유효기간 발급 후 90일", "차량·지역·공급업체별 적용 상이", "다른 할인 중복 불가"]),
    e(id="trip-car12", ota="trip", group="general", title="렌터카 12% 할인코드 (파트너 페이지)", code="TRIPCAR12",
      cat="car", benefit="12% 할인", pct=12, currency="KRW", expiry="2027-03-31",
      url=T_SALE_CODE, calc=True,
      conditions=["파트너 전용 페이지(KR-11363) 경유", "KRW 결제 · 즉시 결제 건만", "쿠폰별 예약기간 상이"]),
    e(id="trip-bmf3", ota="trip", group="general", title="항공권 3% 할인코드 (파트너 페이지)", code="BMF3",
      cat="flight", benefit="3% 할인", pct=3, currency="KRW", expiry="2027-03-31",
      url=T_SALE_CODE, calc=True,
      conditions=["파트너 전용 페이지(KR-11363) 경유", "KRW 결제 · 즉시 결제 건만", "쿠폰별 예약기간 상이"]),
    e(id="trip-bmh3", ota="trip", group="general", title="숙소 3% 할인코드 (파트너 페이지)", code="BMH3",
      cat="hotel", benefit="3% 할인", pct=3, currency="KRW", expiry="2027-03-31",
      url=T_SALE_CODE, calc=True,
      conditions=["파트너 전용 페이지(KR-11363) 경유", "KRW 결제 · 즉시 결제 건만", "쿠폰별 예약기간 상이"]),
)

# --- 쿠폰 받기형: 반값·트립타임·신규회원 ---
HALF_CONDS = ["매일 오전 11시(KST) 선착순", "트립닷컴 앱 전용 · 쿠폰 받기형", "KRW 결제 · 1개 주문당 1개 · 다른 할인 중복 불가", "수량 소진 시 조기 종료"]
add(
    e(id="trip-half-flight", ota="trip", group="coupon", kind="coupon", title="요즘은 다 트립이야 — 항공권 반값 쿠폰", badge="반값",
      cat="flight", benefit="항공권 최대 50% · 최대 10만 원", pct=50, cap_krw=100000, currency="KRW",
      expiry="2027-01-24", expiry_text="2027-01-24 (캠페인 종료)", url=T_WINTER, calc=True, featured=True, featured_rank=14,
      conditions=HALF_CONDS + ["한국 출발 국제선", "항공 탑승 ~2027-08-31 (노선별 상이)", "개별 쿠폰 만료는 쿠폰 약관 확인"]),
    e(id="trip-half-hotel", ota="trip", group="coupon", kind="coupon", title="요즘은 다 트립이야 — 호텔 반값 쿠폰", badge="반값",
      cat="hotel", benefit="호텔 50% · 최대 10만 원", pct=50, cap_krw=100000, currency="KRW",
      expiry="2027-01-24", expiry_text="2027-01-24 (캠페인 종료)", url=T_WINTER, calc=True, featured=True, featured_rank=1,
      note="2027-01-02 재확인 — 프로모션 기간 2026-11-16~2027-01-24 유지 · 페이지 본문 기간 동일 · 매일 오전 11시(KST) 선착순",
      conditions=HALF_CONDS + ["전 세계 호텔", "호텔 숙박 ~2027-08-31 (호텔별 상이)", "개별 쿠폰 만료는 쿠폰 약관 확인"]),
    e(id="trip-half-pkg", ota="trip", group="coupon", kind="coupon", title="요즘은 다 트립이야 — 항공+호텔 반값 쿠폰", badge="반값",
      cat="package", benefit="항공+호텔 최대 50%", pct=50, currency="KRW",
      expiry="2027-01-24", expiry_text="2027-01-24 (캠페인 종료)", url=T_WINTER, calc=False,
      note="한도는 쿠폰 약관에서 확인하세요.",
      conditions=HALF_CONDS + ["국내 출발 항공+호텔 상품", "선착순 수량 소진 시 조기 종료"]),
    e(id="trip-half-hotel-page", ota="trip", group="coupon", kind="coupon", title="호텔도 다 반값이야 (호텔 특화 페이지)", badge="반값",
      cat="hotel", benefit="호텔 50% · 최대 10만 원", pct=50, cap_krw=100000, currency="KRW",
      expiry="2027-01-24", expiry_text="2027-01-24 (캠페인 종료)", url=T_WINTER_HOTEL, calc=False,
      note="「요즘은 다 트립이야」 호텔 반값 쿠폰과 같은 혜택의 호텔 특화 페이지입니다.",
      conditions=HALF_CONDS + ["전 세계 호텔", "주차별 글로벌 호텔 특가전 병행"]),
    e(id="trip-secret", ota="trip", group="coupon", kind="coupon", title="시크릿 쿠폰 — 호텔 20%", badge="조건부",
      cat="hotel", benefit="호텔 20% · 최대 5만 원", pct=20, cap_krw=50000, currency="KRW",
      expiry="2026-12-31", url=T_WINTER, calc=False,
      conditions=["최근 15일 이내 항공 예약 고객 한정", "매일 오전 11시 선착순", "ID당 최대 1회", "KRW 결제 · 수량 소진 시 사용 불가"]),
    e(id="trip-triptime-10", ota="trip", group="coupon", kind="coupon", title="트립타임 — 호텔 10% 쿠폰", badge="매일",
      cat="hotel", benefit="호텔 10% · 최대 3만 원", pct=10, cap_krw=30000, currency="KRW",
      expiry="2026-12-31", url=T_TRIPTIME, calc=True,
      conditions=["매일 오전 10시 선착순", "트립닷컴 앱 전용 쿠폰 받기형", "KRW 결제", "수량 소진 시 조기 마감"]),
    e(id="trip-triptime-first", ota="trip", group="coupon", kind="coupon", title="트립타임 — 호텔 첫 예약 10% 쿠폰", badge="첫 예약",
      cat="hotel", benefit="호텔 첫 예약 10% · 최대 4만 원", pct=10, cap_krw=40000, currency="KRW",
      expiry="2026-12-31", url=T_TRIPTIME, calc=True,
      conditions=["매일 오후 6시 (신규 고객)", "호텔 첫 예약 고객 전용", "트립닷컴 앱 전용", "공식 안내 글에는 카카오페이 전용으로 소개 — 프로모션 페이지 약관엔 결제수단 제한 문구 없음"]),
    e(id="trip-new-hotel-first", ota="trip", group="coupon", kind="coupon", title="호텔 신규회원 첫 예약 쿠폰", badge="신규",
      cat="hotel", benefit="첫 호텔 예약 최대 10% · 최대 13,000원", pct=10, cap_krw=13000, currency="KRW",
      expiry="2026-12-31", url=T_HOTEL_GUIDE, calc=True,
      conditions=["신규회원 · 첫 호텔 예약", "트립닷컴 앱 쿠폰 받기형"]),
    e(id="trip-new-hotel-second", ota="trip", group="coupon", kind="coupon", title="호텔 신규회원 두 번째 예약 쿠폰", badge="신규",
      cat="hotel", benefit="최대 5% 할인", pct=5, currency="KRW", expiry=None, expiry_text="페이지 표기 없음",
      url=T_HOTEL_GUIDE, calc=False, conditions=["신규회원 두 번째 예약", "쿠폰 받기형"]),
    e(id="trip-hotel-3night", ota="trip", group="coupon", kind="coupon", title="호텔 3연박 쿠폰", badge="3연박",
      cat="hotel", benefit="5% 할인 · 최대 18,500원", pct=5, cap_krw=18500, currency="KRW", expiry=None, expiry_text="페이지 표기 없음",
      url=T_HOTEL_GUIDE, calc=False, conditions=["3연박 이상", "쿠폰 받기형"]),
    e(id="trip-hotel-high", ota="trip", group="coupon", kind="coupon", title="호텔 고액 결제 쿠폰", badge="고액",
      cat="hotel", benefit="최대 30,000원 할인 · 45만 원 이상", min_krw=450000, currency="KRW", expiry=None, expiry_text="페이지 표기 없음",
      url=T_HOTEL_GUIDE, calc=False, note="할인율·한도 세부 조건은 쿠폰 약관에서 확인하세요.", conditions=["450,000원 이상 결제", "쿠폰 받기형"]),
    e(id="trip-tour-new", ota="trip", group="coupon", kind="coupon", title="투어&티켓 신규 고객 쿠폰", badge="신규",
      cat="activity", benefit="최대 5% 할인", pct=5, currency="KRW", expiry="2026-12-31", url=T_PROMO, calc=False,
      conditions=["투어·티켓 첫 예약", "쿠폰 받기형"]),
    e(id="trip-airport-new", ota="trip", group="coupon", kind="coupon", title="공항픽업·샌딩 신규 고객 쿠폰", badge="신규",
      cat="airport", benefit="첫 이용 최대 10% · 항공권 예약 고객 12%", pct=12, currency="KRW", expiry=None, expiry_text="페이지에 별도 기한 미표기",
      url=T_AIRPORT, calc=False,
      conditions=["앱 쿠폰 받기형(앱 홈 '공항픽업'에서 받기)", "픽업 24시간 전 무료 취소", "공식 페이지에 최소 결제·한도 표기 없음"]),
    e(id="trip-car-new10", ota="trip", group="coupon", kind="coupon", title="렌터카 신규 회원 10% 쿠폰", badge="신규",
      cat="car", benefit="10% 할인 · 발급 후 15일 유효", pct=10, currency="KRW", expiry=None, expiry_text="발급 후 15일",
      url=T_CAR, calc=False, conditions=["렌터카 신규 회원", "렌터카 페이지 상단에서 받기"]),
)

# --- 지역별 프로모션 ---
add(
    e(id="trip-gojapan-flight", ota="trip", group="region", kind="coupon", title="Go 재팬 — 한국 출발 일본 항공권 50% (매주 수요일 · 다음 1/6)", badge="일본",
      cat="flight", benefit="일본 항공권 50% · 최대 10만 원", pct=50, cap_krw=100000, currency="KRW",
      expiry=None, expiry_text="소진 시까지 (매주 수요일 11:00 오픈) · 12/30 회차 종료 → 다음 1/6(수) 11:00", regions=["japan"], url=T_GOJAPAN, calc=True,
      note="2027-01-02 kr.trip.com Go 재팬 페이지(HTTP 200) 확인 — 12/30(수) 회차 종료, 다음 회차 2027-01-06(수) 오전 11시 · '티켓 선착순 1+1 매주 수요일 오전 11시' · '새해맞이 유니버설 스튜디오 재팬 1+1 특가!' · '~70% 할인쿠폰' · 할인코드 페이지 요약: 일본 항공권·호텔 최대 10만 원 할인코드 선착순, 일본 인기 티켓 반값 또는 1+1, eSIM 50%, 인기 투어 50% · 쿠폰 금액·수량·개별 상품 가격은 미확인 · 2027-01-01(금)은 회차 없음 — 다음 회차 2027-01-06(수) 11:00",
      conditions=["매주 수요일 오전 11시 선착순 — 다음 회차 2027-01-06(수)", "트립닷컴 앱 전용", "한국 출발 일본행 항공권", "사용 횟수 한정"]),
    e(id="trip-gojapan-hotel", ota="trip", group="region", kind="coupon", title="Go 재팬 — 일본 호텔 50%", badge="일본",
      cat="hotel", benefit="일본 호텔 50% · 최대 10만 원", pct=50, cap_krw=100000, currency="KRW",
      expiry=None, expiry_text="소진 시까지 (매주 수요일 11:00 오픈)", regions=["japan"], url=T_GOJAPAN, calc=True,
      conditions=["매주 수요일 오전 11시 선착순", "트립닷컴 앱 전용", "사용 횟수 한정"]),
    e(id="trip-gojapan-hotel10", ota="trip", group="region", kind="coupon", title="Go 재팬 — 일본 호텔 10%", badge="일본",
      cat="hotel", benefit="일본 호텔 10% · 최대 1.5만 원", pct=10, cap_krw=15000, currency="KRW",
      expiry=None, expiry_text="소진 시까지 (매주 수요일 11:00 오픈)", regions=["japan"], url=T_GOJAPAN, calc=True,
      conditions=["매주 수요일 오전 11시 선착순", "트립닷컴 앱 전용"]),
    e(id="trip-gojapan-pack-hotel", ota="trip", group="region", kind="coupon", title="Go 재팬 쿠폰팩 — 일본 숙소 5% (3박)", badge="일본",
      cat="hotel", benefit="숙소 5% 할인 (3박)", pct=5, currency="KRW",
      expiry=None, expiry_text="소진 시까지", regions=["japan"], url=T_GOJAPAN, calc=False,
      conditions=["3박 예약", "일본 여행 쿠폰팩"]),
    e(id="trip-gojapan-airport10", ota="trip", group="region", kind="coupon", title="Go 재팬 쿠폰팩 — 공항픽업 10%", badge="일본",
      cat="airport", benefit="공항픽업 10% 할인", pct=10, currency="KRW",
      expiry=None, expiry_text="소진 시까지", regions=["japan"], url=T_GOJAPAN, calc=True,
      conditions=["일본에만 적용", "일본 여행 쿠폰팩"]),
    e(id="trip-gojapan-airport5", ota="trip", group="region", kind="coupon", title="Go 재팬 쿠폰팩 — 공항픽업 5%", badge="일본",
      cat="airport", benefit="공항픽업 5% 할인 (한도 없음)", pct=5, currency="KRW",
      expiry=None, expiry_text="소진 시까지", regions=["japan"], url=T_GOJAPAN, calc=False,
      conditions=["한도 없음", "일본 여행 쿠폰팩"]),
    e(id="trip-gojapan-car", ota="trip", group="region", kind="coupon", title="Go 재팬 쿠폰팩 — 렌터카 8%", badge="일본",
      cat="car", benefit="렌터카 8% 할인 (한도 없음)", pct=8, currency="KRW",
      expiry=None, expiry_text="소진 시까지", regions=["japan"], url=T_GOJAPAN, calc=True,
      conditions=["한도 없음", "일본 여행 쿠폰팩"]),

    e(id="trip-gothai-flight", ota="trip", group="region", kind="coupon", title="GO 태국 — 항공권 30%", badge="태국",
      cat="flight", benefit="항공권 30% · 최대 80,000원", pct=30, cap_krw=80000, currency="KRW",
      expiry=None, expiry_text="소진 시까지 (매주 수요일 12:00 오픈)", regions=["thailand"], url=T_GOTHAI, calc=True,
      conditions=["매주 수요일 낮 12시 선착순", "쿠폰 추가하기형(계정 저장)", "사용 횟수 한정"]),
    e(id="trip-gothai-hotel", ota="trip", group="region", kind="coupon", title="GO 태국 — 호텔 20%", badge="태국",
      cat="hotel", benefit="호텔 20% · 최대 30,000원", pct=20, cap_krw=30000, currency="KRW",
      expiry=None, expiry_text="소진 시까지 (매주 수요일 12:00 오픈)", regions=["thailand"], url=T_GOTHAI, calc=True,
      conditions=["매주 수요일 낮 12시 선착순", "쿠폰 추가하기형", "사용 횟수 한정"]),
    e(id="trip-gothai-airport10", ota="trip", group="region", kind="coupon", title="GO 태국 쿠폰팩 — 공항픽업 10%", badge="태국",
      cat="airport", benefit="공항픽업 10% 할인", pct=10, currency="KRW",
      expiry=None, expiry_text="소진 시까지", regions=["thailand"], url=T_GOTHAI, calc=True,
      conditions=["태국에만 적용", "태국 여행 쿠폰팩"]),
    e(id="trip-gothai-airport5", ota="trip", group="region", kind="coupon", title="GO 태국 쿠폰팩 — 공항픽업 5%", badge="태국",
      cat="airport", benefit="공항픽업 5% 할인 (한도 없음)", pct=5, currency="KRW",
      expiry=None, expiry_text="소진 시까지", regions=["thailand"], url=T_GOTHAI, calc=False,
      conditions=["한도 없음", "태국 여행 쿠폰팩"]),
    e(id="trip-gothai-car", ota="trip", group="region", kind="coupon", title="GO 태국 쿠폰팩 — 렌터카 8%", badge="태국",
      cat="car", benefit="렌터카 8% 할인 (한도 없음)", pct=8, currency="KRW",
      expiry=None, expiry_text="소진 시까지", regions=["thailand"], url=T_GOTHAI, calc=True,
      conditions=["한도 없음", "태국 여행 쿠폰팩"]),

    e(id="trip-vn-airport8", ota="trip", group="region", kind="coupon", title="Hello 베트남 — 공항픽업 8%", badge="베트남",
      cat="airport", benefit="공항픽업 8% 할인", pct=8, currency="KRW",
      expiry=None, expiry_text="소진 시까지", regions=["vietnam"], url=T_VN, calc=True,
      conditions=["베트남에만 적용", "쿠폰 발급받기형"]),
    e(id="trip-vn-airport5", ota="trip", group="region", kind="coupon", title="Hello 베트남 — 공항픽업 5%", badge="베트남",
      cat="airport", benefit="공항픽업 5% 할인 (한도 없음)", pct=5, currency="KRW",
      expiry=None, expiry_text="소진 시까지", regions=["vietnam"], url=T_VN, calc=False,
      conditions=["한도 없음", "쿠폰 발급받기형", "호텔 핫딜 최대 50%·투어 최대 30% 특가 병행"]),

    e(id="trip-id-airport10", ota="trip", group="region", kind="coupon", title="발리 그 이상, 인도네시아 — 공항픽업 10%", badge="인도네시아",
      cat="airport", benefit="공항픽업 10% 할인", pct=10, currency="KRW",
      expiry="2026-12-31", regions=["indonesia"], url=T_ID, calc=True,
      conditions=["인도네시아에만 적용", "쿠폰 발급받기형", "재고 소진 시 조기 종료"]),
    e(id="trip-id-airport5", ota="trip", group="region", kind="coupon", title="발리 그 이상, 인도네시아 — 공항픽업 5%", badge="인도네시아",
      cat="airport", benefit="공항픽업 5% 할인 (한도 없음)", pct=5, currency="KRW",
      expiry="2026-12-31", regions=["indonesia"], url=T_ID, calc=False,
      conditions=["한도 없음", "호텔 최대 50% 할인 특가 병행"]),
    e(id="trip-id-car", ota="trip", group="region", kind="coupon", title="발리 그 이상, 인도네시아 — 렌터카 8%", badge="인도네시아",
      cat="car", benefit="렌터카 8% 할인 (한도 없음)", pct=8, currency="KRW",
      expiry="2026-12-31", regions=["indonesia"], url=T_ID, calc=True,
      conditions=["한도 없음", "쿠폰 발급받기형", "앱 버전 7.5 이상"]),

    e(id="trip-cn-flight50", ota="trip", group="region", kind="coupon", title="GO 차이나 — 항공권 50% (화·목 11:00 · 다음 1/5 화·1/7 목)", badge="중국",
      cat="flight", benefit="중국 본토 도착 항공권 50% · 최대 10만 원", pct=50, cap_krw=100000, currency="KRW",
      expiry=None, expiry_text="소진 시까지 (매주 화·목 11:00 오픈) · 12/31 목 회차 종료 → 다음 1/5(화)·1/7(목) 11:00", regions=["china"], url=T_CN, calc=True,
      note="2027-01-02 03시 kr.trip.com GO 차이나 페이지(HTTP 200) 확인 — 상단 안내 '매주 화/목요일 오전 11시 선착순' · 프로모션 기간 '~ 종료 시까지' · 프로모션 ID '-' · 12/31(목) 11시 회차 종료, 다음 회차 2027-01-05(화)·2027-01-07(목) 오전 11시 · 항공 최대 50%(최대 10만 원) · 호텔 최대 50%(최대 5만 원) · 쿠폰 금액·수량·개별 상품 가격은 미확인 · 1/1(금)은 회차 없음(금요일은 「매주 금요일 티켓 1+1」)",
      conditions=["매주 화·목 오전 11시 선착순 — 다음 회차 2027-01-05(화)·01-07(목) 11:00", "트립닷컴 앱 전용", "중국 본토 도착 항공권"]),
    e(id="trip-cn-flight10", ota="trip", group="region", kind="coupon", title="GO 차이나 — 항공권 10% (화·목 · 다음 1/5·1/7)", badge="중국",
      cat="flight", benefit="항공권 10% · 최대 2만 원", pct=10, cap_krw=20000, currency="KRW",
      expiry=None, expiry_text="소진 시까지 (매주 화·목 11:00 오픈) · 12/31 목 회차 종료 → 다음 1/5(화)·1/7(목) 11:00", regions=["china"], url=T_CN, calc=False,
      conditions=["매주 화·목 오전 11시 쿠폰팩 — 다음 회차 2027-01-05(화)·01-07(목) 11:00", "트립닷컴 앱 전용", "중국 본토 도착 항공권"]),
    e(id="trip-cn-hotel5", ota="trip", group="region", kind="coupon", title="GO 차이나 쿠폰팩 — 호텔 5% (3박)", badge="중국",
      cat="hotel", benefit="호텔 5% 할인 (3박)", pct=5, currency="KRW",
      expiry=None, expiry_text="소진 시까지 (매주 목요일 11:00)", regions=["china"], url=T_CN, calc=False,
      conditions=["3박 예약", "목요일 쿠폰팩"]),
    e(id="trip-cn-airport10", ota="trip", group="region", kind="coupon", title="GO 차이나 쿠폰팩 — 공항픽업 10%", badge="중국",
      cat="airport", benefit="공항픽업 10% 할인", pct=10, currency="KRW",
      expiry=None, expiry_text="소진 시까지", regions=["china"], url=T_CN, calc=True,
      conditions=["중국에만 적용", "목요일 쿠폰팩"]),
    e(id="trip-cn-airport5", ota="trip", group="region", kind="coupon", title="GO 차이나 쿠폰팩 — 공항픽업 5%", badge="중국",
      cat="airport", benefit="공항픽업 5% 할인 (한도 없음)", pct=5, currency="KRW",
      expiry=None, expiry_text="소진 시까지", regions=["china"], url=T_CN, calc=False,
      conditions=["한도 없음"]),
    e(id="trip-cn-car", ota="trip", group="region", kind="coupon", title="GO 차이나 쿠폰팩 — 렌터카 8%", badge="중국",
      cat="car", benefit="렌터카 8% 할인 (한도 없음)", pct=8, currency="KRW",
      expiry=None, expiry_text="소진 시까지", regions=["china"], url=T_CN, calc=True,
      conditions=["한도 없음", "목요일 쿠폰팩"]),
    e(id="trip-cn-activity6", ota="trip", group="region", kind="coupon", title="GO 차이나 쿠폰팩 — 액티비티 6%", badge="중국",
      cat="activity", benefit="액티비티 6% · 최대 5,955원", pct=6, cap_krw=5955, currency="KRW",
      expiry=None, expiry_text="소진 시까지", regions=["china"], url=T_CN, calc=True,
      conditions=["목요일 쿠폰팩"]),
    e(id="trip-cn-train", ota="trip", group="region", kind="coupon", title="GO 차이나 쿠폰팩 — 중국 기차표 신규 회원", badge="중국",
      cat="transport", benefit="최대 5,629원 할인", currency="KRW",
      expiry=None, expiry_text="소진 시까지", regions=["china"], url=T_CN, calc=False,
      conditions=["중국 기차표 신규 회원", "트립닷컴 앱 전용"]),

    e(id="trip-syd-flight50", ota="trip", group="region", kind="coupon", title="꿈꾸던 여행 시드니 — 항공권 50%", badge="호주",
      cat="flight", benefit="항공권 50% · 최대 10만 원", pct=50, cap_krw=100000, currency="KRW",
      expiry="2027-02-14", regions=["australia"], url=T_SYD, calc=True,
      conditions=["매일 오전 11시 선착순 (앱 전용)", "한국 출발 호주 뉴사우스웨일스주행", "회원 ID당 1회 · KRW 결제", "탑승 2027-08-31 출발까지"]),
    e(id="trip-syd-hotel50", ota="trip", group="region", kind="coupon", title="꿈꾸던 여행 시드니 — 호텔 50%", badge="호주",
      cat="hotel", benefit="호텔 50% · 최대 10만 원", pct=50, cap_krw=100000, currency="KRW",
      expiry="2027-02-14", regions=["australia"], url=T_SYD, calc=True,
      conditions=["매일 오전 11시 선착순 (앱 전용)", "호주 NSW 지역 호텔", "회원 ID당 1회 · KRW 결제", "뉴캐슬 지역 일부 숙소 제외"]),
    e(id="trip-syd-flight10", ota="trip", group="region", kind="coupon", title="꿈꾸던 여행 시드니 — 항공권 10%", badge="호주",
      cat="flight", benefit="항공권 10% · 최대 5만 원", pct=10, cap_krw=50000, currency="KRW",
      expiry="2027-02-14", regions=["australia"], url=T_SYD, calc=False,
      conditions=["매일 오전 11시 선착순", "한국 출발 호주 NSW행"]),
    e(id="trip-syd-hotel10", ota="trip", group="region", kind="coupon", title="꿈꾸던 여행 시드니 — 호텔 10%", badge="호주",
      cat="hotel", benefit="호텔 10% · 최대 5만 원", pct=10, cap_krw=50000, currency="KRW",
      expiry="2027-02-14", regions=["australia"], url=T_SYD, calc=False,
      conditions=["매일 오전 11시 선착순", "호주 NSW 지역 호텔"]),

)

# --- 2026-12-22 신규 확인 (진행 중 유지): 조선호텔 브랜드위크 · 겨울 인기 온수 풀빌라 ---
add(
    e(id="trip-josun-brandweek", ota="trip", group="coupon", kind="coupon", title="[호텔 브랜드 위크] 조선호텔앤리조트 — 최대 30% (1/3 23:59 마감 · D-1)", badge="조선호텔",
      cat="hotel", benefit="최대 30% + 20만 원 이상 구매 시 최대 3만 원 선착순 쿠폰", pct=30, currency="KRW",
      expiry="2027-01-03", expiry_text="예약 2026-12-21~2027-01-03 · 숙박 2026-12-21~2027-04-30", regions=["korea"], url=T_JOSUN, calc=False, featured=True, featured_rank=0,
      note="2027-01-02 kr.trip.com 조선호텔 브랜드위크 페이지(HTTP 200) 유지 확인 — 예약 2026-12-21~2027-01-03 23:59 마감 D-1 · 숙박 2027-04-30까지",
      conditions=["조선호텔앤리조트 참여 호텔", "20만 원 이상 구매 시 최대 3만 원 선착순 쿠폰 (페이지 표기)", "수영장 추가 이용 특전 (페이지 표기)", "트립닷컴 앱으로 접속해 예약·결제 시 쿠폰 적용", "KRW 결제 · 숙박 2027-04-30까지(호텔별 상이)"]),
    e(id="trip-winter-poolvilla", ota="trip", group="coupon", kind="coupon", title="겨울 인기 온수 풀빌라 특가전 — 최대 21%", badge="국내",
      cat="hotel", benefit="전국 인기 펜션·온수 풀빌라 최대 21%", pct=21, currency="KRW",
      expiry="2026-12-31", expiry_text="예약 2026-12-01~12-31 · 숙박 2026-12-01~2027-05-24", regions=["korea"], url=T_POOLVILLA, calc=False,
      conditions=["전국 인기 펜션·온수 풀빌라", "숙박 2026-12-01~2027-05-24 (숙소별 상이)", "트립닷컴 앱으로 접속해 첫 예약·결제 시 쿠폰 적용", "KRW 결제"]),
)

# --- 2026-12-29 신규 확인 → 2026-12-30 갱신: 트리니티항공 원데이(수, 오늘) · Go 재팬(수) · 트리니티항공 얼리버드 라이브 · 국제선 빅세일(본문 확인) · 전라·충청 위클리 숙박 대전 · 금요일 티켓 1+1 신년 회차 ---
TRINITY_LIVE_CONDS = ["트립닷컴 앱(한국어 8.39.2 이상)·웹", "회원 ID당 1회 · 1개 주문당 1개 · 다른 할인 중복 불가", "KRW 결제 시에만 적용", "수량 소진 시 조기 마감"]
add(
    e(id="trip-easter-one-day", ota="trip", group="coupon", kind="coupon", title="이스타항공 원데이 단독 프로모션 — 매주 목요일 하루 (오늘 12/31 목 · 23:59 마감)", badge="오늘(목)",
      cat="flight", benefit="트립닷컴 한정 이스타항공 국내선·국제선 원데이 단독 프로모션 · 매주 목요일 · 탑승 ~2027-03-27", currency="KRW",
      expiry=None, expiry_text="매주 목요일 00:00:00~23:59:59 (KST) · 오늘(12/31 목) 23:59 마감 · 탑승 ~2027-03-27", url=T_EASTER_ONE, calc=False, featured=True, featured_rank=0,
      note="2027-01-02 03시 kr.trip.com '이스타항공 목요 단독 특가' 페이지(HTTP 200) 확인 — 약관 프로모션명 '이스타항공 원데이 단독 프로모션' · 진행기간 '매주 목요일 00:00:00~23:59:59 (KST)' · 진행플랫폼 트립닷컴 웹·앱 · 주요혜택 '트립닷컴 한정 이스타항공 원데이 단독 프로모션' · 적용탑승기간 국제선·국내선 ~2027-03-27 · 회원 · KRW · 한정 수량 선착순 · 정적 HTML 약관은 '예약 규정 (ID: -)' — 프로모션 ID는 정적 본문에 없어 미확인(12/30 트리니티 원데이 KR-8758과 혼동 금지) · 개별 노선·가격은 페이지에서 확인 · 요일 캠페인: 월 제주항공 / 화 진에어 / 수 트리니티항공+Go 재팬 / 목 이스타+GO 차이나 / 금 티켓 1+1",
      conditions=["매주 목요일 00:00:00~23:59:59 (KST) — 오늘(12/31 목) 23:59까지", "국제선·국내선 적용탑승기간 ~2027-03-27", "트립닷컴 회원 · KRW · 한정 수량 선착순", "프로모션 ID는 정적 페이지에 미표기(미확인) — 개별 노선·가격은 페이지에서 확인"]),
    e(id="trip-trinity-live-flight10", ota="trip", group="coupon", kind="coupon", title="트리니티항공 얼리버드 라이브 — 트리니티항공 한국 출발 국제선 10% 쿠폰 (1/3 23:59 마감 · D-1)", badge="트리니티항공",
      cat="flight", benefit="트리니티항공 한국 출발 국제선 10% · 최대 50,000원", pct=10, cap_krw=50000, currency="KRW",
      expiry="2027-01-03", expiry_text="쿠폰 유효 2027-01-03 23:59 · 진행 2026-12-28~2027-01-03 · 탑승 ~2027-10-30", url=T_TRINITY_LIVE, calc=True, featured=True, featured_rank=0,
      note="2027-01-02 kr.trip.com \'트리니티항공 얼리버드 단독 특가 라이브\' 페이지(HTTP 200)·약관 재확인 — 진행기간 2026-12-28~2027-01-03 (KST) · 탑승 ~2027-10-30 (노선별 상이) · 프로모션 ID KR-58409 (12/21~27 대한항공 라이브 페이지와 같은 ID — 템플릿 재사용·오기 추정) · 정적 할인코드 문자열 오늘도 없음(앱·결제 단계 직접 입력형) — 코드명 미확인 · 12/28 11:00~12:00 라이브 방송과 라이브 선착순 깜짝쿠폰은 12/28 방송으로 종료 · 약관 병기: '12월 24일~26일 발급되는 매일 열리는 10% 쿠폰의 경우 최대 25,000원' · 취소 시 유효기간 내·수량 남았을 때 재사용 가능이라고 약관에 명시 · 2027-01-02 페이지 HTTP 200 유지 확인(1/3 23:59 마감 D-1)",
      conditions=["트리니티항공 한국 출발 국제선 항공권", "탑승 2027-10-30까지 (노선별 상이)"] + TRINITY_LIVE_CONDS),
    e(id="trip-trinity-live-flight8", ota="trip", group="coupon", kind="coupon", title="트리니티항공 얼리버드 라이브 — 트리니티항공 한국 출발 국제선 8% 쿠폰", badge="트리니티항공",
      cat="flight", benefit="트리니티항공 한국 출발 국제선 8% · 최대 20,000원", pct=8, cap_krw=20000, currency="KRW",
      expiry="2027-01-03", expiry_text="쿠폰 유효 2027-01-03 23:59", url=T_TRINITY_LIVE, calc=True,
      conditions=["트리니티항공 한국 출발 국제선 항공권", "탑승 2027-10-30까지 (노선별 상이)"] + TRINITY_LIVE_CONDS),
    e(id="trip-trinity-live-hotel10", ota="trip", group="coupon", kind="coupon", title="트리니티항공 얼리버드 라이브 — 호텔 10% 쿠폰", badge="트리니티항공",
      cat="hotel", benefit="전 세계 호텔(일부 제외) 10% · 최대 50,000원", pct=10, cap_krw=50000, currency="KRW",
      expiry="2027-01-03", expiry_text="쿠폰 유효 2027-01-03 23:59", url=T_TRINITY_LIVE, calc=True,
      conditions=["전 세계 호텔 (일부 제외)", "일부 호텔·객실 요금제 제외"] + TRINITY_LIVE_CONDS),
    e(id="trip-trinity-live-hotel20", ota="trip", group="coupon", kind="coupon", title="트리니티항공 얼리버드 라이브 — 소노벨·파나크·소노캄 지정 호텔 20% 쿠폰", badge="트리니티항공",
      cat="hotel", benefit="소노벨 비발디파크·파나크 영덕·소노벨 제주·소노캄 델피노 20% · 최대 50,000원", pct=20, cap_krw=50000, currency="KRW",
      expiry="2027-01-03", expiry_text="쿠폰 유효 2027-01-03 23:59", regions=["korea"], url=T_TRINITY_LIVE, calc=True,
      conditions=["지정 호텔: 소노벨 비발디파크 · 파나크 영덕 바이 소노벨 · 소노벨 제주 · 소노캄 델피노", "일부 객실·요금제 제외"] + TRINITY_LIVE_CONDS),
    e(id="trip-trinity-live-php10", ota="trip", group="coupon", kind="coupon", title="트리니티항공 얼리버드 라이브 — 항공+호텔 10% 쿠폰", badge="트리니티항공",
      cat="package", benefit="트리니티항공 한국 출발 국제선+호텔 10% · 최대 50,000원", pct=10, cap_krw=50000, currency="KRW",
      expiry="2027-01-03", expiry_text="쿠폰 유효 2027-01-03 23:59", url=T_TRINITY_LIVE, calc=True,
      conditions=["트리니티항공 한국 출발 국제선 + 호텔"] + TRINITY_LIVE_CONDS),
    e(id="trip-trinity-bigsale", ota="trip", group="coupon", kind="coupon", title="[트립닷컴x트리니티항공] 국제선 인기 노선 빅세일 — 밴쿠버·바르셀로나·자카르타·소노 최대 74%", badge="트리니티항공",
      cat="flight", benefit="밴쿠버·바르셀로나·자카르타 등 국제선 인기 노선 단독 특가 · 소노호텔앤리조트 최대 74% 할인 · 렌터카·공항픽업 쿠폰", currency="KRW",
      expiry="2027-01-03", expiry_text="진행 2026-12-28~2027-01-03 · 탑승 2026-12-28~2027-10-30", url=T_TRINITY_BIG, calc=False,
      note="2027-01-02 kr.trip.com 트리니티항공 국제선 인기 노선 빅세일 페이지(HTTP 200, 302,400B) 확인 — 제목 '트리니티항공 단독 특가, 요즘은 다 트립이야' · 약관: 프로모션명 트리니티항공 특가 프로모션 · 진행기간 2026-12-28~2027-01-03 · 적용탑승기간 2026-12-28~2027-10-30 · 적용언어 한국어 · KRW · 회원 · 한정 수량 선착순 · 프로모션 ID '-'(미기재) · 본문: 밴쿠버·바르셀로나·자카르타 노선 특가, 인천-밴쿠버 스케줄, 이코노미·비즈니스 노선 특가, 소노호텔앤리조트 최대 74% 할인, 렌터카·공항 픽업 쿠폰 · 입력형 코드 문자열 없음 · 노선별 가격은 동적 노출로 미확인 · 2027-01-02 페이지 HTTP 200 유지 확인(1/3 23:59 마감 D-1)",
      conditions=["진행기간 2026-12-28~2027-01-03", "탑승 2026-12-28~2027-10-30", "트립닷컴 회원 · KRW · 한정 수량 선착순", "입력형 할인코드 없음 — 페이지에서 확인"]),
    e(id="trip-weekly-jeolla-chungcheong", ota="trip", group="coupon", kind="coupon", title="[위클리 숙박 대전] 전라·충청 지역전 호텔 특가 — 최대 30% (1/3 23:59 마감 · D-1)", badge="전라·충청",
      cat="hotel", benefit="전라·충청 인기 호텔 최대 30% + 신규회원 첫 호텔 최대 13,000원", pct=30, currency="KRW",
      expiry="2027-01-03", expiry_text="예약 2026-12-28~2027-01-03 · 숙박 2026-12-28~2027-06-30", regions=["korea"], url=T_WEEKLY_JJ, calc=False, featured=True, featured_rank=1,
      note="2027-01-02 kr.trip.com 위클리 숙박 대전 페이지(HTTP 200) 확인 · 진행기간 2026-12-28~2027-01-03 · 숙박 2026-12-28~2027-06-30(호텔별 상이) · 최대 30% + 트립닷컴 신규회원 첫 예약 시 최대 13,000원 할인코드 · 12/28 게시본 할인코드 페이지 일정표 신규 등재(12/21~27 서울 지역 호텔 특가와 지역이 다름) · 2027-01-02 페이지 HTTP 200 유지 확인(1/3 23:59 마감 D-1)",
      conditions=["전라·충청 지역 호텔·리조트·게스트하우스", "트립닷컴 앱으로 접속해 호텔 첫 예약·결제 시 쿠폰 적용", "숙박 2026-12-28~2027-06-30 (호텔별 상이)", "KRW 결제 · 선착순 조기 마감 가능"]),
    e(id="trip-friday-1plus1-newyear", ota="trip", group="coupon", kind="coupon", title="매주 금요일 티켓 1+1 — 신년 회차 (주말 진행 · ~1/3 23:59 마감 · 다음 정기 회차 1/8 금)", badge="신년 회차",
      cat="activity", benefit="테마파크·교통패스 1+1 / 반값 · 지정 테마파크 90% 할인(1/1 낮 12시 회차) · 당일투어 반값(매주 목 00:00) · eSIM 50%(매주 수 00:00 전)", currency="KRW",
      expiry="2027-01-03", expiry_text="프로모션 기간 2026-12-31 00:00 ~ 2027-01-03 23:59 (GMT+9) · 1+1 판매는 매주 금요일 00:00 → 신년 회차 1/1(금) 시작 · 다음 정기 회차 1/8(금)", url=T_FRIDAY, calc=False, featured=True, featured_rank=1,
      note="2027-01-02 kr.trip.com '매주 금요일 티켓 1+1' 페이지(HTTP 200) 유지 확인 — 프로모션 기간 2026-12-31 00:00 ~ 2027-01-03 23:59 (GMT+9) · 이벤트 주간 '매주 목요일~일요일' · 1+1 프로모션 상품은 매주 금요일 00:00(GMT+9) 판매(신년 회차 1/1 00:00 시작) · 1/1 낮 12시 지정 테마파크 한정 90% 할인 회차는 종료 · 당일투어 반값은 매주 목요일 00:00, eSIM 50%는 매주 수요일 00:00 전 업데이트 · 수량 한정 선착순 · 주문 페이지에서 '1개 구매 시 1개 무료' 선택 · 다음 정기 회차 2027-01-08(금)",
      conditions=["프로모션 기간 2026-12-31 00:00 ~ 2027-01-03 23:59 (GMT+9)", "1+1 상품은 매주 금요일 00:00(GMT+9) 판매 — 신년 회차 1/1(금) 시작 · 다음 정기 회차 1/8(금)", "지정 테마파크 90% 할인은 1/1(금) 낮 12시 회차 — 종료 (수량 한정 선착순 · 앱 7.5 이상 또는 웹)", "당일투어 반값(매주 목 0시) · eSIM 50%(매주 수 0시 전 업데이트) — 페이지에서 확인", "수량 한정 선착순"]),
)

# --- 2026-12-27 23:59 종료: 대한항공 전노선 특가 라이브(10종) · 국제선 인기 노선 빅세일 · 서울 호텔 특가 · 위클리 숙소 대전 서울 · 매주 금요일 티켓 1+1 주간 · 슈퍼 멤버스데이 → EXPIRED 이동 ---
CURRENT_OTA = "trip"
add_expired(
    dict(code="KBVISAH20", title="KB국민 Visa 해외 호텔 20% 할인", benefit="20% 할인 · 최대 USD 100", status="발급 소진 (2026-12-18 20:00 확인)", url="https://kr.trip.com/sale/w/5921/visakb.html", note="예약 2026-11-10~12-31 예정이었으나 페이지에 '발급 소진' 표시"),
    dict(code=None, title="KB국민 Visa 해외 항공 15% 할인", benefit="15% 할인 · 최대 USD 100", status="발급 소진 (2026-12-18 20:00 확인)", url="https://kr.trip.com/sale/w/5921/visakb.html", note="코드 문자열 미노출 · 페이지에 '발급 소진' 표시"),
    dict(code="SMVISA15", title="Visa 삼성카드 호텔 15% 할인", benefit="15% 할인 · 최대 USD 80", status="프로모션 종료 (쿠폰 카드 '프로모션 종료' 표시 · 2027-01-02 재확인)", url="https://kr.trip.com/sale/w/2433/visasamsung.html", note="2027-01-02 kr.trip.com Visa 삼성카드 페이지(HTTP 200) 약관상 기간은 2026-10-01~2027-02-28이나 쿠폰 카드가 '프로모션 종료'로 표시 — 유효 코드 아님"),
    dict(code="SMVISA10", title="Visa 삼성카드 항공 10% 할인", benefit="10% 할인 · 최대 USD 80", status="프로모션 종료 (쿠폰 카드 '프로모션 종료' 표시 · 2027-01-02 재확인)", url="https://kr.trip.com/sale/w/2433/visasamsung.html", note="2027-01-02 kr.trip.com Visa 삼성카드 페이지(HTTP 200) 약관상 기간은 2026-10-01~2027-02-28이나 쿠폰 카드가 '프로모션 종료'로 표시 — 유효 코드 아님"),
    dict(code="TRIPH5", title="호텔 5% 할인 (외부 안내에만 노출)", benefit="5% 할인 · 최대 15,000원", status="공식 페이지에서 확인 불가", url=T_PROMO, note="외부 블로그·커뮤니티에만 '2026-12-31까지'로 소개 — 공식 페이지에서 코드 원문·약관 미확인"),
    dict(code="LPF3", title="항공 3% 할인 (외부 안내에만 노출)", benefit="3% 할인 · 최대 12,000원", status="공식 페이지에서 확인 불가", url=T_PROMO, note="외부 블로그·커뮤니티에만 '2026-12-31까지'로 소개 — 공식 페이지에서 코드 원문·약관 미확인"),
    dict(code=None, title="화려함 가득한 마카오 — 항공 5만 원 할인 (마카오 프로모션 종료)", benefit="30만 원 이상 예약 시 5만 원 즉시 할인", status="12/26 23:59 만료 (마카오 프로모션 종료)", url=T_MACAU, note="12/27 03시 확인 — 진행기간 2026-11-21~12-26, 할인코드 유효기간 ~2026.12.26 23:59 (KST) 만료"),
    dict(code=None, title="화려함 가득한 마카오 — 호텔 4만 원 할인 (마카오 프로모션 종료)", benefit="20만 원 이상 예약 시 4만 원 즉시 할인", status="12/26 23:59 만료 (마카오 프로모션 종료)", url=T_MACAU, note="12/27 03시 확인 — 진행기간 2026-11-21~12-26, 할인코드 유효기간 ~2026.12.26 23:59 (KST) 만료"),
    dict(code=None, title="대한항공 라이브 — 대한항공 한국 출발 국제선 50% 선착순 라이브 쿠폰 (종료)", benefit="대한항공 한국 출발 국제선 50% · 최대 10만 원", status="12/27 23:59 만료 (대한항공 라이브 기간 종료)", url=T_KE_LIVE, note="2026-12-28 03시 확인 — 진행기간 2026-12-21~12-27 (약관 ID KR-58409) · 할인코드 유효기간 2026-12-27 23:59 (KST) 만료 · 페이지는 200으로 남아 있으나 쿠폰 사용 불가"),
    dict(code=None, title="대한항공 라이브 — 항공+호텔 50% 선착순 라이브 쿠폰 (종료)", benefit="대한항공 항공+호텔 50% · 최대 10만 원", status="12/27 23:59 만료 (대한항공 라이브 기간 종료)", url=T_KE_LIVE, note="2026-12-28 03시 확인 — 진행기간 2026-12-21~12-27 · 할인코드 유효기간 2026-12-27 23:59 (KST) 만료"),
    dict(code=None, title="대한항공 라이브 — 라이브 참여 호텔 20% 선착순 라이브 쿠폰 (종료)", benefit="라이브 참여 호텔 20% · 최대 5만 원", status="12/27 23:59 만료 (대한항공 라이브 기간 종료)", url=T_KE_LIVE, note="2026-12-28 03시 확인 — 진행기간 2026-12-21~12-27 · 할인코드 유효기간 2026-12-27 23:59 (KST) 만료"),
    dict(code=None, title="대한항공 라이브 — 일본 eSIM 50% 선착순 라이브 쿠폰 (종료)", benefit="일본 eSIM 50% · 최대 2,000원", status="12/27 23:59 만료 (대한항공 라이브 기간 종료)", url=T_KE_LIVE, note="2026-12-28 03시 확인 — 진행기간 2026-12-21~12-27 · 할인코드 유효기간 2026-12-27 23:59 (KST) 만료"),
    dict(code=None, title="대한항공 라이브 — 일본 렌터카 50% 선착순 라이브 쿠폰 (종료)", benefit="일본 렌터카 50% · 최대 25,000원", status="12/27 23:59 만료 (대한항공 라이브 기간 종료)", url=T_KE_LIVE, note="2026-12-28 03시 확인 — 진행기간 2026-12-21~12-27 · 할인코드 유효기간 2026-12-27 23:59 (KST) 만료"),
    dict(code=None, title="대한항공 라이브 — 대한항공 국제선 항공권 10% 쿠폰 (종료)", benefit="대한항공 한국 출발 국제선 10% · 최대 5만 원", status="12/27 23:59 만료 (대한항공 라이브 기간 종료)", url=T_KE_LIVE, note="2026-12-28 03시 확인 — 진행기간 2026-12-21~12-27 · 상시 쿠폰 5종 모두 유효기간 2026-12-27 23:59 (KST) 만료"),
    dict(code=None, title="대한항공 라이브 — 대한항공 국제선 항공권 8% 쿠폰 (종료)", benefit="대한항공 한국 출발 국제선 8% · 최대 25,000원", status="12/27 23:59 만료 (대한항공 라이브 기간 종료)", url=T_KE_LIVE, note="2026-12-28 03시 확인 — 진행기간 2026-12-21~12-27 · 할인코드 유효기간 2026-12-27 23:59 (KST) 만료"),
    dict(code=None, title="대한항공 라이브 — 호텔 10% 쿠폰 (종료)", benefit="호텔 10% · 최대 35,000원", status="12/27 23:59 만료 (대한항공 라이브 기간 종료)", url=T_KE_LIVE, note="2026-12-28 03시 확인 — 진행기간 2026-12-21~12-27 · 할인코드 유효기간 2026-12-27 23:59 (KST) 만료"),
    dict(code=None, title="대한항공 라이브 — 지정 호텔 20% 쿠폰 (종료)", benefit="지정 호텔 20% · 최대 5만 원", status="12/27 23:59 만료 (대한항공 라이브 기간 종료)", url=T_KE_LIVE, note="2026-12-28 03시 확인 — 진행기간 2026-12-21~12-27 · 할인코드 유효기간 2026-12-27 23:59 (KST) 만료"),
    dict(code=None, title="대한항공 라이브 — 항공+호텔 10% 쿠폰 (종료)", benefit="항공+호텔 10% · 최대 5만 원", status="12/27 23:59 만료 (대한항공 라이브 기간 종료)", url=T_KE_LIVE, note="2026-12-28 03시 확인 — 진행기간 2026-12-21~12-27 · 할인코드 유효기간 2026-12-27 23:59 (KST) 만료"),
    dict(code=None, title="[위클리 숙박 대전] 서울 지역전 호텔 특가 — 최대 45% (종료)", benefit="서울 인기 호텔 최대 45% + 신규회원 첫 호텔 최대 13,000원", status="12/27 23:59 예약 마감 (진행기간 종료)", url=T_WEEKLY_SEOUL, note="2026-12-28 03시 확인 — 약관 진행기간 2026-12-21~2026-12-27 · 할인코드 페이지 일정표 '서울 호텔 특가 26년 12월 21일 ~ 12월 27일'"),
    dict(code=None, title="서울 호텔 특가 — 호텔 즉시 할인 최대 10% 할인코드 (종료)", benefit="서울 호텔 즉시 할인 최대 10%", status="12/27 23:59 예약 마감 (진행기간 종료)", url=T_WEEKLY_SEOUL, note="2026-12-28 03시 확인 — 진행기간 2026-12-21~2026-12-27 만료"),
    dict(code=None, title="[트립닷컴x대한항공] 국제선 인기 노선 빅세일 (종료)", benefit="대한항공 국제선 인기 노선 단독 특가 (히로시마·발리·멜버른 등)", status="12/27 23:59 만료 (진행기간 종료)", url=T_KE_BIG, note="2026-12-28 03시 확인 — 약관 진행기간 2026-12-21~12-27 만료"),
    dict(code=None, title="슈퍼 멤버스데이 — 12/24~12/27 (12/26·12/27 회차 공식 미게시 · 종료)", benefit="12/24~12/27 항공·호텔 쿠폰 + 12/27 하루 항공·호텔 7% 트립코인", status="12/27 23:59 기간 종료", url=T_MEMBERSDAY, note="2026-12-28 03:4x 브라우저 DOM 확인 — 노출 탭은 '12.24 | 오전 11시'·'12.25 | 낮 12시' 두 개뿐, 12.26·12.27·12.28 문자열 없음 → 12/26·12/27 회차는 공식 게시 없이 종료 · 후속 회차·신규 탭 공지 없음 · 7% 트립코인 약관도 2026-12-27 00:00~23:59 (GMT+9)로 기간 경과"),
    dict(code=None, title="매주 금요일 티켓 1+1 — 주간(12/24~12/27) (종료)", benefit="테마파크·교통패스 1+1 / 반값 (12/25 회차 종료)", status="12/27 23:59 만료 (주간 프로모션 종료)", url=T_FRIDAY, note="2026-12-28 03시 확인 — 약관 프로모션 기간 2026-12-24 00:00~12-27 23:59 (GMT+9) 만료 · 페이지 문구 '12월 25일 12시' 그대로, 다음 회차 정보 미게시"),
    dict(code=None, title="제주항공 원데이 단독 프로모션 — 매주 월요일 하루 (12/28 회차 종료 · 다음 1/4)", benefit="트립닷컴 한정 제주항공 국제선·국내선 원데이 단독 프로모션 · 회원 한정 수량 선착순", status="12/28 23:59 회차 종료 (다음 회차 2027-01-04 월)", url=T_JEJU_ONE, note="2026-12-29 03시 확인 — 약관 '진행기간: 매주 월요일 00:00:00~23:59:59 (KST)' · 국제선·국내선 탑승 ~2027-03-27 · 페이지는 HTTP 200 유지 · 오늘(12/29 화)은 진에어 원데이"),
    dict(code=None, title="진에어 원데이 단독 프로모션 — 매주 화요일 하루 (12/29 회차 종료 · 다음 1/5)", benefit="트립닷컴 한정 진에어 국내선·국제선 원데이 단독 프로모션 · 회원 한정 수량 선착순", status="12/29 23:59 회차 종료 (다음 회차 2027-01-05 화)", url=T_JINAIR_ONE, note="2026-12-30 03시 확인 — 약관 '진행기간: 매주 화요일 00:00:00 ~ 23:59:59 (KST)' · 국내선·국제선 적용탑승기간 ~2027-03-27 · 페이지는 HTTP 200 유지 · 정적 할인코드 문자열 없음"),
    dict(code=None, title="트리니티항공 원데이 단독 프로모션 — 매주 수요일 하루 (12/30 회차 종료 · 다음 1/6)", benefit="트립닷컴 한정 트리니티항공 국내선·국제선 원데이 단독 프로모션 · 회원 한정 수량 선착순", status="12/30 23:59 회차 종료 (다음 회차 2027-01-06 수)", url=T_TRINITY_ONE, note="2027-01-02 03시 확인 — 약관 '진행기간: 매주 수요일 00:00:00~23:59:59 (KST)' · 프로모션 ID KR-8758 · 국제선·국제선 탑승 ~2027-03-27 · 페이지 HTTP 200 유지 · 오늘(12/31 목)은 이스타항공 원데이 + GO 차이나 목 회차 · 12/31 00:00부터 금요일 티켓 1+1 신년 회차 시작"),
)

# --- 2027-01-01 00:00: 12/31 예약 마감·종료 확인 → EXPIRED 추가 (트립닷컴 카드사·항공사 프로모션) ---
CURRENT_OTA = "trip"
add_expired(
    dict(code=None, title="KB국민 Visa × 트립닷컴 카드 프로모션 (예약 ~2026-12-31)", benefit="KB국민 Visa 카드 전용 할인", status="예약 2026-12-31 마감 (2027년 1월 연장 공지 미확인)", url="https://kr.trip.com/sale/w/5921/visakb.html", note="2027-01-02 03시 kr.trip.com KB국민 Visa 페이지(HTTP 200) 확인 — 예약 기한 2026-12-31 종료 · 2027년 1월 연장 공지 미확인 · 이 페이지의 12월 신규 안내 코드는 확인되지 않음"),
    dict(code="NHTRIP6 / NHTRIP3 / NHTRIP4", title="NH농협카드 × 트립닷컴 호텔 6% / 항공 3% / 액티비티 4% (예약 ~2026-12-31 종료)", benefit="NH농협카드 전용 추가 할인", status="종료 — NH농협 공식 페이지 '지난 이벤트' 전환 확인 (2026.01.01~2026.12.31 · 2027년 1월 연장 공지 없음)", url="https://card.nonghyup.com/servlet/IpCb2002R.act?EVT_CRT_SQNO=4369", note="2027-01-02 NH농협카드 공식 이벤트 페이지(HTTP 200) '지난 이벤트' 표기 확인 — 2026.01.01~2026.12.31 종료 · 쿠폰코드 호텔 NHTRIP6·항공 NHTRIP3·액티비티 NHTRIP4 · 2027년 1월 연장 공지 없음"),
    dict(code=None, title="항공사별 12월 한정 프로모션 — [x진에어]·[x티웨이]·[x이스타]·[x제주항공]·[x대한항공] 2종 · 롯데 국내 인기 관광지", benefit="항공사별 12월 특가 쿠폰", status="12/31 종료 표기 (2027-01-01 확인)", url=T_PROMO, note="2027-01-02 03시 kr.trip.com 항공권 할인코드 허브(2026-12-31 업데이트본, HTTP 200) 확인 — 해당 항목 12/31 종료 표기 그대로 · 이들 프로모션의 개별 코드·상세 약관은 사이트에 별도 등재된 바 없음"),
)

# =====================================================================
# 2) KLOOK  (조사 시각 2026-12-18, klook.com/ko/deals/ 공식 쿠폰센터)
# =====================================================================
K_DEALS = "https://www.klook.com/ko/deals/"
K_FAQ = "https://www.klook.com/ko/faq/category-63-question-955/"
K_CARDS = "https://www.klook.com/ko/deals/"

add(
    e(id="klook-protectkr26", ota="klook", group="common", title="클룩 여행 보험 30% 할인", code="PROTECTKR26",
      cat="insurance", benefit="30% 할인 · 최대 KRW 2,200", pct=30, cap_krw=2200, currency="ANY",
      expiry="2026-12-31", expiry_text="2027-01-01 00:59:59 (KST) · 오늘(12/31) 23:59:59까지 사용", url=K_DEALS, calc=True,
      note="2027-01-02 클룩 쿠폰센터 12개 지역 탭 공통 노출 재확인 (batch 171461) · 최대 KRW 2,200 · 최소 구매 금액 없음 · 선착순 · 종료 epoch 2027-01-01 00:59:59 KST = 오늘(12/31) 23:59:59까지 사용 (D-0)",
      conditions=["선착순 · 다른 쿠폰 중복 불가"]),
    e(id="klook-tna10", ota="klook", group="common", title="엄선된 투어 및 활동 10% 할인", code="TNA10OFF2026AID",
      cat="activity", benefit="10% 할인 · 최대 USD 30 (약 KRW 40,010)", pct=10, cap_usd=30, currency="ANY",
      expiry="2027-01-01", expiry_text="2027-01-01 00:59:59 (KST) · 오늘(12/31) 23:59:59까지 사용", url=K_DEALS, calc=True,
      note="2027-01-02 클룩 쿠폰센터 재확인 · 내장 데이터 최대 할인 금액 KRW 40,010(약 USD 30) · 노출 7개 탭(1010·1011·1013·1015·1016·1019·364901) — 1017·1018 탭은 중국 본토와 같은 3종 표시 · 종료 epoch 2027-01-01 00:59:59 KST (batch 175507)",
      conditions=["선택된 투어·액티비티 상품 대상", "1인 1회 · 선착순(수량 한정)", "코드끼리는 중복 가능하지만 타 결제 쿠폰과는 중복 불가"]),
)

# --- 2026-12-23 신규 확인: 유로카(Europcar) 렌터카 30% 할인 (KR20OFFEUROPCAR 교체) ---
add(
    e(id="klook-europcar30", ota="klook", group="car", title="유로카(Europcar) 렌터카 30% 할인", code="KR30OFFEUROPCAR",
      cat="car", benefit="30% 할인 · 최대 KRW 90,000", pct=30, cap_krw=90000, min_krw=250000, currency="KRW",
      expiry="2027-01-08", expiry_text="2027-01-08 23:59:59 (KST)",
      note="2027-01-02 클룩 쿠폰센터 말레이시아 탭(?coureg=1019) 상위 노출 재확인 (coupon_batch_id 179416) · 만료 2027-01-08 23:59:59 KST · 대한민국 거주 회원 · 2026-12-22~2027-02-28 픽업·반납 · 16개국 유로카 '지금 결제(Pay Now)' · 계정당 1회",
      regions=["japan", "australia", "switzerland", "europe", "malaysia"], url=K_DEALS + "?coureg=1019", calc=True, featured=True, featured_rank=9,
      conditions=["대한민국 거주 클룩 회원 전용", "KRW 250,000 이상 결제", "픽업·반납 2026-12-22~2027-02-28",
                  "대상 16개국: 호주·뉴질랜드·이탈리아·영국·프랑스·독일·스페인·스위스·노르웨이·오스트리아·아이슬란드·핀란드·포르투갈·튀르키예·일본·말레이시아",
                  "유로카(Europcar) '지금 결제(Pay Now)' 렌터카 상품만", "계정당 1회 · 선착순"]),
)

add(
    e(id="klook-getfreeshinkansen", ota="klook", group="japan", title="가고시마 호텔 예약 시 신칸센 티켓 무료", code="GETFREESHINKANSENTICKET",
      cat="transport", benefit="신칸센 티켓 1장 무료 (화면 표기 USD 0.05 할인)", currency="ANY",
      expiry="2027-02-28", expiry_text="2027-03-01 00:59:59 (KST)", regions=["japan"], url=K_DEALS + "?coureg=1012", calc=False,
      note="2027-01-02 클룩 쿠폰센터 일본 탭(?coureg=1012) 상위 노출 재확인 (batch 166368) · 내장 종료 2027-03-01 00:59:59 KST",
      conditions=["후쿠오카 공항 도착 여행객", "후쿠오카–가고시마 신칸센", "선착순 · 호텔 예약 취소 시 무효"]),
    e(id="klook-jrwdelivery", ota="klook", group="japan", title="신칸센 당일 수하물 배송 JPY 6,000 할인", code="JRWDELIVERY",
      cat="transport", benefit="JPY 6,000 할인", currency="JPY",
      expiry="2027-04-01", expiry_text="2027-04-01 00:59:59 (KST) · 약관 '유효 기간: 3월 31일'", regions=["japan"], url=K_DEALS + "?coureg=1012", calc=False,
      note="2027-01-02 클룩 쿠폰센터 일본 탭(?coureg=1012) 상위 노출 재확인 (batch 164872) · 표시 할인 KRW 49,220(12/30 49,057에서 환율 반영 소폭 상승, 약관 '6000JPY') · 내장 데이터 종료 epoch 2027-04-01 00:59:59 KST(약관 '유효 기간: 3월 31일') · 12/28 표기(~2027-01-01 00:59:59)와 불일치했던 유효기간을 12/29 데이터 기준으로 보정(12/28 표기 오류 가능성 [추정])",
      conditions=["「신칸센 당일 배송(JR 서일본)」 한정", "1인 1회 · 선착순", "나중에 결제 불가"]),
    e(id="klook-takayama2800", ota="klook", group="japan", title="JR 다카야마-호쿠리쿠 패스 + 후쿠이 패스 3,000엔 할인 (코드명 TAKAYAMA2800 — 금액 불일치 원인 미확인)", code="TAKAYAMA2800",
      cat="transport", benefit="3,000엔 할인 (표시 할인 KRW 24,610)", currency="JPY",
      expiry="2027-03-31", expiry_text="2027-04-01 00:59:59 (KST)", regions=["japan"], url=K_DEALS + "?coureg=1012", calc=False,
      note="2027-01-02 클룩 쿠폰센터 일본 탭(?coureg=1012) 상위 노출 재확인 (batch 161875) · 내장 종료 2027-04-01 00:59:59 KST · 코드 설명 'JR 다카야마-호쿠리쿠 지역 투어리스트 패스 + 해브 펀 인 후쿠이 패스 3000엔 할인' · 표시 할인 KRW 24,610(12/30 24,529) · 약관: 적용 가능 패키지 'JR 다카야마-호쿠리쿠 지역 투어 패스 + 후쿠이 패스 즐기기(Have Fun in Fukui Pass)' · 1인 1회 · 유효 2027-03-31 · 약관에 엔화 금액 표기 없음 · 페이지에 '2,800엔' 문구 없음 — 코드명의 2800과 설명 금액(3,000엔)의 불일치 원인 미확인(추정 금지)",
      conditions=["지정 패키지 한정 · 1인 1회 · 나중에 결제 불가", "설명상 3,000엔 할인 — 코드명(TAKAYAMA2800)과 금액 불일치 원인 미확인"]),
    e(id="klook-jpatt20", ota="klook", group="japan", title="산리오 퓨로랜드 도쿄 입장권 20% 할인", code="JPATT20",
      cat="activity", benefit="20% 할인 · 최대 KRW 4,038", pct=20, cap_krw=4038, currency="ANY",
      expiry="2026-12-31", regions=["japan"], url=K_DEALS + "?coureg=1012", calc=False,
      conditions=["산리오 퓨로랜드 도쿄 티켓 한정", "1인 1회 · 선착순"]),
    e(id="klook-20yomiuri5", ota="klook", group="japan", title="도쿄 요미우리랜드 1일권 20% 할인", code="20YOMIURI5",
      cat="activity", benefit="20% 할인 · 최대 KRW 9,504", pct=20, cap_krw=9504, currency="ANY",
      expiry="2026-12-31", regions=["japan"], url=K_DEALS + "?coureg=1012", calc=False,
      conditions=["1일권 한정", "다른 프로모션 중복 불가 · 선착순"]),
    e(id="klook-yokohama", ota="klook", group="japan", title="요코하마 활동·호텔·교통 KRW 10,270 할인", code="YOKOHAMA2026KR",
      cat="all", benefit="KRW 10,270 할인 · KRW 102,700 이상", fixed_krw=10270, min_krw=102700, currency="KRW",
      expiry="2026-12-31", regions=["japan"], url=K_DEALS + "?coureg=1012", calc=False,
      conditions=["요코하마 활동·호텔·교통 상품", "1회 · 선착순"]),
    e(id="klook-tnaspotlight10", ota="klook", group="japan", title="선택된 투어·활동 10% 할인 (일본)", code="TNASPOTLIGHT10OFF",
      cat="activity", benefit="10% 할인 · 최대 KRW 20,189", pct=10, cap_krw=20189, currency="ANY",
      expiry="2027-02-16", expiry_text="2027-02-16 01:00 (KST)", regions=["japan"], url=K_DEALS + "?coureg=1012", calc=True,
      conditions=["1인 1회 · 선착순"]),
    e(id="klook-ye5planet", ota="klook", group="japan", title="팀랩 플래닛 도쿄 입장권 5% 할인", code="YE5PLANET",
      cat="activity", benefit="5% 할인 · 최대 USD 3", pct=5, cap_usd=3, currency="ANY",
      expiry="2026-12-31", regions=["japan"], url=K_DEALS + "?coureg=1012", calc=False,
      conditions=["입장권·패스트트랙 프리미엄 패스 한정", "선착순"]),
    e(id="klook-hfik5", ota="klook", group="japan", title="간사이 즐거움 프리미엄 패스(USJ 포함) 5% 할인", code="HFIKSPP5OFF",
      cat="activity", benefit="5% 할인 · 최대 USD 3", pct=5, cap_usd=3, currency="ANY",
      expiry="2026-12-31", regions=["japan"], url=K_DEALS + "?coureg=1012", calc=False,
      conditions=["해당 패스 한정 · 선착순"]),
    e(id="klook-buslaunch5", ota="klook", group="japan", title="일본 버스 티켓 5% 할인", code="BUSLAUNCH5",
      cat="transport", benefit="5% 할인 · 최대 USD 7", pct=5, cap_usd=7, currency="ANY",
      expiry="2026-12-31", regions=["japan"], url=K_DEALS + "?coureg=1012", calc=False,
      conditions=["일본 버스 티켓 한정", "1인 5회 · 선착순"]),
    e(id="klook-jprailyesale", ota="klook", group="japan", title="일본 신칸센·철도 티켓 3% 할인", code="JPRAILYESALE",
      cat="transport", benefit="3% 할인", pct=3, currency="ANY",
      expiry="2026-12-31", regions=["japan"], url=K_DEALS + "?coureg=1012", calc=True,
      conditions=["일본 신칸센·철도 티켓 대상"]),
)

add(
    e(id="klook-hqatt24", ota="klook", group="china", title="헝친 선별 명소 최대 USD 24 할인", code="HQATT24",
      cat="activity", benefit="최대 USD 24 (약 KRW 31,986) · 최소 결제 USD 7.5", currency="ANY",
      expiry="2027-02-15", expiry_text="2027-02-15 00:59:59 (KST) · 사용 2026-10-29~2027-02-14 23:59 (12/31 마감 아님)", regions=["china"], url=K_DEALS + "?coureg=1020", calc=False,
      note="2027-01-02 클룩 쿠폰센터 중국 본토 탭(?coureg=1020) 상위 노출 재확인 (batch 175623) · 헝친(횡간) 지정 명소 최대 USD 24(≈₩31,986, 전일 31,938에서 환율 반영 소폭 상승 [추정]) · 최소 결제 USD 7.5 · 사용자당 5회(약관 '5회 사용할 수 있습니다') · 2026-10-29 00:00~2027-02-14 23:59 · 내장 종료 2027-02-15 00:59:59 KST · 선착순 · 구간별 KRW 1,999(₩9,995↑)/7,996(₩39,982↑)/19,991(₩99,955↑)/31,986(₩159,928↑) — 12/31 마감 아님",
      conditions=["헝친(횡간) 지정 명소(어트랙션) 한정", "최소 결제 USD 7.5 · 사용자당 5회", "2026-10-29 00:00~2027-02-14 23:59 · 선착순 — 12/31 마감 아님"]),
    e(id="klook-hqhotel24", ota="klook", group="china", title="헝친 엄선 호텔 최대 USD 24 할인", code="HQHOTEL24",
      cat="hotel", benefit="최대 USD 24 (약 KRW 31,986) · 최소 결제 USD 30", currency="ANY",
      expiry="2027-02-15", expiry_text="2027-02-15 00:59:59 (KST) · 사용 2026-10-29~2027-02-14 23:59 (12/31 마감 아님)", regions=["china"], url=K_DEALS + "?coureg=1020", calc=False,
      note="2027-01-02 클룩 쿠폰센터 중국 본토 탭(?coureg=1020) 상위 3종에 노출 (batch 175609) — 기존 코드의 상위 노출 진입(신규 발급 아님) · 엄선된 헝친(횡간) 호텔 최대 USD 24 · 최대 KRW 31,986(12/30 31,938에서 환율 반영 소폭 상승 [추정]) · 최소 결제 USD 30 · 사용자당 3회 · 2026-10-29 00:00~2027-02-14 23:59 · 내장 종료 2027-02-15 00:59:59 KST · 구간별 KRW 7,996(₩39,982↑)/11,995(₩59,973↑)/19,991(₩99,955↑)/31,986(₩159,928↑) · HQATT24(명소)와 대상이 다름(호텔) — 12/31 마감 아님",
      conditions=["헝친(횡간) 엄선 호텔 한정", "최소 결제 USD 30 · 사용자당 3회", "2026-10-29 00:00~2027-02-14 23:59 · 선착순 — 12/31 마감 아님"]),
    e(id="klook-cn-hotel8", ota="klook", group="china", title="[888 특가] 중국 호텔 8% 할인", code="12월중국호텔할인",
      cat="hotel", benefit="8% 할인 · 최대 KRW 35,000", pct=8, cap_krw=35000, currency="ANY",
      expiry="2026-12-31", regions=["china"], url=K_DEALS + "?coureg=1020", calc=True,
      conditions=["중국 내 호텔 상품 대상"]),
    e(id="klook-yecsh5", ota="klook", group="china", title="창롱 스페이스십 호텔 5% 할인", code="YECSH5OFF",
      cat="hotel", benefit="5% 할인 · 최대 KRW 26,918", pct=5, cap_krw=26918, currency="ANY",
      expiry="2026-12-31", regions=["china"], url=K_DEALS + "?coureg=1020", calc=False,
      conditions=["창롱 스페이스십 호텔 한정"]),
    e(id="klook-yechit5", ota="klook", group="china", title="창롱 헝친 아일랜드 서커스장 5% 할인", code="YECHIT5OFF",
      cat="activity", benefit="5% 할인 · 최대 KRW 4,038", pct=5, cap_krw=4038, currency="ANY",
      expiry="2026-12-31", regions=["china"], url=K_DEALS + "?coureg=1020", calc=False,
      conditions=["창롱 헝친 아일랜드 서커스장 한정"]),
    e(id="klook-yechbhz5", ota="klook", group="china", title="주하이 Chimelong Hengqin Bay 호텔 5% 할인", code="YECHBHZ5OFF",
      cat="hotel", benefit="5% 할인 · 최대 KRW 4,038", pct=5, cap_krw=4038, currency="ANY",
      expiry="2026-12-31", regions=["china"], url=K_DEALS + "?coureg=1020", calc=False,
      conditions=["해당 호텔 한정"]),
    e(id="klook-yechg5", ota="klook", group="china", title="창롱 호텔 광저우 5% 할인", code="YECHG5OFF",
      cat="hotel", benefit="5% 할인 · 최대 KRW 4,038", pct=5, cap_krw=4038, currency="ANY",
      expiry="2026-12-31", regions=["china"], url=K_DEALS + "?coureg=1020", calc=False,
      conditions=["창롱 호텔 광저우 한정"]),
    e(id="klook-yearendubr5", ota="klook", group="china", title="베이징 유니버설 스튜디오 5% 할인", code="YEARENDUBR5",
      cat="activity", benefit="5% 할인 · 최대 KRW 4,038", pct=5, cap_krw=4038, currency="ANY",
      expiry="2026-12-31", regions=["china"], url=K_DEALS + "?coureg=1020", calc=False,
      conditions=["베이징 유니버설 스튜디오 한정"]),
    e(id="klook-yearendcnatt5", ota="klook", group="china", title="중국 본토 엄선 관광지 5% 할인", code="YEARENDCNATT5",
      cat="activity", benefit="5% 할인 · 최대 KRW 4,038", pct=5, cap_krw=4038, currency="ANY",
      expiry="2026-12-31", regions=["china"], url=K_DEALS + "?coureg=1020", calc=True,
      conditions=["나중에 결제 불가"]),
    e(id="klook-deckorail10", ota="klook", group="korea", title="한국 열차(Korea trains) 10% 할인", code="DECKORAIL10",
      cat="transport", benefit="10% 할인 · 최대 KRW 6,654 (약 USD 5)", pct=10, cap_krw=6654, currency="ANY",
      expiry="2027-01-01", expiry_text="2027-01-01 00:59:59 (KST) · 약관 표기 '만료일 12월 31일' → 오늘(12/31) 23:59:59까지 사용",
      regions=["korea"], url=K_DEALS + "?coureg=1010", calc=True, featured=True, featured_rank=5,
      note="2027-01-02 클룩 쿠폰센터 대한민국 탭(?coureg=1010) 상위 노출 재확인 · 배치 178160 · 내장 데이터 최대 할인 금액 KRW 6,654(약 USD 5, 전일 6,668에서 환율 반영 미세 하향) · 종료 epoch 2027-01-01 00:59:59 KST",
      conditions=["상품명이 '한국 철도(Korea trains)'인 상품 한정", "1인 1회 · 선착순(결제 순) · 코드 수량 소진 시 무효"]),
    e(id="klook-xiaolongbao10", ota="klook", group="taiwan", title="京鼎樓(징딩러우) 샤오룽바오 맛집 10% 할인", code="XIAOLONGBAO10",
      cat="activity", benefit="10% 할인 · 최대 120 TWD", pct=10, currency="ANY",
      expiry="2026-12-31", expiry_text="2027-01-01 00:59:59 (KST)", regions=["taiwan"], url=K_DEALS + "?coureg=1014", calc=False,
      note="2027-01-02 클룩 쿠폰센터 대만 탭(?coureg=1014) 상위 노출 재확인 (batch 142703) · 대만 '진딩러우(샤오룽바오 맛집) - MRT 중산역' 예약 시 10% · 최대 120 TWD · 클룩 계정당 1회 · 취소 시 쿠폰 미반환 · 종료 epoch 2027-01-01 00:59:59 KST",
      conditions=["京鼎樓(진딩러우) - MRT 중산역 상품 한정", "10% 할인 · 최대 120 TWD", "클룩 계정당 1회 · 취소 시 쿠폰 미반환"]),
    e(id="klook-crtwchihhang30", ota="klook", group="taiwan", title="대만 지항(Chih Hang) 렌터카 30% 할인", code="CRTWCHIHHANG30",
      cat="car", benefit="30% 할인 · 최대 USD 50 (약 KRW 66,537)", pct=30, cap_usd=50, currency="ANY",
      expiry="2027-01-11", expiry_text="2027-01-11 00:59:59 (KST) · 약관상 2027-01-10 23:59:59 (GMT+8)",
      regions=["taiwan"], url=K_DEALS + "?coureg=1014", calc=True, featured=True, featured_rank=5,
      note="2027-01-02 클룩 쿠폰센터 대만 탭(?coureg=1014) 상위 노출 재확인 · 배치 179650 · 내장 데이터 최대 할인 금액 KRW 66,537(약 USD 50, 전일 66,683에서 환율 반영 미세 하향) · 종료 epoch 2027-01-11 00:59:59 KST",
      conditions=["대만 지항(Chih Hang) 렌터카 상품 한정", "대만에서 최소 3일 이상 대여 · 픽업·반납 2026-12-25~2027-05-31",
                  "홍콩·마카오·싱가포르·대한민국·미국·일부 유럽 국가 거주 클룩 회원", "사용자당 1회 · 선착순"]),
)

add(
    e(id="klook-yearendsgatt5", ota="klook", group="singapore", title="싱가포르 엄선 어트랙션 5% 할인", code="YEARENDSGATT5",
      cat="activity", benefit="5% 할인 · 최대 KRW 4,038", pct=5, cap_krw=4038, currency="ANY",
      expiry="2026-12-31", regions=["singapore"], url=K_DEALS + "?coureg=1015", calc=True,
      conditions=["싱가포르 엄선 어트랙션 대상"]),
    e(id="klook-yearendmyatt5", ota="klook", group="malaysia", title="선웨이 라군 티켓 5% 할인", code="YEARENDMYATT5",
      cat="activity", benefit="5% 할인 · 최대 KRW 4,038", pct=5, cap_krw=4038, currency="ANY",
      expiry="2026-12-31", regions=["malaysia"], url=K_DEALS + "?coureg=1019", calc=False,
      conditions=["선웨이 라군 티켓 한정"]),
)

# --- 2026-12-30 신규 노출: 코드리스 등록형 '홍콩-마카오 코타이 워터젯 페리 5%' ---
add(
    e(id="klook-waterjet-ferry5", ota="klook", group="hongkong", kind="coupon", title="홍콩-마카오 코타이 워터젯 페리 티켓 5% 할인 (코드 없음 · 등록형)", badge="신규 노출",
      cat="transport", benefit="홍콩-마카오 코타이 워터젯 페리 티켓 5% 할인 · 최소 구매 금액 없음", pct=5, currency="ANY",
      expiry="2026-12-31", expiry_text="2026-12-31 23:59:59 (KST) · 약관 '2026년 12월 31일까지 사용 가능'",
      regions=["hongkong", "macau"], url=K_DEALS + "?coureg=364901", calc=False,
      note="2027-01-02 클룩 쿠폰센터 5개 지역 탭(모리셔스 1011·베트남 1013·싱가포르 1015·필리핀 1016·홍콩/마카오 364901) 상위 3종에 신규 노출 (batch 177596) — 12/29에는 두 탭 모두 2종뿐이었음 · 쿠폰 코드 문자열 없음 — '등록하기' 버튼형(등록형) · 최소 구매 금액 없음 · '쿠폰 예산 소진 시 별도 고지 없이 종료', '쿠폰 등록 후에도 예산 소진 시 적용 불가' · 내장 종료 2026-12-31 23:59:59 KST = 오늘(12/31) 23:59:59 종료 (D-0)",
      conditions=["코드 입력형이 아닌 '등록하기' 버튼형 쿠폰 — 코드 문자열 없음", "홍콩-마카오 코타이 워터젯 페리 티켓 대상", "최소 구매 금액 없음", "2026-12-31 23:59:59 (KST)까지 · 예산 소진 시 별도 고지 없이 종료"]),
)

# --- 2026-12-31 신규 확인: 발리 아융강 급류 래프팅 체험 단독 상품 · USS 가격 인하 (코드 없음 상품 특가) ---
add(
    e(id="klook-ayung-rafting", ota="klook", group="deal", title="[미확인] 발리 아융강 급류 래프팅 체험 — ₩32,000 특가 (카운트다운 종료 시점 경과 · 연장·현재 가격 재확인 필요)", badge="미확인",
      cat="activity", benefit="전일 확인가 ₩32,000 (정가 ₩37,700) · 4.7(3.4K) · 24시간 전 전액 환불 — 대안 Pelago 우붓 픽업 포함 KRW 38,100~", currency="KRW",
      expiry=None, expiry_text="딜 카운트다운 종료 시점(약 2027-01-01 01:0x KST) 경과 — 현재 연장·가격 [미확인] · 대안 Pelago KRW 38,100~", regions=["indonesia"],
      url="https://www.klook.com/ko/activity/5504-ayung-white-water-rafting-bali/", calc=False, verify="preview",
      note="2027-01-02 03시 종료 시점 경과 — 비인증 curl 차단으로 실시간 가격 재조회 불가 → 딜 연장·현재 가격 변동 [미확인] (추정으로 채우지 않음) · 전일(2026-12-31 03시) 페이지 확인 내용: ₩32,000(정가 ₩37,700) · '21:45:55 후 할인 종료' 카운트다운(약 2027-01-01 01:0x KST 종료 예상) · 운영사 레드 패들 발리 어드벤처 · 24시간 전 전액 환불 · 만 7세 이상 · 12km(약 2시간)+뷔페 점심 · 운영 09:00~17:00(입장 마감 13:30) · 대안: Pelago 아융강 급류 래프팅(Red Paddle Bali Adventures) 우붓 픽업 포함 KRW 38,100~ / 남부(쿠타·사누르 등) 픽업 포함 KRW 45,800~ / 현지 집결 KRW 42,333~ · 24시간 전 취소 시 전액 환불 · 즉시 확정 · 만 7~65세(성인 동반) · 12km(약 2시간)+뷔페 점심 https://www.pelago.com/ko/activity/plvc2-ayung-river-rafting-tour-red-paddle-bali/",
      conditions=["카운트다운 종료 시점(약 2027-01-01 01:0x KST [추정]) 경과 — 딜 연장·현재 가격은 상품 페이지·결제창에서 재확인 필요", "전일 확인 기준: 24시간 전 취소 가능 — 전액 환불 · 만 7세 이상", "대안 Pelago: 우붓 픽업 포함 KRW 38,100~ · 남부 픽업 KRW 45,800~ · 현지 집결 KRW 42,333~ · 24시간 전 전액 환불 · 만 7~65세 · 12km 약 2시간+뷔페 점심"]),
    e(id="klook-uss-deal", ota="klook", group="deal", title="유니버설 스튜디오 싱가포르(USS) — USS+오셔너리움 ₩103,500~ · 1일+익스프레스 ₩190,400 (가격 인하)", badge="가격 인하",
      cat="activity", benefit="USS+오셔너리움 ₩103,500~ (전일 117,000~ ▼13,500) · 1일+익스프레스 ₩190,400 (전일 197,600~ ▼7,200) · 1일권 ₩73,100~", currency="KRW",
      expiry=None, expiry_text="가격은 2026-12-31 03시 공개 페이지 표시 기준 · 상품 페이지에서 확인", regions=["singapore"],
      url="https://www.klook.com/ko/activity/117-universal-studios-singapore/", calc=False,
      note="2027-01-02 03시 클룩 USS 상품 페이지(비로그인 브라우저 열람) 확인 — 1일 티켓 ₩73,100(일반가 ₩77,800) · 1일+SGD20 바우처 ₩76,800 · USS+오셔너리움 ₩103,500~(일반가 134,100, 전일 117,000~ ▼13,500) · 익스프레스(입장권 불포함) ₩107,600~ · 1일+익스프레스 ₩190,400(전일 197,600~ ▼7,200) · 1일+SGD5 아시안푸드홀+10% 다이닝 ₩83,000 · 시즌 패스 ₩194,500(새로 노출) · SGD10 바우처 ₩10,200 · SGD25 식사 바우처 ₩24,000 · [BTS] 1일+SGD5+10% ₩91,100 · '오늘 오픈 10:00-20:00' · 리뷰 109.2K · USS 야간 티켓·조인 VIP 익스프레스 옵션은 12/31 첫 화면에서 미노출(접힘) — 미확인",
      conditions=["가격은 2026-12-31 공개 페이지 표시 기준 (세션·날짜에 따라 달라질 수 있음)", "상품·옵션별 포함 사항과 취소 조건은 상품 페이지에서 확인", "USS 야간 티켓·조인 VIP 익스프레스 옵션은 12/31 화면 미노출(미확인)"]),
)

# --- Klook 결제수단(카드사) 쿠폰코드 ---
K_SHINHAN_CONDS = ["신한카드 SOL트립앤샵 체크(Visa) 전용", "법인·BC·선불·기프트 제외", "USD 결제 전용", "계정당 1회", "예산 소진 시 조기 종료", "취소·환불 시 쿠폰 반환 없음"]
add(
    e(id="klook-visashinhanall30", ota="klook", group="card", title="신한카드 SOL트립앤샵 체크(Visa) 전상품 30% 할인", code="VISASHINHANALL30",
      company="신한카드", cat="all", benefit="30% 할인 · 최대 USD 50", pct=30, cap_usd=50, currency="USD",
      expiry="2027-02-28", url=K_DEALS, calc=True, featured=True, featured_rank=4,
      note="2027-01-02 03시 제3자 집계(12/31 검증분) 교차확인 — 클룩 공식 쿠폰센터 본문에서 직접 확인하지 못함 · 결제창 재확인 필요",
      conditions=K_SHINHAN_CONDS + ["일본·중국·베트남 호텔 제외", "호텔은 2027-02-28까지 체크인·체크아웃"]),
    e(id="klook-visashinhanht50", ota="klook", group="card", title="신한 SOL트립앤샵 체크 — 일본·중국·베트남 호텔 USD 50 할인", code="VISASHINHANHT50",
      company="신한카드", cat="hotel", benefit="USD 50 할인 · USD 250 이상", fixed_usd=50, min_usd=250, currency="USD",
      expiry="2027-02-28", regions=["japan", "china", "vietnam"], url=K_DEALS, calc=True,
      note="2027-01-02 03시 제3자 집계(12/31 검증분) 교차확인 — 클룩 공식 쿠폰센터 본문에서 직접 확인하지 못함 · 결제창 재확인 필요",
      conditions=K_SHINHAN_CONDS),
    e(id="klook-visashinhanht100", ota="klook", group="card", title="신한 SOL트립앤샵 체크 — 일본·중국·베트남 호텔 USD 100 할인", code="VISASHINHANHT100",
      company="신한카드", cat="hotel", benefit="USD 100 할인 · USD 500 이상", fixed_usd=100, min_usd=500, currency="USD",
      expiry="2027-02-28", regions=["japan", "china", "vietnam"], url=K_DEALS, calc=True,
      note="2027-01-02 03시 제3자 집계(12/31 검증분) 교차확인 — 클룩 공식 쿠폰센터 본문에서 직접 확인하지 못함 · 결제창 재확인 필요",
      conditions=K_SHINHAN_CONDS),
)
K_SAMSUNG_CONDS = ["삼성카드 Visa 신용카드 고객 대상", "체크·법인·BC·선불·기프트 제외", "USD 결제 전용", "계정당 1회", "예산 소진 시 조기 종료"]
add(
    e(id="klook-ssvisaacttr20", ota="klook", group="card", title="삼성카드 Visa — 일본·중국 액티비티·투어 USD 20 할인", code="SSVISAACTTR20",
      company="삼성카드", cat="activity", benefit="USD 20 할인 · USD 100 이상", fixed_usd=20, min_usd=100, currency="USD",
      expiry="2027-01-31", regions=["japan", "china"], url=K_DEALS, calc=True,
      note="2027-01-02 03시 제3자 집계(12/31 검증분) 교차확인 — 클룩 공식 쿠폰센터 본문에서 직접 확인하지 못함 · 결제창 재확인 필요",
      conditions=K_SAMSUNG_CONDS),
    e(id="klook-ssvisaatt10", ota="klook", group="card", title="삼성카드 Visa — 일본·중국 어트랙션 USD 10 할인", code="SSVISAATT10",
      company="삼성카드", cat="activity", benefit="USD 10 할인 · USD 100 이상", fixed_usd=10, min_usd=100, currency="USD",
      expiry="2027-01-31", regions=["japan", "china"], url=K_DEALS, calc=True,
      note="2027-01-02 03시 제3자 집계(12/31 검증분) 교차확인 — 클룩 공식 쿠폰센터 본문에서 직접 확인하지 못함 · 결제창 재확인 필요",
      conditions=K_SAMSUNG_CONDS),
    e(id="klook-ssvisahot20", ota="klook", group="card", title="삼성카드 Visa — 일본·중국 호텔 USD 40 할인", code="SSVISAHOT20",
      company="삼성카드", cat="hotel", benefit="USD 40 할인 · USD 350 이상", fixed_usd=40, min_usd=350, currency="USD",
      expiry="2027-01-31", regions=["japan", "china"], url=K_DEALS, calc=True,
      note="2027-01-02 03시 제3자 집계(12/31 검증분) 교차확인 — 클룩 공식 쿠폰센터 본문에서 직접 확인하지 못함 · 결제창 재확인 필요",
      conditions=K_SAMSUNG_CONDS + ["2027-01-31까지 체크인·체크아웃"]),
    e(id="klook-ssvisaall1015", ota="klook", group="card", title="삼성카드 Visa — 일본·중국 이외 전상품 10% 할인", code="SSVISAALL1015",
      company="삼성카드", cat="all", benefit="10% 할인 · 최대 USD 15", pct=10, cap_usd=15, min_usd=100, currency="USD",
      expiry="2027-01-31", url=K_DEALS, calc=True,
      note="2027-01-02 03시 제3자 집계(12/31 검증분) 교차확인 — 클룩 공식 쿠폰센터 본문에서 직접 확인하지 못함 · 결제창 재확인 필요",
      conditions=K_SAMSUNG_CONDS + ["일본·중국 이외 전상품", "USD 100 이상"]),
)
K_WOORI_CONDS = ["우리카드 Mastercard 신용카드 고객 대상", "체크·법인·BC·선불·기프트 제외", "USD 결제 전용", "계정당 1회", "2026-12-31 23:59 종료"]
add(
    e(id="klook-wmall10offq4", ota="klook", group="card", title="우리카드 Mastercard — 전상품 USD 10 할인", code="WMALL10OFFQ4",
      company="우리카드", cat="all", benefit="USD 10 할인 · USD 120 이상", fixed_usd=10, min_usd=120, currency="USD",
      expiry="2026-12-31", url=K_DEALS, calc=True,
      conditions=K_WOORI_CONDS + ["호텔은 2027-02-28까지 체크인·체크아웃"]),
    e(id="klook-wmtdl15q4", ota="klook", group="card", title="우리카드 Mastercard — 도쿄 테마파크 USD 15 할인", code="WMTDL15Q4",
      company="우리카드", cat="activity", benefit="USD 15 할인 · USD 120 이상", fixed_usd=15, min_usd=120, currency="USD",
      expiry="2026-12-31", regions=["japan"], url=K_DEALS, calc=False, conditions=K_WOORI_CONDS + ["도쿄 테마파크 한정"]),
    e(id="klook-wmwbs10q4", ota="klook", group="card", title="우리카드 Mastercard — 도쿄 워너브라더스 스튜디오 투어 USD 10 할인", code="WMWBS10Q4",
      company="우리카드", cat="activity", benefit="USD 10 할인 · USD 80 이상", fixed_usd=10, min_usd=80, currency="USD",
      expiry="2026-12-31", regions=["japan"], url=K_DEALS, calc=False, conditions=K_WOORI_CONDS + ["워너브라더스 스튜디오 투어 한정"]),
    e(id="klook-wmtko15q4", ota="klook", group="card", title="우리카드 Mastercard — 도쿄 토요스 만요클럽 온천 USD 15 할인", code="WMTKO15Q4",
      company="우리카드", cat="activity", benefit="USD 15 할인 · USD 80 이상", fixed_usd=15, min_usd=80, currency="USD",
      expiry="2026-12-31", regions=["japan"], url=K_DEALS, calc=False, conditions=K_WOORI_CONDS + ["도쿄 토요스 만요클럽 온천 한정"]),
    e(id="klook-wmharu5q4", ota="klook", group="card", title="우리카드 Mastercard — 오사카 하루카스 300 전망대 USD 5 할인", code="WMHARU5Q4",
      company="우리카드", cat="activity", benefit="USD 5 할인 · USD 30 이상", fixed_usd=5, min_usd=30, currency="USD",
      expiry="2026-12-31", regions=["japan"], url=K_DEALS, calc=False, conditions=K_WOORI_CONDS + ["하루카스 300 전망대 한정"]),
    e(id="klook-wmsks15q4", ota="klook", group="card", title="우리카드 Mastercard — 일본 신칸센 티켓 15% 할인", code="WMSKS15Q4",
      company="우리카드", cat="transport", benefit="15% 할인 · 최대 USD 30", pct=15, cap_usd=30, min_usd=120, currency="USD",
      expiry="2026-12-31", regions=["japan"], url=K_DEALS, calc=True, conditions=K_WOORI_CONDS + ["USD 120 이상"]),
    e(id="klook-wmkjp20q4", ota="klook", group="card", title="우리카드 Mastercard — 간사이 프리미엄 패스 USD 20 할인", code="WMKJP20Q4",
      company="우리카드", cat="transport", benefit="USD 20 할인 · USD 200 이상", fixed_usd=20, min_usd=200, currency="USD",
      expiry="2026-12-31", regions=["japan"], url=K_DEALS, calc=False, conditions=K_WOORI_CONDS + ["간사이 프리미엄 패스 한정"]),
    e(id="klook-wmosktr10q4", ota="klook", group="card", title="우리카드 Mastercard — 오사카 출발 교토 일일 버스투어 USD 10 할인", code="WMOSKTR10Q4",
      company="우리카드", cat="activity", benefit="USD 10 할인 · USD 100 이상", fixed_usd=10, min_usd=100, currency="USD",
      expiry="2026-12-31", regions=["japan"], url=K_DEALS, calc=False, conditions=K_WOORI_CONDS + ["오사카 출발 교토 버스투어 한정"]),
    e(id="klook-wmat10q4", ota="klook", group="card", title="우리카드 Mastercard — 일본 어트랙션 10% 할인", code="WMAT10%Q4",
      company="우리카드", cat="activity", benefit="10% 할인 · 최대 USD 15", pct=10, cap_usd=15, currency="USD",
      expiry="2026-12-31", regions=["japan"], url=K_DEALS, calc=True, conditions=K_WOORI_CONDS + ["일본 어트랙션 대상"]),
    e(id="klook-wmta10q4", ota="klook", group="card", title="우리카드 Mastercard — 일본 액티비티·투어 10% 할인", code="WMTA10%Q4",
      company="우리카드", cat="activity", benefit="10% 할인 · 최대 USD 15", pct=10, cap_usd=15, currency="USD",
      expiry="2026-12-31", regions=["japan"], url=K_DEALS, calc=True, conditions=K_WOORI_CONDS + ["일본 액티비티·투어 대상"]),
    e(id="klook-wmmo10q4", ota="klook", group="card", title="우리카드 Mastercard — 일본 교통 10% 할인", code="WMMO10%Q4",
      company="우리카드", cat="transport", benefit="10% 할인 · 최대 USD 10", pct=10, cap_usd=10, currency="USD",
      expiry="2026-12-31", regions=["japan"], url=K_DEALS, calc=True, conditions=K_WOORI_CONDS + ["일본 교통 대상"]),
    e(id="klook-wmvnmoq4", ota="klook", group="card", title="우리카드 Mastercard — 베트남 교통 10% 할인", code="WMVNMOBQ4",
      company="우리카드", cat="transport", benefit="10% 할인 · 최대 KRW 13,459", pct=10, cap_krw=13459, currency="USD",
      expiry="2026-12-31", regions=["vietnam"], url=K_DEALS, calc=True, conditions=K_WOORI_CONDS + ["베트남 교통 대상"]),
    e(id="klook-wmvntaq4", ota="klook", group="card", title="우리카드 Mastercard — 베트남 투어·액티비티 10% 할인", code="WMVNTAQ4",
      company="우리카드", cat="activity", benefit="10% 할인 · 최대 KRW 20,189", pct=10, cap_krw=20189, currency="USD",
      expiry="2026-12-31", regions=["vietnam"], url=K_DEALS, calc=True, conditions=K_WOORI_CONDS + ["베트남 투어·액티비티 대상"]),
    e(id="klook-wmvnattq4", ota="klook", group="card", title="우리카드 Mastercard — 베트남 어트랙션 5% 할인", code="WMVNATTQ4",
      company="우리카드", cat="activity", benefit="5% 할인 · 최대 KRW 13,459", pct=5, cap_krw=13459, currency="USD",
      expiry="2026-12-31", regions=["vietnam"], url=K_DEALS, calc=True, conditions=K_WOORI_CONDS + ["베트남 어트랙션 대상"]),
    e(id="klook-wmvnswq4", ota="klook", group="card", title="우리카드 Mastercard — 다낭 썬월드 바나힐 USD 10 할인", code="WMVNSWQ4",
      company="우리카드", cat="activity", benefit="USD 10 할인 · USD 120 이상", fixed_usd=10, min_usd=120, currency="USD",
      expiry="2026-12-31", regions=["vietnam"], url=K_DEALS, calc=False, conditions=K_WOORI_CONDS + ["다낭 썬월드 바나힐 한정"]),
    e(id="klook-wmvnbpsq4", ota="klook", group="card", title="우리카드 Mastercard — 빈펄 사파리 푸꾸옥 USD 10 할인", code="WMVNBPSQ4",
      company="우리카드", cat="activity", benefit="USD 10 할인 · USD 120 이상", fixed_usd=10, min_usd=120, currency="USD",
      expiry="2026-12-31", regions=["vietnam"], url=K_DEALS, calc=False, conditions=K_WOORI_CONDS + ["빈펄 사파리 푸꾸옥 한정"]),
    e(id="klook-wmvnbwdq4", ota="klook", group="card", title="우리카드 Mastercard — 나트랑 빈원더스 USD 10 할인", code="WMVNBWDQ4",
      company="우리카드", cat="activity", benefit="USD 10 할인 · USD 120 이상", fixed_usd=10, min_usd=120, currency="USD",
      expiry="2026-12-31", regions=["vietnam"], url=K_DEALS, calc=False, conditions=K_WOORI_CONDS + ["나트랑 빈원더스 한정"]),
)
K_KBCHK_CONDS = ["KB국민 트래블러스 체크카드(마카오/홍콩 에디션) 전용", "USD 결제 전용", "계정당 1회", "2026-12-31 23:59 종료"]
add(
    e(id="klook-kbmchkdl20", ota="klook", group="card", title="KB 트래블러스 체크 — 홍콩 디즈니랜드 20% 할인", code="KBMCHKDL20",
      company="KB국민카드", cat="activity", benefit="20% 할인 · 최대 USD 30", pct=20, cap_usd=30, currency="USD",
      expiry="2026-12-31", regions=["hongkong"], url=K_DEALS, calc=False, conditions=K_KBCHK_CONDS + ["홍콩 디즈니랜드 한정"]),
    e(id="klook-kbmchkonbt10", ota="klook", group="card", title="KB 트래블러스 체크 — 마카오 오픈탑 버스 나이트 투어 10% 할인", code="KBMCHKONBT10",
      company="KB국민카드", cat="activity", benefit="10% 할인 · 최대 USD 10", pct=10, cap_usd=10, currency="USD",
      expiry="2026-12-31", regions=["macau"], url=K_DEALS, calc=False, conditions=K_KBCHK_CONDS + ["마카오 오픈탑 버스 나이트 투어 한정"]),
    e(id="klook-kbmchkcf10", ota="klook", group="card", title="KB 트래블러스 체크 — 코타이젯 페리 10% 할인", code="KBMCHKCF10",
      company="KB국민카드", cat="transport", benefit="10% 할인 · 최대 USD 10", pct=10, cap_usd=10, currency="USD",
      expiry="2026-12-31", regions=["macau"], url=K_DEALS, calc=False, conditions=K_KBCHK_CONDS + ["코타이젯 페리 한정"]),
    e(id="klook-kbmchkpt10", ota="klook", group="card", title="KB 트래블러스 체크 — 홍콩 피크트램 10% 할인", code="KBMCHKPT10",
      company="KB국민카드", cat="transport", benefit="10% 할인 · 최대 USD 10", pct=10, cap_usd=10, currency="USD",
      expiry="2026-12-31", regions=["hongkong"], url=K_DEALS, calc=False, conditions=K_KBCHK_CONDS + ["홍콩 피크트램 한정"]),
    e(id="klook-kbmchkptp1020", ota="klook", group="card", title="KB 트래블러스 체크 — 공항픽업 10% 할인", code="KBMCHKPTP1020",
      company="KB국민카드", cat="airport", benefit="10% 할인 · 최대 USD 20", pct=10, cap_usd=20, currency="USD",
      expiry="2026-12-31", regions=["hongkong", "macau"], url=K_DEALS, calc=True, conditions=K_KBCHK_CONDS + ["마카오·홍콩 공항픽업"]),
    e(id="klook-kbmchkht10", ota="klook", group="card", title="KB 트래블러스 체크 — 호텔 10% 할인 (마카오·홍콩)", code="KBMCHKHT10",
      company="KB국민카드", cat="hotel", benefit="10% 할인 · 최대 USD 20", pct=10, cap_usd=20, currency="USD",
      expiry="2026-12-31", regions=["hongkong", "macau"], url=K_DEALS, calc=True, conditions=K_KBCHK_CONDS + ["2027-02-28까지 체크인·체크아웃", "마카오·홍콩 호텔"]),
    e(id="klook-kbmchkact5", ota="klook", group="card", title="KB 트래블러스 체크 — 액티비티·어트랙션·투어 5% 할인", code="KBMCHKACT5",
      company="KB국민카드", cat="activity", benefit="5% 할인 · 최대 USD 10", pct=5, cap_usd=10, currency="USD",
      expiry="2026-12-31", regions=["hongkong", "macau"], url=K_DEALS, calc=True, conditions=K_KBCHK_CONDS + ["마카오·홍콩 액티비티·어트랙션·투어"]),
)
add(
    e(id="klook-uppvnjp20q4", ota="klook", group="card", title="유니온페이 프리미엄 — 일본·베트남 상품 USD 20 할인", code="UPPVNJP20Q4",
      company="유니온페이", cat="all", benefit="USD 20 할인 · USD 100 이상", fixed_usd=20, min_usd=100, currency="USD",
      expiry="2026-12-31", regions=["japan", "vietnam"], url=K_DEALS, calc=True,
      conditions=["유니온페이 프리미엄 카드 전용", "USD 결제 전용", "계정당 1회", "2026-12-31 23:59 종료"]),
    e(id="klook-uppvnjp30q4", ota="klook", group="card", title="유니온페이 프리미엄 — 일본·베트남 상품 USD 30 할인", code="UPPVNJP30Q4",
      company="유니온페이", cat="all", benefit="USD 30 할인 · USD 150 이상", fixed_usd=30, min_usd=150, currency="USD",
      expiry="2026-12-31", regions=["japan", "vietnam"], url=K_DEALS, calc=True,
      conditions=["유니온페이 프리미엄 카드 전용", "USD 결제 전용", "계정당 1회", "2026-12-31 23:59 종료"]),
)
# --- 카드사 공식 페이지 확인 추가 혜택 ---
NH_EVT = "https://card.nonghyup.com/servlet/IpCb2002R.act?EVT_CRT_SQNO=6270"
KH_EVT = "https://card.kbcard.com/BON/DVIEW/HBBMCXCRVNEC0001?eventNum=1000057&mainCC=a"
NH_CONDS = ["NH농협카드 공식 이벤트 페이지 확인", "회원가입·로그인 후 지정 페이지에서 쿠폰 다운로드", "USD 결제 전용", "BC·기업·선불/기프트 제외", "분기별 1계정당 1회", "예산 소진 시 조기 종료"]
add(
    e(id="klook-nh-upi-premium30", ota="klook", group="card_official", kind="coupon", title="NH농협 유니온페이 프리미엄 — 일본·베트남 상품 USD 30 할인",
      company="NH농협카드", cat="all", benefit="USD 30 할인 · USD 150 이상", fixed_usd=30, min_usd=150, currency="USD",
      expiry="2026-12-31", regions=["japan", "vietnam"], url=NH_EVT, source_url=NH_EVT, calc=True,
      conditions=NH_CONDS + ["NH농협 유니온페이 프리미엄 카드", "2026-07-01~12-31"]),
    e(id="klook-nh-upi-premium20", ota="klook", group="card_official", kind="coupon", title="NH농협 유니온페이 프리미엄 — 일본·베트남 상품 USD 20 할인",
      company="NH농협카드", cat="all", benefit="USD 20 할인 · USD 100 이상", fixed_usd=20, min_usd=100, currency="USD",
      expiry="2026-12-31", regions=["japan", "vietnam"], url=NH_EVT, source_url=NH_EVT, calc=True,
      conditions=NH_CONDS + ["NH농협 유니온페이 프리미엄 카드", "2026-07-01~12-31"]),
    e(id="klook-nh-upi-hotel6", ota="klook", group="card_official", kind="coupon", title="NH농협 유니온페이 일반 — 클룩 호텔 6% 할인",
      company="NH농협카드", cat="hotel", benefit="6% 할인 · 최대 USD 300", pct=6, cap_usd=300, currency="USD",
      expiry="2026-12-31", url=NH_EVT, source_url=NH_EVT, calc=True,
      conditions=NH_CONDS + ["NH농협 유니온페이 일반 카드", "2026-07-01~12-31"]),
    e(id="klook-nh-upi-all5", ota="klook", group="card_official", kind="coupon", title="NH농협 유니온페이 일반 — 클룩 상품 5% 할인",
      company="NH농협카드", cat="all", benefit="5% 할인 · 최대 USD 100", pct=5, cap_usd=100, currency="USD",
      expiry="2026-12-31", url=NH_EVT, source_url=NH_EVT, calc=True,
      conditions=NH_CONDS + ["NH농협 유니온페이 일반 카드", "2026-07-01~12-31"]),
)
KB_MASTER_CONDS = ["KB국민카드 공식 이벤트 페이지 확인", "KB국민 마스터 개인 신용/체크(기업·BC·마에스트로 제외)", "USD 결제 · 클룩 전용 페이지 경유", "쿠폰 다운로드 후 등록(공식 페이지에 개별 코드 문자열 미표시)", "선착순 예산 소진 시 종료 · 타 행사 혜택 중복 불가", "2026-01-01~12-31"]
add(
    e(id="klook-kb-eu-outlet", ota="klook", group="card_official", kind="coupon", title="KB국민 마스터 — 유럽 3대 아울렛 쇼핑 익스프레스 50%",
      company="KB국민카드", cat="activity", benefit="50% 할인", pct=50, currency="USD",
      expiry="2026-12-31", regions=["europe"], url=KH_EVT, source_url=KH_EVT, calc=False,
      conditions=KB_MASTER_CONDS + ["유럽 3대 아울렛 쇼핑 익스프레스 한정"]),
    e(id="klook-kb-eu-disney", ota="klook", group="card_official", kind="coupon", title="KB국민 마스터 — 파리 디즈니랜드 USD 50 할인",
      company="KB국민카드", cat="activity", benefit="USD 50 할인 · USD 200 이상", fixed_usd=50, min_usd=200, currency="USD",
      expiry="2026-12-31", regions=["europe"], url=KH_EVT, source_url=KH_EVT, calc=True,
      conditions=KB_MASTER_CONDS + ["파리 디즈니랜드 한정"]),
    e(id="klook-kb-eu-all10", ota="klook", group="card_official", kind="coupon", title="KB국민 마스터 — 유럽 전 상품 10% 할인",
      company="KB국민카드", cat="all", benefit="10% 할인 · 최대 USD 15", pct=10, cap_usd=15, min_usd=100, currency="USD",
      expiry="2026-12-31", regions=["europe"], url=KH_EVT, source_url=KH_EVT, calc=True,
      conditions=KB_MASTER_CONDS + ["USD 100 이상"]),
    e(id="klook-kb-eu-tour", ota="klook", group="card_official", kind="coupon", title="KB국민 마스터 — 유럽 투어 USD 25 할인",
      company="KB국민카드", cat="activity", benefit="USD 25 할인 · USD 100 이상", fixed_usd=25, min_usd=100, currency="USD",
      expiry="2026-12-31", regions=["europe"], url=KH_EVT, source_url=KH_EVT, calc=True,
      conditions=KB_MASTER_CONDS + ["유럽 투어 상품 한정"]),
)

CURRENT_OTA = "klook"
add_expired(
    dict(code="KRYEAREND50", title="클룩 여행자 보험 50% 할인 (12/28 쿠폰센터에서 소멸 — 조기 소진·종료 추정)", benefit="50% 할인 · 최대 KRW 6,300 · 최소 결제 KRW 10,500", status="12/28 03시 공식 쿠폰센터 12개 지역 탭 모두 미노출 (조기 소진·종료 추정)", url=K_DEALS, note="12/27까지 12개 지역 탭 다수 상위 노출·내장 유효기간 2027-01-01 00:59:59 KST였으나 12/28 03:2x 12개 탭 HTML·내장 데이터 어디에도 없음 — 공지 없이 노출 소멸 → 조기 소진·종료 추정 (공식 공지 미확인)"),
    dict(code="SNOWMIRACLE", title="광저우 스노우 미라클 최대 CNY 110 할인 (12/29 중국 본토 탭에서 노출 소멸 — 상위 노출 교체·조기 소진 미확인)", benefit="200 CNY↑ 45 CNY / 500 CNY↑ 110 CNY (약 KRW 22,081)", status="12/29~12/30 03시 중국 본토(1020) 탭 상위 3종에서 빠짐 (노출 소멸)", url=K_DEALS + "?coureg=1020", note="12/28까지 중국 본토 1020 탭 상위 3종(PROTECTKR26·SNOWMIRACLE·HQATT24, batch 179254)이었으나 12/29 1020 탭 내장 데이터에 문자열 없음 · 12/30 13개 페이지(기본+지역 12개) 내장 데이터에도 0건 — 계속 없음 · 유효기간은 2027-01-01 00:59:59 KST였음 → 상위 노출 교체인지 조기 소진인지 미확인 [미확인]"),
    dict(code="NEWAID15OFFTNA", title="엄선된 투어 및 활동 15% 할인", benefit="15% 할인 · 최대 USD 10 (약 KRW 13,342)", status="공식 쿠폰센터 12개 지역 탭 모두 미노출 (2026-12-28 확인)", url=K_DEALS, note="12/25까지 7개 탭(대한민국·베트남·대만·필리핀·1017·1018·홍콩/마카오) 상위 노출·내장 데이터 종료시각 2027-03-19 00:59:59 KST였으나 12/26 12개 탭 HTML·내장 데이터 어디에도 없었고 12/27·12/28에도 12개 탭 어디에도 없음 — 종료·조기 소진으로 추정"),
    dict(code="KLIA5YEAREND", title="KLIA 익스프레스 쿠알라룸푸르 공항철도 5% 할인", benefit="5% 할인", status="공식 쿠폰센터 12개 지역 탭 모두 미노출 (2026-12-23 확인)", url=K_DEALS + "?coureg=1019", note="12/23 쿠폰센터 말레이시아 탭에서 내려감 — 종료 또는 교체"),
    dict(code="KR20OFFEUROPCAR", title="유로카(Europcar) 렌터카 20% 할인", benefit="20% 할인 · 최대 KRW 60,000", status="공식 쿠폰센터 12개 지역 탭 모두 미노출 (2026-12-23 확인)", url=K_DEALS + "?coureg=1019", note="12/23 말레이시아 1017·1018 탭에서 내려감 — 같은 렌터카의 새 코드 KR30OFFEUROPCAR로 교체"),
    dict(code="USSBTSB1G1", title="유니버설 스튜디오 싱가포르 1+1 (1개 구매 시 1개 무료)", benefit="1+1 (1개 구매 시 1개 무료)", status="만료 (2026-12-22 00:59 KST)", url=K_DEALS + "?coureg=1015", note="12/22 쿠폰센터 싱가포르 탭에서 내려감 · 전용 프로그램 페이지도 빈 페이지로 로드"),
    dict(code="USSBTS30", title="유니버설 스튜디오 싱가포르 30% 할인", benefit="30% 할인", status="만료 (2026-12-22 00:59 KST)", url=K_DEALS + "?coureg=1015", note="12/22 쿠폰센터 싱가포르 탭에서 내려감"),
    dict(code="PROTECT2026", title="클룩 여행 보험 35% 할인", benefit="35% 할인 · 최대 USD 5", status="공식 쿠폰센터 12개 지역 탭 모두 미노출 (2026-12-22 확인)", url=K_DEALS, note="종료 또는 상품 교체로 추정 · 12/22 웹 쿠폰센터에서 내려감"),
    dict(code="클룩할인262000", title="전 상품 5만 원 이상 2,000원 할인 (제3자 언급)", benefit="2,000원 할인", status="공식 확인 불가 — 쿠폰센터 8개 지역 목록에 미노출", url=K_DEALS, note="제휴·숨은 페이지 전용으로 추정"),
    dict(code="클룩할인263000", title="전 상품 10만 원 이상 3,000원 할인 (제3자 언급)", benefit="3,000원 할인", status="공식 확인 불가 — 쿠폰센터 8개 지역 목록에 미노출", url=K_DEALS, note="제휴·숨은 페이지 전용으로 추정"),
    dict(code="클룩할인267000", title="전 상품 20만 원 이상 7,000원 할인 (제3자 언급)", benefit="7,000원 할인", status="공식 확인 불가 — 쿠폰센터 8개 지역 목록에 미노출", url=K_DEALS, note="제휴·숨은 페이지 전용으로 추정"),
    dict(code="BETTERONAPP", title="앱 첫 구매 5% (최대 1만 원) — 제3자 언급", benefit="5% 할인 · 최대 1만 원", status="공식 확인 불가 — 공개 쿠폰센터 미노출", url=K_DEALS, note="클룩 앱 내/제휴 안내에서 쓰이는 코드로 알려짐"),
    dict(code="HOTELONAPP", title="앱 첫 호텔 예약 5% — 제3자 언급", benefit="5% 할인", status="공식 확인 불가 — 공개 쿠폰센터 미노출", url=K_DEALS, note="클룩 앱 내/제휴 안내에서 쓰이는 코드로 알려짐"),
    dict(code="일본호텔20%KLK", title="일본 호텔 20% (최대 6만 원) — 제3자 언급", benefit="20% 할인 · 최대 6만 원", status="공식 확인 불가", url=K_DEALS, note="쿠폰센터 일본 탭 목록에 없음"),
    dict(code="KLKTKDLDEC", title="도쿄 디즈니 10% (최대 1.5만 원) — 제3자 언급", benefit="10% 할인 · 최대 1.5만 원", status="공식 확인 불가", url=K_DEALS, note="쿠폰센터 일본 탭 목록에 없음"),
    dict(code="TNA2026JPKRWINTER15OFF", title="일본·한국 겨울 투어 15% (최대 USD 10) — 제3자 언급", benefit="15% 할인 · 최대 USD 10", status="공식 확인 불가", url=K_DEALS, note="쿠폰센터 공개 목록에 미노출"),
    dict(code="YEARENDIDATT5", title="인도네시아(트랜스 스튜디오 발리) 5% — 제3자 언급", benefit="5% 할인", status="공식 확인 불가 — 인도네시아 탭 미제공", url=K_DEALS, note="클룩 쿠폰센터에 인도네시아·태국·필리핀 탭 없음"),
    dict(code="YEARENDTHATT5", title="태국 연말 지정 입장권 5% — 제3자 언급", benefit="5% 할인", status="공식 확인 불가 — 태국 탭 미제공", url=K_DEALS, note="클룩 쿠폰센터에 태국 탭 없음"),
    dict(code="WORRYOFF50", title="여행자보험 50% — 제3자 언급", benefit="50% 할인", status="공식 확인 불가", url=K_DEALS, note="공식 보험 코드는 PROTECTKR26 30% (KRYEAREND50 50%는 12/28 쿠폰센터에서 소멸, PROTECT2026은 12/22 내려감)"),
    dict(code="KKP4000", title="카카오페이 4,000원 (20만 원 이상) — 제3자 언급", benefit="4,000원 할인", status="공식 확인 불가", url=K_DEALS, note="쿠폰센터 공개 목록에 미노출"),
    dict(code="WRVISA3010", title="우리-Visa 클룩 20% 즉시할인 (최대 USD 30) — 제3자 집계", benefit="20% 할인 · 최대 USD 30", status="공식 확인 불가 (제3자 집계 · 2027-01-01 검증분)", url=K_DEALS, note="~2027-01-31 · 전상품 $100↑ 20% 최대 $30 계정당 2회(제3자 표기) · 클룩 카드 프로모션 공식 URL 403 차단 · 결제창 재확인 필요"),
    dict(code="WNNWKKP27JAN", title="카카오페이 클룩 12만 원 이상 2% 할인 (최대 3,000원) — 제3자 집계", benefit="2% 할인 · 최대 3,000원", status="공식 확인 불가 (제3자 집계 · 2027-01-01 검증분)", url=K_DEALS, note="~2027-01-31 · 12만 원↑ 2% 최대 3,000원 · KRW 결제 · 제3자 표기 · 결제창 재확인 필요"),
    dict(code="WNNWKKP27HOTJAN", title="카카오페이 클룩 호텔 50만 원 이상 5% 할인 (최대 5만 원) — 제3자 집계", benefit="5% 할인 · 최대 50,000원", status="공식 확인 불가 (제3자 집계 · 2027-01-01 검증분)", url=K_DEALS, note="~2027-01-11 09:59 (KST) · 호텔 50만 원↑ 5% 최대 5만 원 · KRW 결제 · 제3자 표기 · 결제창 재확인 필요"),
    dict(code="HNCNBUSDL20 / HNCNATT20", title="하나카드 트래블로그 체크 유니온페이 — 중국 테마파크·어트랙션 20%", benefit="20% 할인 · 최대 USD 30", status="공식 확인 불가 (제3자 집계)", url=K_DEALS, note="클룩 쿠폰센터 미노출"),
    dict(code="UPPALL5Q4 / UPPHOT6Q4", title="유니온페이 일반 — 전 상품 5% / 호텔 6%", benefit="5~6% 할인", status="공식 확인 불가 (제3자 집계)", url=K_DEALS, note="클룩 쿠폰센터 미노출"),
)

# =====================================================================
# 3) KKDAY  (공식 쿠폰팩·공식 블로그, 2026-12-18 확인)
# =====================================================================
KK_PACK = "https://www.kkday.com/ko/promo/couponpack"
KK_BLOG = "https://www.kkday.com/ko/blog/39054/world-kkdaycode"
KK_HYUNDAI = "https://www.kkday.com/ko/promo/hyundaicard-mpoint"
KK_WOORI = "https://www.kkday.com/ko/promo/wooricard-bnf"
KK_SHINHAN = "https://www.shinhancard.com/mob/MOBFM501N/MOBFM501R31.shc"
KK_DEC = "2026-12-31"

add(
    e(id="kk-welcomeapp04", ota="kkday", group="newbie", title="신규 회원 앱 첫 구매 전 지역 전 상품 5% 할인", code="WELCOMEAPP04",
      cat="all", benefit="5% 할인 · 최대 35,000원", pct=5, cap_krw=35000, currency="KRW",
      expiry="2026-12-31", expiry_text="12월 캠페인 (~2026-12-31)", url=KK_PACK, calc=True, featured=True, featured_rank=7,
      conditions=["신규 회원 · 앱 첫 구매 전용", "쿠폰팩에서 다운로드", "전 지역 전 상품"]),
    e(id="kk-welcomeapp05", ota="kkday", group="newbie", title="신규 회원 앱 첫 구매 체험/교통 50,000원 할인", code="WELCOMEAPP05",
      cat="activity", benefit="50,000원 할인 · 최소 70만 원", fixed_krw=50000, min_krw=700000, currency="KRW",
      expiry="2026-12-31", expiry_text="12월 캠페인 (~2026-12-31)", url=KK_PACK, calc=True,
      conditions=["신규 회원 · 앱 첫 구매", "체험/교통 상품", "최소 결제 70만 원", "쿠폰팩에서 다운로드"]),
)
add(
    e(id="kk-kkgift05", ota="kkday", group="gift", title="연말선물 5% 할인쿠폰", code="KKGIFT05",
      cat="all", benefit="5% 할인", pct=5, currency="KRW", expiry="2026-12-31", expiry_text="12월 캠페인 (~2026-12-31)",
      url=KK_PACK, calc=False, note="할인 한도는 공식 페이지에 표기 없음 — 쿠폰 약관/앱에서 확인하세요.",
      conditions=["해외 인기 여행지 대상", "쿠폰팩에서 다운로드"]),
    e(id="kk-kkgift03", ota="kkday", group="gift", title="연말선물 3% 할인쿠폰", code="KKGIFT03",
      cat="all", benefit="3% 할인", pct=3, currency="KRW", expiry="2026-12-31", expiry_text="12월 캠페인 (~2026-12-31)",
      url=KK_PACK, calc=False, note="할인 한도는 공식 페이지에 표기 없음.",
      conditions=["해외 인기 여행지 대상", "쿠폰팩에서 다운로드"]),
    e(id="kk-kk26bye", ota="kkday", group="gift", title="연말선물 8% 할인쿠폰", code="KK26BYE",
      cat="all", benefit="8% 할인", pct=8, currency="KRW", expiry="2026-12-31", expiry_text="12월 캠페인 (~2026-12-31)",
      url=KK_PACK, calc=False, note="할인 한도는 공식 페이지에 표기 없음.",
      conditions=["해외 인기 여행지 대상", "쿠폰팩에서 다운로드"]),
    e(id="kk-kk26byekr", ota="kkday", group="gift", title="연말 도메스틱(국내) 할인쿠폰", code="KK26BYEKR",
      cat="all", benefit="국내 인기 여행지 할인", currency="KRW", expiry="2026-12-31", expiry_text="12월 캠페인 (~2026-12-31)",
      regions=["korea"], url=KK_PACK, calc=False, note="할인율·한도는 공식 페이지에 표기 없음 — 쿠폰 약관 확인.",
      conditions=["국내 인기 여행지 대상", "쿠폰팩에서 다운로드"]),
)
add(
    e(id="kk-macau2625", ota="kkday", group="blog", title="마카오 투어 & 액티비티 25% 할인", code="MACAU2625",
      cat="activity", benefit="25% 할인", pct=25, currency="KRW", expiry="2026-12-31", expiry_text="12월 캠페인 (~2026-12-31)",
      regions=["macau"], url=KK_BLOG, calc=False, note="할인 한도 표기 없음 — 쿠폰 약관 확인.",
      conditions=["마카오 투어·액티비티 전체"]),
    e(id="kk-macau2610", ota="kkday", group="blog", title="마카오 투어 & 액티비티 10% 할인", code="MACAU2610",
      cat="activity", benefit="10% 할인", pct=10, currency="KRW", expiry="2026-12-31", expiry_text="12월 캠페인 (~2026-12-31)",
      regions=["macau"], url=KK_BLOG, calc=False, note="할인 한도 표기 없음 — 쿠폰 약관 확인.",
      conditions=["마카오 투어·액티비티 전체"]),
    e(id="kk-sws8", ota="kkday", group="blog", title="스위스 상품 8% 할인", code="KK2026SWS8",
      cat="all", benefit="8% 할인", pct=8, currency="KRW", expiry="2026-12-31", expiry_text="12월 캠페인 (~2026-12-31)",
      regions=["switzerland"], url=KK_BLOG, calc=False, conditions=["스위스 전체 상품"]),
    e(id="kk-sws10", ota="kkday", group="blog", title="스위스 상품 10% 할인", code="KK2026SWS10",
      cat="all", benefit="10% 할인", pct=10, currency="KRW", expiry="2026-12-31", expiry_text="12월 캠페인 (~2026-12-31)",
      regions=["switzerland"], url=KK_BLOG, calc=False, conditions=["스위스 전체 상품"]),
    e(id="kk-sws12", ota="kkday", group="blog", title="스위스 상품 12% 할인", code="KK2026SWS12",
      cat="all", benefit="12% 할인", pct=12, currency="KRW", expiry="2026-12-31", expiry_text="12월 캠페인 (~2026-12-31)",
      regions=["switzerland"], url=KK_BLOG, calc=False, conditions=["스위스 전체 상품"]),
    e(id="kk-thsr24", ota="kkday", group="blog", title="대만 고속철도(THSR) 50% 할인", code="KKTHSR24",
      cat="transport", benefit="50% 할인", pct=50, currency="KRW", expiry="2026-12-31", expiry_text="12월 캠페인 (~2026-12-31)",
      regions=["taiwan"], url=KK_BLOG, calc=False, conditions=["대만 THSR(고속철도) 한정"]),
    e(id="kk-kswin85", ota="kkday", group="blog", title="겨울 관련 여행 상품 15% 할인", code="KSWIN85",
      cat="all", benefit="15% 할인", pct=15, currency="KRW", expiry="2026-12-31", expiry_text="12월 캠페인 (~2026-12-31)",
      url=KK_BLOG, calc=False, conditions=["겨울 관련 여행 상품"]),
    e(id="kk-kstour65", ota="kkday", group="blog", title="겨울 관련 여행 상품 35% 할인", code="KSTOUR65",
      cat="all", benefit="35% 할인", pct=35, currency="KRW", expiry="2026-12-31", expiry_text="12월 캠페인 (~2026-12-31)",
      url=KK_BLOG, calc=False, conditions=["겨울 관련 여행 상품"]),
    e(id="kk-ksnew50", ota="kkday", group="blog", title="겨울 관련 여행 상품 신규 한정 50% 할인", code="KSNEW50",
      cat="all", benefit="신규 한정 50% 할인", pct=50, currency="KRW", expiry="2026-12-31", expiry_text="12월 캠페인 (~2026-12-31)",
      url=KK_BLOG, calc=False, conditions=["겨울 관련 여행 상품", "신규 고객 한정"]),
    e(id="kk-hk5a", ota="kkday", group="blog", title="홍콩 옹핑 360 케이블카 50% 할인", code="KK2026HK5A",
      cat="activity", benefit="50% 할인", pct=50, currency="KRW", expiry="2026-12-31", expiry_text="12월 캠페인 (~2026-12-31)",
      regions=["hongkong"], url=KK_BLOG, calc=False, conditions=["옹핑 360 케이블카 한정"]),
    e(id="kk-hk5b", ota="kkday", group="blog", title="홍콩 빅토리아 피크트램 & 스카이테라사 50% 할인", code="KK2026HK5B",
      cat="activity", benefit="50% 할인", pct=50, currency="KRW", expiry="2026-12-31", expiry_text="12월 캠페인 (~2026-12-31)",
      regions=["hongkong"], url=KK_BLOG, calc=False, conditions=["빅토리아 피크트램 & 스카이테라사 한정"]),
    e(id="kk-hk5c", ota="kkday", group="blog", title="홍콩 빅토리아 하버 나이트 크루즈 50% 할인", code="KK2026HK5C",
      cat="activity", benefit="50% 할인", pct=50, currency="KRW", expiry="2026-12-31", expiry_text="12월 캠페인 (~2026-12-31)",
      regions=["hongkong"], url=KK_BLOG, calc=False, conditions=["빅토리아 하버 나이트 크루즈 한정"]),
    e(id="kk-thaia", ota="kkday", group="blog", title="치앙마이 나이트 사파리 50% 할인", code="KK26THAIA",
      cat="activity", benefit="50% 할인", pct=50, currency="KRW", expiry="2026-12-31", expiry_text="12월 캠페인 (~2026-12-31)",
      regions=["thailand"], url=KK_BLOG, calc=False, conditions=["치앙마이 나이트 사파리 한정"]),
    e(id="kk-thaij", ota="kkday", group="blog", title="방콕 BTS 스카이트레인 1일 패스 50% 할인", code="KK26THAIJ",
      cat="transport", benefit="50% 할인", pct=50, currency="KRW", expiry="2026-12-31", expiry_text="12월 캠페인 (~2026-12-31)",
      regions=["thailand"], url=KK_BLOG, calc=False, conditions=["방콕 BTS 1일 패스 한정"]),
    e(id="kk-thaif", ota="kkday", group="blog", title="방콕 실롬 타이 쿠킹 클래스 50% 할인", code="KK26THAIF",
      cat="activity", benefit="50% 할인", pct=50, currency="KRW", expiry="2026-12-31", expiry_text="12월 캠페인 (~2026-12-31)",
      regions=["thailand"], url=KK_BLOG, calc=False, conditions=["방콕 실롬 타이 쿠킹 클래스 한정"]),
    e(id="kk-swsa", ota="kkday", group="blog", title="리기 칼트바드 스파 입장권 50% 할인", code="KK26SWSA",
      cat="activity", benefit="50% 할인", pct=50, currency="KRW", expiry="2026-12-31", expiry_text="12월 캠페인 (~2026-12-31)",
      regions=["switzerland"], url=KK_BLOG, calc=False, conditions=["리기 칼트바드 스파 입장권 한정"]),
    e(id="kk-swsb", ota="kkday", group="blog", title="리기산 일일권 50% 할인", code="KK26SWSB",
      cat="activity", benefit="50% 할인", pct=50, currency="KRW", expiry="2026-12-31", expiry_text="12월 캠페인 (~2026-12-31)",
      regions=["switzerland"], url=KK_BLOG, calc=False, conditions=["리기산 일일권 한정"]),
    e(id="kk-swsc", ota="kkday", group="blog", title="유럽 eSIM 50% 할인", code="KK26SWSC",
      cat="activity", benefit="50% 할인", pct=50, currency="KRW", expiry="2026-12-31", expiry_text="12월 캠페인 (~2026-12-31)",
      regions=["switzerland"], url=KK_BLOG, calc=False, conditions=["유럽 eSIM 한정"]),
    e(id="kk-gbtb50", ota="kkday", group="blog", title="싱가포르 가든스 바이 더 베이 50% 할인", code="KKGBTB50",
      cat="activity", benefit="50% 할인", pct=50, currency="KRW", expiry="2026-12-31", expiry_text="12월 캠페인 (~2026-12-31)",
      regions=["singapore"], url=KK_BLOG, calc=False, conditions=["가든스 바이 더 베이 한정"]),
    e(id="kk-river50", ota="kkday", group="blog", title="싱가포르 클락키 리버크루즈 50% 할인", code="KKRIVER50",
      cat="activity", benefit="50% 할인", pct=50, currency="KRW", expiry="2026-12-31", expiry_text="12월 캠페인 (~2026-12-31)",
      regions=["singapore"], url=KK_BLOG, calc=False, conditions=["클락키 리버크루즈 한정"]),
    e(id="kk-night50", ota="kkday", group="blog", title="싱가포르 만다이 나이트 사파리 50% 할인", code="KKNIGHT50",
      cat="activity", benefit="50% 할인", pct=50, currency="KRW", expiry="2026-12-31", expiry_text="12월 캠페인 (~2026-12-31)",
      regions=["singapore"], url=KK_BLOG, calc=False, conditions=["만다이 나이트 사파리 한정"]),
    e(id="kk-hfp5off", ota="kkday", group="blog", title="프리미엄 간사이 조이패스 1+1 추가 할인 5%", code="HFP5OFF",
      cat="transport", benefit="5% 할인", pct=5, currency="KRW", expiry="2026-12-31", expiry_text="12월 캠페인 (~2026-12-31)",
      regions=["japan"], url=KK_BLOG, calc=False, conditions=["프리미엄 간사이 조이패스 1+1 상품"]),
)
add(
    e(id="kk-hyundai", ota="kkday", group="card", kind="auto", title="현대카드 M포인트 10% 사용 (10만 원 이상)", code=None,
      company="현대카드", cat="all", benefit="10% M포인트 사용 · 최대 2만 M포인트", pct=10, cap_krw=20000, min_krw=100000,
      currency="KRW", expiry="2026-12-31", expiry_text="2026-12-01~12-31", url=KK_HYUNDAI, calc=True,
      conditions=["M포인트 적립·사용 가능한 현대카드(법인·Gift 제외)", "결제 방법에서 현대카드 선택 후 'M포인트 사용' 체크", "쿠폰·포인트 적용 후 최종 결제금액 10만 원 이상", "코드 입력이 아닌 결제수단 선택 방식"]),
    e(id="kk-woori", ota="kkday", group="card", kind="auto", title="우리카드 3% 캐시백 (7만 원 이상)", code=None,
      company="우리카드", cat="all", benefit="3% 캐시백 · 최대 1만 원", pct=3, cap_krw=10000, min_krw=70000,
      currency="KRW", expiry="2026-12-31", expiry_text="12월 내내", url=KK_WOORI, calc=True,
      conditions=["우리카드 앱에서 '#KKday' 꾹 담기 선행", "우리카드 개인 신용카드(체크·법인·선불·기프트 제외)", "최종 결제금액 7만 원 이상", "기간 내 1인 1회"]),
    e(id="kk-shinhan", ota="kkday", group="card", kind="auto", title="신한카드 5% 캐시백 (12/15~31 상향, 7만 원 이상)", code=None,
      company="신한카드", cat="all", benefit="5% 캐시백 (12/15~31 상향) · 7만 원 이상", pct=5, min_krw=70000,
      currency="KRW", expiry="2026-12-31", expiry_text="12월 내내 (12/15~31 5% 상향)", url=KK_SHINHAN, calc=True,
      conditions=["신한카드 고객(신한카드 마이샵 쿠폰 등록 필요)", "최종 결제금액 7만 원 이상", "기본 3% → 12월 15~31일 5% 캐시백 상향", "캐시백 한도는 공식 페이지에 표기 없음 — 결제 전 확인"]),
)

# --- 2027-01-01 공식 확인: KKday × 롯데카드 1월 행사 (2027-01-01~01-31) ---
KK_LOTTECARD = "https://www.kkday.com/ko/promo/lottecard"
CURRENT_OTA = "kkday"
add(
    e(id="kk-lottecard", ota="kkday", group="card", kind="auto", title="KKday × 롯데카드 1월 행사 — 10만 원 이상 이용 시 9만 원 캐시백", code=None,
      company="롯데카드", cat="all", benefit="10만 원 이상 이용 시 9만 원 캐시백 · 리볼빙 유지 시 1만 원 추가 · 해외 가맹점(1/11~1/31) 최대 50만 원 · 멤버십 구독 최대 3만 원 할인",
      fixed_krw=90000, cap_krw=90000, min_krw=100000, currency="KRW", expiry="2027-01-31",
      expiry_text="2027-01-01~01-31 이용 · 캐시백 2027-02-26 지급 · 해외 가맹점 1/11~1/31", url=KK_LOTTECARD, calc=False, featured=True, featured_rank=6, badge="1월 신행사",
      note="2027-01-02 03시 KKday 공식 프로모션 페이지(web_fetch 크롤 본문 확인 · curl HTTP 403) 재확인 — 약관 변동 없음 · 행사기간 2027-01-01~01-31 · 대상 카드 LOCA LIKIT 1.5/2.0/일반·디지로카 Las Vegas/London · 10만 원 이상 이용 시 9만 원 캐시백(직전 6개월 무실적 + 응모 + 선택동의 4종 필수 · 2027-02-26 지급) · 리볼빙 신청 유지 시 1만 원 추가(수수료율 연 4.9~19.9% 유의) · 롯데백화점몰 쿠폰 · 해외 가맹점(1/11~1/31) 50만↑ 1만 / 500만↑ 5만 / 3,000만↑ 50만 원 · 멤버십 구독 최대 3만 원 할인",
      conditions=["대상 카드: LOCA LIKIT 1.5·2.0·일반, 디지로카 Las Vegas·London", "10만 원 이상 이용 · 직전 6개월 무실적", "사전 응모 + 선택동의 4종(마케팅·장기/단기카드대출 등) 유지 필수", "캐시백 2027-02-26 지급 · 리볼빙 유지 시 1만 원 추가(수수료율 연 4.9~19.9%)", "해외 가맹점 캐시백 2027-01-11~01-31: 50만↑ 1만 / 500만↑ 5만 / 3,000만↑ 50만 원"]),
)

CURRENT_OTA = "kkday"
add(
    e(id="kk-kansai-joypass-1plus1", ota="kkday", group="deal", title="간사이 조이패스 [1+1] — 3개 시설 선택 ₩17,607 (52% OFF · 2장 총 ₩35,214 · 환불 불가)", badge="신규 옵션",
      cat="transport", benefit="장당 ₩17,607 (52% OFF · 정가 ₩36,853) · 수량 2장 고정 · 총 ₩35,214", currency="KRW",
      expiry=None, expiry_text="상품 페이지 표시가 (2026-12-31 확인) · 별도 종료일 미표시", regions=["japan"],
      url="https://www.kkday.com/ko/product/131268-kansai-1-week-free-pass", calc=False,
      note="2027-01-02 KKday 공식 상품 페이지(비로그인 브라우저 열람) 확인 — [1+1] 간사이 조이 패스 1 Week Free Pass | 3개 시설 선택 (상품번호 #131268) · 장당 ₩17,607 · 52% OFF (정가 ₩36,853, 전일 17,690에서 ▼83) · 12/31 날짜 선택 가능 · 총액은 날짜 선택 전 '-' 표시 — 계산상 2장 ₩35,214 · 수량 2장 고정(−/+ 비활성) — 티켓 2장 묶음 · '주문 확정 후 주문 변경, 교환, 환불은 불가합니다' · 바우처 교환 기한 발행일로부터 270일 이내 · 첫 시설 교환 후 7일 · 각 시설 1회 · 성인·아동 동일 티켓 · 가장 빠른 예약 가능일 2026-12-31 · 잔여 수량·재고 표시 없음(선착순 · 미확인) · 같은 페이지 3개 ₩36,853(정가 ₩97,457, 무료 취소) · 6개 ₩57,328(정가 ₩169,445, 무료 취소) · 프리미엄 ₩148,070(정가 ₩312,766, 53% OFF) · 오사카 주유패스 ₩28,178~ · USJ 입장권 ₩48,400~ · USJ 익스프레스 ₩80,259~",
      conditions=["수량 2장 고정(티켓 2장 묶음) — 1인 2회 입장 해석 아님", "주문 확정 후 주문 변경·교환·환불 불가", "바우처 교환 기한: 발행일로부터 270일 이내 · 첫 시설 교환 후 7일 · 3개 시설 · 각 시설 1회", "가격은 2026-12-31 페이지 표시가 기준 · 잔여 재고 표시 없음(선착순)"]),
)

CURRENT_OTA = "kkday"
add_expired(
    dict(code="26GWINTER65", title="온천·동남아 겨울 쿠폰 35% (최대 USD 25, 최소 USD 100)", benefit="35% 할인", status="공식 확인 불가 — 공식 블로그·쿠폰팩 미기재", url=KK_PACK, note="제3자 집계에만 노출"),
    dict(code="26VISA10 / 26VISA05", title="VISA 전용 페이지 투어·eSIM 10% / 티켓·교통 5%", benefit="5~10% 할인 · 최대 USD 10", status="공식 확인 불가 (제3자 집계)", url=KK_PACK, note="공식 페이지에서 확인되지 않음"),
    dict(code="26MASTER05 / 26MASTER10", title="마스터카드 프리미엄 5% / 10% (USD, 최대 USD 10)", benefit="5~10% 할인", status="공식 확인 불가 (제3자 집계)", url=KK_PACK, note="공식 페이지에서 확인되지 않음"),
    dict(code="APPFIRSTBUY", title="신규회원 앱 첫 구매 해외상품 최대 10%", benefit="최대 10% 할인", status="공식 확인 불가 (제3자 집계)", url=KK_PACK, note="공식 쿠폰팩에 미기재"),
    dict(code="WELCOME3 / WELCOMEAPP01", title="신규회원 8% (최대 1.5만 원) / 앱 전용 5% (최대 5만 원)", benefit="5~8% 할인", status="공식 확인 불가", url=KK_PACK, note="현행 공식 쿠폰은 WELCOMEAPP04·WELCOMEAPP05"),
    dict(code="KKWINTER2K / 5K / 10K", title="12월 공용 2,000 / 5,000 / 10,000원 할인", benefit="2,000~10,000원 할인", status="공식 확인 불가", url=KK_PACK, note="공식 쿠폰팩·블로그 미기재"),
    dict(code="NH농협카드 즉시할인", title="NH농협카드 즉시할인", benefit="—", status="종료 (2026-11-30, 제3자 기준)", url=KK_PACK, note="종료된 프로모션"),
    dict(code="싱가포르 쿠폰 · 크루즈 20% · USJ 1+1", title="싱가포르 쿠폰·크루즈 20%·USJ 1+1", benefit="—", status="공식 확인 불가 — 12-01 공식 페이지에서 삭제됨", url=KK_PACK, note="제3자 기준"),
)

# =====================================================================
# 4) AGODA  (카드사 제휴, 예약 2026-10-01~12-31 / 투숙 ~2027-06-30)
# =====================================================================
AG_CONDS = ["카드사 전용 아고다 페이지 경유", "결제 통화 USD 선택", "'프로모션 상품' 배지 숙소·객실의 선결제(지금 결제)만", "'숙소에서 요금 결제' 객실 제외 · 세금·봉사료 제외 객실 요금만 할인", "다른 할인·간편결제 중복 불가 · 예약 후 소급 불가 · 예산 소진 시 조기 종료"]
AG_REGION_RATES = dict(default=7, special={"thailand": 10, "usa": 10, "malaysia": 10})

AG_CARDS = [
    ("신한카드", "https://www.agoda.com/ko-kr/shinhancard",
     "https://www.shinhancard.com/pconts/html/benefit/event/1238187_2239.html", "official",
     ["신한카드 고객(법인·BC·선불·기프트 제외)", "이용고객명 = 카드 소지자명", "해외이용수수료 발생"]),
    ("KB국민카드", "https://card.kbcard.com/BON/DVIEW/HBBMCXCRVNEC0001?eventNum=1002169&mainCC=a",
     "https://card.kbcard.com/BON/DVIEW/HBBMCXCRVNEC0001?eventNum=1002169&mainCC=a", "official",
     ["KB국민 개인 신용/체크 국내외겸용 카드(K-World 포함)", "기업·BC·마에스트로 제외", "할인금액 제한 없음"]),
    ("NH농협카드", "https://www.agoda.com/ko-kr/nhcard",
     "https://card.nonghyup.com/servlet/IpCb2002R.act?EVT_CRT_SQNO=4123", "official",
     ["NH농협 해외겸용 개인카드(비씨·선불/기프트 제외)", "Mastercard/VISA는 USD 결제 권장", "순수 객실 요금 기준"]),
    ("현대카드", "https://www.agoda.com/ko-kr/hyundaicard", None, "indirect",
     ["모든 현대카드(법인·국내전용 제외)", "VISA/Mastercard 브랜드 결제 통화 변경 안내", "해외이용수수료 발생"]),
    ("하나카드", "https://www.agoda.com/ko-kr/hanacard", None, "indirect",
     ["하나카드 이름·로고가 있는 유효한 신용/체크카드", "선불 결제 완료 호텔 예약"]),
    ("우리카드", "https://www.agoda.com/ko-kr/wooricard", None, "indirect",
     ["'프로모션 상품' 배지 숙소", "전용 페이지 경유"]),
    ("롯데카드", "https://www.agoda.com/ko-kr/lottecardevent", None, "indirect",
     ["롯데카드 이름·로고가 있는 신용/체크카드", "선불 결제 완료 예약"]),
    ("BC카드", "https://www.agoda.com/ko-kr/bccard", None, "indirect",
     ["BC카드 이름·로고가 있는 신용/체크카드(해외승인)"]),
]
for i, (card, url, src, vlevel, extra) in enumerate(AG_CARDS):
    add(e(id="agoda-" + str(i), ota="agoda", group="card", kind="auto", title=card + " 숙소 10% / 7% 즉시 할인", code=None,
          company=card, cat="hotel", benefit="태국·미국·말레이시아 10% · 그 외 지역 7%",
          region_rates=AG_REGION_RATES, currency="USD", expiry="2026-12-31",
          expiry_text="예약 2026-10-01~12-31 · 투숙 ~2027-06-30",
          url=url, source_url=src if src else url, verify=vlevel,
          calc=True, featured=(i == 0), featured_rank=12 if i == 0 else 50,
          conditions=AG_CONDS + extra + (["카드사 공식 이벤트 페이지 확인"] if vlevel == "official" else ["카드사 이벤트 안내 전문을 인용한 간접 확인 — 결제 전 카드사 페이지에서 최종 확인"])))

# 2026-12-22 아고다 자체 「오늘의 특별 혜택」 페이지 (버튼 수령형 쿠폰 2종 + 특가 캠페인)
AG_DEALS = "https://www.agoda.com/ko-kr/deals"
AG_PAYDAY = "https://www.agoda.com/ko-kr/c/PayDaySale"
AG_DEAL_CONDS = ["아고다 '오늘의 특별 혜택' 페이지에서 진행", "코드 입력형이 아닌 버튼·링크 적용 방식", "회원·지역·시점에 따라 보이는 쿠폰·캠페인이 다를 수 있음"]
add(
    e(id="agoda-coupon-40k", ota="agoda", group="deal", title="오늘의 특별 혜택 — 숙소 최대 ₩40,000 할인 쿠폰 (버튼 수령형)", code=None,
      cat="hotel", benefit="숙소 최대 ₩40,000 할인", fixed_krw=40000, currency="ANY", expiry=None,
      expiry_text="페이지 표시 '3일 후 만료' (2026-12-31 확인 시점) · 2027-01-01 동적 렌더링으로 갱신·만료 여부 미확인", url=AG_DEALS, calc=False,
      conditions=AG_DEAL_CONDS + ["'할인 쿠폰 적용하기' 버튼으로 적용", "페이지에 코드 문자열 미노출 — 계정·지역별 개인화 가능"]),
    e(id="agoda-coupon-60k", ota="agoda", group="deal", title="오늘의 특별 혜택 — 숙소 최대 ₩60,000 할인 쿠폰 (버튼 수령형)", code=None,
      cat="hotel", benefit="숙소 최대 ₩60,000 할인 · 최소 예약 금액 ₩138,200", fixed_krw=60000, min_krw=138200, currency="ANY", expiry=None,
      expiry_text="페이지 표시 '3일 후 만료' (2026-12-31 확인 시점) · 2027-01-01 동적 렌더링으로 갱신·만료 여부 미확인", url=AG_DEALS, calc=False,
      conditions=AG_DEAL_CONDS + ["'할인 쿠폰 적용하기' 버튼으로 적용", "최소 예약 금액 ₩138,200", "페이지에 코드 문자열 미노출 — 계정·지역별 개인화 가능"]),
    e(id="agoda-deal-15", ota="agoda", group="deal", kind="auto", title="기간 한정 요금 할인 — 최대 15% 할인", code=None,
      cat="hotel", benefit="최대 15% 할인", pct=15, currency="ANY", expiry=None, expiry_text="페이지 표기 별도 종료일 없음",
      url=AG_DEALS, calc=False,
      conditions=["'지금 적용하기'로 아고다 기간 한정 특가 요금 적용", "일부 숙소·객실 제외"]),
    e(id="agoda-deal-domestic", ota="agoda", group="deal", kind="auto", title="국내 숙소 특가 — 최대 25% 할인", code=None,
      cat="hotel", benefit="국내 호텔·리조트 최대 25% 할인", pct=25, currency="ANY", expiry=None, expiry_text="페이지 표기 별도 종료일 없음",
      regions=["korea"], url=AG_DEALS, calc=False,
      conditions=["국내 호텔·리조트 대상", "일부 숙소·객실 제외"]),
    e(id="agoda-deal-intl", ota="agoda", group="deal", kind="auto", title="해외 여행 특가 상품 — 최대 30% 할인", code=None,
      cat="hotel", benefit="해외 호텔·리조트 최대 30% 할인", pct=30, currency="ANY", expiry=None, expiry_text="페이지 표기 별도 종료일 없음",
      url=AG_DEALS, calc=False,
      conditions=["해외 호텔·리조트 대상", "일부 숙소·객실 제외"]),
    e(id="agoda-deal-payday", ota="agoda", group="deal", kind="auto", title="Payday Sale — 일부 숙소 추가 20% 할인 (버튼 수령형)", code=None,
      cat="hotel", benefit="일부 숙소 예약 시 추가 20% 할인 · 호텔 & Agoda Homes 숙소", pct=20, currency="ANY", expiry=None,
      expiry_text="프로모션 기간: 매월 마지막 5일간 · 예약일로부터 90일 이내 체크인",
      url=AG_PAYDAY, calc=False,
      note="2027-01-02 아고다 Payday Sale 페이지(agoda.com/ko-kr/c/PayDaySale, 브라우저 열람 · 전일 동일) 확인 — 페이지 문구 '일부 숙소 예약 시 20% 추가 할인 혜택을 누려보세요!' · 프로모션 기간 '매월 마지막 5일간' · '예약일로부터 90일 이내에 체크인하는 특정 아고다 예약'(프로모션 요금) · 숙소별 취소 정책 적용 · 세금 등 별도 · 코드 문자열 없음(버튼·캠페인형) · 노출 숙소 수·개별 할인폭은 세션·날짜에 따라 달라 미확인",
      conditions=["아고다 'Payday Sale' 페이지(또는 '오늘의 특별 혜택' 특별 캠페인 목록)에서 진행", "일부 숙소 예약 시 20% 추가 할인", "프로모션 기간: 매월 마지막 5일간", "예약일로부터 90일 이내에 체크인하는 특정 아고다 예약(프로모션 요금) 대상", "숙소별 취소 정책 적용 · 세금 등 별도", "코드 입력 방식이 아닌 버튼·캠페인형 — 코드 문자열 미노출"]),
)

CURRENT_OTA = "agoda"
add_expired(
    dict(code=None, title="주말 깜짝 할인 — 최대 25% 할인 (VIP 주말 전용 요금) · 12/28 페이지 미노출", benefit="최대 25% 할인 · VIP 주말 전용 요금 (일·목요일 제외)", status="12/28 '오늘의 특별 혜택' 페이지 미노출 (기간 한정 혜택 6→5종)", url=AG_DEALS, note="2026-12-26 신규 노출(기간 한정 혜택 4→5종) → 12-27 6종 → 12-28 기간 한정 혜택 5종으로 감소하며 '주말 깜짝 할인 – 최대 25% 할인' 문자열 미노출(0건) — 종료·중단으로 추정 (공식 공지 미확인)"),
    dict(code=None, title="아고다 2026년 1~9월 이전 배너/지역 (중국·이탈리아 10%)", benefit="10%", status="구형 — 2026-10-01부터 대상 지역 변경", url="https://www.agoda.com/ko-kr/", note="2026-09분까지 10% 지역은 태국·중국·이탈리아였음 → 현재는 태국·미국·말레이시아"),
    dict(code=None, title="신한카드×아고다 2025-10~2025-12 / 2026-01~03 이벤트", benefit="—", status="종료", url="https://www.agoda.com/ko-kr/shinhancard", note="신한카드 이벤트 페이지에 종료 표시"),
    dict(code=None, title="삼성카드×아고다 (2026-09분까지 10%/7% 운영)", benefit="—", status="공식 페이지에서 확인 불가", url="https://www.agoda.com/ko-kr/", note="2026-10월 이후 전용 페이지가 열리지 않는다는 제3자 확인 — 12월 진행 여부 확인 불가"),
    dict(code=None, title="트래블월렛 아고다 지역별 7~10%", benefit="7~10%", status="공식 페이지에서 확인 불가 (제3자 집계)", url="https://www.agoda.com/ko-kr/", note="공식 제휴 자료 미확인"),
    dict(code=None, title="네이버페이·토스페이 11% 할인 (최대 USD 100)", benefit="11%", status="공식 페이지에서 확인 불가 (제3자 집계)", url="https://www.agoda.com/ko-kr/", note="제3자 집계 정보"),
    dict(code=None, title="마스터카드 등급별 8~16% / 토스뱅크·카카오뱅크 체크 7~10%", benefit="7~16%", status="공식 페이지에서 확인 불가 (제3자 집계)", url="https://www.agoda.com/ko-kr/", note="등급별 상이 · 제3자 집계"),
)

# =====================================================================
# 5) BOOKING.COM  (2026-12-18 공식 확인 1건)
# =====================================================================
BK_EVT = "https://card.kbcard.com/BON/DVIEW/HBBMCXCRVNEC0001?eventNum=1000060&mainCC=a"
add(
    e(id="booking-kbvisa", ota="booking", group="card", kind="payback", title="KB국민 Visa 개인 신용카드 — 월렛포인트 10% 페이백", code=None,
      company="KB국민카드", cat="hotel", benefit="월렛포인트 10% 페이백 · 최대 €200 상당",
      pct=10, cap_krw=310000, cap_eur=200, currency="ANY",
      expiry="2026-12-31", expiry_text="예약 ~2026-12-31 · 투숙 ~2027-01-05",
      url=BK_EVT, source_url=BK_EVT, calc=True, featured=True, featured_rank=13,
      conditions=["KB국민 Visa 개인 신용카드(KB국민 기업·비씨 제외)", "KB국민카드 공식 이벤트 페이지의 전용 '바로가기' 경유 예약·결제만", "부킹닷컴 앱 예약 제외", "'캐시백 배지' 숙소만 · 카드 결제 불가 숙소 제외", "취소·노쇼 제외 · GMT 기준", "체크아웃 후 64일 이후 Wallet 포인트 지급(계정 등록 이메일 사용)", "최대 €200 상당(약 31만 원 환산 기준)"]),
)
BK_DEALS = "https://www.booking.com/dealspage.ko.html"
add(
    e(id="booking-yearend", ota="booking", group="deal", kind="auto", title="연말맞이 특가 — 최소 15% 할인", code=None,
      cat="hotel", benefit="최소 15% 이상 할인 (세금·기타 비용 제외 요금 기준)", pct=15, currency="ANY",
      expiry="2027-01-07", expiry_text="예약 2026-09-03~2027-01-07 · 숙박 2026-10-01~2027-01-07",
      url=BK_DEALS, calc=False,
      note="할인율은 상품에 따라 더 높을 수 있으며, 세금 및 기타 비용을 제외한 요금에만 적용됩니다.",
      conditions=["부킹닷컴 '연말맞이 특가' 참여 숙소", "예약 2026-09-03~2027-01-07 · 숙박 2026-10-01~2027-01-07", "숙소별 할인율 상이 (최소 15%)", "요금제별 무료 취소 기한은 예약 화면에서 확인"]),
)
CURRENT_OTA = "booking"
add_expired(
    dict(code=None, title="Visa 카드 최대 10% 캐시백 (2026-10-01~12-31, 비자 전용 페이지)", benefit="최대 10%", status="공식 페이지에서 확인 불가 (제3자 집계)", url="https://www.booking.com/", note="KB국민 Visa 10% 월렛포인트백과 동일 이벤트의 Visa 일반 안내일 수 있음"),
    dict(code=None, title="KB국민카드 최대 12% 리워드", benefit="12%", status="구형 이벤트 페이지 (종료)", url=BK_EVT, note="2023.12.01~12.31 등 종료된 이벤트"),
    dict(code=None, title="롯데카드 10% 할인 (최대 5만 원, 최소 30만 원)", benefit="10%", status="종료/구형 (2026-01 기사 기준)", url="https://www.booking.com/", note="현행 공식 확인 불가"),
    dict(code=None, title="현대카드 5% 캐시백 (최대 3만 원)", benefit="5%", status="종료/구형 (2026-01 기사 기준)", url="https://www.booking.com/", note="현행 공식 확인 불가"),
    dict(code=None, title="신한카드(올댓) 부킹닷컴 8% 적립", benefit="8%", status="종료 (2022년 이벤트)", url="https://www.booking.com/", note="2022년 이벤트"),
    dict(code=None, title="삼성·하나·우리·NH농협·BC 카드 제휴", benefit="—", status="공식 페이지에서 확인 불가", url="https://www.booking.com/", note="2026-12-18 검색 결과에서 공식 페이지 미확인"),
    dict(code=None, title="'2027 새해맞이 특가 최소 15%' · '블랙프라이데이 최대 40%'", benefit="15~40%", status="공식 페이지에서 확인 불가 (제3자 할인코드 사이트)", url="https://www.booking.com/", note="부킹닷컴 공식 프로모션 페이지에서 직접 확인 필요"),
    dict(code=None, title="Genius 회원 할인 10~20%", benefit="10~20%", status="카드사 제휴 아님 — 부킹닷컴 자체 로열티 프로그램", url="https://www.booking.com/", note="부킹닷컴 공식 정책(카드사 제휴 범위에서 제외)"),
)

# =====================================================================
# 카드사별 최고 할인율 비교표 (수동 정리 — 데이터와 동일 출처)
# =====================================================================
COMPARISON = {
    "trip": {
        "cols": ["카드사", "호텔", "항공권", "액티비티", "결제 통화", "예약 기한"],
        "rows": [
            ["신한카드", "7% (SHINHAN7)", "10% 최대 $100 (SHFLT10)<br>4% (SHINHAN4 · 제3자 표기)", "3% (SHINHAN3)", "USD<br>(액티비티는 KRW)", "예약 ~2027-01-31 (공식)<br>항공 출발 ~2027-03-31"],
            ["KB국민카드", "6% (KBTPH8)", "3% (KBTP3)", "4% (KBTP4)", "USD", "2027-01-01~12-31 (공식)"],
            ["마스터카드 World·World Elite", "15% 최대 $100 (MAPH15)<br>6% (MAP6)", "3% (MAP3)", "5% (MATRIP5)", "USD", "~2026-12-31 (종료 · 1월 연장 미확인)"],
            ["Visa", "6% (VISAHOTEL06)", "3% (VISAF3)", "4% (VISATOUR4)", "USD", "~2027-12-31"],
            ["우리카드", "6% (WOORICARD06)", "3% (WOORICARD03)", "4% 최대 $25 (WOORICARDTNT4)", "호텔 모든 통화<br>항공·액티비티 USD", "~2027-06-30"],
            ["BC카드", "6% (BCTRIP6)<br>3% (BCTRIP3)", "3% (BCTRIP3)", "3% (BCACTIVITY3)", "KRW", "~2027-12-31<br>(BCTRIP7 7%는 12-31 종료)"],
            ["삼성카드", "3% 최대 1만 원 (SAMH3)", "3% 최대 1.2만 원 (SAMF3)", "5% (코드 문자열 미표시)", "KRW", "~2027-06-30"],
        ],
    },
    "klook": {
        "cols": ["카드 / 결제수단", "핵심 할인", "대상", "결제 통화", "기간"],
        "rows": [
            ["신한카드 SOL트립앤샵 체크(Visa)", "전상품 30% 최대 $50 (VISASHINHANALL30)<br>호텔 $50 / $100 할인", "일본·중국·베트남 호텔 제외 전상품", "USD", "2027-02-28 (제3자 검증분 · 결제창 재확인)"],
            ["삼성카드 Visa", "호텔 $40 (SSVISAHOT20 · 최소금액 표기 불일치) · 액티비티 $20 · 전상품 10% 최대 $15", "일본·중국 중심", "USD", "2027-01-31 (제3자 검증분 · 결제창 재확인)"],
            ["우리카드 Mastercard", "전상품 $10 · 일본 액티비티 10% 최대 $15", "일본·베트남", "USD", "2026-12-31 (종료)"],
            ["KB국민 트래블러스 체크(마카오·홍콩)", "디즈니랜드 20% 최대 $30<br>호텔 10% 최대 $20", "마카오·홍콩", "USD", "2026-12-31 (종료)"],
            ["KB국민 트래블러스 체크(마스터, USD)", "테마파크 20% · 투어 20% · 호텔 15% · 전상품 10% (KOOKMIN*)", "제3자 교차확인 — 공식 페이지 미확인 · 결제창 재확인 필요", "USD", "2027-03-31"],
            ["유니온페이 프리미엄", "일본·베트남 상품 $20 / $30", "일본·베트남", "USD", "2026-12-31 (종료)"],
            ["NH농협 유니온페이", "프리미엄 $20 / $30<br>일반 호텔 6% 최대 $300 · 상품 5% 최대 $100", "일본·베트남 / 전상품", "USD", "2026-12-31 (종료)"],
            ["KB국민카드 (마스터)", "유럽 전상품 10% 최대 $15<br>파리 디즈니 $50 · 투어 $25", "유럽", "USD", "2026-12-31 (종료)"],
        ],
    },
    "kkday": {
        "cols": ["카드 / 결제수단", "혜택", "조건", "기간"],
        "rows": [
            ["롯데카드 (LOCA LIKIT 1.5·2.0·일반, 디지로카 Las Vegas·London)", "10만 원 이상 이용 시 9만 원 캐시백 (+리볼빙 1만 원·해외 가맹점 최대 50만 원)", "직전 6개월 무실적 · 응모 · 선택동의 4종 유지 · 캐시백 2027-02-26 지급", "2027-01-01~01-31"],
            ["현대카드·신한카드·우리카드", "12월 캐시백 (M포인트 10% · 5% · 3%)", "12/31 종료 → EXPIRED", "2026-12-31 종료"],
        ],
    },
    "agoda": {
        "cols": ["카드사", "할인율 (태국·미국·말레이시아 / 그 외)", "확인 수준", "예약 기한", "전용 페이지"],
        "rows": [
            ["신한카드", "10% / 7%", "공식 확인 (신한카드 이벤트 페이지)", "2026-12-31 (종료)", "agoda.com/ko-kr/shinhancard"],
            ["KB국민카드", "10% / 7% (한도 없음)", "공식 확인 (KB국민카드 이벤트)", "2026-12-31 (종료)", "KB국민카드 이벤트 페이지"],
            ["NH농협카드", "10% / 7%", "공식 확인 (NH농협카드 이벤트)", "2026-12-31 (종료)", "agoda.com/ko-kr/nhcard"],
            ["현대카드", "10% / 7%", "간접 확인 (카드사 안내 인용)", "2026-12-31 (종료)", "agoda.com/ko-kr/hyundaicard"],
            ["하나카드", "10% / 7%", "간접 확인 (카드사 안내 인용)", "2026-12-31 (종료)", "agoda.com/ko-kr/hanacard"],
            ["우리카드", "10% / 최대 7%", "간접 확인 (카드사 안내 인용)", "2026-12-31 (종료)", "agoda.com/ko-kr/wooricard"],
            ["롯데카드", "10% / 7%", "간접 확인 (카드사 안내 인용)", "2026-12-31 (종료)", "agoda.com/ko-kr/lottecardevent"],
            ["BC카드", "10% / 7%", "간접 확인 (카드사 안내 인용)", "2026-12-31 (종료)", "agoda.com/ko-kr/bccard"],
        ],
    },
    "booking": {
        "cols": ["카드", "혜택", "조건", "기간"],
        "rows": [
            ["KB국민 Visa 개인 신용카드", "월렛포인트 10% 페이백 (최대 €200 상당)", "전용 바로가기 경유 · 앱 예약 제외 · 캐시백 배지 숙소 · 취소·노쇼 제외 · 체크아웃 64일 후 지급", "예약 ~2026-12-31 (종료 · 1월 연장 미확인)"],
        ],
    },
}

# =====================================================================
# 사용 안내(GUIDE) & FAQ — OTA별
# =====================================================================
GUIDES = {
    "trip": {
        "steps": [
            ("1. 코드 입력형은 결제 화면 '할인코드'란에 붙여넣기", [
                "위 목록에서 원하는 혜택의 <strong>복사</strong> 버튼을 누릅니다.",
                "트립닷컴(또는 카드사 전용 페이지)으로 이동해 항공권·호텔·액티비티를 장바구니에 담습니다.",
                "결제 화면 하단의 <strong>'할인코드'</strong>란에 복사한 코드를 붙여넣고 적용합니다.",
                "결제 통화(USD/KRW)와 할인 금액이 정상 차감되었는지 확인한 뒤 결제를 마칩니다.",
            ]),
            ("2. 쿠폰 받기형은 앱에서 먼저 담기", [
                "반값 트립닷컴·지역 프로모션·금요일 티켓 1+1 등은 <strong>트립닷컴 앱</strong>에서 '쿠폰 받기' 또는 '추가하기'를 눌러 계정에 담습니다.",
                "호텔 쿠폰은 계정의 <strong>할인코드 탭</strong>에 들어오며, 결제 시 선택해 적용합니다.",
                "선착순 수량이 소진되면 담아 둔 쿠폰도 사용할 수 없으니 오픈 시각(매일 11시, 금요일 티켓 1+1 금요일 00:00, GO 차이나 화·목 11시, Go 재팬 수요일 11시 등)에 맞춰 받으세요.",
            ]),
        ],
        "checks": [
            ("결제 통화 조건", "카드사 코드는 신한·KB국민·Visa가 USD 결제, 삼성·BC는 KRW 결제 조건입니다(신한 액티비티 3%는 KRW 결제). 반값·지역 쿠폰은 KRW 결제입니다."),
            ("카드사 전용 페이지 경유", "카드사 할인코드는 트립닷컴이 지정한 카드사 전용 페이지 URL로 들어가서 결제해야 적용됩니다."),
            ("중복 불가·주문당 1개", "쿠폰 1개 주문당 1개만 사용할 수 있고, 트립코인·다른 할인코드와 중복되지 않습니다."),
            ("선착순·예산 소진", "많은 프로모션이 예산 소진 시 기한 전 종료됩니다. 결제 도중 소진되면 결제 완료 후 즉시 취소될 수 있습니다."),
        ],
    },
    "klook": {
        "steps": [
            ("1. 결제 화면에서 바로 입력하기 (가장 빠름)", [
                "상단 쿠폰 목록에서 원하는 혜택의 <strong>복사</strong> 버튼을 누릅니다.",
                "클룩으로 이동해 원하는 투어·입장권·교통패스를 장바구니에 담습니다.",
                "결제 화면의 <strong>프로모 코드 사용</strong>란에 복사한 코드를 붙여넣고 적용합니다.",
                "할인 금액이 정상 차감되었는지 확인 후 결제를 마칩니다.",
            ]),
            ("2. 내 계정에 미리 쿠폰 등록해 두기", [
                "클룩 로그인 후 <strong>[내 계정 &gt; 쿠폰]</strong> 메뉴로 이동합니다.",
                "복사한 프로모션 코드를 입력하고 등록합니다.",
                "결제할 때 쿠폰함에서 등록해 둔 코드를 선택해 적용합니다.",
            ]),
        ],
        "checks": [
            ("USD 결제 전용 카드 쿠폰", "결제수단(카드사) 쿠폰코드는 대부분 USD 결제 시에만 적용되고, '나중에 결제' 예약은 불가합니다."),
            ("계정당 1회·타 결제 쿠폰 중복 불가", "다른 쿠폰코드와 함께 사용할 수 있지만 타 결제 쿠폰과는 중복할 수 없습니다."),
            ("홍콩시간(HKT) 기준 만료", "쿠폰 만료 시각이 HKT 23:59 기준이라 한국 시간으로 다음 날 00:59로 표시될 수 있습니다."),
            ("선착순 예산 소진", "유효기간이 남아 있어도 예산 소진 시 조기 종료되며, 취소·환불 시 쿠폰은 반환되지 않습니다."),
        ],
    },
    "kkday": {
        "steps": [
            ("1. 쿠폰팩에서 쿠폰 다운로드", [
                "KKday <strong>이 달의 쿠폰팩</strong> 페이지에서 원하는 쿠폰을 다운로드합니다.",
                "또는 위 목록의 코드를 복사해 결제 화면 쿠폰 입력란에 넣습니다.",
                "결제 단계에서 다운로드한 쿠폰을 선택해 적용합니다.",
            ]),
            ("2. 카드 혜택은 응모·결제수단에서 적용", [
                "KKday × 롯데카드 1월 행사는 <strong>사전 응모 + 선택동의 4종(마케팅·장기/단기카드대출 등) 유지</strong>가 필수입니다.",
                "대상 카드(LOCA LIKIT 1.5·2.0·일반, 디지로카 Las Vegas·London)로 10만 원 이상 이용 시 9만 원 캐시백(2027-02-26 지급).",
                "리볼빙 유지 시 1만 원 추가(수수료율 연 4.9~19.9% 유의) · 해외 가맹점 캐시백은 2027-01-11~01-31.",
            ]),
        ],
        "checks": [
            ("개별 만료일 미표기", "공식 쿠폰팩 페이지는 조사 환경에서 HTTP 403으로 열리지 않아 12월 쿠폰팩 구성만 확인했습니다. 2027년 1월 쿠폰팩·코드는 앱 &gt; 마이페이지 &gt; 쿠폰에서 확인하세요."),
            ("제3자 1월 코드 미확인", "KSTOUR65(35%·$100↑) · KSNEW50(신규 50%·$30↑) · 26VISA10/26VISA05 · 26NY10(~1/31) · KKGIFT05/03(~1/17) · KKWINTER2K/5K/10K(~2/28) · LINKPR264Q3K/087K/830K(~3/31) · GOFUKUOKA(~2/28)는 제3자 집계 기준으로 공식 쿠폰팩(HTTP 403)에서 확인되지 않아 결제창 재확인이 필요합니다."),
            ("카드 혜택 사전 조건", "캐시백은 최종 결제금액 기준이며 직전 6개월 무실적·응모·선택동의 4종 유지 등 조건이 붙습니다."),
            ("선착순·중복 불가", "대부분의 할인코드는 다른 쿠폰과 중복 적용되지 않습니다."),
        ],
    },
    "agoda": {
        "steps": [
            ("1. '오늘의 특별 혜택' 페이지에서 쿠폰·특가 확인", [
                "아고다 <strong>'오늘의 특별 혜택'</strong>(agoda.com/ko-kr/deals) 페이지를 엽니다.",
                "'할인 쿠폰 적용하기'·'지금 적용하기' 버튼으로 쿠폰·특가 요금을 적용합니다.",
            ]),
            ("2. 1월 프로모션 코드는 제3자 정보 — 결제창에서 재확인", [
                "제3자 집계의 1월 코드(해외 12% LP12AGD2 · 국내 12% LP12KOR1/2 · 전세계 5% DRIVETRAVEL · 유니온페이 UPI25/18/6 · 간편결제 최대 11% 등)는 전용 링크 경유 조건이며 공식 페이지에서 확인되지 않았습니다.",
                "적용 여부와 최종 금액은 결제 화면의 '할인 내역'에서 확인하세요.",
            ]),
        ],
        "checks": [
            ("12월 카드사 제휴 종료", "신한·KB국민·NH농협·현대·하나·우리·롯데·BC카드 10%/7% 즉시 할인은 2026-12-31 예약 마감으로 EXPIRED로 옮겼습니다. 1월 연장 공지는 확인되지 않았습니다."),
            ("현장 결제 제외", "'숙소에서 요금 결제' 객실은 할인 대상에서 제외됩니다."),
            ("세금·봉사료 제외", "할인은 세금·봉사료·추가요금을 뺀 객실 요금에만 적용됩니다."),
            ("중복 불가·소급 불가", "다른 할인·간편결제와 중복 불가이며, 예약 후 소급 적용도 되지 않습니다."),
        ],
    },
    "booking": {
        "steps": [
            ("1. '연말맞이 특가' 페이지에서 숙소 고르기", [
                "부킹닷컴 <strong>'연말맞이 특가'</strong>(dealspage.ko.html) 페이지를 엽니다.",
                "참여 숙소를 고르면 최소 15% 할인이 적용된 요금이 표시됩니다(숙소별 할인율 상이).",
            ]),
            ("2. 예약·숙박 기한 확인", [
                "예약·숙박 모두 <strong>2027-01-07까지</strong>입니다.",
                "요금제별 무료 취소 기한과 세금·기타 비용 포함 최종 금액은 예약 화면에서 확인합니다.",
            ]),
        ],
        "checks": [
            ("카드 제휴 종료", "KB국민 Visa 개인 신용카드 월렛포인트 10% 페이백은 2026-12-31 예약 마감으로 EXPIRED로 옮겼습니다. 2027년 1월 신규 카드 제휴는 공식 확인되지 않았습니다."),
            ("최소 15% 할인", "할인율은 상품에 따라 더 높을 수 있으며, 세금 및 기타 비용을 제외한 요금에만 적용됩니다."),
            ("특가 페이지 상태", "부킹닷컴 특가 페이지가 자동 요청에서 HTTP 202·본문 0을 반환해 2027-01-01 03시 실시간 최저가 변동은 미확인입니다."),
            ("공식 확인 1건", "2027-01-02 기준 공식 확인된 부킹닷컴 혜택은 자체 연말맞이 특가(최소 15%, ~2027-01-07) 1건입니다."),
        ],
    },
}

FAQS = {
    "trip": [
        ("KB국민카드 코드는 KBTPH8인가요, KBTPH6인가요? NH농협 코드는 왜 내려갔나요?", "2027-01-02 KB국민카드 공식 이벤트 페이지에는 국내외 호텔 6% <strong>KBTPH8</strong>, 항공 3% KBTP3, 액티비티 4% KBTP4로 표기되어 있습니다(2027-01-01~12-31 · USD 결제 · ID당 최대 10회 · KB 공식 페이지는 앱 예약 제외 안내). 일부 제3자 사이트의 KBTPH6 표기와 다르니 공식 코드 KBTPH8을 쓰세요. NH농협카드 NHTRIP6/3/4는 NH농협 공식 페이지가 '지난 이벤트'(2026.01.01~12.31)로 바뀌어 2027년 1월 연장 공지가 없습니다. 신한카드는 공식 페이지 기준 예약 ~2027-01-31(호텔 7%·항공 10%·액티비티 3%)입니다."),
        ("트립닷컴 할인코드는 어디에 입력하나요?", "항공권·렌터카·투어 코드는 결제 화면 하단의 <strong>'할인코드'</strong>란에 복사한 코드를 붙여넣습니다. 호텔 쿠폰은 앱에서 '쿠폰 받기'를 누르면 계정의 할인코드 탭에 들어오고, 결제 시 선택해 적용합니다."),
        ("코드를 입력했는데 적용되지 않아요.", "① 결제 통화가 코드 조건(USD/KRW)과 맞는지, ② 카드사 전용 페이지를 경유했는지, ③ 앱 전용 쿠폰인지, ④ 최소 결제 금액·제외 상품에 해당하지 않는지 확인하세요. 예산이 소진된 코드는 조기 종료될 수 있습니다."),
        ("카드사 할인코드와 다른 쿠폰을 함께 쓸 수 있나요?", "대부분 쿠폰 1개 주문당 1개만 사용할 수 있고, 트립코인·다른 할인코드와 중복되지 않습니다."),
        ("할인받은 예약을 취소하면 할인도 돌아오나요?", "취소 시 할인액은 환불되지 않고, 코드는 계정으로 재발행됩니다. 예약을 변경하면 코드는 무효가 됩니다."),
        ("12월 20일 이후 끝난 쿠폰은 무엇인가요?", "국내 여행 특가 라이브 쿠폰(국내선 항공 50%, 국내 호텔 10% 등)은 2026-12-20 23:59에 종료됐고, 클룩 USS 1+1·30%는 12-22 00:59(KST)에 만료됐습니다. 클룩 여행보험 PROTECT2026은 12/22 쿠폰센터에서 내려갔고, 12/23에는 클룩 KLIA5YEAREND·KR20OFFEUROPCAR가 쿠폰센터에서 내려갔고(KR20OFFEUROPCAR는 새 코드 KR30OFFEUROPCAR로 교체), 같은 날 23:59에 알리익스프레스 12월 브랜드 특가전 코드(APETW21·QLEUU33·WOZJN82·KIPP·GONA)가 종료됐습니다. 12/26에는 클룩 NEWAID15OFFTNA가 쿠폰센터 12개 탭에서 내려갔고(종료·조기 소진 추정), 트립닷컴 「매주 금요일 티켓 1+1」 12/25 회차도 종료됐습니다(1+1 상품은 매주 금요일 판매). 마카오 쿠폰도 12-26 23:59로 종료됐습니다. 12-27 23:59에는 대한항공 라이브·대한항공 국제선 빅세일·서울 호텔 특가·위클리 숙소 대전 서울·매주 금요일 티켓 1+1 주간·슈퍼 멤버스데이가 모두 종료됐습니다(슈퍼 멤버스데이 12/26·12/27 회차는 공식 페이지 탭에 게시되지 않은 채 종료). 12/28 03시에는 클룩 KRYEAREND50이 쿠폰센터 12개 탭에서 내려갔고(조기 소진·종료 추정), 12/28 23:59에는 트립닷컴 「제주항공 원데이」(월요일 회차 · 다음 1/4)와 알리익스프레스 「12월 알급날」·「알리's Pick」이 종료되었습니다. 12/29 03시에는 클룩 SNOWMIRACLE이 쿠폰센터에서 내려갔고(상위 노출 교체·조기 소진 미확인), 12/29 23:59에는 트립닷컴 「진에어 원데이」(화요일 회차 · 다음 2027-01-05)와 「GO 차이나」 화요일 회차(다음 12/31 목 11시)가 종료되었습니다. 12/30 23:59에는 트리니티항공 원데이(수요일 회차 · 다음 2027-01-06)와 Go 재팬 수요일 회차가 종료됐습니다. 12/31 23:59에는 트립 일반 할인코드(TRIPFLIGHT26KR·호텔/투어/공항픽업)·트립타임·시크릿 쿠폰·KB국민 Visa·NH농협(NHTRIP6/3/4)·마스터카드 코드·BC카드 호텔 7%·겨울 인기 온수 풀빌라·발리 인도네시아 캠페인과 이스타항공 원데이(목요일 회차 · 다음 2027-01-07) · GO 차이나 목 회차(다음 1/5 화·1/7 목 11시)가 종료되어 EXPIRED로 옮겼습니다. 2027-01-01(금) 오늘은 「매주 금요일 티켓 1+1」 신년 회차가 메인으로, 1+1 상품 판매가 오늘 00:00 시작됐고 낮 12시에는 지정 테마파크 한정 90% 할인이 열립니다(2026-12-31~2027-01-03). 트리니티항공 얼리버드 라이브 쿠폰 5종·국제선 인기 노선 빅세일·전라·충청 위클리 숙박 대전·조선호텔 브랜드위크·매주 금요일 티켓 1+1 신년 회차는 2027-01-03까지이며, TRIPCAR8(렌터카 8%)은 2027-06-30까지로 연장됐습니다."),
        ("표에 없는 외부 블로그의 코드는 쓸 수 있나요?", "공식 페이지에서 원문을 확인하지 못한 코드(예: TRIPH5, LPF3)는 이 페이지에 유효 코드로 싣지 않고 아래 '지난 혜택'에만 기록했습니다. 공식 페이지에서 확인되지 않은 코드는 적용을 보장할 수 없습니다."),
    ],
    "klook": [
        ("클룩 할인코드는 어디에 등록하고 사용하나요?", "결제 화면의 <strong>프로모 코드 사용</strong>란에 붙여넣거나, <strong>[내 계정 &gt; 쿠폰]</strong>에 미리 등록해 결제 시 쿠폰함에서 선택합니다."),
        ("카드사 쿠폰 코드가 적용되지 않아요.", "대부분 <strong>USD 결제 전용</strong>이고 '나중에 결제' 예약은 불가합니다. 해당 카드 소지자 본인만 쓸 수 있고 계정당 1회입니다."),
        ("쿠폰 코드를 여러 개 중복 적용할 수 있나요?", "다른 쿠폰코드와 함께 사용할 수 있지만, 타 결제 쿠폰과는 중복할 수 없습니다. 취득한 쿠폰은 계정당 1회 사용이 일반적입니다."),
        ("만료 시각이 한국 시간과 다른 것 같아요.", "클룩 쿠폰은 홍콩시간(HKT) 23:59 기준이 많아 한국 시간(KST)으로 다음 날 00:59로 표시될 수 있습니다."),
        ("발리·태국 전용 할인코드는 없나요?", "2027-01-02 기준 클룩 쿠폰센터 공개 탭(일본·대한민국·베트남·대만·싱가포르·말레이시아·중국·홍콩/마카오)에 인도네시아·태국 탭이 없습니다. 전용 코드를 확인할 수 없어 유효 코드로 싣지 않았고, 대신 공통 코드·카드 쿠폰을 안내합니다. 발리 아융강 래프팅 ₩32,000 특가는 카운트다운 종료 시점(약 2027-01-01 01:0x KST)이 지나 [미확인]으로 전환했고, 대안으로 Pelago 우붓 픽업 포함 KRW 38,100~ 상품을 메모해 두었습니다."),
        ("결제를 취소하면 쿠폰이 돌아오나요?", "취소·환불 시 쿠폰은 반환되지 않습니다."),
    ],
    "kkday": [
        ("KKday 쿠폰팩은 어떻게 받나요?", "KKday <strong>이 달의 쿠폰팩</strong> 페이지에서 쿠폰을 다운로드한 뒤 결제 단계에서 선택합니다. 코드 문자열이 있는 쿠폰은 결제 화면에 직접 입력할 수 있습니다."),
        ("쿠폰의 정확한 만료일은 언제인가요?", "12월 쿠폰팩은 공식 페이지에 개별 만료일 없이 '12월 내내'로만 안내됐고 2026-12-31 23:59로 종료됐습니다(EXPIRED 이동). 2027년 1월 쿠폰팩은 KKday 공식 페이지가 조사 환경에서 HTTP 403으로 열리지 않아 확인 전입니다 — 정확한 만료는 KKday 앱 &gt; 마이페이지 &gt; 쿠폰에서 확인하세요."),
        ("신규 회원 쿠폰은 아무나 쓸 수 있나요?", "12월 신규 회원 쿠폰(WELCOMEAPP04·WELCOMEAPP05)은 2026-12-31 23:59로 종료돼 EXPIRED로 옮겼습니다. 2027년 1월 신규 회원 쿠폰은 공식 쿠폰팩 접속 불가(HTTP 403)로 아직 확인되지 않았습니다."),
        ("롯데카드 9만 원 캐시백은 어떻게 받나요?", "KKday × 롯데카드 1월 행사(2027-01-01~01-31)입니다. 대상 카드(LOCA LIKIT 1.5·2.0·일반, 디지로카 Las Vegas·London)로 10만 원 이상 이용 시 9만 원 캐시백 — 직전 6개월 무실적·사전 응모·선택동의 4종 유지가 필수이고 2027-02-26 지급됩니다. 리볼빙 유지 시 1만 원 추가(수수료율 연 4.9~19.9%), 해외 가맹점 캐시백은 1/11~1/31입니다."),
        ("공식 페이지에 없는 코드를 봤어요.", "공식 쿠폰팩·공식 블로그에서 확인되지 않은 코드(26VISA10, 26MASTER05, APPFIRSTBUY 등)는 유효 코드로 싣지 않고 '지난 혜택' 섹션에만 기록했습니다. 2027년 1~3월 신규 코드로 제3자 집계에 보이는 KKWINTER2K/5K/10K(~2/28)·LINKPR264Q3K/087K/830K(1/1~3/31)·GOFUKUOKA(~2/28)도 공식 쿠폰팩 접속 불가(HTTP 403)로 확정하지 않았습니다 — 결제창 재확인이 필요합니다."),
    ],
    "agoda": [
        ("아고다 할인은 코드 입력 없이 자동 적용되나요?", "아고다는 '오늘의 특별 혜택' 페이지의 버튼·링크형 쿠폰·특가가 중심이고, 일부 캠페인만 프로모션 코드 입력을 지원합니다. 결제 화면의 '할인 내역'에서 프로모션이 반영됐는지 확인하세요."),
        ("카드사 제휴 할인은 없나요?", "12월 진행된 신한·KB국민·NH농협·현대·하나·우리·롯데·BC카드 10%/7% 즉시 할인(예약 2026-10-01~12-31)은 12/31 예약 마감으로 EXPIRED로 옮겼습니다. 2027년 1월 카드 제휴는 공식 확인 전입니다."),
        ("숙소에서 현장 결제해도 되나요?", "'숙소에서 요금 결제' 객실은 카드 제휴 할인 대상에서 제외됩니다(선결제만 가능). 아고다 자체 특가는 요금제별 조건을 확인하세요."),
        ("세금에도 할인이 붙나요?", "아니요. 할인은 세금·봉사료·추가요금을 뺀 객실 요금에만 적용됩니다."),
        ("1월 프로모션 코드(LP12AGD2 등)는 진짜인가요?", "제3자 쿠폰 정리 사이트에 보이는 2027년 1월 코드(해외 12% LP12AGD2·얼리버드 EARLY12AGD2·국내 12% LP12KOR1/2·전세계 5% AGODA5OFF·DRIVETRAVEL·국내 5% LPAGDKR10·간편결제 최대 11%)는 아고다 공식 페이지가 동적 렌더링으로 확인되지 않아 제3자 교차확인 단계입니다. 전용 링크 경유 조건일 수 있어 결제창에서 재확인이 필요합니다."),
        ("카드사 할인은 중복되나요?", "다른 할인(아고다 할인코드·간편결제 등)과 중복되지 않으며 예약 후 소급 적용도 불가합니다."),
    ],
    "booking": [
        ("부킹닷컴은 할인코드가 없나요?", "2027-01-02 기준 공식 확인된 혜택은 부킹닷컴 자체 <strong>연말맞이 특가</strong>(최소 15% 할인, 예약·숙박 2027-01-07까지) 1건입니다. KB국민 Visa 개인 신용카드 월렛포인트 10% 페이백은 2026-12-31 예약 마감으로 EXPIRED로 옮겼고 2027년 1월 신규 카드 제휴는 확인되지 않았습니다."),
        ("KB국민 Visa 카드 페이백은 어떻게 됐나요?", "2026-12-31 예약 마감으로 종료해 EXPIRED로 옮겼습니다. 체크아웃 후 64일 이후 월렛포인트 지급 조건이던 12월 혜택이며, 1월 연장 공지는 확인되지 않았습니다."),
        ("부킹닷컴 앱으로 예약해도 되나요?", "연말맞이 특가는 부킹닷컴 페이지에서 참여 숙소를 예약하면 할인이 적용됩니다. 요금제별 무료 취소 기한과 최종 금액은 예약 화면에서 확인하세요."),
        ("어떤 숙소가 대상인가요?", "'연말맞이 특가' 참여 숙소가 대상이며 할인율은 숙소별로 다릅니다(최소 15%). 세금 및 기타 비용을 제외한 요금 기준입니다."),
        ("다른 카드사 제휴는 없나요?", "Visa 일반 캐시백, 롯데카드·현대카드·신한카드 제휴는 공식 페이지에서 확인할 수 없거나 종료된 구형 정보여서 유효 혜택으로 싣지 않았습니다."),
    ],
}

# 홈 피드용 수기 강조 (featured=True 항목을 featured_rank 순으로 노출)
VERIFY_PRINCIPLES = [
    ("공식 페이지만", "kr.trip.com, klook.com 쿠폰센터, kkday.com 쿠폰팩·공식 블로그, 카드사 공식 이벤트 페이지 등 공개된 공식 화면에서 직접 확인한 내용만 싣습니다."),
    ("만료·미확인은 분리", "만료·소진·공식 확인 불가 코드는 'EXPIRED · 지난 혜택'으로 내리고 복사 버튼을 없앴습니다. 낚시성 코드로 유입을 만들지 않습니다."),
    ("숨은 조건 100% 공개", "결제 통화(KRW/USD), 최소 결제금액, 최대 할인 한도, 제외 상품, 1인 1회 제한까지 카드마다 그대로 표시합니다."),
    ("확인 시각 기록", "모든 코드 카드에 마지막 확인 시각(2027-01-02 KST)을 남깁니다. 선착순·예산 소진 시 조기 종료될 수 있음을 함께 안내합니다."),
]

# =====================================================================
# 6) EXPEDIA / 7) HOTELS.COM / 8) ALIEXPRESS  (조사 시각 2026-12-18 23:57 KST)
# =====================================================================
EXP_HANA = "https://m.hanacard.co.kr/MKEVT1010M.web?EVN_SEQ=7655"
EXP_HANA2 = "https://m.hanacard.co.kr/MKEVT1010M.web?EVN_SEQ=60657"
EXP_VISA = "https://www.visakorea.com/ko_kr/Visa-offers-and-perks/expedia/173476"
EXP_NH = "https://card.nonghyup.com/servlet/IpCc2021R.act?CD_WRS_SQNO=90010476"
EXP_SAMSUNG = "https://www.samsungcard.com/personal/services/common-s/UHPPBE1302M0.jsp"
EXP_HOME = "https://www.expedia.co.kr/"

CURRENT_OTA = "expedia"
add(
    e(id="exp-hana9", ota="expedia", group="card", title="하나카드 익스피디아 9% 즉시할인", code="HANA9",
      company="하나카드", cat="hotel", benefit="9% 즉시할인", pct=9, currency="ANY",
      expiry="2026-12-31", expiry_text="예약 2026-01-01~12-31 · 숙박 ~2027-03-31",
      url=EXP_HANA, source_url=EXP_HANA2, calc=True, featured=True, featured_rank=7,
      conditions=["하나카드 전용 예약페이지 경유", "하나카드 국내외겸용 개인 신용/체크(하나BC 포함 · 토스 제휴·토스뱅크 체크 제외)",
                  "온라인 선결제 호텔 단독 상품만(현장 결제 불가)", "1건당 1코드(다객실 시 1개 객실만)",
                  "세금·봉사료·수수료 제외 객실요금 기준", "익스피디아 지정 제외 호텔 사용 불가", "타 할인·프로모션 중복 불가"]),
    e(id="exp-visayro", ota="expedia", group="card", title="Visa 한국 발급 신용카드 익스피디아 8% 즉시할인", code="VISAYRO",
      company="Visa", cat="hotel", benefit="8% 즉시할인", pct=8, currency="ANY",
      expiry="2027-12-31", expiry_text="예약 2026-01-01~2027-12-31 · 여행 ~2028-06-30",
      url=EXP_VISA, calc=True,
      note="Visa Korea 라이브 페이지(~2027-12-31 / 여행 ~2028-06-30)와 2026 프리미엄 서비스 가이드 PDF(~2026-12-31 / ~2027-06-30)의 기간이 서로 다릅니다. 결제 전 Visa 프로모션 사이트에서 확인하세요.",
      conditions=["www.expedia.com.kr/visa (Visa 프로모션 사이트) 경유 온라인 예약", "한국에서 발급된 Visa Credit Card 결제",
                  "선결제 단독 호텔 예약(항공+호텔 등 결합·콜센터 예약 불가)", "최저가보장 참여 호텔 · 1~28박",
                  "쿠폰 1인 1회 · 세금·수수료 전 가격 기준", "제외 호텔 목록 별도(expedia.co.kr)"]),
    e(id="exp-nh09", ota="expedia", group="card", title="NH농협 zgm.일본여행중 카드 — 익스피디아 9% 즉시할인", code="NH09",
      company="NH농협카드", cat="hotel", benefit="객실요금 9% 즉시할인 · 전월실적·한도 없음", pct=9, currency="ANY",
      expiry=None, expiry_text="카드 상품 서비스(별도 종료일 미표시)",
      url=EXP_NH, calc=True,
      conditions=["zgm.일본여행중 카드 보유자 한정",
                  "NH농협카드 앱·모바일웹·PC 로그인 → 마이 → 보유카드관리 → zgm.일본여행중카드 → 익스피디아 9% 할인 전용페이지 경유",
                  "카드정보 먼저 입력 후 쿠폰코드 NH09 입력", "객실요금만 할인(일부 호텔·항공·렌터카·패키지·세금·수수료 제외)",
                  "전월실적·한도 없음 · 타 프로모션 중복 불가"]),
    e(id="exp-samsung7", ota="expedia", group="card", kind="coupon", title="삼성카드 여행 — 익스피디아 7% 할인쿠폰 (코드명 공식 미표시)",
      company="삼성카드", cat="hotel", benefit="7% 할인쿠폰", pct=7, currency="ANY",
      expiry=None, expiry_text="공식 페이지 기간 표기 없음",
      url=EXP_SAMSUNG, calc=True,
      note="공식 페이지에 코드명이 표시되지 않습니다(제3자 표기 SSTRAVEL07 — 확인 불가). 삼성카드 여행 페이지에서 쿠폰을 받아 적용하세요.",
      conditions=["삼성카드 여행 내 익스피디아 경유", "호텔 단독 상품 + 삼성카드 결제 + 선불 완료 예약만",
                  "예약 취소 시 쿠폰 재사용 불가", "간편결제(삼성페이·카카오페이·PayPal·PAYCO 등) 제외",
                  "법인·체크·선불·충전·기프트카드 제외", "아고다·호텔스닷컴 등과 포인트·바우처 중복 불가"]),
)
add_expired(
    dict(code="SHINHAN9", title="신한카드 익스피디아 9% (제3자 정리)", benefit="9% 할인", status="공식 확인 불가 — 카드사 공식 페이지에서 2026년 이벤트 미확인", url="https://www.shinhancard.com/pconts/html/benefit/event/1230964_2239.html", note="신한카드에는 2024·2025년 통합 이벤트만 있고 2025년 건은 종료 표시"),
    dict(code="KBCARD9", title="KB국민카드 익스피디아 9% (제3자 정리)", benefit="9% 할인", status="공식 확인 불가 — 과거 종료 이벤트만 확인", url="https://card.kbcard.com/BON/DVIEW/HBBMCXCRVNEC0001?eventNum=281963&mainCC=a", note="KB국민카드 공식 페이지에는 2022·2024년 익스피디아 9% 이벤트만 확인됨(종료)"),
    dict(code="HYUNDAI9", title="현대카드 익스피디아 9% (제3자 정리)", benefit="9% 할인", status="공식 확인 불가", url=EXP_HOME, note="현대카드 공식 이벤트 목록에서 미확인"),
    dict(code="LOCA7", title="롯데카드 익스피디아 7% (제3자 정리)", benefit="7% 할인", status="공식 확인 불가", url=EXP_HOME, note="2025-10 종료 이벤트만 확인"),
    dict(code="NHCARD8", title="NH농협카드(일반) 익스피디아 8% (제3자 정리)", benefit="8% 할인", status="공식 확인 불가", url=EXP_HOME, note="NH농협카드 이벤트 페이지에서 미확인 — 상품 전용 NH09만 공식 확인"),
    dict(code="MASTERKR8", title="마스터카드(국내 발급) 익스피디아 8% (최대 10만 원)", benefit="8% 할인 · 최대 10만 원", status="공식 확인 불가", url=EXP_HOME, note="제3자 정리 기준"),
    dict(code="AMEXKR8", title="아멕스(국내 발급) 익스피디아 8%", benefit="8% 할인", status="공식 확인 불가", url=EXP_HOME, note="제3자 정리 기준"),
    dict(code="WOORI9", title="우리카드 익스피디아 9% (제3자 정리)", benefit="9% 할인", status="공식 확인 불가", url=EXP_HOME, note="투숙 기간·대상 카드 안내 페이지 없음"),
    dict(code="BCCARD8", title="BC카드 익스피디아 8% (제3자 정리)", benefit="8% 할인", status="공식 확인 불가", url=EXP_HOME, note="제3자 정리 기준"),
    dict(code="EXP7 / EXP5", title="비카드 제휴·인플루언서 코드 — 호텔 7% / 5%", benefit="7% / 5% 할인", status="공식 확인 불가 (제휴 코드)", url=EXP_HOME, note="익스피디아 공식 페이지 미확인 · 출처별 기간 상충"),
    dict(code="TBCARD / KTBEX9", title="카드·통신사 제휴 코드 (제3자 정리)", benefit="9% 등", status="공식 확인 불가", url=EXP_HOME, note="제3자 표기"),
)

# ---------------- HOTELS.COM ----------------
HOTELS_SHINHAN = "https://www.shinhancard.com/pconts/html/benefit/event/2015138_2239.html"
HOTELS_KB15 = "https://card.kbcard.com/BON/DVIEW/HBBMCXCRVNEC0001?eventNum=1002346&mainCC=a"
HOTELS_KBVISA30 = "https://card.kbcard.com/BON/DVIEW/HBBMCXCRVNEC0001?eventNum=1002642&mainCC=a"
HOTELS_KBMC = "https://card.kbcard.com/BON/DVIEW/HBBMCXCRVNEC0001?eventNum=1001757&mainCC=a"
HOTELS_NH = "https://card.nonghyup.com/servlet/IpCb2002R.act?EVT_CRT_SQNO=4120"
HOTELS_HANA = "https://m.hanacard.co.kr/MKEVT1010M.web?EVN_SEQ=7658"
HOTELS_HOME = "https://kr.hotels.com/"

CURRENT_OTA = "hotels"
add(
    e(id="hotels-shinhan10", ota="hotels", group="card", title="신한카드 호텔스닷컴 10% 즉시할인", code="SHINHAN10",
      company="신한카드", cat="hotel", benefit="10% 즉시할인", pct=10, currency="ANY",
      expiry="2027-12-31", expiry_text="예약 2026-12-11~2027-12-31 · 투숙 ~2028-03-31",
      url=HOTELS_SHINHAN, calc=True, featured=True, featured_rank=9,
      conditions=["신한카드 개인 신용·체크(법인·BC·선불·기프트 제외)", "신한카드가 안내한 Hotels.com 링크 경유 예약만",
                  "선결제만(현장 결제·공급업체 청구 불가)", "호텔 단독(항공+호텔·항공+호텔+렌터카 패키지 불가)",
                  "제3자 베드뱅크·VRBO·HomeAway 제외 · 최소 1박", "고객당 5회 · 다중 객실 예약 불가",
                  "앱 사용 불가 · 콜센터 불가", "제외 호텔 목록(kr.hotels.com/lp/b/pm-coupon-hotelexclusion)",
                  "수량 한정·소진 시 조기 종료"]),
    e(id="hotels-15kbcard", ota="hotels", group="card", title="KB국민카드 호텔스닷컴 15% 즉시할인", code="15KBCARD",
      company="KB국민카드", cat="hotel", benefit="15% 즉시할인 · 최대 USD 70", pct=15, cap_usd=70, currency="USD",
      expiry="2026-12-31", expiry_text="예약 2026-10-16~12-31 · 투숙 ~2027-03-31",
      url=HOTELS_KB15, calc=True, featured=True, featured_rank=3,
      conditions=["KB국민 신용/체크 국내외겸용(기업·비씨·선불·마에스트로 제외)", "KB국민카드 '바로가기' 호텔스닷컴 페이지에서 로그인 후 USD 결제",
                  "앱 예약 제외 · Pay Now(지금 결제)만", "ID당 5회 · 최대 할인 한도 USD 70",
                  "세금·환급수수료·수수료 전 가격 기준 · 제외 호텔 있음",
                  "예약 취소 시 코드 재사용 가능(예약 변경 시 불가) · 타 행사 혜택 중복 불가"]),
    e(id="hotels-10kbcard", ota="hotels", group="card", title="KB국민카드 호텔스닷컴 10% 즉시할인", code="10KBCARD",
      company="KB국민카드", cat="hotel", benefit="10% 즉시할인 · 최대 USD 70", pct=10, cap_usd=70, currency="USD",
      expiry="2026-12-31", expiry_text="예약 2026-10-16~12-31 · 투숙 ~2027-03-31",
      url=HOTELS_KB15, calc=True,
      conditions=["KB국민 신용/체크 국내외겸용(기업·비씨·선불·마에스트로 제외)", "KB국민카드 '바로가기' 경유 · 로그인 후 USD 결제",
                  "앱 예약 제외 · Pay Now(지금 결제)만", "ID당 5회 · 최대 할인 한도 USD 70",
                  "제외 호텔 있음 · 예약 취소 시 코드 재사용 가능(변경 시 불가) · 타 행사 혜택 중복 불가"]),
    e(id="hotels-mckr13", ota="hotels", group="card", title="KB국민 × Mastercard World·World Elite — 호텔스닷컴 13% 즉시할인", code="MCKR13",
      company="KB국민카드", cat="hotel", benefit="13% 즉시할인 · 최대 USD 70", pct=13, cap_usd=70, min_usd=220, currency="USD",
      expiry="2027-01-31", expiry_text="예약 2026-08-10~2027-01-31 · 투숙 ~2027-06-30",
      url=HOTELS_KBMC, calc=True, badge="World·World Elite",
      conditions=["KB국민 마스터 개인 신용/체크(기업·비씨·마에스트로 제외)", "World·World Elite 카드 전용",
                  "'바로가기' 경유 로그인 후 USD 결제 · USD 220 이상", "앱 제외 · '지금 결제'만 · 제외 호텔 있음",
                  "예약 취소 시 코드 재사용 가능(변경 시 불가) · 최대 할인 한도 USD 70"]),
    e(id="hotels-mckr8", ota="hotels", group="card", title="KB국민 × Mastercard — 호텔스닷컴 8% 즉시할인", code="MCKR8",
      company="KB국민카드", cat="hotel", benefit="8% 즉시할인 · 최대 USD 70", pct=8, cap_usd=70, min_usd=220, currency="USD",
      expiry="2027-01-31", expiry_text="예약 2026-08-10~2027-01-31 · 투숙 ~2027-06-30",
      url=HOTELS_KBMC, calc=True,
      conditions=["KB국민 마스터 개인 신용/체크(기업·비씨·마에스트로 제외)", "World·World Elite 외 마스터카드",
                  "'바로가기' 경유 로그인 후 USD 결제 · USD 220 이상", "앱 제외 · '지금 결제'만 · 제외 호텔 있음",
                  "예약 취소 시 코드 재사용 가능(변경 시 불가) · 최대 할인 한도 USD 70"]),
    e(id="hotels-nh10", ota="hotels", group="card", title="NH농협카드 호텔스닷컴 최대 10% 즉시할인", code="NH10",
      company="NH농협카드", cat="hotel", benefit="최대 10% 즉시할인 (국내/외 전 지역)", pct=10, currency="ANY",
      expiry="2026-12-31", expiry_text="예약 2026-01-01~12-31 · 투숙 ~2027-03-31",
      url=HOTELS_NH, calc=True,
      conditions=["NH농협 개인카드(비씨·선불·기프트 제외)", "NH농협 전용 페이지 경유(앱 할인 불가)",
                  "카드정보 먼저 입력 후 쿠폰코드 입력", "ID당 최대 5회",
                  "zgm.휴가중카드 20% 즉시할인과 중복 불가 · 일부 호텔 제외 · 예산 소진 시 조기 종료"]),
    e(id="hotels-hanacard", ota="hotels", group="card", title="하나카드 호텔스닷컴 7% 즉시할인", code="HANACARD",
      company="하나카드", cat="hotel", benefit="7% 즉시할인", pct=7, currency="ANY",
      expiry="2026-12-31", expiry_text="예약 2026-01-01~12-31 · 투숙 ~2027-03-31",
      url=HOTELS_HANA, calc=True,
      conditions=["하나카드 국내외겸용 개인 신용/체크(하나BC 포함 · 토스 제휴·토스뱅크 체크 제외)", "하나카드 전용 예약페이지 경유",
                  "온라인 결제만(현장 결제 불가)", "1건당 1코드(다객실 시 1개 객실만)",
                  "세금·봉사료 제외 객실요금 기준 · 제외 호텔 있음 · 타 할인 중복 불가"]),
    e(id="hotels-samsung7", ota="hotels", group="card", kind="coupon", title="삼성카드 여행 — 호텔스닷컴 7% 할인쿠폰 (코드명 공식 미표시)",
      company="삼성카드", cat="hotel", benefit="7% 할인쿠폰", pct=7, currency="ANY",
      expiry=None, expiry_text="공식 페이지 기간 표기 없음",
      url=EXP_SAMSUNG, calc=True,
      note="공식 페이지에 코드명이 표시되지 않습니다(제3자 표기 SSCARD7·SSCARD12 — 확인 불가). 삼성카드 여행 페이지에서 쿠폰을 받아 적용하세요.",
      conditions=["삼성카드 여행 내 호텔스닷컴 경유", "호텔 단독 + 삼성카드 결제 + 선불 완료 예약만",
                  "예약 취소 시 쿠폰 재사용 불가", "간편결제 제외 · 법인·체크·선불·충전·기프트카드 제외",
                  "포인트·바우처 중복 불가"]),
)
add_expired(
    dict(code=None, title="KB국민 Visa × 호텔스닷컴 해외호텔 30% 즉시할인 (제3자 코드명 30KBCARD)", benefit="30% 즉시할인 · 최대 USD 120", status="예약 2026-12-18 23:59 마감 (12/19 기준 종료)", url=HOTELS_KBVISA30, note="KB국민 Visa 개인 신용/체크 · USD 결제 · ID당 5회 · 이용(체크인) ~2027-03-31. 카드사 페이지에 코드명 미표시. 한도 소진 시 상시 혜택(호텔 15%)으로 대체 안내"),
    dict(code="15HYUNDAI / 10HYUNDAI / 8HC", title="현대카드 호텔스닷컴 15% / 10% / 8% (제3자 정리)", benefit="15% / 10% / 8%", status="공식 확인 불가", url=HOTELS_HOME, note="출처마다 기간 상충 · 카드사 공식 페이지에서 미확인"),
    dict(code="LOCA11 / LOCA8", title="롯데카드 호텔스닷컴 11% / 8% (제3자 정리)", benefit="11% / 8%", status="공식 확인 불가", url=HOTELS_HOME, note="롯데카드 공식 이벤트 페이지에서 2026년 12월 이벤트 미확인(2026-09~10 종료 AMEX20만 확인)"),
    dict(code="WOORICARD", title="우리카드 호텔스닷컴 10% (USD 결제 · 제3자 정리)", benefit="10%", status="공식 확인 불가", url=HOTELS_HOME, note="우리카드 공식 페이지 미확인"),
    dict(code="NH20", title="NH농협 zgm.휴가중카드 호텔스닷컴 20% (제3자 정리)", benefit="20%", status="공식 확인 불가", url=HOTELS_NH, note="NH농협 이벤트 4120에는 NH10 10%만 노출 · zgm.휴가중카드 20%와 중복 불가 문구만 확인"),
    dict(code="BC10", title="BC카드 호텔스닷컴 10% (제3자 정리)", benefit="10%", status="공식 확인 불가", url=HOTELS_HOME, note="제3자 정리 기준"),
    dict(code="TBCARD", title="토스뱅크카드 호텔스닷컴 10% (제3자 정리)", benefit="10%", status="공식 확인 불가", url=HOTELS_HOME, note="제3자 정리 기준"),
    dict(code="DT26 / GUAM12 / LP005 / SPECIAL10", title="비카드(제휴·일반) 코드 — 8% / 12% / 5% / 10%", benefit="5~12%", status="공식 확인 불가 (SPECIAL10은 2026-11-30 종료)", url=HOTELS_HOME, note="제휴 코드 · 전용 링크 경유 · 코드별 조건 상이"),
)

# ---------------- ALIEXPRESS ----------------
ALI_MERRY = "https://www.aliexpress.com/ssr/300003507/Wr6KtRB2PR?disableNav=YES&pha_manifest=ssr&_immersiveMode=true&businessCode=guide"
ALI_BRANDDAY = "https://www.aliexpress.com/ssr/300003520/KR-brandday?disableNav=YES&pha_manifest=ssr&_immersiveMode=true&businessCode=guide"
ALI_PICK = "https://www.aliexpress.com/ssr/300003470/ZJXzF3iZ2b?disableNav=YES&pha_manifest=ssr&_immersiveMode=true&businessCode=guide"
ALI_LOTTE = "https://mweb2.lottecard.co.kr/app/LPBNFDA_A100.lc"
ALI_HOME = "https://ko.aliexpress.com/"

CURRENT_OTA = "aliexpress"
add(
    e(id="ali-lottevisa", ota="aliexpress", group="card", kind="auto", title="롯데 Visa 카드 해외직구 USD 30 즉시할인", code=None,
      company="롯데카드", cat="all", benefit="USD 30 즉시할인 · USD 100 이상", fixed_usd=30, min_usd=100, currency="USD",
      expiry="2026-12-31", expiry_text="2026-12-15~12-31 23:59 (D-0 · 카드 승인일 기준)",
      url=ALI_LOTTE, calc=True, featured=True, featured_rank=6,
      note="2027-01-02 롯데카드 이벤트 목록(HTTP 200) 'D-0' 표시 확인 · '연말 쇼핑은 알리익스프레스에서 $30 즉시할인!' 행사(2026.12.15~12.31) · 제3자(promoplz 12/31 03:10) 기준 해외직구 USD 100↑ $30 (12/15~12/31 23:59 선착순) · 알리 공식 행사 페이지는 12/31에도 aliexpress.com/s/error/404(404 오류 페이지)로 이동해 공식 본문 미확인 — 대상 카드 앞 6자리·세부 약관은 제3자 기준이니 결제 전 카드사·행사 페이지에서 확인하세요.",
      conditions=["롯데 개인 신용 Visa 중 대상 카드(카드번호 앞 6자리 401585·467007·488972·489515 — 디지로카 Paris·Las Vegas·Wellness, LOCA 365, LOCA 100 등)",
                  "해외직구 상품 USD 100 이상(결제 후 금액 기준)", "USD 결제 필수(계정 설정 → 통화 → USD)",
                  "해외 배송 상품만(K-VENUE 국내 발송·원화 상품 제외)", "간편결제(카카오페이·네이버페이·토스페이) 제외",
                  "알리 ID당 1회 · 선착순 한도 소진 시 조기 종료"]),
)
add(
    e(id="ali-naverpay", ota="aliexpress", group="promo", kind="auto", title="네이버페이 머니카드 해외직구 USD 15 즉시할인", code=None,
      company="네이버페이", cat="all", benefit="USD 15 즉시할인 · USD 100 이상", fixed_usd=15, min_usd=100, currency="USD",
      expiry="2026-12-31", expiry_text="2026-12-21 00:00~12-31 23:59 (D-0)", url=ALI_HOME, badge="진행 중",
      note="2027-01-02 제3자(promoplz 03:10) 기준 진행 중 — 해외직구 USD 100↑ $15 · 12/31 23:59 선착순 · 알리 공식 행사 페이지(aliexpress.com/ssr/...)는 404 오류 페이지라 공식 본문 미확인 [제3자 기준]",
      conditions=["네이버페이 머니카드", "해외직구 상품 USD 100 이상", "2026-12-21~12-31 · 선착순", "해외 배송 상품 전용", "금액은 제3자 집계 기준 — 알리 공식 페이지 미확인"]),
)
add(
    e(id="ali-newyear-sale", ota="aliexpress", group="promo", kind="coupon", title="「복슬복슬 새해특가 · 1월 초이스데이」 본 판매 진행 중 — 최대 60% 할인 (2027-01-01 00:00~01-07 23:59)", badge="진행 중",
      cat="all", benefit="최대 60% 할인 · 1월 초이스데이 (본 판매 2027-01-01 00:00~01-07 23:59 KST)", currency="KRW",
      expiry="2027-01-07", expiry_text="2027-01-01 00:00~01-07 23:59 (KST)", url=ALI_HOME, calc=False, verify="preview", featured=True, featured_rank=10,
      note="2027-01-02 03시 2일차 확인 — 「복슬복슬 새해특가(1월 초이스데이)」 본 판매 진행 중(최대 60% 할인 · 1/1 00:00~1/7 23:59) · 알리 공식 행사 페이지는 404로 공식 본문 미확인 · 알리 담당자('김알리') 공식 커뮤니티(클리앙 2026-12-29 게시) 안내에서 KBTY 코드 4종·네이버페이 해외직구 7,000원 즉시할인 확인 · 루리웹 핫딜(2027-01-01 00:20 게시)에서 KRNY04 사용 확인(제3자) · 결제창 실사용 최종 적용·선착순 잔여 수량·제외 상품 여부는 주문서에서 직접 확인 필요",
      conditions=["본 판매 2027-01-01 00:00~01-07 23:59 (KST)", "알리 공식 행사 페이지 404 — 공식 커뮤니티·제3자 기준 정보", "코드·결제 할인 모두 선착순·일부 상품 제외 — 결제창에서 최종 확인"]),
    e(id="ali-newyear-naverpay7k", ota="aliexpress", group="promo", kind="auto", title="네이버페이 해외직구 10만 원 이상 결제 시 7,000원 즉시할인 (1/1~1/7)", code=None,
      company="네이버페이", cat="all", benefit="7,000원 즉시할인 · 코드 할인 후 최종 결제금액 10만 원 이상", fixed_krw=7000, min_krw=100000, currency="KRW",
      expiry="2027-01-07", expiry_text="2027-01-01 00:00~01-07 23:59 (KST) · 선착순·예산 소진 시 조기 종료", url=ALI_HOME, calc=False, verify="preview",
      note="2027-01-02 03시 2일차 확인(변동 없음) — 알리 담당자 공식 커뮤니티(클리앙 2026-12-29) 안내에서 '네이버페이 해외직구 7,000원 즉시할인' 확인 · 해외직구 상품 전용 · 1/1 00:00~1/7 23:59 · 선착순·예산 소진 시 조기 종료 · 코드 적용 후 최종 결제금액이 10만 원 이상이어야 겹치기 적용(예: 102,900원에 KRNY09 적용 → 91,400원이면 미충족 · 최소 111,500원 이상 담아야 안전)",
      conditions=["네이버페이 결제 · 해외직구 상품 전용", "코드 할인 후 최종 결제금액 100,000원 이상", "2027-01-01~01-07 · 선착순·예산 소진 시 조기 종료", "금액·조건은 알리 공식 행사 페이지 404로 공식 커뮤니티 안내·제3자 기준 — 결제창 재확인 필요"]),
)

# 2027-01-01 「복슬복슬 새해특가」 할인코드 — KBTY(알리 담당자 공식 커뮤니티 안내) vs KRNY(제3자 표기)
KBTY_CONDS = ["USD 결제 (계정 설정 → 통화 → USD)", "주문당 코드 1개 · 일부 상품 제외 · 선착순", "알리 담당자 공식 커뮤니티 안내(클리앙 2026-12-29) 기준 — 알리 공식 행사 페이지 404 · 결제창 재확인 필요"]
add(
    e(id="ali-kbty04", ota="aliexpress", group="code", title="복슬복슬 새해특가 KBTY04 — USD 34 이상 4달러 할인 (공식 커뮤니티 안내)", code="KBTY04", badge="공식 커뮤니티",
      cat="all", benefit="USD 4 할인 · USD 34 이상", fixed_usd=4, min_usd=34, currency="USD",
      expiry="2027-01-07", expiry_text="2027-01-01 00:00~01-07 23:59 (KST)", url=ALI_HOME, calc=False, verify="preview",
      note="2027-01-02 03시 알리 담당자('김알리') 공식 커뮤니티(클리앙 2026-12-29 게시) 안내 확인 — KBTY 4종(USD 기준 $34↑ -$4 / $78↑ -$9 / $150↑ -$16 / $375↑ -$40) · 알리 공식 행사 페이지는 404로 공식 본문 미확인 · 결제창 실사용 최종 적용·선착순 잔여 수량 확인 필요 · 제3자 표기의 GONS04/09/16/40도 같은 금액대",
      conditions=KBTY_CONDS),
    e(id="ali-kbty09", ota="aliexpress", group="code", title="복슬복슬 새해특가 KBTY09 — USD 78 이상 9달러 할인 (공식 커뮤니티 안내)", code="KBTY09", badge="공식 커뮤니티",
      cat="all", benefit="USD 9 할인 · USD 78 이상", fixed_usd=9, min_usd=78, currency="USD",
      expiry="2027-01-07", expiry_text="2027-01-01 00:00~01-07 23:59 (KST)", url=ALI_HOME, calc=False, verify="preview",
      note="2027-01-02 03시 알리 담당자('김알리') 공식 커뮤니티(클리앙 2026-12-29 게시) 안내 확인 — KBTY 4종(USD 기준 $34↑ -$4 / $78↑ -$9 / $150↑ -$16 / $375↑ -$40) · 알리 공식 행사 페이지는 404로 공식 본문 미확인 · 결제창 재확인 필요",
      conditions=KBTY_CONDS),
    e(id="ali-kbty16", ota="aliexpress", group="code", title="복슬복슬 새해특가 KBTY16 — USD 150 이상 16달러 할인 (공식 커뮤니티 안내)", code="KBTY16", badge="공식 커뮤니티",
      cat="all", benefit="USD 16 할인 · USD 150 이상", fixed_usd=16, min_usd=150, currency="USD",
      expiry="2027-01-07", expiry_text="2027-01-01 00:00~01-07 23:59 (KST)", url=ALI_HOME, calc=False, verify="preview",
      note="2027-01-02 03시 알리 담당자('김알리') 공식 커뮤니티(클리앙 2026-12-29 게시) 안내 확인 — KBTY 4종(USD 기준 $34↑ -$4 / $78↑ -$9 / $150↑ -$16 / $375↑ -$40) · 알리 공식 행사 페이지는 404로 공식 본문 미확인 · 결제창 재확인 필요",
      conditions=KBTY_CONDS),
    e(id="ali-kbty40", ota="aliexpress", group="code", title="복슬복슬 새해특가 KBTY40 — USD 375 이상 40달러 할인 (공식 커뮤니티 안내)", code="KBTY40", badge="공식 커뮤니티",
      cat="all", benefit="USD 40 할인 · USD 375 이상", fixed_usd=40, min_usd=375, currency="USD",
      expiry="2027-01-07", expiry_text="2027-01-01 00:00~01-07 23:59 (KST)", url=ALI_HOME, calc=False, verify="preview",
      note="2027-01-02 03시 알리 담당자('김알리') 공식 커뮤니티(클리앙 2026-12-29 게시) 안내 확인 — KBTY 4종(USD 기준 $34↑ -$4 / $78↑ -$9 / $150↑ -$16 / $375↑ -$40) · 알리 공식 행사 페이지는 404로 공식 본문 미확인 · 결제창 재확인 필요",
      conditions=KBTY_CONDS),
)
KRNY_CONDS = ["KRW 결제 · 주문당 코드 1개 · 일부 상품 제외 · 선착순", "제3자 쿠폰 정리 사이트 집계 — 공식 커뮤니티·공식 행사 페이지 미확인 · 결제창 재확인 필요"]
add(
    e(id="ali-krny04", ota="aliexpress", group="code", title="복슬복슬 새해특가 KRNY04 — 5만 원 이상 6,000원 할인 (제3자 표기)", code="KRNY04", badge="제3자 표기",
      cat="all", benefit="6,000원 할인 · 50,000원 이상", fixed_krw=6000, min_krw=50000, currency="KRW",
      expiry="2027-01-07", expiry_text="2027-01-01 00:00~01-07 23:59 (KST)", url=ALI_HOME, calc=False, verify="preview",
      note="2027-01-02 02:50 비공식 실시간 집계(promoplz) 사용 가능 표기 · 2027-01-01 루리웹 핫딜(00:20 게시)에서도 사용 확인 · 알리 공식 행사 페이지 404로 공식 본문 미확인 · 결제창 재확인 필요",
      conditions=KRNY_CONDS),
    e(id="ali-krny09", ota="aliexpress", group="code", title="복슬복슬 새해특가 KRNY09 — 10만 원 이상 11,500원 할인 (제3자 표기)", code="KRNY09", badge="제3자 표기",
      cat="all", benefit="11,500원 할인 · 100,000원 이상", fixed_krw=11500, min_krw=100000, currency="KRW",
      expiry="2027-01-07", expiry_text="2027-01-01 00:00~01-07 23:59 (KST)", url=ALI_HOME, calc=False, verify="preview",
      note="2027-01-02 02:50 비공식 실시간 집계(promoplz) 재발급(재오픈) 표기 — 비공식 사이트 간 상태 차이 있음(alicouponfind 1/1 23:21은 5종 모두 사용 가능 표기) · 코드 적용 후 최종 결제금액이 10만 원 이상이어야 네이버페이 7,000원 즉시할인 겹치기 적용(102,900원에 KRNY09 적용 → 91,400원이면 미충족 · 최소 111,500원 이상) · 알리 공식 행사 페이지 404 · 결제창 재확인 필요",
      conditions=KRNY_CONDS + ["네이버페이 7,000원 겹치기: 코드 할인 후 최종 결제금액 10만 원 이상"]),
    e(id="ali-krny16", ota="aliexpress", group="code", title="복슬복슬 새해특가 KRNY16 — 20만 원 이상 21,000원 할인 (제3자 표기)", code="KRNY16", badge="제3자 표기",
      cat="all", benefit="21,000원 할인 · 200,000원 이상", fixed_krw=21000, min_krw=200000, currency="KRW",
      expiry="2027-01-07", expiry_text="2027-01-01 00:00~01-07 23:59 (KST)", url=ALI_HOME, calc=False, verify="preview",
      note="2027-01-02 02:50 비공식 실시간 집계(promoplz) 재발급(재오픈) 표기 — 비공식 사이트 간 상태 차이 있음 · 알리 공식 행사 페이지 404로 공식 본문 미확인 · 결제창 재확인 필요",
      conditions=KRNY_CONDS),

)
add_expired(
    dict(code="KRNY23", title="복슬복슬 새해특가 KRNY23 — 30만 원 이상 31,000원 할인 (소진 · 대체 코드 없음)", benefit="31,000원 할인 · 300,000원 이상", status="소진 — 2027-01-01 20:07 (비공식 실시간 집계 promoplz · 대체 코드 없음)", url=ALI_HOME, note="2027-01-02 02:50 promoplz 집계에서 소진 확인(대체 코드 없음) · alicouponfind(1/1 23:21)에는 사용 가능으로 남아 비공식 사이트 간 상태 차이 · 알리 공식 행사 페이지 404 · 결제창 재확인 필요"),
    dict(code="KRNY40", title="복슬복슬 새해특가 KRNY40 — 50만 원 이상 53,000원 할인 (소진 · 대체 코드 GONS40)", benefit="53,000원 할인 · 500,000원 이상", status="소진 — 2027-01-01 20:07 (비공식 실시간 집계 · 대체 코드 GONS40)", url=ALI_HOME, note="2027-01-02 02:50 promoplz 집계에서 소진 확인 → 대체 코드 GONS40(50만 원↑ 53,000원 · 제3자 표기) 안내 · 공식 화면 미확인 · 결제창 재확인 필요"),
    dict(code=None, title="12월 알급날(Pay Day) — 앱 스페셜 쿠폰 4종 (12/28 23:59 종료)", benefit="앱 스페셜 쿠폰 4종(제3자 KRW 표기): 2.5만↑ 2,700원 · 5만↑ 5,300원 · 10만↑ 10,500원 · 20만↑ 21,000원", status="12/28 23:59 종료 (제3자 집계 기준)", url=ALI_HOME, note="2026-12-29 03:18 promoplz '12월 29일 기준 · 지금 진행 중인 코드 없음' — 12/28 03:10 표에 있던 쿠폰 4종(2.5만↑ ₩2,700·5만↑ ₩5,300·10만↑ ₩10,500·20만↑ ₩21,000) 표기 사라짐 · 알리쿠폰코리아 일정상 알글날 12/24~12/28 23:59(제3자) · 알리 공식 행사 페이지는 12/29에도 aliexpress.com/s/error/404(404 오류 페이지) · 입력형 할인코드 문자열 없음(앱 쿠폰 받기형) · 남은 것은 결제 혜택 3종(롯데 Visa USD 30 · 네이버페이 머니카드 USD 15 · 토스페이 Brand+) ~12/31 23:59"),
    dict(code=None, title="알리's Pick — 남성 패션 3개 이상 구매 시 20% 추가 할인 (12/28 23:59 종료)", benefit="3개 이상 구매 시 20% 추가 할인 + 매일 16:00 $1 타임딜", status="12/28 23:59 종료 (제3자 기준)", url=ALI_PICK, note="2026-12-29 알리쿠폰코리아 12월 일정(12/24 작성) 종료일 경과 — 알리's Pick 12/21~12/28 23:59 · 알리 공식 행사 페이지 404 이동(미확인)"),
    dict(code="KLBP03", title="메리 윈터 — USD 3 할인코드 (USD 29 이상)", benefit="USD 3 할인 · USD 29 이상", status="12/18 23:59 마감 (메리 윈터 종료)", url=ALI_MERRY, note="알리 공식 계정 안내 글(12/11) 확인 — 뽐뿌/클리앙 전용 표기 · [세일] 태그 상품 전용 · 계정당 1회"),
    dict(code="KLBP04", title="메리 윈터 — USD 4 할인코드 (USD 38 이상)", benefit="USD 4 할인 · USD 38 이상", status="12/18 23:59 마감 (메리 윈터 종료)", url=ALI_MERRY, note="알리 공식 계정 안내 글(12/11) 확인 — 뽐뿌/클리앙 전용 표기"),
    dict(code="KLBP07", title="메리 윈터 — USD 7 할인코드 (USD 66 이상)", benefit="USD 7 할인 · USD 66 이상", status="12/18 23:59 마감 (메리 윈터 종료)", url=ALI_MERRY, note="알리 공식 계정 안내 글(12/11) 확인 — 뽐뿌/클리앙 전용 표기"),
    dict(code="KLBP11", title="메리 윈터 — USD 11 할인코드 (USD 104 이상)", benefit="USD 11 할인 · USD 104 이상", status="12/18 23:59 마감 (메리 윈터 종료)", url=ALI_MERRY, note="알리 공식 계정 안내 글(12/11) 확인 — 뽐뿌/클리앙 전용 표기"),
    dict(code="OQNDS99", title="메리 윈터 원화 코드 — 40,000원 이상 4,100원 할인", benefit="4,100원 할인 · 40,000원 이상", status="12/18 23:59 마감 (메리 윈터 종료)", url=ALI_MERRY, note="공식 공지문에 개별 코드명 미표기(제3자·결제창 정리 기준) — 공식 보도자료의 '최대 1만 5,000원 프로모션 코드' 금액대와 일치"),
    dict(code="NEKQE38", title="메리 윈터 원화 코드 — 50,000원 이상 5,300원 할인", benefit="5,300원 할인 · 50,000원 이상", status="12/18 23:59 마감 (메리 윈터 종료)", url=ALI_MERRY, note="공식 공지문에 개별 코드명 미표기(제3자·결제창 정리 기준)"),
    dict(code="APETW21", title="메리 윈터 원화 코드 — 80,000원 이상 8,500원 할인", benefit="8,500원 할인 · 80,000원 이상", status="12/18 23:59 마감 (메리 윈터 종료)", url=ALI_MERRY, note="공식 공지문에 개별 코드명 미표기 · 같은 코드가 12월 브랜드 특가전 공식 달러 코드(USD 7, USD 66 이상)로도 쓰였고 12/23 23:59 종료"),
    dict(code="QLEUU33", title="메리 윈터 원화 코드 — 110,000원 이상 11,000원 할인", benefit="11,000원 할인 · 110,000원 이상", status="12/18 23:59 마감 (메리 윈터 종료)", url=ALI_MERRY, note="공식 공지문에 개별 코드명 미표기 · 같은 코드가 12월 브랜드 특가전 공식 달러 코드(USD 9, USD 83 이상)로도 쓰였고 12/23 23:59 종료"),
    dict(code="WOZJN82", title="메리 윈터 원화 코드 — 140,000원 이상 15,000원 할인", benefit="15,000원 할인 · 140,000원 이상", status="12/18 23:59 마감 (메리 윈터 종료)", url=ALI_MERRY, note="공식 공지문에 개별 코드명 미표기 · 같은 코드가 12월 브랜드 특가전 공식 달러 코드(USD 11, USD 104 이상)로도 쓰였고 12/23 23:59 종료"),
    dict(code=None, title="메리 윈터 세일 — 전 카테고리 최대 60% 할인", benefit="최대 60% 할인", status="종료 (2026-12-15~12-18 23:59)", url=ALI_MERRY, note="아웃도어 스포츠 베스트셀러 특가 등"),
    dict(code="LIWK03 / LIWK08 / LIWK13 / LIWK19 / LIWK26 / LIWK45", title="블랙프라이데이 할인코드 — $3~$45", benefit="USD 3~45 할인", status="종료 (2026-12-03 23:59)", url=ALI_HOME, note="USD 21/58/98/149/222/375 이상"),
    dict(code="KLPB04 / KLPB10 / KLPB16 / KLPB41", title="연말 감사대전 할인코드 — $4~$41", benefit="USD 4~41 할인", status="종료 (2026-12-13 23:59)", url=ALI_HOME, note="USD 34/84/149/374 이상"),
    dict(code="KB Visa $22 · 우리 Visa $20 · 롯데 Visa $30 · 유니온페이 $16 · 마스터 $15 등", title="광군제·블랙프라이데이 카드 즉시할인", benefit="USD 15~30 즉시할인", status="종료 (2026-12-03)", url=ALI_HOME, note="신한·하나·KB국민 유니온페이 USD 16 이벤트도 12-03 종료 확인"),
    dict(code="12월 초이스데이 전용 코드", title="초이스데이 초이스 전용 코드 (₩100,000↑ ₩15,000 등)", benefit="15,000원 할인 등", status="종료 (12-03 기록) · 다음 초이스데이는 2027년 1월 초 예상(공식 발표 전)", url=ALI_HOME, note="기준일 현재 유효한 초이스데이 프로모션 확인되지 않음"),
    dict(code="LICE04 / 07 / 13 / 27", title="브랜드 특가전 제3자 표기 제휴 쿠폰", benefit="USD 4~27 할인", status="공식 확인 불가", url=ALI_BRANDDAY, note="제3자(플렉스코드·세일박사 등) 기준 · 브랜드 특가전 자체는 12/23 23:59 종료"),
    dict(code="KIPP04", title="12월 브랜드 특가전 — USD 4 할인코드 (제휴)", benefit="USD 4 할인 · USD 34 이상", status="12/23 23:59 마감 (12월 브랜드 특가전 종료)", url=ALI_BRANDDAY, note="알리 공식 계정 안내 글(12/18) 기간 + 12/24 공개 집계 교차 확인 — 뽐뿌/클리앙 전용 표기"),
    dict(code="KIPP07", title="12월 브랜드 특가전 — USD 7 할인코드 (제휴)", benefit="USD 7 할인 · USD 68 이상", status="12/23 23:59 마감 (12월 브랜드 특가전 종료)", url=ALI_BRANDDAY, note="알리 공식 계정 안내 글(12/18) 기간 + 12/24 공개 집계 교차 확인 — 뽐뿌/클리앙 전용 표기"),
    dict(code="KIPP13", title="12월 브랜드 특가전 — USD 13 할인코드 (제휴)", benefit="USD 13 할인 · USD 123 이상", status="12/23 23:59 마감 (12월 브랜드 특가전 종료)", url=ALI_BRANDDAY, note="알리 공식 계정 안내 글(12/18) 기간 + 12/24 공개 집계 교차 확인 — 뽐뿌/클리앙 전용 표기"),
    dict(code="KIPP27", title="12월 브랜드 특가전 — USD 27 할인코드 (제휴)", benefit="USD 27 할인 · USD 255 이상", status="12/23 23:59 마감 (12월 브랜드 특가전 종료)", url=ALI_BRANDDAY, note="알리 공식 계정 안내 글(12/18) 기간 + 12/24 공개 집계 교차 확인 — 뽐뿌/클리앙 전용 표기"),
    dict(code="APETW21", title="12월 브랜드 특가전 — USD 7 할인코드 (공식 달러 코드)", benefit="USD 7 할인 · USD 66 이상", status="12/23 23:59 마감 (12월 브랜드 특가전 종료)", url=ALI_BRANDDAY, note="2026-12-23 조사에서 공식 달러 코드로 확인 · 12/24 공개 집계 종료 확인"),
    dict(code="QLEUU33", title="12월 브랜드 특가전 — USD 9 할인코드 (공식 달러 코드)", benefit="USD 9 할인 · USD 83 이상", status="12/23 23:59 마감 (12월 브랜드 특가전 종료)", url=ALI_BRANDDAY, note="2026-12-23 조사에서 공식 달러 코드로 확인 · 12/24 공개 집계 종료 확인"),
    dict(code="WOZJN82", title="12월 브랜드 특가전 — USD 11 할인코드 (공식 달러 코드)", benefit="USD 11 할인 · USD 104 이상", status="12/23 23:59 마감 (12월 브랜드 특가전 종료)", url=ALI_BRANDDAY, note="2026-12-23 조사에서 공식 달러 코드로 확인 · 12/24 공개 집계 종료 확인"),
    dict(code="GONA04", title="12월 브랜드 특가전 — USD 4 할인코드 (제휴)", benefit="USD 4 할인 · USD 34 이상", status="12/23 23:59 마감 (12월 브랜드 특가전 종료)", url=ALI_BRANDDAY, note="2026-12-23 조사 확인 · 12/24 공개 집계 종료 확인"),
    dict(code="GONA07", title="12월 브랜드 특가전 — USD 7 할인코드 (제휴)", benefit="USD 7 할인 · USD 68 이상", status="12/23 23:59 마감 (12월 브랜드 특가전 종료)", url=ALI_BRANDDAY, note="2026-12-23 조사 확인 · 12/24 공개 집계 종료 확인"),
    dict(code="GONA13", title="12월 브랜드 특가전 — USD 13 할인코드 (제휴)", benefit="USD 13 할인 · USD 123 이상", status="12/23 23:59 마감 (12월 브랜드 특가전 종료)", url=ALI_BRANDDAY, note="2026-12-23 조사 확인 · 12/24 공개 집계 종료 확인"),
    dict(code="GONA27", title="12월 브랜드 특가전 — USD 27 할인코드 (제휴)", benefit="USD 27 할인 · USD 255 이상", status="12/23 23:59 마감 (12월 브랜드 특가전 종료)", url=ALI_BRANDDAY, note="2026-12-23 조사 확인 · 12/24 공개 집계 종료 확인"),
    dict(code="토스페이 Brand+", title="토스페이 Brand+ 특정 상품 4,500원 / 13,000원 즉시할인", benefit="4,500원 / 13,000원 할인", status="공식 확인 불가 (제3자·결제창 기준) · 12/15~12/31", url=ALI_HOME, note="Brand+ 특정 상품 6만 원 / 16만 원 이상 · 선착순 · 원화 결제"),
    dict(code=None, title="2027년 1월 새해 세일·초이스데이", benefit="—", status="공식 확인 불가 (공식 발표 전 추정)", url=ALI_HOME, note="작년 흐름 기준 · 공식 발표 전"),
)

# =====================================================================
# 카드사별 최고 할인율 비교표 (추가 3개 OTA)
# =====================================================================
COMPARISON["expedia"] = {
    "cols": ["카드 / 브랜드", "할인율", "예약·여행 기간", "확인 수준 · 공식 출처"],
    "rows": [
        ["하나카드 (HANA9)", "9% 즉시할인", "예약 ~2026-12-31 (종료) / 숙박 ~2027-03-31", "공식 확인 — 하나카드 이벤트 7655·60657"],
        ["Visa (VISAYRO)", "8% 즉시할인", "예약 ~2027-12-31 / 여행 ~2028-06-30", "공식 확인 — Visa Korea 공식 혜택 페이지"],
        ["NH농협 zgm.일본여행중 (NH09)", "9% 즉시할인", "카드 상품 서비스", "공식 확인 — NH농협카드 상품 안내"],
        ["삼성카드 (코드 미표시)", "7% 할인쿠폰", "공식 페이지 표기 없음", "공식 확인 — 삼성카드 해외우대혜택"],
        ["신한·KB국민·현대·롯데·NH일반·마스터·아멕스·우리·BC (제3자 코드)", "7~9%", "제3자 정리", "공식 확인 불가 → EXPIRED 목록 참고"],
    ],
}
COMPARISON["hotels"] = {
    "cols": ["카드사", "할인율", "결제 통화·최소 결제", "예약·투숙 기간", "확인 수준"],
    "rows": [
        ["신한카드 (SHINHAN10)", "10%", "통화 조건 없음", "예약 2026-12-11~2027-12-31 / 투숙 ~2028-03-31", "공식 확인 — 신한카드 이벤트 2015138"],
        ["KB국민카드 (15KBCARD / 10KBCARD)", "15% / 10% · 최대 USD 70", "USD 결제 필수", "예약 ~2026-12-31 (종료) / 투숙 ~2027-03-31", "공식 확인 — KB국민카드 1002346"],
        ["KB국민 × Mastercard (MCKR13 / MCKR8)", "13% / 8% · 최대 USD 70", "USD 220 이상 · USD 전용", "예약 ~2027-01-31 / 투숙 ~2027-06-30", "공식 확인 — KB국민카드 1001757"],
        ["NH농협카드 (NH10)", "최대 10%", "통화 조건 없음", "예약 ~2026-12-31 (종료) / 투숙 ~2027-03-31", "공식 확인 — NH농협카드 4120"],
        ["하나카드 (HANACARD)", "7%", "통화 조건 없음", "예약 ~2026-12-31 (종료) / 투숙 ~2027-03-31", "공식 확인 — 하나카드 7658"],
        ["삼성카드 (코드 미표시)", "7% 할인쿠폰", "공식 표기 없음", "공식 페이지 표기 없음", "공식 확인 — 삼성카드 해외우대혜택"],
        ["KB국민 Visa (30%)", "30% · 최대 USD 120", "USD 결제 필수", "예약 ~2026-12-18 (종료)", "12/18 23:59 마감 → EXPIRED"],
    ],
}
COMPARISON["aliexpress"] = {
    "cols": ["결제수단 / 코드", "혜택", "조건·기간", "확인 수준"],
    "rows": [
        ["복슬복슬 새해특가 KBTY04 / 09 / 16 / 40", "USD 4 / 9 / 16 / 40 할인", "USD 34 / 78 / 150 / 375 이상 · 2027-01-01~01-07", "알리 담당자 공식 커뮤니티 안내(클리앙 12/29) — 알리 공식 행사 페이지 404 · 결제창 재확인 필요"],
        ["복슬복슬 새해특가 KRNY04 / 09 / 16 / 23 / 40", "6,000 / 11,500 / 21,000 / 31,000 / 53,000원 할인", "5만 / 10만 / 20만 / 30만 / 50만 원 이상 · 2027-01-01~01-07", "제3자 표기 — 결제창 재확인 필요"],
        ["네이버페이 해외직구 7,000원 즉시할인", "7,000원 할인", "코드 할인 후 최종 결제금액 10만 원 이상 · 1/1~1/7 · 선착순", "알리 담당자 공식 커뮤니티 안내(클리앙 12/29)"],
        ["롯데 Visa · 네이버페이 머니카드 · 토스페이 Brand+", "USD 30 / USD 15 / 4,500·13,000원", "2026-12-31 23:59 종료", "12월 혜택 → EXPIRED"],
    ],
}

GUIDES["expedia"] = {
    "steps": [
        ("1. 카드사 공식 이벤트 페이지에서 '바로가기'로 접속", [
            "위 카드의 <strong>사용</strong> 버튼으로 카드사·브랜드사 공식 이벤트 페이지를 엽니다.",
            "이벤트 페이지의 <strong>'바로가기'·전용 링크</strong>를 통해 익스피디아로 이동합니다. (앱·일반 검색·콜센터 예약은 대부분 제외)",
            "호텔 단독 상품의 <strong>'지금 결제(Pay now)'</strong> 객실을 선택합니다.",
        ]),
        ("2. 코드 입력 → 할인 줄 확인 후 결제", [
            "결제 화면의 <strong>'쿠폰, 크레딧 또는 프로모션 코드 사용'</strong>에 복사한 코드를 입력합니다.",
            "적용 후 <strong>할인 줄이 생긴 것</strong>을 확인하고 결제합니다. 결제 후 소급 적용은 불가합니다.",
        ]),
    ],
    "checks": [
        ("선결제 호텔 단독만", "현장 결제·후불 결제, 항공+호텔(에어텔)·렌터카·액티비티·항공권은 제외입니다."),
        ("전용 링크 경유 필수", "카드사 공식 페이지의 '바로가기'를 거치지 않으면 할인 코드 입력창이 없거나 적용되지 않을 수 있습니다."),
        ("예약 1건당 쿠폰 1개", "여러 객실을 한 번에 예약하면 가장 저렴한 객실 1개에만 할인이 붙습니다."),
        ("객실 요금 기준·제외 숙소", "세금·수수료를 뺀 객실 요금에만 할인이 적용되고, 메리어트·힐튼·하얏트·아코르 등 제외 호텔 목록이 있습니다."),
    ],
}
GUIDES["hotels"] = {
    "steps": [
        ("1. 카드사 공식 이벤트 페이지에서 '바로가기'로 접속", [
            "위 카드의 <strong>사용</strong> 버튼으로 카드사 공식 이벤트 페이지를 엽니다.",
            "이벤트 페이지의 <strong>'바로가기'·전용 링크</strong>를 통해 호텔스닷컴으로 이동해 로그인합니다. (NH농협 등은 카드정보를 먼저 입력)",
            "호텔 단독·<strong>'지금 결제(Pay now)'</strong> 객실을 선택합니다.",
        ]),
        ("2. '쿠폰 또는 프로모션 코드 사용'에 코드 입력", [
            "결제 화면의 <strong>'쿠폰 또는 프로모션 코드 사용'</strong>에 복사한 코드를 입력합니다.",
            "할인 반영을 확인한 뒤 결제합니다. 예약 1건당 쿠폰 1개만 적용됩니다.",
        ]),
    ],
    "checks": [
        ("선결제·호텔 단독만", "현장 결제·후불 결제, 항공+호텔 패키지, 제3자 베드뱅크·VRBO·HomeAway는 제외입니다. 최소 1박."),
        ("앱 예약 불가 코드 많음", "신한·KB국민·NH농협 등은 앱 예약이 불가하고 카드사 '바로가기' 경유만 적용됩니다."),
        ("결제 통화 조건", "KB국민·KB Visa·마스터·우리카드는 USD 결제 전용입니다. 신한·하나·NH농협·삼성은 통화 조건 별도 표기 없음."),
        ("리워드 적립 불가 다수", "쿠폰 사용 시 호텔스닷컴 리워드(10박 1박 무료) 적립이 불가한 경우가 있고, 제외 호텔 목록이 있습니다."),
    ],
}
GUIDES["aliexpress"] = {
    "steps": [
        ("1. USD 통화 설정 + 대상 카드 등록", [
            "<strong>계정 → 설정 → 통화 → USD(미국 달러)</strong>로 변경합니다.",
            "<strong>계정 → 결제방식 → 카드 추가</strong>에서 대상 카드를 등록합니다. (간편결제는 카드 즉시할인 제외)",
            "<strong>해외 배송 상품</strong>만 담습니다. (K-VENUE 국내 발송·원화 결제 상품 제외)",
        ]),
        ("2. 할인코드 입력 → 최종 결제 화면에서 두 할인 줄 확인", [
            "결제 화면의 <strong>'프로모션 코드'</strong> 칸에 코드를 입력하고 적용합니다.",
            "카드 즉시할인과 함께 받는 경우 <strong>최종 결제 화면에서 두 할인 줄</strong>을 함께 확인합니다. (코드를 먼저 넣으면 카드 할인 최소금액 USD 100을 못 넘길 수 있음)",
        ]),
    ],
    "checks": [
        ("해외 배송 상품 전용", "K-VENUE(국내 발송·원화 결제) 상품은 카드 즉시할인·USD 코드 대상이 아닙니다."),
        ("USD 통화 + 카드 직접 결제", "카드 즉시할인은 USD 결제에서만 적용되고 카카오페이·네이버페이·토스페이 등 간편결제는 제외됩니다."),
        ("계정당 1회·선착순", "할인코드는 계정당 1회, 카드 즉시할인도 알리 ID당 1회인 경우가 많으며 예산 소진 시 조기 종료됩니다."),
        ("순수 물품 금액 기준·관부가세", "배송비·세금·기프트카드·디지털 콘텐츠를 뺀 물품가격 기준이며, 미국발 $200·그 외 $150 초과 시 관부가세가 부과됩니다."),
    ],
}
FAQS["expedia"] = [
    ("익스피디아 할인코드는 어디에 입력하나요?", "결제 화면의 <strong>'쿠폰, 크레딧 또는 프로모션 코드 사용'</strong>에 코드를 입력하고 적용한 뒤, 할인 줄이 생긴 것을 확인하고 결제합니다. 결제 후 소급 적용은 불가합니다."),
    ("누구나 쓸 수 있는 공식 공개 할인코드가 있나요?", "2027-01-02 기준 익스피디아 한국 사이트에 누구나 쓸 수 있는 공개 할인코드는 확인되지 않았습니다. 공식 확인된 것은 하나카드·Visa·NH농협 zgm.일본여행중 카드·삼성카드 등 <strong>카드·브랜드사 제휴 코드</strong>뿐입니다."),
    ("자주 보이는 SHINHAN9·KBCARD9·HYUNDAI9 코드는 쓸 수 있나요?", "모두 제3자 쿠폰 정리 사이트에만 노출된 코드입니다. 2027-01-02 기준 신한카드·KB국민카드·현대카드 등 카드사 공식 이벤트 페이지에서 2026년 익스피디아 이벤트를 확인하지 못해 유효 코드로 싣지 않고 'EXPIRED · 지난 혜택'에만 기록했습니다."),
    ("결제 통화와 수수료는 어떻게 되나요?", "USD 결제 시 카드 해외이용수수료가 붙을 수 있고, 원화 결제(DCC) 시 추가 수수료가 붙을 수 있습니다. 카드사 앱에서 해외원화결제 차단을 검토하세요."),
    ("할인받은 예약을 취소·변경하면 쿠폰이 돌아오나요?", "예약을 취소·변경하면 사용한 쿠폰은 재사용 불가인 경우가 많습니다. 카드사·이벤트별 약관을 확인하세요."),
]
FAQS["hotels"] = [
    ("호텔스닷컴 할인코드는 어디에 입력하나요?", "결제 화면의 <strong>'쿠폰 또는 프로모션 코드 사용'</strong>에 코드를 입력하고 적용합니다. NH농협 등 카드사에 따라 <strong>카드 정보를 먼저 입력한 뒤 코드 입력</strong>해야 할인이 되는 경우가 있습니다."),
    ("앱에서 예약해도 할인되나요?", "신한·KB국민·NH농협 등 대부분의 코드는 <strong>앱 예약이 불가</strong>하고 카드사 공식 이벤트 페이지의 '바로가기'·전용 링크를 통해서만 적용됩니다."),
    ("결제 통화 조건이 있나요?", "KB Visa·KB국민×마스터·우리카드는 <strong>USD 결제 전용</strong>입니다. 신한카드·삼성카드는 통화 조건이 별도로 표기돼 있지 않습니다. 12/31 마감한 KB국민 15%·10%·NH농협 10%·하나 7% 코드는 EXPIRED로 옮겼습니다."),
    ("KB국민 Visa 30% 코드는 어디로 갔나요?", "예약 기간이 2026-12-18 23:59로 끝나 12/19 기준 <strong>EXPIRED</strong>로 옮겼습니다. KB국민카드 안내상 한도 소진 시 상시 혜택(호텔 15%)으로 대체된다고 되어 있습니다."),
    ("호텔스닷컴 리워드 적립도 되나요?", "쿠폰을 사용하면 호텔스닷컴 리워드(10박 1박 무료) 적립이 불가한 경우가 많습니다. 제외 호텔 목록도 별도로 있으니 결제 전 확인하세요."),
    ("현대·롯데·우리·BC 카드 코드는 왜 없나요?", "카드사 공식 이벤트 페이지에서 2026년 12월 호텔스닷컴 이벤트를 확인하지 못해 유효 코드로 싣지 않고 'EXPIRED · 지난 혜택'에 '공식 확인 불가'로만 기록했습니다."),
]
FAQS["aliexpress"] = [
    ("알리익스프레스 할인코드는 어디에 입력하나요?", "결제 화면의 <strong>'프로모션 코드'</strong> 칸에 입력하고 적용한 뒤 할인 반영을 확인하고 결제합니다. 할인코드는 계정당 1회·선착순이며 일부 상품에는 적용되지 않습니다."),
    ("지금 바로 쓸 수 있는 혜택은 무엇인가요?", "2027-01-01 03시 기준 <strong>「복슬복슬 새해특가(1월 초이스데이)」 본 판매가 열렸습니다</strong>(2027-01-01 00:00~01-07 23:59 · 최대 60% 할인). 할인코드는 <strong>KBTY04/09/16/40</strong>(USD 34↑ $4 / 78↑ $9 / 150↑ $16 / 375↑ $40 — 알리 담당자 '김알리' 공식 커뮤니티(클리앙 2026-12-29) 안내), <strong>KRNY04/09/16/23/40</strong>(원화 5만↑ 6,000 / 10만↑ 11,500 / 20만↑ 21,000 / 30만↑ 31,000 / 50만↑ 53,000 — 제3자 집계·루리웹 1/1 00:20 KRNY04 사용 확인), <strong>GONS04/09/16/40</strong>(제3자 표기, KBTY와 같은 달러 금액대)입니다. 알리 공식 행사 페이지는 404 오류 페이지로 공식 본문은 미확인이며, 결제창 실사용 확인이 필요합니다. <strong>네이버페이 해외직구 7,000원 즉시할인</strong>(1/1~1/7 · 선착순·예산 소진)은 코드 할인 후 최종 결제금액이 10만 원 이상이어야 겹치기 적용됩니다(102,900원에 KRNY09 적용 → 91,400원이면 미충족 · 최소 111,500원 이상 담아야 안전). 12월 결제 혜택 3종(롯데 Visa USD 30 · 네이버페이 머니카드 USD 15 · 토스페이 Brand+ 4,500/13,000원)과 12월 알급날·알리's Pick·브랜드 특가전·메리 윈터 코드는 12/31 23:59로 종료해 EXPIRED로 옮겼습니다."),
    ("달러 코드(KBTY·GONS)가 적용되지 않아요.", "① 계정 설정 → 통화 → <strong>USD</strong>로 바꿨는지, ② 계정 → 결제방식 → 카드 추가에서 <strong>대상 카드</strong>를 등록했는지, ③ 간편결제가 아닌 카드 직접 결제인지, ④ 해외 배송 상품인지 확인하세요."),
    ("할인코드와 네이버페이 7,000원 할인을 함께 받을 수 있나요?", "네이버페이 해외직구 10만 원↑ 7,000원 즉시할인은 <strong>코드 할인 후 최종 결제금액이 10만 원 이상</strong>이어야 겹치기 적용됩니다. 예를 들어 102,900원에 KRNY09(11,500원)를 넣으면 91,400원이 되어 조건 미충족이니, 최소 111,500원 이상 담아야 안전합니다. 결제 화면의 최종 금액으로 확인하세요."),
    ("원화 코드(OQNDS99 등)는 공식 코드인가요?", "공식 보도자료는 '최대 1만 5,000원 프로모션 코드'라는 금액대만 언급했고 개별 코드명은 공식 공지문에 없습니다. 제3자·결제창 정리 기준으로만 확인돼 EXPIRED 목록에 참고로 적었습니다."),
    ("취소 후 다시 결제하면 할인을 다시 받을 수 있나요?", "할인코드는 계정당 1회이고, 취소 후 재결제 시 재적용되지 않는 경우가 많습니다."),
]

# =====================================================================
# 2027-01-01 00:00: 유효기간이 지난 항목을 EXPIRED로 일괄 이동
#   - expiry 2026-12-31 이하 (2026-12-31 23:59 KST 마감)
#   - 클룩 HKT 기준 2027-01-01 00:59:59(KST) 마감 2종
#   - 이스타항공 원데이(12/31 목 회차 종료 · 다음 2027-01-07 목)
# =====================================================================
_EXPIRE_SPECIAL = {
    "klook-tna10": "만료 (2027-01-01 00:59 KST — Klook HKT 마감)",
    "klook-deckorail10": "만료 (2027-01-01 00:59 KST — Klook HKT 마감)",
    "trip-easter-one-day": "12/31 23:59 회차 종료 (다음 회차 2027-01-07 목)",
}
_keep_entries = []
for _it in ENTRIES:
    _exp = _it.get("expiry")
    _is_exp = (_exp is not None and _exp <= "2026-12-31") or _it.get("id") in _EXPIRE_SPECIAL
    if not _is_exp:
        _keep_entries.append(_it)
        continue
    _status = _EXPIRE_SPECIAL.get(_it.get("id")) or "만료 (2026-12-31 23:59 KST)"
    EXPIRED.append(dict(
        ota=_it.get("ota"), code=_it.get("code"), title=_it.get("title"),
        benefit=_it.get("benefit", ""), status=_status, url=_it.get("url", ""),
        note=((_it.get("note") or "") + " · 2027-01-02 기준 유효기간 경과로 EXPIRED 이동").strip(" ·"),
    ))
ENTRIES[:] = _keep_entries
