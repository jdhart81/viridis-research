# P18 · Climate shift: velocity, keeping pace and the summit trap

P18 gives corridor design a direction. As climate warms, the place with a given climate moves; species keep their climate only if they can follow it. P18 states the arithmetic for how fast that place moves and when a population falls behind or runs out of mountain.

Planned statements (drafted by P18-T001, sealed under the standing sealing policy, D-018):

1. **P18.ClimateVelocity** (Climate velocity and keeping pace). With warming rate g_t (deg/yr) and spatial gradient g_s > 0 (deg/km), the climate moves at v = g_t/g_s km/yr. Over T years a population dispersing r km/yr keeps pace iff r >= v, and otherwise lags by (v - r) T km.

2. **P18.SummitTrap** (Upslope shift and the summit trap). With lapse rate L > 0 (deg/m) and warming D >= 0, the climate envelope shifts upslope by D/L metres; a population at height h_0 below a summit at h_s is trapped (its climate leaves the mountain) exactly when h_0 + D/L > h_s.

These are known results (Loarie et al. (2009) on climate velocity, Colwell et al. (2008), Hannah et al. (2014)), not new theorems; once proved they are known results, now verified by computer.

A PROVEN label here certifies the mathematics of the model only. It never certifies that a real population, landscape or program behaves this way, that any Viridis product or plan works, or any field outcome. Field inputs and ecological fit stay ASSUMED until field evidence or human review covers them. For P18 specifically: gradients are local averages; real climate fields are patchy; a constant lapse rate; aspect, cold-air pooling and microrefugia are left out.

## Ladder

- Rung `known`: P18-T001 proposes, P18-T002 and P18-T003 prove the two statements above.
- Rung `extension`: P18-T004 proposes `P18.TrackingCorridor` (a corridor that lets a population keep pace), only after both proofs are in.

## Tasks

- **P18-T001** proposes the two statements, exactly as specified in `context/STATEMENT_PROPOSAL.md`.
- **P18-T002** proves `P18.ClimateVelocity`.
- **P18-T003** proves `P18.SummitTrap`.
- **P18-T004** proposes `P18.TrackingCorridor` (next rung).
