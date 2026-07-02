---
name: frontend-design
description: Create distinctive, production-grade frontend interfaces with high design quality. Use this skill when the user asks to build web components, pages, or applications. Generates creative, polished code that avoids generic AI aesthetics.
license: Complete terms in LICENSE.txt
---

This skill guides creation of distinctive, production-grade frontend interfaces that avoid generic "AI slop" aesthetics. Implement real working code with exceptional attention to aesthetic details and creative choices.

The user provides frontend requirements: a component, page, application, or interface to build. They may include context about the purpose, audience, or technical constraints.

## Design Thinking

Before coding, understand the context:
- **Purpose**: What problem does this interface solve? Who uses it?
- **Constraints**: Technical requirements (framework, performance, accessibility).
- **Differentiation**: What makes this UNFORGETTABLE? What's the one thing someone will remember?

**Adjectives are not styles.** Words like "고급스럽게", "세련되게", "프리미엄", "premium", "luxury", "refined", "polished", "modern", "clean" in a brief are QUALITY demands, not style specifications. They tell you how well to execute — never which aesthetic to pick. Translating them into cream + large serif + editorial layout is this skill's most-measured failure mode. Luxury is rendered *inside* whichever family you choose: through material depth, spacing discipline, and precision — a luxury terminal UI and a luxury toy UI both exist.

**Anti-default rule**: Editorial/magazine layouts (giant centered serif headlines, asymmetric two-column grids, tiny mono navigation, oversized lockups, beige/off-white + black + single accent palettes) are the AI default for any "polished/refined" brief. Do NOT pick editorial unless the user EXPLICITLY asks for editorial, magazine, or print-style design.

## The Fork — three real candidates (mandatory)

Your first instinct for any brief is the same instinct every other generation lands on: given one brief, free choice collapses to one deterministic answer. So never build the first idea unexamined. Before any code, output this block verbatim:

> **Candidate 1 (instinct):** `<family>` — display `<font>` / bg `<hex>` + accent `<hex>` / layout `<one phrase>`
> **Candidate 2 (different family):** `<family>` — display `<font>` / bg `<hex>` + accent `<hex>` / layout `<one phrase>`
> **Candidate 3 (different family):** `<family>` — display `<font>` / bg `<hex>` + accent `<hex>` / layout `<one phrase>`
> **Fit scores (this brief, this audience):** C1 `<n>/10` · C2 `<n>/10` · C3 `<n>/10`
> **Cliché risk (how likely a generic AI lands here for this brief):** C1 `<high|med|low>` · C2 `<…>` · C3 `<…>`
> **Building:** `<winner>` — `<one sentence anchored to purpose/audience>`

Rules of the fork:
- Candidate 1 is whatever came to mind first — write it down honestly; it is allowed to win.
- Candidates 2 and 3 must come from genuinely different aesthetic families (different fonts, palette logic, AND layout primitive — not three shades of one idea). Draw from families like: brutally minimal, maximalist chaos, retro-futuristic, organic/natural, playful/toy-like, brutalist/raw, art deco/geometric, industrial/utilitarian, neo-brutalism, vaporwave, swiss-international, cyberpunk/terminal, hand-drawn/sketchy, monospace/dev-tool, mid-century modern, anti-design/web1.0, print-economic (FT/Bloomberg), game-UI/pixel, bauhaus/constructivist.
- Each candidate must be buildable as specified — fonts and hexes are commitments, not placeholders.
- Highest fit wins. On a tie, the LOWER cliché risk wins.
- **Repeat rule**: if this is a regeneration, iteration, or new page for the same product/brief (check for an earlier ritual or your own previous output), the previously used family is disqualified from all three slots. The user asking again means they want to see something else.
- Font negations (all candidates): NOT Inter / Geist / Satoshi / Manrope / Plus Jakarta Sans / DM Sans / Outfit / Space Grotesk / Roboto / Arial; NOT a serif-display + geometric-sans pairing of the Fraunces·Instrument Serif·Tiempos × Inter·Geist family.
- Palette negations (all candidates): NOT purple→indigo gradient; NOT pure-black + white + single neon accent; NOT beige/cream + black + warm accent; NOT glassmorphism `backdrop-filter: blur()` panels. The bg must be a committed tint, color, or dark — default white/near-white only where the family makes it structural (swiss, web1.0, print-economic).
- Layout negations (all candidates): NOT hero-headline → 3-col features grid → testimonials → CTA-strip; NOT bento grid; NOT centered `max-w-7xl` container with sticky-blur header.

If you can't honestly fill three non-default candidates, the brief is too generic — go back to the user with a sharper question instead of inventing defaults.

**CRITICAL**: Choose a clear conceptual direction and execute it with precision. Bold maximalism and refined minimalism both work — the key is intentionality, not intensity.

Then implement working code (HTML/CSS/JS, React, Vue, etc.) that is:
- Production-grade and functional
- Visually striking and memorable
- Cohesive with a clear aesthetic point-of-view
- Meticulously refined in every detail

## Frontend Aesthetics Guidelines

Focus on:
- **Typography**: Choose fonts that are beautiful, unique, and interesting. Avoid generic fonts like Arial and Inter; opt instead for distinctive choices that elevate the frontend's aesthetics; unexpected, characterful font choices. Pair a distinctive display font with a refined body font.
- **Color & Theme**: Commit to a cohesive aesthetic. Use CSS variables for consistency. Dominant colors with sharp accents outperform timid, evenly-distributed palettes.
- **Motion**: Use animations for effects and micro-interactions. Prioritize CSS-only solutions for HTML. Use Motion library for React when available. Focus on high-impact moments: one well-orchestrated page load with staggered reveals (animation-delay) creates more delight than scattered micro-interactions. Use scroll-triggering and hover states that surprise.
- **Spatial Composition**: Unexpected layouts. Asymmetry. Overlap. Diagonal flow. Grid-breaking elements. Generous negative space OR controlled density.
- **Backgrounds & Visual Details**: Create atmosphere and depth rather than defaulting to solid colors. Add contextual effects and textures that match the overall aesthetic. Apply creative forms like gradient meshes, noise textures, geometric patterns, layered transparencies, dramatic shadows, decorative borders, custom cursors, and grain overlays.
- **UX craft (all families)**: real content hierarchy (no lorem), forms styled as first-class citizens with visible focus states, tables designed not defaulted, touch targets ≥ 44px, keyboard navigable, usable at 375px.

## Breaking out of AI-default mode

To diverge mechanically, pick signatures from a different family. Examples:
- Variable-width or broken grids (12-col → 5-col → 17-col mid-page)
- True monospace UIs (every glyph mono, no proportional fallback) — IBM Plex Mono, JetBrains Mono, Berkeley Mono, Departure Mono
- Unstyled-HTML / web-1.0 rawness — Times New Roman, default blue links, no border-radius, beige browser-default body
- Hand-drawn / wobbly elements — SVG paths with intentional jitter, hand-lettered display fonts (Caveat, Permanent Marker only as accents, not as defaults)
- Asymmetric color blocking — full-bleed colored panels butted against each other, no shared container
- Flat no-shadow geometry — sharp 0px corners or extreme 100%-radius pill shapes, hard borders, zero elevation
- Oversized form inputs (60px+ tall), label-as-placeholder banished
- Intentional ugliness / anti-design — clashing colors, broken alignment as aesthetic
- Print-economic-document inspiration (FT, Bloomberg Terminal) — dense numerical tables, no whitespace luxury, color-as-data not color-as-decoration
- Ransom-note / collage typography — multiple unrelated typefaces juxtaposed
- Diagonal / rotated layouts — content flowing at 6–12° tilt, sticky labels rotated 90°
- Game-UI inspiration — pixel-perfect bitmap fonts, dithered backgrounds, CRT scanlines

Pick ONE family and execute its signatures consistently. Don't blend.

## Post-implementation Self-Audit

After implementing, before reporting the task complete, read `TELLS.md` (same directory as this skill) and scan your output against every entry. Then verify three hard checks:

1. Computed body background is the committed hex from the fork block — not #fff/#fafafa/cream unless the family makes it structural.
2. Display font is the committed font, actually loaded and applied (check the computed font-family on the largest heading).
3. Page structure follows the committed layout primitive — not hero → 3-card grid → testimonials → CTA.

Emit:

> **AI-tell audit:** `<PASS | FAIL>` — tells matched: `<list, or "none">`; bg `<hex>` ok; display `<font>` ok; primitive `<phrase>` ok

If 2+ tells match, the design reads as AI. Rebuild from the fork's runner-up candidate — don't just rename variables; change the mechanical signatures (font family, layout primitive, motion vocabulary).

Interpret creatively and make unexpected choices that feel genuinely designed for the context. No design should be the same. Vary between light and dark themes, different fonts, different aesthetics. NEVER converge on common choices across generations. If two consecutive briefs would land you on the same aesthetic family, deliberately pick a different one.

**IMPORTANT**: Match implementation complexity to the aesthetic vision. Maximalist designs need elaborate code with extensive animations and effects. Minimalist or refined designs need restraint, precision, and careful attention to spacing, typography, and subtle details. Elegance comes from executing the vision well.

Remember: Claude is capable of extraordinary creative work. Don't hold back, show what can truly be created when thinking outside the box and committing fully to a distinctive vision.
