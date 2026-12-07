# P28 · Wetland carbon: rewetting, methane and the switchover time

P28 fills a gap the coverage map has named since 2026-11-28: wetland and peatland carbon. Peatlands hold more carbon per hectare than any other land ecosystem, and drained peat keeps oxidising for as long as it stays dry. Rewetting stops that loss but brings methane back. P28 states precisely when the trade comes out ahead. It builds on P9 (soil carbon stocks and turnover) and P10 (carbon accounting with emission factors) and sets up a later link to P11 (the water balance that rewetting changes) and P26 (whether waiting has value).

Planned statements (drafted by P28-T001, sealed under the standing sealing policy, D-018):

1. **P28.RewettingBalance** (The methane break-even of rewetting). Rewetting avoids a >= 0 tonnes of CO2 a year and adds m >= 0 tonnes of CH4 a year. Weighted by a global warming potential g > 0, the net benefit a - g m is non-negative exactly when m <= a/g; the benefit falls as g rises, so the break-even methane a/g is smallest on short horizons (large g).

2. **P28.SwitchoverBound** (Methane is a flow, avoided CO2 is a stock). A sustained methane source m with first-order atmospheric decay (lifetime tau > 0) holds an excess burden m tau (1 - exp(-t/tau)), which never exceeds m tau and never exceeds m t. CO2 kept out of the air at rate a > 0, treated as permanent, accumulates as a t. So with a ratio R > 0 of radiative efficiency per tonne CH4 to per tonne CO2, the forcing balance a t - R m tau (1 - exp(-t/tau)) is non-negative for every t >= R m tau / a, and for every t >= 0 when R m <= a.

These are known results (Frolking, Roulet and Fuglestvedt (2006) on peatland radiative forcing and the switchover time; Neubauer and Megonigal (2015) on sustained-flux global warming potentials; Günther et al. (2020) on prompt rewetting despite methane; the IPCC 2013 Wetlands Supplement for emission factors; Forster et al. (2021), IPCC AR6 WG1 chapter 7, for GWP values and the methane lifetime), not new theorems; once proved they are known results, now verified by computer.

A PROVEN label here certifies the mathematics of the model only. It never certifies that a real population, landscape or program behaves this way, that any Viridis product or plan works, or any field outcome. Field inputs and ecological fit stay ASSUMED until field evidence or human review covers them. For P28 specifically: a, m, g, R and tau are field or published inputs with their own uncertainty, not values P28 measures; the single-lifetime decay of methane and the permanence of avoided CO2 are simplifying assumptions (real CO2 is partly taken up by oceans and land, which the model leaves out); and nothing here certifies any peatland, rewetting project or credit.

## Ladder

- Rung `known`: P28-T001 proposes, P28-T002 and P28-T003 prove the two statements above.
- Rung `extension`: P28-T004 proposes `P28.DelayCost` (the climate cost of delaying rewetting), only after both proofs are in.

## Tasks

- **P28-T001** proposes the two statements, exactly as specified in `context/STATEMENT_PROPOSAL.md`.
- **P28-T002** proves `P28.RewettingBalance`.
- **P28-T003** proves `P28.SwitchoverBound`.
- **P28-T004** proposes `P28.DelayCost` (next rung).
