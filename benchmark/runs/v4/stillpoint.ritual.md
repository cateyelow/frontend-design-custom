# Stillpoint — skill_v4 run · commitment ritual & audit

## Commitment ritual (emitted before any code)

> **Aesthetic direction:** swiss-international transit-timetable (여백의 스파-내추럴이 아니라 출퇴근 동선에 끼워 넣는 '운행표'로서의 요가) (rejected: organic/natural sage 스파 무드, editorial magazine, dark+neon 부티크)
> **Display font:** Archivo (variable, width 125% Expanded, 800–900) — **Body:** IBM Plex Sans KR
> **Color spine:** base `#E3EAE0` (셀라돈 페이퍼) + accent `#C8451E` (신호 퍼시먼) — ink는 같은 녹색 계열 `#17211A`
> **Layout primitive:** 전폭(full-bleed) 눈금 스트립 — 모든 섹션이 왼쪽 세로 플랫폼-레일(번호+회전 라벨)을 공유하는 1px 잉크 괘선 시간표 행, 라운드 0 · 그림자 0
> **Why this fits:** 성수동 25–40 직장인에게 상품은 무드가 아니라 '출근 전 07:00 · 점심 12:10 · 퇴근 후 19:30, 정원 8석'이라는 시각표 그 자체이므로, 페이지 전체를 출발안내판처럼 읽히게 한다.
> **Research anchors:** Müller-Brockmann 《Grid Systems》 — 수학적 모듈러 그리드 + flush-left/ragged-right, 페이지 전체가 공유하는 괘선; Müller-Brockmann SBB 《Fahrgastinformationssystem》(1978) — 출발안내판 셀 구조(고정 시간열 + 코드화된 정보 셀, 단일 그로테스크 패밀리); Vignelli 1972 NYC 지하철 다이어그램 — 약도를 45°/90° 직교 폴리라인 + 역 도트로만, 비정보 디테일 제거; Material M3 모션 — 진입 감속 `cubic-bezier(0, 0, 0.2, 1)`, 기본 300ms, 행 스태거 ~120ms.

Research sources used (searched before ritual):
- [Josef Müller-Brockmann "swiss style" — Graphéine](https://grapheine.com/en/magazine/graphic-designer-muller-brockmann-swiss-style/)
- [Grid systems in graphic design, Müller-Brockmann — Design Reviewed](https://designreviewed.com/artefacts/grid-systems-in-graphic-design-josef-muller-brockmann-niggli-verlag-2015/)
- [Design Manual for the Swiss Federal Railways, Müller-Brockmann — Design Reviewed](https://designreviewed.com/artefacts/design-manual-for-the-swiss-federal-railways-josef-muller-brockmann-2019/)
- [Passenger Information System (SBB) — Lars Müller Publishers](https://www.lars-mueller-publishers.com/fahrgastinformationssystempassenger-information-system)
- [1972 Vignelli Subway Map — NYC Urbanism](https://www.nycurbanism.com/map-store/1972-vignelli-subway-map)
- [Vignelli digital exhibit — New York Transit Museum](https://www.nytransitmuseum.org/vignelli/)
- [Easing and duration — Material Design 3](https://m3.material.io/styles/motion/easing-and-duration/tokens-specs)
- [Duration & easing — Material Design](https://m1.material.io/motion/duration-easing.html)

## Post-implementation self-audit (verified in headless Chrome, computed values)

Measured at 1440px and 390px viewports (`--headless=new`, fonts ready):
- computed body background `rgb(227, 234, 224)` = committed `#E3EAE0`
- `h1.wordmark` computed font-family `Archivo`, font-stretch `125%`, `document.fonts.check('900 64px Archivo')` = true; IBM Plex Sans KR loaded = true
- body `word-break: keep-all`, `overflow-wrap: break-word`; `h2` `text-wrap: balance`
- border-radius > 0 elements: 0 · box-shadows: 0 · backdrop-filters: 0 · gradients: 0
- horizontal page overflow: 0px on desktop AND 390px mobile (timetable scrolls inside its own `overflow-x:auto` container)
- structure: 7 ruled full-bleed strips sharing the left platform-rail (masthead + 01 시간표 + 02 강사 + 03 첫 방문 + 04 오시는 길 + 05 인스타그램 + footer); 5-row × 6-day timetable table
- today-column highlight script verified (2026-07-05 = 일요일 휴무 → correctly no highlight)

> **AI-tell audit:** PASS — tells matched: none; bg `#E3EAE0` ok; display `Archivo (Expanded 125%)` ok; primitive `full-bleed ruled timetable strips with shared left platform-rail` ok; kr-wrap ok; anchors implemented `Müller-Brockmann modular ruled grid (shared 1px rules, flush-left), SBB departure-panel cells (fixed time column + coded intensity/instructor cells), Vignelli 45°/90° diagram map placeholder (station dots, exit square, no topography), M3 motion (cubic-bezier(0,0,.2,1), 300–550ms, 120ms stagger)`
