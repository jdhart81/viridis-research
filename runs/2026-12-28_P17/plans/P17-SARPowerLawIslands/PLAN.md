# P17-SARPowerLawIslands: does one power law with 0 < z <= 1 describe island species-area data?

Tests premise **E-PowerLawSAR** (relied on by `P7.SpeciesArea`): "Species number in the region
scales with area as S = k*A^z with a single exponent z satisfying 0 < z <= 1 over the whole
range of areas considered."

## Hypothesis

In at most a fifth of independent island and habitat-island species-area datasets does the
log-log relationship depart detectably from a single straight line (one exponent), or have an
exponent whose 95% interval lies wholly outside (0, 1].

## Data (outcome, not opened when this plan was written)

The 34 island and habitat-island datasets compiled by Gooriah et al. (2021, Global Ecology and
Biogeography 30:2119-2131, doi:10.1111/geb.13361) from their CC0 Zenodo deposit (record
7311286), as re-tabulated to one CSV per study (`island`, `area` in km2, `species`) in the
`jmcmeen/sars` repository, `tests/data/gooriah2021/`. Only the folder's README (column names,
exclusions) was read when this plan was written; no CSV was opened. The 34 files are fetched
to `data/gooriah2021/<study>.csv` from `raw.githubusercontent.com` at run time and pinned by
SHA-256 then.

Caveat recorded in advance: richness is species recorded in sampled assemblages, and sampling
effort is not standardised between islands in 27 of the 34 studies. This biases toward
departures from a pure power law at the small-island end, which is part of what the premise
must survive if it is used "over the whole range of areas considered".

## Analysis (code/test_powerlaw_sar.py, standard library only)

For each dataset, islands with area > 0 and species > 0 (islands with zero species are counted
and reported, but cannot enter a log-log fit); a dataset is used if it has at least 8 such
islands. Fitted by least squares on ln S against ln A:

- M1 power law: ln S = a + z ln A;
- M2 quadratic: adds c (ln A)^2;
- M3 continuous two-segment (breakpoint at an observed ln A, at least 3 islands each side).

A dataset **departs** if min(AICc(M2), AICc(M3)) < AICc(M1) - 4, or if the 95% t-interval for
z from M1 lies wholly at or below 0 or wholly above 1.

## Decision rule (fixed now)

Let m be the number of usable datasets and f the fraction that depart.

- m < 10: `NOT_ESTIMABLE`.
- f >= 0.50: `CONTRADICTED` (a single power law fails in at least half the systems).
- f <= 0.20: `SUPPORTED`.
- otherwise: `NOT_SUPPORTED`.

Output: `results/verdict.json` (key `verdict`) and `results/per_dataset.csv`.

## What would contradict the premise

Half or more of the datasets showing curvature or a breakpoint (for example a small-island
effect or upper saturation) that the extra parameter pays for by more than 4 AICc units, or
exponents confidently outside (0, 1].

## What this does not test

Mainland nested-quadrat curves, the backward (habitat-loss) use of the curve (premise
`M-BackwardSAR`), or whether z is the same between regions. A SUPPORTED verdict says a single
power law is an adequate summary within each island system, not that it is the true model.

## Fixtures

`fixtures/supported/data/`: 34 made-up datasets, 16 islands each, exact power laws with small
log-normal noise (verdict SUPPORTED). `fixtures/contradicted/data/`: the same with richness flat
below 1 km2 and a power law above (a small-island effect; verdict CONTRADICTED). Both were
generated deterministically (seed 17) and are not real data.
