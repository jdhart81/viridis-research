# P29 · The Standing Ledger: ratchet, persistence and like-for-like cover

P29 gives a formal core to an accounting rule. Accounts that record only flows can show a gain while the standing stock that produced it is run down. The Standing Ledger keeps the stock on the books: each node (a woodland, a wetland, a farm) has a recognised level of complexity that rises only after a gain has persisted, and a node that falls below its recognised level carries a shortfall. Gain elsewhere may cover a shortfall only like for like. P29 states those rules exactly, in whole units, and proves them for every history.

The rule arose outside the nightly engine, in the open viridis-eco-funding repository (`proofs/StandingLedger.lean`, checked there with Lean 4.36 and the core library only; a copy of the 0.4.0 version, which adds the kind rule, is in `context/`). P29 brings it into the record under the pinned toolchain so that it can be certified here.

Planned statements (drafted by P29-T001, sealed under the standing sealing policy, D-018):

1. **P29.StandingRatchet** (Only gain that persists is recognised). A node keeps a high-water mark h, a recognised level w and its last V + 1 effective readings. After any history of readings, baseline <= w <= h. If no reading ever exceeds the baseline, w equals the baseline whatever the path, so drawing a node down and restoring it earns nothing. The recognised level rises only when the last V + 1 readings all stand at or above the new level, and whenever they do, the level is recognised. With a ceiling c on gain per period, h is at most baseline + t c after t periods.

2. **P29.LikeForLikeCover** (Cover is like for like, and the books balance). Gain from one node may cover another node's shortfall only inside the same basin, from the same or a higher condition class, and never for a node whose replacement time exceeds the restoration horizon. For any sequence of cover attempts: a node whose every neighbour is of a lower class or in another basin keeps exactly the cover it had; an irreversible node keeps exactly the cover it had; and total gain assigned out and total cover applied move together, so cover is never created from nothing.

These are elementary results about a bookkeeping rule, stated and first checked in viridis-eco-funding (Hart, 2026, *The Standing Ledger*, working paper). They are not claimed as new mathematics. The idea that some natural capital has no substitute, which the cover rule puts into operation, is from ecological economics (Ekins et al. (2003) on critical natural capital and strong sustainability; Daly and Farley (2011), *Ecological Economics*).

A PROVEN label here certifies the mathematics of the model only. It never certifies that a real population, landscape or program behaves this way, that any Viridis product or plan works, or any field outcome. Field inputs and ecological fit stay ASSUMED until field evidence or human review covers them. For P29 specifically: readings, baselines, condition classes, basins, replacement times and ceilings are inputs the statements take as given and do not check; five classes and a basin boundary are a coarse stand-in for ecological equivalence; nothing here says that any reading is true, that any site is in balance, or that an economy behaves as the ledger describes; and recognised gain, cover and shortfall are complexity units, not prices, claims or instruments.

## Ladder

- Rung `known`: P29-T001 proposes, P29-T002 and P29-T003 prove the two statements above.
- Rung `extension`: P29-T004 proposes `P29.RedundancyBounds` (bounds for complexity net of spatial redundancy), only after both proofs are in.
- Rung `extension`: P29-T005 proposes and P29-T006 proves `P29.KindSeparatedCover` (economic gain never covers an ecological shortfall), the rule added as L5 in viridis-eco-funding 0.4.0.

## Tasks

- **P29-T001** proposes the two statements, exactly as specified in `context/STATEMENT_PROPOSAL.md`.
- **P29-T002** proves `P29.StandingRatchet`.
- **P29-T003** proves `P29.LikeForLikeCover`.
- **P29-T004** proposes `P29.RedundancyBounds` (next rung).
- **P29-T005** proposes `P29.KindSeparatedCover`: the economy and the ecology share one ledger, but economic gain never answers for an ecological shortfall (ecological gain may still answer for an economic one under the other rules).
- **P29-T006** proves `P29.KindSeparatedCover`.
