import Mathlib

/-!
# P20 · The best parcel covers a fair share

Model: as in `P20.CoverageSubmodular`, parcel `p` of type `α` covers the finite set `cover p` of
species of type `β`, taken as a given input. If a nonempty selection `A` of `k = A.card` parcels
together covers `U = (A.biUnion cover).card` species, then some parcel of `A` alone covers at
least `U / k` species. The statement is written without division: `U ≤ k * (cover x).card`.

`Statement` (for all types `α`, `β` with decidable equality on `β`, every `cover` and every
nonempty `A`): there is `x ∈ A` with `(A.biUnion cover).card ≤ A.card * (cover x).card`.

This is the pigeonhole step at the start of the greedy coverage guarantee (Nemhauser, Wolsey and
Fisher 1978). It is mathematics about finite sets only. Every parcel counts as one unit of budget
(equal cost per parcel); budgets with unequal costs are a later extension. No claim is made about
any real landscape, survey or reserve.
-/

namespace ViridisStatements.P20.BestSingleParcel

/-- **Proposed sealed target `P20.BestSingleParcel`.** -/
def Statement : Prop :=
  ∀ (α β : Type) [DecidableEq β] (cover : α → Finset β) (A : Finset α),
    A.Nonempty → ∃ x ∈ A, (A.biUnion cover).card ≤ A.card * (cover x).card

/-! ## Sanity checks -/

/-- Three parcels covering 12 species together: `{0,…,3}`, `{4,…,7}` and `{8,…,11}`, disjoint. -/
def exCover : Fin 3 → Finset (Fin 12) :=
  ![{0, 1, 2, 3}, {4, 5, 6, 7}, {8, 9, 10, 11}]

/-- Witness: the three parcels cover 12 species together, and one of them covers at least
`12 / 3 = 4`. -/
example : (Finset.univ.biUnion exCover).card = 12 ∧
    ∃ x ∈ (Finset.univ : Finset (Fin 3)), 12 ≤ 3 * (exCover x).card := by
  decide

/-- Witness with overlap: parcels `{0,1,2,3,4,5}`, `{0,1}`, `{6,7,8,9,10,11}` also cover 12, and
the first and third reach the share `4`; the second alone does not. -/
example : (Finset.univ.biUnion
      (![{0, 1, 2, 3, 4, 5}, {0, 1}, {6, 7, 8, 9, 10, 11}] : Fin 3 → Finset (Fin 12))).card = 12 ∧
    ¬ (12 ≤ 3 * ({0, 1} : Finset (Fin 12)).card) := by
  decide

/-- Negative control: with `A` empty there is no parcel to choose, so the conclusion fails even
though `0 ≤ 0 * c` for every `c`; the hypothesis `A.Nonempty` is needed. -/
example : ¬ ∃ x ∈ (∅ : Finset (Fin 3)),
    ((∅ : Finset (Fin 3)).biUnion exCover).card ≤ (∅ : Finset (Fin 3)).card * (exCover x).card := by
  decide

end ViridisStatements.P20.BestSingleParcel
