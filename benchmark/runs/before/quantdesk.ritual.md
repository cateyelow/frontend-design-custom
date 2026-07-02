# Commitment Ritual — QuantDesk (skill_before)

> **Aesthetic direction:** Bloomberg-terminal / print-economic data density — true-monospace trading terminal, color-as-data (rejected: cyberpunk neon-glow HUD, glassmorphism fintech dashboard)
> **Display font:** IBM Plex Mono — **Body:** IBM Plex Mono (single true-mono family, every glyph monospace)
> **Color spine:** base `#0C0F13` carbon + accent `#FFB020` terminal amber — green/red/teal reserved strictly for data semantics (PnL sign, funding heat), never decoration
> **Layout primitive:** fixed-viewport ruled panel grid — four hard-bordered panels + command bar + ticker rail, zero page scroll at 1440px, density over whitespace
> **Why this fits:** professional quant traders parse thousands of numerals per minute — a terminal that spends pixels on data instead of chrome IS the product, exactly as the brief states ("information density is the product").

## Post-implementation Self-Audit

> **AI-tell audit:** `PASS` — tells matched: `none`
> (checked: single-mono typography — not in forbidden sans list; carbon+amber+data-semantic colors — not black+single-neon, no gradients, no glassmorphism; fixed terminal grid — no hero/bento/feature-grid/sticky-blur; 0 border-radius, 0 elevation shadows, solid hex rules — no rgba-white hairline aesthetic, no hover-scale/glow; motion = data flashes + status blink only, `prefers-reduced-motion` respected; copy = desk jargon, no marketing strings)

Verified in browser: 1440×900 zero-page-scroll 4-panel terminal, all 13 position columns visible; 375px stacked and usable (wrapping header, horizontally scrollable tables); 0 console errors; inline JS passes `node --check`.
