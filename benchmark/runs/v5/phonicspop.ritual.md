# PhonicsPop — skill_v5 run — commitment ritual & final audit

## Commitment ritual (emitted before any code)

> **Aesthetic direction:** cut-paper picture-book collage — Eric Carle 스타일 painted-tissue / kindergarten craft table (rejected: claymorphism toy-blob UI, swiss-international "trust" grid)
> **Display font:** Bagel Fat One (chunky Korean+Latin bubble letterforms) — **Body:** Gowun Dodum (+ Gaegu for handwritten margin notes only)
> **Color spine:** base `#FFD95A` sunny construction-paper yellow (hue ~45°) + accent `#F1553A` coral (hue ~9°); every other shade is a lightness/saturation step of these two hues (mascot illustrations carry their own paper colors as content)
> **Layout primitive:** full-bleed torn-paper panels stacked like picture-book spreads, content pinned at 1–3° rotations like a kindergarten bulletin board (lesson steps as a winding board-game trail, not a card grid)
> **Why this fits:** Korean parents vetting a phonics app for 4–7세 decide on "is this made with care for my child's age" — a hand-cut picture-book collage signals age-appropriate warmth instantly, while disciplined seams, a real dashboard preview and a fold CTA keep it credible to the paying adult.
> **Research anchors:** (1) Duolingo pressable button — depth via solid darker bottom shadow `box-shadow: 0 5px 0 <darker step>`, press = `translateY(5px)` + shadow collapse (Duolingo design system / CSS clone write-up); (2) Eric Carle painted-tissue collage — torn irregular edges between color fields, layered tissue shapes, paint-streak texture over flat fills (Carle Museum artistic process); (3) squash-and-stretch with overshoot — elastic pop-ins `cubic-bezier(0.68,-0.55,0.32,1.4)`, back-out `cubic-bezier(0.34,1.56,0.64,1)`, volume-constant press `scaleY(0.94) scaleX(1.04)` (Josh Comeau "Squash and Stretch" / Disney 12 principles)

Research sources: Duolingo button CSS clone (medium.com/@lilskyjuicebytes), Duolingo shape language (blog.duolingo.com), Carle Museum artistic process (carlemuseum.org), Josh Comeau "Squash and Stretch" (joshwcomeau.com), IxDF Disney 12 principles in UI (ixdf.org).

## Verification evidence (headless Chromium, 1440×900 and 390×844)

- computed `body` background: `rgb(255, 217, 90)` = committed `#FFD95A`
- computed `h1` font-family: `"Bagel Fat One"` (document.fonts.check → loaded); body `"Gowun Dodum"`; Gaegu loaded
- computed `body` `word-break: keep-all`, `overflow-wrap: break-word`; `h1` `text-wrap: balance`
- display-word fragmentation scan across all h1/h2/h3 word ranges at 1440px: 0 fragmented words
- primary CTA "7일 무료체험 시작하기" rect top 644 / bottom 710 → inside first 1440×900 viewport
- no horizontal overflow at 1440px or 390px (fixed a `.minutes` badge overflow at ≤560px during audit)
- interactions smoke-tested: tile sound bubble ✓, blend-to-"bat" ✓, age tile select ✓, form submit → success + confetti ✓
- reveal choreography is load-staggered (no scroll-gating): page is never blank below the fold
- dashboard chart follows dataviz specs: 18px bars, 4px rounded data-end square at baseline, single-series (no legend), today-only direct label + hover tooltips, meter track = lighter step of fill ramp; palette `#E3A400,#F1553A` passed validate_palette.js (contrast WARN relieved with visible labels)

## Final audit emit

> **AI-tell audit:** `PASS` — tells matched: `none`; bg `#FFD95A` ok; display `Bagel Fat One` ok; primitive `torn-paper picture-book panels + pinned rotated collage` ok; kr-wrap `ok`; display-wrap ok; fold-cta `ok`; anchors implemented `Duolingo pressable bottom-shadow button (0 5px 0 / translateY(5px) press), Eric Carle torn-seam SVG dividers + paint-streak & grain texture + layered cut-paper mascot SVGs, elastic overshoot pop-ins cubic-bezier(.68,-.55,.32,1.4) + back-out cubic-bezier(.34,1.56,.64,1) + squash-stretch press scaleY(.94) scaleX(1.04)`
