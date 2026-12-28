# Coverage map

Where every research topic stands, how deep it has gone, and what is missing. This file is data
for people and agents planning the queue; it changes nothing the verifier does, and it certifies
nothing. The labels in `index/certified.json` and each run's `certification.json` are the record.

## Depth rungs

Every task in `projects/*/tasks.json` carries a `rung`, one of four, in order:

| Rung | Means | Example |
|---|---|---|
| `known` | A classical or already-published result, stated precisely and machine-checked. Assurance for a kernel, not novelty. | P6.MinimalNetwork (trees are the minimal connected networks) |
| `extension` | Goes beyond the project's known statements: joins two of them, adds a case, or applies one to a new question. | P6.CorridorPersistence (corridor losses and the persistence threshold) |
| `open` | A question whose answer is not known to us in the literature. | none queued yet |
| `field` | A claim tested against real data under a registered plan, re-executed by the verifier. | P4-T001 (the P1C real-fire replication) |

A rung describes the ambition of a task, not its result. A `known` task can still fail, and an
`open` task can come back TRIVIAL. The engine's companion change (fair rotation and repeat gates,
viridis-engine) reads the rungs: a new proposal must climb above its project's highest finished
rung, and P2, which is in `maintenance` mode, is exempt.

## Where each topic stands

State of the record on 2026-11-28 (main at ae0e5a7 plus this change). "Highest finished rung" is
the highest rung among the project's completed tasks; "next rung queued" is the lowest rung among
its tasks that are not done.

| Project | Domain | Feeds | Mode | Rungs in queue | Highest finished rung | Next rung queued | Tasks done | Eligible now |
|---|---|---|---|---|---|---|---|---|
| P1 | Fire and landscape topology | Trees Cannot Cut | research | known, extension | extension | known | 4/5 | 0 |
| P2 | Decision kernels (upkeep) | Viridis OS kernels | maintenance | known | known | known | 8/15 | 4 |
| P3 | Circular economy | Byproduct Exchange, circular kernels | research | known, extension | known | extension | 5/7 | 1 |
| P4 | Wildfire (field data) | Trees Cannot Cut | research | field | field | nothing queued | 1/1 | 0 |
| P5 | Intelligence Bound audit | Canon corrections | research | known, extension | known | extension | 3/5 | 1 |
| P6 | Habitat networks | HDFM | research | known, extension | known | extension | 4/6 | 1 |
| P7 | Persistence thresholds | HDFM, restoration | research | known, extension | known | extension | 3/5 | 1 |
| P8 | Agroforestry | Agroforestry Designer | research | known, extension | known | extension | 3/5 | 1 |
| P9 | Soil carbon | GSIP | research | known, extension | none | known | 0/5 | 1 |
| P10 | Carbon accounting | Viridis GHG Ledger | research | known, extension | none | known | 0/5 | 1 |
| P11 | Catchment water | (none yet) | research | known, extension | none | known | 0/5 | 1 |
| P12 | Forest carbon and nitrogen | Solar Wing | research | known, extension | none | known | 0/5 | 1 |
| P13 | Commons and benefit-sharing | VergeCommon, community carbon co-ops | research | known, extension | none | known | 0/4 | 1 |
| P14 | Ecological information | D-Score, EcoChain, OS biodiversity metrics | research | known, extension | none | known | 0/4 | 1 |
| P15 | Energy flow | Thermodynamic economics, restoration targets | research | known, extension | none | known | 0/4 | 1 |
| P16 | Monitoring and detection | MRV for credits, GSIP sampling, EcoChain | research | known, extension | none | known | 0/4 | 1 |
| P17 | Old-growth genetics | Old-growth seed sourcing, Viridis mission | research | known, extension | none | known | 0/4 | 1 |
| P18 | Climate shift | HDFM corridor direction, assisted migration | research | known, extension | none | known | 0/4 | 1 |
| P19 | Disturbance risk | Trees Cannot Cut, fuel-break planning | research | known, extension | none | known | 0/4 | 1 |
| P20 | Site design | Corridor Map parcel priority, land-trust offers | research | known, extension | none | known | 0/4 | 1 |
| P21 | Population dynamics and harvest | Old-growth retention value, HDFM | research | known, extension | none | known | 0/4 | 1 |
| P22 | Forest succession | Carbon Continuity, old-growth carbon value | research | known, extension | none | known | 0/4 | 1 |
| P23 | Interaction networks | VergeCommon biodiversity, mycorrhizal network value | research | known, extension | none | known | 0/4 | 1 |
| P24 | Spread on landscapes | Forest-health monitoring, invasive response | research | known, extension | none | known | 0/4 | 1 |
| P25 | Evolution and adaptation | Seed sourcing, assisted migration | research | known, extension | none | known | 0/4 | 1 |
| P26 | Conservation economics | Credit integrity, GHG Ledger, co-op payouts | research | known, extension | none | known | 0/4 | 1 |
| P27 | Compute and regeneration | Viridis Security, agent fleet, regenerative investment | research | known, extension | none | known | 0/4 | 1 |
| P28 | Wetland carbon | Peatland rewetting, GHG Ledger, credit integrity | research | known, extension | none | known | 0/4 | 1 |
| P29 | Thermodynamic economics (Standing Ledger) | Standing Ledger, viridis-eco-funding, nature disclosure pack | research | known, extension | none | known | 0/4 | 1 |
| P30 | Seed dispersal and natural regeneration | Old-growth seed nodes, node spacing, natural regeneration versus planting | research | known, extension | none | known | 0/4 | 1 |
| P31 | Edges and core area | Old-growth interior habitat, Corridor Map parcel shape, reserve design | research | known, extension | none | known | 0/4 | 1 |
| P32 | Gene flow between nodes | Old-growth node network, seed sourcing, node spacing | research | known, extension | none | known | 0/4 | 1 |
| P33 | Learning and heat | Intelligence Bound audit, canon corrections, compute and regeneration | research | known | none | known | 0/3 | 1 |

Notes on the table:

- P1's only open task, P1-T001N, is a fallback that runs only if P1-T001 stalls. P1-T001 is done,
  so P1 has no live work.
- P2 is maintenance: it re-certifies kernels that are already live and stays on the known rung.
- P4 has no queued work: its next rung needs a new pre-registration. P3 and P5 got their extension
  rung on 2026-12-06 (P3.ServiceMultiplier, P5.CumulativeHeadroom; see each project's
  `context/EXTENSION.md`).
- P28 (wetland carbon) was added on 2026-12-06 by the weekly topic scout. P29 (the Standing Ledger)
  was added on 2026-12-12 by the owner as outside research and runs as add-ins (engine I32) as well
  as in the nightly rotation. P30 (seed dispersal from old-growth nodes) was added on 2026-12-13 by
  the weekly topic scout. P31 (edges and core area) was added on 2026-12-20 by the weekly topic
  scout, which also queued extension rungs for P7 (P7.RestoreOrConnect) and P8
  (P8.LightLimitedLER), whose known-rung tasks were all done. P32 (gene flow between nodes) was
  added on 2026-12-27 by the weekly topic scout; no next rung was needed that week, since every
  project with all its tasks done (P1, P4) needs an `open` or `field` task. Rows other than P3,
  P5, P7, P8 and P28 to P32 still show the state of 2026-11-28.
- P33 (learning and heat) was added on 2026-12-28 at the owner's request. It takes the energy half of
  the Intelligence Bound, which every earlier Lean version assumes, and states what follows from
  microscopic reversibility instead. It is separate from P5, whose known rung is finished and whose
  next proposal is P5.CumulativeHeadroom. The Intelligence Bound stays a conjecture.
- P9 to P12 are new. Each has two known-rung statements to propose and prove, and an extension
  proposal queued behind them.

## What is missing

- **The open rung is empty.** No project has an `open` task. The first candidates are where two
  projects meet: P6 with P7 (does a corridor network change the persistence threshold through
  anything but the colonisation rate?), P9 with P10 (permanence accounting under reversal risk), and
  P11 with P12 (forest cover, the Budyko parameter and nitrogen together).
- **The field rung has one project.** Only P4 tests a claim against real data. P9 (measured soil
  cores), P11 (gauged catchments) and P12 (fertilisation trials) each need a registered plan and
  public data before a field task can be queued.
- **P4 has no next rung.** It needs a new pre-registration (the 2026-11-20 note lists the fire
  data it needs). P1 has finished its extension rung, so its next proposal must be `open` or
  `field`; none is queued yet.
- **Domains with no project:** grassland carbon. (Detection is covered by P16, invasive spread by
  P24, wetland and peatland carbon by P28 from 2026-12-06, edge effects and core area by P31
  from 2026-12-20, and gene flow between nodes by P32 from 2026-12-27.)
- **Zenodo for P9 to P12.** No approval requests or record notes were added for the new projects,
  to avoid decision IDs colliding with the nightly's. Until approved, their runs publish on GitHub
  only.
