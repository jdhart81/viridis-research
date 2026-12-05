# Statement proposals for P24

Two statements, one Lean module each, over real numbers, finite sums and finite sets only, self-contained over
Mathlib. Keep every definition inside the statement's own namespace.

## P24.OutbreakThreshold

Reals I0 R0 with 0 < I0, 0 <= R0; I : Nat -> R with I 0 = I0 and I (g+1) = R0 * I g.
Statement: (1) I g = I0 * R0 ^ g; (2) R0 < 1 -> sum g in range G, I g <= I0 / (1 - R0); (3) 1 < R0 -> I0 * (1 + g * (R0 - 1)) <= I g.

Check before proposing: Geometric sum bound; Bernoulli's inequality for (3).

Sanity check to include: R0 = 0.8, I0 = 10: total at most 50 cases; R0 = 1.5: generation 10 has at least 60.
Negative control to describe: At R0 = 1 neither branch applies; the total grows linearly. The statement leaves R0 = 1 out on purpose.

The rationale must say what the model leaves out: a mean-field branching model; landscape structure is the extension.

## P24.ControlThreshold

Reals R0 c with 1 < R0, 0 <= c <= 1.
Statement: (1 - c) * R0 < 1 iff 1 - 1 / R0 < c.

Check before proposing: Rearrange with R0 > 0.

Sanity check to include: R0 = 2.5 (an invasive pest): more than 60% of hosts must be protected or removed.
Negative control to describe: Control that is not random (targeting the most connected hosts) can do better than the formula; the statement covers random control.

The rationale must say what the model leaves out: homogeneous mixing; real spread follows the landscape, which P1 and P6 describe.

## Next rung: P24.PercolationSpread (P24-T004, rung extension)

On a finite habitat graph, prove that if each patch transmits independently with probability tau and every patch has at most d neighbours, the expected number of patches reached by generation g is at most (d tau)^g, so spread dies out on average when d tau < 1, and connect it to P1 topology and P6 corridors (corridors can spread pests too). Credit branching-process and percolation literature.
