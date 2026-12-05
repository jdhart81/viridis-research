# Service review 2026-W47 (automated, 2026-12-04)

Week 2026-11-16 to 2026-11-22 (Mon to Sun, America/New_York). Sources: viridis-research `index/certified.json`, `runs/`, `outcomes/`; viridis-canon `os/research_statements.json` and `python3 -m canon_core auto-intake plan` at canon main e3b2a90; viridisos `runtime/canon_auto_kernels.json` (in step with canon main: 2 live auto kernels).

## Runs this week

| date | project | task | labels | DOI | title |
|---|---|---|---|---|---|
| 2026-11-16 | P3 | P3-T003 | PROVEN 1 | 10.5281/zenodo.24456101 | Cascaded Recovery Bounds: A Lean Proof that a Cascade of Imperfect Stages Beats Each of Its Stages |
| 2026-11-17 | P3 | P3-T004 | PROVEN 1 | 10.5281/zenodo.24456116 | A Recovery-Adjusted Work Floor: A Lean Proof that Recovered Supply Lowers, and Exactly Attains, the Fresh-Supply Requirement |
| 2026-11-18 | P3 | P3-T005 | ASSUMED 1, PROVEN 1 | 10.5281/zenodo.24456121 | Cyclic Industrial Symbiosis: A Lean Proof of the N-Partner Product Condition |
| 2026-11-19 | P5 | P5-T003 | PROVEN 2 | 10.5281/zenodo.24456129 | A Correction Note on Two Early Intelligence Bound Sources: The Unrestricted Axiom Is False, and "No Finite Compensation" Proves Finite Compensation |
| 2026-11-20 | P2 | P2-T014 | ASSUMED 1 | - | Re-certifying the Viridis OS Decision Kernels: Four Proved Cores and a Reconstructed Statement for the Tempo Cadence Kernel |
| 2026-11-21 | P2 | P2-T015 | PROVEN 1 | 10.5281/zenodo.24456138 | Re-certifying the Tempo Cadence Kernel of Viridis OS: A Lean Proof of its Six-Part Cost-Model Core |
| 2026-11-22 | P2 | P2-T006 | ASSUMED 2 | - | Re-certifying the Live Viridis OS Decision Kernels: Sealed-Statement Proposals for Decision-Information Capacity and Multi-Ring Alignment |

## Service candidates and re-certifications

Gates: replay = all five stages (denylist, compile, statement match, axiom audit, kernel replay) in the run's certification.json; axioms = only propext, Classical.choice, Quot.sound, no sorry; proven = label PROVEN, not trivial, not closed by a single tactic; DOI+sha = DOI present and sealed statement sha256 matches the index; epistemic = FORMALLY_PROVED; AI = AI-1 to AI-12 of viridis-canon docs/auto_intake/README.md.

| item | class | replay | axioms | proven | DOI+sha | epistemic | AI-1..12 | result |
|---|---|---|---|---|---|---|---|---|
| P3.CascadedRecovery (2026-11-16, [10.5281/zenodo.24456101](https://doi.org/10.5281/zenodo.24456101)) | B, strengthens loop-mass-balance | pass | pass | pass | pass | pass (FORMALLY_PROVED) | pass (verified and merged by the nightly) | already ENTERED/LIVE (not added by this review) as `cascaded-recovery-virgin-share` via [viridis-canon#221](https://github.com/jdhart81/viridis-canon/pull/221) |
| P3.RecoveryWorkFloor (2026-11-17, [10.5281/zenodo.24456116](https://doi.org/10.5281/zenodo.24456116)) | unclassified (plan: CANDIDATE, not yet drafted) | pass | pass | pass | pass | pass (FORMALLY_PROVED) | pending (no package drafted yet) | queued for the nightly auto-intake (one kernel per night, AI-8); the nightly has drafted no new candidate since viridis-canon#224 opened on 2026-12-01 |
| P3.CyclicSymbiosis (2026-11-18, [10.5281/zenodo.24456121](https://doi.org/10.5281/zenodo.24456121)) | B (proposed in open PR #224, strengthens reciprocity-corridor) | pass | pass | pass | pass | pass (FORMALLY_PROVED) | unclear: AI-4 not met, canon CI `deposit-verify` CANCELLED after 90 min on 2026-12-01; PR branch is behind main | not added: [viridis-canon#224](https://github.com/jdhart81/viridis-canon/pull/224) open, checks not green, so not merged; flagged by the nightly in viridis-engine#62 on 12-02, 12-03 and 12-04 |
| P5.CompensationUnderCeiling (2026-11-19, [10.5281/zenodo.24456129](https://doi.org/10.5281/zenodo.24456129)) | unclassified (plan: CANDIDATE, not yet drafted) | pass | pass | pass | pass | pass (FORMALLY_PROVED) | pending (no package drafted yet) | queued for the nightly auto-intake (one kernel per night, AI-8); the nightly has drafted no new candidate since viridis-canon#224 opened on 2026-12-01 |
| P2.Tempo (2026-11-21, [10.5281/zenodo.24456138](https://doi.org/10.5281/zenodo.24456138)) | RECERT (live Tempo cadence kernel, os/functions/tempo) | pass | pass | pass | pass | FAIL (CONDITIONALLY_PROVED) | n/a (RECERT is never entered as a new kernel); ledger decision in [viridis-canon#220](https://github.com/jdhart81/viridis-canon/pull/220) | not added: fails epistemic gate (CONDITIONALLY_PROVED on premise M-HasteNeglect); live kernel pins no sealed statement hash (not in os/admissions.json; os/functions/tempo/function.json has no statement sha256); and no re-certification mechanism is defined in viridis-canon or viridis-engine (only the phrase "re-certification path (weekly screen)" in docs/auto_intake/README.md and the ledger) |

The live restoration, afforestation and harmonization kernels (RECERT-restoration, RECERT-afforestation, RECERT-harmonization) were not re-proved this week. P2.Tempo is the only RECERT item proven this week.

## What this does not establish

PROVEN covers the sealed Lean statement only, not its ecological or physical interpretation; nothing here is field-validated; the Intelligence Bound is a conjecture and is not proven.
