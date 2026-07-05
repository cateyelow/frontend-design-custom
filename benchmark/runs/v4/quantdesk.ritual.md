# QuantDesk — commitment ritual & final audit (skill_v4)

## Commitment ritual (emitted before any code)

> **Aesthetic direction:** Bloomberg-terminal / print-economic density — dense ruled numerical surfaces, color-as-data not color-as-decoration, keyboard-first chrome (rejected: neon cyberpunk glass trading UI, editorial/magazine fintech)
> **Display font:** IBM Plex Sans Condensed — **Body:** IBM Plex Mono (true monospace data UI)
> **Color spine:** base `#0d0f13` (blue-tinted near-black, hue ~220) + accent `#ffb000` (Bloomberg amber, kept under ~10% of painted surface; green/red/blue appear only as data semantics — PnL sign, funding polarity, severity)
> **Layout primitive:** fixed 100vh terminal workspace — command bar → dense metric strip → four ruled panes on a continuous 1px hairline grid → status footer; zero page scroll, zero cards, zero border-radius
> **Why this fits:** professional quant futures traders scan hundreds of numbers per glance in dark rooms — tabular alignment, density, and semantic color ARE the product; decoration is latency.
> **Research anchors:**
> 1. Bloomberg Terminal (Bloomberg UX / Matthew Carter): amber as non-semantic base identity on near-black, red/green reserved for market semantics; finance-specific glyph discipline → amber `#ffb000` wordmark/equity line/active keys; green/red only on signed data.
> 2. Tufte sparklines: "small, intense, word-sized graphics", data-ink ratio ≈ 1.0 → 64×14px frameless inline sparklines in every position row, no axes/ticks.
> 3. IBM Carbon motion tokens: productive easing `cubic-bezier(0.2, 0, 0.38, 0.9)` at 110ms (fast-02) for tick flashes; entrance `cubic-bezier(0, 0, 0.38, 0.9)` at 240ms with ~80ms stagger for pane load.
> 4. dataviz diverging rule: funding heatmap = warm/cool poles (`#ea4753` pay ↔ `#4a90e9` receive) around neutral surface midpoint `#1c212b`, 2px surface gaps between cells, value printed in every cell (contrast relief), luminance-switched ink (validated via `validate_palette.js` contrast export).

## Final audit emit (after implementation, verified in headless Chrome against computed styles)

> **AI-tell audit:** PASS — tells matched: none; bg `#0d0f13` ok (computed `rgb(13, 15, 19)`); display `IBM Plex Sans Condensed` ok (computed on wordmark, `document.fonts.check` true); primitive `fixed 100vh ruled terminal grid — command bar / metric strip / four ruled panes / status footer, zero page scroll` ok (no scrollX/scrollY, zero radius, zero shadow, no backdrop-filter, max letter-spacing 0.07em); kr-wrap n/a; anchors implemented: Bloomberg amber-as-base (`#ffb000` wordmark / equity line / active F-keys, green-red only on signed data), Tufte word-sized sparklines (64×14 canvas, data-ink ≈ 1.0, all 18 rows), Carbon motion (`cubic-bezier(.2,0,.38,.9)` tick flashes, `cubic-bezier(0,0,.38,.9)` 240ms/80ms-stagger pane entrance), diverging funding ramp (`#4a90e9` ↔ `#1c212b` ↔ `#ea4753`, 2px surface gaps, in-cell values, luminance-switched ink)

Verification notes: rendered at 1600×900 in isolated headless Chrome — 18 live position rows (fractional qty renders correctly), 10×4 funding heatmap with live drift + flip alerts, equity SVG with crosshair/tooltip/range switch (Sharpe/MaxDD computed from series), alerts stream with severity icon+label, live UTC clock/funding countdown/venue latency; zero console errors; structural hairlines are solid `#20242e` rules of a continuous ruled grid (family-structural), not floating-card `rgba(255,255,255,.1)` outlines. Text/status inks WCAG-checked with the dataviz validator's `contrast()` export (all data inks ≥ 5.7:1 on panel; `--faint` reserved for decorative labels).
