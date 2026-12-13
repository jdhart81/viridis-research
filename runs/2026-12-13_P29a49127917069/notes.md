# P29-T006 lab notebook (2026-12-13)

Task: prove the sealed statement `P29.KindSeparatedCover` (sealed by D-074, sha256 2dff91bf...).

## Start of session
- Prior runs: T005 (proposal of this statement), T004 (RedundancyBounds proposal), T003 (proof of
  LikeForLikeCover, PASSED). None of their notes list Aristotle projects, so nothing was pending.
- Aristotle was not used tonight (the proof closed by hand on the first attempt).

## Frontier duty (M-Nucleation): no plan proposed
The T004 and T005 notebooks record repeated searches for island-size-resolved applied-nucleation
outcome data. The only decisive public file found (the Zahawi et al. 2013 recruit data) has already
been opened by earlier P29 runs and is the outcome file of the registered plan
P12-NucleationIslandSize, so it is not unopened data. The Kulikowski et al. 2022 demography files
have no island-size code, and the seed-rain dataset (NSF PAR 10677798) measures seed input, not
whether clusters shrink or grow. Dryad is blocked by the proxy. I know of no other public outcome
data, unopened by this project, with per-cluster sizes and survival/growth fates in plain CSV/JSON
form, so no plan is proposed tonight and M-Nucleation stays untested.

## Main task
Proof file: `out/proofs/P29.KindSeparatedCover.lean`. `viridis-lean-check` result: PASSED
(axioms propext, Classical.choice, Quot.sound; about 3 minutes wall clock).

Development (adapted from the T003 proof of LikeForLikeCover, not copied from the context file):
- `econ_refused` (part 1): unfold `applyCover`; the kind disjunct `d.kind ≠ 0 ∨ s.kind = 0`
  is false when `d.kind = 0` and `s.kind ≠ 0`, so the `if` takes its else branch.
- `attempt_static`: one attempt leaves `kind`, `cls`, `basin` of every node unchanged
  (`applyCover` writes only `s.out` and `d.cover`).
- `kind_fixed` (part 3): induction on the history using `attempt_static`.
- `attempt_cover`: if an attempt changes node j's cover then j is the target, the source differs
  from j and `coverOK` holds (unchanged from T003).
- `eco_isolated` (part 2): induction on the history; the hypothesis is carried by
  `attempt_static`; any accepted attempt into j would need a source that is ecological (kind
  disjunct, since j is ecological), in j's basin and of class ≥ j's, contradicting the hypothesis.
- `pair_conservation`, `sum_upd`, `attempt_double_entry`, `double_entry` (part 4): unchanged
  from T003 apart from the namespace; the proofs never destructure `coverOK`, so the extra
  conjunct did not affect them.

What failed: nothing; the first draft passed. The only edit relative to T003 was the
`coverOK` destructuring in part 2, which now has the kind conjunct first.

## What this settles and what it does not
Settles: the bookkeeping of rule L5 (viridis-eco-funding 0.4.0) under Lean v4.28.0 + pinned
Mathlib, for every horizon, reserve rate and history. Does not settle: whether any kind code,
class, basin or reading corresponds to anything real, whether economic and ecological value are in
fact non-substitutable, or any field outcome.

## Open questions / next steps
- P29.RedundancyBounds (T004 proposal) status: see status.json; if sealed, prove it.
- A possible next rung: show that ecological cover reachable by any history is bounded by the
  total assignable ecological gain in the basin (a kind-restricted conservation law).

## Premise review
Filed for P29.KindSeparatedCover, reusing M-ClassBasinEquivalence (same id and text as T005's
review of LikeForLikeCover). The kind rule itself is a normative strong-sustainability choice,
not a claim about nature, so it is not listed as a premise.

## Paper
Extended the T005 paper: new section "The proof of P29.KindSeparatedCover" with key lemmas in a
listings block; the kind section is now about the sealed statement; results, limitations,
reproducibility and changelog updated. Compiles with latexmk -pdf (build files removed).
