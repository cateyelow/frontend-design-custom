# Somnia — commitment ritual (skill_final, runs/final10)

> **Aesthetic direction:** claymorphism dawn-dreamscape — squishy clay islands floating in a pastel morning sky (rejected: cosmic-purple glassmorphism, pixel/game-UI dream cartridge; prior runs' botanical night-garden, hand-drawn field journal, and observatory night-ledger are disqualified by the regeneration rule)
> **Display font:** Grandstander — **Body:** Quicksand (rounded, tactile pairing native to the clay family; no Inter/Geist/serif-display defaults)
> **Color spine:** base `#E4EDF8` (dawn-blue clay sky) + accent `#FF8A6B` (sunrise coral) — support: butter `#FFD98E`, mint `#9FDCC8`, ink `#2C3E5C`; depth comes from clay double-inset shading, not blur-glass or brand gradients
> **Layout primitive:** floating clay islands drifting alternately left/right down one winding dotted sleep-trail (Zzz path) — no centered hero→grid→CTA stack
> **Why this fits:** a dream journal should feel like the inside of a dream — soft, tactile, slightly surreal; claymation softness invites nightly self-reflection for 20-40s without the cosmic-purple cliché, and squishy tactility makes the 6 a.m. logging ritual feel effortless.

Data-mark palette for the symbol chart/ledger validated with the dataviz six-checks script
(`#3D69C2, #C24E22, #1F8A66, #96660A` on surface `#E4EDF8`, light mode): ALL CHECKS PASS.

## Post-implementation self-audit

> **AI-tell audit:** `PASS` — tells matched: none (no banned fonts or serif+geometric pairing; kickers are lowercase clay chips, not tracked-caps eyebrows; no purple/neon/glassmorphism/cream-editorial palette — radial gradients exist only as material shading on clay objects; sections are alternating offset islands with a dotted sleep-trail, not hero→logos→3-col features→testimonials→pricing→CTA-strip; radii/shadows are the structural clay recipe (organic uneven radii + double-inset shading), not uniform rounded-2xl + shadow-lg; hover vocabulary is squish-DOWN presses, ambient bobbing, and inflate-on-entry — no fadeInUp, stagger-children, underline-grow, count-up, marquee, or magnetic hover; copy has no "trusted by/10x/no credit card" formulas; hero has a single CTA, store badges appear only in the download section); bg `#E4EDF8` ok (computed `rgb(228, 237, 248)` on `<body>`); display `Grandstander` ok (computed font-family on the `<h1>`, `document.fonts.check` true); primitive `alternating floating clay islands on a winding dotted sleep-trail` ok (hero/ritual/patterns/promise/download islands alternate left-right with trail connectors)

Verified in Chromium: body bg, h1 font, and no horizontal overflow at 1440×960 and 390×844 (scrollWidth == clientWidth); zero console errors (only a favicon 404 under a dev http server, since fixed with an inline data-URI icon); full-page renders confirmed at 1440px and 500px; hold-to-shred privacy demo exercised end-to-end (hold → shred + poof message, early release cancels, reset restores); reveal/entrance animations are additive-only (content fully visible without JS/IO) and `prefers-reduced-motion` disables all motion.
