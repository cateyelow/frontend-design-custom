# CargoFlow — commitment ritual & final audit

## Commitment ritual (emitted before any code)

> **Aesthetic direction:** industrial/utilitarian — container-yard manifest: hard-edged full-bleed panels, stencil markings, color-as-cargo-code (rejected: monospace terminal/dev-tool, swiss-international grid)
> **Display font:** Big Shoulders Stencil — **Body:** Barlow (data tables in IBM Plex Mono)
> **Color spine:** base `#21282e` gunmetal steel + accent `#ff6a13` safety orange (panel blocks in hull-blue `#2b4756` and concrete `#d9dcd6`)
> **Layout primitive:** full-bleed stacked container bands — each section a hard-edged colored panel butted against the next, with rotated stencil edge-markings, corner castings, hazard-stripe dividers; zero border-radius, zero soft shadows
> **Why this fits:** logistics ops managers at exporters live among containers, manifests and stencil plates — the page reads like the yard itself, and its dense mono milestone board mirrors the TMS screens they already trust.

## Post-implementation self-audit (hard checks verified in-browser via Playwright)

- Computed `body` background: `rgb(33, 40, 46)` = committed `#21282e` — check 1 PASS
- `document.fonts.check('800 60px "Big Shoulders Stencil"')` → true; computed h1 font-family resolves to Big Shoulders Stencil — check 2 PASS
- Page structure = header bar → hero split panel → hazard divider → BAND 01 board (hull) → BAND 02 docs (concrete) → BAND 03 quote (orange) → BAND 04 security plates (steel) → footer; full-bleed butted panels with rotated edge-marks, no hero→3-card→testimonial→CTA skeleton — check 3 PASS
- Catalogue scan: 0 border-radius enforced globally; hard-offset blocks instead of soft shadows; no gradients/glassmorphism; single hero CTA + plain mono link; no bento/icon-card grid, no testimonials/pricing/logo strip; flat-invert hovers; no fadeInUp/stagger/count-up motion; copy uses B/L, EDI 315, incoterms, free-time — no "10x faster / trusted by" lines
- Interactions verified live: board tab filters (ALL 9 / AT ORIGIN 2 / D&D RISK 1), rate form files with `CGF-Q-YYYYMMDD-XXXX` ref stamp; 390px viewport has no page-level horizontal overflow (board scrolls internally)

> **AI-tell audit:** PASS — tells matched: none; bg `#21282e` ok; display `Big Shoulders Stencil` ok; primitive `full-bleed stacked container bands` ok
