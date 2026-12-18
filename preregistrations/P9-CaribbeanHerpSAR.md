# P9-CaribbeanHerpSAR: does native herp richness on Caribbean island banks follow one power law?

## Premise tested
`E-PowerLawSAR` (rests under the proved statement `P7.SpeciesArea`): species number in the region
scales with area as S = k * A^z with a single exponent z satisfying 0 < z <= 1 over the whole
range of areas considered.

## Hypothesis
Across the Caribbean island banks, ln(native species richness) of the most widespread reptile and
amphibian clade is linear in ln(bank area), with slope z in (0, 1] and no material change of slope
between the smallest and the largest banks (about 0.12 to 110,000 km^2, six orders of magnitude).

## Data (outcome; not opened when this plan was written)
Gleditsch, J. M., Behm, J. E., Ellers, J., Jesse, W. A. M. and Helmus, M. R. (2022). Data from:
Contemporizing island biogeography theory with anthropogenic drivers of species richness. Dryad,
doi:10.5061/dryad.vx0k6djtn, mirrored as Zenodo record 7397158 (CC0).
- `data/Gleditsch_et_al_Caribbean_Bank_Data.csv`: one row per bank (72 banks); columns used:
  `Bank`, `Geographic_Area` (km^2).
- `data/Gleditsch_et_al_Caribbean_Herp_SR.csv`: one row per clade x bank; columns used: `Clade`,
  `Bank`, `Native_SR`.
Only the dataset README (variable names, units and ranges) was read when writing this plan. The
two CSV files were not downloaded or opened.

## Analysis (`code/analyze.py`, Python standard library only)
1. Join the two files on `Bank`. Keep banks with a finite `Geographic_Area > 0` and, per clade, a
   finite `Native_SR >= 1` (absent clades are coded NA and are dropped; ln 0 is undefined).
2. The primary clade is the clade with the most retained banks (ties: larger summed native
   richness, then name). This picks the most inclusive clade without looking at the outcome.
3. x = ln A centred, y = ln S. OLS linear fit gives the exponent z and its 95% t-interval.
   OLS quadratic fit y = a + b x + c x^2 gives the slope change across the observed range,
   D = 2c (x_max - x_min), with its SE and t-reference on n - 3 df.
4. Every clade with at least 20 banks is fitted the same way and reported (secondary, not used
   for the verdict; clades are nested, so they are not independent tests).

## Decision rule (thresholds fixed now)
- **NOT_ESTIMABLE**: fewer than 20 banks, or the area range is less than a factor of 100.
- **CONTRADICTED**: the quadratic term has two-sided p < 0.01 *and* |D| >= 0.10 (the local
  exponent differs by at least 0.10 between the smallest and largest banks), *or* the 95% CI of
  z lies wholly above 1 or wholly at or below 0.
- **SUPPORTED**: not contradicted, the 95% CI of z has lower end > 0, z <= 1, and the 90% CI of D
  lies inside (-0.20, 0.20) (two one-sided tests at 5%: the slope change is shown to be small).
- **NOT_SUPPORTED**: otherwise.

## What would contradict the premise
A small-island effect (richness flat or nearly flat below some area, then rising) or a slope
that falls at large areas would give a significant, material quadratic term and the verdict
CONTRADICTED. An exponent above 1 or not above 0 also contradicts it. The fixture
`fixtures/contradicted/data/` (a plateau of 6 species below 30 km^2, then S proportional to
A^0.4) returns CONTRADICTED; `fixtures/supported/data/` (S = 12 A^0.25 with 12% lognormal
noise) returns SUPPORTED. Both fixtures are made up and say nothing about the real data.

## Weaknesses
- One region and one taxon group. A verdict bears on the premise for Caribbean herpetofauna on
  island banks, not for every system.
- Banks aggregate several islands, and richness counts come from compiled checklists, so sampling
  effort is not controlled. Small banks may be under-surveyed, which could create or hide
  curvature.
- The quadratic is one alternative among many (breakpoint, logistic, Weibull). A
  power law that fails in another way may come out NOT_SUPPORTED rather than CONTRADICTED.
- OLS on ln S treats residuals as homoscedastic and independent. Banks close to each other may
  share species pools.
- Banks are a curve of distinct islands (an "island SAR"), not nested areas. The premise does not
  say which kind of SAR it means, and this test uses the island kind.
