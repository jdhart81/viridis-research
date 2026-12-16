import Mathlib
import ViridisStatements.P7.SpeciesArea

namespace Candidate

/-- Part 1: for `0 ≤ a ≤ 1` and `0 < z ≤ 1`, `a ≤ a ^ z ≤ 1`. -/
lemma retained_bounds {z a : ℝ} (hz : 0 < z) (hz1 : z ≤ 1) (ha : 0 ≤ a) (ha1 : a ≤ 1) :
    a ≤ a ^ z ∧ a ^ z ≤ 1 := by
  refine ⟨?_, Real.rpow_le_one ha ha1 hz.le⟩
  calc a = a ^ (1 : ℝ) := (Real.rpow_one a).symm
    _ ≤ a ^ z := Real.rpow_le_rpow_of_exponent_ge' ha ha1 hz.le hz1

/-- Part 2: for `0 < z < 1` and `0 < a < 1`, `a < a ^ z`. -/
lemma strict_gain {z a : ℝ} (hz1 : z < 1) (ha : 0 < a) (ha1 : a < 1) : a < a ^ z := by
  calc a = a ^ (1 : ℝ) := (Real.rpow_one a).symm
    _ < a ^ z := Real.rpow_lt_rpow_of_exponent_gt ha ha1 hz1

/-- Part 3: `a ↦ a ^ z` is monotone on `[0, ∞)` for `0 < z`. -/
lemma monotone_rpow {z a b : ℝ} (hz : 0 < z) (ha : 0 ≤ a) (hab : a ≤ b) : a ^ z ≤ b ^ z :=
  Real.rpow_le_rpow ha hab hz.le

/-- Part 4: the area fraction `s ^ (1 / z)` keeps exactly `s` and is at most `s`. -/
lemma area_needed {z s : ℝ} (hz : 0 < z) (hz1 : z ≤ 1) (hs : 0 ≤ s) (hs1 : s ≤ 1) :
    (s ^ (1 / z)) ^ z = s ∧ s ^ (1 / z) ≤ s := by
  have hinv : (1 : ℝ) ≤ 1 / z := by
    rw [le_div_iff₀ hz]; linarith
  refine ⟨?_, ?_⟩
  · rw [← Real.rpow_mul hs, one_div_mul_cancel hz.ne', Real.rpow_one]
  · calc s ^ (1 / z) ≤ s ^ (1 : ℝ) := Real.rpow_le_rpow_of_exponent_ge' hs hs1 zero_le_one hinv
      _ = s := Real.rpow_one s

theorem main : ViridisStatements.P7.SpeciesArea.Statement :=
  ⟨fun _ hz hz1 _ ha ha1 => retained_bounds hz hz1 ha ha1,
   fun _ _ _ hz1 _ ha ha1 => strict_gain hz1 ha ha1,
   fun _ hz _ _ _ ha hab => monotone_rpow hz ha hab,
   fun _ hz hz1 _ hs hs1 => area_needed hz hz1 hs hs1⟩

end Candidate
