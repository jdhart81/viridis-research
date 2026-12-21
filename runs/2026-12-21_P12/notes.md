# P12-T003 lab notebook (2026-12-21)

Task: prove sealed `P12.PoolStoichiometry`.

## Start of session
- Prior runs 2026-12-03_P12 and 2026-12-12_P12 used no Aristotle; no pending project IDs.
- Aristotle not used tonight.

## Main task
- Proof written directly: bound by `Finset.mul_sum` + `Finset.sum_le_sum` with
  `mul_le_mul_of_nonneg_right`; nonnegativity by `Finset.sum_nonneg`/`mul_nonneg`.
  Transfer: `Finset.sum_sub_distrib`, rewrite each summand difference as
  `(if i = hi then r hi * δ else 0) - (if i = lo then r lo * δ else 0)` (case split,
  `Function.update_apply`), then `Finset.sum_ite_eq'` twice and `ring`.
- `viridis-lean-check`: PASSED (preview) on first attempt; axioms propext, Classical.choice, Quot.sound.
- Hypothesis use (by hand): all hypotheses needed. lo = hi: second update overwrites, change
  r_lo*delta not 0. hi not in s: change -r_lo*delta. N_i >= 0: sealed negative control.

## Premise review
- New premise M-PoolFixedCN (modelling): a pool receiving nitrogen holds it at its existing C:N
  ratio. Related to, but distinct from, M-FixedCN (new biomass ratio) from P12.StoichiometricCeiling.

## Registered plan run: P11-LinearEmissionFactorCEMS
- Copied code/test_linear_factor.py unchanged (sha256 8035...2b83 matches REGISTRATION.json). Plan has no data/ dir.
- Download from https://zenodo.org/api/records/15047648/files/emissions-daily-2020-in.csv/content:
  first attempt truncated (curl 18, 9128708 of 10642770 bytes). Resumed with `curl -C -`; final file
  10642770 bytes, MD5 8c2c9165fb2c719d87357d8deff89872 = Zenodo-published checksum.
  SHA-256 dfca79c474d11fd51a868951a0ce3090d2e9ee91a70064d9e66674204e584b4b (in data_pins.json).
- Ran `python3 code/test_linear_factor.py` from out/ with empty results/: verdict CONTRADICTED.
  54 eligible units of 107, median b = 0.898983, IQR 0.799-0.934, share |b-1|<=0.10 = 0.481.
  Contradiction triggered by |median-1| = 0.101 > 0.10 (narrow). Re-run in clean copy: byte-identical.
- No change to the analysis.

## Paper
- Extended 2026-12-12 paper: retitled, pool proof subsection with listing, hypothesis-use remarks,
  pool worked example table, prereg run section, limitations (bookkeeping, M-PoolFixedCN), changelog.
  Condensed the ceiling section and earlier plan descriptions. Added ref fitzgerald2025campd
  (metadata from Zenodo API). latexmk -pdf compiles cleanly in a temp copy.

## Open questions
- Is the 0.10 tolerance too tight given daily aggregation? Not for this run to decide; verdict reported as given.

## Next steps
- P12-T004: propose P12.DeliveryNetBenefit (inputs/context/EXTENSION.md).
- Possible test plan for M-FixedCN / M-PoolFixedCN using fertilisation experiments with tissue C:N.
