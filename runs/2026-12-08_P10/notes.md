# P10-T002 lab notebook (2026-12-08)

## Task
Prove sealed `P10.InventoryPartition` (sha256 84bb6f0f...931ff, sealed by D-029).

## Aristotle
No pending Aristotle projects in prior run notes (P10-T001 submitted none). None submitted tonight.

## Proof
`out/proofs/P10.InventoryPartition.lean` — `viridis-lean-check` PASSED on first attempt
(axioms: propext, Classical.choice, Quot.sound). Five helper lemmas:
- scope partition: `Finset.sum_fiberwise_of_maps_to` with `g := scope`, `t := univ`;
- additivity: `Finset.sum_union`;
- sign: `Finset.sum_nonneg` + `mul_nonneg`;
- monotonicity: `Finset.sum_le_sum` + `mul_le_mul_of_nonneg_left`;
- unit scaling: `Finset.mul_sum` + `ring` per term.

## Frontier duty (M-LevinsMeanField): plan proposed
Plan `out/plans/P10-LevinsHydrillaDistance/` (proposed after the proof, which took minutes).
- Search: WebSearch for Glanville fritillary occupancy data found Dryad datasets, but the proxy
  refuses datadryad.org, and the Zenodo mirror of Schulz et al. (record 4987060) is a single
  .zip (not allowed). Zenodo API search for metapopulation occupancy turned up candidates:
  Arvicola water vole (4984121, single CSV, columns unknown), Paramecium experimental networks
  (5784854; abstract already reports degree effect on extinction; lab system), Hydrilla rock
  pools (11403781, CC0, plain CSVs with a README giving every column).
- Chose Hydrilla: field system, per-survey occupancy plus `Dist_hyd_m` (distance to nearest
  occupied pool), so the global-dispersal clause can be tested directly with round fixed
  effects. I read only the record metadata/abstract and README.md (and the Paramecium README);
  I did NOT open All_Data.csv or any other data file. HEAD request confirmed the content URL
  serves the CSV directly (text/plain, 370002 bytes).
- Decision rule: LRT p<0.01 and OR per tenfold distance outside [2/3, 3/2] -> CONTRADICTED;
  95% CI of beta inside (ln 2/3, ln 3/2) -> SUPPORTED; else NOT_SUPPORTED; <200 trials or <30
  colonisations or fit failure -> NOT_ESTIMABLE.
- Fixtures (seeded simulation, generator kept outside out/): supported fixture (1200 pools x 15
  surveys, colonisation 0.8*p) -> SUPPORTED (beta CI [0.023, 0.388]; note the CI just excludes
  0, a chance positive slope that is still inside the equivalence band); contradicted fixture
  (exp(-d/15) decay) -> CONTRADICTED. A first supported fixture with 400 pools was
  underpowered (NOT_SUPPORTED) and was enlarged.
- Weaknesses: imperfect detection (false absences), flood-borne dispersal, tests only the
  global-dispersal clause. Stdlib-only Python (no numpy in sandbox).

## Premise review
P10.InventoryPartition: no premises (pure arithmetic about its own definitions; module disclaims
real-world claims). Empty list counts only when a second run agrees.

## Open questions / next steps
- P10-T003: prove P10.FactorInterval (sum_le_sum, sum_sub_distrib, witnesses lo, hi).
- P10-T004 after both proofs: propose P10.SharedAllocation.
