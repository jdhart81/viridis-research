# P26 · Conservation economics: additionality and the value of waiting

P26 makes the healing pay without fooling anyone. Credits must count only what would not have happened anyway, and irreversible losses deserve a premium for keeping options open. P26 states both precisely.

Planned statements (drafted by P26-T001, sealed under the standing sealing policy, D-018):

1. **P26.Additionality** (Credit only the difference a project makes). With project outcome x and true baseline b, the credit is max(0, x - b); a claimed baseline b' below the true one never lowers the credit, and when x >= b it over-credits by exactly b - b'.

2. **P26.ValueOfWaiting** (Keeping options open has nonnegative value). Before an irreversible choice between two uses with outcomes x_i and y_i in states i with probabilities q_i, deciding after learning the state is worth at least as much as deciding now: sum q_i max(x_i, y_i) >= max(sum q_i x_i, sum q_i y_i).

These are known results (Arrow and Fisher (1974), Henry (1974), Verra and ICVCM guidance on additionality), not new theorems; once proved they are known results, now verified by computer.

A PROVEN label here certifies the mathematics of the model only. It never certifies that a real population, landscape or program behaves this way, that any Viridis product or plan works, or any field outcome. Field inputs and ecological fit stay ASSUMED until field evidence or human review covers them. For P26 specifically: the true baseline is unobserved; this statement says what a baseline error costs, not how to estimate it; it ignores the cost of waiting; the extension adds discounting and irreversibility.

## Ladder

- Rung `known`: P26-T001 proposes, P26-T002 and P26-T003 prove the two statements above.
- Rung `extension`: P26-T004 proposes `P26.QuasiOptionValue` (irreversibility premium for old growth), only after both proofs are in.

## Tasks

- **P26-T001** proposes the two statements, exactly as specified in `context/STATEMENT_PROPOSAL.md`.
- **P26-T002** proves `P26.Additionality`.
- **P26-T003** proves `P26.ValueOfWaiting`.
- **P26-T004** proposes `P26.QuasiOptionValue` (next rung).
