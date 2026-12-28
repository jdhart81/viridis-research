# P32 · Gene flow between nodes: migration, differentiation and the one-migrant rule

The mission rewilds old-growth genetics one node at a time. A single node loses diversity to drift
(P17 states how fast), seed rain from it reaches only so far (P30 states how far), and selection
moves it only so fast (P25). What the record does not yet state is what holds a network of nodes
together genetically: how much exchange of seed and pollen between nodes keeps them from drifting
apart, and how quickly differentiation settles once that exchange is set. In population genetics
this is Wright's island model, and its best-known practical reading is the one-migrant-per-
generation rule of thumb used in conservation genetics (Mills and Allendorf 1996; Wang 2004;
Frankham et al. 2017). The record has no project on it yet: P6 covers the graph of corridors,
P17 drift within one population, P25 response to selection and P30 seed dispersal from one or two
nodes, but none states migration between nodes.

Planned statements (drafted by P32-T001, sealed under the standing sealing policy, D-018):

1. **P32.IslandEquilibrium** (Where differentiation settles). In the island model with effective
   size N >= 1 per node and migration rate 0 < m <= 1, the inbreeding coefficient relative to the
   migrant pool follows F' = (1 - m)^2 (1/(2N) + (1 - 1/(2N)) F). Its unique fixed point is
   F* = (1 - m)^2 / ((1 - m)^2 + 2N(1 - (1 - m)^2)), with 0 <= F* < 1; every step shrinks the
   distance to F* by the factor (1 - m)^2 (1 - 1/(2N)); F* falls as m or N grows; and with no
   migration (m = 0) drift alone drives F up towards fixation.
2. **P32.OneMigrant** (The one-migrant rule is conservative). For the same model, the exact
   equilibrium lies strictly below Wright's approximation: F* < 1/(1 + 4Nm). Hence one migrant
   per generation (Nm >= 1) keeps F* below 1/5, and F* depends on N and m mostly through the
   number of migrants Nm, not the migration fraction alone.

These are known results or elementary consequences of the stated model, not new theorems: the
island model and its recurrence are due to Wright (1931, Genetics 16; 1951, Annals of Eugenics 15)
and Malécot (1948); the approximation 1/(1 + 4Nm) and the one-migrant reading are reviewed by
Slatkin (1987, Science 236), Mills and Allendorf (1996, Conservation Biology 10) and Wang (2004,
Conservation Biology 18); and the limits of inverting F_ST to measure gene flow are set out by
Whitlock and McCauley (1999, Heredity 82). Once proved they are known results, now verified by
computer.

The queued extension (P32-T004) joins this to P30: with the share of migrant genes falling
exponentially with node spacing s, m(s) = m0 exp(-s/L), the network keeps one migrant per
generation exactly when s <= L log(N m0), and differentiation then stays below 1/5. That is
where P32 meets P30 (seed dispersal and node spacing) and P6 (habitat networks).

A PROVEN label here certifies the mathematics of the model only. It never certifies that a real
population, landscape or program behaves this way, that any Viridis product or plan works, or any
field outcome. Field inputs and ecological fit stay ASSUMED until field evidence or human review
covers them. For P32 specifically: N is an effective size and m a per-generation migration rate,
both field inputs that are hard to measure in long-lived trees with overlapping generations; the
island model assumes many equal nodes exchanging with one common pool, with no selection,
mutation or isolation by distance (the stepping-stone model of Kimura and Weiss 1964 gives larger
differentiation for the same m); pollen and seed carry genes differently (Ennos 1994, Heredity
72); and gene flow can also bring maladapted genes into locally adapted nodes. Nothing here
certifies any seed-transfer plan, migrant target, node spacing or seed-sourcing rule.

## Ladder

- Rung `known`: P32-T001 proposes, P32-T002 and P32-T003 prove the two statements above.
- Rung `extension`: P32-T004 proposes `P32.NodeSpacing` (the widest spacing that keeps one
  migrant per generation), only after both proofs are in.

## Tasks

- **P32-T001** (known) proposes the two statements, exactly as specified in `context/STATEMENT_PROPOSAL.md`.
- **P32-T002** (known) proves `P32.IslandEquilibrium`.
- **P32-T003** (known) proves `P32.OneMigrant`.
- **P32-T004** (extension) proposes `P32.NodeSpacing`, as specified in `context/EXTENSION.md`.
