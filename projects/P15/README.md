# P15 · Energy flow: trophic efficiency and the ceiling on food-chain length

P15 applies the power term of the Viridis framework to ecosystems. Every link in a food chain loses energy, so the energy available at the top is capped by the product of the transfer efficiencies. Restoration targets for top predators have to respect that ceiling.

Planned statements (drafted by P15-T001, sealed under the standing sealing policy, D-018):

1. **P15.TrophicCap** (Energy cap along a food chain). If level k+1 receives at most a fraction e_k (0 <= e_k <= 1) of the energy at level k, the energy at level m is at most E_0 times the product e_0..e_{m-1}; if every e_k <= ebar it is at most E_0 * ebar^m, and it never increases up the chain.

2. **P15.ChainLength** (How long a food chain the base can carry). If every link passes at most ebar (0 < ebar < 1) and the top level needs at least Emin > 0 to persist, a chain of length m is supportable only if E_0 * ebar^m >= Emin, which forces m <= log(E_0/Emin) / log(1/ebar).

These are known results (Lindeman (1942), Pimm and Lawton (1977) on chain length, Landauer (1961)), not new theorems; once proved they are known results, now verified by computer.

A PROVEN label here certifies the mathematics of the model only. It never certifies that a real population, landscape or program behaves this way, that any Viridis product or plan works, or any field outcome. Field inputs and ecological fit stay ASSUMED until field evidence or human review covers them. For P15 specifically: e_k are inputs; real webs have omnivory and imports that this chain model leaves out; Emin is a modelled persistence need, not a measured one.

## Ladder

- Rung `known`: P15-T001 proposes, P15-T002 and P15-T003 prove the two statements above.
- Rung `extension`: P15-T004 proposes `P15.PowerToBits` (from energy at a trophic level to an information-processing budget), only after both proofs are in.

## Tasks

- **P15-T001** proposes the two statements, exactly as specified in `context/STATEMENT_PROPOSAL.md`.
- **P15-T002** proves `P15.TrophicCap`.
- **P15-T003** proves `P15.ChainLength`.
- **P15-T004** proposes `P15.PowerToBits` (next rung).
