# P20 · Site design: which parcels first under a budget

P20 turns the corridor and habitat kernels into a decision a buyer pays for: with a limited budget, which parcels first. Coverage of species (or habitat types) by parcels has diminishing returns, which is what makes a simple greedy ranking provably good.

Planned statements (drafted by P20-T001, sealed under the standing sealing policy, D-018):

1. **P20.CoverageSubmodular** (Diminishing returns of coverage). When each parcel covers a set of species, the number covered by a set of parcels has diminishing returns: adding a parcel to a smaller selection gains at least as much as adding it to a larger one, and coverage never decreases.

2. **P20.BestSingleParcel** (The best parcel covers a fair share). If k parcels together cover U species, the best one of them alone covers at least U/k (pigeonhole). This is the first step of the greedy guarantee.

These are known results (Nemhauser, Wolsey and Fisher (1978), Margules and Pressey (2000), Moilanen et al. (2009)), not new theorems; once proved they are known results, now verified by computer.

A PROVEN label here certifies the mathematics of the model only. It never certifies that a real population, landscape or program behaves this way, that any Viridis product or plan works, or any field outcome. Field inputs and ecological fit stay ASSUMED until field evidence or human review covers them. For P20 specifically: species lists per parcel are inputs; occupancy errors (P16) carry through; equal cost per parcel; budgets with unequal costs are the extension.

## Ladder

- Rung `known`: P20-T001 proposes, P20-T002 and P20-T003 prove the two statements above.
- Rung `extension`: P20-T004 proposes `P20.GreedyGuarantee` (greedy selection is near-optimal), only after both proofs are in.

## Tasks

- **P20-T001** proposes the two statements, exactly as specified in `context/STATEMENT_PROPOSAL.md`.
- **P20-T002** proves `P20.CoverageSubmodular`.
- **P20-T003** proves `P20.BestSingleParcel`.
- **P20-T004** proposes `P20.GreedyGuarantee` (next rung).
