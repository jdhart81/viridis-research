# P11-T003 lab notebook (2026-12-20)

Task: prove sealed statement P11.BudykoFu (sha256 3713c5ac..., sealed by D-044).
Prior runs: 2026-12-11_P11 (T002), 2026-12-02_P11 (T001). Neither submitted Aristotle projects,
so none were pending. None submitted tonight (proof closed by hand).

## Main task: P11.BudykoFu
File proofs/P11.BudykoFu.lean. viridis-lean-check: PASSED (preview), axioms propext,
Classical.choice, Quot.sound. Closed on the first attempt.

Route (slightly different from the T002 next-steps hint, which suggested
NNReal.rpow_add_rpow_le_add; I avoided the NNReal coercions):
- rpow_rpow_inv': (x^w)^(1/w) = x for x >= 0, w >= 1 (Real.rpow_mul).
- one_le_root: 1 <= (1+phi^w)^(1/w) (Real.one_le_rpow) -> energy limit fu <= phi.
- phi_le_root: phi <= (1+phi^w)^(1/w) (monotonicity of rpow 1/w) -> supply limit fu <= 1.
- one_add_rpow_le: 1 + phi^w <= (1+phi)^w, elementary: write x^w = x^(w-1)*x, use
  (1+phi)^(w-1) >= 1 and >= phi^(w-1); phi = 0 handled separately; nlinarith.
- root_le: (1+phi^w)^(1/w) <= 1+phi -> non-negativity.
- part 4: simp [fu] (1 + phi - (1+phi)^1 = 0).
Observation: parts 2 and 3 need only w > 0; only part 1 uses w >= 1 (and the module's negative
control at w = 1/2 shows it cannot be dropped for part 1).

## Frontier duty: M-LinearEmissionFactor
(see below)
Proposed plan **P11-LinearEmissionFactorCEMS** (out/plans/P11-LinearEmissionFactorCEMS/).
- Outcome data: EPA CAMPD daily unit emissions for 2020, Indiana, from the EDGI Zenodo mirror
  (doi:10.5281/zenodo.15047648, CC0). Each file is a separate CSV, not an archive. URL:
  https://zenodo.org/api/records/15047648/files/emissions-daily-2020-in.csv/content
  (same URL form as the Zenodo download that worked on 2026-12-11). Not opened.
- I tried the EPA host first: a HEAD request to api.epa.gov/easey/bulk-files/... returned 403
  (proxy or S3), so I used the Zenodo mirror. The CAMPD metadata endpoint needs an API key.
- Disclosure: the CAMPD column names come from a WebSearch snippet. It also displayed one row
  of a *different* file (Florida 2006, Zenodo 15047564). Nothing from the Indiana 2020 file
  was seen.
- Rule: per-unit OLS elasticity of daily CO2 on daily gross load. SUPPORTED if the median is
  within 0.05 of 1 and at least 2/3 of units are within 0.10. CONTRADICTED if the median is
  more than 0.10 from 1 or fewer than 1/3 of units are within 0.10. Fewer than 10 eligible
  units gives NOT_ESTIMABLE. Fixtures checked locally: SUPPORTED (median 1.001) and
  CONTRADICTED (median 0.700). With no data it gives NOT_ESTIMABLE.
- Risk: if the file has columns I did not anticipate, the script returns NOT_ESTIMABLE and
  records the header (it does not crash).

## Premise review (run.json)
P11.BudykoFu: E-FuCurve (empirical; long-term E/P follows Fu's form with one constant w) and
M-ClosedCatchment (physical; reused verbatim from the P11.WaterBalance review), because the
"supply/energy limit" reading needs E = P - Q.

## Paper
Started from the 2026-12-11 main.tex. Rewrote it around BudykoFu, condensed the WaterBalance and
SOC-test material, and added the EDGI Zenodo dataset to refs.bib. I re-confirmed Budyko 1974,
Fu 1981 and Zhang 2004 by WebSearch. Caveat on Fu 1981: one Chinese review attributes the
English title to an Acta Meteorologica Sinica 39(2) paper and gives the Sci. Atmos. Sin. 5(1)
23-31 paper as "On the calculation of evaporation from soil". I kept the conventional citation
and flag the discrepancy in the paper. latexmk -pdf compiles cleanly. Build artifacts removed.

## Open questions / next steps
- P11-T004: propose BudykoMonotone. For monotonicity in w, use NNReal.rpow_add_rpow_le
  (l^p norms decrease in p). For monotonicity in phi, use the derivative or a direct argument.
- Observation (not sealed): the upper limits need only w > 0. That could be a cheap extra
  statement.
- Aristotle: none submitted or pending.
