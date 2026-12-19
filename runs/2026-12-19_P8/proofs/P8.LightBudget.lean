import Mathlib
import ViridisStatements.P8.LightBudget

namespace Candidate

open ViridisStatements.P8.LightBudget

/-- The two-layer transmission is the product of the layer transmissions. -/
lemma tau_mul_sigma (kt Lt kc Lc : ℝ) :
    tau kt Lt * sigma kc Lc = Real.exp (-(kt * Lt + kc * Lc)) := by
  unfold tau sigma
  rw [← Real.exp_add]
  ring_nf

lemma tau_pos (kt Lt : ℝ) : 0 < tau kt Lt := Real.exp_pos _

lemma sigma_pos (kc Lc : ℝ) : 0 < sigma kc Lc := Real.exp_pos _

lemma tau_le_one {kt Lt : ℝ} (hk : 0 ≤ kt) (hL : 0 ≤ Lt) : tau kt Lt ≤ 1 := by
  unfold tau
  rw [Real.exp_le_one_iff]
  have := mul_nonneg hk hL
  linarith

lemma sigma_le_one {kc Lc : ℝ} (hk : 0 ≤ kc) (hL : 0 ≤ Lc) : sigma kc Lc ≤ 1 := by
  unfold sigma
  rw [Real.exp_le_one_iff]
  have := mul_nonneg hk hL
  linarith

/-- Tree transmission does not increase with tree leaf area. -/
lemma tau_anti {kt Lt Lt' : ℝ} (hk : 0 ≤ kt) (h : Lt ≤ Lt') : tau kt Lt' ≤ tau kt Lt := by
  unfold tau
  rw [Real.exp_le_exp]
  have := mul_le_mul_of_nonneg_left h hk
  linarith

/-- The budget identity, written through the layer transmissions. -/
lemma total_eq (kt Lt kc Lc : ℝ) :
    total kt Lt kc Lc = 1 - tau kt Lt * sigma kc Lc := by
  unfold total treeI cropUnder
  ring

theorem main : ViridisStatements.P8.LightBudget.Statement := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · -- 1. budget identity
    intro kt Lt kc Lc _ _ _ _
    rw [total_eq, tau_mul_sigma]
  · -- 2. bounds
    intro kt Lt kc Lc hkt hLt hkc hLc
    have ht0 := tau_pos kt Lt
    have hs0 := sigma_pos kc Lc
    have ht1 := tau_le_one hkt hLt
    have hs1 := sigma_le_one hkc hLc
    have hp : 0 < tau kt Lt * sigma kc Lc := mul_pos ht0 hs0
    have hcu : 0 ≤ cropUnder kt Lt kc Lc := by
      unfold cropUnder
      exact mul_nonneg ht0.le (by linarith)
    refine ⟨?_, hcu, ?_, ?_, ?_⟩
    · unfold treeI; linarith
    · rw [total_eq]; linarith
    · unfold total; linarith
    · rw [total_eq]
      unfold cropAlone
      have : tau kt Lt * sigma kc Lc ≤ 1 * sigma kc Lc :=
        mul_le_mul_of_nonneg_right ht1 hs0.le
      linarith
  · -- 3. shading
    intro kt Lt kc Lc hkt hLt hkc hLc
    have ht0 := tau_pos kt Lt
    have ht1 := tau_le_one hkt hLt
    have hs1 := sigma_le_one hkc hLc
    refine ⟨rfl, ?_⟩
    unfold cropUnder cropAlone
    have : tau kt Lt * (1 - sigma kc Lc) ≤ 1 * (1 - sigma kc Lc) :=
      mul_le_mul_of_nonneg_right ht1 (by linarith)
    linarith
  · -- 4. more tree leaf area
    intro kt Lt kc Lc hkt _ hkc hLc Lt' h
    have hanti := tau_anti hkt h
    have hs0 := sigma_pos kc Lc
    have hs1 := sigma_le_one hkc hLc
    refine ⟨?_, ?_⟩
    · unfold cropUnder
      exact mul_le_mul_of_nonneg_right hanti (by linarith)
    · rw [total_eq, total_eq]
      have := mul_le_mul_of_nonneg_right hanti hs0.le
      linarith

end Candidate
