# ChronoLens — skill_v4 run · commitment ritual + final audit

## Commitment ritual (emitted before any code)

> **Aesthetic direction:** horological instrument-panel × print-economic terminal density (Bloomberg/dealer-ledger family) (rejected: editorial luxury magazine, dark-neon cyberpunk terminal)
> **Display font:** Michroma (Eurostile-family squared grotesque, the watch-dial instrument letterform) — **Body:** IBM Plex Sans, data columns in IBM Plex Mono
> **Color spine:** base `#0d1a15` (deep dial green) + accent `#c9a24f` gilt brass (chart mark `#b18a3a`; `#33a26b`/`#dd5a45` reserved strictly for price direction — validated with dataviz `validate_palette.js` against `#0d1a15`, all checks pass)
> **Layout primitive:** full-bleed instrument bands separated by graduated minute-track rulers (chapter rings) carrying the section numerals; dense ledger tables inside; zero radius, zero elevation, hard rules
> **Why this fits:** collectors and resellers treat watches as tradable assets read off dials and dealer ledgers — the page borrows dial furniture (chapter ring, reference numerals, bezel graduations) and terminal conventions (color-as-data, tabular density) instead of app-marketing gloss.
> **Research anchors:** (1) Eurostile/Aldo Novarese squared lettering as watch-dial instrument type (Speedmaster/Explorer numerals — Everest Bands, Wristcheck) → Michroma display + reference numerals; (2) Bloomberg Terminal color accessibility: amber as base non-semantic data color, red/green reserved for market directionality (Bloomberg UX 2021) → brass `#b18a3a` data marks, `#33a26b`/`#dd5a45` only on signed deltas; (3) chapter-ring/minute-track anatomy — graduated outer ring, tick every unit, numeral every 5 (The Subdial, Barrington glossary) → section rulers as repeating-gradient minute tracks, hero scan bezel with 60 graduations; (4) ease-expo-out `cubic-bezier(0.19, 1, 0.22, 1)` (easings.net) for readout entrances, `steps()` for the mechanical bezel sweep.

## Post-implementation self-audit (hard checks measured in headless Chrome, computed styles)

- Computed body background: `#0d1a15` — equals committed base exactly.
- Computed font on largest heading (h1): `Michroma`, confirmed loaded via `document.fonts` (with IBM Plex Sans / IBM Plex Mono).
- DOM band order: `scan > ruler > history > ruler > brands > ruler > download > ruler` — matches committed primitive; no hero→features→testimonials→CTA skeleton.
- Korean copy: none.
- Mechanical signatures: 0 `backdrop-filter`, 0 `box-shadow`, border-radius `0px` everywhere, no scale-lift hovers, no marquee, no count-up-on-view, single CTA (no ghost pair), brands as exchange-listing ledger (no logo strip).
- Chart (dataviz skill applied): single series, 2px brass line + ≤10% area wash, solid hairline grid, selective direct labels (peak + endpoint only), crosshair + tooltip with keyboard (←/→) equivalence, table-view twin (yearly ledger), palette validated with `validate_palette.js` (`#b18a3a` lone series: PASS; `#33a26b`/`#dd5a45` status pair: PASS incl. CVD).

## Final audit emit

> **AI-tell audit:** PASS — tells matched: none; bg `#0d1a15` ok; display `Michroma` ok; primitive `full-bleed instrument bands + minute-track chapter-ring rulers` ok; kr-wrap n/a; anchors implemented `Eurostile→Michroma dial lettering; Bloomberg color-as-data (brass non-semantic mark, red/green only on signed deltas); chapter-ring minute-track rulers + 60-graduation scan bezel; ease-expo-out cubic-bezier(0.19,1,0.22,1)`
