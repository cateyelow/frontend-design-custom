# frontend-design skill benchmark

Measures whether the skill actually produces *diverse, non-default* designs, instead of
stamping the same aesthetic (historically: warm editorial) on every brief.

## Layout
- `briefs.json` — 10 fixed style-silent briefs (no aesthetic words). Do not add style hints.
- `skill_before.md` / `skill_after.md` — the two skill variants under test (A/B: only variable).
- `TELLS.md` — audit-time AI-tell catalogue referenced by skill_after.
- `runs/<run>/<id>.html` — generated single-file pages (+ `<id>.ritual.md` self-declared direction).
- `shots/<run>/<id>.png` — 1440×900 viewport screenshots.
- `metrics/<run>/<id>.json` — per-page deterministic metrics.

## Protocol
1. Generate: one agent per brief, prompt = "follow <skill file> exactly + brief only",
   model held constant across runs. Output to `runs/<run>/`.
2. `scripts/render_metrics.py <run>` — renders via the shared Chrome (CDP :9222),
   extracts computed styles + pixel stats.
3. `scripts/aggregate.py <run> [<run2>]` — set-level scores.
4. Blinded judge pass (LLM): pairs of screenshots in random order, rubric scoring,
   judge never told which is before/after.

## Headline metrics
- `editorial_signature` share: serif display ≥44px AND warm-neutral/off-white bg (deterministic
  proxy for the "warm editorial" stamp). Target: ≤1/10.
- `unique_display_fonts`: distinct display font families across the 10 pages. Target: ≥7.
- `mean_pairwise_visual_dist`: 1−cosine of 4×4×4 RGB screenshot histograms. Higher = set looks
  more varied. Interpret alongside, not instead of, the label metrics.
- `mean_tells`: average AI-tell hits per page (CSS/DOM scan). Target: <1.
- Blinded judge: craft/hierarchy/brief-fit must NOT regress vs before (diversity that trashes
  quality is a loss).

Caveat: pixel/CSS heuristics are proxies. Always eyeball `shots/` before trusting a number.
The 4×4×4 histogram saturates on background lightness — two very different designs on
near-white grounds read as distance ≈0. Use it for twin detection, not as sole diversity proof.

## Results (2026-07-02, Fable 5 generators, 12 blind judges)

Variants tested: `skill_before` (deployed fork), `skill_after` (v2: deterministic
name-letter style roll), `skill_v3` (3-candidate fork + fit scoring), `skill_final`
(before + surgical additions — deployed).

- BEFORE vs v2 blind judges: BEFORE wins 8/10 ship, both set judges hire BEFORE
  (craft 7.9:7.5, fit 8.5:7.3, distinct 8.0:6.6, ai-look 3.5:5.6). Forced families
  fight the domain; judges call rotated-slab brutalism "the most common AI-distinctive
  template". v2 REJECTED.
- v3 (free choice + forced 3-candidate fork): style-silent set collapses into the
  ink-paper/ledger supercluster (4/5 paper pages, within-set dist 0.378 vs before 0.605,
  editorial 2/5). v3 REJECTED.
- Measured model-level facts: same-brief cross-model distance ≈0.16 (style is locked by
  the brief, not the model/skill); luxury adjectives pull 3/3 to serif and 1/3 to full
  warm-editorial under skill_before; the ink-paper/ledger motif is the deepest attractor
  and survives every variant.
- What measurably worked → merged into `skill_final` and deployed to
  `skills/frontend-design/SKILL.md`:
  1. adjective guard ("premium/고급 = quality demand, not a style") — luxury probes
     editorial 1/3 → 0/3, tells → 0;
  2. audit hard checks (computed bg == committed hex, display font applied, primitive
     followed) — catches the declared-dark-but-ivory-body slippage that produced the
     editorial hit;
  3. regeneration rule (same product again → previous family disqualified) — targets
     regen sameness; not measurable with isolated generators, logically safe.
- Mode collapse is a model property: skills relocate and soften it, they don't remove it.
  Judges prefer domain-native concepts (man-page for a CLI, terminal for traders) over
  forced variety — diversity mechanisms must preserve brief-fit to survive blind review.
