# Next rung for P3 (rung extension)

One statement, one Lean module, over real numbers and finite sums only, self-contained over Mathlib.
Keep every definition inside the statement's own namespace. It builds on the sealed statement
P3.LoopMassBalance (virgin input V = D(1 - r)) and its proof (runs/2026-11-15_P3,
doi:10.5281/zenodo.24281827); cite that run.

## P3.ServiceMultiplier

Reals r with 0 <= r < 1; natural n. Definition: service r n := sum over t in Finset.range n of r ^ t
(the units of service one unit of virgin material delivers when a fraction r is recovered after each
use and the material is used at most n times).

Statement: a conjunction of four parts.

1. Closed form. (1 - r) * service r n = 1 - r ^ n.
2. Ceiling. service r n <= 1 / (1 - r), and service r n < 1 / (1 - r) when 0 < r.
3. Monotone. For r <= r' < 1: service r n <= service r' n; and service r n <= service r (n + 1).
4. Agreement with the loop. For D > 0: D / (D * (1 - r)) = 1 / (1 - r), so the ceiling in part 2 is
   exactly the demand served per unit of virgin input in P3.LoopMassBalance.

Check before proposing: part 1 is the telescoping geometric sum (Mathlib's geom_sum_mul or
mul_neg_geom_sum style lemmas); part 2 follows from 1 with 0 <= r ^ n and 0 < 1 - r; part 3 adds
non-negative terms r'^t - r^t >= 0.

Sanity checks to include: r = 1/2, n = 3: service = 7/4, (1 - r) * service = 7/8 = 1 - 1/8, and the
ceiling is 2. r = 0: service r n = 1 for n >= 1 (single use).
Negative control to describe: with r = 1 the service is n, which grows without bound, and part 2 has
no finite ceiling (1 / (1 - r) is a division by zero): the strict inequality r < 1 is needed.

Link P15 (energy flow: a trophic chain with transfer efficiency is the same geometric sum) and P26
(conservation economics: what a recovered unit is worth). Credit the Material Circularity Indicator
(Ellen MacArthur Foundation and Granta Design, 2015) and Stahel (2016, Nature) for the idea that
circular use multiplies the service of virgin material. The rationale must say that recovery is
assumed to be a constant fraction with no quality loss beyond the cap of n uses, that r is a field
input, and that the statement certifies no recovery rate, material or product.
