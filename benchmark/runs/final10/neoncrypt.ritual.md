# NEON CRYPT — commitment ritual + final audit

## Commitment ritual (emitted before any code was written)

> **Aesthetic direction:** Game-UI / CRT dungeon-crawler — pixel HUD, bitmap type, 16-color palette, dithered depth (rejected: editorial/magazine spread, dark-neon glassmorphism startup page)
> **Display font:** Jacquard 12 (pixel blackletter) — **Body:** VT323 (terminal bitmap; HUD numerals: Silkscreen)
> **Color spine:** base `#140c1c` + accent `#d04648` (DawnBringer-16 pixel palette — gold `#dad45e` / cyan `#6dc2ca` / green `#6daa2c` used as item-rarity data colors; no gradients, no glassmorphism, no single-neon-on-black)
> **Layout primitive:** a vertical dungeon descent — each section is a numbered FLOOR separated by "STAIRS DOWN" hazard-stripe dividers, tracked by a fixed HUD top bar and a right-edge depth rail
> **Why this fits:** the page sells a pixel-art roguelike to people who already love roguelikes, so the site behaves like the game itself — descending floors, rarity-colored items, permadeath jokes — instead of describing it like a SaaS product.

## Final audit (emitted after implementation + computed-style verification)

> **AI-tell audit:** PASS — tells matched: none; bg `#140c1c` ok (computed body background rgb(20, 12, 28)); display `Jacquard 12` ok (computed font-family on `h1`, font confirmed loaded via `document.fonts.check`); primitive `numbered dungeon floors with stairs-down dividers + fixed HUD top bar and depth rail` ok (5 floor sections, 4 stairs dividers, HUD + rail present)

Verification notes (headless Chrome + Playwright CDP, 2026-07-06):
- body background-color computed = rgb(20, 12, 28) = committed `#140c1c`
- h1 computed font-family = "Jacquard 12", VT323, monospace; Jacquard 12 / VT323 / Silkscreen all loaded
- structure = surface / footage / features / wishlist / press floors + 4 hazard-stripe stair dividers + fixed HUD + right depth rail
- 0 elements with border-radius, 0 elements with blur/backdrop-filter anywhere on the page
- 92 relic codex slots (12 identified w/ tooltips), 118-pixel box-shadow skull, 3 GIF placeholders, 4 press-kit files
- screenshots checked at 1440px and 420px; one real bug found and fixed during audit (pixel-art renderer shrank its container, spilling icons over feature headings — renderer now draws on a px-sized child)
