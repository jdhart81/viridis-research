import Mathlib
import ViridisStatements.P17.HarmonicNe

namespace Candidate

open Finset ViridisStatements.P17.HarmonicNe

/-- The sum of reciprocals is positive when `t ≥ 1` and every `N i > 0`. -/
lemma recip_sum_pos {t : ℕ} (ht : 1 ≤ t) (N : Fin t → ℝ) (hN : ∀ i, 0 < N i) :
    0 < ∑ i, 1 / N i := by
  haveI : Nonempty (Fin t) := ⟨⟨0, ht⟩⟩
  exact Finset.sum_pos (fun i _ => one_div_pos.mpr (hN i)) Finset.univ_nonempty

/-- Part 1: any common lower bound is at most the harmonic mean. -/
lemma part1 {t : ℕ} (ht : 1 ≤ t) (N : Fin t → ℝ) (hN : ∀ i, 0 < N i)
    (m : ℝ) (hm : ∀ i, m ≤ N i) : m ≤ ne N := by
  have hS := recip_sum_pos ht N hN
  unfold ne
  rw [le_div_iff₀ hS, mul_sum]
  have : ∀ i ∈ (univ : Finset (Fin t)), m * (1 / N i) ≤ 1 := by
    intro i _
    rw [mul_one_div, div_le_one (hN i)]
    exact hm i
  calc ∑ i, m * (1 / N i) ≤ ∑ _i : Fin t, (1 : ℝ) := sum_le_sum this
    _ = t := by simp

/-- Part 2: harmonic mean at most arithmetic mean (Cauchy–Schwarz). -/
lemma part2 {t : ℕ} (ht : 1 ≤ t) (N : Fin t → ℝ) (hN : ∀ i, 0 < N i) :
    ne N ≤ arith N := by
  have hS := recip_sum_pos ht N hN
  have htpos : (0 : ℝ) < t := by exact_mod_cast ht
  have hcs := Finset.sum_mul_sq_le_sq_mul_sq (univ : Finset (Fin t))
    (fun i => Real.sqrt (N i)) (fun i => 1 / Real.sqrt (N i))
  have h1 : ∀ i, Real.sqrt (N i) * (1 / Real.sqrt (N i)) = 1 := by
    intro i
    have : 0 < Real.sqrt (N i) := Real.sqrt_pos.mpr (hN i)
    field_simp
  have h2 : ∀ i, Real.sqrt (N i) ^ 2 = N i := fun i => Real.sq_sqrt (hN i).le
  have h3 : ∀ i, (1 / Real.sqrt (N i)) ^ 2 = 1 / N i := by
    intro i; rw [div_pow, one_pow, h2]
  simp only [h1, h2, h3, sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one] at hcs
  unfold ne arith
  rw [div_le_div_iff₀ hS htpos]
  nlinarith [hcs]

/-- Part 3: one bottleneck caps the effective size. -/
lemma part3 {t : ℕ} (ht : 1 ≤ t) (N : Fin t → ℝ) (hN : ∀ i, 0 < N i) (j : Fin t) :
    ne N ≤ (t : ℝ) * N j := by
  have hS := recip_sum_pos ht N hN
  have hj : 1 / N j ≤ ∑ i, 1 / N i :=
    single_le_sum (f := fun i => 1 / N i) (fun i _ => (one_div_pos.mpr (hN i)).le) (mem_univ j)
  unfold ne
  calc (t : ℝ) / ∑ i, 1 / N i ≤ (t : ℝ) / (1 / N j) :=
        div_le_div_of_nonneg_left (Nat.cast_nonneg t) (one_div_pos.mpr (hN j)) hj
    _ = (t : ℝ) * N j := by rw [div_div_eq_mul_div, div_one]

theorem main : ViridisStatements.P17.HarmonicNe.Statement := by
  intro t ht N hN
  exact ⟨part1 ht N hN, part2 ht N hN, part3 ht N hN⟩

end Candidate
