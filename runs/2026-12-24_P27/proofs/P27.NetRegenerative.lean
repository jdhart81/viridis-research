import Mathlib
import ViridisStatements.P27.NetRegenerative

namespace Candidate

open ViridisStatements.P27.NetRegenerative

/-- Part 1: removals cover emissions exactly when the investment reaches `c * E / rho`. -/
theorem threshold (E c rho I : ℝ) (hrho : 0 < rho) :
    netRegenerative E c rho I ↔ istar c E rho ≤ I := by
  unfold netRegenerative istar
  rw [div_le_iff₀ hrho, mul_comm I rho]

/-- Part 2: the minimum investment is monotone in energy. -/
theorem mono_energy (E c rho E' : ℝ) (hc : 0 ≤ c) (hrho : 0 < rho) (h : E ≤ E') :
    istar c E rho ≤ istar c E' rho := by
  unfold istar
  exact div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left h hc) hrho.le

/-- Part 3: the minimum investment is antitone in the removal rate. -/
theorem anti_rate (E c rho rho' : ℝ) (hE : 0 ≤ E) (hc : 0 ≤ c) (hrho : 0 < rho)
    (h : rho ≤ rho') : istar c E rho' ≤ istar c E rho := by
  unfold istar
  exact div_le_div_of_nonneg_left (mul_nonneg hc hE) hrho h

theorem main : ViridisStatements.P27.NetRegenerative.Statement := by
  intro E c rho I hE hc hrho _hI
  exact ⟨threshold E c rho I hrho,
    fun E' h => mono_energy E c rho E' hc hrho h,
    fun rho' h => anti_rate E c rho rho' hE hc hrho h⟩

end Candidate
