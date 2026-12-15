import Mathlib
import ViridisStatements.P27.BitBudget

namespace Candidate

open ViridisStatements.P27.BitBudget

/-- Part 1 (and, with `E = P * tau`, part 2): a budget `n * eps ≤ E` gives `n ≤ E / eps`. -/
lemma le_maxBits {eps E : ℝ} {n : ℕ} (heps : 0 < eps) (h : (n : ℝ) * eps ≤ E) :
    (n : ℝ) ≤ maxBits eps E := by
  unfold maxBits
  rw [le_div_iff₀ heps]
  exact h

/-- Part 3: `maxBits` is linear in the energy, so doubling `E` doubles it. -/
lemma maxBits_two_mul (eps E : ℝ) : maxBits eps (2 * E) = 2 * maxBits eps E := by
  unfold maxBits
  ring

theorem main : ViridisStatements.P27.BitBudget.Statement := by
  intro eps E P tau n heps _hP _htau
  exact ⟨fun h => le_maxBits heps h, fun h => le_maxBits heps h, maxBits_two_mul eps E⟩

end Candidate
