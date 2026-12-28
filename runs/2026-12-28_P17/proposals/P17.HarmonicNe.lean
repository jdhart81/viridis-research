import Mathlib

/-!
# P17 · One bottleneck caps effective size (proposal, rung `known`)

Model (Wright 1931; Crow and Kimura 1970): over `t` generations with effective sizes
`N 0, …, N (t - 1)`, the effective size of the whole period is the harmonic mean
`ne N = t / ∑_i 1 / N i`. This module states three elementary bounds on that harmonic mean.

The definitions are stated over any field, so that the sanity checks below can be run by
`decide +kernel` over `ℚ`. The `Statement` is over `ℝ`.

`Statement`: for every `t ≥ 1` and `N : Fin t → ℝ` with `0 < N i` for all `i`,
1. every common lower bound `m ≤ N i` (in particular the smallest `N i`) satisfies `m ≤ ne N`;
2. `ne N ≤ (∑_i N i) / t` (harmonic mean at most the arithmetic mean);
3. `ne N ≤ t * N j` for every `j` (one bottleneck caps the effective size).

The `N i` are effective sizes per generation, not census counts; census and effective size
differ. The statement makes no claim about any real population or about how to estimate `N i`.
-/

namespace ViridisStatements.P17.HarmonicNe

open Finset

variable {α : Type*} [Field α]

/-- Effective size over `t` generations: the harmonic mean `t / ∑_i 1 / N i`. -/
def ne {t : ℕ} (N : Fin t → α) : α := (t : α) / ∑ i, 1 / N i

/-- Arithmetic mean `(∑_i N i) / t`, the planning error the statement guards against. -/
def arith {t : ℕ} (N : Fin t → α) : α := (∑ i, N i) / (t : α)

/-- **Proposed sealed target `P17.HarmonicNe`.** For positive per-generation effective sizes
over `t ≥ 1` generations, the harmonic-mean effective size (1) is at least any common lower
bound of the `N i`, in particular their minimum; (2) is at most their arithmetic mean; and
(3) is at most `t` times any single `N j`. -/
def Statement : Prop :=
  ∀ (t : ℕ), 1 ≤ t → ∀ (N : Fin t → ℝ), (∀ i, 0 < N i) →
    (∀ m : ℝ, (∀ i, m ≤ N i) → m ≤ ne N) ∧
    ne N ≤ arith N ∧
    (∀ j, ne N ≤ (t : ℝ) * N j)

/-! ## Sanity checks (over `ℚ`, by `decide +kernel`) -/

/-- Three generations at sizes `1000, 1000, 10`: one bottleneck generation. -/
def Nb : Fin 3 → ℚ := ![1000, 1000, 10]

/-- `Ne = 3 / (0.001 + 0.001 + 0.1) = 3 / 0.102 = 500/17 ≈ 29.4`. -/
example : ne Nb = 500/17 := by decide +kernel

/-- Part 1 and 3 at the bottleneck: `10 ≤ Ne ≤ 3 · 10 = 30`. -/
example : (10 : ℚ) ≤ ne Nb ∧ ne Nb ≤ 3 * Nb 2 := by decide +kernel

/-- Part 2: the arithmetic mean is `670`, far above `Ne`. -/
example : arith Nb = 670 ∧ ne Nb ≤ arith Nb := by decide +kernel

/-- Constant size: `Ne` equals that size, and parts 1 and 2 hold with equality. -/
example : ne (![50, 50, 50, 50] : Fin 4 → ℚ) = 50 ∧ arith (![50, 50, 50, 50] : Fin 4 → ℚ) = 50 := by
  decide +kernel

/-! ## Negative controls -/

/-- Using the arithmetic mean in place of `Ne` overstates it about 23-fold here
(`670 / (500/17) = 22.78`): more than 22-fold, less than 23-fold. -/
example : 22 * ne Nb < arith Nb ∧ arith Nb < 23 * ne Nb := by decide +kernel

/-- Part 2 needs `0 < N i`: with sizes `1, -2` the "harmonic mean" is `4`, above the
arithmetic mean `-1/2`. -/
example : ne (![1, -2] : Fin 2 → ℚ) = 4 ∧
    arith (![1, -2] : Fin 2 → ℚ) < ne (![1, -2] : Fin 2 → ℚ) := by
  decide +kernel

end ViridisStatements.P17.HarmonicNe
