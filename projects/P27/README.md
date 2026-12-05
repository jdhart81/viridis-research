# P27 · Compute and regeneration: the ledger linking computation to regenerative investment

P27 is the bridge Justin named: computation should be matched by regenerative investment. It does not prove the Intelligence Bound, which stays a conjecture. It proves the accounting around it: given an energy floor per bit, how many bits an energy budget allows, and how much regenerative investment offsets that energy's carbon.

Planned statements (drafted by P27-T001, sealed under the standing sealing policy, D-018):

1. **P27.BitBudget** (Bits allowed by an energy budget). If erasing each bit costs at least eps > 0 (for example the Landauer floor k_B T ln 2, taken as an input), then erasing n bits with energy E requires n eps <= E, so n <= E/eps; at power P for time tau, n <= P tau / eps, and the bound doubles when the energy doubles.

2. **P27.NetRegenerative** (Regenerative investment that offsets compute). A compute budget using energy E with carbon intensity c >= 0 is net-regenerative under investment I with removal rate rho > 0 per unit invested exactly when rho I >= c E; the minimum investment is I* = c E / rho, which rises with E and c and falls with rho.

These are known results (Landauer (1961), Bennett (1982), Koomey et al. on computing energy, Hart (2025) for the conjecture this accounting surrounds), not new theorems; once proved they are known results, now verified by computer.

A PROVEN label here certifies the mathematics of the model only. It never certifies that a real population, landscape or program behaves this way, that any Viridis product or plan works, or any field outcome. Field inputs and ecological fit stay ASSUMED until field evidence or human review covers them. For P27 specifically: the floor is an input to the model; P27 proves the arithmetic, not the physics or the Intelligence Bound; removal rates are measured inputs with their own uncertainty (P16, P26 additionality).

## Ladder

- Rung `known`: P27-T001 proposes, P27-T002 and P27-T003 prove the two statements above.
- Rung `extension`: P27-T004 proposes `P27.RegenerationPerBit` (regenerative investment per bit of computation), only after both proofs are in.

## Tasks

- **P27-T001** proposes the two statements, exactly as specified in `context/STATEMENT_PROPOSAL.md`.
- **P27-T002** proves `P27.BitBudget`.
- **P27-T003** proves `P27.NetRegenerative`.
- **P27-T004** proposes `P27.RegenerationPerBit` (next rung).
