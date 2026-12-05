# Statement proposals for P21

Two statements, one Lean module each, over real numbers, finite sums and finite sets only, self-contained over
Mathlib. Keep every definition inside the statement's own namespace.

## P21.LogisticMSY

Reals r K with 0 < r, 0 < K. Definition: g N := r * N * (1 - N / K).
Statement: (1) 0 <= N -> N <= K -> 0 <= g N; (2) g N <= r * K / 4 for all real N; (3) g (K/2) = r * K / 4; (4) for 0 <= h: (exists N, 0 <= N /\ N <= K /\ g N = h) iff h <= r * K / 4.

Check before proposing: rK/4 - g(N) = (r/K)(N - K/2)^2 >= 0; for (4) use continuity on [0, K/2] (intermediate value) or solve the quadratic.

Sanity check to include: r = 0.04, K = 500 m3/ha: the most any harvest can take forever is 5 m3/ha/yr, at stock 250.
Negative control to describe: With h > rK/4 no stock level replaces the harvest: the stand runs down.

The rationale must say what the model leaves out: logistic growth is a model; real stands have age structure, disturbance and site limits.

## P21.DiscountedRetention

Reals a beta H with 0 <= a, 0 <= beta < 1, 0 <= H; naturals S T. Definition: pv T := sum t in range T, a * beta ^ t.
Statement: (1) pv T = a * (1 - beta ^ T) / (1 - beta); (2) S <= T -> pv S <= pv T; (3) pv T <= a / (1 - beta); (4) a / (1 - beta) >= H iff a >= (1 - beta) * H.

Check before proposing: Geometric sum; terms nonnegative; divide by 1 - beta > 0.

Sanity check to include: a = 300 per ha per year, beta = 0.97 (3% rate), H = 8000: perpetual value 10,000 > 8,000, so retention wins.
Negative control to describe: With beta = 1 (no discounting) the infinite value diverges and part 4 divides by zero.

The rationale must say what the model leaves out: a single owner's discount rate; values that do not trade (existence, culture) are outside the sum.

## Next rung: P21.FaustmannRetention (P21-T004, rung extension)

State the Faustmann condition for the optimal rotation with a growth curve V(T) and continuous discounting, and compare it with P21.DiscountedRetention to give the service flow a at which permanent old-growth retention beats any rotation. Credit Faustmann (1849) and Hartman (1976) on amenity values; it is known economics, verified by computer if proved. Link P22 for the growth curve.
