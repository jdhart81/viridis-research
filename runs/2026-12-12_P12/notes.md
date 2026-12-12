# P12-T002 lab notebook (2026-12-12)

Task: prove sealed `P12.StoichiometricCeiling`.

## Start of session
- Prior run 2026-12-03_P12 (P12-T001) used no Aristotle; no pending project IDs to fetch.
- Aristotle not used tonight (no project IDs).

## Main task
- Read sealed module (sha256 as in prompt). Proof written directly following the T001 sketch:
  part 1 from `min_le_right`/`min_le_left`; part 2 lower bound from `min_le_min` with
  `r*N <= r*(N+d)` (nlinarith from `0 <= r*d`), upper bound by case split `le_total Cpot (r*N)`;
  part 3 both minima are the second argument (`min_eq_right`), then `ring`; part 4 both are
  `Cpot` (`min_eq_left`).
- `viridis-lean-check out/proofs/P12.StoichiometricCeiling.lean P12.StoichiometricCeiling`:
  PASSED (preview), axioms propext, Classical.choice, Quot.sound. First attempt.
- Note: hypotheses `0 <= N`, `0 <= Cpot` are unused by the proof; `0 < r` could be weakened
  to `0 <= r`. The statement is therefore slightly stronger than it looks; nothing depends on it.

## Frontier duty: test plan for M-Nucleation (P12-NucleationIslandSize)
- Dryad is still refused by the proxy (curl to datadryad.org API: no connection). Zenodo is reachable.
- Searched Zenodo metadata for applied nucleation / tree islands. Found the Holl/Zahawi Costa Rica
  mirrors (CC0): 4731126 (tree recruits 2007-2013, island sizes S/M/L), 4731096 (canopy cover
  2019, 926 bytes, too small for island-level), 4731132 (planted trees), 5766136 (recruit demography).
- Read only the metadata of 4731096 and 4731126 and the ReadMe of 4731126 (column definitions).
  **No outcome data file was downloaded or opened.**
- Test: under G = -dmu n + a sigma n^(2/3), the per-tree drive -dG/dn increases with n, so large
  islands must show per-capita growth at least as high as small islands at the same site. Metric:
  ln((alive_2013+.5)/(alive_2007+.5)) for recruits in island-treatment quadrats, per site x size;
  paired D = g_L - g_S. CONTRADICTED if median D <= 0; SUPPORTED if median > 0 and exact one-sided
  Wilcoxon p < 0.05; NOT_SUPPORTED otherwise; NOT_ESTIMABLE if < 6 paired sites or unparseable.
- Fixtures (made up, generator in /tmp, not in out/): supported -> SUPPORTED (10 sites, median D
  1.36, p 0.001); contradicted -> CONTRADICTED (median D -1.31). Checked locally.
- Caveats: recruits are a proxy for the cluster (planted trees not in file); bird perch attraction
  also scales with size, so SUPPORTED does not single out nucleation; FQ coding of interior vs
  adjacent quadrats unknown, so all island-treatment quadrats are pooled per size; Isz presumed
  filled for adjacent quadrats too (if not, those rows are dropped). Prior knowledge: the 2013
  paper reports higher recruit density in large islands, but not net change over time.

## Paper
- Extended the 2026-12-03 paper: retitled, new abstract and intro, Lean proof subsection with
  listing, unused-hypothesis remark, worked-example table, nucleation plan section (corridor plan
  kept as previous-version paragraph), limitations (M-FixedCN, M-LiebigMin, retention), changelog.
- Added refs zahawi2013nucleation, holl2020nucleation (metadata confirmed via Crossref; note
  Crossref gives issued year 2012 for Zahawi et al. online-first, the volume is 2013).
- latexmk -pdf compiles cleanly in a temp copy (no LaTeX warnings).

## Open questions
- Should the sealed hypotheses 0 <= N, 0 <= Cpot (unused by the proof) stay? Harmless; they
  narrow the statement to the physical domain.

## Next steps
- P12-T003: prove P12.PoolStoichiometry (hints in run.json next_steps).
- P12-T004: propose DeliveryNetBenefit (see inputs/context/EXTENSION.md); it can reuse part 2
  of this statement (marginal gain <= r*d) with a retention fraction.
