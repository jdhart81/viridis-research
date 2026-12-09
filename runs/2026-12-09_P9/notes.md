# P9-T002 lab notebook (2026-12-09)

## Main task: prove P9.SoilTurnover
- Prior runs: 2026-11-30_P9 (P9-T001, proposals only). No Aristotle projects were pending; none
  submitted tonight (not needed).
- `proofs/P9.SoilTurnover.lean` passed `viridis-lean-check` (all five stages; axioms propext,
  Classical.choice, Quot.sound) on the first attempt, at about 00:42 UTC.
- Proof structure:
  - `step_gap`: step k I C - I/k = (1-k)(C - I/k), by `unfold; field_simp; ring` (needs k ≠ 0).
  - `stock_gap`: closed form by induction on n, generalising C, using
    `Function.iterate_succ_apply` (f^[n+1] C = f^[n] (f C)).
  - Part 1: `step_gap` at C = I/k gives gap 0 (linarith).
  - Part 3a: abs_mul, |(1-k)^n| = (1-k)^n ≤ 1 (pow_le_one₀).
  - Part 3b: stock(n+1) - stock(n) = (1-k)^n k (I/k - C) ≥ 0 by linarith from the two closed
    forms; stock(n+1) - I/k = (1-k)^(n+1)(C - I/k) ≤ 0.
  - Part 4: div_lt_div_of_pos_right / div_lt_div_of_pos_left.
- Hypotheses not used: `k ≤ 1` and `0 ≤ I` are unused in parts 1, 2, 4; `0 ≤ I` is unused
  everywhere (part 4b uses its own 0 < I). `k ≤ 1` is used only in part 3.

## Premise reviews
- P9.SoilTurnover: premises M-OnePoolFirstOrder (modelling) and M-ConstantInputRate (modelling).
- P10.InventoryPartition: independent reading. The module explicitly certifies no factor or datum,
  but it does tie the identity to a real GHG inventory: emissions of each activity = amount ×
  constant factor. That linearity can fail in the field (e.g. N2O vs fertiliser N rate is
  commonly reported nonlinear). Unsure → listed one premise, M-LinearEmissionFactor. This
  differs from the earlier review (no premise); flagged for the engine.

## Registered plan P10-LevinsHydrillaDistance (run tonight)
- Copied code/analyze.py unchanged (sha256 fb3e72c6..., matches REGISTRATION.json).
- Downloaded data/All_Data.csv from the Zenodo URL in REGISTRATION.json (HTTP OK, 370002 bytes),
  sha256 4d1d6386ab503bef51b174803f25bb91cb7940ad6ee664c1d5caf0958eaac930 (no prior pin to
  compare against; template had a placeholder). Written to data_pins.json; URL unchanged.
- Ran `python3 -I code/analyze.py` from out/ with empty results/: verdict **CONTRADICTED**.
  beta = -1.349 per log10(1+distance), 95% CI [-1.821, -0.877], odds ratio 0.26 per tenfold
  distance, LRT stat 32.6, p = 1.1e-8, 3283 informative trials, 177 colonisations, 25 rounds.
  Re-ran from an empty results/: byte-identical verdict.json.
- Interpretation (as the plan states): colonisation of empty pools falls with distance to the
  nearest occupied pool within rounds, which contradicts the global-dispersal clause of
  M-LevinsMeanField in this system. Caveats from the plan apply (imperfect detection, flood
  dispersal, one system). It does not test constancy of e.

## Open questions / next steps
- P9-T003 (EquivalentSoilMass): ring for part 1, then sign of c1*d*(rho1-rho0) via mul_pos and
  mul_eq_zero; should be quick.
- P9-T004 could restate step/closed form for the reversal question (input drop after practice ends).
- A continuous-time variant (factor exp(-k)) remains out of scope.

## Other
- No plan proposed tonight: a registered plan was available to run, so the proposal duty does not apply.
- Paper compiles with latexmk -pdf in a /tmp copy (two overfull boxes under 2pt); no build
  artefacts left in out/.
- Citations added and checked by web search: Parton et al. 1987 (CENTURY, doi 10.2136/sssaj1987.03615995005100050015x),
  Levins 1969 (doi 10.1093/besa/15.3.237), Armstrong 2024 Hydrilla dataset (doi 10.5061/dryad.jsxksn0fn,
  Zenodo record page).
