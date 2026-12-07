# Statement proposals for P28

Two statements, one Lean module each, over real numbers only (Real.exp is the one special function),
self-contained over Mathlib. Keep every definition inside the statement's own namespace.

## P28.RewettingBalance

Reals a m g with 0 <= a, 0 <= m, 0 < g. Definitions: net a m g := a - g * m and mstar a g := a / g.
Statement: (1) 0 <= net a m g iff m <= mstar a g; (2) g <= g' -> net a m g' <= net a m g; (3) g <= g' -> mstar a g' <= mstar a g.

Check before proposing: Divide by g > 0 in (1); (2) needs 0 <= m and (3) needs 0 <= a.

Sanity check to include: a = 20 t CO2/ha/yr avoided, m = 1/5 t CH4/ha/yr: with g = 27 the net benefit is 73/5 (14.6 t CO2e) and mstar = 20/27; with g = 80 it is 4. These are illustrative magnitudes, not field values.
Negative control to describe: With m = 1 and g = 27 the net is -7: past the break-even, rewetting in this accounting warms. Without 0 <= m, part (2) fails (m = -1).

The rationale must say what the model leaves out: a single GWP collapses a time-dependent effect into one number (see P28.SwitchoverBound); a, m and g are field or published inputs (IPCC 2013 Wetlands Supplement, IPCC AR6) with their own uncertainty.

## P28.SwitchoverBound

Reals a m R tau t with 0 < a, 0 <= m, 0 < R, 0 < tau, 0 <= t. Definitions: burden m tau t := m * tau * (1 - Real.exp (-(t / tau))) (the excess CH4 from a sustained source m with first-order decay, starting from zero) and forcing a m R tau t := a * t - R * burden m tau t.
Statement: (1) 0 <= burden m tau t and burden m tau t <= m * tau; (2) burden m tau t <= m * t; (3) R * m * tau / a <= t -> 0 <= forcing a m R tau t; (4) R * m <= a -> 0 <= forcing a m R tau t.

Check before proposing: For t >= 0, 0 < exp(-(t/tau)) <= 1 gives (1). Real.add_one_le_exp at -(t/tau) gives 1 - exp(-(t/tau)) <= t/tau, which gives (2). (3) follows from (1): a t >= R m tau >= R burden. (4) follows from (2).

Sanity check to include: a = 20, m = 1/5, R = 120, tau = 12: the switchover bound R m tau / a is 72/5 (14.4 years). With m = 0 the forcing is a t.
Negative control to describe: With a = 0 (nothing avoided) and m > 0 the forcing is negative for every t > 0: there is no switchover, so 0 < a is needed for (3).

The rationale must say what the model leaves out: avoided CO2 is treated as permanent (real CO2 is partly taken up by oceans and land); methane decays with one lifetime and no feedbacks; R and tau are published inputs (Myhre et al. 2013, Forster et al. 2021) with their own uncertainty; the statement is about the model, not any peatland.

## Next rung: P28.DelayCost (P28-T004, rung extension)

Combine P28.SwitchoverBound with the cost of waiting: a drained peatland emitting e >= 0 t CO2 a year that is rewetted d >= 0 years late adds e d tonnes of CO2, while the methane burden it avoids at any horizon H >= d is m tau (exp(-(H - d)/tau) - exp(-H/tau)), which is at most m tau (1 - exp(-d/tau)) <= m d and tends to 0 as H grows. So the forcing cost of delay is at least d (e - R m) at every horizon H >= d, and is positive at all large horizons whenever e d > 0. Link P26 (the value of waiting: here, inside this model, waiting buys no climate value at long horizons) and P11 (rewetting is a change to the water balance). Say plainly that this is accounting under stated assumptions and certifies no rewetting project.
