# gitgrep — commitment ritual & audit (skill_v4)

## Commitment ritual

> **Aesthetic direction:** line-printer greenbar printout — the docs as a fanfold machine-room report (rejected: dark cyberpunk terminal, editorial docs-site minimalism)
> **Display font:** Martian Mono — **Body:** IBM Plex Mono
> **Color spine:** base `#f3f7ee` greenbar paper + accent `#b23a24` red-ribbon ink (band `#e4eeda`, ink `#1f2a20` — every shade derived from one green hue family; red ribbon is the single accent)
> **Layout primitive:** full-bleed continuous fanfold — sprocket-hole tractor strips down both edges, each section a numbered page separated by full-width perforation rules
> **Why this fits:** senior developers querying code history get the ur-artifact of code history itself — the 132-column line-printer report their repo's ancestors were debugged on.
> **Research anchors:** ① greenbar spec: ½″ bars = exactly 3 lines @ 6 LPI, 132 col @ 10 CPI, tractor holes both edges (pdp8online.com, righto.com) → bands = 3 × 24px line-height (72px), 48px (½″) hole pitch; ② IBM 1403 prints whole lines at once, 600 LPM (Wikipedia) → output reveals per-line, instant, `steps(1,end)`, zero fades; ③ CSS-Tricks typewriter: width 0→58ch `steps(58,end)` + border-right caret `blink .75s step-end infinite`; ④ 1403 overstrike/double-strike bold → headings emboldened with `text-shadow: .6px 0 currentColor`.

Research sources: https://www.pdp8online.com/images/greenbar.shtml · http://www.righto.com/2019/01/accounting-machines-ibm-1403-and-why.html · https://en.wikipedia.org/wiki/IBM_1403 · https://css-tricks.com/snippets/css/typewriter-effect/

## Post-implementation self-audit (hard checks verified via headless + headed Chromium, computed styles)

1. Computed body `background-color` = `rgb(243, 247, 238)` = committed `#f3f7ee` — PASS
2. Computed `font-family` on largest heading (`h1.banner`) = `"Martian Mono", monospace`, `document.fonts.check` true — PASS
3. Structure = committed primitive: full-bleed fanfold, 2 sprocket strips, 5 perforation page breaks (PAGE 001–005), no hero→cards→testimonials→CTA — PASS
4. No Korean copy — n/a

> **AI-tell audit:** PASS — tells matched: none; bg `#f3f7ee` ok; display `Martian Mono` ok; primitive `full-bleed fanfold printout with sprocket strips + perforation page breaks` ok; kr-wrap n/a; anchors implemented `½″ greenbar bands = 3×24px lines (--band-h:72px); 48px tractor-hole pitch strips; per-line instant line-print reveal (cascade-held, zero fades); typing 0→58ch steps(58,end) + .75s step-end caret; double-strike text-shadow .6px`
