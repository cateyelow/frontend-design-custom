# ChronoLens — commitment ritual & final audit (skill_v5)

## Commitment ritual (emitted before code)

> **Aesthetic direction:** horological instrument — a vintage chronograph dial rendered as interface: sunburst salmon ground, engraved scales and registers, chronograph-pusher controls (rejected: dark trading-terminal data panel, editorial auction-catalogue)
> **Display font:** Jost (Futura-lineage dial lettering, caps) — **Body:** Bitter (slab, spec-sheet manual voice), with IBM Plex Mono strictly for scales/data
> **Color spine:** base `#F2D5BC` (sunburst salmon dial) + accent `#2A4FA8` (blued-steel hands) — validator: PASS (lightness band, chroma, 5:1+ contrast vs surface)
> **Layout primitive:** chronograph dial architecture — fixed minute-track rail with scroll needle down the left edge; sections mounted as engraved registers and tachymeter scale bands on one full-bleed salmon ground
> **Why this fits:** collectors and resellers authenticate watches by reading dial furniture — tachymeter peripheries, registers, blued hands — so the interface speaks the exact visual grammar its audience already trusts.
> **Research anchors:** (1) Patek 5172G salmon dial + blued-steel register hands, tachymeter periphery, twin registers flanking the dial ([Revolution Watch](https://revolutionwatch.com/the-complete-guide-to-patek-philippe-vintage-chronographs/), [Monochrome](https://monochrome-watches.com/patek-philippe-5320g-011-perpetual-calendar-salmon-dial-hands-on-review-price/)) → base `#F2D5BC` + accent `#2A4FA8`, twin gauges at 3 & 9 around the scan demo; (2) deadbeat-seconds tick `steps(60)` over 60s + mechanical-bounce needle easing `cubic-bezier(0.4, 2.08, 0.55, 0.44)` ([CSS-Tricks](https://css-tricks.com/of-course-we-can-make-a-css-only-clock-that-tells-the-current-time/), [cssanimation.rocks](https://cssanimation.rocks/clocks/), [MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/animation-timing-function)); (3) chapter-ring / minute-track anatomy — hash ring, every 5th tick emphasized, scales printed on the periphery ([Barrington](https://barringtonwatchwinders.com/en-us/pages/chapter-ring), [Pragnell](https://www.pragnell.co.uk/guides/watches/watch-anatomy)) → JS tick-ring generator (major-every-5) framing dials, rail, and section bands.

## Verification evidence (isolated headless Chrome, 1440×900 and 390×844)

- computed `body` background: `rgb(242, 213, 188)` = `#F2D5BC` (exact ritual base)
- computed `h1` font-family: `Jost, sans-serif`; `document.fonts.check` true for Jost / Bitter / IBM Plex Mono
- primary CTA (App Store pusher) fully inside first 1440×900 viewport; fold uses full canvas (copy+CTA left, scan cluster right)
- no display-size word fragments at 1440 (per-word width probe on all h1/h2: none exceed container)
- horizontal overflow: 0px at 1440 and 390 (mobile fixed: hid GMT dial, header spec print, reghead spec, chapter ring)
- chart: crosshair+tooltip works (hover → `$15,240 / Q2 2022`), keyboard arrows work (`$11,350`), table-view twin present, single series → no legend, endpoint + ATH direct labels only
- console errors: none
- regeneration/convergence note: other sessions' ChronoLens tabs used "Point at a watch. Read its market." → hero reworded to "Every watch wears its price. Read it live."

## Final audit (emitted after implementation)

> **AI-tell audit:** `PASS` — tells matched: none; bg `#F2D5BC` ok; display `Jost` ok; primitive `minute-track rail + engraved registers/scale bands on full-bleed salmon dial` ok; kr-wrap `n/a`; display-wrap ok; fold-cta `ok`; anchors implemented `#F2D5BC/#2A4FA8 color spine (CSS vars --ground/--steel), steps(60) deadbeat seconds (.gmt .s animation), cubic-bezier(0.4, 2.08, 0.55, 0.44) needle snap (--snap on gauge swings/nav), tick-ring minute tracks w/ every-5th-major (tickRing() on rail, bezel, gauges, caseback)`
