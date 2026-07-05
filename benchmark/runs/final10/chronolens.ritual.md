# ChronoLens — final10 run

## Commitment ritual (emitted before any code)

> **Aesthetic direction:** cyanotype drafting-sheet / patent-drawing blueprint — the whole page is one continuous engineer's drawing sheet with numbered figures (rejected: Bloomberg-terminal market desk, Art Deco horological salon — both already burned on earlier ChronoLens runs, as was dark instrument-panel horology; all prior runs also leaned dark-base + brass, so brass is banned here too)
> **Display font:** Big Shoulders Display (Big Shoulders Stencil Display reserved for stamp marks) — **Body:** Spline Sans Mono (NOT Inter / Geist / Satoshi / Manrope / Plus Jakarta Sans / DM Sans / Outfit / Space Grotesk / Roboto / Arial; NOT a serif-display + geometric-sans pairing of the Fraunces·Instrument Serif·Tiempos · Inter·Geist family)
> **Color spine:** base `#10365C` (Prussian cyanotype blue) + accent `#FF6B3D` (red-lead marking pencil); ink `#D8E7F5`, up-channel `#6FE3B2` used strictly as data (NOT purple→indigo gradient; NOT pure-black + white + single neon accent; NOT beige/cream + black + warm accent; NOT glassmorphism `backdrop-filter: blur()` over translucent panels)
> **Layout primitive:** numbered FIG. plates ruled onto a single full-bleed drafting sheet — leader-line callouts, dimension lines, a revision table in the header and a title block at the foot (NOT hero-headline → 3-col features grid → testimonials → CTA-strip; NOT bento grid; NOT centered `max-w-7xl` container with sticky-blur header)
> **Why this fits:** watch collectors and resellers authenticate pieces against reference drawings and spec sheets, so camera identification is rendered literally as a patent-drawing callout and live market prices as plotted measurements on the same sheet.

## Post-implementation self-audit (final emit)

> **AI-tell audit:** PASS — tells matched: none; bg `#10365C` ok; display `Big Shoulders Display` ok; primitive `numbered FIG. plates on a single ruled drafting sheet — leader-line callouts, dimension lines, revision table, title block` ok

Measured in headless Chrome (playwright-core, not eyeballed): computed `body` background-color `rgb(16, 54, 92)` = committed `#10365C`; largest heading (92px "ANY WRISTWATCH…") computes to `"Big Shoulders Display"` with `document.fonts.check()` true for both committed families; DOM structure = masthead → GA plate → FIG.1 scan → FIG.2 plot → FIG.3 index → FIG.4 issue/title-block (no hero → 3-card → testimonials → CTA skeleton); 0 elements with border-radius on components, 0 box-shadows, 0 backdrop-filters; no horizontal overflow at 1440 or 390; 0 console/page errors. Full-page screenshots eyeballed at both widths for label collisions and chart geometry.

## Dataviz validation (single-series line chart, FIG. 2)

`validate_palette.js "#FF6B3D,#D8E7F5,#6FE3B2" --mode dark --surface "#10365C"` → contrast vs surface PASS (all ≥ 3:1), CVD separation PASS (worst adjacent ΔE 21.9). Lightness-band/chroma FAILs are out of scope per the script itself (categorical-palette checks; this chart is one series + text ink). One axis, no dual-axis; legend omitted (single series, titled); crosshair + tooltip shipped; table view shipped beside the plot.
