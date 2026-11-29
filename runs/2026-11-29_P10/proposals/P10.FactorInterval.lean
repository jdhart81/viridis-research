import Mathlib

/-!
# P10 · Factor interval: how far an inventory total can move under bounded emission factors

An inventory over a finite set `s` of activities, with activity amounts `a i` and emission
factors `f i`, is `total s a f = ∑ i ∈ s, a i * f i` (restated here self-contained; it is the
same definition as in `P10.InventoryPartition`). Suppose each factor is known only within an
interval, `lo i ≤ f i ≤ hi i`, and every amount is non-negative.

`Statement`: for every type of activities `ι` with decidable equality, every `s`, `a`, `f`,
`lo`, `hi` with `lo i ≤ f i`, `f i ≤ hi i` and `0 ≤ a i` for every `i ∈ s`:
1. Bound. `total s a lo ≤ total s a f` and `total s a f ≤ total s a hi`.
2. Width. `total s a hi - total s a lo = ∑ i ∈ s, a i * (hi i - lo i)`, and it is `≥ 0`.
3. Tight. Both ends are attained: there is an admissible factor vector `g` (with
   `lo i ≤ g i ≤ hi i` on `s`) whose total is `total s a lo`, and one whose total is
   `total s a hi` (the witnesses are `g = lo` and `g = hi`).

The bounds `lo` and `hi` are inputs: the statement certifies no factor and no bound. The interval
is a worst case over all factor choices inside the bounds, not a confidence interval, and
correlated errors between factors are not modelled.
-/

namespace ViridisStatements.P10.FactorInterval

/-- Inventory total: activity amount times emission factor, summed over the activities `s`. -/
def total {ι : Type} (s : Finset ι) (a f : ι → ℝ) : ℝ :=
  ∑ i ∈ s, a i * f i

/-- **Proposed sealed target `P10.FactorInterval`.** -/
def Statement : Prop :=
  ∀ (ι : Type) [DecidableEq ι] (s : Finset ι) (a f lo hi : ι → ℝ),
    (∀ i ∈ s, lo i ≤ f i) → (∀ i ∈ s, f i ≤ hi i) → (∀ i ∈ s, 0 ≤ a i) →
    -- (1) bound
    (total s a lo ≤ total s a f ∧ total s a f ≤ total s a hi) ∧
    -- (2) width, and its sign
    (total s a hi - total s a lo = ∑ i ∈ s, a i * (hi i - lo i) ∧
      0 ≤ total s a hi - total s a lo) ∧
    -- (3) tight: both ends are attained by admissible factors (namely `lo` and `hi`)
    ((∃ g : ι → ℝ, (∀ i ∈ s, lo i ≤ g i ∧ g i ≤ hi i) ∧ total s a g = total s a lo) ∧
      (∃ g : ι → ℝ, (∀ i ∈ s, lo i ≤ g i ∧ g i ≤ hi i) ∧ total s a g = total s a hi))

/-! ## Sanity checks

Over `ℝ` these cannot be closed by `decide` (real equality is not decidable), so they are closed
by `norm_num` after unfolding, as in the other sealed modules over `ℝ`.

Worked example: activity `0` is 1000 kWh of grid electricity with factor known within
`[7/20, 9/20]` kg CO2e per kWh (central value `2/5`); activity `1` is 100 L of diesel with the
exact factor `27/10` kg CO2e per L. -/

/-- Activity amounts of the worked example. -/
def exAmount : Fin 2 → ℝ := ![1000, 100]

/-- Central factors of the worked example. -/
noncomputable def exFactor : Fin 2 → ℝ := ![2 / 5, 27 / 10]

/-- Lower factor bounds of the worked example. -/
noncomputable def exLo : Fin 2 → ℝ := ![7 / 20, 27 / 10]

/-- Upper factor bounds of the worked example. -/
noncomputable def exHi : Fin 2 → ℝ := ![9 / 20, 27 / 10]

/-- The worked example satisfies the hypotheses: bounds bracket the central factors and the
amounts are non-negative. -/
example : (∀ i, exLo i ≤ exFactor i) ∧ (∀ i, exFactor i ≤ exHi i) ∧ (∀ i, 0 ≤ exAmount i) := by
  refine ⟨?_, ?_, ?_⟩ <;> intro i <;> fin_cases i <;> norm_num [exLo, exHi, exFactor, exAmount]

/-- The interval is `[620, 720]` around the central total `670`, with width `100`, which equals
the amount-weighted factor width `1000 * (9/20 - 7/20) + 100 * 0`. -/
example : total Finset.univ exAmount exLo = 620 ∧ total Finset.univ exAmount exFactor = 670 ∧
    total Finset.univ exAmount exHi = 720 ∧
    total Finset.univ exAmount exHi - total Finset.univ exAmount exLo = 100 ∧
    ∑ i, exAmount i * (exHi i - exLo i) = 100 := by
  norm_num [total, Fin.sum_univ_two, exAmount, exFactor, exLo, exHi]

/-- Negative control for part 1: the lower bound fails for a negative amount. With `a = -1`,
`lo = 0`, `f = 1`, `hi = 2`, the total at `f` is `-1`, below the total `0` at `lo`. -/
example : total (Finset.univ : Finset (Fin 1)) (fun _ => -1) (fun _ => 1) <
    total (Finset.univ : Finset (Fin 1)) (fun _ => -1) (fun _ => 0) := by
  norm_num [total]

/-- Negative control for part 2's sign: with crossed bounds (`lo = 1 > hi = 0`, so no factor is
admissible) the "width" `total hi - total lo` is `-1 < 0`. -/
example : total (Finset.univ : Finset (Fin 1)) (fun _ => 1) (fun _ => 0) -
    total (Finset.univ : Finset (Fin 1)) (fun _ => 1) (fun _ => 1) < 0 := by
  norm_num [total]

end ViridisStatements.P10.FactorInterval
