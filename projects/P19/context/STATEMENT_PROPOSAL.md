# Statement proposals for P19

Two statements, one Lean module each, over real numbers, finite sums and finite sets only, self-contained over
Mathlib. Keep every definition inside the statement's own namespace.

## P19.ExpectedLoss

Reals p f V with 0 <= p <= 1, 0 <= f <= 1, 0 <= V; naturals T S. Definition: anyFire p T := 1 - (1 - p)^T.
Statement: (1) 0 <= anyFire p T <= 1; (2) anyFire p T <= p * T; (3) S <= T -> anyFire p S <= anyFire p T; (4) 0 <= p * f * V <= V.

Check before proposing: Bernoulli's inequality (1-p)^T >= 1 - pT gives (2); powers of 1-p in [0,1] decrease.

Sanity check to include: R = 50 years (p = 0.02), T = 30: chance of a fire = 0.455, below the union bound 0.6.
Negative control to describe: Without independence between years (1) and (3) still hold but the formula 1-(1-p)^T does not; the model assumes it.

The rationale must say what the model leaves out: a stationary fire regime; climate change makes p change over time.

## P19.FuelBreakValue

Reals p p' f f' V C with 0 <= p' <= p <= 1, 0 <= f' <= f <= 1, 0 <= V. Definition: benefit := (p * f - p' * f') * V.
Statement: (1) 0 <= benefit; (2) benefit <= p * f * V; (3) (benefit >= C) iff (p' * f' * V + C <= p * f * V).

Check before proposing: p' f' <= p f because both factors shrink and are nonnegative.

Sanity check to include: p = 0.02, f = 0.6, V = 2,000,000, treatment p' = 0.01, f' = 0.3: benefit 18,000/yr; pays if C <= 18,000.
Negative control to describe: If treatment raised p (for example escaped prescribed burns) part 1 fails; the statement needs p' <= p.

The rationale must say what the model leaves out: annualised, risk-neutral; discounting and risk aversion are extensions.

## Next rung: P19.CutSetBreak (P19-T004, rung extension)

On a finite fire-spread graph from ignition cells to an asset, prove that a set of treated cells that meets every ignition-to-asset path reduces the reach probability to 0 under a spread model where fire moves only along untreated edges, and that a minimum such cut is no larger than any path-blocking set (Menger). Link P1 topology and P6 networks. Credit the network-interdiction literature.
