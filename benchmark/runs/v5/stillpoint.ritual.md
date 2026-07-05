# Stillpoint — v5 commitment ritual & audit

## Commitment ritual (emitted before any code)

> **Aesthetic direction:** claymorphism / soft-tactile — 요가 소품(폼블록·볼스터·매트)의 말랑한 물성을 그대로 UI 재질로 쓰는 압출-점토 오브젝트 (rejected: swiss transit-timetable(이전 세대 수렴 계열), hand-drawn zine, organic spa minimal)
> **Display font:** Jua — **Body:** Gothic A1
> **Color spine:** base `#E7E2F4` (dusk lavender) + accent `#F08A4B` (apricot) — ink `#2B2440`은 같은 H258 보라 계열의 심색, 모든 면 색을 이 한 hue의 명도/채도 변주로만 파생
> **Layout primitive:** 한 장의 더스크 캔버스 위에 압출-점토 오브젝트를 비대칭으로 쌓기 — 시간표는 폼블록 단(段), 강사는 좌우 엇갈린 쿠션 행, 첫 방문 가격은 눌린 점토 티켓
> **Why this fits:** 퇴근 후 저녁 하늘색(라벤더+살구빛) 위에서, 스프레드시트에 지친 성수동 25–40 직장인에게 8인 정원 수업의 촉감(블록·매트의 말랑함)을 손으로 만지듯 전달한다.
> **Research anchors:** ① Claymorphism 레시피 (Michał Malewicz / hype4.academy, Albert Walicki): 카드 radius 24–32px·버튼 16–20px·칩 12px, 이중 inset 그림자(상단 밝은 inset y 4–8px blur 16–32px + 하단 어두운 inset) + 브랜드-틴트 외부 그림자 blur 8–24px ② Apple Watch Breathe (watchOS): 분당 4–10회 호흡 가이드, 들숨에 커지고 날숨에 줄어드는 스케일 → 12s 사이클(4s 들숨·4s 멈춤·4s 날숨), scale 1→1.28, easeInOutSine `cubic-bezier(.37,0,.63,1)` ③ Material Design 3 모션 토큰 (m3.material.io): emphasized-decelerate `cubic-bezier(.05,.7,.1,1)` 엔트런스 480–560ms·100ms 스태거, standard `cubic-bezier(.2,0,0,1)` 호버 240ms

Research sources: setproduct.com claymorphism guide · albertwalicki.com "How To Create Claymorphism Using CSS" · hype4.academy claymorphism articles · support.apple.com (Watch Breathe) · m3.material.io easing & duration tokens

Regeneration note: 이전 세대 stillpoint 산출물(v4 swiss transit-timetable, before risograph poster, final10 flat color-blocking, probe_lux 계열 industrial/plumb-line — 공통적으로 sage/pine+persimmon 팔레트, IBM Plex Sans KR/Gowun 계열)을 확인하고 해당 계열·팔레트·서체를 전부 기각, 소프트/촉각 계열로 이동함.

## Verification evidence (headless Chrome, computed values)

- computed `body` background: `rgb(231, 226, 244)` = `#E7E2F4` (committed base, exact)
- computed h1 font-family: `Jua, sans-serif`; `document.fonts.check('20px Jua')` → true
- computed `body` word-break: `keep-all`, overflow-wrap: `break-word`; h1 `text-wrap: balance`, `overflow-wrap: normal`
- display-word fragmentation scan (Range.getClientRects over all h1/h2/h3/.price-big/.logo words): **0 fragmented words** at 1440px and at 390px
- primary CTA `.btn-main` rect at 1440×900: top 514 / bottom 585 → inside first viewport; right half of fold filled by breathing clay orb (screenshot check)
- no horizontal overflow: scrollWidth 1425 @1440, 375 @390; schedule table scrolls inside its clay panel at 390px
- today-column JS applied (6 nodes), reduced-motion fallback renders complete static layout

## Final audit emit

> **AI-tell audit:** PASS — tells matched: none; bg `#E7E2F4` ok; display `Jua` ok; primitive `압출-점토 오브젝트 비대칭 스택(폼블록 시간표·엇갈린 쿠션 강사·눌린 티켓)` ok; kr-wrap ok; display-wrap ok; fold-cta ok; anchors implemented `clay 이중 inset+틴트 그림자/12·20·32px 라디이, Breathe 12s 4·4·4 scale 1→1.28 cubic-bezier(.37,0,.63,1), M3 emphasized-decelerate .05,.7,.1,1 엔트런스 560ms·100ms 스태거 + standard .2,0,0,1 호버 240ms`
