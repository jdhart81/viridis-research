import Mathlib
import ViridisStatements.P10.FactorInterval

namespace Candidate

open ViridisStatements.P10.FactorInterval

/-- Monotonicity of the total in the factor vector, for non-negative amounts. -/
theorem total_mono {ι : Type} (s : Finset ι) (a f g : ι → ℝ)
    (hfg : ∀ i ∈ s, f i ≤ g i) (ha : ∀ i ∈ s, 0 ≤ a i) :
    total s a f ≤ total s a g := by
  unfold total
  exact Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (hfg i hi) (ha i hi)

/-- Width identity: the difference of the end totals is the amount-weighted factor width. -/
theorem total_width {ι : Type} (s : Finset ι) (a lo hi : ι → ℝ) :
    total s a hi - total s a lo = ∑ i ∈ s, a i * (hi i - lo i) := by
  unfold total
  rw [← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl fun i _ => by ring

theorem main : ViridisStatements.P10.FactorInterval.Statement := by
  intro ι _ s a f lo hi hlo hhi ha
  have hlohi : ∀ i ∈ s, lo i ≤ hi i := fun i h => (hlo i h).trans (hhi i h)
  have h1 := total_mono s a lo f hlo ha
  have h2 := total_mono s a f hi hhi ha
  refine ⟨⟨h1, h2⟩, ⟨total_width s a lo hi, sub_nonneg.mpr (h1.trans h2)⟩, ?_, ?_⟩
  · exact ⟨lo, fun i h => ⟨le_rfl, hlohi i h⟩, rfl⟩
  · exact ⟨hi, fun i h => ⟨hlohi i h, le_rfl⟩, rfl⟩

end Candidate
