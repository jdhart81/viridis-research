# Plan P29-GalapagosPowerSAR: a single power law for island plant richness against area

Tests premise **E-PowerLawSAR** (the premise under P7.SpeciesArea): "Species number in the region
scales with area as S = k*A^z with a single exponent z satisfying 0 < z <= 1 over the whole range
of areas considered."

## Hypothesis
Over the 30 Galapagos islands of Johnson and Raven (1973), ln(plant species) is linear in
ln(island area). The slope z lies in (0, 1], and adding curvature does not improve the fit.

## Outcome data (not downloaded by the proposer)
- `data/gala.csv` comes from `https://vincentarelbundock.github.io/Rdatasets/csv/faraway/gala.csv`, the Rdatasets
  CSV export of the `gala` dataset in R package faraway. Its source is Johnson, M. P. and Raven, P. H.
  (1973) Science 179:893-895. It has 30 islands, Species and Area (km^2) columns, and island names in the first column.
- Disclosure: the proposer never downloaded this file. A web-search summary, used to confirm
  that the dataset exists, quoted the values of its first four rows (Baltra, Bartolome, Caldwell
  and Champion). The proposer did not fit or plot anything. The fact that the URL serves the file could not be
  confirmed, because the proxy refused github.io. If the fetch fails, the plan cannot run.
- The Galapagos species-area relation has been analysed before in textbooks and papers. This
  test is therefore pre-registered but not blind to the literature.

## Analysis (code/sar_test.py, standard library only)
Use rows with Species > 0 and Area > 0. Let x = ln A and y = ln S.
1. Fit by OLS a linear model y = c + z x. Compute the slope SE from the residual variance with n - 2 df.
2. Fit by OLS a quadratic model y = c + b1 x + b2 x^2.
3. Compute dAIC = AIC_linear - AIC_quadratic, where AIC = n ln(RSS/n) + 2p.
4. Compute the local slopes b1 + 2 b2 x at the 10th and 90th percentiles of x, and the gap = |difference|.

## Decision rule (fixed now)
- **NOT_ESTIMABLE** if the file or columns are missing, fewer than 10 islands are usable, or
  area spans less than 2 decades.
- **CONTRADICTED** if either of these holds:
  - the interval z +/- 2 SE lies entirely at or below 0, or entirely above 1;
  - the fit is curved, meaning dAIC >= 4 **and** the slope gap is >= 0.15, so the single-exponent form fails
    over the range.
- **SUPPORTED** if z - 2 SE > 0, z + 2 SE <= 1 and dAIC < 2.
- **NOT_SUPPORTED** otherwise. This covers an imprecise z, or weak curvature that is not decisive.

## What would contradict the premise
A clearly curved log-log relation, such as a small-island effect or a flattening at large
areas, with local exponents that differ by at least 0.15 across the area range. A fitted
exponent outside (0, 1] would also contradict it.

## Limits
- This is an island (isolate) SAR. The premise as used in P7 concerns nested areas within one
  region. A SUPPORTED verdict shows only that the form fits one archipelago, and a CONTRADICTED verdict says
  the single-exponent form fails there.
- Elevation, isolation and sampling effort are ignored, on purpose.

## Fixtures
These are made-up files with the same columns as the outcome file:
- `fixtures/supported/data/gala.csv` has S = 30 A^0.3 times small multiplicative noise.
- `fixtures/contradicted/data/gala.csv` has ln S quadratic in ln A, with b2 = 0.06.

Run locally, they give SUPPORTED and CONTRADICTED.
