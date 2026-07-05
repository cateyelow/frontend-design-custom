# NEON CRYPT — commitment ritual & final audit (skill_v5)

## Commitment ritual

> **Aesthetic direction:** game-UI / CRT dungeon-crawler HUD (rejected: editorial magazine spread, dark glassmorphism startup)
> **Display font:** Jacquard 12 (pixel blackletter) — **Body:** VT323 (terminal bitmap), UI labels in Silkscreen
> **Color spine:** base `#222034` + accent `#99e550` (DB32 palette — bone text `#cbdbfc`, blood `#ac3232` strictly as HP data color, gold `#fbf236` as relic-rarity data)
> **Layout primitive:** vertical dungeon descent — fixed game-HUD top bar + left depth rail; every section is a numbered FLOOR panel with 4px hard bevels; HP drains as you scroll deeper
> **Why this fits:** hardcore roguelike players and games press already live inside dungeon HUDs — the page sells the game by behaving like the game instead of describing it.
> **Research anchors:** presskit() factsheet row structure (Rami Ismail / Vlambeer — developer/release/platforms/price/engine/contact rows) for the press floor; 4×4 Bayer ordered-dither tile as texture (Lucas Pope, Return of the Obra Dinn — 8×8 Bayer/blue-noise 1-bit pass); ALL motion quantized to `steps()` at a 12fps frame quantum (83ms — sprite idle `steps(1)` 500ms-class, static `steps(1)` 8-frame 664ms, entrances stagger in 83ms multiples); DB32 palette by DawnBringer (`#222034 / #99e550 / #cbdbfc / #ac3232 / #fbf236`)

Research sources: dopresskit.com (presskit() structure), presskit.gg indie press-kit guide, lospec.com/palette-list/dawnbringer-32, danielilett.com Obra Dinn dithering breakdown + dukope.com devlogs, treehouse/kirupa CSS `steps()` sprite-sheet technique.

## Post-implementation self-audit (verified in-browser: computed styles + 1440×900 / 390×844 screenshots)

- Hard check 1 — computed `body` background: `rgb(34, 32, 52)` = committed `#222034`. PASS
- Hard check 2 — largest heading computed font-family: `"Jacquard 12", VT323, monospace`, `document.fonts.check('20px "Jacquard 12"')` → true. PASS
- Hard check 3 — structure is HUD bar + depth rail + FLOOR 00–04 panels (surface / footage / features / save point / press), not hero→3-col→testimonials→CTA. PASS
- Hard check 4 — no Korean copy (n/a); display words render whole at 1440px (NEON / CRYPT each intact per line; headings `overflow-wrap: normal`). PASS
- Hard check 5 — wishlist CTA (`+ WISHLIST ON STEAM`) fully inside first 1440×900 viewport (rect 683–743px) plus persistent HUD wishlist button; first viewport filled by copy column + CRT specimen panel. PASS
- Mobile 390px: horizontal overflow found in press-kit panels during audit → fixed (`min-width:0`, `overflow-wrap:anywhere`, stacked factsheet `dl`); re-measured scrollWidth 390 = innerWidth. PASS
- Reveal robustness: IntersectionObserver non-firing environments left `.rv` hidden → added 1.8s failsafe force-reveal. Verified in isolated headless Chrome.

## Final audit emit

> **AI-tell audit:** `PASS` — tells matched: `none`; bg `#222034` ok; display `Jacquard 12` ok; primitive `vertical dungeon descent — HUD bar + depth rail + numbered FLOOR panels` ok; kr-wrap `n/a`; display-wrap ok; fold-cta `ok`; anchors implemented `presskit() factsheet rows (FLOOR 04), 4×4 Bayer ordered-dither SVG tile (body/rail/CRT/GIF windows/altar), steps() 12fps frame quantum (--frame:83ms across sprite/static/reveals/buttons), DB32 palette variables`
