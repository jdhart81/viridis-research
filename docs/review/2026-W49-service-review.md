# Service review 2026-W49 (automated, 2026-12-07)

Week 2026-11-30 to 2026-12-06 (Mon to Sun, America/New_York). Sources: viridis-research `index/certified.json`, `runs/`, `outcomes/` at main 1904c12; viridis-canon `os/research_statements.json` and `python3 -m canon_core auto-intake plan` at canon main 740b863; viridisos `runtime/canon_auto_kernels.json` (4 live auto kernels, in step with the canon's live list).

## Runs this week

| date | project | task | labels | DOI | title |
|---|---|---|---|---|---|
| 2026-11-30 | P9 | P9-T001 | none | - | Sealed Targets for a Soil-Carbon Kernel: One-Pool Turnover and the Equivalent-Soil-Mass Overstatement |
| 2026-12-01 | P8 | P8-T001 | none | - | Agroforestry accounting in Lean: proposed statements for the land equivalent ratio and the shared light budget |
| 2026-12-02 | P11 | P11-T001 | none | - | A formal core for catchment water: proposed statements for the water balance and Fu's Budyko bounds |
| 2026-12-03 | P12 | P12-T001 | none | - | The Stoichiometric Ceiling on Forest Carbon Gain: Sealed Statements for a Carbon-Nitrogen Accounting Kernel |
| 2026-12-04 | P2 | P2-T007 | ASSUMED 2, TESTED 1 | - | Re-certifying the Live Viridis OS Decision Kernels: Sealed-Statement Proposals for Symbiotic Surplus and Ecological-Thermodynamic Allocation |
| 2026-12-05 | P13 | P13-T001 | none | - | Commons and Fair Shares: Proposed Formal Statements for the Linear Public-Goods Dilemma and Proportional Benefit Sharing |
| 2026-12-06 | P27 | P27-T001 | none | - | The Compute-Regeneration Ledger, I: Proposed Sealed Statements for the Bit Budget of an Energy Floor and the Regenerative Investment That Offsets Compute |

No statement was PROVEN this week. The week's runs sealed 14 new statements (P9.SoilTurnover, P9.EquivalentSoilMass, P8.LandEquivalentRatio, P8.LightBudget, P11.WaterBalance, P11.BudykoFu, P12.StoichiometricCeiling, P12.PoolStoichiometry, P2.SymbioticSurplus, P2.EcologicalAllocation, P13.CommonsDilemma, P13.ProportionalShare, P27.BitBudget, P27.NetRegenerative); all are SEALED_UNPROVEN and the auto-intake plan skips them ("status is SEALED_UNPROVEN, not PROVEN"). The one TESTED result (P2.C1, registered plan P12-IndependentRoutesUnderpasses, verdict NOT_SUPPORTED) is evidence only and never a predictive kernel.

## Service candidates and re-certifications

Gates: replay = all five stages (denylist, compile, statement match, axiom audit, kernel replay) in the run's certification.json; axioms = only propext, Classical.choice, Quot.sound, no sorry; proven = label PROVEN, not trivial, not closed by a single tactic; DOI+sha = DOI present and sealed statement sha256 matches the index; epistemic = FORMALLY_PROVED; AI = AI-1 to AI-12 of viridis-canon docs/auto_intake/README.md.

| item | class | replay | axioms | proven | DOI+sha | epistemic | AI-1..12 | result |
|---|---|---|---|---|---|---|---|---|
| (none) | - | - | - | - | - | - | - | no statement was proven this week, and none of the RECERT-classed statements (RECERT-restoration, RECERT-afforestation, RECERT-harmonization, P2.CarbonContinuity, P2.Tempo) was re-proved |

P2.SymbioticSurplus and P2.EcologicalAllocation (sealed 2026-12-04, decisions D-047 and D-048) are proposed as re-certifications of live Viridis OS decision kernels, but they are SEALED_UNPROVEN and not yet classified in `os/research_statements.json`, so they are not service or re-certification items this week. Re-certification mechanism: as of canon 740b863 the canon still names only a "re-certification path (weekly screen)" (`docs/auto_intake/README.md`, `os/research_statements.json`) and defines no mechanism for changing a live kernel's backing; none was found in viridis-engine either.

Carried over from 2026-W48 (for information; reviewed there): the nightly auto-intake opened viridis-canon#230 (P6.MinimalNetwork → minimal-corridor-network) and viridisos#50 (refresh from canon 740b863) on 2026-12-07 with green checks; both merge through the auto-intake sweep (AI-4, AI-12), so this review leaves them to it.

## What this does not establish

PROVEN covers the sealed Lean statement only, not its ecological or physical interpretation; nothing here is field-validated; the Intelligence Bound is a conjecture and is not proven.
