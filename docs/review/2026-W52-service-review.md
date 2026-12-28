# Service review 2026-W52 (automated, 2026-12-28)

Week 2026-12-21 to 2026-12-27 (Mon to Sun, America/New_York). Sources: viridis-research `index/certified.json`, `runs/`, `outcomes/`, `releases/2026-W52.json` at main 10e3e9d; viridis-canon `os/research_statements.json` and `python3 -m canon_core auto-intake plan` at canon main 146211f (15 live auto kernels); viridisos `runtime/canon_auto_kernels.json` at main 6d826f7 (14 kernels, built from canon 69bc20c); viridis-engine `engine/routing.py` `recert_route` at engine main f779d05.

## Runs this week

| date | project | task | labels | DOI | title |
|---|---|---|---|---|---|
| 2026-12-21 | P12 | P12-T003 | PROVEN 1, TESTED 1 | pending | Carbon, Nitrogen and Pools: Lean Proofs of the Stoichiometric Ceiling and the Pool Bound for a Forest Carbon-Nitrogen Accounting Kernel |
| 2026-12-22 | P2 | P2-T010 | PROVEN 1 | pending | Re-certifying the Live Viridis OS Decision Kernels: A Lean Proof of the Multi-Ring Alignment Capacity Core |
| 2026-12-23 | P13 | P13-T003 | PROVEN 1, TESTED 1, ASSUMED 1 | pending | Commons and Fair Shares: A Lean Proof that Proportional Sharing Balances the Budget and Leaves No Member Worse Off |
| 2026-12-24 | P27 | P27-T003 | PROVEN 1 | pending | The Compute-Regeneration Ledger, III: A Lean Proof of the Minimum Regenerative Investment that Offsets Compute |
| 2026-12-25 | P2 | P2-T011 | PROVEN 1, TESTED 1 | pending | Re-certifying the Live Viridis OS Decision Kernels: A Lean Proof of the Symbiotic Surplus Core |
| 2026-12-26 | P2 | P2-T012 | PROVEN 1, TESTED 1, ASSUMED 1 | pending | Re-certifying the Live Viridis OS Decision Kernels: A Lean Proof of the Ecological-Thermodynamic Allocation Core |
| 2026-12-27 | P29 | P29-T007 | PROVEN 1, ASSUMED 1 | pending | The Standing Ledger: Ratchet, Like-for-Like Cover, Kind-Separated Cover, and Bounds for Complexity Net of Spatial Redundancy |

Seven statements were PROVEN this week (P12.PoolStoichiometry, P2.MultiRingAlignment, P13.ProportionalShare, P27.NetRegenerative, P2.SymbioticSurplus, P2.EcologicalAllocation, P29.RedundancyBounds). The TESTED and ASSUMED claims are not kernels. No run this week has a DOI yet: the weekly publication (`releases/2026-W52.json`, 2026-12-28 06:05 UTC) is marked incomplete, with the GitHub release done and Zenodo for 2026-12-21_P12 pending. The canon's plan therefore lists all seven as WAIT ("waiting for the run's Zenodo DOI from the weekly release").

## Service candidates and re-certifications

Gates: replay = all five stages (denylist, compile, statement match, axiom audit, kernel replay) in the run's certification.json; axioms = only propext, Classical.choice, Quot.sound, no sorry; proven = label PROVEN, not trivial, not closed by a single tactic; DOI+sha = DOI present and sealed statement sha256 in certification.json matches the index; epistemic = FORMALLY_PROVED in the index's current premise review; I3 = not held for a contradicted premise; AI = AI-1 to AI-12 of viridis-canon docs/auto_intake/README.md (AI-1 needs class A or B).

| item | class | replay | axioms | proven | DOI+sha | epistemic | I3 | AI-1..12 | result |
|---|---|---|---|---|---|---|---|---|---|
| P12.PoolStoichiometry | unclassified (plan: WAIT) | pass | pass | pass | fail (sha matches; DOI pending) | fail (CONDITIONALLY_PROVED: M-PoolFixedCN untested) | pass | pending (AI-1: not yet classified A/B) | not added: DOI and epistemic gates |
| P13.ProportionalShare | unclassified (plan: WAIT) | pass | pass | pass | fail (DOI pending) | fail (CONDITIONALLY_PROVED: M-CommensurableContributions, M-ContributionCapturesInput untested) | pass | pending | not added: DOI and epistemic gates |
| P27.NetRegenerative | unclassified (plan: WAIT) | pass | pass | pass | fail (DOI pending) | fail (CONDITIONALLY_PROVED: M-ConstantCarbonIntensity, M-LinearRemovalRate untested) | pass | pending | not added: DOI and epistemic gates |
| P29.RedundancyBounds | unclassified (plan: WAIT) | pass | pass | pass | fail (DOI pending) | fail (CONDITIONALLY_PROVED: M-MaxSimilarityNovelty untested) | pass | pending | not added: DOI and epistemic gates |
| RECERT-multi-ring-alignment (P2.MultiRingAlignment) | RECERT by its P2 task (P2-T010); not yet classed in the canon (plan: WAIT) | pass | pass | pass | fail (DOI pending) | pass (FORMALLY_PROVED, no premises) | pass | n/a (RECERT never enters as a kernel) | A5 route "proven": runs/2026-12-22_P2; nothing queued; backing unchanged |
| RECERT-symbiotic-surplus (P2.SymbioticSurplus) | RECERT by P2-T011; not yet classed in the canon (plan: WAIT) | pass | pass | pass | fail (DOI pending) | pass (FORMALLY_PROVED, no premises) | pass | n/a | A5 route "proven": runs/2026-12-25_P2; nothing queued; backing unchanged |
| RECERT-ecological-allocation (P2.EcologicalAllocation) | RECERT by P2-T012; not yet classed in the canon (plan: WAIT) | pass | pass | pass | fail (DOI pending) | fail (CONDITIONALLY_PROVED: M-QuadraticRetrofitBenefit untested) | pass | n/a | A5 route "proven": runs/2026-12-26_P2; nothing queued; backing unchanged |
| RECERT-restoration (P2.Restoration) | RECERT | pass | pass | pass | pass | fail (CONDITIONALLY_PROVED: M-Nucleation now SUPPORTED, still conditional) | pass | n/a | A5 route "proven": runs/2026-10-31_P2; nothing queued; backing unchanged |
| RECERT-afforestation (P2.Afforestation) | RECERT | pass | pass | pass | pass | fail (CONDITIONALLY_PROVED: M-Nucleation SUPPORTED, M-SeedYield untested) | pass | n/a | A5 route "proven": runs/2026-11-01_P2; nothing queued; backing unchanged |
| RECERT-harmonization (P2.Harmonization) | RECERT | pass | pass | pass | pass | fail (CONDITIONALLY_PROVED: M-QuadraticStewards untested) | pass | n/a | A5 route "proven": runs/2026-11-02_P2; nothing queued; backing unchanged |
| RECERT-carbon-continuity (P2.CarbonContinuity) | RECERT | pass | pass | pass | pass | fail (CONDITIONALLY_PROVED: M-TwoPoolLinear untested) | pass | n/a | A5 route "proven": runs/2026-10-29_P2; nothing queued; backing unchanged |
| RECERT-tempo (P2.Tempo) | RECERT | pass | pass | pass | pass | fail (CONDITIONALLY_PROVED: M-HasteNeglect untested) | pass | n/a | A5 route "proven": runs/2026-11-21_P2; nothing queued; backing unchanged |
| RECERT-decision-information-capacity (P2.DecisionInformationCapacity) | RECERT | pass | pass | pass | pass | fail (CONDITIONALLY_PROVED: P-LandauerLearning untested) | pass | n/a | A5 route "proven": runs/2026-12-13_P2; nothing queued; backing unchanged (first listed by this review; classed RECERT in the canon since W50) |
| P29.StandingRatchet (carried over from W50) | A (LIVE, standing-ratchet-recognition) | pass | pass | pass | pass (10.5281/zenodo.25178715) | pass (FORMALLY_PROVED, no premises) | pass | pass (entered by the canon's nightly) | already ENTERED/LIVE: [viridis-canon#285](https://github.com/jdhart81/viridis-canon/pull/285), merged 2026-12-28 10:37 UTC. ViridisOS refresh by this review: [viridisos#75](https://github.com/jdhart81/viridisos/pull/75), merged 2026-12-28 with checks green |

No auto-intake PR for any of this week's statements was open in viridis-canon or viridisos at review time. The three P2 re-certification statements are WAIT in the canon's plan and not yet classed RECERT in `os/research_statements.json`; they were routed through A5 as RECERT items by their P2 task titles, and A5 returned "proven" for each, so nothing was added to `projects/P2/tasks.json`. P2-T013 (P2.ShadowPriceCapacity) remains queued.

ViridisOS refresh: viridisos#74 was built from canon 69bc20c about eleven seconds after viridis-canon#285 (146211f) entered P29.StandingRatchet, so ViridisOS listed 14 kernels against the canon's 15. Because P29.StandingRatchet passes every gate of this review, the review ran `tools/refresh_from_canon.py --canon viridis-canon` at 146211f; the diff touches only `runtime/canon_auto_kernels.json` (14 to 15 kernels) and `run_all_tests.sh` passed 143 of 143. It opened viridisos#75 and merged it once its checks were green.

Held (for information, canon I3): P10.FactorInterval and P7.HabitatThreshold stay HELD_PREMISE_CONTRADICTED; the live kernel `ghg-inventory-scope-partition` (P10.InventoryPartition) stays under `held_after_entry` (M-LinearEmissionFactor contradicted by runs/2026-12-21_P12 C2). This review changes no live kernel.

Carried over (for information): during W52 the canon's nightly auto-intake entered P29.KindSeparatedCover (viridis-canon#279) and P29.LikeForLikeCover (#282), and ViridisOS refreshes #71, #73 and #74 merged through the engine's sweep; the canon's plan still lists P7.SpeciesArea, P8.LandEquivalentRatio, P8.LightBudget, P9.EquivalentSoilMass and P9.SoilTurnover as candidates for the nightly (AI-8, one kernel per night).

## What this does not establish

PROVEN covers the sealed Lean statement only, not its ecological or physical interpretation; nothing here is field-validated; the Intelligence Bound is a conjecture and is not proven.
