# P31 · Edges and core area: how patch shape and fragmentation shrink interior habitat

Old growth is valued for its interior: the shaded, humid, wind-sheltered conditions that hold
old-growth lichens, fungi, amphibians and interior birds, and that end a set distance inside a
forest edge. In Pacific Northwest Douglas-fir old growth, edge effects on microclimate reach tens
to a few hundred metres in (Chen, Franklin and Spies 1995). A patch therefore holds less habitat
than its area says, and how much less depends on its shape and on how many pieces it is cut into.
The record has no project on this yet: P6 covers the graph of corridors between patches, P7 how much
habitat a population needs, P20 which parcels to buy first under a budget and P30 how far seed rain
from a node reaches, but none states the edge band itself.

Planned statements (drafted by P31-T001, sealed under the standing sealing policy, D-018):

1. **P31.CoreArea** (How much interior a patch keeps). A rectangle a by b loses an edge band of
   depth d on every side (2d <= a, 2d <= b); its core is (a - 2d)(b - 2d), and its edge area is
   2d(a + b) - 4d^2. The core shrinks as d grows. Among rectangles of the same area, the square
   keeps the most core, strictly more than any other shape when d > 0, and a strip of width 2d
   keeps none, however long.
2. **P31.FragmentCore** (How much interior splitting costs). A square of side L cut into n^2 equal
   squares (2nd <= L) keeps a total core of (L - 2nd)^2. The total falls with every extra cut,
   strictly when d > 0, and reaches zero once the pieces are 2d wide.

These are known results or elementary consequences of the stated model, not new theorems: the
core-area model is due to Temple (1986, in Verner, Morrison and Ralph, eds., Wildlife 2000) and
Laurance and Yensen (1991, Biological Conservation 55); the preference for compact, round reserves
goes back to Diamond (1975, Biological Conservation 7) and Game (1980, Nature 284); and edge effects
in fragmented forest are reviewed by Murcia (1995, TREE 10), Harper et al. (2005, Conservation
Biology 19) and Ewers and Didham (2006, Biological Reviews 81). Once proved they are known results,
now verified by computer.

The queued extension (P31-T004) states how the edge band raises the habitat a population needs to
persist: if a species lives only in core habitat, the persistence threshold of the Levins model
(P7.HabitatThreshold) rises by the factor (s/(s - 2d))^2 for patches of side s. That is where P31
meets P7 (persistence thresholds) and P20 (site design: a compact parcel can be worth more than a
larger thin one).

A PROVEN label here certifies the mathematics of the model only. It never certifies that a real
population, landscape or program behaves this way, that any Viridis product or plan works, or any
field outcome. Field inputs and ecological fit stay ASSUMED until field evidence or human review
covers them. For P31 specifically: the edge depth d is a field input that differs by variable
(light, humidity, wind, species), by aspect and by edge age, and real edge influence fades
gradually rather than stopping at a sharp line; patches are idealised rectangles; and the model
counts only edge loss. Splitting habitat also spreads risk, adds edge-loving species and changes
isolation, so P31 does not settle the single-large-or-several-small debate (on fragmentation per se
see Fahrig 2003, Annual Review of Ecology, Evolution, and Systematics 34). Nothing here certifies
any parcel, reserve shape, buffer width or restoration plan.

## Ladder

- Rung `known`: P31-T001 proposes, P31-T002 and P31-T003 prove the two statements above.
- Rung `extension`: P31-T004 proposes `P31.EdgeThreshold` (the edge-adjusted persistence
  threshold), only after both proofs are in.

## Tasks

- **P31-T001** (known) proposes the two statements, exactly as specified in `context/STATEMENT_PROPOSAL.md`.
- **P31-T002** (known) proves `P31.CoreArea`.
- **P31-T003** (known) proves `P31.FragmentCore`.
- **P31-T004** (extension) proposes `P31.EdgeThreshold`, as specified in `context/EXTENSION.md`.
