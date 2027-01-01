import Mathlib
import ViridisStatements.P20.CoverageSubmodular

namespace Candidate

open ViridisStatements.P20.CoverageSubmodular

/-- Monotonicity: a larger selection covers a superset of species. -/
theorem cov_mono {α β : Type} [DecidableEq β] (cover : α → Finset β) {A B : Finset α}
    (h : A ⊆ B) : cov cover A ≤ cov cover B :=
  Finset.card_le_card (Finset.biUnion_subset_biUnion_of_subset_left cover h)

/-- Adding `x` to `A` adds the species of `x` to the union. -/
theorem biUnion_insert_eq {α β : Type} [DecidableEq α] [DecidableEq β] (cover : α → Finset β)
    (A : Finset α) (x : α) : (insert x A).biUnion cover = cover x ∪ A.biUnion cover :=
  Finset.biUnion_insert

/-- The gain from `x` is `|cover x| - |cover x ∩ U_A|`, by inclusion–exclusion. -/
theorem cov_insert_add {α β : Type} [DecidableEq α] [DecidableEq β] (cover : α → Finset β)
    (A : Finset α) (x : α) :
    cov cover (insert x A) + (cover x ∩ A.biUnion cover).card
      = (cover x).card + cov cover A := by
  unfold cov
  rw [biUnion_insert_eq]
  exact Finset.card_union_add_card_inter _ _

theorem main : ViridisStatements.P20.CoverageSubmodular.Statement := by
  intro α β _ _ cover A B x hAB
  refine ⟨cov_mono cover hAB, ?_⟩
  have hA := cov_insert_add cover A x
  have hB := cov_insert_add cover B x
  -- the overlap of `x` with the smaller union is no larger than with the larger union
  have hI : (cover x ∩ A.biUnion cover).card ≤ (cover x ∩ B.biUnion cover).card :=
    Finset.card_le_card
      (Finset.inter_subset_inter_left (Finset.biUnion_subset_biUnion_of_subset_left cover hAB))
  omega

end Candidate
