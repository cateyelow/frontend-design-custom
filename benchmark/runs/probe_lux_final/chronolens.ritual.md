# ChronoLens — Commitment Ritual (frontend-design skill)

> **Aesthetic direction:** instrument-panel horology — the page as a calibrated watchmaker's instrument: gauges, chapter rings, engraved spec plates, ruby jewels on a vertical movement axis (rejected: editorial luxury magazine, dark fintech terminal with neon accent)
> **Display font:** Michroma — **Body:** Archivo (data/numerals: IBM Plex Mono)
> **Color spine:** base `#0B1512` (deep dial-green black) + accent `#C9A96A` (gilt), with ruby `#A33B3B` jewel markers and lume `#BFE3C8` as functional seconds
> **Layout primitive:** a continuous vertical "movement axis" running down the page — ruby-jewel section markers, caliber-numbered plates (CAL. 01–04), and circular gauge/dial modules straddling and overlapping the centerline
> **Why this fits:** watch collectors and resellers trust calibrated instruments, so the page behaves like one — every claim rendered as a readout, graduation, or engraved specification instead of marketing decoration.

## Post-implementation self-audit (measured in headless Chrome)

> **AI-tell audit:** PASS — tells matched: none; bg `#0B1512` ok (computed `rgb(11, 21, 18)`); display `Michroma` ok (computed font-family on `h1`, `document.fonts.check` true); primitive `vertical movement axis with jewel-marked caliber modules` ok

- No `backdrop-filter`, no bento, no sticky-blur header, no logo marquee, no testimonials, no dual hero CTA, no scale/shadow-lift hovers, no purple gradient, no `rounded-2xl` (device/dial radii are structural).
- Verified at 1440 and 375 (scrollWidth == clientWidth after fixes: lattice word-breaks, footer link wrap, guilloché inset, ring → caliber-index grid ≤700px).
- Interactions verified live: scan auto-run + replay (MATCH LOCKED — 98.7%), chart range switch 1Y/3Y/MAX + computed stats ($15,280 / ▲0.6% / ATH $21,350 MAR '22), chapter-ring pointer hand + readout (hover AUDEMARS PIGUET → 60°), QR + watch graduations built by JS. Console: 0 errors.
