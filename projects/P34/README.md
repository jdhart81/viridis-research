# P34 · Richness and what there is to know: parts, modes and the ceiling

The program's direction is that a learner can know no more than its world offers, and that a richer
living world offers more. The first half has a machine-checked core in Viridis Canon: the
Finite-Memory Intelligence Bound (`FiniteMemoryIntelligenceBound.lean`, merged 2026-12-29), which
includes that a world of n independent two-state parts holds at most n bits to be known. This
project brings the small, self-contained pieces of that core into the nightly record under the
pinned toolchain, and names the field premises the second half rests on so the record can track
whether they have been tested.

Planned statements (drafted by P34-T001, sealed under the standing sealing policy, D-018):

1. **P34.PartsCapacity** (How much a world of parts can hold). A world of n two-state parts has
   2^n states. Every probability law on it has entropy at most n log 2, the uniform law (fair,
   independent parts) attains it, and a law carried by the all-true and all-false states alone has
   entropy at most log 2 however many parts there are.
2. **P34.EffectiveModes** (How many parts really vary). For non-negative variances v, not all zero,
   the participation ratio (sum v)^2 / sum v^2 lies between 1 and the number of parts, equals the
   number of parts when all are equal, equals 1 when one part carries everything, and does not
   change when every variance is scaled by the same positive factor.
3. **P34.CeilingScaling** (What power and temperature do to the ceiling). With
   ceiling = P / (k_B T ln 2): it rises with P, falls as T rises, and cooling from T to T'
   multiplies it by exactly T / T'. From 300 K to 297 K that is less than 1.1 percent.

These are textbook results (Shannon 1948 for the entropy bound; the participation ratio is standard
in statistics and physics as the inverse Simpson or inverse participation index; Landauer 1961 and
Bennett 1982 for the k_B T ln 2 scale), not new theorems. Once proved they are known results, now
verified by computer. The energy bound itself is not restated here: it lives in Viridis Canon and
follows Barato, Hartich and Seifert (2014), Horowitz and Esposito (2014), Goldt and Seifert (2017)
and Takahashi and Hayashi (2026).

## Field premises (none is proved, here or anywhere)

A PROVEN label here certifies the mathematics only. The statements say something about a living
system only through three premises, which are facts about the world:

- **RICH**: living systems with more species have more independently changing parts.
- **NOSUB**: what a living place newly supplies cannot be had from a cheaper source.
- **RESTORE**: restoration adds independently changing parts back.

Exploratory analyses of 28 December 2026 bear on RICH and NOSUB and are summarised in
`context/EXPLORATORY_RESULTS.md`, with code and tables in `context/exploratory/`. They are
exploratory: no verifier label, not peer reviewed, and their outcomes are known, so a registered
test of any premise needs data they did not open. RESTORE has no test. Nothing here certifies that
any real ecosystem, person or machine fits the model, that the ceiling limits any real system (it
is far above anything biology uses), or any Viridis product or plan.

## Ladder

- Rung `known`: P34-T001 proposes, P34-T002 to P34-T004 prove the three statements above.

## Tasks

- **P34-T001** (known) proposes the three statements, exactly as specified in `context/STATEMENT_PROPOSAL.md`.
- **P34-T002** (known) proves `P34.PartsCapacity`.
- **P34-T003** (known) proves `P34.EffectiveModes`.
- **P34-T004** (known) proves `P34.CeilingScaling`.
