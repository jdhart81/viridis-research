# Service review 2026-W46 (automated, 2026-12-04)

Week 2026-11-09 to 2026-11-15 (Mon to Sun, America/New_York). Sources: viridis-research `index/certified.json`, `runs/`, `outcomes/`; viridis-canon `os/research_statements.json` and `python3 -m canon_core auto-intake plan` at canon main e3b2a90; viridisos `runtime/canon_auto_kernels.json` (in step with canon main: 2 live auto kernels).

## Runs this week

| date | project | task | labels | DOI | title |
|---|---|---|---|---|---|
| 2026-11-09 | P1 | P1-T003 | PROVEN 1 | 10.5281/zenodo.24281787 | A machine-checked raster bridge for Trees Cannot Cut: single-pixel insertion preserves enc - C8 + chi |
| 2026-11-10 | P1 | P1-T004 | PROVEN 1 | 10.5281/zenodo.24281796 | A machine-checked raster bridge for Trees Cannot Cut: enclosed 4-components equal C8 minus the Euler characteristic on every finite raster |
| 2026-11-12 | P4 | P4-T001 | TESTED 1 | 10.5281/zenodo.24281803 | Do wildfires that start in smaller barrier compartments end smaller? A re-executed pre-registered confirmatory test in northeast Washington |
| 2026-11-13 | P5 | P5-T001 | ASSUMED 2 | - | Two Corrections to Early Intelligence Bound Sources: An Inconsistent Axiom and Finite Compensation Under a Power Ceiling |
| 2026-11-14 | P5 | P5-T002 | ASSUMED 1, PROVEN 1 | 10.5281/zenodo.24281822 | A Correction Note on an Early Intelligence Bound Source: The Unrestricted Axiom Is False as Written |
| 2026-11-15 | P3 | P3-T002 | PROVEN 1 | 10.5281/zenodo.24281827 | Loop Mass Balance for a Single-Material Recovery Loop: A Lean Proof |
| 2026-11-11 | P4 | - | - | - | P4 nightly failed (category scope, output contract); no run merged |

## Service candidates and re-certifications

Gates: replay = all five stages (denylist, compile, statement match, axiom audit, kernel replay) in the run's certification.json; axioms = only propext, Classical.choice, Quot.sound, no sorry; proven = label PROVEN, not trivial, not closed by a single tactic; DOI+sha = DOI present and sealed statement sha256 matches the index; epistemic = FORMALLY_PROVED; AI = AI-1 to AI-12 of viridis-canon docs/auto_intake/README.md.

| item | class | replay | axioms | proven | DOI+sha | epistemic | AI-1..12 | result |
|---|---|---|---|---|---|---|---|---|
| P3.LoopMassBalance (2026-11-15, [10.5281/zenodo.24281827](https://doi.org/10.5281/zenodo.24281827)) | A | pass | pass | pass | pass | pass (FORMALLY_PROVED) | pass (verified and merged by the nightly) | already ENTERED/LIVE (not added by this review) as `loop-mass-balance` via [viridis-canon#218](https://github.com/jdhart81/viridis-canon/pull/218) |

Also proven this week, class C (no buyer decision, logged as DECLINED in the ledger, never entered): P1.Insertion (2026-11-09), P1.Bridge (2026-11-10), P5.UnrestrictedBoundFalse (2026-11-14).

The live restoration, afforestation, harmonization and carbon-continuity kernels (RECERT-restoration, RECERT-afforestation, RECERT-harmonization) were not re-proved this week; their last proofs (2026-10-29 to 2026-11-02) predate this review window.

## What this does not establish

PROVEN covers the sealed Lean statement only, not its ecological or physical interpretation; nothing here is field-validated; the Intelligence Bound is a conjecture and is not proven.
