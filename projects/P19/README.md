# P19 · Disturbance risk: expected fire loss and when a fuel break pays

P19 turns disturbance into decisions. Fire planning trades a sure cost now (a fuel break, a treatment) against an uncertain loss later. P19 states the expected-loss arithmetic that a land trust or an insurer would use, next to the topology results of P1 and P4.

Planned statements (drafted by P19-T001, sealed under the standing sealing policy, D-018):

1. **P19.ExpectedLoss** (Fire chance and expected loss over a horizon). With annual fire probability p in [0,1] (p = 1/R for return interval R), independent years, asset value V >= 0 and loss fraction f in [0,1]: the chance of at least one fire in T years is 1 - (1-p)^T, which is at most p*T and increases with T; the expected annual loss is p f V.

2. **P19.FuelBreakValue** (When a fuel treatment pays). A treatment that lowers annual fire probability to p' <= p and loss fraction to f' <= f has annual benefit (p f - p' f') V >= 0; it pays for an annual cost C exactly when (p f - p' f') V >= C.

These are known results (Van Wagner (1978), Finney (2005) on fire risk, Menger (1927), network interdiction), not new theorems; once proved they are known results, now verified by computer.

A PROVEN label here certifies the mathematics of the model only. It never certifies that a real population, landscape or program behaves this way, that any Viridis product or plan works, or any field outcome. Field inputs and ecological fit stay ASSUMED until field evidence or human review covers them. For P19 specifically: a stationary fire regime; climate change makes p change over time; annualised, risk-neutral; discounting and risk aversion are extensions.

## Ladder

- Rung `known`: P19-T001 proposes, P19-T002 and P19-T003 prove the two statements above.
- Rung `extension`: P19-T004 proposes `P19.CutSetBreak` (fuel breaks as graph cuts), only after both proofs are in.

## Tasks

- **P19-T001** proposes the two statements, exactly as specified in `context/STATEMENT_PROPOSAL.md`.
- **P19-T002** proves `P19.ExpectedLoss`.
- **P19-T003** proves `P19.FuelBreakValue`.
- **P19-T004** proposes `P19.CutSetBreak` (next rung).
