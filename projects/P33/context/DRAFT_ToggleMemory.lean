import Mathlib

/-!
# P33 · A one-bit memory whose history gains information for no heat

Model. `m0` is a fair bit and `w 0, …, w (n-1)` are fair bits, all independent. The bits `w` are the
world and are only read. A one-bit memory starts at `m0` and at step `t` becomes
`mem (t+1) = mem t xor w t`: it toggles when the input bit is 1.

Heat of a step is not chosen here. It is read off the transition probabilities by microscopic
reversibility (local detailed balance): a jump `m → m'` made with probability `K b m m'` while the
input is `b` gives the bath `log (K b m m' / K b m' m)` units of `k_B T`. That rule is an input from
physics. Information and entropy are in nats, so one bit is `log 2`.

`Statement`, for every number of steps `n`:
1. the memory follows the jump probabilities `K`, and every step gives off heat `0`;
2. the *history* of the memory, meaning the full sequence of its states, carries `n` bits about the
   world: `I(history; w) = n log 2` (the one-bit memory does not itself store this sequence);
3. the memory itself never holds anything: `I(mem t; w) = 0` at every time `t ≤ n`. This uses the
   random start; from a known start the memory would hold the parity of the bits read;
4. so no price per bit of history exists: for `n ≥ 1` and any `ε > 0`,
   `ε * I(history; w) ≤ heat` is false.

This is an idealised reversible device. The cost of supplying the bits, or of recording the history
somewhere else, is outside the model.

What it is for: a bound of the form "power ≥ (bits per second) × k_B T ln 2" cannot hold for every
one-bit learner when the bits counted are those in the learner's history. It concerns the way
information is counted. It does not refute, and does not prove, the Intelligence Bound
(Hart 2025), which stays a conjecture.
-/

namespace ViridisStatements.P33.ToggleMemory

open Finset Real

/-- Shannon entropy (nats) of a finite mass function. -/
noncomputable def H {A : Type} [Fintype A] (p : A → ℝ) : ℝ := -∑ a, p a * log (p a)

/-- The sample space: the starting memory bit and the `n` world bits. -/
abbrev Omega (n : ℕ) : Type := Bool × (Fin n → Bool)

/-- Distribution of `X` when every point of the sample space is equally likely. -/
noncomputable def law {n : ℕ} {A : Type} [DecidableEq A] (X : Omega n → A) (a : A) : ℝ :=
  ∑ ω, if X ω = a then (Fintype.card (Omega n) : ℝ)⁻¹ else 0

/-- Mutual information `H(X) + H(Y) - H(X, Y)` (nats). -/
noncomputable def info {n : ℕ} {A B : Type} [Fintype A] [Fintype B] [DecidableEq A] [DecidableEq B]
    (X : Omega n → A) (Y : Omega n → B) : ℝ :=
  H (law X) + H (law Y) - H (law fun ω => (X ω, Y ω))

/-- The world bits. -/
def world {n : ℕ} (ω : Omega n) : Fin n → Bool := ω.2

/-- The memory after `t` steps; it toggles when the bit read is 1, and rests after step `n`. -/
def mem {n : ℕ} (ω : Omega n) : ℕ → Bool
  | 0 => ω.1
  | t + 1 => if h : t < n then xor (mem ω t) (ω.2 ⟨t, h⟩) else mem ω t

/-- The whole history of the memory, from time `0` to time `n`. -/
def history {n : ℕ} (ω : Omega n) : Fin (n + 1) → Bool := fun t => mem ω t

/-- Probability of the jump `m → m'` when the bit read is `b`: a toggle, with certainty. -/
def K (b m m' : Bool) : ℝ := if m' = xor m b then 1 else 0

/-- Mean heat (units of `k_B T`) of step `t`, by microscopic reversibility. -/
noncomputable def heat (n : ℕ) (t : Fin n) : ℝ :=
  ∑ b, ∑ m, ∑ m', law (fun ω : Omega n => (mem ω t, ω.2 t)) (m, b) * K b m m' *
    log (K b m m' / K b m' m)

/-- **Proposed sealed target `P33.ToggleMemory`.** -/
def Statement : Prop :=
  ∀ n : ℕ,
    -- 1. the memory follows `K`, and no step gives off heat
    (∀ (ω : Omega n) (t : Fin n), K (ω.2 t) (mem ω t) (mem ω (t + 1)) = 1) ∧
    (∀ t, heat n t = 0) ∧
    -- 2. the history carries one bit per step about the world
    info (history (n := n)) world = n * log 2 ∧
    -- 3. the memory itself never carries anything about the world
    (∀ t ≤ n, info (fun ω : Omega n => mem ω t) world = 0) ∧
    -- 4. no price per bit of history
    (∀ ε : ℝ, 0 < ε → 1 ≤ n → ¬ (ε * info (history (n := n)) world ≤ ∑ t, heat n t))

/-! ## Sanity checks -/

/-- Worked run: start at 0, read 1, 0, 1. The memory goes 0, 1, 1, 0. -/
example : (fun t => mem ((false, ![true, false, true]) : Omega 3) t) ∘ ![0, 1, 2, 3] =
    ![false, true, true, false] := by decide

/-- The toggle is a genuine probability kernel. -/
example : ∀ b m, ∑ m', K b m m' = 1 := by
  intro b m; cases b <;> cases m <;> simp [K]

/-- Every jump is as likely as its reverse, which is why it costs nothing. -/
example : ∀ b m m', K b m m' = K b m' m := by
  intro b m m'; cases b <;> cases m <;> cases m' <;> simp [K]

/-- The history determines the inputs: two runs with the same three-step history are the same. -/
example : Function.Injective (history (n := 2)) := by decide

/-- Negative control: heat is not zero by definition. With jump probabilities `3/4` and `1/4` in
place of `1` and `1`, the ratio rule gives `log 3 > 0`. -/
example : 0 < log ((3 / 4 : ℝ) / (1 / 4)) := log_pos (by norm_num)

end ViridisStatements.P33.ToggleMemory
