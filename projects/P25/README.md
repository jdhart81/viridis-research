# P25 · Evolution and adaptation: response to selection and the adaptive lag

P25 asks whether the genes we restore can keep up. A population adapts by a fraction of the selection it faces each generation; if the environment's optimum moves faster, the population falls behind. P25 states that race in numbers and links it to P17 and P18.

Planned statements (drafted by P25-T001, sealed under the standing sealing policy, D-018):

1. **P25.BreedersEquation** (Response to selection). With heritability h2 in [0, 1] and selection differential S, the response is R = h2 S: |R| <= |S|, R has the sign of S, and over t generations with constant S the mean shifts t h2 S.

2. **P25.AdaptiveLag** (Keeping up with a moving optimum). If the optimum moves k per generation and the population mean moves at most h2 Smax per generation, the gap after t generations is at least t (k - h2 Smax); the population can keep pace only if h2 Smax >= k.

These are known results (Lush (1937), Falconer and Mackay (1996), Lynch and Lande (1993)), not new theorems; once proved they are known results, now verified by computer.

A PROVEN label here certifies the mathematics of the model only. It never certifies that a real population, landscape or program behaves this way, that any Viridis product or plan works, or any field outcome. Field inputs and ecological fit stay ASSUMED until field evidence or human review covers them. For P25 specifically: the breeder's equation is a short-term, additive approximation; constant k and h2; P17 shows h2 itself erodes in small populations, which is the extension.

## Ladder

- Rung `known`: P25-T001 proposes, P25-T002 and P25-T003 prove the two statements above.
- Rung `extension`: P25-T004 proposes `P25.AdaptiveCapacityDecay` (small populations lose the capacity to adapt), only after both proofs are in.

## Tasks

- **P25-T001** proposes the two statements, exactly as specified in `context/STATEMENT_PROPOSAL.md`.
- **P25-T002** proves `P25.BreedersEquation`.
- **P25-T003** proves `P25.AdaptiveLag`.
- **P25-T004** proposes `P25.AdaptiveCapacityDecay` (next rung).
