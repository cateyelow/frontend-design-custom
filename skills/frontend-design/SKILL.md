---
name: frontend-design
description: Create distinctive, production-grade frontend interfaces with high design quality. Use this skill when the user asks to build web components, pages, or applications. Generates creative, polished code that avoids generic AI aesthetics.
license: Complete terms in LICENSE.txt
---

This skill guides creation of distinctive, production-grade frontend interfaces that avoid generic "AI slop" aesthetics. Implement real working code with exceptional attention to aesthetic details and creative choices.

The user provides frontend requirements: a component, page, application, or interface to build. They may include context about the purpose, audience, or technical constraints.

## Reference Research — before committing to a direction

If a web search tool is available in this session, research BEFORE the commitment ritual. If it is not, skip this section and write `offline — none` in the ritual's Research anchors slot; never fabricate sources.

1. Run 2–4 targeted searches keyed to the brief's domain and your candidate direction — not generic "web design inspiration":
   - **Masters & masterworks** of the candidate family: named designers, studios, movements, canonical works (e.g. "Müller-Brockmann grid system poster", "Bloomberg Terminal information density", "Teenage Engineering OP-1 interface design").
   - **Professional motion technique** for one signature moment: easing curves, choreography, duration/stagger ratios (e.g. "Disney 12 principles applied to UI motion", "material motion duration easing ratios").
2. Extract 3–5 implementable techniques with concrete values — a named grid ratio, a specific `cubic-bezier(...)`, a color rule, a spacing scale. Adjectives and vibes ("bold", "clean") are not extractions.
3. Carry them into the ritual's **Research anchors** slot, then actually implement them. An anchor that appears in the ritual but not in the shipped CSS is a fail.

## Design Thinking

Before coding, understand the context and commit to a BOLD aesthetic direction:
- **Purpose**: What problem does this interface solve? Who uses it?
- **Tone**: Pick an extreme: brutally minimal, maximalist chaos, retro-futuristic, organic/natural, luxury/refined, playful/toy-like, brutalist/raw, art deco/geometric, soft/pastel, industrial/utilitarian, neo-brutalism, vaporwave, swiss-international, claymorphism, glassmorphism, cyberpunk/terminal, hand-drawn/sketchy, monospace/dev-tool, mid-century modern, anti-design/web1.0, etc. There are so many flavors to choose from. Use these for inspiration but design one that is true to the aesthetic direction.

  **Adjectives are not styles**: words like "고급스럽게", "세련되게", "프리미엄", "premium", "luxury", "refined", "polished", "sophisticated", "modern", "clean" in a brief are QUALITY demands, not style specifications. They tell you how well to execute — never which aesthetic to pick. Translating them into cream + large serif + editorial layout is this skill's most-measured failure mode. Luxury is rendered *inside* whichever direction you choose: through material depth, spacing discipline, and precision — a luxury terminal UI and a luxury toy UI both exist.

  **Regeneration rule**: if this is a regeneration, iteration, or another page for the same product/brief (check for an earlier commitment ritual or your own previous output in this session), the previously used aesthetic family is disqualified — commit to a genuinely different one. The user asking again means they want to see something else, not the same design re-rendered.

  **Anti-default rule**: Editorial/magazine layouts (giant centered serif headlines, asymmetric two-column grids, tiny mono navigation, oversized lockups, "WORLD'S FIRST"-style display copy, beige/off-white + black + single accent palettes) are this skill's most overused failure mode — they read as the AI default for any "polished/refined" brief. Do NOT pick editorial unless the user EXPLICITLY asks for editorial, magazine, or print-style design. If you find yourself reaching for serif display + asymmetric grid + tiny caps nav, stop and pick a different direction from the list.

  **Dark-panel attractor rule**: the dark technical-instrument mood (near-black/deep-navy base + mono labels + amber/green data accents) is this skill's second-most-measured convergence after editorial (5/10 style-silent briefs landed there in the 2026-07 run). Commit to a dark base ONLY when the product genuinely lives in a dark environment — trading terminals, games, night/sleep products, cinema. Otherwise render the SAME concept on a light or mid-tone surface: signage systems, instrument panels, and ledgers all work in daylight.

  **Commitment ritual** — before writing any code, output this block verbatim to the user (fill in the angle brackets):

  > **Aesthetic direction:** `<tone>` (rejected: `<alt 1>`, `<alt 2>`)
  > **Display font:** `<specific name>` — **Body:** `<specific name>` (NOT Inter / Geist / Satoshi / Manrope / Plus Jakarta Sans / DM Sans / Outfit / Space Grotesk / Roboto / Arial; NOT a serif-display + geometric-sans pairing of the Fraunces·Instrument Serif·Tiempos · Inter·Geist family — that pairing is now the AI premium-startup default)
  > **Color spine:** base `<hex>` + accent `<hex>` (NOT purple→indigo gradient; NOT pure-black + white + single neon accent; NOT beige/cream + black + warm accent; NOT glassmorphism `backdrop-filter: blur()` over translucent panels)
  > **Layout primitive:** `<one phrase>` (NOT hero-headline → 3-col features grid → testimonials → CTA-strip; NOT bento grid; NOT centered `max-w-7xl` container with sticky-blur header)
  > **Why this fits:** `<one sentence anchored to purpose/audience>`
  > **Research anchors:** `<2–4 techniques with source/master names and concrete values, or "offline — none">`

  If you can't honestly fill in non-default choices for all five, the brief is too generic — go back to brainstorming and ask the user a sharper question instead of inventing defaults.
- **Constraints**: Technical requirements (framework, performance, accessibility).
- **Differentiation**: What makes this UNFORGETTABLE? What's the one thing someone will remember?

**CRITICAL**: Choose a clear conceptual direction and execute it with precision. Bold maximalism and refined minimalism both work - the key is intentionality, not intensity.

Then implement working code (HTML/CSS/JS, React, Vue, etc.) that is:
- Production-grade and functional
- Visually striking and memorable
- Cohesive with a clear aesthetic point-of-view
- Meticulously refined in every detail

## Frontend Aesthetics Guidelines

Focus on:
- **Typography**: Choose fonts that are beautiful, unique, and interesting. Avoid generic fonts like Arial and Inter; opt instead for distinctive choices that elevate the frontend's aesthetics; unexpected, characterful font choices. Pair a distinctive display font with a refined body font.
- **Korean line-breaking (any page with Korean copy)**: Korean wraps mid-어절 by default and it reads as broken. Set `word-break: keep-all; overflow-wrap: break-word;` on `body`, plus `text-wrap: pretty` on body text and `text-wrap: balance` on headings. Never hard-code `<br>` inside a Korean sentence to force a break — reshape the container or the copy instead (a `<br>` is only acceptable as deliberate display typography, e.g. a lockup). Japanese/Chinese copy does NOT get `keep-all` (no inter-word spaces — it would overflow).
- **Display-type wrapping (all scripts)**: a headline word must never fragment mid-word ("STILLPOIN / T"). `overflow-wrap: break-word` is body-copy medicine — do not let it cascade into display type: headings get `overflow-wrap: normal`, and when a display word doesn't fit you make it fit (`font-size: clamp()`, a narrower word, a reshaped container), never let the browser snap it.
- **First viewport is the sale (conversion briefs)**: when the brief has a conversion action (signup, download, wishlist, 상담/quote form), the primary CTA is visible and clickable inside the first 1440×900 viewport, and the first viewport uses the full canvas — a concept that strands half the screen or buries the action below the fold loses blind reviews to plainer pages that surface it. A concept page earns its concept AND the conversion, not one instead of the other.
- **Color & Theme**: Commit to a cohesive aesthetic. Use CSS variables for consistency. Dominant colors with sharp accents outperform timid, evenly-distributed palettes. Build the palette in HSL: one base hue family + ONE accent hue; derive every other shade by shifting lightness/saturation of those hues instead of introducing new hues ad hoc. An accent only works when scarce (von Restorff) — keep it under roughly 10% of the painted surface; when everything is highlighted, nothing is. Avoid pure `#000`/`#fff`: tint blacks and whites a few degrees toward the palette's hue temperature.
- **Motion**: Use animations for effects and micro-interactions. Prioritize CSS-only solutions for HTML. Use Motion library for React when available. Focus on high-impact moments: one well-orchestrated page load with staggered reveals (animation-delay) creates more delight than scattered micro-interactions. Use scroll-triggering and hover states that surprise.
- **Spatial Composition**: Unexpected layouts. Asymmetry. Overlap. Diagonal flow. Grid-breaking elements. Generous negative space OR controlled density.
- **Backgrounds & Visual Details**: Create atmosphere and depth rather than defaulting to solid colors. Add contextual effects and textures that match the overall aesthetic. Apply creative forms like gradient meshes, noise textures, geometric patterns, layered transparencies, dramatic shadows, decorative borders, custom cursors, and grain overlays.

## AI Tell Catalogue — These Patterns Make Output Read As Generated

Generic AI-generated frontends share a small set of mechanical signatures. Treat each entry below as off-limits by default. They are the patterns that make a viewer think "ChatGPT made this" within two seconds.

**Typography tells**
- Sole sans-serif from {Inter, Geist, Satoshi, Manrope, Plus Jakarta Sans, DM Sans, Outfit, Space Grotesk, Roboto, Arial, system-ui} — even the "trendy alternatives" are AI-default now
- Display serif (Fraunces, Instrument Serif, Tiempos, Reckless) paired with a geometric sans body (Inter, Geist) — the AI premium-startup pairing
- Tracked-out uppercase eyebrow labels in 10–12px caps with `letter-spacing: 0.15–0.25em` above every section heading
- Massive `clamp(3rem, 8vw, 7rem)` hero display + thin subhead + tracked caps eyebrow stack

**Color tells**
- Purple→indigo, violet→fuchsia, blue→cyan, or any rainbow brand gradient
- `#0a0a0a` / `#000` background + `#fff`/`#fafafa` text + single saturated neon accent (lime `#84cc16`, cyan `#22d3ee`, hot-pink `#ec4899`, electric-blue `#3b82f6`)
- Glassmorphism: `backdrop-filter: blur()` over translucent white/black panels with hairline borders
- Beige/cream + black + warm accent (the editorial premium default — covered separately above)
- Tailwind-default Slate/Zinc/Stone neutrals untouched out of the box

**Layout tells**
- Hero formula: huge centered headline → subheadline → primary CTA + ghost secondary CTA → "Trusted by" grayscale logo strip
- Bento grid for features (now extremely AI-coded — every Vercel-clone uses it)
- 3-column icon + title + 2-line-blurb feature card grid
- `max-w-7xl mx-auto` (1280px) centered container with `px-6 lg:px-8` everywhere
- Sticky header that gains `backdrop-blur` background on scroll
- Two-button hero CTA pair: "Get started" + "Learn more" / "Book a demo" / "Watch video"
- Section rhythm: hero → logos → features-grid → how-it-works(3-step) → testimonials → pricing(3-tier) → CTA-strip → footer

**Component tells**
- `rounded-2xl` (16px) on every card, button, and input
- Soft drop shadow `0 10px 40px rgba(0,0,0,0.1)` (or Tailwind `shadow-lg`/`shadow-xl`) on every elevated element
- Gradient borders via `padding: 1px; background: linear-gradient(...)` trick
- Hover: `scale(1.02–1.05)` + shadow lift + slight color shift
- Glow halo on focus/hover (`box-shadow: 0 0 40px <accent>`)
- 1px hairline borders in `rgba(255,255,255,0.1)` on dark, `rgba(0,0,0,0.06)` on light
- Avatar circles for testimonials with stock first-name + role-at-Company

**Motion tells**
- Framer Motion `whileInView` `fadeInUp` (y: 20→0, opacity 0→1) on every section
- Stagger-children list reveal with 0.05–0.1s delay
- Underline-grows-from-left on nav-link hover
- Magnetic button hover (cursor-followed translate)
- Number count-up animation on stats when in view
- Marquee logo strip auto-scrolling horizontally

**Copy tells**
- "Build [adjective] [noun] faster" / "The [noun] platform for modern teams"
- "10x faster", "99.9% uptime", "Trusted by 10,000+ teams", "Loved by developers"
- ★★★★★ five-star testimonial cards with Acme/Globex/Initech/Stark fake company affiliations
- "Get started for free → No credit card required"

**Editorial/magazine tells (separate failure mode — see Anti-default rule above)**
- Oversized centered serif display headlines, asymmetric two-column grids with tiny sidebar metadata, mono uppercase navigation in 10–12px, full-bleed hero with display serif lockup, "WORLD'S FIRST / EST. YYYY / VOLUME N" framing, kerned-out caps subheads, decorative pull-quotes mid-section. This is THE most common AI default — off-limits unless the user explicitly requested editorial/magazine/print-style design.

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

## Craft Details — the last 5% that reads as designed

Apply whichever fit the chosen family; the values are proven defaults, deviate deliberately:

- **Concentric radii**: nested rounded elements use outer radius = inner radius + padding gap. Equal radii on a card and the card inside it look subtly wrong.
- **Optical over geometric alignment**: nudge play icons, arrows, and asymmetric glyphs to their visual center, not their bounding-box center.
- **Elevation**: 2–3 layered low-alpha shadows (e.g. `0 1px 2px rgba(0,0,0,.05), 0 4px 6px rgba(0,0,0,.1)`) instead of one soft blob or a hard 1px border — unless the family is flat-by-design, then zero elevation everywhere.
- **Interruptible motion**: interactive state changes use `transition` (reversible mid-flight); one-shot sequences use keyframes. Never `transition: all` — name the properties.
- **Entrances/exits**: split entrances into meaningful chunks staggered ~100ms; exits are subtler and faster than entrances (small fixed `translateY`, shorter duration). Skip entrance animation on first paint of already-visible UI (`AnimatePresence initial={false}` in React).
- **Icon swaps**: crossfade with opacity + `scale(0.25→1)` + `blur(4px→0)`, not visibility toggles.
- **Dynamic numbers** (counters, timers, prices): `font-variant-numeric: tabular-nums` so widths don't jitter.
- **Text wrapping**: `text-wrap: balance` on headings, `text-wrap: pretty` on body — no orphan words.
- **Press feedback**: `:active { scale: 0.96 }` — never below 0.95, it reads as cartoonish.
- **Image outlines**: 1px `outline` in pure-black/white alpha (`rgba(0,0,0,.1)` light, `rgba(255,255,255,.1)` dark); tinted grays absorb surface color and look dirty.
- **Hygiene**: `-webkit-font-smoothing: antialiased` at root; `will-change` only on compositable properties and only after observing jank; interactive targets get a ≥40×40px hit area (expand with an `inset` pseudo-element when visually smaller).

## Post-implementation Self-Audit

After implementing, before reporting the task complete, scan your output against the AI Tell Catalogue above, then verify three hard checks (measured to catch real slippage — declared-but-not-applied commitments):

1. The COMPUTED body background equals the committed base hex from the ritual — not #fff/#fafafa/cream drift unless the chosen family makes it structural. A dark ritual with an ivory body is a fail, not a nuance.
2. The committed display font is actually loaded and applied — check the computed font-family on the largest heading, not just the `<link>` tag.
3. The page structure follows the committed layout primitive — not hero → 3-card grid → testimonials → CTA wearing new colors.
4. If the page contains Korean text: computed `word-break` on `body` is `keep-all` (with `overflow-wrap: break-word`), and headings use `text-wrap: balance`. A Korean heading wrapped mid-어절 is a fail. In ANY script, no display-size word is fragmented mid-word at 1440px — check the rendered headlines, not just the CSS. (`n/a` for the Korean part when there is no Korean copy.)
5. If the brief has a conversion action (signup, download, wishlist, 상담/quote/contact form): a primary CTA is visible inside the first 1440×900 viewport, and that viewport doesn't strand large empty regions. (`n/a` for non-conversion briefs: dashboards, tools, portals.)

Emit:

> **AI-tell audit:** `<PASS | FAIL>` — tells matched: `<list, or "none">`; bg `<hex>` ok; display `<font>` ok; primitive `<phrase>` ok; kr-wrap `<ok | n/a>`; display-wrap ok; fold-cta `<ok | n/a>`; anchors implemented `<list | offline>`

If 2+ tells from the catalogue match, or any hard check fails, the design reads as AI or broke its own commitment. Restart from the Commitment ritual with a different aesthetic family. Don't just rename variables — change the mechanical signatures (font family, layout primitive, motion vocabulary).

Interpret creatively and make unexpected choices that feel genuinely designed for the context. No design should be the same. Vary between light and dark themes, different fonts, different aesthetics. NEVER converge on common choices across generations. If two consecutive briefs would land you on the same aesthetic family, deliberately pick a different one.

**IMPORTANT**: Match implementation complexity to the aesthetic vision. Maximalist designs need elaborate code with extensive animations and effects. Minimalist or refined designs need restraint, precision, and careful attention to spacing, typography, and subtle details. Elegance comes from executing the vision well.

Remember: Claude is capable of extraordinary creative work. Don't hold back, show what can truly be created when thinking outside the box and committing fully to a distinctive vision.