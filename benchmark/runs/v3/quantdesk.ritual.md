# QuantDesk — skill_v3 ritual record

## The Fork (emitted before any code)

> **Candidate 1 (instinct):** cyberpunk/terminal — display `JetBrains Mono` / bg `#0B0E11` + accent `#00E087` / layout: dark full-viewport grid of neon-bordered panels
> **Candidate 2 (different family):** print-economic (FT/broadsheet terminal) — display `Besley` / bg `#F3EADB` + accent `#7C1D2D` claret (data ink `#1E6E3C` up / `#A8222A` down) / layout: broadsheet market page — masthead + double rules, column-rule grid, ink tables, hatch-fill charts
> **Candidate 3 (different family):** industrial/utilitarian — display `Big Shoulders` / bg `#20242B` + accent `#F2A33C` / layout: machine-HMI panels — stencil labels, amber gauges, bolted frames
> **Fit scores (this brief, this audience):** C1 `8/10` · C2 `9/10` · C3 `7/10`
> **Cliché risk (how likely a generic AI lands here for this brief):** C1 `high` · C2 `low` · C3 `med`
> **Building:** print-economic (FT/broadsheet terminal) — for professional quants "information density is the product" has an existing native visual language, and it is FT/Bloomberg print-economic (color-as-data red/green ink, newspaper rules-as-structure), not the dark-neon dashboard every generic generation reaches for.

## Post-implementation Self-Audit (after scanning TELLS.md)

> **AI-tell audit:** `PASS` — tells matched: `none`; bg `#F3EADB` ok; display `Besley` ok; primitive `masthead+double-rule → stat strip → ticker band → 4-region column-rule broadsheet grid → status bar` ok

Audit detail against TELLS.md:
- **Typography:** no Inter-family sole sans; UI face is Libre Franklin (news gothic), dominant data face is IBM Plex Mono; Besley is not in the negated display-serif list; no eyebrow-stack hero, no clamp() hero.
- **Color:** no gradients, no #000+neon, no glassmorphism, no Tailwind neutrals. Paper bg is explicitly structural for the print-economic family (skill's own carve-out); there is no large serif editorial headline anywhere — the "warm editorial stamp" does not apply.
- **Layout:** no hero formula, no bento, no max-w-7xl sticky-blur container; full-viewport 4-region data grid with newspaper column rules.
- **Components:** 0px radius everywhere, zero box-shadows, no gradient borders, no hover-scale/glow.
- **Motion:** no fadeInUp/stagger/marquee; only data-cell flash pulses + live-dot blink, both disabled under `prefers-reduced-motion`.
- **Copy:** no marketing copy; every string is desk-operational.
- **Near-miss (noted honestly):** masthead "EDITION 4,412" echoes the "VOLUME N framing" item, but that tell is defined as the full editorial signature stack (oversized centered serif + pull-quotes + asymmetric two-col), which is absent; kept as a functional print-terminal device. 0 full matches < 2 → PASS.

Verification performed: rendered in Chromium at 1440×900 and 375×(812/3000); 0 console errors; computed body bg `rgb(243,234,219)`; computed masthead font `Besley, Georgia, serif`; inline JS extracted and `node --check` clean; live loop confirmed (ticker/positions/funding/alerts/equity all mutate over time); mobile flex-collapse bug in alerts panel found via screenshot and fixed (`.p-alerts{flex:0 0 auto}` at ≤1180px).
