# NEON CRYPT — commitment ritual & final audit

## Commitment ritual (emitted before writing any code)

> **Aesthetic direction:** game-UI / 1-bit pixel crypt — a press page that behaves like the game's own title screen and dungeon (rejected: cyberpunk terminal neon-on-black, editorial magazine)
> **Display font:** Jacquard 12 (pixel blackletter) — **Body:** VT323 (terminal bitmap mono), HUD/labels: Silkscreen (NOT Inter/Geist/etc.; NOT a serif-display + geometric-sans pairing)
> **Color spine:** base `#160f26` (violet ink, hue 258 — every midtone is a lightness/saturation shift of this hue: `#100b1d → #3b2f66 → #8d81b8 → #d9d2ef`) + accent `#4ef08a` (spectral green, kept under ~10%: wishlist CTAs, cursor blinks, skull eyes, torch flame, legendary rarity)
> **Layout primitive:** vertical dungeon descent — sections are crypt floors B0–B4 inside a persistent game-HUD frame (bezel + HP/DEPTH/GOLD bar), joined by ordered-Bayer dither "stairs" bands; scrolling updates the depth meter and gold counter
> **Why this fits:** hardcore roguelike players and games press read authentic game-UI vocabulary (inventory grids, cursor menus, HUD meters, CRT phosphor) instantly — a page that *behaves* like the game proves the aesthetic instead of describing it, and the press kit gets the DOS-directory treatment the audience will screenshot.
> **Research anchors:**
> 1. Lucas Pope / *Return of the Obra Dinn* — ordered Bayer-matrix dithering (game uses an 8×8 Bayer + 128×128 blue noise; here a 4×4 Bayer threshold matrix `[[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]]` rendered as tiling SVG tiles at densities 1/2/4/8/12 of 16) → descent bands, GIF-placeholder static, hoard band, body wall grain. (dukope.com devlogs; PlayStation Blog interview)
> 2. Classic CSS sprite-sheet technique — ALL motion uses `steps()` hard cuts (`steps(1)` frame swaps for skull/torch/blink, `steps(3)` entrances, `steps(4–6)` static), zero smooth easing curves anywhere, `image-rendering: pixelated`. (kirupa.com / Treehouse sprite-sheet `steps()` articles)
> 3. CRT emulation — 1px-on-3px `repeating-linear-gradient` scanlines at `rgba(5,3,10,.16)` + radial vignette + phosphor-bloom `text-shadow: 0 0 6px / 0 0 22px` reserved for accent glyphs. (CSS CRT-monitor technique articles)
> 4. presskit.gg field guides — press kit block ordered Overview → Assets → Links → Contact; one primary CTA (Wishlist); key art note that press assets match the Steam capsules.

## Post-implementation self-audit (browser-verified, headless Chromium)

Measured with Playwright against the shipped file: computed `body` background `rgb(22,15,38)` = committed `#160f26`; computed font on the largest heading `"Jacquard 12", cursive` with Jacquard 12 / Silkscreen / VT323 all in `document.fonts` as loaded; page structure = HUD frame + floors B0–B4 + dither descent bands, depth/gold HUD updates on scroll, gallery/menu/codex interactions verified; `border-radius: 0px` on every panel/button/slot; no horizontal overflow at 1440px or 390px (grid `minmax(0,1fr)` + `table-layout:fixed` fixes applied after probe). No Korean copy on the page.

> **AI-tell audit:** `PASS` — tells matched: `none` (dark-bg-plus-neon adjacency deliberately broken: hued violet base #160f26, lavender text #d9d2ef, accent scarce; no banned fonts, no glassmorphism, no bento/3-col features, no smooth fadeInUp — steps() only); bg `#160f26` ok; display `Jacquard 12` ok; primitive `dungeon-descent floors in persistent game-HUD frame with Bayer-dither stairs` ok; kr-wrap `n/a`; anchors implemented `Obra Dinn 4×4 Bayer dither tiles · steps()-only motion vocabulary · CRT scanlines + phosphor bloom · presskit.gg Overview→Assets→Links→Contact`
