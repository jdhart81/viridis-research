# Proof route for P33 (a starting point, not a result)

These scripts closed both drafts in this folder on 2026-12-28 under Lean 4.28.0 at the pinned Mathlib
revision, with narrower imports than `import Mathlib` and no axiom beyond propext, Classical.choice and
Quot.sound. They were written in a Claude session, not by a run, and they carry no label. Only the
verifier's own check of a proof against the sealed statement can make a claim PROVEN. If the sealed
text differs from the draft, adapt them. Say in the paper that the run started from this route.

Each script continues inside the statement's namespace (`open Finset Real`), after the draft's
definitions. In a proof file, import the sealed statement and open its namespace.

## P33.ToggleMemory

```lean
variable {n : ℕ}

lemma cardN : (Fintype.card (Omega n) : ℝ) = 2 ^ (n + 1) := by
  simp [Omega, pow_succ, mul_comm]

/-- Entropy of an observable, read along the sample points. -/
lemma H_law {A : Type} [Fintype A] [DecidableEq A] (X : Omega n → A) :
    H (law X) = -∑ ω, (Fintype.card (Omega n) : ℝ)⁻¹ * log (law X (X ω)) := by
  unfold H
  congr 1
  have : ∀ a, law X a * log (law X a) =
      ∑ ω, if X ω = a then (Fintype.card (Omega n) : ℝ)⁻¹ * log (law X a) else 0 := by
    intro a
    conv_lhs => arg 1; unfold law
    rw [sum_mul]
    exact sum_congr rfl fun ω _ => by split <;> simp
  simp_rw [this]
  rw [sum_comm]
  exact sum_congr rfl fun ω _ => by simp

/-- If every value an observable takes has probability `c`, its entropy is `-log c`. -/
lemma H_const {A : Type} [Fintype A] [DecidableEq A] (X : Omega n → A) (c : ℝ)
    (h : ∀ ω, law X (X ω) = c) : H (law X) = -log c := by
  have hc : (Fintype.card (Omega n) : ℝ) ≠ 0 := by rw [cardN]; positivity
  rw [H_law]; simp_rw [h]
  rw [sum_const, card_univ, nsmul_eq_mul, ← mul_assoc, mul_inv_cancel₀ hc, one_mul]

lemma H_inj {A : Type} [Fintype A] [DecidableEq A] (X : Omega n → A)
    (h : Function.Injective X) : H (law X) = (n + 1) * log 2 := by
  rw [H_const X (Fintype.card (Omega n) : ℝ)⁻¹ (fun ω => by simp [law, h.eq_iff]), cardN,
    log_inv, neg_neg, log_pow]
  push_cast; ring

lemma H_world : H (law (world (n := n))) = n * log 2 := by
  rw [H_const _ ((2 : ℝ) ^ n)⁻¹, log_inv, neg_neg, log_pow]
  intro ω
  simp only [law, world, Fintype.sum_prod_type, Fintype.sum_bool, cardN]
  simp only [sum_ite_eq', mem_univ, if_true]
  rw [pow_succ]; field_simp; norm_num

lemma mem_eq (b : Bool) (v : Fin n → Bool) (t : ℕ) :
    mem ((b, v) : Omega n) t = xor b (mem ((false, v) : Omega n) t) := by
  induction t with
  | zero => simp [mem]
  | succ t ih =>
    simp only [mem]
    split
    · rw [ih, Bool.xor_assoc]
    · exact ih

lemma H_mem (t : ℕ) : H (law fun ω : Omega n => mem ω t) = log 2 := by
  rw [H_const _ (2 : ℝ)⁻¹, log_inv, neg_neg]
  intro ω
  generalize mem ω t = a
  simp only [law, Fintype.sum_prod_type]
  rw [sum_comm]
  have : ∀ v : Fin n → Bool, (∑ b, if mem ((b, v) : Omega n) t = a then
      (Fintype.card (Omega n) : ℝ)⁻¹ else 0) = (Fintype.card (Omega n) : ℝ)⁻¹ := by
    intro v
    rw [Fintype.sum_bool, mem_eq true v t, mem_eq false v t]
    cases a <;> cases mem ((false, v) : Omega n) t <;> simp
  simp_rw [this]
  rw [sum_const, card_univ, nsmul_eq_mul, cardN]
  simp only [Fintype.card_fun, Fintype.card_bool, Fintype.card_fin]
  push_cast; rw [pow_succ]; field_simp

lemma inj_mem_world (t : ℕ) : Function.Injective fun ω : Omega n => (mem ω t, world ω) := by
  rintro ⟨b, v⟩ ⟨b', v'⟩ h
  simp only [world, Prod.mk.injEq] at h
  obtain ⟨h1, rfl⟩ := h
  rw [mem_eq b, mem_eq b'] at h1
  have : b = b' := by revert h1; cases b <;> cases b' <;> cases mem ((false, v) : Omega n) t <;> simp
  rw [this]

lemma inj_history : Function.Injective (history (n := n)) := by
  intro ω ω' h
  have hm : ∀ t, t ≤ n → mem ω t = mem ω' t := fun t ht => congrFun h ⟨t, by omega⟩
  refine Prod.ext (hm 0 (by omega)) (funext fun i => ?_)
  have h1 := hm (i + 1) i.2
  simp only [mem, i.2, dif_pos, hm i i.2.le] at h1
  revert h1; cases mem ω' i <;> simp

lemma inj_history_world : Function.Injective fun ω : Omega n => (history ω, world ω) :=
  fun _ _ h => inj_history (congrArg Prod.fst h)

lemma heat_zero (t : Fin n) : heat n t = 0 := by
  unfold heat
  refine sum_eq_zero fun b _ => sum_eq_zero fun m _ => sum_eq_zero fun m' _ => ?_
  have : log (K b m m' / K b m' m) = 0 := by cases b <;> cases m <;> cases m' <;> simp [K]
  rw [this, mul_zero]

lemma info_history : info (history (n := n)) world = n * log 2 := by
  unfold info
  rw [H_inj _ inj_history, H_world, H_inj _ inj_history_world]; ring

theorem main : Statement := by
  intro n
  have h0 : ∑ t, heat n t = 0 := sum_eq_zero fun t _ => heat_zero t
  refine ⟨fun ω t => by simp [K, mem], fun t => heat_zero t, info_history, fun t _ => ?_, fun ε hε hn => ?_⟩
  · unfold info
    rw [H_mem, H_world, H_inj _ (inj_mem_world t)]; ring
  · rw [h0, info_history, not_le]
    have : (0 : ℝ) < n := by exact_mod_cast hn
    have := log_pos (one_lt_two (α := ℝ))
    positivity
```

## P33.LearningPowerBound

```lean
noncomputable def Hjoint (j : M → W → ℝ) : ℝ := -∑ w, ∑ m, j m w * log (j m w)

lemma Hjoint_eq (j : M → W → ℝ) : H (fun x : M × W => j x.1 x.2) = Hjoint j := by
  unfold H Hjoint; rw [Fintype.sum_prod_type, sum_comm]

lemma sub_le_mul_log {a b : ℝ} (ha : 0 < a) (hb : 0 < b) : a - b ≤ a * log (a / b) := by
  have h := log_le_sub_one_of_pos (div_pos hb ha)
  have e : log (a / b) = -log (b / a) := by rw [← log_inv, inv_div]
  have h2 : a * log (b / a) ≤ a * (b / a - 1) := mul_le_mul_of_nonneg_left h ha.le
  have h3 : a * (b / a - 1) = b - a := by field_simp
  rw [e]; linarith

lemma margW_push (U : Update M W) (j : M → W → ℝ) : margW (push U j) = margW j := by
  funext w
  simp only [margW, push]
  rw [sum_comm]
  refine sum_congr rfl fun m _ => ?_
  rw [← mul_sum, U.total, mul_one]

lemma push_law (U : Update M W) {j : M → W → ℝ} (hj : IsLaw j) : IsLaw (push U j) := by
  refine ⟨fun m' w => sum_nonneg fun m _ => mul_nonneg (hj.1 _ _) (U.nonneg _ _ _), ?_⟩
  have h := congrArg (fun f => ∑ w, f w) (margW_push U j)
  simp only [margW] at h
  rw [sum_comm, h, sum_comm]; exact hj.2

/-- **Second law for one update, derived.** Heat covers the drop in joint entropy. -/
theorem second_law (U : Update M W) {j : M → W → ℝ} (hj : IsLaw j) :
    Hjoint j - Hjoint (push U j) ≤ heat U j := by
  have key : ∀ w, 0 ≤ ∑ m, ∑ m', (j m w * U.K w m m' * log (U.K w m m' / U.K w m' m)
      + j m w * U.K w m m' * log (j m w)
      - j m w * U.K w m m' * log (push U j m' w)) := by
    intro w
    have hterm : ∀ m m', j m w * U.K w m m' - push U j m' w * U.K w m' m ≤
        j m w * U.K w m m' * log (U.K w m m' / U.K w m' m)
        + j m w * U.K w m m' * log (j m w)
        - j m w * U.K w m m' * log (push U j m' w) := by
      intro m m'
      have hp' : 0 ≤ push U j m' w := (push_law U hj).1 m' w
      rcases (mul_nonneg (hj.1 m w) (U.nonneg w m m')).eq_or_lt with h0 | hpos
      · rw [← h0]; simp only [zero_mul, add_zero, sub_zero, zero_sub]
        have := mul_nonneg hp' (U.nonneg w m' m); linarith
      · have hjp : 0 < j m w := lt_of_le_of_ne (hj.1 m w)
          (fun h => by rw [← h, zero_mul] at hpos; exact lt_irrefl _ hpos)
        have hK : 0 < U.K w m m' := lt_of_le_of_ne (U.nonneg w m m')
          (fun h => by rw [← h, mul_zero] at hpos; exact lt_irrefl _ hpos)
        have hKr := U.rev w m m' hK
        have hpp : 0 < push U j m' w := lt_of_lt_of_le hpos
          (single_le_sum (f := fun m => j m w * U.K w m m')
            (fun x _ => mul_nonneg (hj.1 x w) (U.nonneg w x m')) (mem_univ m))
        have h := sub_le_mul_log hpos (mul_pos hpp hKr)
        have e : log (j m w * U.K w m m' / (push U j m' w * U.K w m' m)) =
            log (U.K w m m' / U.K w m' m) + log (j m w) - log (push U j m' w) := by
          rw [log_div hpos.ne' (mul_pos hpp hKr).ne', log_mul hjp.ne' hK.ne',
            log_mul hpp.ne' hKr.ne', log_div hK.ne' hKr.ne']; ring
        rw [e] at h
        calc _ ≤ _ := h
          _ = _ := by ring
    have hsum := sum_le_sum fun m (_ : m ∈ univ) => sum_le_sum fun m' (_ : m' ∈ univ) => hterm m m'
    have hz : ∑ m, ∑ m', (j m w * U.K w m m' - push U j m' w * U.K w m' m) = 0 := by
      simp only [sum_sub_distrib]
      have h1 : ∑ m, ∑ m', j m w * U.K w m m' = ∑ m, j m w := by
        refine sum_congr rfl fun m _ => ?_
        rw [← mul_sum, U.total, mul_one]
      have h2 : ∑ m, ∑ m', push U j m' w * U.K w m' m = ∑ m', push U j m' w := by
        rw [sum_comm]
        refine sum_congr rfl fun m _ => ?_
        rw [← mul_sum, U.total, mul_one]
      have h3 := congrFun (margW_push U j) w
      simp only [margW] at h3
      rw [h1, h2, h3, sub_self]
    rw [hz] at hsum
    exact hsum
  have tot := sum_nonneg fun w (_ : w ∈ univ) => key w
  simp only [sum_add_distrib, sum_sub_distrib] at tot
  have e1 : ∑ w, ∑ m, ∑ m', j m w * U.K w m m' * log (j m w) = -Hjoint j := by
    unfold Hjoint; rw [neg_neg]
    refine sum_congr rfl fun w _ => sum_congr rfl fun m _ => ?_
    rw [← sum_mul, ← mul_sum, U.total, mul_one]
  have e2 : ∑ w, ∑ m, ∑ m', j m w * U.K w m m' * log (push U j m' w) = -Hjoint (push U j) := by
    unfold Hjoint; rw [neg_neg]
    refine sum_congr rfl fun w _ => ?_
    rw [sum_comm]
    refine sum_congr rfl fun m' _ => ?_
    rw [← sum_mul]; rfl
  rw [e1, e2] at tot
  unfold heat; linarith

lemma H_nonneg {A : Type} [Fintype A] {p : A → ℝ} (h0 : ∀ a, 0 ≤ p a) (h1 : ∑ a, p a = 1) :
    0 ≤ H p := by
  unfold H
  rw [neg_nonneg]
  refine sum_nonpos fun a _ => mul_nonpos_of_nonneg_of_nonpos (h0 a) (log_nonpos (h0 a) ?_)
  rw [← h1]; exact single_le_sum (fun x _ => h0 x) (mem_univ a)

lemma H_le_log_card {A : Type} [Fintype A] [Nonempty A] {p : A → ℝ} (h0 : ∀ a, 0 ≤ p a)
    (h1 : ∑ a, p a = 1) : H p ≤ log (Fintype.card A) := by
  have hc : (0 : ℝ) < Fintype.card A := by exact_mod_cast Fintype.card_pos
  have hterm : ∀ a, p a - (Fintype.card A : ℝ)⁻¹ ≤ p a * log (p a) + p a * log (Fintype.card A) := by
    intro a
    rcases (h0 a).eq_or_lt with h | h
    · rw [← h]; simp only [zero_mul, add_zero, zero_sub]
      have := inv_pos.mpr hc; linarith
    · have := sub_le_mul_log h (inv_pos.mpr hc)
      rw [div_inv_eq_mul, log_mul h.ne' hc.ne'] at this
      linarith
  have hs := sum_le_sum fun a (_ : a ∈ univ) => hterm a
  rw [sum_sub_distrib, sum_add_distrib, ← sum_mul, h1, one_mul] at hs
  simp only [sum_const, card_univ, nsmul_eq_mul] at hs
  rw [mul_inv_cancel₀ hc.ne'] at hs
  unfold H; linarith

lemma margM_law {j : M → W → ℝ} (hj : IsLaw j) :
    (∀ m, 0 ≤ margM j m) ∧ ∑ m, margM j m = 1 :=
  ⟨fun m => sum_nonneg fun w _ => hj.1 m w, hj.2⟩


theorem learned_le (U : Update M W) {j : M → W → ℝ} (hj : IsLaw j) :
    learned U j ≤ heat U j + (H (margM (push U j)) - H (margM j)) := by
  have h := second_law U hj
  unfold learned info
  rw [margW_push, Hjoint_eq, Hjoint_eq]; linarith

theorem total_learned_le (R : Run M W) (n : ℕ) :
    ∑ t ∈ range n, learned (R.U t) (R.j t) ≤
      ∑ t ∈ range n, heat (R.U t) (R.j t) + log (Fintype.card M) := by
  have hne : Nonempty M := by
    by_contra h
    rw [not_nonempty_iff] at h
    have := (R.law 0).2
    simp at this
  have h : ∑ t ∈ range n, learned (R.U t) (R.j t) ≤
      ∑ t ∈ range n, heat (R.U t) (R.j t) + (H (margM (R.j n)) - H (margM (R.j 0))) := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [sum_range_succ, sum_range_succ]
      have := learned_le (R.U n) (R.law n)
      rw [← R.memory_kept n] at this; linarith
  have h0 := H_nonneg (margM_law (R.law 0)).1 (margM_law (R.law 0)).2
  have h1 := H_le_log_card (margM_law (R.law n)).1 (margM_law (R.law n)).2
  linarith

def toggle : Update Bool Bool where
  K b m m' := if m' = xor m b then 1 else 0
  nonneg _ _ _ := by split <;> norm_num
  total b m := by cases b <;> cases m <;> simp
  rev b m m' := by cases b <;> cases m <;> cases m' <;> simp

noncomputable def copier : Update Bool Bool where
  K b _ m' := if m' = b then 3 / 4 else 1 / 4
  nonneg _ _ _ := by split <;> norm_num
  total b _ := by cases b <;> norm_num
  rev b m m' := by cases b <;> cases m <;> cases m' <;> norm_num

noncomputable def copierRun : Run Bool Bool where
  U _ := copier
  j _ _ _ := 1 / 4
  law _ := ⟨fun _ _ => by norm_num, by norm_num [Fintype.sum_bool]⟩
  memory_kept _ := by
    funext m; cases m <;> norm_num [margM, push, copier, Fintype.sum_bool]

lemma blank_learns : IsLaw (fun m _ : Bool => if m then (0 : ℝ) else 1 / 2) ∧
    heat toggle (fun m _ : Bool => if m then (0 : ℝ) else 1 / 2) = 0 ∧
    learned toggle (fun m _ : Bool => if m then (0 : ℝ) else 1 / 2) = log 2 := by
  have e12 : log (1 / 2 : ℝ) = -log 2 := by rw [log_div (by norm_num) (by norm_num), log_one]; ring
  refine ⟨⟨fun m _ => by cases m <;> norm_num, by norm_num [Fintype.sum_bool]⟩, by simp [heat, toggle], ?_⟩
  simp only [learned, info, H, margM, margW, push, toggle, Fintype.sum_prod_type, Fintype.sum_bool]
  norm_num [-one_div]
  norm_num [e12, -one_div]
  try ring

/-- Not vacuous: on a fresh fair input the copier really learns. -/
theorem copier_learns : 0 < learned copier (fun _ _ => (1 / 4 : ℝ)) := by
  have h27 : log 2 * 4 < log 3 * 3 := by
    have : log ((2 : ℝ) ^ 4) < log ((3 : ℝ) ^ 3) := log_lt_log (by norm_num) (by norm_num)
    rw [log_pow, log_pow] at this; push_cast at this; linarith
  have e38 : log (3 / 8 : ℝ) = log 3 - 3 * log 2 := by
    rw [log_div (by norm_num) (by norm_num), show (8 : ℝ) = 2 ^ 3 by norm_num, log_pow]; push_cast; ring
  have e18 : log (1 / 8 : ℝ) = -(3 * log 2) := by
    rw [log_div (by norm_num) (by norm_num), show (8 : ℝ) = 2 ^ 3 by norm_num, log_pow, log_one]
    push_cast; ring
  have e12 : log (1 / 2 : ℝ) = -log 2 := by rw [log_div (by norm_num) (by norm_num), log_one]; ring
  have e14 : log (1 / 4 : ℝ) = -(2 * log 2) := by
    rw [log_div (by norm_num) (by norm_num), show (4 : ℝ) = 2 ^ 2 by norm_num, log_pow, log_one]
    push_cast; ring
  have e34 : log (3 / 4 : ℝ) = log 3 - 2 * log 2 := by
    rw [log_div (by norm_num) (by norm_num), show (4 : ℝ) = 2 ^ 2 by norm_num, log_pow]; push_cast; ring
  simp only [learned, info, H, margM, margW, push, copier, Fintype.sum_prod_type, Fintype.sum_bool]
  norm_num [-one_div]
  norm_num [e38, e18, e12, e14, e34, -one_div]
  linarith


theorem main : Statement := by
  refine ⟨fun M W _ _ U j hj => learned_le U hj, ?_, ⟨toggle, _, blank_learns⟩,
    ⟨copierRun, _, heat copier (fun _ _ => 1 / 4), copier_learns, fun _ => ⟨le_refl _, le_refl _⟩⟩⟩
  intro M W _ _ R n kB T dt P hn hkB hT hdt hP
  have hl : 0 < log 2 := log_pos one_lt_two
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  have hτ : 0 < (n : ℝ) * dt := mul_pos hn' hdt
  have hk : 0 < kB * T := mul_pos hkB hT
  have h1 := total_learned_le R n
  have h2 : ∑ t ∈ range n, heat (R.U t) (R.j t) ≤ P * (n * dt) / (kB * T) := by
    rw [le_div_iff₀ hk]; linarith
  have h3 : ∑ t ∈ range n, learned (R.U t) (R.j t) ≤
      P * (n * dt) / (kB * T) + log (Fintype.card M) := by linarith
  have h4 : (∑ t ∈ range n, learned (R.U t) (R.j t)) / log 2 / (n * dt) ≤
      (P * (n * dt) / (kB * T) + log (Fintype.card M)) / log 2 / (n * dt) := by gcongr
  refine h4.trans (le_of_eq ?_)
  field_simp
```
