# 오늘의 인사이트 | SmartStayLog

시사·경제·생활정보 매거진. Live: https://smartstaylog.github.io

## 구조

- `_data/categories.yml` — 카테고리 4종(이름·slug·설명). 네비게이션과 카테고리 페이지가 이 파일을 읽습니다.
- `_layouts/home.html` — 1+4 히어로, 최신 글, 사이드바
- `_layouts/post.html` — 글 상세(핵심 요약, 목차, 출처, 관련 글)
- `_layouts/category.html` — 카테고리 목록
- `assets/css/style.css` — 전체 스타일(딥 네이비 #0F2C3F + 민트 #2DD4BF)
- `assets/js/search.js` + `search.json` — 제목·본문·카테고리 클라이언트 검색
- `assets/images/thumbs/*.png` — 글 썸네일(1600×900). 생성 스크립트는 `_tools/make_thumbs.py`(Pillow + Noto Sans CJK KR)

## 새 글 쓰기

`_posts/YYYY-MM-DD-slug.md` 파일을 추가하고 아래 front matter를 채웁니다.

```yaml
---
title: "글 제목"
description: "한두 문장 요약 (목록·메타에 사용)"
category: "생활정보"        # _data/categories.yml 의 name 과 같아야 함
date: 2026-12-13 09:00:00 +0900
image: /assets/images/thumbs/파일명.png
image_alt: "썸네일 설명"
reading_time: 8
summary:                     # 핵심 요약 박스
  - "요약 1"
  - "요약 2"
sources:                     # 확인한 자료
  - name: "보도자료 제목"
    url: "https://..."
tags: [연말정산, 공제]
---
```

본문 마크다운에서 `.table-wrap` 표, `.callout`, `.checklist`, `.steps`, `.key-facts` 클래스를 쓰면 매거진 스타일에 맞게 표시됩니다.

## 배포

main 브랜치에 push하면 GitHub Pages가 Jekyll로 빌드합니다.
