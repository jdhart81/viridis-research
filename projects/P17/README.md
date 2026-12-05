# P17 · Old-growth genetics: diversity loss, effective size and seed-mix design

P17 is the genetic core of the Viridis mission: rewilding old-growth genetics one node at a time. A seed program has to answer how fast diversity is lost in small stands, why a single bottleneck year matters more than many good years, and how to mix sources. P17 states the population-genetics arithmetic behind those answers.

Planned statements (drafted by P17-T001, sealed under the standing sealing policy, D-018):

1. **P17.HeterozygosityDecay** (Diversity loss in a small population). Under drift with effective size N_t >= 1 in generation t, heterozygosity follows H_{t+1} = (1 - 1/(2 N_t)) H_t. Then H_t = H_0 * prod (1 - 1/(2 N_i)), it never increases, and with constant N it equals H_0 (1 - 1/(2N))^t.

2. **P17.HarmonicNe** (One bottleneck caps effective size). Over t generations the effective size is the harmonic mean Ne = t / sum (1/N_i). It lies between the smallest and the arithmetic mean of the N_i, and one bottleneck caps it: Ne <= t * min N_i.

These are known results (Wright (1931), Crow and Kimura (1970), Frankham et al. (2014), Broadhurst et al. (2008) on seed sourcing), not new theorems; once proved they are known results, now verified by computer.

A PROVEN label here certifies the mathematics of the model only. It never certifies that a real population, landscape or program behaves this way, that any Viridis product or plan works, or any field outcome. Field inputs and ecological fit stay ASSUMED until field evidence or human review covers them. For P17 specifically: Wright-Fisher drift only: no mutation, migration or selection; N is the effective, not census, size; census and effective size differ; N_i here are effective sizes per generation.

## Ladder

- Rung `known`: P17-T001 proposes, P17-T002 and P17-T003 prove the two statements above.
- Rung `extension`: P17-T004 proposes `P17.SeedMix` (mixing seed sources protects diversity), only after both proofs are in.

## Tasks

- **P17-T001** proposes the two statements, exactly as specified in `context/STATEMENT_PROPOSAL.md`.
- **P17-T002** proves `P17.HeterozygosityDecay`.
- **P17-T003** proves `P17.HarmonicNe`.
- **P17-T004** proposes `P17.SeedMix` (next rung).
