# Statement proposals for P26

Two statements, one Lean module each, over real numbers, finite sums and finite sets only, self-contained over
Mathlib. Keep every definition inside the statement's own namespace.

## P26.Additionality

Reals x b b' with b' <= b. Definition: credit base := max 0 (x - base).
Statement: (1) 0 <= credit b; (2) credit b <= credit b'; (3) b <= x -> credit b' - credit b = b - b'.

Check before proposing: max is monotone; with x >= b >= b' both credits are the plain differences.

Sanity check to include: Project removes 1000 t, true baseline 600, claimed 400: credit should be 400, claimed 600, over-credit 200.
Negative control to describe: With b' > b the claim under-credits instead; the statement is about inflated-baseline over-crediting.

The rationale must say what the model leaves out: the true baseline is unobserved; this statement says what a baseline error costs, not how to estimate it.

## P26.ValueOfWaiting

Natural n; q x y : Fin n -> R with 0 <= q i and sum q = 1.
Statement: max (sum i, q i * x i) (sum i, q i * y i) <= sum i, q i * max (x i) (y i).

Check before proposing: Each max(x_i, y_i) is at least x_i and at least y_i; weights are nonnegative.

Sanity check to include: Two states, q = (0.5, 0.5); convert x = (10, 10), conserve y = (2, 30): now 16, informed 20, value of waiting 4.
Negative control to describe: With negative weights the inequality can fail; it needs q_i >= 0.

The rationale must say what the model leaves out: it ignores the cost of waiting; the extension adds discounting and irreversibility.

## Next rung: P26.QuasiOptionValue (P26-T004, rung extension)

Build on P26.ValueOfWaiting and P21.DiscountedRetention: with discounting and an irreversible conversion, state the Arrow-Fisher quasi-option value as the difference between the informed and uninformed two-period plans and prove it is nonnegative. Credit Arrow and Fisher (1974) and Henry (1974).
