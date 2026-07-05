# Somnia — commitment ritual & final audit (skill_v4 run)

## Commitment ritual (emitted before any code)

> **Aesthetic direction:** Cyanotype scientific atlas — the page as numbered plates from a 19th-century naturalist's atlas of the sleeping mind (rejected: dreamy purple-gradient dark SaaS, editorial magazine serif, glassmorphic "calm app" pastel)
> **Display font:** Gloock — **Body:** Alegreya, with Spline Sans Mono for captions/labels/data
> **Color spine:** base `#0A2140` Prussian blue + accent `#E9A94F` moon gold (chart-mark step `#C9882F`; every other shade a lightness step of the blue: #2E5A85 → #E4F0F9)
> **Layout primitive:** ruled plate frames with a marginalia column — oversized roman-numeral plate numbers in the margin, figure dominates, captions set *below* figures; frontispiece + title-page two-page spread instead of a hero
> **Why this fits:** self-reflective 20–40s get their dreams treated as specimens worth cataloguing — scientific reverence instead of mystic purple fluff — which makes symbol-tracking, the product's real feature, the visual hero.
> **Research anchors:** Anna Atkins, *Photographs of British Algae* (1843, Met/NYPL) — white "negative" line-art on Prussian blue, one hand-captioned specimen per plate; W.E.B. Du Bois, 1900 Paris Exposition data portraits (Smithsonian/Cooper Hewitt) — flat unbordered bars, value at the bar tip, the bent bar that wraps when it outruns the frame; Material 3 emphasized easing (m3.material.io) — entrances `cubic-bezier(0.05, 0.7, 0.1, 1.0)` at 500–700ms, exits `cubic-bezier(0.3, 0.0, 0.8, 0.15)` at 200ms.

## Final audit (emitted after implementation, verified against computed styles in headless Chrome)

> **AI-tell audit:** `PASS` — tells matched: `none`; bg `#0A2140` ok (computed `rgb(10, 33, 64)`); display `Gloock` ok (loaded + computed on `.tp-name`); primitive `ruled plates with marginalia column, figure-dominant, captions below` ok; kr-wrap `n/a`; anchors implemented `Atkins white-negative plates on Prussian blue (palette, plate frames, Figs. 1–6), Du Bois flat bars + tip values + bent Water bar (Fig. 4), M3 emphasized easing --ease-in/--ease-out driving all transitions`

Verification notes (beyond the three hard checks): chart ramp validated with dataviz `validate_palette.js` (`--ordinal --mode dark --surface #0A2140` → ALL CHECKS PASS; gold mark ≥3:1 on surface, used only as a direct-labeled emphasis mark with sr-only data table); desktop 1440 and mobile 390 rendered and eyeballed — no horizontal overflow (scrollWidth 1440/390), zero console errors; scroll "development" reveal verified end-to-end including page-bottom fallback; `prefers-reduced-motion` path present.
