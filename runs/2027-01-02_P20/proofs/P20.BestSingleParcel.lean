import Mathlib
import ViridisStatements.P20.BestSingleParcel

namespace Candidate

/-- The union of the lists is at most the sum of their sizes, and each size is at most the
largest one, so the union is at most `A.card` times the largest list. -/
theorem main : ViridisStatements.P20.BestSingleParcel.Statement := by
  intro α β _ cover A hA
  obtain ⟨x, hx, hmax⟩ := Finset.exists_max_image A (fun p => (cover p).card) hA
  refine ⟨x, hx, ?_⟩
  calc (A.biUnion cover).card ≤ ∑ p ∈ A, (cover p).card := Finset.card_biUnion_le
    _ ≤ ∑ _p ∈ A, (cover x).card := Finset.sum_le_sum hmax
    _ = A.card * (cover x).card := by rw [Finset.sum_const, smul_eq_mul]

end Candidate
