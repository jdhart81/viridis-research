# Service review 2026-W48 (automated, 2026-12-04)

Week 2026-11-23 to 2026-11-29 (Mon to Sun, America/New_York). Sources: viridis-research `index/certified.json`, `runs/`, `outcomes/`; viridis-canon `os/research_statements.json` and `python3 -m canon_core auto-intake plan` at canon main e3b2a90; viridisos `runtime/canon_auto_kernels.json` (in step with canon main: 2 live auto kernels).

## Runs this week

| date | project | task | labels | DOI | title |
|---|---|---|---|---|---|
| 2026-11-23 | P6 | P6-T001 | none | - | The formal core of a corridor-network kernel: minimal corridors, single-failure redundancy and route reliability (statement proposals) |
| 2026-11-24 | P6 | P6-T002 | PROVEN 1 | 10.5281/zenodo.24728924 | Trees are the minimal connected corridor networks, and therefore have no spare corridor: a note for corridor planners with a Lean proof |
| 2026-11-25 | P6 | P6-T003 | PROVEN 1 | 10.5281/zenodo.24728931 | One spare corridor is the least price of surviving any single corridor loss: a note for corridor planners with a Lean proof |
| 2026-11-26 | P6 | P6-T004 | PROVEN 1, TESTED 1 | 10.5281/zenodo.24729040 | A route is no stronger than its weakest link, and alternatives never hurt: serial and parallel route reliability with a Lean proof |
| 2026-11-27 | P7 | P7-T001 | none | - | Persistence thresholds for a habitat-loss kernel: proposed formal statements for the Levins threshold and power-law species-area bounds |
| 2026-11-28 | P7 | P7-T002 | PROVEN 1 | 10.5281/zenodo.24729061 | The Levins extinction threshold under habitat loss: a Lean proof of the sign of the growth term |
| 2026-11-29 | P10 | P10-T001 | none | - | Inventory Arithmetic for Greenhouse-Gas Ledgers: Proposed Sealed Statements for Scope Partition and Emission-Factor Intervals |

## Service candidates and re-certifications

Gates: replay = all five stages (denylist, compile, statement match, axiom audit, kernel replay) in the run's certification.json; axioms = only propext, Classical.choice, Quot.sound, no sorry; proven = label PROVEN, not trivial, not closed by a single tactic; DOI+sha = DOI present and sealed statement sha256 matches the index; epistemic = FORMALLY_PROVED; AI = AI-1 to AI-12 of viridis-canon docs/auto_intake/README.md.

| item | class | replay | axioms | proven | DOI+sha | epistemic | AI-1..12 | result |
|---|---|---|---|---|---|---|---|---|
| P6.MinimalNetwork (2026-11-24, [10.5281/zenodo.24728924](https://doi.org/10.5281/zenodo.24728924)) | unclassified (plan: CANDIDATE, not yet drafted) | pass | pass | pass | pass | pass (FORMALLY_PROVED) | pending (no package drafted yet) | queued for the nightly auto-intake (one kernel per night, AI-8); the nightly has drafted no new candidate since viridis-canon#224 opened on 2026-12-01 |
| P6.SingleFailureRobust (2026-11-25, [10.5281/zenodo.24728931](https://doi.org/10.5281/zenodo.24728931)) | unclassified (plan: CANDIDATE, not yet drafted) | pass | pass | pass | pass | pass (FORMALLY_PROVED) | pending (no package drafted yet) | queued for the nightly auto-intake (one kernel per night, AI-8); the nightly has drafted no new candidate since viridis-canon#224 opened on 2026-12-01 |
| P6.SerialParallel (2026-11-26, [10.5281/zenodo.24729040](https://doi.org/10.5281/zenodo.24729040)) | unclassified (plan: CANDIDATE, not yet drafted) | pass | pass | pass | pass | FAIL (CONDITIONALLY_PROVED) | not reached | not added: fails epistemic gate (CONDITIONALLY_PROVED); cannot become a service candidate until its premises are reviewed and supported |
| P7.HabitatThreshold (2026-11-28, [10.5281/zenodo.24729061](https://doi.org/10.5281/zenodo.24729061)) | unclassified (plan: CANDIDATE, not yet drafted) | pass | pass | pass | pass | FAIL (CONDITIONALLY_PROVED) | not reached | not added: fails epistemic gate (CONDITIONALLY_PROVED); cannot become a service candidate until its premises are reviewed and supported |

The live restoration, afforestation, harmonization and carbon-continuity kernels (RECERT-restoration, RECERT-afforestation, RECERT-harmonization) were not re-proved this week; their last proofs (2026-10-29 to 2026-11-02) predate this review window.

## What this does not establish

PROVEN covers the sealed Lean statement only, not its ecological or physical interpretation; nothing here is field-validated; the Intelligence Bound is a conjecture and is not proven.
