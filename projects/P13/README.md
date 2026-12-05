# P13 · Commons and fair shares: the formal core of community conservation

P13 builds the formal core behind the social side of the Viridis mission: why people sharing land or a
carbon co-op under-invest when each acts alone, and how to split what a co-op earns so that no member
who joins is left worse off. It underpins VergeCommon and community carbon co-ops.

The question it answers for a community: when does going it alone beat cooperating, and what sharing
rule keeps every member whole? P13 states both parts precisely.

Planned statements (drafted by P13-T001, sealed by the decision process on issue #1):

1. **P13.CommonsDilemma.** In a linear public-goods setting with N players, endowment e, contributions
   x_i in [0, e] and payoff e − x_i + (r/N)·Σx_j with 1 < r < N: contributing less always pays the
   individual (strictly, by (1 − r/N) per unit), yet everyone contributing fully gives each r·e, more
   than the e everyone gets when nobody contributes.
2. **P13.ProportionalShare.** A co-op with contributions c_i ≥ 0, total C > 0 and value V ≥ 0 pays
   s_i = V·c_i/C. Shares add up to V exactly, a member who put in more never gets less, and when V ≥ C
   every member gets back at least what they put in.

These are the textbook linear public-goods game (Isaac, Walker and Thomas 1984; the dilemma described by
Olson 1965 and Hardin 1968, and the institutional answers studied by Ostrom 1990) and the proportional
sharing rule (Moulin, axiomatic cost and surplus sharing), not new theorems.

A PROVEN label here certifies the arithmetic of the model. It never certifies that real people behave
this way, that any co-op, governance rule or payment scheme works, or any social outcome. Real
communities have trust, norms, repeated play and sanctions that this simplest model leaves out; those
stay ASSUMED until field evidence or human review covers them.

## Ladder

- Rung `known`: P13-T001 proposes, P13-T002 and P13-T003 prove the two statements above.
- Rung `extension`: P13-T004 proposes `P13.MatchingFix`, a per-unit match that makes full contribution
  pay for each member, only after both proofs are in.

## Tasks

- **P13-T001** proposes the two statements, exactly as specified in `context/STATEMENT_PROPOSAL.md`.
- **P13-T002** proves `P13.CommonsDilemma`.
- **P13-T003** proves `P13.ProportionalShare`.
- **P13-T004** proposes `P13.MatchingFix` (next rung).
