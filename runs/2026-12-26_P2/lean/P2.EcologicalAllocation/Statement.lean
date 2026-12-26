import Mathlib

/-!
# P2 · re-certification: Ecological-thermodynamic allocation (the TRWFN core)

The live Viridis OS Ecological-thermodynamic allocation kernel allocates a retrofit effort
share `x ∈ [0, 1]` to each site by water-filling. From inputs **declared by its user**, per
site a marginal benefit (value) `b`, an embodied energy cost `c`, a curvature (friction,
diminishing returns) `q`, and a shadow price `λ` (`lambda`) of the shared energy budget, it
reports the clipped allocation `min 1 (max 0 ((b − λ c)/q))`. It also compares net benefits
under two declared embodied-burden accounts `s1 ≤ s2`.

Its formal backing is five theorems of `TRWFN_ViridisRun139.lean` in the archived canon
(github.com/jdhart81/viridis-canon, commit 80d32904d751b45f415e23f872510cc2eddca3ff, sha256
26144b575077db3d20d650a13321abf99d9fd5105d01209e760bdaa5130b8530):
`clippedAllocation_nonnegative`, `clippedAllocation_le_one`, `interior_stationarity`,
`embodied_burden_lowers_benefit` and `retrofit_allocation_nonvacuous`. This module restates
them, over the canon definition `clippedAllocation`, as one target. Nothing is imported from or
copied wholesale out of the canon file.

The statement certifies the allocation rule **for the declared inputs**. It does not certify
the inputs (prices, measured costs, curvatures, energy accounts), that a quadratic benefit
`b x − (q/2) x²` describes any site, or that the allocation is optimal; the canon docstring says
the same ("These do not validate input prices, measurements, ... empirical impact").
-/

namespace ViridisStatements.P2.EcologicalAllocation

/-- Water-filling allocation: the interior stationary point `(b − λ c)/q` of the site
objective `b x − (q/2) x² − λ c x`, clipped to `[0, 1]` (canon `clippedAllocation`,
unchanged). -/
noncomputable def clippedAllocation (b c q lambda : Real) : Real :=
  min 1 (max 0 ((b - lambda * c) / q))

/-- **Proposed sealed target `P2.EcologicalAllocation`.** The five canon theorems, with their
canon hypotheses, in canon order. The hypothesis of part 3 is kept in the canon's Boolean form
`(q != 0) = true`; it is equivalent to `q ≠ 0` (see the first sanity check). -/
def Statement : Prop :=
  -- 1. `clippedAllocation_nonnegative`.
  (∀ (b c q lambda : Real), 0 ≤ clippedAllocation b c q lambda) ∧
  -- 2. `clippedAllocation_le_one`.
  (∀ (b c q lambda : Real), clippedAllocation b c q lambda ≤ 1) ∧
  -- 3. `interior_stationarity`: the unclipped point zeroes the marginal net benefit.
  (∀ (b c q lambda x : Real), (q != 0) = true → x = (b - lambda * c) / q →
    b - q * x - lambda * c = 0) ∧
  -- 4. `embodied_burden_lowers_benefit`: a larger embodied burden lowers net benefit.
  (∀ (gross s1 s2 : Real), s1 ≤ s2 → gross - s2 ≤ gross - s1) ∧
  -- 5. `retrofit_allocation_nonvacuous` (canon states the same equation twice).
  (clippedAllocation 2 1 2 1 = (1 : Real) / 2 ∧ clippedAllocation 2 1 2 1 = (1 : Real) / 2)

/-! ## Sanity checks

Equality and order on `ℝ` are not decidable, so real-valued checks use `norm_num`; the
arithmetic cores are also checked by `decide` over `ℤ` or `ℕ` with cleared denominators. -/

/-- The canon's Boolean hypothesis `(q != 0) = true` means `q ≠ 0`. -/
example (q : Real) : ((q != 0) = true) ↔ q ≠ 0 := by simp

/-- Interior case (canon witness): `b = 2`, `c = 1`, `q = 2`, `λ = 1` gives
`(2 − 1)/2 = 1/2`, inside `[0, 1]`, so no clipping. -/
example : clippedAllocation 2 1 2 1 = 1/2 := by norm_num [clippedAllocation]

/-- The same arithmetic by `decide` over `ℤ` (allocation in halves): `2 − 1·1 = 1` half, and
`0 ≤ 1 ≤ 2` halves. -/
example : ((2 : ℤ) - 1 * 1 = 1) ∧ (0 : ℤ) ≤ 1 ∧ (1 : ℤ) ≤ 2 := by decide

/-- Clipping at the top: a high benefit `b = 10` with `c = 1`, `q = 2`, `λ = 1` gives raw
`9/2 > 1`, allocated `1` (fill the site completely). -/
example : clippedAllocation 10 1 2 1 = 1 := by norm_num [clippedAllocation]

/-- Clipping at the bottom: when the priced embodied cost exceeds the benefit (`b = 1`,
`c = 3`, `q = 2`, `λ = 1`, raw `−1`), the site gets nothing. -/
example : clippedAllocation 1 3 2 1 = 0 := by norm_num [clippedAllocation]

/-- A higher shadow price lowers the allocation: at `b = 2`, `c = 1`, `q = 2`, raising `λ`
from `1` to `3/2` lowers the share from `1/2` to `1/4`. -/
example : clippedAllocation 2 1 2 (3/2) = 1/4 ∧
    clippedAllocation 2 1 2 (3/2) < clippedAllocation 2 1 2 1 := by
  norm_num [clippedAllocation]

/-- Stationarity at the witness: `2 − 2·(1/2) − 1·1 = 0`. -/
example : (2 : Real) - 2 * (1/2) - 1 * 1 = 0 := by norm_num

/-- Embodied burden: gross `10`, burdens `3 ≤ 5`, net benefits `5 ≤ 7` (by `decide` over `ℤ`). -/
example : ((10 : ℤ) - 5 ≤ 10 - 3) := by decide

/-! ## Negative controls -/

/-- Clipping is needed for parts 1 and 2: the raw point `(b − λ c)/q` is not in `[0, 1]` in
general (`−1` and `9/2` above). -/
example : (1 - 1 * 3) / (2 : Real) < 0 ∧ 1 < (10 - 1 * 1) / (2 : Real) := by norm_num

/-- `q ≠ 0` is needed in part 3: at `q = 0`, Lean's `x / 0 = 0` gives `x = 0`, and the marginal
net benefit `b − λ c` is not zero for `b = 2`, `c = 1`, `λ = 1`. -/
example : ¬ ((2 : Real) - 0 * ((2 - 1 * 1) / 0) - 1 * 1 = 0) := by norm_num

/-- `s1 ≤ s2` is needed in part 4: with burdens `s1 = 5 > s2 = 3`, the net benefit under `s2`
is the larger one. -/
example : ¬ ((10 : ℤ) - 3 ≤ 10 - 5) := by decide

/-- Part 5 is a specific value, not a free equation: the witness inputs do not give `1`. -/
example : clippedAllocation 2 1 2 1 ≠ 1 := by norm_num [clippedAllocation]

/-- Part 3 is about the unclipped point only: the clipped allocation need not be stationary.
At `b = 10`, `c = 1`, `q = 2`, `λ = 1` the allocation is `1` and the marginal net benefit
there is `10 − 2 − 1 = 7 ≠ 0`. -/
example : (10 : Real) - 2 * clippedAllocation 10 1 2 1 - 1 * 1 ≠ 0 := by
  norm_num [clippedAllocation]

/-- A non-positive curvature (`q < 0`, increasing returns) still yields a number in `[0, 1]`,
but it is the clip of a minimiser, not a maximiser: `b = 2`, `c = 1`, `q = −2`, `λ = 1` gives
raw `−1/2`, allocated `0`. Parts 1 and 2 hold for every declared `q`; the water-filling reading
needs `q > 0`, which the statement does not assume. -/
example : clippedAllocation 2 1 (-2) 1 = 0 := by norm_num [clippedAllocation]

end ViridisStatements.P2.EcologicalAllocation
