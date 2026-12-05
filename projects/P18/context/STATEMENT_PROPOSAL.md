# Statement proposals for P18

Two statements, one Lean module each, over real numbers, finite sums and finite sets only, self-contained over
Mathlib. Keep every definition inside the statement's own namespace.

## P18.ClimateVelocity

Reals gt gs r T with 0 < gs, 0 <= r, 0 <= T. Definition: vel := gt / gs; lag := max 0 ((vel - r) * T).
Statement: (1) vel * gs = gt; (2) (r * T >= vel * T for all T >= 0) iff r >= vel; (3) r >= vel -> lag = 0; (4) r < vel -> T > 0 -> lag = (vel - r) * T.

Check before proposing: Divide by gs > 0; compare linear functions of T.

Sanity check to include: gt = 0.03 deg/yr, gs = 0.005 deg/km: v = 6 km/yr; r = 0.5 km/yr lags 550 km in a century.
Negative control to describe: With gs = 0 (flat climate field) velocity is undefined; the statement needs gs > 0.

The rationale must say what the model leaves out: gradients are local averages; real climate fields are patchy.

## P18.SummitTrap

Reals L D h0 hs with 0 < L, 0 <= D, h0 <= hs. Definition: shift := D / L; trapped := h0 + shift > hs.
Statement: (1) shift * L = D; (2) trapped iff D > L * (hs - h0); (3) shift is monotone in D.

Check before proposing: Multiply through by L > 0.

Sanity check to include: L = 0.0065 deg/m, D = 2 deg: shift 308 m; a stand 250 m below the summit is trapped.
Negative control to describe: With L <= 0 (inversion) the upslope logic reverses; the statement needs L > 0.

The rationale must say what the model leaves out: a constant lapse rate; aspect, cold-air pooling and microrefugia are left out.

## Next rung: P18.TrackingCorridor (P18-T004, rung extension)

Combine P18.ClimateVelocity with P6's network statements: a path of habitat patches whose gaps are each within per-generation dispersal lets a population advance at most one gap per generation, so it keeps pace only if gap/generation time >= v. State it on finite paths. Link P17.HeterozygosityDecay for the diversity cost of a slow front. Search the range-shift and climate-corridor literature and credit it.
