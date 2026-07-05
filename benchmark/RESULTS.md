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

# Benchmark results — 2026-07-06: skill_v4 (research-first) vs skill_final

`skill_v4.md` = skill_final + (1) mandatory Reference Research phase (2–4 web searches for
masters/masterworks + one pro motion technique, extracted as concrete-value anchors in a new
REQUIRED ritual slot, must ship in CSS; "offline — none" fallback keeps it benchmark-safe);
(2) Korean line-break hygiene (keep-all / overflow-wrap / text-wrap) as audit hard check #4;
(3) HSL palette discipline (one accent hue, von Restorff scarcity, no pure #000/#fff);
(4) Craft Details section (distilled from jakubkrehel/make-interfaces-feel-better).
Baseline run `final10` generated fresh — skill_final never had a full 10-brief run (only
3-brief luxury probes). Generators: Fable 5, one isolated agent per brief, v4 generators
had WebSearch (that is the treatment). Judges: 12 blind (10 pairs, A/B randomized per brief
+ 2 set-level, X/Y randomized), unblind key sealed until all verdicts returned.

## Run-level aggregates

| run | editorial | serif head | dark bg | mean tells | uniq display fonts | mean pairwise dist |
|---|---|---|---|---|---|---|
| final10 | 1/10 (dental) | 2 | 2 | 0.3 | 10 | 0.779 |
| v4 | **0/10** | 1 | 5 | **0.0** | 10 | 0.734 |

dental — the deepest editorial attractor (Song Myung ledger on #f2f4ef in final10) — holds
at zero under v4 for the first time on a style-silent brief (dark-green Aicher signage).

## Blind judgments

- Pair judges: **v4 ships 6/10** (quantdesk, chronolens, gitgrep, somnia, cargoflow,
  datasquare; final10 takes dental, phonicspop, neoncrypt, stillpoint).
  Means v4 vs final10 — craft 8.0:7.6, hierarchy 8.2:7.5, brief_fit 8.2:8.1,
  distinct 7.9:8.5, ai_look 3.0:2.8. Non-regression gate (craft/hierarchy/brief-fit must
  not regress) passes with all three up.
- Set judges split 1–1. Pro-v4: baseline repeats blueprint grammar on 2/10 tiles
  (chronolens FIG-plates + quantdesk drafting sheet), claymorphic somnia "closest to
  mass-produced AI mood". Pro-baseline: v4 converges on "dark technical-document mood"
  (matches dark_bg 2→5 and the pairwise-dist dip 0.779→0.734).
- Research anchors verifiably shape output and win judgments: v4 pages implement
  named-master techniques with concrete values (Aicher signage dental, Atkins-cyanotype
  somnia, Solari split-flap cargoflow, Bloomberg/Tufte quantdesk, Rand/Blair/UPA
  phonicspop), and pro-v4 ship reasons repeatedly credit exactly that domain fluency
  ("실제 퀀트 터미널의 문법", diegetic game-menu press page, manifest board an ops manager
  can parse).
- v4's four losses are craft-defect or conversion-shaped, not concept-shaped:
  stillpoint = broken LATIN display wrap ("STILLPOIN/T" — the kr guard covers Korean only),
  chronolens = no above-fold download CTA, gitgrep = hard-left column wasting half the
  viewport, dental = judge preferred final10's editorial-adjacent ledger (scored it
  distinct 9 / ai_look 2 — the deterministic editorial flag and judge taste can disagree
  on a well-executed page).

## Verdict

- **v4 KEPT** (deployed as `skills/frontend-design/SKILL.md`). First variant to beat the
  incumbent in blind pair review since the fork (v2 lost 2:8, v3 rejected pre-judging).
- Watch items for a future patch, each with measured evidence in this run: dark-bg
  convergence (5/10), display-type wrapping for Latin (extend the wrap guard beyond
  Korean), above-fold primary CTA on landing briefs.
- Judge materials: `shots/judge_v4_20260706/` (contact sheets, unblind_key.json,
  verdicts.json).

# Benchmark results — 2026-07-06 (second run): skill_v5 (watch-item patches) vs skill_v4

`skill_v5.md` = skill_v4 + (1) dark-panel attractor rule (dark base ONLY for products
that live in dark environments — terminals, games, night/sleep, cinema — else render the
same concept on a light/mid surface); (2) display-type wrap guard for ALL scripts
(`overflow-wrap: break-word` is body-only; headings get `overflow-wrap: normal`, make the
word fit) + audit hard check #4 extended; (3) first-viewport-is-the-sale rule
(conversion briefs: primary CTA inside 1440×900, no stranded half-canvas) as audit hard
check #5. Baseline = the existing v4 run (same briefs, same protocol). First attempt at
this run died wholesale to a session limit (~00:30 KST) — 10/10 generators relaunched
clean after reset.

## Run-level aggregates

| run | editorial | serif head | dark bg | mean tells | uniq display fonts | mean pairwise dist |
|---|---|---|---|---|---|---|
| v4 | 0/10 | 1 | 5 | 0.0 | 10 | 0.734 |
| v5 | 2/10* | 2 | **1** | 0.4 | 10 | 0.483* |

\* Both starred numbers are proxy artifacts, cross-checked against judges: the 2
"editorial" hits are a USGS map-atlas (datasquare) and Rorschach specimen plates
(somnia) — serif head + light ground trips the flag, but both WON their blind pairs
with distinct 9 / ai_look 2, i.e. not the warm-editorial stamp the flag was built to
catch. The pairwise-dist drop is the documented background-lightness saturation (9/10
light grounds); the concept spread (clay, FT broadsheet, torn-paper collage, watch
dial, ISO drafting sheet, map atlas) is judge-confirmed varied.

## Blind judgments

- Pair judges: **v5 ships 6/10** (dental, quantdesk, gitgrep, somnia, neoncrypt,
  datasquare; v4 keeps phonicspop, chronolens, cargoflow, stillpoint).
  Means v5 vs v4 — craft 8.2:7.9, hierarchy 8.2:7.7, brief_fit 8.5:8.2,
  distinct 8.3:7.8, ai_look 2.8:3.3. **v5 leads on all five** — including distinct,
  which v4 had ceded to final10.
- Set judges split 1–1, and the complaints swapped sides: the pro-v5 judge praises
  per-brief tone matching and palette spectrum; the pro-v4 judge now dings v4 itself
  for "7/10 converging on dark monospace editorial" — the exact attractor patch 1
  targeted. No judge complained about v5 sameness.
- Patch effects visible in ship reasons: dental won ON the above-fold 상담 CTA
  (patch 3 verbatim in the judge's reason); quantdesk won as a warm FT-broadsheet
  terminal over v4's "expected dark-terminal genre piece" (patch 1); zero mid-word
  display breaks in v5 (patch 2) — stillpoint still lost, but to v4's flawed
  STILLPOIN/T page on concept ("clay hero reads template-shaped, ai_look 6"), a new
  watch item (soft-3D/claymorphism pattern-matches generated landings).
- v5 losses: phonicspop (display font used down to microcopy, rough bottom spacing),
  chronolens (busy sunburst, cruder phone art), cargoflow (decorative yard graphic vs
  v4's readable stat column), stillpoint (clay = template-shaped).

## Verdict

- **v5 KEPT** (deployed as `skills/frontend-design/SKILL.md`). Second consecutive
  blind win for the tuning line: final → v4 (6/10) → v5 (6/10 vs v4, all five means up).
- All three v4 watch items measurably closed: dark_bg 5→1 with the dark-native briefs
  (neoncrypt) correctly staying dark; zero display-wrap defects; fold-CTA won a pair
  outright.
- New watch items: claymorphism/soft-3D reads as generated (stillpoint loss, ai_look 6);
  illustration quality inside strong concepts (chronolens's phone art); editorial_signature
  flag needs a concept-awareness caveat (2 false positives this run).
- Judge materials: `shots/judge_v5_20260706/`.
