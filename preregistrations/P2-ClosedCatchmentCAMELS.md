# P2-ClosedCatchmentCAMELS: a long-term closure test of premise M-ClosedCatchment

Proposed 2026-12-22 by the P2-T010 session. Tests premise `M-ClosedCatchment` (used by the proved
statements P11.BudykoFu and P11.WaterBalance).

## Hypothesis
Gauged catchments behave as closed water bodies over the long term: for at least 95% of the CAMELS
catchments, mean discharge Q and mean precipitation P satisfy Q <= 1.1 P and P - Q <= 1.1 PET, i.e. the
evaporation implied by closure (E = P - Q, storage change ~ 0 over 20 years) is neither negative nor larger
than the evaporative energy available, each within a 10% tolerance.

## Why this bears on the premise
If a catchment exchanges water only through P, E and Q at the gauge, then over a 20-year record
(1989-10-01 to 2009-09-30) storage change is small relative to the fluxes and E = P - Q. E cannot be negative
and cannot (much) exceed potential evaporation. A catchment whose Q exceeds P must import water
(inter-basin transfer, groundwater inflow); one whose P - Q exceeds PET must lose water by a path other than
E and Q (groundwater flow past the gauge, abstraction). Either is a direct contradiction of the premise for
that catchment.

## Data (outcome data, not opened by the proposer)
CAMELS v1.2 / attributes v2.0 (Addor et al. 2017, doi:10.5194/hess-21-5293-2017; dataset doi:10.5065/D6MW2F4D),
Zenodo record 15529996, CC-BY 4.0:
- `data/camels_clim.txt` <- https://zenodo.org/records/15529996/files/camels_clim.txt?download=1 (`p_mean`, `pet_mean`, mm/day)
- `data/camels_hydro.txt` <- https://zenodo.org/records/15529996/files/camels_hydro.txt?download=1 (`q_mean`, mm/day)
The proposer has read only the Zenodo landing page (file list) and published descriptions of the columns,
not the files.

## Decision rule (fixed now)
For each catchment present in both files with finite P > 0, PET > 0 and Q >= 0 ("valid"):
violation if Q > 1.1 P (import) or P - Q > 1.1 PET (export). Let f = violations / valid.
- fewer than 100 valid catchments, or a file/column missing: NOT_ESTIMABLE
- f <= 0.05: SUPPORTED
- f >= 0.15: CONTRADICTED
- otherwise: NOT_SUPPORTED

## What would contradict it
At least 15% of catchments showing long-term import or export beyond the 10% tolerance.

## Caveats, stated in advance
- CAMELS was selected for minimal human influence, so it favours closure; a SUPPORTED verdict speaks to
  near-natural US catchments, not managed ones.
- The test checks the long-term consequence of closure, not closure "in every period" as the premise says.
  SUPPORTED therefore cannot establish the per-period form; CONTRADICTED does refute it for the flagged
  catchments (if closure held in every period it would hold for the sum).
- PET in CAMELS is a model estimate (Priestley-Taylor). A bias in PET could produce export flags; the
  output lists import and export flags separately so readers can see which side drives the verdict.
- Daymet precipitation undercatch can produce import flags in snowy basins; same remark.

## Code
`code/test_closed_catchment.py` (stdlib only). Run from the plan root; writes `results/verdict.json`
with key `verdict`. Fixtures `fixtures/supported/data/` and `fixtures/contradicted/data/` are made-up
tables of 120 catchments (2 and 30 violations) in the same format.
