# datasquare.html — commitment ritual & final audit (skill_v5)

## Commitment ritual (emitted before any code)

> **Aesthetic direction:** 국토측량 지형도 도엽(cartographic survey atlas plate) — 도곽선·경위선 격자·범례·축척바·도엽번호 마지널리아로 조판된 "도시 데이터의 지도첩" (rejected: 대중교통 웨이파인딩 사이니지 — 이전 세대 선점, 관보/원장 ledger — 이전 세대 선점; Isotype 픽토그램 통계 — 직전 산출물 선점)
> **Display font:** Song Myung — **Body:** Gowun Dodum (좌표·수치·코드: Nanum Gothic Coding) (NOT Inter / Geist / Satoshi / Manrope / Plus Jakarta Sans / DM Sans / Outfit / Space Grotesk / Roboto / Arial; NOT a serif-display + geometric-sans pairing of the Fraunces·Instrument Serif·Tiempos · Inter·Geist family — that pairing is now the AI premium-startup default)
> **Color spine:** base `#ECF2EE` (측량 원도 담녹 종이) + accent `#B5402A` (지적 원도 주기(朱記) 적색 — 시가지 플레이트 겸용, <10%) (NOT purple→indigo gradient; NOT pure-black + white + single neon accent; NOT beige/cream + black + warm accent; NOT glassmorphism `backdrop-filter: blur()` over translucent panels)
> **Layout primitive:** 이중 도곽선(neatline) 하나에 전 페이지가 들어가는 단일 도엽 — 모서리 경위도·눈금 마지널리아, 좌상단 표제 카르투슈, 검색=지명색인(gazetteer), 필터=범례 기호칸, 목록=색인표, 순위=축척바 (NOT hero-headline → 3-col features grid → testimonials → CTA-strip; NOT bento grid; NOT centered `max-w-7xl` container with sticky-blur header)
> **Why this fits:** 시민에게는 평생 읽어 온 지형도 문법이고, 기자·시빅 개발자에게는 모든 데이터셋이 도엽부호(격자 좌표)로 인용 가능한 공공 인프라의 색인이 된다 — 스타트업 랜딩이 아니라 측량원도로 보이게 한다.
> **Research anchors:** ① USGS 5색 플레이트 분판 — 분류색을 지물색으로만 사용(등고선 갈색 `#7C5A34`·수계 청색 `#33658C`·문화지물 흑색·시가지 적색 `#B5402A`·식생 녹색 `#40714A`), 지표등고선 1.6px vs 간곡선 0.6px 굵기 위계 ② Imhof 채도 규칙 — 넓은 면은 저채도 담녹 종이·회록 틴트만, 순색은 기호칩·스탬프·초점표시 소면적에만 ③ OS/Axis Maps 수계 표기 — 갱신주기(흐름) 라벨은 blue italic, 문화지물 라벨은 roman ④ SVG `pathLength="1"` + `stroke-dasharray:1; stroke-dashoffset:1→0` 등고선 자가 드로잉 — 1.6s, 패스당 120ms 스태거, `cubic-bezier(.4,0,.2,1)`

Research sources: USGS Topographic Map Symbols (pubs.usgs.gov/gip/TopographicMapSymbols/topomapsymbols.pdf), USGS 250K OnDemand Topo Cartographic Specifications (usgs.gov), ICA — Eduard Imhof 1895–1986 (icaci.org), Tufte on Imhof's Cartographic Relief Presentation (edwardtufte.com), Axis Maps — Labeling and text hierarchy in cartography (axismaps.com/guide/labeling), Ordnance Survey — Text on maps (docs.os.uk), CSS-Tricks — How SVG Line Animation Works (css-tricks.com/svg-line-animation-works).

Regeneration-rule disqualifications honored (earlier datasquare generations): 관보/원장 ledger (before), industrial spec-sheet manifest (after), neo-brutalist civic poster (before_opus), transit wayfinding signage (final10), FT broadsheet gazette (v3), wayfinding × terminal-ledger (v4), Isotype pictorial statistics (stale v5 attempt). Fonts previously consumed (Do Hyeon, Black Han Sans, IBM Plex Sans KR, IBM Plex Mono, Gothic A1, Oswald/Barlow, Hahmlet) all avoided.

## Post-implementation Self-Audit (hard checks measured in shared Chrome over CDP, 1440×900 and 375×800)

> **AI-tell audit:** PASS — tells matched: none; bg `#ECF2EE` ok; display `Song Myung` ok; primitive `단일 도엽(neatline) + 마지널리아 지도첩` ok; kr-wrap ok; display-wrap ok; fold-cta n/a; anchors implemented `USGS 5-plate 분류색+등고선 1.6/0.6px 위계, Imhof 저채도 대면적·순색 소면적, blue-italic 갱신주기 라벨, pathLength=1 등고선 드로잉 1.6s/120ms 스태거`

Browser-measured evidence:
- computed body background `rgb(236, 242, 238)` = committed `#ECF2EE`; body `word-break: keep-all` + `overflow-wrap: break-word`; h1 `text-wrap: balance`.
- computed h1/h2 font-family `"Song Myung", serif`; body `"Gowun Dodum"`; marginalia/numeric `"Nanum Gothic Coding"` — all three confirmed loaded via `document.fonts`.
- no heading fragments mid-word at 1440 (scrollWidth check on all h1–h3: none); no horizontal overflow at 1440 (1425px) or 375 (360px after grid `min-width:0` + scalebar clamp fix).
- fold (portal → fold-cta n/a, but measured anyway): gazetteer search input top at y=531 inside 1440×900 first viewport; cartouche + legend + first table rows fill the canvas.
- functional smoke: search "수질" → 1건; nonsense query → empty state shown; reset → 18건; legend filter 교통·물류 → 4건 with aria-pressed; rank list 8 rows, scale-bars grow to data widths; permit form empty submit → 3 field errors, valid submit → key `GAON-XXXX-XXXX-25K` issued with 인가 stamp; console errors: 0 (only favicon 404 from the throwaway localhost server).
- scroll-triggered contour draw + rank bars given a 2.2s load fallback so final state is guaranteed even without scrolling (screenshot robustness); `prefers-reduced-motion` renders final state instantly.
- tell scan: border-radius 0 everywhere, elevation 0 (flat-by-design), no gradients (only repeating-pattern scale bars/hatches), no backdrop-filter, no bento/3-col cards/testimonials, no sticky-blur header, no scale/glow hover (hover = ink inversion + tint), no fadeInUp stagger/count-up/marquee, category color used strictly as data (USGS plate logic).
