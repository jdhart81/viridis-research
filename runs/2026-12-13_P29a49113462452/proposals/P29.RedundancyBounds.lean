import Mathlib

/-!
# P29 · Complexity net of spatial redundancy: elementary bounds (proposal, rung extension)

The Standing Ledger's complexity score multiplies one site-level richness score by connected
area. It has no term for how much patches differ from one another, so two identical patches
count twice. This module proposes a redundancy-discounted total and four bounds for it, plus
one monotonicity fact about appending a patch at the end of the order.

Model: patches `0, …, n - 1` in a fixed order, with weights `k i` (for example, area times a
site-level score) and a similarity `s i j` for `j < i`, read as "how much of patch `i` is
already represented by the earlier patch `j`" (`0` = nothing in common, `1` = an exact copy).
- `maxPrev s i m` is the largest of `s i 0, …, s i (m - 1)`, started from `0`. When every
  `s i j ≥ 0` and `m ≥ 1` this is the ordinary maximum over `j < m`.
- `novelty s 0 = 1` and, for `i ≥ 1`, `novelty s i = 1 - max_{j < i} s i j`.
- `distinct k s n = ∑_{i < n} k i * novelty s i`.

The definitions are stated over any ordered ring, so that the sanity checks below can be run by
`decide +kernel` over `ℚ` (plain `decide` stalls on rational arithmetic outside the kernel).
The `Statement` is over `ℝ`.

`Statement`: for all weights `k ≥ 0` and similarities with `0 ≤ s i j ≤ 1` for `j < i`,
(a) `distinct n ≤ ∑_{i < n} k i`;
(b) `k 0 ≤ distinct n` for `n ≥ 1`;
(c) if `s n j = 1` for some `j < n`, then `distinct (n + 1) = distinct n` (an exact copy adds
    nothing);
(d) if `s i j = 0` for all `j < i < n`, then `distinct n = ∑_{i < n} k i`;
(e) `distinct n ≤ distinct (n + 1)` (appending a patch at the end of the order never lowers
    the total).

The statement does NOT say that `distinct` never falls when a patch is inserted earlier in the
order or when the order is re-sorted. That is open, and a sanity check below shows that
for similarity data no set of compositions could produce it does fall. Weights and similarities
are inputs that the statement does not check. The measure is a diagnostic and is not part of any
certified score.
-/

namespace ViridisStatements.P29.RedundancyBounds

open Finset

variable {α : Type*} [Ring α] [LinearOrder α]

/-- `maxPrev s i m = max (0, s i 0, …, s i (m - 1))`: the largest similarity of patch `i` to
the first `m` patches, started from `0`. -/
def maxPrev (s : ℕ → ℕ → α) (i : ℕ) : ℕ → α
  | 0 => 0
  | m + 1 => max (maxPrev s i m) (s i m)

/-- Novelty of patch `i` against the patches before it: `1` for the first patch, and
`1 - max_{j < i} s i j` afterwards. -/
def novelty (s : ℕ → ℕ → α) : ℕ → α
  | 0 => 1
  | i + 1 => 1 - maxPrev s (i + 1) (i + 1)

/-- Redundancy-discounted total of the first `n` patches: `∑_{i < n} k i * novelty s i`. -/
def distinct (k : ℕ → α) (s : ℕ → ℕ → α) (n : ℕ) : α :=
  ∑ i ∈ range n, k i * novelty s i

/-- **Proposed target `P29.RedundancyBounds`.** For nonnegative weights and similarities in
`[0, 1]` (for `j < i`): (a) upper bound by the undiscounted total; (b) lower bound by the first
patch's weight; (c) an exact copy adds nothing; (d) with no similarity at all, nothing is
discounted; (e) appending a patch at the end never lowers the total. -/
def Statement : Prop :=
  ∀ (k : ℕ → ℝ) (s : ℕ → ℕ → ℝ),
    (∀ i, 0 ≤ k i) →
    (∀ i j, j < i → 0 ≤ s i j ∧ s i j ≤ 1) →
      (∀ n, distinct k s n ≤ ∑ i ∈ range n, k i) ∧
      (∀ n, 1 ≤ n → k 0 ≤ distinct k s n) ∧
      (∀ n, (∃ j, j < n ∧ s n j = 1) → distinct k s (n + 1) = distinct k s n) ∧
      (∀ n, (∀ i j, j < i → i < n → s i j = 0) → distinct k s n = ∑ i ∈ range n, k i) ∧
      (∀ n, distinct k s n ≤ distinct k s (n + 1))

/-! ## Sanity checks (over `ℚ`, by `decide +kernel`)

Three patches with weights `10, 10, 5`. -/

/-- Weights used in the checks. -/
def k3 : ℕ → ℚ := fun i => if i = 0 then 10 else if i = 1 then 10 else 5

/-- Patch 1 is an exact copy of patch 0; patch 2 shares half with patch 0 and nothing with 1. -/
def sCopy : ℕ → ℕ → ℚ := fun i j =>
  if i = 1 ∧ j = 0 then 1 else if i = 2 ∧ j = 0 then 1/2 else 0

/-- No two patches have anything in common. -/
def sZero : ℕ → ℕ → ℚ := fun _ _ => 0

/-- Patch 1 shares 3/10 with patch 0. -/
def sPart : ℕ → ℕ → ℚ := fun i j => if i = 1 ∧ j = 0 then 3/10 else 0

/-- The maximum is over earlier patches: patch 2 against `{0, 1}` in `sCopy` is `1/2`. -/
example : maxPrev sCopy 2 2 = 1/2 := by decide +kernel

/-- Novelties under `sCopy`: `1, 0, 1/2`. -/
example : novelty sCopy 0 = 1 ∧ novelty sCopy 1 = 0 ∧ novelty sCopy 2 = 1/2 := by decide +kernel

/-- An exact copy adds nothing (part c): with patch 1 a copy of patch 0,
`distinct 2 = distinct 1 = 10`. -/
example : distinct k3 sCopy 2 = 10 ∧ distinct k3 sCopy 1 = 10 := by decide +kernel

/-- Totals under `sCopy`: `distinct 3 = 10 + 0 + 5/2 = 25/2`, against an undiscounted 25
(part a), and at least `k 0 = 10` (part b). -/
example : distinct k3 sCopy 3 = 25/2 ∧ ∑ i ∈ range 3, k3 i = 25 ∧ k3 0 ≤ distinct k3 sCopy 3 := by
  decide +kernel

/-- With no similarity nothing is discounted (part d): `distinct 3 = 25`. -/
example : distinct k3 sZero 3 = 25 := by decide +kernel

/-- Intermediate similarity discounts in proportion: `distinct 2 = 10 + 10 * 7/10 = 17`. -/
example : distinct k3 sPart 2 = 17 := by decide +kernel

/-- The empty landscape has total `0`. -/
example : distinct k3 sCopy 0 = 0 := by decide +kernel

/-! ## Negative controls -/

/-- Part (c) needs an exact copy: at similarity `3/10` the second patch adds `7`. -/
example : distinct k3 sPart 2 ≠ distinct k3 sPart 1 := by decide +kernel

/-- Part (b) needs `k ≥ 0`: with weights `10, -10` and no similarity, `distinct 2 = 0 < 10`. -/
example : ¬ ((fun i : ℕ => if i = 0 then (10 : ℚ) else -10) 0 ≤
    distinct (fun i : ℕ => if i = 0 then (10 : ℚ) else -10) sZero 2) := by decide +kernel

/-- Part (e) needs `s ≤ 1`: a similarity of `2` gives novelty `-1`, and appending the patch
lowers the total from `10` to `0`. -/
example : distinct k3 (fun _ _ => (2 : ℚ)) 2 < distinct k3 (fun _ _ => (2 : ℚ)) 1 := by decide +kernel

/-- Inserting a patch earlier in the order can lower `distinct` for arbitrary similarity data
(this is why the statement says nothing about insertion). Order `A, B` with `k = 1, 10` and
`s(B, A) = 1/2` gives `1 + 5 = 6`. Inserting `C` (weight `1`) first, with `s(A, C) = 1` and
`s(B, C) = 9/10`, gives `1 + 0 + 1 = 2 < 6`. No set of compositions produces these numbers
(`A` would equal `C`, so `s(B, C)` would equal `s(B, A)`); whether `distinct` can fall for
similarities that come from compositions is left open. -/
example :
    distinct (fun i : ℕ => if i = 0 then (1 : ℚ) else 10)
      (fun i j => if i = 1 ∧ j = 0 then 1/2 else 0) 2 = 6 ∧
    distinct (fun i : ℕ => if i = 2 then (10 : ℚ) else 1)
      (fun i j => if i = 1 ∧ j = 0 then 1 else if i = 2 ∧ j = 0 then 9/10
        else if i = 2 ∧ j = 1 then 1/2 else 0) 3 = 2 := by
  decide +kernel

end ViridisStatements.P29.RedundancyBounds
