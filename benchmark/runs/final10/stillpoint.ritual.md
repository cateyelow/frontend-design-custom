# Stillpoint — Commitment Ritual & Final Audit

## Commitment ritual (emitted before any code)

> **Aesthetic direction:** flat poster color-blocking — full-bleed matte color panels butted edge-to-edge, hard 2px rules, zero border-radius, zero shadows (rejected: hand-drawn/wobbly zine, dense monospace timetable UI)
> **Display font:** Hahmlet — **Body:** Gowun Dodum (both Korean-native Google Fonts; site is written in Korean for the actual audience — 성수동 25–40 직장인)
> **Color spine:** base `#C3CDB6` (pale sage) + accent `#E0633C` (persimmon), with deep pine `#1F3A2D` panels and sand `#E3B458` as a third data color
> **Layout primitive:** stacked full-bleed color panels, each section a numbered flat field with a left kicker rail; the schedule is a color-as-data grid where class type = chip color
> **Why this fits:** a max-8-person studio sells calm scarcity to screen-tired office workers — big flat fields of muted color, one slow breathing circle, and a dense legible timetable do that without any startup-landing grammar.

## Final audit (hard checks measured in a real browser via computed styles)

- Computed `body` background: `#C3CDB6` — equals committed base hex
- Computed font on largest heading (`.hero h1`): `Hahmlet, serif`; `document.fonts.check('700 32px Hahmlet')` → true
- Section panel backgrounds: hero `sage` → schedule `#1F3A2D` → teachers `#D9DFCA` → pricing `#E0633C` → location `sage` → footer `#1F3A2D` (stacked full-bleed panels, as committed)
- Border-radius across components: `{0px}` only (breath circle is a deliberate geometric circle); box-shadows: 0; backdrop-filter: 0; gradients: 0
- Today-column highlight JS active (6 cells + 오늘 badge); 3 teacher rows; schedule table present; 2 Instagram links; no horizontal page scroll (wide table scrolls inside its own container — verified at 500px mobile render)

> **AI-tell audit:** PASS — tells matched: none; bg `#C3CDB6` ok; display `Hahmlet` ok; primitive `stacked full-bleed color panels with numbered kicker rail` ok
