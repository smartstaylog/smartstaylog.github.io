# 트래블코드 (TravelCode)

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
