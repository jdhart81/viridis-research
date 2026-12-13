import Mathlib
import ViridisStatements.P2.DecisionInformationCapacity

namespace Candidate

open MeasureTheory ProbabilityTheory InformationTheory Filter
open ViridisStatements.P2.DecisionInformationCapacity

/-- Lemma 2 (canon `thermodynamic_bound_lemma`): under the Landauer hypothesis,
`İ ≤ P / (kB T ln 2)`. -/
theorem thermodynamic_bound_lemma {Ω State : Type} [MeasurableSpace Ω]
    [MeasurableSpace State] (μ : Measure Ω) (X : Process Ω State)
    (O : Process Ω State) (τ : NNReal) (P T kB : NNReal)
    (h_kB_pos : 0 < kB) (h_T_pos : 0 < T)
    (h_landauer : SatisfiesLandauerLimit μ X O τ P T kB) :
    intelligenceCreationRate μ X O τ ≤
      ENNReal.ofReal ((P : ℝ) / ((kB : ℝ) * (T : ℝ) * Real.log 2)) := by
  have hK : 0 < (kB : ℝ) * (T : ℝ) * Real.log 2 :=
    mul_pos (mul_pos (NNReal.coe_pos.mpr h_kB_pos) (NNReal.coe_pos.mpr h_T_pos))
      (Real.log_pos one_lt_two)
  unfold SatisfiesLandauerLimit at h_landauer
  rw [ENNReal.ofReal_div_of_pos hK, ENNReal.ofReal_coe_nnreal,
    ENNReal.le_div_iff_mul_le (Or.inl (ne_of_gt (ENNReal.ofReal_pos.mpr hK)))
      (Or.inl ENNReal.ofReal_ne_top)]
  exact h_landauer

/-- Canon `landauer_dissipation_bound`. -/
theorem landauer_dissipation_bound {Ω State : Type} [MeasurableSpace Ω]
    [MeasurableSpace State] (μ : Measure Ω) (X : Process Ω State)
    (Y : Process Ω State) (τ : NNReal) (P T kB : NNReal)
    (erasureRate : ENNReal)
    (h_landauer : (P : ENNReal) ≥ erasureRate *
      ENNReal.ofReal ((kB : ℝ) * (T : ℝ) * Real.log 2))
    (h_erasure_needed : erasureRate ≥ intelligenceCreationRate μ X Y τ) :
    (P : ENNReal) ≥ intelligenceCreationRate μ X Y τ *
      ENNReal.ofReal ((kB : ℝ) * (T : ℝ) * Real.log 2) :=
  le_trans (mul_le_mul_left h_erasure_needed _) h_landauer

/-- Self-independence of `Y` implies independence of `X` and `Y` (canon). -/
lemma indep_self_implies_indep_any {Ω A B : Type*} [MeasurableSpace Ω]
    [MeasurableSpace A] [MeasurableSpace B] (μ : Measure Ω)
    [IsProbabilityMeasure μ] (X : Ω → A) (Y : Ω → B)
    (hY : IndepFun Y Y μ) : IndepFun X Y μ := by
  rw [ProbabilityTheory.indepFun_iff_measure_inter_preimage_eq_mul] at hY ⊢
  have hY_const : ∀ s : Set B, MeasurableSet s →
      μ (Y ⁻¹' s) = 0 ∨ μ (Y ⁻¹' s) = 1 := by
    intro s hs
    have h_eq : μ (Y ⁻¹' s) = μ (Y ⁻¹' s) * μ (Y ⁻¹' s) := by
      simpa using hY s s hs hs
    have hfin : μ (Y ⁻¹' s) ≠ ⊤ := MeasureTheory.measure_ne_top μ _
    by_cases hzero : μ (Y ⁻¹' s) = 0
    · exact Or.inl hzero
    · right
      have hreal_pos : 0 < (μ (Y ⁻¹' s)).toReal :=
        ENNReal.toReal_pos hzero hfin
      have hreal_eq := congrArg ENNReal.toReal h_eq
      simp only [ENNReal.toReal_mul] at hreal_eq
      apply (ENNReal.toReal_eq_toReal_iff' hfin ENNReal.one_ne_top).mp
      simp only [ENNReal.toReal_one]
      nlinarith
  intro s t hs ht
  rcases hY_const t ht with ht0 | ht1
  · rw [ht0, mul_zero]
    exact MeasureTheory.measure_mono_null Set.inter_subset_right ht0
  · rw [ht1, mul_one]
    apply MeasureTheory.measure_congr
    rw [MeasureTheory.ae_eq_set]
    constructor
    · rw [show (X ⁻¹' s ∩ Y ⁻¹' t) \ X ⁻¹' s = ∅ by ext x; simp; tauto]
      exact MeasureTheory.measure_empty
    · have htcompl : μ (Y ⁻¹' tᶜ) = 0 := by
        have h := hY t tᶜ ht ht.compl
        rw [show Y ⁻¹' t ∩ Y ⁻¹' tᶜ = ∅ by ext; simp,
          MeasureTheory.measure_empty, ht1, one_mul] at h
        exact h.symm
      exact MeasureTheory.measure_mono_null (by intro x hx; simp_all) htcompl

lemma mutualInformation_eq_zero_iff_indep {Ω A B : Type*}
    [MeasurableSpace Ω] [MeasurableSpace A] [MeasurableSpace B]
    (μ : Measure Ω) [IsFiniteMeasure μ] (X : Ω → A) (Y : Ω → B)
    (hX : AEMeasurable X μ) (hY : AEMeasurable Y μ) :
    mutualInformation μ X Y = 0 ↔ IndepFun X Y μ := by
  unfold mutualInformation
  rw [InformationTheory.klDiv_eq_zero_iff,
    ProbabilityTheory.indepFun_iff_map_prod_eq_prod_map_map hX hY]

lemma mutualInformation_eq_zero_of_entropy_eq_zero {Ω A B : Type*}
    [MeasurableSpace Ω] [MeasurableSpace A] [MeasurableSpace B]
    (μ : Measure Ω) [IsProbabilityMeasure μ] (X : Ω → A) (Y : Ω → B)
    (hH : shannonEntropy μ Y = 0) :
    mutualInformation μ X Y = 0 := by
  by_cases hY : AEMeasurable Y μ
  · by_cases hX : AEMeasurable X μ
    · have hself := (mutualInformation_eq_zero_iff_indep μ Y Y hY hY).mp hH
      exact (mutualInformation_eq_zero_iff_indep μ X Y hX hY).2
        (indep_self_implies_indep_any μ X Y hself)
    · unfold mutualInformation
      rw [MeasureTheory.Measure.map_of_not_aemeasurable hX]
      rw [Measure.map_of_not_aemeasurable]
      · simp
      · exact fun h => hX <| h.fst
  · unfold mutualInformation
    rw [MeasureTheory.Measure.map_of_not_aemeasurable]
    · rw [MeasureTheory.Measure.map_of_not_aemeasurable hY]; simp
    · exact fun h => hY <| h.snd

lemma eventually_finite_entropy {Ω State : Type} [MeasurableSpace Ω]
    [MeasurableSpace State] (μ : Measure Ω) (O : Process Ω State)
    (hB : observationBandwidth μ O ≠ ⊤) :
    ∀ᶠ t in Filter.atTop, observationEntropy μ O t ≠ ⊤ := by
  have hlt : Filter.limsup (fun t : NNReal => observationEntropy μ O t / t) Filter.atTop < ⊤ :=
    lt_top_iff_ne_top.mpr hB
  have hev := Filter.eventually_lt_of_limsup_lt hlt
  filter_upwards [hev, Filter.eventually_gt_atTop (0 : NNReal)] with t ht htpos
  intro hH
  rw [hH, ENNReal.top_div_of_ne_top ENNReal.coe_ne_top] at ht
  exact lt_irrefl _ ht

lemma ennreal_div_eq_div_mul_div (a b c : ENNReal)
    (hb0 : b ≠ 0) (hbt : b ≠ ⊤) :
    a / c = (a / b) * (b / c) := by
  rw [div_eq_mul_inv, div_eq_mul_inv, div_eq_mul_inv, mul_assoc, ← mul_assoc b⁻¹,
    ENNReal.inv_mul_cancel hb0 hbt, one_mul]

lemma decomposition_lemma_pointwise {Ω State : Type} [MeasurableSpace Ω]
    [MeasurableSpace State] (μ : Measure Ω) [IsProbabilityMeasure μ]
    (X : Process Ω State) (O : Process Ω State) (t τ : NNReal)
    (h_finite : observationEntropy μ O t ≠ ⊤) :
    cumulativePredictiveInformation μ X O t τ / t =
    (cumulativePredictiveInformation μ X O t τ / observationEntropy μ O t) *
    (observationEntropy μ O t / t) := by
  by_cases h : observationEntropy μ O t = 0
  · have hI : cumulativePredictiveInformation μ X O t τ = 0 :=
      mutualInformation_eq_zero_of_entropy_eq_zero μ _ _ h
    rw [hI, h]; simp
  · exact ennreal_div_eq_div_mul_div _ _ _ h h_finite

theorem data_bound_lemma_conditional {Ω State : Type} [MeasurableSpace Ω]
    [MeasurableSpace State] (μ : Measure Ω) [IsProbabilityMeasure μ]
    (X : Process Ω State) (O : Process Ω State) (τ : NNReal)
    (hB : observationBandwidth μ O ≠ ⊤)
    (hRho : predictiveRichness μ X O τ ≠ ⊤) :
    intelligenceCreationRate μ X O τ ≤
      predictiveRichness μ X O τ * observationBandwidth μ O := by
  have hEq : intelligenceCreationRate μ X O τ =
      Filter.limsup (fun t : NNReal =>
        (cumulativePredictiveInformation μ X O t τ / observationEntropy μ O t) *
        (observationEntropy μ O t / t)) Filter.atTop := by
    unfold intelligenceCreationRate
    apply Filter.limsup_congr
    filter_upwards [eventually_finite_entropy μ O hB] with t ht
    exact decomposition_lemma_pointwise μ X O t τ ht
  rw [hEq]
  exact ENNReal.limsup_mul_le' (Or.inr hB) (Or.inl hRho)

theorem intelligence_bound {Ω State : Type} [MeasurableSpace Ω]
    [MeasurableSpace State] (μ : Measure Ω) [IsProbabilityMeasure μ]
    (X : Process Ω State) (O : Process Ω State) (τ : NNReal)
    (P T kB : NNReal) (h_kB_pos : 0 < kB) (h_T_pos : 0 < T)
    (h_landauer : SatisfiesLandauerLimit μ X O τ P T kB)
    (hB : observationBandwidth μ O ≠ ⊤)
    (hRho_le_one : predictiveRichness μ X O τ ≤ 1) :
    intelligenceCreationRate μ X O τ ≤
      min (predictiveRichness μ X O τ * observationBandwidth μ O)
        (ENNReal.ofReal ((P : ℝ) / ((kB : ℝ) * (T : ℝ) * Real.log 2))) :=
  le_min (data_bound_lemma_conditional μ X O τ hB
      (ne_of_lt (lt_of_le_of_lt hRho_le_one ENNReal.one_lt_top)))
    (thermodynamic_bound_lemma μ X O τ P T kB h_kB_pos h_T_pos h_landauer)

theorem main : ViridisStatements.P2.DecisionInformationCapacity.Statement :=
  ⟨fun μ _ X O τ P T kB hk hT hL hB hR => intelligence_bound μ X O τ P T kB hk hT hL hB hR,
   fun μ X O τ P T kB hk hT hL => thermodynamic_bound_lemma μ X O τ P T kB hk hT hL,
   fun μ X Y τ P T kB e h1 h2 => landauer_dissipation_bound μ X Y τ P T kB e h1 h2,
   fun μ _ X O τ hB hR => data_bound_lemma_conditional μ X O τ hB hR⟩

end Candidate
