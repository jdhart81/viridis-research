# P14 · Ecological information: biodiversity measured as information

P14 is the bridge from the information side of the Viridis framework to the numbers a land manager reports. Diversity indices are information measures: the order-2 Hill number (inverse Simpson) is the exponential of the order-2 Renyi entropy. P14 pins down the two properties every honest biodiversity score must have.

Planned statements (drafted by P14-T001, sealed under the standing sealing policy, D-018):

1. **P14.SimpsonBounds** (Simpson concentration bounds). For relative abundances p_1..p_n (n >= 1, p_i >= 0, sum 1), the concentration S = sum p_i^2 satisfies 1/n <= S <= 1, so the diversity D = 1/S lies in [1, n]; the even community p_i = 1/n gives D = n exactly.

2. **P14.Replication** (Replication principle for pooled communities). Pool two communities with no species in common, each given weight 1/2. If both have Simpson concentration s, the pooled community has concentration s/2, so its diversity is exactly twice that of either.

These are known results (Hill (1973), Simpson (1949), Renyi (1961), Jost (2006, 2007) on the replication principle), not new theorems; once proved they are known results, now verified by computer.

A PROVEN label here certifies the mathematics of the model only. It never certifies that a real population, landscape or program behaves this way, that any Viridis product or plan works, or any field outcome. Field inputs and ecological fit stay ASSUMED until field evidence or human review covers them. For P14 specifically: the index summarises abundance only, not species identity, function or rarity; species are counted as distinct labels; shared or cryptic species break the premise.

## Ladder

- Rung `known`: P14-T001 proposes, P14-T002 and P14-T003 prove the two statements above.
- Rung `extension`: P14-T004 proposes `P14.InformationBudget` (diversity as an information budget), only after both proofs are in.

## Tasks

- **P14-T001** proposes the two statements, exactly as specified in `context/STATEMENT_PROPOSAL.md`.
- **P14-T002** proves `P14.SimpsonBounds`.
- **P14-T003** proves `P14.Replication`.
- **P14-T004** proposes `P14.InformationBudget` (next rung).
