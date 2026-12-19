# P8-T003 lab notebook (2026-12-19)

Budget 140 min. Task: prove sealed `P8.LightBudget` (D-042, sha256 10b950fa...0b6b75).

## Log
- Proof `proofs/P8.LightBudget.lean` written first. Helper lemmas: tau_mul_sigma (Real.exp_add),
  tau_pos/sigma_pos (Real.exp_pos), tau_le_one/sigma_le_one (Real.exp_le_one_iff + mul_nonneg),
  tau_anti (Real.exp_le_exp + mul_le_mul_of_nonneg_left), total_eq (ring). Main theorem combines
  them with linarith and mul_le_mul_of_nonneg_right; shading equality is rfl.
- `viridis-lean-check out/proofs/P8.LightBudget.lean P8.LightBudget` -> stage: passed,
  axioms Classical.choice, Quot.sound, propext, "PASSED (preview)". First attempt, no iteration.
- Unused hypotheses: part 1 uses none of the sign hypotheses; part 4 does not use 0 <= Lt.
  The strict bound total < 1 needs only exp > 0 (no sign hypotheses either).
- Premise review: one modelling premise (M-UniformBeerLambertLayers). The module says it makes no
  claim about real stands, but it is tied to a field system by the Beer-Lambert two-layer form,
  so I listed the premise (the "when unsure, list it" rule).

## Registered plan run: P9-CaribbeanHerpSAR (tests E-PowerLawSAR)
- Copied code/analyze.py unchanged (sha256 d34e5fae...6b8 matches REGISTRATION.json). No data/ in plan.
- Downloaded both outcome files from the registered Zenodo URLs (HTTP OK):
  - Bank_Data.csv sha256 50400451373701154203d54c19cc06b4864fa8dd6f8f7606f2079d240d371242
  - Herp_SR.csv  sha256 c4a029ed49e66a5bc1c3d5a3a1cf2b5a741b378aeea1c134abc3836f37c86ad4
  (no hashes were pinned in advance, so there was nothing to compare against).
- Ran `python3 -I code/analyze.py` from out/ with empty results/. Verdict: **NOT_ESTIMABLE**,
  reason "no usable clade rows", n_banks_with_area = 72.
- Cause (diagnosed, analysis NOT changed): the bank file writes bank names in title case
  ("Anguilla") and the richness file in lower case ("anguilla"). The frozen code joins on the
  exact string, so no richness row matches a bank and every clade is empty. The verdict therefore
  says nothing about the premise E-PowerLawSAR; it reflects a join-key defect in the plan code.
  I did not run a corrected analysis and did not look at the richness-area relation.
- Suggestion for the engine/Justin: a corrected plan (case-insensitive, whitespace-trimmed bank
  join; otherwise identical) would need fresh registration. Note that this run has now opened the
  outcome files (only headers and the first rows, to diagnose the join), so the corrected plan
  is no longer written blind by this agent.

## Aristotle
None submitted (not needed). None pending from prior runs (2026-12-10 and 2026-12-01 notes list none).

## Open questions / next steps
- P8 tasks T001-T003 are all done if the verifier labels C1 PROVEN.
- Possible next rung (as proposals): a partial-cover / row light model (fraction f of ground under
  trees) and area-time LER for multi-year tree components.
- E-PowerLawSAR test needs a corrected, re-registered plan.
- M-IndependentLinks duty from P8-T001 still open.
