# P11-LinearEmissionFactorCEMS: does a power unit's CO2 scale in proportion to its output?

Premise tested: **M-LinearEmissionFactor** (P10.FactorInterval, P10.InventoryPartition). The
emissions of each activity are proportional to its activity amount, with a factor that does
not depend on the amount.

## Hypothesis
For fossil generating units, daily CO2 mass is proportional to daily gross electrical output
(MWh). The elasticity b in log(CO2) = a + b log(gross load) is therefore 1 for a typical unit.
Engineering reasons it might not be: heat rate worsens at part load, and start-up fuel burns at
near-zero output. Both would push b below 1.

## Data (outcome, not opened by the proposer)
EPA Clean Air Markets Program Data (CAMPD), daily unit-level emissions for 2020, Indiana, as
mirrored on Zenodo by EDGI (Fitzgerald and Gehrke 2025, doi:10.5281/zenodo.15047648, CC0):
`emissions-daily-2020-in.csv` (about 10.6 MB), fetched from
https://zenodo.org/api/records/15047648/files/emissions-daily-2020-in.csv/content
and saved to `data/emissions-daily-2020-in.csv`.
CO2 mass for coal units comes from continuous emission monitors (CEMS). Gross load is metered
electrical output, measured independently of CO2. For gas units CO2 may be computed from heat
input with a fuel factor, but gross load is still measured independently, so the test against
gross load is not circular.
Disclosure: I took the column names from a web search snippet. That snippet also showed one row
of a different file (Florida 2006). I have not seen any content of the Indiana 2020 file.

## Analysis (code/test_linear_factor.py, Python standard library only)
1. Locate the columns Facility ID, Unit ID, Gross Load (MWh), CO2 Mass (short tons) and Steam
   Load by case-insensitive name match.
2. Keep unit-days with gross load > 0 and CO2 > 0. Drop units that report any positive steam
   load (cogeneration, where gross electrical load understates the activity).
3. An eligible unit has at least 60 such days and a P90/P10 ratio of daily gross load of at
   least 1.5, so that the slope is identified.
4. For each eligible unit, fit b by OLS of log CO2 on log gross load.

## Decision rule (fixed now)
- Fewer than 10 eligible units, or required columns missing: **NOT_ESTIMABLE**.
- |median b - 1| <= 0.05 and at least 2/3 of units have |b - 1| <= 0.10: **SUPPORTED**.
- |median b - 1| > 0.10, or fewer than 1/3 of units have |b - 1| <= 0.10: **CONTRADICTED**.
- Otherwise: **NOT_SUPPORTED**.
Writes `results/verdict.json` (key `verdict`) with per-unit elasticities.

## What would contradict the premise
A typical unit whose daily CO2 grows clearly less than one-for-one with output (median
elasticity below 0.90, for example), meaning that its emission factor per MWh depends on how
much it generates.

## Scope and limits
This is one activity class (electricity from fossil units) in one state and one year. The test
is daily, so variation in operating hours (which is proportional by construction) is mixed
with variation in load level, and that biases b towards 1. A SUPPORTED verdict therefore says
the premise survives this test for this activity class only. It says nothing about other
inventory activities (land use, agriculture, fugitive emissions).

## Fixtures
`fixtures/supported/data/` has 12 synthetic units with CO2 = 1.05 x load x noise (verdict
SUPPORTED). `fixtures/contradicted/data/` has CO2 = 12 x load^0.7 x noise (verdict
CONTRADICTED). Both use the CAMPD header layout.
