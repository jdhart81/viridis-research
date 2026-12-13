# P2-T009 notes (2026-12-13)

Task: prove sealed P2.DecisionInformationCapacity by porting canon P0_IntelligenceBound_COMPILED.lean (Lean 4.24) to v4.28 / pinned Mathlib.

## Log
- Start: read sealed statement and canon §4-§8. Plan: port thermodynamic_bound_lemma, landauer_dissipation_bound,
  the MI/entropy zero lemmas, the decomposition and data_bound_lemma_conditional; assemble intelligence_bound.
- Prior runs: no pending Aristotle projects (2026-12-04 notes say none).
- Port written to out/proofs/P2.DecisionInformationCapacity.lean. Compiled on first attempt (~14 s);
  viridis-lean-check: PASSED (preview), axioms propext, Classical.choice, Quot.sound.
- Port changes vs canon (4.24 -> 4.28):
  * thermodynamic_bound_lemma: canon went via toReal/le_div_iff0/convert; rewritten directly with
    ENNReal.ofReal_div_of_pos, ENNReal.ofReal_coe_nnreal, ENNReal.le_div_iff_mul_le (shorter, no toReal).
  * landauer_dissipation_bound: mul_le_mul_right' deprecated -> mul_le_mul_left.
  * indep_self_implies_indep_any: ENNReal.toReal_eq_toReal -> ENNReal.toReal_eq_toReal_iff'.
  * eventually_finite_entropy: canon used contrapose!/simp_all +decide/aesop; replaced by an explicit
    argument: limsup < ⊤ ⇒ eventually H_t/t < ⊤ (Filter.eventually_lt_of_limsup_lt), and for t > 0,
    H_t = ⊤ ⇒ H_t/t = ⊤ (ENNReal.top_div_of_ne_top).
  * ennreal_div_eq_div_mul_div, decomposition_lemma_pointwise: explicit rewrites instead of simp_all +decide.
  * data_bound_lemma_conditional: Filter.limsup_congr + ENNReal.limsup_mul_le' (Or.inr hB) (Or.inl hRho).
  * mutualInformation_eq_zero_of_entropy_eq_zero: `simp +decide [klDiv]` -> `simp` (non-AEMeasurable branch:
    map = 0, klDiv 0 0 = 0).
- Note on hypotheses: IsProbabilityMeasure is used only in the H=0 ⇒ I=0 step of the data bound (self-independent
  variable is a.s. constant). The thermodynamic part uses no measure hypothesis at all.

## Registered plan P12-NucleationIslandSize (run tonight)
- Copied code/test_nucleation.py unchanged (sha256 ac63823f...0071c94 matches REGISTRATION.json). Plan data/ empty.
- Downloaded data/tree_recruits-2007-2013.csv from the Zenodo URL (curl exit 0, 382488 bytes,
  sha256 b35a35bb...7cd517fd861f). No expected hash was given, so none could differ. data_pins.json written from template.
- Ran `python3 -I code/test_nucleation.py` from out/ with empty results/: verdict NOT_ESTIMABLE,
  note "no header row with Site, Treat, Isz". Rerun from empty results/ gives identical verdict.json
  (sha256 9184629e...e76df3).
- Cause (observation, analysis NOT changed): the file's header is `Site,Trt,Isz,FQ,...`; the treatment
  column is named `Trt`, not `Treat` as the plan (which was written from the ReadMe) expected. The file does
  contain island rows (Trt=I with Isz S/M/L: 344/480/629 rows), so the test is estimable in principle; a
  re-registered plan accepting `Trt` would be needed. This is a plan-specification defect, not evidence
  about M-Nucleation either way.

## Premise reviews (in run.json)
- P29.StandingRatchet: independent reading finds no premise. The module is a natural-number recursion with inputs taken as
  given and an explicit "no claim about any ecosystem" disclaimer.
- P2.DecisionInformationCapacity (proved tonight): one physical premise, new id P-LandauerLearning (no existing id found in
  inputs). Real decision processes dissipate at least I*kB*T*ln2. Only the thermodynamic part rests on it; the data part is pure maths.

## Paper
- Extended the 2026-12-04 paper: new title and abstract (the abstract carries the required sentence that the result certifies the
  mathematics the kernel applies, not field inputs or ecological outcomes, framed as conditional on the verifier), a new
  Section "Decision-information capacity: the Lean proof (P2-T009)" with listing, a new P12 nucleation section, and updates to the
  table, results, scope, limitations, reproducibility and changelog. New ref Zahawi et al. 2013 (doi 10.1111/1365-2664.12014),
  confirmed via WebSearch (Wiley/ADS).
- First build failed on the Unicode ₀ in running text; fixed. latexmk builds with 0 undefined refs. Build artefacts removed from out/.
- STATEMENT_PROPOSAL.md is again absent from inputs/context (README mentions it).

## Hash checks
- Canon P0 file sha256 3f192275...4fd9130 matches SOURCES.sha256; sealed statement sha256 6cacf425...36e377 matches the brief.

## Aristotle
- Not used. No project IDs. Nothing pending from prior runs.

## Next steps
- See run.json next_steps. Most important: the P12 nucleation plan needs re-registration with a parser that accepts `Trt`.
