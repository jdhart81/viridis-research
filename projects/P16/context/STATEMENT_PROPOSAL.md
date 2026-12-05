# Statement proposals for P16

Two statements, one Lean module each, over real numbers, finite sums and finite sets only, self-contained over
Mathlib. Keep every definition inside the statement's own namespace.

## P16.DetectionMiss

Reals d a with 0 < d <= 1 and 0 < a < 1; naturals k j. Definition: miss d k := (1 - d) ^ k.
Statement: (1) 0 <= miss d k <= 1; (2) j <= k -> miss d k <= miss d j; (3) if d < 1 and Real.log a / Real.log (1 - d) <= k then miss d k <= a.

Check before proposing: 0 <= 1-d < 1, powers decrease; for (3) take logs, log(1-d) < 0 flips the inequality.

Sanity check to include: d = 0.3, a = 0.05: k >= log 0.05 / log 0.7 = 8.4, so 9 visits.
Negative control to describe: With d = 0 (undetectable) no number of visits helps; the plan needs d > 0.

The rationale must say what the model leaves out: visits are assumed independent with a constant d; real detection varies with season and observer.

## P16.OccupancyPosterior

Reals psi d with 0 < psi < 1 and 0 < d <= 1; naturals k j. Definition: post psi d k := psi * (1-d)^k / (psi * (1-d)^k + (1 - psi)).
Statement: (1) 0 <= post psi d k <= psi; (2) j <= k -> post psi d k <= post psi d j.

Check before proposing: x/(x + c) with c = 1-psi > 0 is increasing in x and equals psi at x = psi; x = psi(1-d)^k <= psi and decreases in k.

Sanity check to include: psi = 0.5, d = 0.3, k = 5: posterior = 0.144.
Negative control to describe: With d = 0 the posterior stays at psi: surveys that cannot detect teach nothing.

The rationale must say what the model leaves out: the model ignores false positives and imperfect occupancy closure between visits.

## Next rung: P16.VerificationEffort (P16-T004, rung extension)

Combine P16.DetectionMiss with a credit's stated false-absence tolerance to give the minimum visits per site and the total effort for N sites, and state when added visits stop paying (marginal miss reduction d(1-d)^k). Search the occupancy-modelling literature (MacKenzie et al.) and credit what is known.
