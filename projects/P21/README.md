# P21 · Population dynamics and harvest: sustainable yield and the value of standing old growth

P21 puts numbers on the oldest argument in forestry: cut now or keep standing. Logistic growth caps what any harvest can take forever, and discounting decides when a standing forest's yearly services are worth more than a one-time harvest.

Planned statements (drafted by P21-T001, sealed under the standing sealing policy, D-018):

1. **P21.LogisticMSY** (The ceiling on sustainable yield). With logistic growth g(N) = r N (1 - N/K), r > 0, K > 0: for 0 <= N <= K growth is between 0 and rK/4, it peaks at N = K/2, and a constant harvest h >= 0 has an equilibrium in [0, K] exactly when h <= rK/4.

2. **P21.DiscountedRetention** (Keep standing or harvest now). A standing forest that yields services a >= 0 each year, discounted by beta in [0, 1), is worth a (1 - beta^T)/(1 - beta) over T years, which rises with T toward a/(1 - beta); keeping it beats a one-time harvest H over the infinite horizon exactly when a >= (1 - beta) H.

These are known results (Verhulst (1838), Schaefer (1954), Faustmann (1849), Hartman (1976)), not new theorems; once proved they are known results, now verified by computer.

A PROVEN label here certifies the mathematics of the model only. It never certifies that a real population, landscape or program behaves this way, that any Viridis product or plan works, or any field outcome. Field inputs and ecological fit stay ASSUMED until field evidence or human review covers them. For P21 specifically: logistic growth is a model; real stands have age structure, disturbance and site limits; a single owner's discount rate; values that do not trade (existence, culture) are outside the sum.

## Ladder

- Rung `known`: P21-T001 proposes, P21-T002 and P21-T003 prove the two statements above.
- Rung `extension`: P21-T004 proposes `P21.FaustmannRetention` (the faustmann rotation against permanent retention), only after both proofs are in.

## Tasks

- **P21-T001** proposes the two statements, exactly as specified in `context/STATEMENT_PROPOSAL.md`.
- **P21-T002** proves `P21.LogisticMSY`.
- **P21-T003** proves `P21.DiscountedRetention`.
- **P21-T004** proposes `P21.FaustmannRetention` (next rung).
