import Mathlib

/-!
# P17 · Diversity loss in a small population (proposal, rung `known`)

Model (Wright 1931; Crow and Kimura 1970): under Wright–Fisher genetic drift with effective
size `N t` in generation `t`, expected heterozygosity obeys
`H (t + 1) = (1 - 1 / (2 * N t)) * H t`.
This module states the arithmetic consequences of that recursion and nothing else.

- `factor n = 1 - 1 / (2 * n)`: the fraction of heterozygosity kept in one generation at
  effective size `n`. For `n ≥ 1` it lies in `[1/2, 1)`.
- `predicted H₀ N t = H₀ * ∏_{i < t} factor (N i)`: the closed form.

The definitions are stated over any field, so that the sanity checks below can be run by
`decide +kernel` over `ℚ`. The `Statement` is over `ℝ`.

`Statement`: for every `H N : ℕ → ℝ` with `0 ≤ H 0`, `1 ≤ N t` for all `t`, and the recursion
for all `t`,
1. closed form: `H t = predicted (H 0) N t` for all `t`;
2. no gain: `H (t + 1) ≤ H t` for all `t`;
3. constant size: if `N i = c` for all `i`, then `H t = H 0 * factor c ^ t` for all `t`.

The model is Wright–Fisher drift only: no mutation, migration or selection, and `N t` is the
*effective* size, not the census count. The statement makes no claim about any real
population or about which value of `N` applies to one.
-/

namespace ViridisStatements.P17.HeterozygosityDecay

open Finset

variable {α : Type*} [Field α]

/-- Fraction of heterozygosity kept in one generation of drift at effective size `n`:
`1 - 1 / (2 n)`. -/
def factor (n : α) : α := 1 - 1 / (2 * n)

/-- Closed form for heterozygosity after `t` generations:
`H₀ * ∏_{i < t} (1 - 1 / (2 N i))`. -/
def predicted (H₀ : α) (N : ℕ → α) (t : ℕ) : α :=
  H₀ * ∏ i ∈ range t, factor (N i)

/-- **Proposed sealed target `P17.HeterozygosityDecay`.** If heterozygosity follows the
Wright–Fisher drift recursion with effective sizes `N t ≥ 1` and starts nonnegative, then
(1) it equals the product closed form, (2) it never increases, and (3) with constant size `c`
it equals `H 0 * (1 - 1 / (2 c)) ^ t`. -/
def Statement : Prop :=
  ∀ (H N : ℕ → ℝ),
    0 ≤ H 0 →
    (∀ t, 1 ≤ N t) →
    (∀ t, H (t + 1) = factor (N t) * H t) →
      (∀ t, H t = predicted (H 0) N t) ∧
      (∀ t, H (t + 1) ≤ H t) ∧
      (∀ c : ℝ, (∀ i, N i = c) → ∀ t, H t = H 0 * factor c ^ t)

/-! ## Sanity checks (over `ℚ`, by `decide +kernel`) -/

/-- Constant effective size `50`. -/
def N50 : ℕ → ℚ := fun _ => 50

/-- At `N = 50` one generation keeps `1 - 1/100 = 99/100` of heterozygosity. -/
example : factor (50 : ℚ) = 99/100 := by decide +kernel

/-- At `N = 1`, the smallest size the statement allows, one generation keeps half. -/
example : factor (1 : ℚ) = 1/2 := by decide +kernel

/-- Worked example: `N = 50`, `H₀ = 0.8`, `t = 20` gives `H₂₀ = 0.8 · 0.99²⁰ ≈ 0.654`. -/
example : predicted (4/5 : ℚ) N50 20 = 4/5 * (99/100) ^ 20 ∧
    (654/1000 : ℚ) < predicted (4/5) N50 20 ∧ predicted (4/5 : ℚ) N50 20 < 655/1000 := by
  decide +kernel

/-- The closed form with no generations elapsed is `H₀`. -/
example : predicted (4/5 : ℚ) N50 0 = 4/5 := by decide +kernel

/-- A bottleneck generation drains more: sizes `50, 2, 50` keep
`0.99 · 0.75 · 0.99 ≈ 0.735`, against `0.99³ ≈ 0.970` at constant `50`. -/
example : predicted (1 : ℚ) (fun i => if i = 1 then 2 else 50) 3 < 74/100 ∧
    97/100 < predicted (1 : ℚ) N50 3 := by
  decide +kernel

/-! ## Negative controls -/

/-- The model needs `N ≥ 1` (or at least `N > 1/2`): at `N = 1/4` the factor is `-1`. -/
example : factor (1/4 : ℚ) = -1 := by decide +kernel

/-- With `N = 1/4` the recursion makes heterozygosity negative after one generation and then
increase again, so part 2 ("never increases") fails without the hypothesis `1 ≤ N t`. -/
example : predicted (1 : ℚ) (fun _ => 1/4) 1 < 0 ∧
    predicted (1 : ℚ) (fun _ => 1/4) 1 < predicted (1 : ℚ) (fun _ => 1/4) 2 := by
  decide +kernel

end ViridisStatements.P17.HeterozygosityDecay
