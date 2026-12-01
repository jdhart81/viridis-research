# P8-T001 lab notebook (2026-12-01)

Session start 04:31 UTC. Budget 140 min.

## Plan
1. Frontier duty: test plan for M-IndependentLinks (time-boxed).
2. Main task: draft `P8.LandEquivalentRatio` and `P8.LightBudget` proposals per
   `inputs/context/STATEMENT_PROPOSAL.md`, hand-check the algebra, compile, add sanity checks.
3. Paper (no prior runs: this is the first P8 paper), run.json.

## Log
- 04:31 skeleton written.
- 04:33-04:40 frontier duty search (see below); no plan proposed.
- Drafted both proposals from STATEMENT_PROPOSAL.md. Checked all the "check before proposing"
  algebra by hand (details in each rationale .md).
- Both modules compile with `lean`. A first draft of the LightBudget negative control failed
  ("No goals": norm_num already closed it); I rewrote it with an explicit rewrite + linarith.
- `decide` cannot do ℝ arithmetic and fails on ℚ (`3/4 + 1/2 = 5/4`: Rat.decEq gets stuck).
  The real checks use norm_num/simp. In LER I added ℕ cross-multiplication mirrors checked by `decide`.
- Probes run locally against each `Statement`: simp, norm_num, norm_num [defs], aesop, decide,
  trivial, tauto, simp_all. None closed either statement (real unsolved goals, not parse errors).
- Satisfiability guard: scratch proofs of both Statements (in /tmp, outside out/, not submitted,
  NOT a claim) compiled. Tactics used: Finset.sum_le_sum + div_le_iff₀ / div_le_one / field_simp
  for LER; a `key` lemma total = 1 - tau*sigma, Real.exp_add, exp_le_one_iff, exp_le_exp and
  nlinarith for LightBudget. This should make P8-T002/T003 quick once sealed.
- References confirmed by web search: Mead & Willey 1980 (doi 10.1017/S0014479700010978),
  Monsi & Saeki 2005 translation (doi 10.1093/aob/mci052), mathlib 2020 (doi 10.1145/3372885.3373824),
  Cutting et al. 2018 (doi 10.1002/ece3.4728). I did not confirm the original 1953 German
  citation details, so I cite only the translation.
- Paper written from scratch (no prior P8 run); compiles with latexmk, no warnings.

## Open questions
- Part 1 of LER includes the trivial conjunct `∑ Y i / M i = ler s M Y` (true by rfl), because
  the brief specifies it. Justin may want to drop it at sealing.
- Part 1 of LightBudget and `total < 1` hold without the sign hypotheses. They are kept for
  uniformity, as the brief asks.
- Should a later rung add a time-integrated (area-time) LER, or a partial-cover/row light model?

## Frontier duty: M-IndependentLinks (FD5)

No plan proposed tonight. Here is why, and what a later night could do.

- Premise: an animal's success on each corridor link is independent of its success on the
  other links, so route success = product of per-link probabilities (rests under P6.SerialParallel).
- Best candidate outcome data found (not opened): Cutting et al. 2018, "Linking beaver dam
  affected flow dynamics to upstream passage of Arctic grayling", Ecology and Evolution 8(24),
  doi:10.1002/ece3.4728; data doi:10.5061/dryad.70h0b6b, mirrored on Zenodo record 5024431
  (files GraylingPassageAccepted.csv 53096 B, FishMovementAccepted.csv 7824 B;
  https://zenodo.org/api/records/5024431/files/GraylingPassageAccepted.csv/content).
  Radio-tagged grayling moving upstream through a series of beaver dams: a natural serial route.
  Second candidate: Zenodo 4635339 (Selective effects of small barriers on river-resident fish,
  7-pool cascade mesocosm, doi:10.5061/dryad.m63xsj41t). Its abstract already reports significant
  individual repeatability of passage in brown trout, so it is not a fresh test.
- Why I stopped:
  1. A test fixed in advance has to name the columns of the outcome file and the unit of
     observation (fish x dam x year, with or without repeated approaches). The proxy refused the
     paper (PMC, Wiley) and Dryad, and the Zenodo record has no README. The only way left to
     learn the layout was to open the outcome file itself, which would spoil it as unopened data.
  2. There is a design problem as well. With strictly serial links, a fish only attempts dam j+1
     after passing dam j. Conditional per-dam passage rates then multiply to the observed
     cumulative passage by the chain rule, whatever the dependence. A real test of independence
     needs a way to identify it: either (a) fish that first meet dam j from different
     starting points (tagged below dam 1 versus below dam j), comparing passage at j for fish
     that have passed earlier dams with fish that have not, or (b) fish-level random-effect
     variance in a GLMM, with the threshold fixed in advance (e.g. CONTRADICTED if the
     intraclass correlation on the logit scale exceeds 0.1 and its 95% CI excludes 0).
- Next step: on a night when the paper's methods section is reachable (PMC6308880), read the
  data description (documentation, not outcome data). Then write the plan with design (b) against
  Zenodo 5024431, with fixtures in the documented layout.

## Aristotle
None submitted yet. No prior runs, so no pending projects.
