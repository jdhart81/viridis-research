import Mathlib
import ViridisStatements.P2.SymbioticSurplus

namespace Candidate

open ViridisStatements.P2.SymbioticSurplus

/-- Port of canon `joint_bound_from_partners`. -/
theorem joint_bound_from_partners
    (εL PA DA PE DE Φ_EA Φ_AE dIA dIE : ℝ)
    (_hεL : 0 < εL)
    (hA : dIA ≤ partnerCeiling εL PA DA Φ_EA)
    (hE : dIE ≤ partnerCeiling εL PE DE Φ_AE)
    (hrecip : Φ_EA + Φ_AE = 0) :
    dIA + dIE ≤ jointCeiling εL PA DA PE DE := by
  unfold partnerCeiling at hA hE
  unfold jointCeiling
  have h := add_le_add hA hE
  rw [add_div]
  linarith [h]

/-- Port of canon `ness_reciprocity`. -/
theorem ness_reciprocity (iA iE dImut : ℝ)
    (hcons : iA + iE = dImut) (hstat : dImut = 0) : iA = -iE := by
  linarith

/-- Port of canon `symbiotic_surplus_threshold`. -/
theorem symbiotic_surplus_threshold (Φ_EA Φ_AE σ_hk Δsym : ℝ)
    (hdef : Δsym = symbioticSurplus Φ_EA Φ_AE σ_hk) :
    0 ≤ Δsym ↔ σ_hk ≤ Φ_EA + Φ_AE := by
  unfold symbioticSurplus at hdef
  constructor <;> intro h <;> linarith

/-- Port of canon `cos_sq_extraction_bounded`. -/
theorem cos_sq_extraction_bounded (inner na nE cos2 : ℝ)
    (hna : 0 < na) (hnE : 0 < nE)
    (hcs : inner ^ 2 ≤ na * nE)
    (hdef : cos2 = extractionEfficiency inner na nE) :
    0 ≤ cos2 ∧ cos2 ≤ 1 := by
  unfold extractionEfficiency at hdef
  have hpos : 0 < na * nE := mul_pos hna hnE
  refine ⟨?_, ?_⟩
  · rw [hdef]
    positivity
  · rw [hdef, div_le_one hpos]
    exact hcs

theorem main : ViridisStatements.P2.SymbioticSurplus.Statement :=
  ⟨joint_bound_from_partners, ness_reciprocity,
    symbiotic_surplus_threshold, cos_sq_extraction_bounded⟩

end Candidate
