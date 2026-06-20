# 간다GO — 대전 출장마사지·홈타이 안내 사이트

대전광역시 전지역 방문 관리(출장마사지·홈타이) 안내용 정적 사이트입니다.
상호: **간다GO** · 예약전화: **0508-202-4719**

## 구조

- 정적 HTML 사이트 — 어느 호스팅(GitHub Pages, Netlify, 일반 웹서버)에서든 그대로 서빙 가능
- `build.py` + `content/` 패키지에서 페이지를 생성하는 빌드 방식
- 생성물(각 디렉터리의 `index.html`, `sitemap.xml`, `robots.txt`)도 저장소에 포함

```
build.py            # 빌드 스크립트 (레이아웃·글자수 검사·sitemap·내부링크 강화)
content/
  site.py           # 상호·전화·BASE_URL·메뉴 구조
  _common.py        # 구/동/역/생활권 공통 페이지 빌더
  main.py           # 메인 페이지 (+ HealthAndBeautyBusiness/FAQPage JSON-LD)
  areas.py          # 지역 허브 (/daejeon/) — 5개 구 안내
  dong_donggu.py    # 동구 허브 + 대표 동 14
  dong_junggu.py    # 중구 허브 + 대표 동 14
  dong_seogu.py     # 서구 허브 + 대표 동 17
  dong_yuseong.py   # 유성구 허브 + 대표 동 10
  dong_daedeok.py   # 대덕구 허브 + 대표 동 11
  stations.py       # 역세권 허브 + 21개 역 (대전 도시철도 1호선 + 신탄진)
  living.py         # 생활권 허브 + 12개 생활권
  themes.py         # 테마별: 허브 + 14개 테마
  info.py           # 출장마사지 안내·코스·예약·가이드·후기·고객센터·약관
  magazine.py       # 매거진(에디토리얼) 허브 + 아티클
  about.py          # 운영자 소개 (E-E-A-T)
assets/             # CSS(미드나잇 버건디+골드 토큰), 모바일 내비 JS
```

## 빌드

```bash
python3 build.py
```

빌드 시 페이지별 본문 글자수 리포트가 출력되며, 모든 지역 페이지에 "주변 함께 보기"
내부 링크 블록이 자동 주입됩니다.

## SEO 운영 원칙 (빌드에 강제됨)

- 본문 **2,000자 미만 페이지는 자동 `noindex`** 처리되고 sitemap에서 제외
- **메뉴·URL·버튼에 "출장마사지" 키워드를 반복하지 않음** — 키워드는 각 페이지의
  Title·H1·본문 첫 문단·메타 설명에서만 자연스럽게 사용
- 메타 설명(description)은 **80자 이내**
- 지역은 생활권 대표 동 기준 — 숫자 행정동 개별 페이지 없음
- 역은 역 1개당 페이지 1개 — 출구별 페이지·역+테마 조합 페이지 없음 (도어웨이 방지)
- 구/동/역/생활권 네 축으로 내부 링크를 교차 연결하고, 관련 링크 안내 문장에서
  롱테일 키워드를 자연스럽게 사용
- 모든 페이지 본문은 페이지별 고유 작성 (지역명만 바꾼 복붙 없음)

## 디자인

- 디자인 토큰: **미드나잇 버건디 + 골드** 프리미엄 팔레트
- 본문 글꼴 Pretendard, 제목 Noto Serif KR
- 섹션 헤어라인·와인 글로우 등 컴포넌트 오버레이

## 배포 전 해야 할 일

1. `content/site.py`의 `BASE_URL`을 실제 도메인으로 변경
2. `python3 build.py` 재실행 (canonical·sitemap·robots.txt에 반영됨)
3. Google Search Console에 `sitemap.xml` 제출
