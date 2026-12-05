# Statement proposals for P25

Two statements, one Lean module each, over real numbers, finite sums and finite sets only, self-contained over
Mathlib. Keep every definition inside the statement's own namespace.

## P25.BreedersEquation

Reals h2 S with 0 <= h2 <= 1; z : Nat -> R with z (t+1) = z t + h2 * S.
Statement: (1) |h2 * S| <= |S|; (2) 0 <= S -> 0 <= h2 * S; (3) z t = z 0 + t * h2 * S.

Check before proposing: Multiply bounds; induction for (3).

Sanity check to include: h2 = 0.3, S = 2 days earlier budburst per generation: response 0.6 days per generation.
Negative control to describe: With h2 > 1 (impossible for a heritability) part 1 fails; the statement needs h2 <= 1.

The rationale must say what the model leaves out: the breeder's equation is a short-term, additive approximation.

## P25.AdaptiveLag

Reals k h2 Smax with 0 <= h2 <= 1, 0 <= Smax; theta z : Nat -> R with theta (t+1) = theta t + k, z (t+1) - z t <= h2 * Smax, and z 0 = theta 0.
Statement: (1) theta t - z t >= t * (k - h2 * Smax); (2) (for all t, theta t - z t <= 0) -> k <= h2 * Smax.

Check before proposing: Sum the per-generation steps; for (2) take t = 1.

Sanity check to include: k = 1 day per generation, h2 = 0.3, Smax = 2: the gap grows by 0.4 days each generation.
Negative control to describe: If selection could be unbounded (Smax infinite) there would be no lag; strong selection also costs population size, which the statement leaves out.

The rationale must say what the model leaves out: constant k and h2; P17 shows h2 itself erodes in small populations, which is the extension.

## Next rung: P25.AdaptiveCapacityDecay (P25-T004, rung extension)

Combine P25.AdaptiveLag with P17.HeterozygosityDecay: if additive variance decays as V_A(t) = V_A(0)(1 - 1/(2N))^t, the per-generation response shrinks geometrically and a population facing a steady climate velocity (P18) falls behind at a growing rate. Credit Lynch and Lande (1993) and Burger and Lynch (1995).
