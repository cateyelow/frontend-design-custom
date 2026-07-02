# Benchmark results — 2026-07-02

Generators: Fable 5 (one isolated agent per brief, prompt = "follow <skill file> exactly" + brief only).
Judges: 12 blind agents (10 pairs + 2 set-level), condition labels anonymized, A/B order alternated per brief.

## Run-level aggregates (10 style-silent briefs)

| run | skill | editorial | serif head | dark bg | mean tells | uniq display fonts | mean pairwise dist |
|---|---|---|---|---|---|---|---|
| before | skill_before (deployed fork) | 1/10 | 1 | 5 | 0.4 | 10 | 0.489 |
| before_opus | skill_before, Opus 4.6 generators | 0/10 | — | — | 0.6 | — | 0.501 |
| after | skill_after (v2 forced roll) | 0/10 | 0 | 3 | 0.5 | 7 | 0.598 |
| v3 (5 briefs) | skill_v3 (3-candidate fork) | 2/5 | 4/5 | 1/5 | 0.0 | 4/5 uniq (Hahmlet ×2) | 0.378 (before same-5: 0.605) |

Cross-model same-brief distance (before vs before_opus): mean 0.160 vs 0.504 for different briefs
→ style is locked by the brief text, not by model or skill ("prior lock").

Same-brief distance before→after(v2): mean 0.405 (5 briefs ≈0.00 — histogram saturates on bg lightness).
Same-brief distance before→v3: gitgrep 0.999, quantdesk 0.998, datasquare 0.106, dental 0.003, somnia 0.001.

## Blind pair judgments — before vs v2 (ship / craft / fit / distinct / ai-look, ai lower=better)

A/B assignment key (which condition was shown as "A"): cargoflow=after, chronolens=before,
datasquare=after, dental=before, gitgrep=after, neoncrypt=before, phonicspop=after,
quantdesk=before, somnia=after, stillpoint=before.

| brief | winner | before c/f/d/ai | after c/f/d/ai |
|---|---|---|---|
| cargoflow | before | 8/9/9/4 | 8/7/8/5 |
| chronolens | before | 9/9/8/4 | 7/6/7/6 |
| datasquare | before | 8/9/7/3 | 7/5/7/7 |
| dental | before | 8/9/9/3 | 7/7/4/7 |
| gitgrep | before | 8/9/9/3 | 8/7/6/6 |
| neoncrypt | **after** | 7/7/8/4 | 8/9/7/3 |
| phonicspop | **after** | 7/8/6/5 | 8/9/8/4 |
| quantdesk | before | 9/9/6/3 | 8/7/8/5 |
| somnia | before | 7/8/9/3 | 8/9/8/6 |
| stillpoint | before | 8/8/9/3 | 6/7/3/7 |

**Totals: before 8 ship wins, means before 7.9/8.5/8.0/3.5 vs after 7.5/7.3/6.6/5.6.**
Set judges (contact sheets X=before, Y=after, opposite viewing order): both hire X;
variety 8:6 and 7:6, craft 8:7 both, ai-look 5:7 and 5:6.

## Luxury-adjective probes (brief + "고급스럽고 세련된 프리미엄" / "premium, refined and sophisticated")

| run | skill | editorial | serif head | outcome |
|---|---|---|---|---|
| probe_lux | before | 1/3 (dental: ivory body despite dark ritual) | 3/3 | adjectives pull to serif/refined |
| probe_lux_v3 | v3 | 0/3 | 2/3 | guard works; designs ≈ pixel-identical to before probes (lux attractor is model-deep) |
| probe_lux_final | **final (deployed)** | **0/3** | 1/3 | **guard + hard checks hold; tells 0/3** |

## Verdict

- v2 (deterministic name-letter roll): diversity metrics win, blind judges reject 8:2 — forced
  families fight the domain. REJECTED.
- v3 (3-candidate fork + fit scoring): free choice recollapses into the ink-paper/ledger
  supercluster (4/5 paper pages, within-set distance 0.378 < 0.605). REJECTED.
- final = before + adjective guard + regeneration rule + audit hard checks → DEPLOYED to
  `skills/frontend-design/SKILL.md`. Snapshots of every variant: `skill_before.md`,
  `skill_after.md`, `skill_v3.md`, `skill_final.md`.
