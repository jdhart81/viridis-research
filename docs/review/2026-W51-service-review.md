# Service review 2026-W51 (automated, 2026-12-21)

Week 2026-12-14 to 2026-12-20 (Mon to Sun, America/New_York). Sources: viridis-research `index/certified.json`, `runs/`, `outcomes/` at main bb2a226; viridis-canon `os/research_statements.json` and `python3 -m canon_core auto-intake plan` at canon main 2248a61; viridisos `runtime/canon_auto_kernels.json` at main 3da739e (10 live auto kernels, built from canon 22cf58f); viridis-engine `engine/routing.py` `recert_route` at engine main 14f5caf.

## Runs this week

| date | project | task | labels | DOI | title |
|---|---|---|---|---|---|
| 2026-12-14 | P13 | P13-T002 | PROVEN 1, ASSUMED 1 | 10.5281/zenodo.25473671 | Commons and Fair Shares: A Lean Proof of the Linear Public-Goods Dilemma |
| 2026-12-15 | P27 | P27-T002 | PROVEN 1 | 10.5281/zenodo.25473701 | The Compute-Regeneration Ledger, II: A Lean Proof of the Bit Budget Implied by an Energy Floor |
| 2026-12-16 | P7 | P7-T003 | PROVEN 1 | 10.5281/zenodo.25473765 | Persistence thresholds under habitat loss: Lean proofs of the Levins extinction threshold and of power-law species-area bounds |
| 2026-12-17 | P10 | P10-T003 | PROVEN 1 | 10.5281/zenodo.25473821 | Inventory Arithmetic for Greenhouse-Gas Ledgers: Lean Proofs of the Accounting Identity and of the Worst-Case Interval under Bounded Emission Factors |
| 2026-12-18 | P9 | P9-T003 | PROVEN 1 | 10.5281/zenodo.25473869 | Soil Carbon Accounting in Lean: One-Pool Turnover and the Fixed-Depth Overstatement under Compaction |
| 2026-12-19 | P8 | P8-T003 | PROVEN 1, TESTED 1 | 10.5281/zenodo.25473889 | Land and light in tree-crop mixtures: Lean proofs of the land equivalent ratio and the two-layer Beer-Lambert light budget |
| 2026-12-20 | P11 | P11-T003 | PROVEN 1, ASSUMED 1 | 10.5281/zenodo.25473952 | A Formal Core for Catchment Water: A Lean Proof of the Supply and Energy Limits of Fu's Budyko Curve |

Seven statements were PROVEN this week (P13.CommonsDilemma, P27.BitBudget, P7.SpeciesArea, P10.FactorInterval, P9.EquivalentSoilMass, P8.LightBudget, P11.BudykoFu). The TESTED result (P8 C2) and the ASSUMED conjectures (P13 C2, P11 C2) are not kernels. No P2 run fell in this week.

## Service candidates and re-certifications

Gates: replay = all five stages (denylist, compile, statement match, axiom audit, kernel replay) in the run's certification.json; axioms = only propext, Classical.choice, Quot.sound, no sorry; proven = label PROVEN, not trivial, not closed by a single tactic; DOI+sha = DOI present and sealed statement sha256 in certification.json matches the index; epistemic = FORMALLY_PROVED in the index's current premise review; I3 = not held for a contradicted premise; AI = AI-1 to AI-12 of viridis-canon docs/auto_intake/README.md (AI-1 needs class A or B).

| item | class | replay | axioms | proven | DOI+sha | epistemic | I3 | AI-1..12 | result |
|---|---|---|---|---|---|---|---|---|---|
| P11.BudykoFu | A (LIVE, budyko-fu-evaporative-fraction) | pass | pass | pass | pass | fail (CONDITIONALLY_PROVED: E-FuCurve, M-ClosedCatchment untested) | pass | pass (class A; entered by the canon's nightly) | not added by this review: epistemic gate. Entered by the canon's own nightly auto-intake under canon I2 (conditional kernel, promote: false): [viridis-canon#261](https://github.com/jdhart81/viridis-canon/pull/261), merged 2026-12-21 10:37 UTC. ViridisOS refresh not yet opened (see below) |
| P13.CommonsDilemma | unclassified (plan: CANDIDATE) | pass | pass | pass | pass | fail (CONDITIONALLY_PROVED: M-LinearPooledReturn, M-MPCRBelowOne, M-OneShotSelfInterest untested) | pass | pending (AI-1: not yet classified A/B) | not added: epistemic gate |
| P27.BitBudget | unclassified (plan: CANDIDATE) | pass | pass | pass | pass | fail (CONDITIONALLY_PROVED: M-EnergyFloorPerBit untested) | pass | pending | not added: epistemic gate |
| P7.SpeciesArea | unclassified (plan: CANDIDATE) | pass | pass | pass | pass | fail (CONDITIONALLY_PROVED: E-PowerLawSAR inconclusive, M-BackwardSAR untested) | pass | pending | not added: epistemic gate |
| P9.EquivalentSoilMass | unclassified (plan: CANDIDATE) | pass | pass | pass | pass | fail (CONDITIONALLY_PROVED: M-UniformProfile untested) | pass | pending | not added: epistemic gate |
| P8.LightBudget | unclassified (plan: CANDIDATE) | pass | pass | pass | pass | fail (CONDITIONALLY_PROVED: M-UniformBeerLambertLayers untested) | pass | pending | not added: epistemic gate |
| P10.FactorInterval | unclassified (plan: HELD) | pass | pass | pass | pass | fail (CONDITIONALLY_PROVED; premise contradicted) | fail (HELD_PREMISE_CONTRADICTED: M-LinearEmissionFactor contradicted by runs/2026-12-21_P12 C2) | fail (I3 refuses) | not added: epistemic and I3 gates |
| RECERT-restoration (P2.Restoration) | RECERT | pass | pass | pass | pass | fail (CONDITIONALLY_PROVED: M-Nucleation untested) | pass | n/a (RECERT never enters as a kernel) | A5 route "proven": runs/2026-10-31_P2; nothing queued; backing unchanged |
| RECERT-afforestation (P2.Afforestation) | RECERT | pass | pass | pass | pass | fail (CONDITIONALLY_PROVED: M-Nucleation, M-SeedYield untested) | pass | n/a | A5 route "proven": runs/2026-11-01_P2; nothing queued; backing unchanged |
| RECERT-harmonization (P2.Harmonization) | RECERT | pass | pass | pass | pass | fail (CONDITIONALLY_PROVED: M-QuadraticStewards untested) | pass | n/a | A5 route "proven": runs/2026-11-02_P2; nothing queued; backing unchanged |
| RECERT-carbon-continuity (P2.CarbonContinuity) | RECERT | pass | pass | pass | pass | fail (CONDITIONALLY_PROVED: M-TwoPoolLinear untested) | pass | n/a | A5 route "proven": runs/2026-10-29_P2; nothing queued; backing unchanged |
| RECERT-tempo (P2.Tempo) | RECERT | pass | pass | pass | pass | fail (CONDITIONALLY_PROVED: M-HasteNeglect untested) | pass | n/a | A5 route "proven": runs/2026-11-21_P2; nothing queued; backing unchanged |

No auto-intake PR for any of this week's statements was open in viridis-canon or viridisos at review time. ViridisOS `runtime/canon_auto_kernels.json` (10 kernels, canon 22cf58f) lacks `budyko-fu-evaporative-fraction`, which the canon's live list (11 kernels) gained with #261 about half an hour before this review. Because P11.BudykoFu does not pass this review's epistemic gate, this review did not open the refresh; it is left to the engine's sweep (AI-5, AI-11), which has opened each earlier refresh (viridisos #57 to #64).

Held after entry (for information, canon I3): the live kernel `ghg-inventory-scope-partition` (P10.InventoryPartition, entered by viridis-canon#249 on 2026-12-18) now rests on premise M-LinearEmissionFactor, which runs/2026-12-21_P12 C2 contradicted. The canon lists it under `held_after_entry` with its rollback command and, per I3, does not roll it back automatically. This review changes no live kernel. P7.HabitatThreshold stays HELD under I3 (M-LevinsMeanField, runs/2026-12-09_P9 C2).

Carried over (for information): the canon's nightly auto-intake also entered P11.WaterBalance (viridis-canon#251, 2026-12-19) and P12.StoichiometricCeiling (#259, 2026-12-20), both W50 statements that this review's epistemic gate fails; ViridisOS refreshes #57 to #64 merged through the sweep.

## What this does not establish

PROVEN covers the sealed Lean statement only, not its ecological or physical interpretation; nothing here is field-validated; the Intelligence Bound is a conjecture and is not proven.
