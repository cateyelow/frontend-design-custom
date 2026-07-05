# Somnia — commitment ritual & final audit (skill_v5)

## Commitment ritual (emitted before code)

> **Aesthetic direction:** klecksography dream-archive — hand-drawn/ink family: bilateral Rorschach specimen blots, numbered plates, flat Push-Pin-style ink fills on pale lilac blotting paper (rejected: dark "cosmic night-sky app" default, editorial cream magazine)
> **Display font:** Young Serif — **Body:** Karla (Caveat strictly as handwriting-annotation accents)
> **Color spine:** base `#ECE8F3` + accent `#C63F35` (Rorschach red); ink is violet-tinted `#211B2E`; chart series `#5645A9` / `#8368D6` / `#C63F35` validated on the paper surface (dataviz six-checks: all pass, worst adjacent CVD ΔE 14.9)
> **Layout primitive:** one continuous center fold-line axis down the whole page, with numbered specimen plates (Plate I–IV) stitched alternately across it
> **Why this fits:** dream interpretation is literally the inkblot's home turf — self-reflective 20–40s read the folded-blot archive as playful *and* credible, with zero midnight-purple-gradient cliché
> **Research anchors:** (1) Rorschach plates — near-perfect bilateral symmetry, numbered plates, 5 black + 2 black-and-red ink scheme (RCA print archive / Wikipedia) → mirrored SVG blot halves via `scale(-1,1)`, Plate I–IV numerals, strictly two-ink (ink + red) illustration; (2) Push Pin Studios — flat color fills + decorative rules/cartouches from old type catalogs → double-rule ink borders on specimen cards, zero-elevation flat geometry; (3) Apple Watch Breathe (CSS-Tricks) + calm-app motion guidance → hero blot breathing loop scale 0.95↔1.03 @ 8s `cubic-bezier(.37,0,.63,1)`, UI transitions 300–450ms gentle ease-in-out

*(Revision during build: an initially researched fourth anchor — the 18×24 cm ≈ 3:4 card aspect — was dropped from the commitment rather than left declared-but-unimplemented; specimen cards flow with content instead.)*

## Post-implementation self-audit (verified in headless Chromium, 1440×900)

- Computed `body` background: `rgb(236,232,243)` = committed `#ECE8F3` — ok
- Largest heading computed font: `"Young Serif", serif`, `document.fonts.check` true — ok
- Structure: fold-line axis + Plate I (nightly record entries stitched across the fold) → Plate II (symbol index chart) → Plate III (sealed-records deed) → Plate IV (download) — committed primitive, not hero→cards→testimonials→CTA — ok
- No Korean copy (n/a); zero display words fragmented mid-word at 1440px (Range-rect scan: `[]`)
- Conversion: hero "Start tonight's record · free" CTA at y 812–867 inside 1440×900; masthead Download also above the fold; first viewport fully composed — ok
- Chart (dataviz skill): palette validator all-pass; series distinguished by color + dash pattern; legend + two-line direct end labels; crosshair + shared tooltip verified live ("Jul 2025 · water 5 · teeth 1 · flying 2"); table view via `<details>`; single axis; recessive grid
- Robustness: content visible without JS / in full-page captures (hidden state gated behind `html.js` + post-load reveal sweep); `prefers-reduced-motion` honored; no console errors; no horizontal overflow at 1440 or 390

> **AI-tell audit:** `PASS` — tells matched: none; bg `#ECE8F3` ok; display `Young Serif` ok; primitive `center fold-line axis with numbered specimen plates` ok; kr-wrap `n/a`; display-wrap ok; fold-cta `ok`; anchors implemented `mirrored-blot bilateral symmetry + Plate I–IV two-ink scheme; Push Pin double-rule flat specimen borders; Breathe-loop 8s cubic-bezier(.37,0,.63,1) + 300–450ms calm easing`
