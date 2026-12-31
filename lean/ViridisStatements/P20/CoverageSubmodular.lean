import Mathlib

/-!
# P20 · Diminishing returns of coverage

Model: a finite pool of candidate parcels of type `α` and species (or habitat types) of type `β`.
Parcel `p` covers the finite set `cover p` of species, taken as a given input. A selection
`A : Finset α` covers `cov cover A = (A.biUnion cover).card` species: the size of the union, so a
species covered by two selected parcels counts once.

`Statement` (for all types `α`, `β` with decidable equality, every `cover`, every pair of
selections `A ⊆ B` and every parcel `x`):
1. monotone: `cov A ≤ cov B`;
2. diminishing returns: the gain from adding `x` to the larger selection `B` is at most the gain
   from adding it to the smaller selection `A`. The gains are compared as integers, so there is
   no truncated natural-number subtraction.

This is submodularity of set coverage (Nemhauser, Wolsey and Fisher 1978). It is mathematics about
finite sets only: species lists per parcel are inputs, occupancy errors in those lists carry
through unchanged, and no claim is made about any real landscape, survey or reserve.
-/

namespace ViridisStatements.P20.CoverageSubmodular

/-- Number of species covered by the selection `A` when parcel `p` covers `cover p`. -/
def cov {α β : Type} [DecidableEq β] (cover : α → Finset β) (A : Finset α) : ℕ :=
  (A.biUnion cover).card

/-- **Proposed sealed target `P20.CoverageSubmodular`.** -/
def Statement : Prop :=
  ∀ (α β : Type) [DecidableEq α] [DecidableEq β] (cover : α → Finset β) (A B : Finset α) (x : α),
    A ⊆ B →
      -- 1. coverage never decreases
      cov cover A ≤ cov cover B ∧
      -- 2. diminishing returns
      ((cov cover (insert x B) : ℤ) - cov cover B ≤ (cov cover (insert x A) : ℤ) - cov cover A)

/-! ## Sanity checks -/

/-- The example parcels: `a = 0` covers `{1,2,3}`, `b = 1` covers `{3,4}`, `x = 2` covers
`{3,4,5}`. -/
def exCover : Fin 3 → Finset (Fin 6) := ![{1, 2, 3}, {3, 4}, {3, 4, 5}]

/-- Witness: the gain of `x` after `{a}` is `2` (species 4 and 5). -/
example : cov exCover {0, 2} - cov exCover {0} = 2 := by decide

/-- Witness: the gain of `x` after `{a, b}` is `1` (species 5 only). -/
example : cov exCover {0, 1, 2} - cov exCover {0, 1} = 1 := by decide

/-- Witness: both parts of the statement on this instance, `A = {a}`, `B = {a, b}`. -/
example : cov exCover {0} ≤ cov exCover {0, 1} ∧
    cov exCover {0, 1, 2} + cov exCover {0} ≤ cov exCover {0, 2} + cov exCover {0, 1} := by
  decide

/-- Negative control: counting with overlaps double-counted (the sum of the parcel sizes) is
additive, so the gain of `x` is `3` after `{a}` and still `3` after `{a, b}`; it does not show the
drop from `2` to `1` that the union gives. Diminishing returns need the union. -/
example : (∑ p ∈ ({0, 2} : Finset (Fin 3)), (exCover p).card)
      - (∑ p ∈ ({0} : Finset (Fin 3)), (exCover p).card) = 3 ∧
    (∑ p ∈ ({0, 1, 2} : Finset (Fin 3)), (exCover p).card)
      - (∑ p ∈ ({0, 1} : Finset (Fin 3)), (exCover p).card) = 3 := by
  decide

end ViridisStatements.P20.CoverageSubmodular
