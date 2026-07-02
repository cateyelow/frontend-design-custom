---
name: frontend-design
description: Create distinctive, production-grade frontend interfaces with high design quality. Use this skill when the user asks to build web components, pages, or applications. Generates creative, polished code that avoids generic AI aesthetics.
license: Complete terms in LICENSE.txt
---

Build distinctive, production-grade frontend interfaces. The core mechanism of this skill is a **deterministic style roll**: the aesthetic family is assigned from the brief itself, not chosen by taste — because free choice always collapses to the same two or three defaults.

## Step 1 — Extract the brief facts

Before any style decision, write down: purpose (what converts / what informs), audience (age, profession, culture, language), density (data-dense tool vs narrative page), and any style the user EXPLICITLY asked for. If the user named a style, that wins and Step 2 is skipped.

## Step 2 — The style roll (mandatory)

Take the product/brand name from the brief (the name itself, not the company suffix). Its **first character** picks the row. Hangul/other scripts: romanize the first syllable and use its first letter (미학 → M, 데이터 → D). Digits or symbols: use the name's last letter instead.

| Letters | Family | Mechanics (fonts / palette logic / layout primitive / signature) |
|---|---|---|
| A, N | **Swiss-International** | Archivo (800) for display AND body (KR: IBM Plex Sans KR). Flat red/black/white or one cold primary; background pure but structural. Exposed modular grid — thin rules dividing every zone. Motion: none; state changes are instant. |
| B, O | **Terminal / Mono** | JetBrains Mono or IBM Plex Mono for EVERY glyph (KR: Nanum Gothic Coding). Dark charcoal or paper-tint base + one phosphor accent. Fixed-width column rhythm, box-drawing characters, status line. Blinking-cursor or typewriter reveal. |
| C, P | **Neo-Brutalism** | Archivo Black display, Lexend body (KR: Black Han Sans). 2–3 clashing saturated colors on a bright base; 3px+ solid borders, hard offset shadows (no blur). Elements slightly rotated, sticker-like. Hover = jump, not fade. |
| D, Q | **Industrial / Utilitarian** | Oswald or Saira Condensed display, Barlow body. Safety palette: blaze orange or yellow + near-black + concrete grey. Spec-sheet layout: dense labeled tables, stamped codes, hazard-stripe dividers. |
| E, R | **Art Deco / Geometric** | Limelight or Poiret One display, Josefin Sans body (KR: Hahmlet). Deep navy or emerald + gold ink. Strict symmetry, fan/sunburst SVG ornament, stepped frames. Motion: slow gold shimmer only. |
| F, S | **Organic / Botanical** | Epilogue or Karla with generous curves (KR: Gowun Dodum). Deep greens + clay + one floral accent on a TINTED base (sage, moss — never plain white). Curved section boundaries, SVG leaf/blob masks, asymmetric flow. |
| G, T | **Retro-Futurism / Chrome** | Orbitron or Audiowide display, Exo 2 body. Sunset gradient (magenta→orange) or chrome silver on deep violet-black; perspective grid to horizon; scanline or CRT overlay. |
| H, U | **Playful / Toy** | Baloo 2 or Fredoka display, Nunito body (KR: Jua). Candy palette (3+ brights) on a colored base; everything pill-shaped or blob-shaped; thick 3px rounded strokes; bouncy spring micro-motion. |
| I, V | **Cyberpunk / Acid** | Chakra Petch or Rajdhani display, Share Tech Mono for data. Near-black + two acid neons (lime/cyan/magenta — pick two). HUD frames with clipped corners, glitch accent on hover, terse all-caps labels. |
| J, W | **Mid-Century Modern** | Alfa Slab One or Righteous display, Work Sans body. Mustard + teal + burnt orange on warm GREY (not cream). Boomerang/starburst SVG motifs, angled color blocks, atomic-era iconography. |
| K, X | **Bauhaus / Constructivist** | Anton display, Chivo body. Primary red/blue/yellow + black on off-grey; circles, triangles, thick diagonals AS functional UI; composition rotated around a diagonal axis. |
| L, Y | **Print-Economic / Data-Paper** | Bitter (slab) headlines kept ≤ 40px, Source Sans 3 body, IBM Plex Mono for every number (KR: Nanum Myeongjo, small sizes only). Newsprint or salmon tint; dense ruled tables; color used ONLY to encode data (up/down, in/out). No hero section at all — the data is the hero. |
| M, Z | **Web 1.0 / Anti-design** | System stack only: Times New Roman headings, Verdana body. Default link blue #0000EE, visited purple; 1px solid borders, table-based composition, beveled buttons; zero border-radius, zero shadows, zero animation. |

**Domain-conflict fallback (use sparingly):** if the rolled family genuinely fights the brief's trust or usability requirements (e.g. Web 1.0 for a medical clinic), move exactly ONE row down (M/Z wraps to A/N) and say so in the ritual. One fallback max. The family sets the *mechanics*; the domain sets the *temperature* — a clinic on Terminal/Mono becomes calm, precise, quiet-phosphor; a kids app on Swiss becomes bright-primary Swiss. Adapt temperature before reaching for the fallback.

Editorial/magazine styling is not in this table and is not a valid landing spot; build it only when the brief itself asks for editorial, magazine, or print-look design.

## Step 3 — Commitment ritual

Output this block verbatim before writing code:

> **Roll:** `<name>` → `<letter>` → `<family>`; fallback: `<no | +1 to <family> because …>`
> **Fonts:** display `<name>` / body `<name>`` <if Korean brief: / KR <name>>` (never Inter, Geist, Satoshi, Manrope, Plus Jakarta Sans, DM Sans, Outfit, Space Grotesk, Roboto, Arial, Fraunces, Instrument Serif, Playfair)
> **Palette:** bg `<hex>` + ink `<hex>` + accent `<hex>` — bg must be a committed tint, color, or dark; default white/near-white only where the family makes it structural (Swiss, Web 1.0, Data-Paper)
> **Layout primitive:** `<one phrase, native to the family>`
> **Signature move:** `<the single thing a visitor will remember>`

## Step 4 — Build

- **Typography**: execute the family's fonts at decisive sizes; scale contrast (display vs body) is where character lives. Kerning, line-height, and measure tuned per block — not one global value.
- **Color**: CSS variables; dominant base + sharp accent beats evenly-spread palettes. Contrast AA minimum for body text.
- **Spatial composition**: the family's layout primitive drives the whole page — don't build a generic page and decorate it. Asymmetry, overlap, and grid-breaks where the family calls for them.
- **Backgrounds**: atmosphere per family (grain, scanlines, blueprint rules, paper texture) — never a bare default.
- **Motion**: one well-orchestrated entrance (staggered, CSS-only) plus hover states in the family's vocabulary. A family that forbids motion gets NONE — restraint executed precisely reads as design.
- **UX craft (non-negotiable, all families)**: real content hierarchy (no lorem), forms styled as first-class citizens with visible focus states, tables designed not defaulted, touch targets ≥ 44px, keyboard navigable, usable at 375px.
- **Complexity matching**: maximalist families earn elaborate code; minimal families earn precision. Elegance = executing the family's vision exactly.

## Step 5 — Audit (before reporting done)

Read `TELLS.md` (same directory as this skill) and scan your output against it. Then verify three hard checks:

1. Computed body background is the committed hex from the ritual — not #fff/#fafafa/cream unless the family makes it structural.
2. Display font is the family's font, loaded and applied (check the actual font-family on the largest heading).
3. Page structure follows the family's layout primitive — not hero-headline → 3-card grid → testimonials → CTA.

Emit: `**AI-tell audit:** PASS | FAIL — tells: <list|none>; bg <hex> ok; display <font> ok; primitive <phrase> ok`

On FAIL: re-roll to the NEXT row of the table and rebuild the mechanical signatures (fonts, palette, primitive) — renaming variables is not a fix.

Remember: the roll is the creativity engine, not a cage. Within the assigned family, make unexpected, context-anchored choices — the goal is a page that could only have been made for THIS brief, in a family you would not have picked by habit.
