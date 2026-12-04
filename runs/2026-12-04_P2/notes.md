# P2-T007 lab notebook (2026-12-04): propose P2.SymbioticSurplus and P2.EcologicalAllocation

## Start
- Read inputs/context/README.md, SymbioticIntelligenceBound.lean (sha256 c3b54a74...), TRWFN_ViridisRun139.lean
  (sha256 26144b57...); hashes match context/SOURCES.sha256 (checked with sha256sum).
- context/STATEMENT_PROPOSAL.md absent again; followed the brief and the 2026-11-22 proposal format.
- Prior runs: no Aristotle projects pending.
- Paper copied from runs/2026-11-22_P2.

## Drafting (07:35-07:40 UTC)
- out/proposals/P2.SymbioticSurplus.lean: canon has no definitions (all formulas are inline hypotheses).
  Named them (partnerCeiling, jointCeiling, symbioticSurplus, extractionEfficiency); each unfolds by rfl to
  the canon expression (module examples). Statement = conjunction of joint_bound_from_partners,
  ness_reciprocity, symbiotic_surplus_threshold, cos_sq_extraction_bounded with canon hypotheses.
  Omitted no_perpetual_learning (not in brief).
- out/proposals/P2.EcologicalAllocation.lean: canon def clippedAllocation restated unchanged. Five theorems.
  Canon hypothesis of interior_stationarity is `q != 0`, which elaborates to the Boolean
  `(q != 0) = true` (bne via instBEqOfDecidableEq, classical Real.decidableEq); checked by #check on the
  canon file in /tmp. Kept verbatim; module example proves it is ↔ q ≠ 0 (by simp).
  retrofit_allocation_nonvacuous states the same equation twice (A ∧ A); kept verbatim.
  Omitted coordinate_improvement_identity (not in brief).
- Both compile with no messages under the pinned toolchain.

## Probes (07:40-07:43 UTC)
- Harness (/tmp/probe/run.sh): `unfold Statement` then one of 21 tactics: rfl, decide, simp, norm_num, aesop,
  linarith, nlinarith, positivity, grind, tauto, omega, simp_all, trivial, norm_num [defs], simp_all [defs],
  grind [defs], constructor <;> aesop, 4- and 5-way refine <;> simp_all [defs], 4- and 5-way refine <;> intros <;> grind [defs].
- P2.SymbioticSurplus: 0/21 closed.
- P2.EcologicalAllocation: CLOSED by `grind [clippedAllocation]` and by the two refine/intros/grind variants
  (no warnings). All other 18 fail, including all ten in the verifier's recorded probe list. The target is
  entirely elementary; not changed (brief forbids strengthening). Reported in the rationale.
- Private feasibility (scratch, not submitted): canon proofs port verbatim to the Symbiotic restatement
  after unfolding the named defs.

## Rationales (07:43-07:47 UTC)
- proposals/*.md written: source + hash, declared-input tables, every hypothesis, kernel decisions,
  elementary parts, faithfulness, docstring-vs-theorem gaps, controls, probe log.
- Observations (not claims of proof): SIB joint_bound docstring says cancellation follows from Result 2, but
  it is a separate hypothesis; cos_sq docstring claims attainment "exactly at perfect alignment", theorem
  gives only [0,1]. TRWFN: no theorem says clippedAllocation is optimal on [0,1] (true for q > 0, false for
  q < 0); λ budget not modelled; nonvacuous theorem is A ∧ A.

## Registered plan P12-IndependentRoutesUnderpasses (07:44-07:48 UTC)
- Copied code/test_independent_routes.py unchanged; sha256 16e74861...e437e520 matches REGISTRATION.json.
  Plan data/ is empty (nothing to copy).
- Downloaded all 20 outcome inputs from zenodo.org/api/records/6622285 (curl, all exit 0). Wrote
  data_pins.json from the template with their SHA-256 (no expected hashes were given, so none could differ).
- Ran `python3 -I code/test_independent_routes.py` from out/ with empty results/: verdict NOT_SUPPORTED.
  eligible pairs 32, BH-significant fraction 0.156 (between 0.10 and 0.25), n-weighted mean phi 0.133
  (positive, >= 0.10), median |observed - parallel-formula| P(at least one used) 0.020.
- Parser skipped 3 files under the frozen rule (site counts 14, 12, 10 with no U/F labels):
  LaceMonitor_Grafton, LaceMonitor_Port, Red-necked_wallaby_Port. Not changed (analysis is frozen).
- Rerun from empty results/ gives a byte-identical verdict.json.

## Paper (07:48-08:18 UTC)
- Retitled; new abstract; intro + water-filling background paragraph; new Section "Symbiotic surplus and ecological-thermodynamic
  allocation: two proposals (P2-T007)"; P12 premise-test section; results bullets; table rows; scope paragraph; limitations;
  reproducibility; changelog. New ref Goldingay et al. 2022 (10.1002/ece3.9075), confirmed via WebSearch (Wiley/PMC/Dryad).
- Failure: the first latexmk run hung for ~30 min (interactive stop on Unicode ε/Φ in a listings block, which the
  literate table lacked). Added ε and Φ mappings; rebuilt with -interaction=nonstopmode: builds, no errors or undefined refs.

## Aristotle
- Not used. No project IDs. Nothing pending.

## Open questions / next steps
- See run.json next_steps. Key: Justin to decide whether the grind-closable allocation target is worth sealing, and
  whether to propose a separate clipped-optimality statement (q > 0) for the kernel's water-filling claim.
