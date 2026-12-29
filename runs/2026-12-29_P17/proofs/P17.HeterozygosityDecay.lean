import Mathlib
import ViridisStatements.P17.HeterozygosityDecay

namespace Candidate

open Finset ViridisStatements.P17.HeterozygosityDecay

/-- For `n ≥ 1` the one-generation factor lies in `[1/2, 1)`; we need `0 ≤ factor n ≤ 1`. -/
lemma factor_nonneg (n : ℝ) (hn : 1 ≤ n) : 0 ≤ factor n := by
  unfold factor
  have h : 1 / (2 * n) ≤ 1 / 2 := by
    rw [div_le_div_iff₀ (by linarith) (by norm_num)]; linarith
  linarith

lemma factor_le_one (n : ℝ) (hn : 1 ≤ n) : factor n ≤ 1 := by
  unfold factor
  have h : 0 < 1 / (2 * n) := by positivity
  linarith

/-- Part 1: the recursion unrolls to the product closed form. -/
lemma closed_form (H N : ℕ → ℝ) (hrec : ∀ t, H (t + 1) = factor (N t) * H t) :
    ∀ t, H t = predicted (H 0) N t := by
  intro t
  induction t with
  | zero => simp [predicted]
  | succ k ih =>
    rw [hrec k, ih, predicted, predicted, prod_range_succ]
    ring

/-- Heterozygosity stays nonnegative. -/
lemma nonneg (H N : ℕ → ℝ) (h0 : 0 ≤ H 0) (hN : ∀ t, 1 ≤ N t)
    (hrec : ∀ t, H (t + 1) = factor (N t) * H t) : ∀ t, 0 ≤ H t := by
  intro t
  induction t with
  | zero => exact h0
  | succ k ih => rw [hrec k]; exact mul_nonneg (factor_nonneg _ (hN k)) ih

theorem main : ViridisStatements.P17.HeterozygosityDecay.Statement := by
  intro H N h0 hN hrec
  refine ⟨closed_form H N hrec, ?_, ?_⟩
  · -- Part 2: no gain, since `0 ≤ H t` and `factor (N t) ≤ 1`.
    intro t
    rw [hrec t]
    have := nonneg H N h0 hN hrec t
    have := factor_le_one _ (hN t)
    nlinarith
  · -- Part 3: constant size gives a geometric decay.
    intro c hc t
    rw [closed_form H N hrec t, predicted]
    simp [hc, prod_const, card_range]

end Candidate
