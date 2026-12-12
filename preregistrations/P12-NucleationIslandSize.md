# P12-NucleationIslandSize: does the woody cluster around planted tree islands grow faster, per capita, in large islands than in small ones?

Premise tested: **M-Nucleation** (P2.Afforestation, P2.Restoration). A planted cluster of n trees
has establishment free energy G = -dmu*n + a*sigma*n^(2/3), so clusters below n* shrink and
clusters above grow.

## What the premise predicts here
Under G(n) the per-tree drive to grow is -dG/dn = dmu - (2/3)*a*sigma*n^(-1/3), which increases
with cluster size n for any positive dmu, a, sigma. Wherever the threshold n* lies, larger planted
clusters must have a per-capita growth at least as high as smaller clusters on the same land.
Planted islands of 16, 64 and 144 m2 at the same site and planting density differ in n by a
factor of 9 between small and large.

## Hypothesis
Within sites, the per-capita net change of the woody recruit pool in large (12x12 m) planted
islands exceeds that in small (4x4 m) islands.

## Data (outcome, not opened when this plan was written)
Zahawi, Holl, Cole & Reid tree recruit data 2007-2013, Coto Brus, Costa Rica, CC0
(Dryad doi:10.7291/D11681, mirrored as Zenodo record 4731126):
`data/tree_recruits-2007-2013.csv` from
https://zenodo.org/api/records/4731126/files/tree_recruits-2007-2013.csv/content.
Only the Zenodo record metadata and the ReadMe (column definitions) were read. Background:
Zahawi et al. 2013, J. Appl. Ecol. 50:88-96, doi:10.1111/1365-2664.12014, which reported higher
recruit *density* in large islands; this plan tests the *change over time* in fixed quadrats, a
quantity that paper did not report as far as I know.

## Analysis (code/test_nucleation.py, standard library)
1. Keep rows with Treat = I and Isz in {S, M, L}. (Island-treatment quadrats include the island
   and, per the ReadMe, adjacent unplanted area; expansion into that area counts as cluster growth.)
2. For each site and size, count recruits alive (survival code n, 1, c or tpm) in the first and
   last survival year present (expected 2007 and 2013). Quadrats are fixed, so area cancels.
3. Per-capita net growth g = ln((alive_last + 0.5)/(alive_first + 0.5)).
4. For sites with both S and L islands, D = g_L - g_S. Exact one-sided Wilcoxon signed-rank test
   of median D > 0.

## Decision rule (fixed now)
- NOT_ESTIMABLE: fewer than 6 sites with both small and large islands, or the file cannot be
  parsed (no Site/Treat/Isz header or fewer than two survival-year columns).
- CONTRADICTED: median D <= 0 (large islands grow no faster per capita than small ones, or slower).
- SUPPORTED: median D > 0 and one-sided Wilcoxon p < 0.05.
- NOT_SUPPORTED: median D > 0 but p >= 0.05.

## What would contradict the premise
Small islands gaining recruits per capita as fast as or faster than large islands at the same
sites. Under the nucleation free energy a larger cluster always has the stronger per-capita drive.

## Limitations
- The recruit pool is a proxy for cluster size. Planted trees are not in this file, and the
  premise concerns the whole cluster.
- Recruitment also depends on bird visitation, which scales with island size for reasons outside
  the nucleation free energy (perch attraction). So SUPPORTED is consistent with nucleation but
  does not single it out. CONTRADICTED is the informative outcome.
- The test checks the size ordering the premise implies, not the functional form n^(2/3) or the
  value of n*.
- Fixtures are made up and say nothing about the field.
