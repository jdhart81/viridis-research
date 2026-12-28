import Mathlib

/-!
# P33 · What a finite memory can learn per second on a power budget

Model. A memory with finitely many states `M` and a world with finitely many states `W`. In step
`t` the learner updates its memory with transition probabilities `K w m m'` that may depend on the
world state `w`; the world is only read, so `w` does not change during the update. Between updates
the world may change in any way at all, and may depend on the memory in any way at all, as long as
the memory is left alone.

* **Learning** in a step is the change in the mutual information between memory and world that the
  learner's own update causes: `I(M'; W) - I(M; W)` with `W` held fixed. It counts what the memory
  *holds*, not what its history shows (see `P33.ToggleMemory` for why).
* **Heat** is not chosen here. It is read off the transition probabilities by microscopic
  reversibility (local detailed balance): a jump `m → m'` gives the bath
  `log (K w m m' / K w m' m)` units of `k_B T`. That rule, and the single bath temperature `T`, are
  inputs from physics. No energy price per bit is assumed anywhere. A step is one jump under fixed
  conditions; a longer operation, such as a slowly driven reset, is a sequence of steps.
* **Total learning** adds up the gains made in the learner's updates. What is lost when the memory
  goes out of date between updates is not subtracted, so the total can grow for ever although the
  memory never holds more than `log2 |M|` bits at once.
* `P` is any number that is at least the mean heat given off per second. It is not the power
  supplied, and the world's own energy costs are not counted.

`Statement`:
1. one step: `learned ≤ heat + H(M') - H(M)` (nats; heat in units of `k_B T`);
2. `n ≥ 1` steps of length `dt`: the mean learning rate in bits per second is at most
   `P / (k_B T ln 2) + log2 |M| / (n dt)`;
3. the memory term cannot be dropped: some one-bit learner learns a full bit for no heat (by
   filling a blank memory);
4. the bound is not empty: some one-bit learner goes on learning at least a fixed positive amount
   in every step, for ever, with its heat per step bounded.

The physics is known: Barato, Hartich and Seifert (2014) and Horowitz and Esposito (2014), and
Goldt and Seifert (2017) for learning. This is a restatement for finite memories in discrete time.
It bounds the learning rate defined above and no other. It says nothing about the factor `D`, about
any real learner, brain, computer or ecosystem, or about whether power is spent on learning. The
Intelligence Bound (Hart 2025) stays a conjecture.
-/

namespace ViridisStatements.P33.LearningPowerBound

open Finset Real

/-- Shannon entropy (nats) of a finite mass function. -/
noncomputable def H {A : Type} [Fintype A] (p : A → ℝ) : ℝ := -∑ a, p a * log (p a)

/-- A learner update that only reads the world: for each world state `w`, a transition matrix on the
memory. Any jump that can happen can also happen in reverse, so its heat is finite. -/
structure Update (M W : Type) [Fintype M] where
  K : W → M → M → ℝ
  nonneg : ∀ w m m', 0 ≤ K w m m'
  total : ∀ w m, ∑ m', K w m m' = 1
  rev : ∀ w m m', 0 < K w m m' → 0 < K w m' m

variable {M W : Type} [Fintype M] [Fintype W]

/-- `j m w` is a joint probability distribution of memory and world. -/
def IsLaw (j : M → W → ℝ) : Prop := (∀ m w, 0 ≤ j m w) ∧ ∑ m, ∑ w, j m w = 1

/-- Distribution of the memory alone. -/
def margM (j : M → W → ℝ) : M → ℝ := fun m => ∑ w, j m w

/-- Distribution of the world alone. -/
def margW (j : M → W → ℝ) : W → ℝ := fun w => ∑ m, j m w

/-- Mutual information between memory and world (nats). -/
noncomputable def info (j : M → W → ℝ) : ℝ :=
  H (margM j) + H (margW j) - H (fun x : M × W => j x.1 x.2)

/-- Joint distribution after the update, with the world state unchanged. -/
def push (U : Update M W) (j : M → W → ℝ) : M → W → ℝ := fun m' w => ∑ m, j m w * U.K w m m'

/-- Mean heat given to the bath (units of `k_B T`), by microscopic reversibility. -/
noncomputable def heat (U : Update M W) (j : M → W → ℝ) : ℝ :=
  ∑ w, ∑ m, ∑ m', j m w * U.K w m m' * log (U.K w m m' / U.K w m' m)

/-- What the learner's own update adds to the information its memory holds about the world. -/
noncomputable def learned (U : Update M W) (j : M → W → ℝ) : ℝ := info (push U j) - info j

/-- A run: in step `t` the pair has joint distribution `j t` and the learner applies `U t`; the world
then changes in any way that leaves the memory's own distribution alone. -/
structure Run (M W : Type) [Fintype M] [Fintype W] where
  U : ℕ → Update M W
  j : ℕ → M → W → ℝ
  law : ∀ t, IsLaw (j t)
  memory_kept : ∀ t, margM (j (t + 1)) = margM (push (U t) (j t))

/-- **Proposed sealed target `P33.LearningPowerBound`.** -/
def Statement : Prop :=
  -- 1. one step
  (∀ (M W : Type) [Fintype M] [Fintype W] (U : Update M W) (j : M → W → ℝ), IsLaw j →
    learned U j ≤ heat U j + (H (margM (push U j)) - H (margM j))) ∧
  -- 2. mean learning rate in bits per second
  (∀ (M W : Type) [Fintype M] [Fintype W] (R : Run M W) (n : ℕ) (kB T dt P : ℝ),
    1 ≤ n → 0 < kB → 0 < T → 0 < dt →
    kB * T * ∑ t ∈ range n, heat (R.U t) (R.j t) ≤ P * (n * dt) →
    (∑ t ∈ range n, learned (R.U t) (R.j t)) / log 2 / (n * dt) ≤
      P / (kB * T * log 2) + log (Fintype.card M) / log 2 / (n * dt)) ∧
  -- 3. the memory term cannot be dropped
  (∃ (U : Update Bool Bool) (j : Bool → Bool → ℝ),
    IsLaw j ∧ heat U j = 0 ∧ learned U j = log 2) ∧
  -- 4. learning that never stops exists
  (∃ (R : Run Bool Bool) (c C : ℝ), 0 < c ∧
    ∀ t, c ≤ learned (R.U t) (R.j t) ∧ heat (R.U t) (R.j t) ≤ C)

/-! ## Sanity checks -/

/-- A toggling memory gives off no heat, whatever the inputs. -/
example (U : Update Bool Bool) (h : ∀ b m m', U.K b m m' = if m' = xor m b then 1 else 0)
    (j : Bool → Bool → ℝ) : heat U j = 0 := by
  simp [heat, h]

/-- Heat is not zero by definition: a memory that settles to 0 (up) with probability `3/4` and to
1 (down) with probability `1/4`, started in 1, gives off `(3/4) log 3 > 0`. -/
example (U : Update Bool Unit) (h : ∀ m m', U.K () m m' = if m' then 1 / 4 else 3 / 4) :
    heat U (fun m _ => if m then 1 else 0) = 3 / 4 * log 3 := by
  norm_num [heat, h, Fintype.sum_bool]

/-- Worked numbers: one watt at 300 K, `k_B = 1.380649e-23`, allows less than `3.5e20` bits per
second, using `log 2 > 0.69`. An upper limit, not a prediction. -/
example (h : (0.69 : ℝ) < log 2) : 1 / (1.380649e-23 * 300 * log 2) < (3.5e20 : ℝ) := by
  rw [div_lt_iff₀ (by positivity)]; nlinarith

end ViridisStatements.P33.LearningPowerBound
