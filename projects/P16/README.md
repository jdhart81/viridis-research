# P16 · Monitoring and detection: how many surveys before absence is believable

P16 is the verification layer. A credit or a restoration claim that rests on 'species not found' is only as good as the survey effort behind it. P16 states the arithmetic that sets how many visits a monitoring plan needs.

Planned statements (drafted by P16-T001, sealed under the standing sealing policy, D-018):

1. **P16.DetectionMiss** (Chance of missing a present species). With per-visit detection probability d in (0, 1] and k independent visits, the chance of missing a present species is (1-d)^k; it never increases with k; and for 0 < d < 1 and 0 < a < 1, k >= log(a)/log(1-d) visits make it at most a.

2. **P16.OccupancyPosterior** (Occupancy belief after non-detections). With prior occupancy psi in (0,1) and k non-detections, the posterior is psi(1-d)^k / (psi(1-d)^k + 1 - psi); it lies in [0, psi] and never increases with k.

These are known results (MacKenzie et al. (2002, 2006) occupancy models, Kery and Royle (2016)), not new theorems; once proved they are known results, now verified by computer.

A PROVEN label here certifies the mathematics of the model only. It never certifies that a real population, landscape or program behaves this way, that any Viridis product or plan works, or any field outcome. Field inputs and ecological fit stay ASSUMED until field evidence or human review covers them. For P16 specifically: visits are assumed independent with a constant d; real detection varies with season and observer; the model ignores false positives and imperfect occupancy closure between visits.

## Ladder

- Rung `known`: P16-T001 proposes, P16-T002 and P16-T003 prove the two statements above.
- Rung `extension`: P16-T004 proposes `P16.VerificationEffort` (survey effort for a stated verification standard), only after both proofs are in.

## Tasks

- **P16-T001** proposes the two statements, exactly as specified in `context/STATEMENT_PROPOSAL.md`.
- **P16-T002** proves `P16.DetectionMiss`.
- **P16-T003** proves `P16.OccupancyPosterior`.
- **P16-T004** proposes `P16.VerificationEffort` (next rung).
