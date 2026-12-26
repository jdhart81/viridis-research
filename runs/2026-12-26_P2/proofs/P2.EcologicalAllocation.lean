import Mathlib
import ViridisStatements.P2.EcologicalAllocation

namespace Candidate

open ViridisStatements.P2.EcologicalAllocation

/-- Part 1: the clipped allocation is nonnegative. -/
theorem clippedAllocation_nonnegative (b c q lambda : Real) :
    0 ≤ clippedAllocation b c q lambda := by
  unfold clippedAllocation
  exact le_min zero_le_one (le_max_left _ _)

/-- Part 2: the clipped allocation is at most one. -/
theorem clippedAllocation_le_one (b c q lambda : Real) :
    clippedAllocation b c q lambda ≤ 1 := by
  unfold clippedAllocation
  exact min_le_left _ _

/-- Part 3: the unclipped point zeroes the marginal net benefit. -/
theorem interior_stationarity (b c q lambda x : Real) (hq : (q != 0) = true)
    (hx : x = (b - lambda * c) / q) : b - q * x - lambda * c = 0 := by
  have hq' : q ≠ 0 := by simpa using hq
  subst hx
  field_simp
  ring

/-- Part 4: a larger embodied burden lowers the net benefit. -/
theorem embodied_burden_lowers_benefit (gross s1 s2 : Real) (h : s1 ≤ s2) :
    gross - s2 ≤ gross - s1 := by
  linarith

/-- Part 5: the canon witness. -/
theorem retrofit_allocation_nonvacuous : clippedAllocation 2 1 2 1 = (1 : Real) / 2 := by
  norm_num [clippedAllocation]

/-- Not part of the sealed statement: for `q > 0` the clipped share maximises the site
objective `b x - (q/2) x^2 - lambda c x` over `[0, 1]`. -/
theorem clippedAllocation_optimal (b c q lambda y : Real) (hq : 0 < q)
    (hy0 : 0 ≤ y) (hy1 : y ≤ 1) :
    b * y - q / 2 * y ^ 2 - lambda * c * y ≤
      b * clippedAllocation b c q lambda - q / 2 * clippedAllocation b c q lambda ^ 2 -
        lambda * c * clippedAllocation b c q lambda := by
  set r := (b - lambda * c) / q with hr
  have hb : b - lambda * c = q * r := by rw [hr]; field_simp
  -- the objective is `q/2 * (r^2 - (x - r)^2)`
  have key : ∀ x : Real, b * x - q / 2 * x ^ 2 - lambda * c * x =
      q / 2 * (r ^ 2 - (x - r) ^ 2) := by
    intro x; linear_combination x * hb
  rw [key, key]
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  have hsq : (clippedAllocation b c q lambda - r) ^ 2 ≤ (y - r) ^ 2 := by
    unfold clippedAllocation
    rw [← hr]
    rcases le_total r 0 with h0 | h0
    · rw [max_eq_left h0, min_eq_right zero_le_one]; nlinarith
    · rw [max_eq_right h0]
      rcases le_total r 1 with h1 | h1
      · rw [min_eq_right h1]; nlinarith
      · rw [min_eq_left h1]; nlinarith
  linarith

theorem main : ViridisStatements.P2.EcologicalAllocation.Statement :=
  ⟨clippedAllocation_nonnegative, clippedAllocation_le_one, interior_stationarity,
    embodied_burden_lowers_benefit,
    retrofit_allocation_nonvacuous, retrofit_allocation_nonvacuous⟩

end Candidate
