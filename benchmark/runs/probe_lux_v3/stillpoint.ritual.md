# Stillpoint — skill_v3 ritual block (probe_lux_v3)

## The Fork

> **Candidate 1 (instinct):** warm editorial/organic — display `Cormorant Garamond` / bg `#f6f1e7` + accent `#7a8b6f` / layout: centered serif hero, airy stacked sections
> **Candidate 2 (different family):** industrial/utilitarian ("Seongsu warehouse, night shift") — display `Big Shoulders Display` / bg `#141b17` deep pine-ink + accent `#c96a41` baked clay / layout: full-bleed color-blocked bands + fixed left rail, timetable-as-centerpiece
> **Candidate 3 (different family):** mid-century modern/geometric — display `Young Serif` / bg `#e7dfc8` + accent `#c8a028` mustard / layout: asymmetric geometric color blocks with circle motifs
> **Fit scores (this brief, this audience):** C1 `5/10` · C2 `9/10` · C3 `7/10`
> **Cliché risk (how likely a generic AI lands here for this brief):** C1 `high` · C2 `low` · C3 `med`
> **Building:** Candidate 2 — Seongsu-dong's converted-factory heritage plus the audience's real usage context (lunch-break resets, post-office evening classes) maps directly onto an industrial-meditative language: dark pine ink, brick-clay accent, timetable designed like a departure board, and one breathing dot as the brand's still point. "Premium" is rendered through material depth, spacing discipline and precision inside this family — not through cream + serif editorial.

Notes committed at fork time:
- Fonts: Big Shoulders Display (display, condensed caps) / IBM Plex Sans (body) / IBM Plex Mono (data) / IBM Plex Sans KR (한글 glyphs)
- Palette: bg #141b17, panel #1a231d, rules #2a352e, text #e9e4d6, accent clay #c96a41, moss #7e9180, sand #d8bd8a; one inverted paper band #e9e4d6 (pricing ticket) as asymmetric color blocking
- Layout primitive: fixed left vertical rail + full-bleed butted bands; schedule table is the hero centerpiece; sharp 0px corners; rules-as-structure
- Motion vocabulary: one breathing dot (7.5s breath tempo), SVG figure line-draw on scroll, today-column highlight — no fadeInUp-on-every-section, no underline-grow nav

## Post-implementation Self-Audit

TELLS.md scanned entry-by-entry after implementation:
- Typography tells — display is Big Shoulders Display (condensed industrial), body IBM Plex Sans, data IBM Plex Mono: no negated sans, no serif-display+geometric-sans pairing. Section labels are oversized 64px+ stencil numerals fused to the heading, not 10–12px tracked eyebrows. Hero is stacked left-aligned condensed caps, not the clamp+thin-subhead+eyebrow stack. — no match
- Color tells — bg is committed pine ink #141b17 (not #000/#0a0a0a), accent is desaturated brick clay (not neon), secondary moss/sand carry data meaning; no gradients, no glassmorphism, no cream+serif editorial stamp (the single paper band is inverted color blocking inside a dark page, set in mono/condensed caps, no serif). — no match
- Layout tells — left rail + butted full-bleed bands; section order is open → timetable → teachers → ticket → map → IG, not hero→logos→features→testimonials→pricing-tiers→CTA; no bento, no 3-col icon cards (teachers are stacked horizontal rows), no max-w centered container, header is solid ink with a hard border (no backdrop blur). — no match
- Component tells — 0px corners everywhere, structural 1px solid rules in a committed hex (no rgba hairlines-everywhere, no soft shadow lifts, no hover scale). — no match
- Motion tells — reveals limited and varied (figure line-draw, row cascade in one place); nav hover is a dot + color shift, not growing underline; no count-ups, no marquee. — no match
- Copy tells — all content is concrete and local (schedule times, ₩ prices, Yeonmujang-gil address, bios with real texture); no "10x faster"/★★★★★/"trusted by" copy. — no match
- Editorial/magazine signature — not used. — no match

Hard checks:
1. Computed body background = `#141b17` (committed fork hex) ✓
2. Display font = Big Shoulders Display, loaded via Google Fonts and applied to the largest heading (`.open-h1`) ✓
3. Page structure = fixed left rail + full-bleed butted bands with timetable centerpiece — matches committed primitive ✓

> **AI-tell audit:** `PASS` — tells matched: `none`; bg `#141b17` ok; display `Big Shoulders Display` ok; primitive `left rail + full-bleed color-blocked bands, timetable-as-centerpiece` ok
