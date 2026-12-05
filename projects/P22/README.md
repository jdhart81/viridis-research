# P22 · Forest succession: carbon accumulation and the cost of resetting the clock

P22 describes the road to old growth. Carbon builds up with stand age and saturates; every stand-replacing disturbance resets the clock. P22 states what that means for a single stand and for a landscape of stands of different ages.

Planned statements (drafted by P22-T001, sealed under the standing sealing policy, D-018):

1. **P22.CarbonAccumulation** (Saturating carbon with stand age). With C(t) = Cmax (1 - exp(-k t)), Cmax > 0, k > 0: C(0) = 0, C is strictly increasing, C(t) < Cmax for all t >= 0, and C reaches half of Cmax at t = log 2 / k.

2. **P22.LongerIntervalsHoldMore** (Longer disturbance intervals hold more carbon). In a landscape where stand ages 0..R-1 occupy equal area (a regular disturbance interval R), mean carbon is the average of C over those ages; if carbon never decreases with age, a longer interval R' >= R never holds less carbon on average.

These are known results (Odum (1969), Pregitzer and Euskirchen (2004), Luyssaert et al. (2008) on old-growth carbon), not new theorems; once proved they are known results, now verified by computer.

A PROVEN label here certifies the mathematics of the model only. It never certifies that a real population, landscape or program behaves this way, that any Viridis product or plan works, or any field outcome. Field inputs and ecological fit stay ASSUMED until field evidence or human review covers them. For P22 specifically: a smooth saturating curve; real stands show self-thinning dips and site-specific shapes; an even age distribution; random disturbance gives a different (geometric) one, which is the extension.

## Ladder

- Rung `known`: P22-T001 proposes, P22-T002 and P22-T003 prove the two statements above.
- Rung `extension`: P22-T004 proposes `P22.RandomDisturbanceStock` (expected landscape carbon under random disturbance), only after both proofs are in.

## Tasks

- **P22-T001** proposes the two statements, exactly as specified in `context/STATEMENT_PROPOSAL.md`.
- **P22-T002** proves `P22.CarbonAccumulation`.
- **P22-T003** proves `P22.LongerIntervalsHoldMore`.
- **P22-T004** proposes `P22.RandomDisturbanceStock` (next rung).
