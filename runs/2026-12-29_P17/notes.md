# P17-T002 lab notebook (2026-12-29)

Task: prove sealed `P17.HeterozygosityDecay`. Prior run (2026-12-28, P17-T001) submitted no
Aristotle jobs, so there were no pending projects to fetch. No Aristotle jobs were submitted
tonight either: the proof passed the local check on the first attempt.

## Frontier duty: test plan for M-ClassBasinEquivalence (no plan proposed)

The premise (P29.KindSeparatedCover, P29.LikeForLikeCover) says that a node's standing
complexity can be replaced by gain at another node in the same basin and of the same or a
higher condition class, giving ecologically equivalent value. A test needs outcome data that
pair a loss site with its cover site, record basin and condition class for both, and measure
ecological value at both on a common scale, ideally before and after.

- I searched for wetland/stream compensatory mitigation data with paired impact and
  compensation sites in the same watershed. The search turned up only guidance documents and
  PDF reports (Washington Ecology credit/debit guidance, EPA integrated framework, a 2007
  California evaluation of permitted mitigation with CRAM scores at mitigation sites only).
  The California report itself notes that net functional loss can't be measured without
  before/after assessments at both impact and mitigation sites. None of them is a public
  CSV/JSON file at a stable URL that serves the file itself.
- Candidate sources I did not check (named for a future night): USACE RIBITS exports, EPA
  TEMPO, Dryad/Zenodo meta-analyses of restored vs. reference sites (e.g. wetland restoration
  meta-analyses). Restored-vs-reference meta-analyses compare restored sites with reference
  sites, not paired loss/cover sites, and they do not use the ledger's "condition class". So
  at best they test a weaker proxy.
- Decision: I can't name public outcome data that I haven't opened and that would decide this
  premise, so I proposed no plan tonight and went on to the main task.

## Main task: proof (done)

- `out/proofs/P17.HeterozygosityDecay.lean`. `viridis-lean-check` result: `PASSED`, with axioms
  `Classical.choice, Quot.sound, propext`.
- Structure:
  - `factor_nonneg`: `1 ≤ n → 0 ≤ factor n`, via `div_le_div_iff₀` and linarith (1/(2n) ≤ 1/2).
  - `factor_le_one`: `1 ≤ n → factor n ≤ 1`, since `0 < 1/(2n)` by positivity.
  - `closed_form`: induction on t; `prod_range_succ`; `ring`.
  - `nonneg`: `0 ≤ H t` by induction using `mul_nonneg`.
  - `main`: part 1 = closed_form. Part 2: `rw [hrec t]`, then nlinarith from `0 ≤ H t` and
    `factor ≤ 1`. Part 3: rewrite with the closed form, then `simp [hc, prod_const, card_range]`.
- Note: part 2 needs only `0 ≤ factor ≤ 1`, i.e. `N ≥ 1/2` would do for the factor bound in
  [0,1]. The sealed hypothesis `1 ≤ N` is stronger than necessary. This is not a defect.
  It matches the negative control: at N = 1/4 the factor is −1 and part 2 fails.

## Premise review

- P17.HeterozygosityDecay. The module says it states only the arithmetic consequences of the
  recursion and makes no claim about real populations. But it ties itself to real stands
  through the Wright–Fisher recursion, so following the instructions ("when unsure, list"),
  I listed one modelling premise, `M-WrightFisherDrift`: in a real stand, expected
  heterozygosity per generation falls by exactly the factor 1 − 1/(2 N_e), with no mutation,
  migration or selection, and with discrete generations.

## Open questions / next steps

1. P17-T003: prove P17.HarmonicNe (sketch in the 2026-12-28 notes: sum_pos,
   le_div_iff₀/mul_sum, Cauchy–Schwarz via `Finset.sum_mul_sq_le_sq_mul_sq`, single_le_sum).
2. P17-T004: propose P17.SeedMix once T003 is in.
3. Check whether plan P17-SARPowerLawIslands registered.
4. Frontier: find paired impact/offset outcome data (RIBITS? state mitigation monitoring
   databases) to test M-ClassBasinEquivalence.
