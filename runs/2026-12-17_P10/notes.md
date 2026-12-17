# P10-T003 lab notebook (2026-12-17)

## Task
Prove sealed `P10.FactorInterval` (sha256 d09edc15...c9a5, sealed by D-030).

## Aristotle
No pending Aristotle projects in prior run notes (P10-T001, P10-T002 submitted none). None submitted tonight.

## Proof
`out/proofs/P10.FactorInterval.lean` — `viridis-lean-check` PASSED on first attempt
(axioms: Classical.choice, Quot.sound, propext). Two helper lemmas:
- `total_mono`: `Finset.sum_le_sum` + `mul_le_mul_of_nonneg_left` (used twice for the bound);
- `total_width`: `← Finset.sum_sub_distrib` + `ring` per term;
- sign of width: `sub_nonneg` of `lo-total ≤ f-total ≤ hi-total` (needs f, i.e. needs the
  admissible set to be non-empty, which the hypotheses give);
- attainment: witnesses `lo` and `hi`, admissibility from `lo i ≤ f i ≤ hi i`.

## Frontier duty (M-Nucleation): no plan proposed
Premise: planted tree clusters follow classical nucleation; clusters below n* shrink, above grow.
- Searched for public outcome data on planted tree islands of different sizes. Best candidate:
  the Holl/Zahawi applied-nucleation experiment, southern Costa Rica (islands 4x4, 8x8, 12x12 m).
  - Zenodo 4731126 (CC0): tree_recruits-2007-2013.csv + ReadMe (Zahawi et al. 2013, JAE,
    doi 10.1111/1365-2664.12014). Measures natural recruits, not island shrinkage/growth, and the
    size effect (more recruits in large islands) is already in the abstract, which I have read.
    A plan on it would not be blind and would not test the shrink/grow threshold. Rejected.
  - Zenodo 5766136 (Kulikowski et al.): recruit survival by treatment, not by island size.
  - Dryad doi:10.5061/dryad.s7h44j1gc (16-18 yr data, island sizes) and canopy-cover dataset
    doi:10.7291/d1k39b: datadryad.org unreachable from sandbox (curl exit 56).
  - Merritt archive (merritt.cdlib.org/m/ucsc_lib_hollzahawi, planted-tree data ark
    m5xs6056): unreachable (curl exit 56).
  - Zenodo API returned HTTP 403 ("unusual traffic") tonight; record page read via WebFetch only.
- I opened no data files.
- Suggestion for a later night: if Dryad/Merritt reachable, an island-level canopy-area change by
  initial island size test (sign change of growth across sizes => SUPPORTED; monotone positive
  growth at all sizes incl. 4x4 => CONTRADICTED), after checking which results are already published.

## Premise review
P10.FactorInterval: no premises (pure interval arithmetic; bounds are user-supplied hypotheses;
module disclaims real-world claims). Empty list counts only when a second run agrees.

## Paper
Extended prior paper: new title/abstract, FactorInterval theorem + proof sketch + listings, interval
worked example ([620,720], width 100) and three negative controls, observation (not formalised)
comparing worst-case half-width sum w_i with quadrature sqrt(sum w_i^2), partition listings moved
to appendix, frontier-duty paragraph, changelog. Added refs: Moore-Kearfott-Cloud 2009
(doi 10.1137/1.9780898717716, confirmed via SIAM page), Zahawi et al. 2013 (doi confirmed via
Wiley/Zenodo). Compiles with latexmk -pdf; build artifacts removed.

## Open questions / next steps
- P10-T004: propose P10.SharedAllocation (context/EXTENSION.md).
- Possible future seal: intermediate values attained; worst-case >= quadrature inequality.
