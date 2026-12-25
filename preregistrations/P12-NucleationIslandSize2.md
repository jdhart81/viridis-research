# P12-NucleationIslandSize2: does the recruit pool around large planted tree islands grow faster, per capita, than around small ones?

Second registration of P12-NucleationIslandSize, registered by the owner on 2026-12-25.

Premise tested: **M-Nucleation** (P2.Afforestation, P2.Restoration). A planted cluster of n trees has
establishment free energy G = -dmu*n + a*sigma*n^(2/3), so clusters below n* shrink and clusters above
grow.

## Why a second registration
P6-NucleationIslandSize and P12-NucleationIslandSize both returned NOT_ESTIMABLE. Their frozen code
looked for a column named `Treat`, the name in the dataset's ReadMe. The published file calls it `Trt`.
No site was analysed either time, so neither verdict says anything about the premise.

## What was known when this plan was written
- **Column names only.** The header (Site, Trt, Isz, FQ, Species, Tag#, Disp, Sd/Rs, Surv07 to Surv13 and
  the measurement columns) is quoted in the notes of runs/2026-11-26_P6 and runs/2026-12-12_P29a49020653945.
- **No counts by site or island size.** The person and tool writing this plan did not open the data rows.
  The file itself is already in this public record, under runs/2026-12-12_P29a49010241305/data/ and
  runs/2026-12-12_P29a49020653945/data/. The P6 run's notes say its author looked at the first rows.
- **A related published result.** The abstract of Zahawi et al. 2013 (doi:10.1111/1365-2664.12014) reports
  denser animal-dispersed recruits in large islands (0.80 per m2) than in small ones (0.28 per m2). This
  plan tests growth over time, not density, but the two are related. The test is not fully blind.

## Hypothesis
Within sites, the per-capita net change of the live woody recruit pool from the first to the last survey
is larger in large (12x12 m) planted islands than in small (4x4 m) islands.

## Data
Zahawi, Holl, Cole & Reid tree recruit data 2007-2013, Coto Brus, Costa Rica, CC0, Zenodo record 4731126
(doi:10.7291/D11681): `data/tree_recruits-2007-2013.csv` from
https://zenodo.org/api/records/4731126/files/tree_recruits-2007-2013.csv/content.

## Analysis (code/test_nucleation.py, standard library)
1. Keep rows with treatment I and island size S, M or L. Drop edge-buffer rows (FQ = LTB), which were
   sampled only from 2013.
2. For each site and size, count recruits alive (survival code n, 1, c or tpm) in the first and last survey
   year. Quadrats are fixed, so area cancels.
3. Per-capita net growth g = ln((alive_last + 0.5)/(alive_first + 0.5)).
4. For sites with both S and L islands, D = g_L - g_S. Exact one-sided Wilcoxon signed-rank tests of
   median D > 0 and of median D < 0.

## Decision rule (fixed now)
- NOT_ESTIMABLE: fewer than 6 sites with both sizes, or the file cannot be parsed.
- SUPPORTED: median D > 0 and one-sided p < 0.05.
- CONTRADICTED: median D < 0 and one-sided p < 0.05 in the opposite direction.
- NOT_SUPPORTED: anything else.

## Changes from the first registration
1. The treatment column may be headed `Treat` or `Trt`.
2. Edge-buffer rows are dropped explicitly.
3. CONTRADICTED needs a significant result in the opposite direction. The first plan called any median at or
   below zero a contradiction, which chance alone would produce about half the time.

## What each verdict would mean
- **SUPPORTED** is consistent with the premise. It does not single it out: birds visit larger islands more,
  for reasons the premise does not model.
- **CONTRADICTED** is evidence against the premise at these sites.
- **No verdict here tests the critical size n\***, the 2/3 power, or any planting size a Viridis tool
  recommends. That needs a separate study.

## Limitations
- The recruit pool stands in for cluster size. Planted trees are not in the file.
- With about eight sites, only a strong and consistent difference can reach p < 0.05.
- One landscape in southern Costa Rica.
- The fixtures used to check the code are made up and say nothing about the field.
