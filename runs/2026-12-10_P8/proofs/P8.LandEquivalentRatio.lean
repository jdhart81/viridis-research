import Mathlib
import ViridisStatements.P8.LandEquivalentRatio

namespace Candidate

open ViridisStatements.P8.LandEquivalentRatio

/-- Part 1: any matching allocation uses at least `ler` units of land. -/
theorem least_matching {ι : Type} (s : Finset ι) (M Y : ι → ℝ)
    (hM : ∀ i ∈ s, 0 < M i) (a : ι → ℝ) (ha : ∀ i ∈ s, Y i ≤ a i * M i) :
    ler s M Y ≤ ∑ i ∈ s, a i := by
  unfold ler
  refine Finset.sum_le_sum fun i hi => ?_
  rw [div_le_iff₀ (hM i hi)]
  exact ha i hi

/-- Part 1: the allocation `Y i / M i` matches with equality. -/
theorem canonical_matches {ι : Type} (s : Finset ι) (M Y : ι → ℝ)
    (hM : ∀ i ∈ s, 0 < M i) : ∀ i ∈ s, Y i ≤ (Y i / M i) * M i := by
  intro i hi
  rw [div_mul_cancel₀ _ (hM i hi).ne']

/-- Part 2: a non-interacting mosaic has `ler = 1`. -/
theorem mosaic_null {ι : Type} (s : Finset ι) (M Y : ι → ℝ)
    (hM : ∀ i ∈ s, 0 < M i) (w : ι → ℝ) (hw : ∑ i ∈ s, w i = 1)
    (hY : ∀ i ∈ s, Y i = w i * M i) : ler s M Y = 1 := by
  unfold ler
  rw [← hw]
  refine Finset.sum_congr rfl fun i hi => ?_
  rw [hY i hi, mul_div_cancel_right₀ _ (hM i hi).ne']

/-- Part 3: land saving `1 - 1/L` for `L > 1`. -/
theorem land_saving (L : ℝ) (hL : 1 < L) :
    0 < 1 - 1 / L ∧ 1 - 1 / L < 1 ∧ 1 - 1 / L = (L - 1) / L := by
  have hL0 : 0 < L := by linarith
  refine ⟨?_, ?_, ?_⟩
  · have : 1 / L < 1 := by rw [div_lt_one hL0]; exact hL
    linarith
  · have : 0 < 1 / L := by positivity
    linarith
  · field_simp

/-- Part 4: without overyielding, `ler ≤ card`. -/
theorem ceiling {ι : Type} (s : Finset ι) (M Y : ι → ℝ)
    (hM : ∀ i ∈ s, 0 < M i) (hYM : ∀ i ∈ s, Y i ≤ M i) : ler s M Y ≤ s.card := by
  unfold ler
  have h : ∑ i ∈ s, Y i / M i ≤ ∑ _i ∈ s, (1 : ℝ) :=
    Finset.sum_le_sum fun i hi => (div_le_one (hM i hi)).mpr (hYM i hi)
  simpa using h

theorem main : ViridisStatements.P8.LandEquivalentRatio.Statement := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro ι s M Y hM _hY
    exact ⟨fun a ha => least_matching s M Y hM a ha, canonical_matches s M Y hM, rfl⟩
  · intro ι s M Y hM _hY w hw hYw
    exact mosaic_null s M Y hM w hw hYw
  · intro ι s M Y _hM _hY hL
    exact land_saving _ hL
  · intro ι s M Y hM _hY hYM
    exact ceiling s M Y hM hYM

end Candidate
