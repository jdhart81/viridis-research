# P11-T002 lab notebook (2026-12-11)

Task: prove the sealed statement P11.WaterBalance (sha256 ae3985ee..., sealed by D-043).
Prior run: runs/2026-12-02_P11 (P11-T001, proposal task). It submitted no Aristotle projects,
so none were pending. I submitted none tonight because the proof closed by hand in one attempt.

## Main task: P11.WaterBalance

File: proofs/P11.WaterBalance.lean. `viridis-lean-check` gives PASSED (preview) at stages
denylist, compile, statement match, axioms (propext, Classical.choice, Quot.sound) and kernel
replay.

Structure (the route the P11-T001 notes suggested):
- `telescope`: induction on n. Step: `Finset.sum_range_succ`, rewrite back with the IH, then
  the balance at k, then `ring`.
- `split`: telescope followed by two `Finset.sum_sub_distrib` rewrites, giving
  S n - S 0 = ΣP - ΣE - ΣQ.
- `runoff_le`: split, `Finset.sum_nonneg` for ΣE >= 0 (from `∀ i < n` via `Finset.mem_range`),
  then `linarith`.
- `main`: part 1 is telescope, part 2 is split plus linarith, part 3 is runoff_le, part 4 is
  `div_le_one hP` plus runoff_le.
It worked on the first attempt, so there were no failed approaches on the formal side.

Observations for the paper: P >= 0 and Q >= 0 are never used. Part 3 needs only ΣE >= 0, which
is weaker than pointwise E_i >= 0. The proof uses each period's balance exactly once.

## Premise reviews (in run.json)
- P8.LandEquivalentRatio: the module disclaims any claim about real yields. Reading "matching
  land" and "land fraction saved" as land actually saved still relies on sole-crop output
  scaling in proportion to area at a constant per-area yield M_i (no scale, edge or density
  effects). Following "when unsure, list it", I listed this as M-ProportionalSoleYield
  (modelling). Another review found no premise, so the disagreement is recorded here.
- P11.WaterBalance (proved tonight): the recursion is conservation only for a closed control
  volume. I listed M-ClosedCatchment (physical): no inter-basin transfer, no groundwater flow
  past the gauge, no abstraction.

## Registered plan run: P8-SOCConstantInput (premise M-ConstantInputRate)
- Copied code/test_constant_input.py unchanged. Its sha256 is f5b3576f...9b24 and matches
  REGISTRATION.json. No data/ files are part of the plan.
- Downloaded data/SOC_content_data.csv from
  https://zenodo.org/api/records/15609417/files/SOC_content_data.csv/content. 100812 bytes,
  sha256 f0b13c4e62b29bb1b4eeb1708d69ded6b943ea9541cf855f612980f87fc1d4d7. The template has
  no expected hash, so I recorded this one in data_pins.json.
- Ran `python3 -I code/test_constant_input.py` from out/ with an empty results/. It took about
  7 s. Verdict **SUPPORTED**: 4 eligible treatments, 52-53 sampling years each, none with
  dBIC > 10, all with dBIC <= 2. dBIC values: RE -3.93, RR -3.93, RR+CC -4.33, CM 0.46.
- Caveats for interpretation (no analysis changed):
  - Fitted r for the one-pool model is 0.21 (RE), 0.605 (RR), 0.84 (RR+CC) and 0.94 (CM).
    Several series look close to steady from the start, which gives the test little leverage
    on a shift.
  - The source paper's highlights (Sail et al. 2025) say that changes in N fertilisation
    significantly affected SOC storage. The pre-registered BIC rule with threshold 10 did not
    detect a shift of steady state. These are different tests, and the paper's statistical
    method was not checked here.
  - SUPPORTED means the premise's single-geometric-approach form was not rejected at this
    power. It does not establish that I and k are constant.

## Open questions
- Should a future extension state the continuous-time balance, or a version with an explicit
  leakage term L_i (S_{i+1} = S_i + P_i - E_i - Q_i - L_i), so that the closed-boundary premise
  becomes a hypothesis instead?

## Next steps
- P11-T003: prove P11.BudykoFu (Real.rpow_add_rpow_le_add with a = 1; Real.one_le_rpow;
  Real.rpow_le_rpow + Real.rpow_mul; simp for w = 1).
- The frontier test for M-IndependentLinks is still open (see the 2026-12-02 notes).
