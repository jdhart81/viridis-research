# P30 · Seed dispersal from old-growth nodes: regeneration reach and node spacing

P30 states the arithmetic at the centre of the Viridis mission, rewilding old-growth genetics one
node at a time: a protected old-growth remnant (a node) seeds the land around it, and natural
regeneration reaches as far as its seed rain stays dense enough. How far is that, and how far apart
can two nodes stand before the ground between them is left without enough seed? These are the first
questions behind choosing between natural regeneration and planting (Holl and Aide 2011), and the
record has no project on them yet: P2.Restoration covers when a planted cluster nucleates, P6 the
graph of corridors between patches, and P18 whether a population disperses fast enough to keep pace
with climate, but none states the seed rain itself.

Planned statements (drafted by P30-T001, sealed under the standing sealing policy, D-018):

1. **P30.RegenerationReach** (How far one node reaches). Seed or seedling density at distance d
   from the edge of a node falls as rho0 * exp(-d/L), with edge density rho0 > 0 and mean
   dispersal distance L > 0. The density is positive and never rises with distance; it meets a
   target rho* > 0 exactly when d <= L * log(rho0/rho*) (the reach); the reach is negative, so no
   ground qualifies, when the target exceeds the edge density; and the reach grows with L and with
   rho0.
2. **P30.TwoNodeGap** (How far apart two nodes can stand). Two nodes s >= 0 apart, each with the
   profile above, add their seed rain. At every point between them the total is at least
   2 rho0 exp(-s/(2L)), its value at the midpoint, so the whole gap meets the target exactly when
   s <= 2 L log(2 rho0/rho*). That spacing is twice the single-node reach plus 2 L log 2: the
   overlap of the two nodes' seed rain is worth 2 L log 2 of extra spacing.

These are known results or elementary consequences of the stated model, not new theorems: the
exponential dispersal profile and its mean distance are standard (Clark et al. 1999, Ecology 80;
Nathan and Muller-Landau 2000, TREE 15), and distance to remnant forest as the main predictor of
natural regeneration is well documented (Chazdon and Guariguata 2016, Biotropica 48; Holl and Aide
2011, Forest Ecology and Management 261; Corbin and Holl 2012 on applied nucleation). Once proved
they are known results, now verified by computer.

The queued extension (P30-T004) states how evenly the seed rain between two nodes mixes them: the
point where seed is sparsest, the midpoint, is exactly where the two sources mix most evenly. That
is where P30 meets the seed-mix design of P17 (old-growth genetics) and the diversity measures of
P14 (ecological information).

A PROVEN label here certifies the mathematics of the model only. It never certifies that a real
population, landscape or program behaves this way, that any Viridis product or plan works, or any
field outcome. Field inputs and ecological fit stay ASSUMED until field evidence or human review
covers them. For P30 specifically: rho0, L and rho* are field inputs with their own uncertainty,
not values P30 measures; the exponential profile is one of several fitted kernels (fat-tailed
kernels such as the 2Dt or lognormal reach further, and the reach here is then an underestimate);
the profile is in distance from a straight edge, not the radial kernel of a single tree; seed rain
is not recruitment (predation, browsing, competition and microsite limit establishment); and two
nodes' seed rain is simply added, with no density dependence. Nothing here certifies any node,
site, spacing or restoration plan.

## Ladder

- Rung `known`: P30-T001 proposes, P30-T002 and P30-T003 prove the two statements above.
- Rung `extension`: P30-T004 proposes `P30.SourceMixing` (how evenly seed rain mixes two nodes),
  only after both proofs are in.

## Tasks

- **P30-T001** (known) proposes the two statements, exactly as specified in `context/STATEMENT_PROPOSAL.md`.
- **P30-T002** (known) proves `P30.RegenerationReach`.
- **P30-T003** (known) proves `P30.TwoNodeGap`.
- **P30-T004** (extension) proposes `P30.SourceMixing`, as specified in `context/EXTENSION.md`.
