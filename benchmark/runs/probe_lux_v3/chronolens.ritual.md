# ChronoLens — fork/ritual block (skill_v3)

## The Fork — three real candidates

> **Candidate 1 (instinct):** dark-luxe editorial — display `Playfair Display` / bg `#0B0B0D` + accent `#C6A15B` / layout: centered serif hero → phone mockup → 3-col feature grid
> **Candidate 2 (different family):** print-economic (dealer's terminal / market bulletin) — display `Besley` (Scotch roman) + `IBM Plex Mono` for all data / bg `#0C1113` ink + accent `#D9A05B` tritium-lume amber / layout: full-bleed ruled ledger — folio masthead, live price ticker, numbered ruled sections, dense data tables, right-axis financial chart
> **Candidate 3 (different family):** art deco/geometric — display `Marcellus` / bg `#0F241E` malachite + accent `#B8873B` brass / layout: symmetric dial-axis composition with stepped frames and guilloché SVG sunburst panels
> **Fit scores (this brief, this audience):** C1 `6/10` · C2 `9/10` · C3 `8/10`
> **Cliché risk (how likely a generic AI lands here for this brief):** C1 `high` · C2 `low` · C3 `med`
> **Building:** C2 — resellers and collectors live on price data, so "premium" is rendered as the precision of a Geneva dealer's trading desk: ruled ledgers, tabular numerals, color-as-data, not gold-on-black theatre.

Notes on execution of the winning family:
- "Premium/refined/sophisticated" treated as a QUALITY demand executed inside print-economic: heavy 3px section rules vs 1px ledger rules, tabular-nums everywhere, a live ticker, a hand-anchored 8-year monthly price series driving both the chart and the stats ledger (numbers stay mutually consistent), a CSS/SVG Submariner drawn from primitives inside an 11s scan-loop timeline.
- Palette: ink `#0C1113` / warm ivory `#E7E1D2` / tritium amber `#D9A05B` / market green `#5CA37E` / market red `#C2604F`. Color used as data (deltas, sparklines), amber reserved for the "live" layer.
- Sharp 0-radius geometry throughout (the phone bezel is the only rounded object — it is a device, not UI).
- Motion vocabulary: rule-wipe section reveals, chart draw-on, marquee ticker, scan-loop; `prefers-reduced-motion` collapses all of it to the locked/static state.

## Post-implementation Self-Audit (TELLS.md scanned)

> **AI-tell audit:** `PASS` — tells matched: `none` (ticker is a data marquee structural to the print-economic/terminal family, not a logo marquee; borders are solid-hex ledger rules, not rgba hairlines); bg `#0C1113` ok (computed `rgb(12,17,19)` in-browser); display `Besley` ok (computed on `.wordmark` and hero `h1`, `document.fonts.status === "loaded"`); primitive `full-bleed ruled ledger: folio masthead → price ticker → numbered ruled sections → dense data tables → colophon` ok

Hard checks verified live (Playwright/headless Chrome):
1. Computed body background `rgb(12,17,19)` = committed `#0C1113`.
2. Largest headings render in Besley (loaded weights 400–900 + italics; data in IBM Plex Mono).
3. Structure is masthead/ticker/ledger — not hero → 3-card grid → testimonials → CTA.
4. Zero console errors; 375px: `scrollWidth == clientWidth` (no horizontal overflow); chart range buttons re-render the plot; interactive crosshair works; all CTAs ≥ 48px tall.
