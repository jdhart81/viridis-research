# Statement proposals for P22

Two statements, one Lean module each, over real numbers, finite sums and finite sets only, self-contained over
Mathlib. Keep every definition inside the statement's own namespace.

## P22.CarbonAccumulation

Reals Cmax k with 0 < Cmax, 0 < k. Definition: C t := Cmax * (1 - Real.exp (-(k * t))).
Statement: (1) C 0 = 0; (2) StrictMono C; (3) 0 <= t -> C t < Cmax; (4) C (Real.log 2 / k) = Cmax / 2.

Check before proposing: exp(-kt) is strictly decreasing and positive; exp(-log 2) = 1/2.

Sanity check to include: Cmax = 400 tC/ha, k = 0.02/yr: half-way at 34.7 years, 86% at 100 years.
Negative control to describe: With k <= 0 the curve never saturates (or falls): the model needs k > 0.

The rationale must say what the model leaves out: a smooth saturating curve; real stands show self-thinning dips and site-specific shapes.

## P22.LongerIntervalsHoldMore

C : Nat -> R with Monotone C; naturals R R' with 1 <= R <= R'. Definition: mean R := (sum a in range R, C a) / R.
Statement: (1) mean R <= C (R - 1); (2) R <= R' -> mean R <= mean R'.

Check before proposing: Adding a term at least as large as every earlier term cannot lower an average.

Sanity check to include: C = (0, 50, 90, 120), R = 2: mean 25; R = 4: mean 65.
Negative control to describe: If carbon fell with age (a senescent decline) part 2 can fail; the statement needs Monotone C.

The rationale must say what the model leaves out: an even age distribution; random disturbance gives a different (geometric) one, which is the extension.

## Next rung: P22.RandomDisturbanceStock (P22-T004, rung extension)

With independent annual stand-replacing probability p, the stationary age distribution is geometric, p(1-p)^a; prove the expected landscape stock is sum p(1-p)^a C(a), that it never increases as p rises when C is monotone, and link P19.ExpectedLoss. Credit Van Wagner (1978) on fire-age distributions.
