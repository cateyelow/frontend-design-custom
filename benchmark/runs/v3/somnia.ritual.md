# Somnia — fork/ritual block (skill_v3)

> **Candidate 1 (instinct):** dreamy-cosmic dark — display `Playfair Display` / bg `#0F0C29` + accent `#A78BFA` / layout `starfield hero → 3-col feature cards → glass CTA strip`
> **Candidate 2 (different family):** print-scientific / observatory night-ledger — display `Young Serif` / bg `#0D1624` + accent `#E2A356` / layout `left hour-rail ledger; every section is a timestamped log entry; dense symbol register + 91-night dot matrix`
> **Candidate 3 (different family):** playful/toy-like dawn-pastel — display `Baloo 2` / bg `#E8EBFA` + accent `#FF9D76` / layout `overlapping cloud blobs, oversized pill chips, sticker-style symbols`
> **Fit scores (this brief, this audience):** C1 `5/10` · C2 `9/10` · C3 `6/10`
> **Cliché risk (how likely a generic AI lands here for this brief):** C1 `high` · C2 `low` · C3 `med`
> **Building:** `C2 — observatory night-ledger` — the product's spine is *recurring symbols tracked over time*, and a scientific ledger/logbook renders data-as-evidence for self-reflective 20-40s far better than cosmic-purple mood wallpaper.

## Committed signatures

- Fonts: Young Serif (display) · Alegreya (body, humanist serif) · IBM Plex Mono (timestamps/data)
- Palette: ink `#0D1624` page · chalk `#E9E2D0` text · multi-hue **data** palette (amber `#E2A356` teeth / teal `#6FC4B4` water / blue `#7FA6D6` door / lilac `#A79ADF` flying / rose `#D98A80` house) · one full-bleed paper band `#ECE4CF` with wax seal `#993A24` (asymmetric color blocking)
- Layout primitive: left hour-rail ledger — masthead → NIGHT № 214 opens (23:41) → ENTRY I ritual (22:58 / 07:06 / 07:09) → ENTRY II pattern register (table + 91-night dot matrix, row-hover lights matching nights) → ENTRY III sealed paper certificate → ENTRY IV download → colophon footer
- Geometry: 0px radius, solid hex rules, zero elevation; faint ledger ruling + grain
- Motion: blinking log cursor, rail-aligned left-slide reveals, staggered matrix cell pop; `prefers-reduced-motion` honored

## Post-implementation self-audit (vs TELLS.md)

> **AI-tell audit:** `PASS` — tells matched: `none` (mono caps labels exist but as in-row ledger index cells with dot leaders, tracking ≤0.14em — not the floating-eyebrow stamp; reveals are one horizontal vocabulary, no fadeInUp/stagger-everything); bg `#0D1624` ok (computed `rgb(13,22,36)`); display `Young Serif` ok (computed on `h1`); primitive `timestamped hour-rail ledger entries, not hero→cards→testimonials→CTA` ok

Verified in Chrome (Playwright): 1440×960 and 375×720, no horizontal overflow (fixed a `1fr`→`minmax(0,1fr)` min-content overflow in the paper/dl grids at ≤860px), no console/page errors, 91 matrix cells rendered, QR + waveform generated.
