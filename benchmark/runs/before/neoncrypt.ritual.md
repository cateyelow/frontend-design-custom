# Commitment ritual — NEON CRYPT (skill_before.md)

> **Aesthetic direction:** Game-UI / CRT pixel-dungeon — the press page plays like the game itself (rejected: `cyberpunk/terminal`, `neo-brutalism`)
> **Display font:** Press Start 2P — **Body:** VT323 (both bitmap-native; no banned sans, no serif-display + geometric-sans pairing)
> **Color spine:** base `#140d26` deep-void violet + accent `#54ff9f` crypt-green — with `#ff4f9a` magenta, `#ffd23e` gold, `#5ab9ff` blue reserved as relic-rarity *data* colors (a multi-accent pixel palette, NOT pure-black + white + single neon; no gradients, no glassmorphism)
> **Layout primitive:** the page IS the dungeon — you descend numbered basement floors (B1 GAMEPLAY → B4 PRESS KIT) separated by dithered strata, tracked by a persistent HUD bar (HP / gold / live depth meter) and a fixed floor-elevator rail
> **Why this fits:** the audience is hardcore roguelike players and games press — people who already read HUDs, tooltips and fact sheets fluently — so selling a pixel roguelike works best when the landing page itself behaves like a run: title screen, floors, loot tooltips, permadeath jokes, and a press kit presented as a legendary drop.

## Post-implementation self-audit

> **AI-tell audit:** PASS — tells matched: none
>
> Checked against the catalogue: bitmap font pair (not the banned sans/serif sets); no tracked-caps eyebrows (section labels are game frames like `== FLOOR B2 ==` at body scale); multi-accent violet base, no gradient brand colors, no backdrop-blur anywhere; sticky element is a solid-color game HUD with hard pixel borders (not a blur header); hero is an arcade title screen (single CTA + plain text press-kit link — no ghost-button pair, no logo strip); features are full-bleed selectable menu rows with `>` cursor (not a 3-col icon card grid); relics shown as an inventory grid with tooltips (not bento); 0px radii, hard-edged borders/shadows only; motion is steps() flicker/bob/blink (no fadeInUp/stagger/count-up/marquee); copy contains no "10x faster / trusted by / no credit card" patterns.
