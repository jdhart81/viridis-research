# P13-T003 lab notebook (2026-12-23)

140-minute budget. Task: prove sealed `P13.ProportionalShare` (sha256 1e3b491b...ead80de, sealed by D-050).

## Prior runs and Aristotle
- Prior runs 2026-12-05_P13 (T001) and 2026-12-14_P13 (T002) submitted no Aristotle projects; nothing pending.
- This session submitted no Aristotle jobs: the proof closed by hand on the first attempt.

## Main task
1. Read the sealed module, README, STATEMENT_PROPOSAL, prior notes/run.json/paper.
2. `proofs/P13.ProportionalShare.lean`, helper lemmas:
   - `budget_balance` (needs only C > 0, in fact only C != 0): `Finset.sum_div`, `Finset.mul_sum`, `field_simp`.
   - `monotone_share`: `div_le_div_of_nonneg_right` + `mul_le_mul_of_nonneg_left` (uses V >= 0, C > 0; not c >= 0).
   - `nobody_loses`: `le_div_iff₀`, then `mul_le_mul_of_nonneg_left` with c i >= 0.
   - `covers_of_nobody_loses` (extra, not sealed): if every member gets >= c_i then C <= V (sum + budget balance).
   - Negative control `example`: c = (-1,3), V = 4 gives share -2 < -1, so c_i >= 0 is needed for part 3.
3. `viridis-lean-check` PASSED (preview), axioms propext, Classical.choice, Quot.sound.

## Registered plan run: P2-ClosedCatchmentCAMELS
- Copied code/test_closed_catchment.py unchanged (sha256 7a4b2d44... matches REGISTRATION.json). Plan has no data/.
- Downloaded both outcome inputs from the registered Zenodo URLs (no failures):
  - data/camels_clim.txt sha256 6a3a80256afbaea13f59f279c174d3c010156b826ffb53a4cfb5508814404f5f
  - data/camels_hydro.txt sha256 7dcae3ea8c28e6485fc9e39b3c5e8bb509d6354ebe9b0b98873ec47fa36e3c41
- Ran `python3 -I code/test_closed_catchment.py` from out/ with empty results/.
- Verdict: SUPPORTED. n_valid 670, 6 violations (5 import, 1 export), share 0.008955.

## Premise reviews (in run.json)
- P2.MultiRingAlignment: independent reading, no premises (module is pure math about its own definitions and
  says no system rate appears). Noted that using it as a ceiling on a real rate would need a physical premise.
- P13.ProportionalShare: M-CommensurableContributions, M-ContributionCapturesInput (modelling).

## References
Confirmed via Crossref tonight: Moulin 2002 (10.1016/S1574-0110(02)80010-8), Moulin 1987 (10.1007/BF01756289),
Thomson 2003 (10.1016/S0165-4896(02)00070-7), Addor et al. 2017 (10.5194/hess-21-5293-2017), and the prior
references (Isaac-Walker-Thomas, Hardin, Ostrom, Olson, Fehr-Gachter).

## Open questions
- None blocking. Possible small extension: Lean statement that no budget-balanced rule keeps all members whole when V < C.

## Next steps
See run.json `next_steps` (P13-T004: propose P13.MatchingFix after a literature survey).
