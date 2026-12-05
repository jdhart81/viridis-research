# P24 · Spread on landscapes: outbreak thresholds for pests, pathogens and invasives

P24 covers what spreads across a landscape: forest pests, pathogens and invasive plants. One number, the reproduction number R0, separates an outbreak that dies out from one that grows. P24 states the threshold and the control effort it implies.

Planned statements (drafted by P24-T001, sealed under the standing sealing policy, D-018):

1. **P24.OutbreakThreshold** (Die-out below one, growth above). With generations I_{g+1} = R0 I_g and I_0 > 0: I_g = I_0 R0^g; if 0 <= R0 < 1 the total over any number of generations is at most I_0 / (1 - R0); if R0 > 1 then I_g >= I_0 (1 + g (R0 - 1)), so it grows without bound.

2. **P24.ControlThreshold** (How much control tips spread below threshold). Treating, removing or protecting a fraction c in [0,1] of hosts reduces the reproduction number to (1 - c) R0; for R0 > 1 spread is held below threshold exactly when c > 1 - 1/R0.

These are known results (Kermack and McKendrick (1927), Anderson and May (1991), Grassberger (1983) on percolation), not new theorems; once proved they are known results, now verified by computer.

A PROVEN label here certifies the mathematics of the model only. It never certifies that a real population, landscape or program behaves this way, that any Viridis product or plan works, or any field outcome. Field inputs and ecological fit stay ASSUMED until field evidence or human review covers them. For P24 specifically: a mean-field branching model; landscape structure is the extension; homogeneous mixing; real spread follows the landscape, which P1 and P6 describe.

## Ladder

- Rung `known`: P24-T001 proposes, P24-T002 and P24-T003 prove the two statements above.
- Rung `extension`: P24-T004 proposes `P24.PercolationSpread` (spread on a habitat network), only after both proofs are in.

## Tasks

- **P24-T001** proposes the two statements, exactly as specified in `context/STATEMENT_PROPOSAL.md`.
- **P24-T002** proves `P24.OutbreakThreshold`.
- **P24-T003** proves `P24.ControlThreshold`.
- **P24-T004** proposes `P24.PercolationSpread` (next rung).
