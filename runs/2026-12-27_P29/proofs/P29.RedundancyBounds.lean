import Mathlib
import ViridisStatements.P29.RedundancyBounds

namespace Candidate

open Finset ViridisStatements.P29.RedundancyBounds

lemma maxPrev_nonneg (s : ℕ → ℕ → ℝ) (i : ℕ) : ∀ m, 0 ≤ maxPrev s i m
  | 0 => le_refl _
  | m + 1 => by
    show 0 ≤ max (maxPrev s i m) (s i m)
    exact le_trans (maxPrev_nonneg s i m) (le_max_left _ _)

lemma maxPrev_le_one (s : ℕ → ℕ → ℝ) (i : ℕ) (h : ∀ j, j < i → s i j ≤ 1) :
    ∀ m, m ≤ i → maxPrev s i m ≤ 1
  | 0, _ => by show (0 : ℝ) ≤ 1; norm_num
  | m + 1, hm => by
    show max (maxPrev s i m) (s i m) ≤ 1
    exact max_le (maxPrev_le_one s i h m (by omega)) (h m (by omega))

lemma le_maxPrev (s : ℕ → ℕ → ℝ) (i : ℕ) : ∀ m j, j < m → s i j ≤ maxPrev s i m
  | 0, j, hj => absurd hj (Nat.not_lt_zero _)
  | m + 1, j, hj => by
    show s i j ≤ max (maxPrev s i m) (s i m)
    rcases Nat.lt_succ_iff_lt_or_eq.mp hj with h | h
    · exact le_trans (le_maxPrev s i m j h) (le_max_left _ _)
    · subst h; exact le_max_right _ _

lemma maxPrev_zero (s : ℕ → ℕ → ℝ) (i : ℕ) (h : ∀ j, j < i → s i j = 0) :
    ∀ m, m ≤ i → maxPrev s i m = 0
  | 0, _ => rfl
  | m + 1, hm => by
    show max (maxPrev s i m) (s i m) = 0
    rw [maxPrev_zero s i h m (by omega), h m (by omega), max_self]

lemma novelty_bounds (s : ℕ → ℕ → ℝ) (hs : ∀ i j, j < i → 0 ≤ s i j ∧ s i j ≤ 1) :
    ∀ i, 0 ≤ novelty s i ∧ novelty s i ≤ 1
  | 0 => by show (0 : ℝ) ≤ 1 ∧ (1 : ℝ) ≤ 1; norm_num
  | i + 1 => by
    show 0 ≤ 1 - maxPrev s (i + 1) (i + 1) ∧ 1 - maxPrev s (i + 1) (i + 1) ≤ 1
    have h1 := maxPrev_le_one s (i + 1) (fun j hj => (hs (i + 1) j hj).2) (i + 1) le_rfl
    have h0 := maxPrev_nonneg s (i + 1) (i + 1)
    constructor <;> linarith

theorem main : ViridisStatements.P29.RedundancyBounds.Statement := by
  intro k s hk hs
  have hnov := novelty_bounds s hs
  have hstep : ∀ n, distinct k s (n + 1) = distinct k s n + k n * novelty s n := by
    intro n; simp only [distinct, sum_range_succ]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro n
    unfold distinct
    apply sum_le_sum
    intro i _
    have := hnov i
    nlinarith [hk i]
  · intro n hn
    obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
    unfold distinct
    rw [sum_range_succ']
    have : 0 ≤ ∑ i ∈ range m, k (i + 1) * novelty s (i + 1) :=
      sum_nonneg (fun i _ => mul_nonneg (hk _) (hnov _).1)
    have h0 : novelty s 0 = 1 := rfl
    rw [h0]; linarith
  · rintro n ⟨j, hj, hsj⟩
    rw [hstep]
    obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
    have hle := le_maxPrev s (m + 1) (m + 1) j hj
    have hone := maxPrev_le_one s (m + 1) (fun j hj => (hs (m + 1) j hj).2) (m + 1) le_rfl
    have : novelty s (m + 1) = 0 := by
      show 1 - maxPrev s (m + 1) (m + 1) = 0
      linarith
    rw [this, mul_zero, add_zero]
  · intro n h
    unfold distinct
    apply sum_congr rfl
    intro i hi
    rw [mem_range] at hi
    have : novelty s i = 1 := by
      cases i with
      | zero => rfl
      | succ i =>
        show 1 - maxPrev s (i + 1) (i + 1) = 1
        rw [maxPrev_zero s (i + 1) (fun j hj => h (i + 1) j hj hi) (i + 1) le_rfl, sub_zero]
    rw [this, mul_one]
  · intro n
    rw [hstep]
    have := mul_nonneg (hk n) (hnov n).1
    linarith

end Candidate
