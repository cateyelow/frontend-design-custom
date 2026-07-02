# Somnia — commitment ritual (skill_before)

> **Aesthetic direction:** hand-inked nocturnal field journal (hand-drawn/wobbly family — SVG jitter filters, stitched thread, marginalia) (rejected: dreamy purple glassmorphism, editorial serif magazine)
> **Display font:** Fredericka the Great — **Body:** Alegreya (Caveat strictly as marginalia accent)
> **Color spine:** base `#111B33` midnight ink + accent `#F0B95A` lantern amber (support: `#E9E2CF` moon-paper, `#8FB3A9` sage, `#B05442` wax-seal red)
> **Layout primitive:** one continuous stitched ink thread running down the page with journal entries pinned at alternating margins
> **Why this fits:** a dream journal for self-reflective 20–40s should feel like a private notebook kept by candlelight — imperfect, intimate, hand-inked — not a SaaS dashboard.

## Post-implementation self-audit

> **AI-tell audit:** `PASS` — tells matched: none (nav underline grow-from-left was caught during audit and replaced with an instant pen-strike reveal; no banned fonts, no tracked-caps eyebrows, no glassmorphism/neon/gradient spine, no bento/3-col/testimonial section formula, no rounded-2xl or soft shadows, no fadeInUp/count-up/marquee motion)

Verified headless (Chromium): renders at 1440px and 375px, no horizontal scroll at either width, zero console errors, reveal animations JS-gated with `prefers-reduced-motion` fallback.
