# datasquare.html — commitment ritual & final audit (skill_v4)

## Commitment ritual (emitted before any code)

> **Aesthetic direction:** municipal wayfinding signage × terminal-ledger density (Vignelli NYCTA sign system meets Bloomberg-grade data tables) (rejected: editorial/civic-gazette magazine, dark cyberpunk terminal console)
> **Display font:** Black Han Sans — **Body:** IBM Plex Sans KR (numerals/code: IBM Plex Mono)
> **Color spine:** base `#E8EDF2` (ice-blue paper) + accent `#D8451A` (civic vermillion, interaction/stamp only, <10% surface); ink `#0F1E30`, data hue `#2563A8`
> **Layout primitive:** full-bleed signage bands butted together and cut by 6px ink rules, each with a vertical sign-code rail (D-01…D-04) on the left — dense ledger tables, zero cards, zero shared centered container, one full-ink band mid-page
> **Why this fits:** a city's open-data portal is public infrastructure — it should read like subway wayfinding to citizens and like a data terminal to journalists and civic developers, not like a startup landing page.
> **Research anchors:** ① Vignelli/Noorda NYCTA Graphics Standards Manual (1970) — modular unit spacing (one 8px module drives every padding/type step) + subway-line colored category discs (8-hue set validated: worst adjacent ΔE 15.4, contrast ≥3:1 on `#E8EDF2`); ② Bloomberg Terminal "color as data" — hue appears only where it encodes value (bars, deltas, discs), never decoration; ③ split-flap departure-board mechanics — `cubic-bezier(.215,.61,.355,1)` + `backface-visibility: hidden` for the results-counter flip and the ranking-bar reveal; ④ dataviz validator PASS — series `#2563A8` / accent `#D8451A` on `#E8EDF2`, ranking-bar `#4A8BD4` on ink `#0F1E30`

Research sources: NYCTA Standards Manual (standardsmanual.com), Helvetica and the NYC Subway (peoplesgdarchive.org), Bloomberg UX — Designing the Terminal for Color Accessibility (bloomberg.com/ux), UI Density (mattstromawn.com), Split-flap display component (hello-mat.com).

## Hard-check evidence (computed in browser, Playwright)

- `getComputedStyle(body).backgroundColor` → `rgb(232, 237, 242)` = committed `#E8EDF2`
- `document.fonts.check('20px "Black Han Sans"')` → `true`; computed h1 font-family → `"Black Han Sans", "IBM Plex Sans KR", sans-serif`
- body `word-break: keep-all` + `overflow-wrap: break-word`; h1 `text-wrap: balance`
- Structure: 4 full-bleed bands with left sign-code rails, 6px ink rules, ink band D-02 — no hero/features/testimonial skeleton
- Behavior smoke: category filter (안전 → 2 rows), keyword filter (CCTV → 1 row, counter flips), API key issued + shown, chart SVG + 7-row table twin rendered, 0 console errors
- dataviz validator: `#2563A8,#D8451A` on `#E8EDF2` ALL PASS · 8 category discs ALL PASS (worst adjacent ΔE 15.4) · `#4A8BD4` on `#0F1E30` ALL PASS

## Final audit emit

> **AI-tell audit:** PASS — tells matched: none; bg `#E8EDF2` ok; display `Black Han Sans` ok; primitive `full-bleed signage bands + left sign-code rail` ok; kr-wrap ok; anchors implemented `Vignelli 8px module + colored line discs, Bloomberg color-as-data (bars/deltas/discs only), split-flap cubic-bezier(.215,.61,.355,1) counter flip + bar/line draws, validated palettes`
