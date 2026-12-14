# Statement proposals for P30

Two statements, one Lean module each, over real numbers only (Real.exp and Real.log are the only
special functions), self-contained over Mathlib. Keep every definition inside the statement's own
namespace.

## P30.RegenerationReach

Reals rho0 L rs d d' with 0 < rho0, 0 < L, 0 < rs. Definitions: dens rho0 L d := rho0 * Real.exp (-(d / L))
(seed or seedling density at distance d from the edge of a node) and reach rho0 L rs := L * Real.log (rho0 / rs).
Statement: (1) 0 < dens rho0 L d, and d <= d' -> dens rho0 L d' <= dens rho0 L d;
(2) rs <= dens rho0 L d iff d <= reach rho0 L rs;
(3) rho0 < rs -> reach rho0 L rs < 0;
(4) rs <= rho0 -> L <= L' -> reach rho0 L rs <= reach rho0 L' rs, and rho0 <= rho0' -> reach rho0 L rs <= reach rho0' L rs.

Check before proposing: (2) holds for every real d: divide by rho0 > 0, take Real.log of both
sides (Real.log_le_iff_le_exp or Real.le_log_iff_exp_le with rs/rho0 > 0), then multiply by L > 0.
(3) is Real.log_neg on 0 < rho0/rs < 1. The first half of (4) needs 0 <= log(rho0/rs), which is
where rs <= rho0 is used; the second half needs only L > 0 and Real.log_le_log.

Sanity check to include: rho0 = 100, L = 50 and rs = 100 * Real.exp (-2) give reach = 100 (use
Real.log_exp after simplifying rho0/rs = Real.exp 2), and dens at d = 100 equals rs. With rs = rho0
the reach is 0. These are illustrative magnitudes (seedlings per unit area, metres), not field
values.
Negative control to describe: with rs = 2 * rho0 the reach is L * log(1/2) < 0, so no ground,
not even the edge, meets the target. Without 0 < L the profile is not a decreasing one (L < 0
makes density grow with distance) and (1) fails.

The rationale must say what the model leaves out: the exponential profile is one fitted kernel
among several (Clark et al. 1999; Nathan and Muller-Landau 2000), and fat-tailed kernels reach
further; the profile is in distance from a straight edge; seed rain is not recruitment; rho0, L
and rs are field inputs with their own uncertainty.

## P30.TwoNodeGap

Reals rho0 L rs s x with 0 < rho0, 0 < L, 0 < rs, 0 <= s. Definitions: dens as in
P30.RegenerationReach, restated in this namespace; pair rho0 L s x := dens rho0 L x + dens rho0 L (s - x)
(the seed rain at x from two nodes whose edges face each other s apart);
mid rho0 L s := 2 * rho0 * Real.exp (-(s / (2 * L))); spacing rho0 L rs := 2 * L * Real.log (2 * rho0 / rs).
Statement: (1) for 0 <= x <= s, mid rho0 L s <= pair rho0 L s x, and pair rho0 L s (s / 2) = mid rho0 L s;
(2) rs <= mid rho0 L s iff s <= spacing rho0 L rs;
(3) s <= spacing rho0 L rs -> for every x with 0 <= x <= s, rs <= pair rho0 L s x;
(4) spacing rho0 L rs = 2 * (L * Real.log (rho0 / rs)) + 2 * L * Real.log 2.

Check before proposing: (1) is the two-term arithmetic-geometric mean inequality for exponentials,
exp a + exp b >= 2 exp((a + b)/2), from (exp(a/2) - exp(b/2))^2 >= 0, with a + b = -(s/L); the
bound in fact holds for every real x. (2) is P30.RegenerationReach part (2) with 2 rho0 for rho0
and 2L for L. (3) follows from (1) and (2). (4) is Real.log_mul on 2 and rho0/rs, both positive.

Sanity check to include: rho0 = 100, L = 50, rs = 100 * Real.exp (-2): the single-node reach is
100, and the spacing is 200 + 100 * Real.log 2 (about 269 m), more than twice the reach. With
s = 0 the pair at x = 0 is 2 * rho0.
Negative control to describe: with rs > 2 * rho0 the spacing is negative, so even two touching
nodes (s = 0) leave the target unmet. Dropping the restriction 0 <= x <= s does not break (1),
which the rationale should note; the restriction is there because only the gap between the
nodes is the question.

The rationale must say what the model leaves out: the two nodes' seed rain is added, as if the
sources were independent and recruitment had no density dependence; the profile is the same
exponential as P30.RegenerationReach with the same limits; nothing here certifies a node layout,
a site or a restoration plan. Cite P6 for the corridor graph the nodes sit in and P18 for the
dispersal rate that keeping pace with climate needs.
