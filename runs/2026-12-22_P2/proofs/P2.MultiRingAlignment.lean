import Mathlib
import ViridisStatements.P2.MultiRingAlignment

namespace Candidate

open ViridisStatements.P2.MultiRingAlignment
open scoped BigOperators

/-- `κ = kB · T · ln 2` is non-negative for positive `kB`, `T`. -/
theorem kappa_nonneg (kB T : ℝ) (hkB : 0 < kB) (hT : 0 < T) : 0 ≤ kappa kB T :=
  mul_nonneg (mul_nonneg hkB.le hT.le) (Real.log_nonneg one_le_two)

/-- `D̄` is non-negative for non-negative `D`. -/
theorem Dbar_nonneg (K : ℕ) (D : Fin K → ℝ) (hD : ∀ k, 0 ≤ D k) : 0 ≤ Dbar K D :=
  Real.rpow_nonneg (Finset.prod_nonneg fun _ _ => hD _) _

/-- The alignment factor lies in `[0, 1]` when every `c k` does. -/
theorem alignFactor_le_one (K : ℕ) (c : Fin K → ℝ)
    (hc0 : ∀ k, 0 ≤ c k) (hc1 : ∀ k, c k ≤ 1) : alignFactor K c ≤ 1 :=
  Finset.prod_le_one (fun _ _ => hc0 _) fun _ _ => hc1 _

/-- Part 1 (canon `Dbar_le_arith_mean`): geometric mean ≤ arithmetic mean. -/
theorem Dbar_le_arith_mean (K : ℕ) (hK : 0 < K) (D : Fin K → ℝ) (hD : ∀ k, 0 ≤ D k) :
    Dbar K D ≤ (∑ k, D k) / K := by
  have hKr : (0 : ℝ) < K := by exact_mod_cast hK
  have h := Real.geom_mean_le_arith_mean_weighted (Finset.univ : Finset (Fin K))
    (fun _ => (1 : ℝ) / K) D (fun _ _ => by positivity)
    (by simp [Finset.card_univ, Fintype.card_fin]; field_simp) (fun _ _ => hD _)
  unfold Dbar
  rw [← Real.finset_prod_rpow _ _ (fun _ _ => hD _)]
  refine h.trans (le_of_eq ?_)
  rw [← Finset.mul_sum]
  ring

/-- Part 2 (canon `mrab_bound_le_baseRate`). -/
theorem mrab_bound_le_baseRate (K : ℕ) (P kB T : ℝ) (D c : Fin K → ℝ)
    (hP : 0 ≤ P) (hkB : 0 < kB) (hT : 0 < T)
    (hD : ∀ k, 0 ≤ D k) (hc0 : ∀ k, 0 ≤ c k) (hc1 : ∀ k, c k ≤ 1) :
    mrabBound K P kB T D c ≤ baseRate K P kB T D :=
  mul_le_of_le_one_right
    (div_nonneg (mul_nonneg hP (Dbar_nonneg K D hD)) (kappa_nonneg kB T hkB hT))
    (alignFactor_le_one K c hc0 hc1)

/-- Part 3 (canon `mrab_saturation`). -/
theorem mrab_saturation (K : ℕ) (P kB T : ℝ) (D c : Fin K → ℝ) (hc : ∀ k, c k = 1) :
    mrabBound K P kB T D c = baseRate K P kB T D := by
  unfold mrabBound alignFactor
  simp [hc]

/-- Part 4 (canon `mrab_reduces_to_IB`). -/
theorem mrab_reduces_to_IB (P kB T : ℝ) (D c : Fin 1 → ℝ) (hc : c 0 = 1) :
    mrabBound 1 P kB T D c = P * D 0 / kappa kB T := by
  unfold mrabBound baseRate Dbar alignFactor
  simp [hc]

theorem main : ViridisStatements.P2.MultiRingAlignment.Statement :=
  ⟨Dbar_le_arith_mean, mrab_bound_le_baseRate, mrab_saturation, mrab_reduces_to_IB⟩

end Candidate
