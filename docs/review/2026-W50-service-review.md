# Service review 2026-W50 (automated, 2026-12-14)

Week 2026-12-07 to 2026-12-13 (Mon to Sun, America/New_York). Sources: viridis-research `index/certified.json`, `runs/`, `outcomes/` at main dadf357; viridis-canon `os/research_statements.json` and `python3 -m canon_core auto-intake plan` at canon main afebf14; viridisos `runtime/canon_auto_kernels.json` (7 live auto kernels, built from canon afebf14 and in step with the canon's live list); viridis-engine `engine/routing.py` `recert_route` at engine main b87c7c4.

## Runs this week

| date | project | task | labels | DOI | title |
|---|---|---|---|---|---|
| 2026-12-07 | P7 | P7-T003 | FAILED (scope: output contract, .zip files in plans/) | - | (no run directory) |
| 2026-12-08 | P10 | P10-T002 | PROVEN 1 | 10.5281/zenodo.25178581 | Inventory Arithmetic for Greenhouse-Gas Ledgers: A Lean Proof of the Scope Partition, Additivity, Monotonicity |
| 2026-12-09 | P9 | P9-T002 | PROVEN 1, TESTED 1 | 10.5281/zenodo.25178596 | One-Pool Soil Carbon Turnover in Lean: Steady State, Geometric Approach and Sensitivity |
| 2026-12-10 | P8 | P8-T002 | PROVEN 1 | 10.5281/zenodo.25178622 | The land equivalent ratio is the least matching sole-crop area: a Lean proof, with the shared light budget as ... |
| 2026-12-11 | P11 | P11-T002 | PROVEN 1, TESTED 1 | 10.5281/zenodo.25178646 | A Lean proof of the telescoping catchment water balance and its runoff bound |
| 2026-12-12 | P12 | P12-T002 | PROVEN 1 | 10.5281/zenodo.25178675 | The Stoichiometric Ceiling on Forest Carbon Gain: A Lean Proof for a Carbon-Nitrogen Accounting Kernel |
| 2026-12-12 | P29 | P29-T001 | TESTED 1 | - | The Standing Ledger: Proposed Sealed Statements for a Persistence Ratchet and for Like-for-Like Cover |
| 2026-12-12 | P29 | P29-T002 | PROVEN 1, TESTED 1 | 10.5281/zenodo.25178715 | The Standing Ledger: A Lean Proof of the Persistence Ratchet |
| 2026-12-12 | P29 | P29-T003 | PROVEN 1, TESTED 1 | pending | The Standing Ledger: Like-for-Like Cover and Double Entry, with a Lean Proof under the Pinned Toolchain |
| 2026-12-13 | P2 | P2-T009 | PROVEN 1, TESTED 1 | pending | Re-certifying the Live Viridis OS Decision Kernels: A Lean Proof of the Conditional Intelligence Bound behind ... |
| 2026-12-13 | P29 | P29-T004 | none | - | The Standing Ledger: Ratchet, Like-for-Like Cover, and Proposed Bounds for Complexity Net of Spatial Redundancy |
| 2026-12-13 | P29 | P29-T005 | none | - | The Standing Ledger: ... and a Proposed Kind-Separated Cover Rule |
| 2026-12-13 | P29 | P29-T006 | PROVEN 1 | pending | The Standing Ledger: Ratchet, Like-for-Like Cover, Redundancy Bounds, and Kind-Separated Cover |

Nine statements were PROVEN this week. TESTED results (P9.C2, P11.C2, P29.C1, P29.C2 x2, P2.C2) are evidence only and never kernels. P29.RedundancyBounds was sealed and is SEALED_UNPROVEN.

## Service candidates and re-certifications

Gates: replay = all five stages (denylist, compile, statement match, axiom audit, kernel replay) in the run's certification.json; axioms = only propext, Classical.choice, Quot.sound, no sorry; proven = label PROVEN, not trivial, not closed by a single tactic; DOI+sha = DOI present and sealed statement sha256 in certification.json matches the index; epistemic = FORMALLY_PROVED; I3 = not held for a contradicted premise; AI = AI-1 to AI-12 of viridis-canon docs/auto_intake/README.md (AI-1 needs class A or B).

| item | class | replay | axioms | proven | DOI+sha | epistemic | I3 | AI-1..12 | result |
|---|---|---|---|---|---|---|---|---|---|
| P29.StandingRatchet | unclassified (plan: CANDIDATE) | pass | pass | pass | pass | pass (FORMALLY_PROVED, no premises) | pass | pending (AI-1: not yet classified A/B) | queued for the nightly auto-intake (AI-8, one kernel per night: draft and classify) |
| P10.InventoryPartition | unclassified (plan: CANDIDATE) | pass | pass | pass | pass | fail (CONDITIONALLY_PROVED: M-LinearEmissionFactor untested) | pass | pending | not added: epistemic gate |
| P9.SoilTurnover | unclassified (plan: CANDIDATE) | pass | pass | pass | pass | fail (CONDITIONALLY_PROVED: M-OnePoolFirstOrder untested) | pass | pending | not added: epistemic gate |
| P8.LandEquivalentRatio | unclassified (plan: CANDIDATE) | pass | pass | pass | pass | fail (CONDITIONALLY_PROVED: M-ProportionalSoleYield untested) | pass | pending | not added: epistemic gate |
| P11.WaterBalance | unclassified (plan: CANDIDATE) | pass | pass | pass | pass | fail (CONDITIONALLY_PROVED: M-ClosedCatchment untested) | pass | pending | not added: epistemic gate |
| P12.StoichiometricCeiling | unclassified (plan: CANDIDATE) | pass | pass | pass | pass | fail (CONDITIONALLY_PROVED: M-FixedCN, M-LiebigMin untested) | pass | pending | not added: epistemic gate |
| P29.LikeForLikeCover | unclassified (plan: WAIT) | pass | pass | pass | fail (no DOI yet) | fail (CONDITIONALLY_PROVED: M-ClassBasinEquivalence untested) | pass | pending | not added: DOI and epistemic gates |
| P29.KindSeparatedCover | unclassified (plan: WAIT) | pass | pass | pass | fail (no DOI yet) | fail (CONDITIONALLY_PROVED: M-ClassBasinEquivalence untested) | pass | pending | not added: DOI and epistemic gates |
| P2.DecisionInformationCapacity | unclassified (plan: WAIT) | pass | pass | pass | fail (no DOI yet) | fail (CONDITIONALLY_PROVED: P-LandauerLearning untested) | pass | pending | not added: DOI and epistemic gates |
| RECERT-restoration (P2.Restoration) | RECERT | pass | pass | pass | pass | fail (CONDITIONALLY_PROVED: M-Nucleation untested) | pass | n/a (RECERT never enters as a kernel) | A5 route "proven": runs/2026-10-31_P2; nothing queued; backing unchanged |
| RECERT-afforestation (P2.Afforestation) | RECERT | pass | pass | pass | pass | fail (CONDITIONALLY_PROVED: M-Nucleation, M-SeedYield untested) | pass | n/a | A5 route "proven": runs/2026-11-01_P2; nothing queued; backing unchanged |
| RECERT-harmonization (P2.Harmonization) | RECERT | pass | pass | pass | pass | fail (CONDITIONALLY_PROVED: M-QuadraticStewards untested) | pass | n/a | A5 route "proven": runs/2026-11-02_P2; nothing queued; backing unchanged |
| RECERT-carbon-continuity (P2.CarbonContinuity) | RECERT | pass | pass | pass | pass | fail (CONDITIONALLY_PROVED: M-TwoPoolLinear untested) | pass | n/a | A5 route "proven": runs/2026-10-29_P2; nothing queued; backing unchanged |
| RECERT-tempo (P2.Tempo) | RECERT | pass | pass | pass | pass | fail (CONDITIONALLY_PROVED: M-HasteNeglect untested) | pass | n/a | A5 route "proven": runs/2026-11-21_P2; nothing queued; backing unchanged |

No auto-intake PR for any of this week's statements was open in viridis-canon or viridisos at review time, and the ViridisOS auto-kernel list already matches the canon's live list (7 kernels: 4 P3, 3 P6), so no refresh PR was needed. The auto-intake plan also holds P7.HabitatThreshold under canon I3 (premise M-LevinsMeanField contradicted by runs/2026-12-09_P9 C2); that hold is outside this week's proven set and is recorded for information. P2.DecisionInformationCapacity, P2.SymbioticSurplus and P2.EcologicalAllocation are titled as re-certifications of live kernels but are not classed RECERT in `os/research_statements.json`, so A5 does not route them this week.

Carried over (for information): the canon's auto-intake entered P6.SerialParallel (viridis-canon#231, merged 2026-12-09) and P6.SingleFailureRobust (#232, merged 2026-12-09); ViridisOS refreshes #52, #54, #56 and #57 merged through the sweep.

## What this does not establish

PROVEN covers the sealed Lean statement only, not its ecological or physical interpretation; nothing here is field-validated; the Intelligence Bound is a conjecture and is not proven.
