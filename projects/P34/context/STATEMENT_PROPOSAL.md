# Statement proposals for P34

Three statements, one Lean module each, self-contained over Mathlib. Keep every definition inside
the statement's own namespace. Entropy is in nats; `Real.log 0 = 0` in Mathlib, so a term with
probability zero contributes zero.

## P34.PartsCapacity

Definition, for a finite type A and p : A -> Real: H p := - sum over a of p a * Real.log (p a).
A law is p with p a >= 0 for all a and sum p = 1.
Statement, for every natural n:
(1) Fintype.card (Fin n -> Bool) = 2 ^ n;
(2) for every law p on Fin n -> Bool, H p <= n * Real.log 2;
(3) the uniform law u := fun _ => 1 / 2 ^ n is a law and H u = n * Real.log 2;
(4) locked parts: for every law p on Fin (n + 1) -> Bool that is zero at every configuration other
    than the all-true and the all-false one, H p <= Real.log 2.

Check before proposing: (2) is Gibbs' inequality with the uniform law. For a, b > 0,
a - b <= a * log (a / b) (from log x <= x - 1 at x = b / a). Apply it with a = p w and b = 1 / c,
c = 2 ^ n, handle p w = 0 separately, and sum: 1 - 1 <= sum p log p + log c. It is easiest to
prove H p <= log (card A) for any nonempty finite A first, then use (1) and
Real.log (2 ^ n) = n * Real.log 2. (3) the sum has 2 ^ n equal terms. (4) the two constant
configurations differ because n + 1 >= 1; the sum reduces to those two points, whose masses are a
law on Bool, so the general bound gives log 2.

Sanity checks to include: n = 0 gives one state and H = 0; n = 3 gives 8 states and bound
3 * log 2; a point mass has H = 0.
Negative control to describe: part (4). With 10 locked parts the bound from (2) is 10 * log 2 but
the truth is at most log 2, so independence of the parts, not their number, is what (3) needs.

The rationale must say: this is Shannon's bound (credit Shannon 1948); the number of states grows
exponentially with n while the entropy bound grows linearly; and the statement says nothing about
a living system without the field premises RICH, NOSUB and RESTORE as worded in README.md. Name
those three premises in the rationale as field premises that are not proved, and cite
inputs/context/EXPLORATORY_RESULTS.md for their exploratory status. Cite Viridis Canon
`FiniteMemoryIntelligenceBound.lean` (`rich_world_capacity`, `locked_parts_hold_one_bit`) as the
place the same facts are proved in mutual-information form.

## P34.EffectiveModes

For a finite type I and v : I -> Real, modes v := (sum v) ^ 2 / (sum of v i ^ 2).
Statement:
(1) if v i >= 0 for all i and 0 < sum of v i ^ 2, then 1 <= modes v;
(2) if 0 < sum of v i ^ 2, then modes v <= Fintype.card I;
(3) if I is nonempty and c > 0, then modes (fun _ => c) = Fintype.card I;
(4) for i0 : I and c != 0, modes (fun i => if i = i0 then c else 0) = 1;
(5) for c > 0, modes (fun i => c * v i) = modes v.

Check before proposing: (1) sum v i ^ 2 <= sum over i of v i * (sum v) because each v i <= sum v
and v i >= 0. (2) is Cauchy-Schwarz; Mathlib has `sq_sum_le_card_mul_sum_sq`. (3), (4) by direct
computation. (5) c ^ 2 cancels; if sum of v i ^ 2 = 0 both sides are 0 / 0 = 0 in Lean, so no
hypothesis is needed, but check that case.

Sanity checks to include: v = (1, 1, 1, 1) gives 4; v = (1, 0, 0, 0) gives 1; v = (3, 1) gives
16 / 10.
Negative control to describe: part (4). A system with many parts where one part carries all the
variation has one mode, so more parts do not by themselves give more modes. Without v >= 0 part (1)
fails: v = (1, -1) gives 0.

The rationale must say this is the participation ratio (inverse Simpson index of the variance
shares), a standard quantity, and that estimating it from field data needs noise-corrected
variances; cite inputs/context/EXPLORATORY_RESULTS.md for how the exploratory tests estimated it.

## P34.CeilingScaling

Reals kB T T' P P'. ceiling kB T P := P / (kB * T * Real.log 2).
Statement:
(1) if 0 < kB, 0 < T and P <= P', then ceiling kB T P <= ceiling kB T P';
(2) if 0 < kB, 0 < T, T <= T' and 0 <= P, then ceiling kB T' P <= ceiling kB T P;
(3) if 0 < kB, 0 < T, 0 < T' and P != 0, then ceiling kB T' P / ceiling kB T P = T / T';
(4) (300 : Real) / 297 < 1.011.

Check before proposing: Real.log 2 > 0 (`Real.log_pos` with 1 < 2). (1) and (2) are monotonicity
of division by a positive number. (3) by `field_simp`. (4) by `norm_num`.

Sanity checks to include: doubling P doubles the ceiling; T' = T gives ratio 1.
Negative control to describe: with P = 0 part (3) reads 0 / 0 = 0 in Lean, not T / T', which is why
P != 0 is assumed; and (2) needs 0 <= P, since for negative P the inequality reverses.

The rationale must say: the ceiling is the energy term of the Finite-Memory Intelligence Bound in
Viridis Canon (P is heat given off per second, by the local-detailed-balance reading stated there);
part (3) means a few kelvin of cooling near 300 K changes the ceiling by about one percent; and
nothing here shows that any real system comes near the ceiling. Credit Landauer (1961) and Bennett
(1982) for the k_B T ln 2 scale.
