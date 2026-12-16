# P7-T003 lab notebook (2026-12-16)

Task: prove sealed statement P7.SpeciesArea (sha256 44799264...90f8, sealed by D-028).
Prior runs: 2026-11-28_P7 (P7-T002, HabitatThreshold proved), 2026-11-27_P7 (P7-T001, proposals).
Aristotle: no projects pending from prior runs (checked both notes); none submitted tonight.

## Main task
- Wrote out/proofs/P7.SpeciesArea.lean with four helper lemmas, one per part, following the
  hints in the P7-T002 next_steps:
  - part 1: Real.rpow_le_one for the upper bound; a = a^1 <= a^z by
    Real.rpow_le_rpow_of_exponent_ge' (base in [0,1], exponent 0 <= z <= 1).
  - part 2: a = a^1 < a^z by Real.rpow_lt_rpow_of_exponent_gt (0 < a < 1, z < 1).
  - part 3: Real.rpow_le_rpow.
  - part 4: (s^(1/z))^z = s^((1/z)*z) by Real.rpow_mul (needs s >= 0), then one_div_mul_cancel;
    s^(1/z) <= s^1 by Real.rpow_le_rpow_of_exponent_ge' with 1 <= 1/z from le_div_iff0.
- `viridis-lean-check out/proofs/P7.SpeciesArea.lean P7.SpeciesArea`: PASSED (preview),
  axioms Classical.choice, Quot.sound, propext. First attempt.
- Observations on hypotheses: part 2 does not use 0 < z (the rpow lemma holds for any z < 1,
  including z <= 0); part 3 uses only 0 < z (z <= 1 is unused); part 4's identity
  (s^(1/z))^z = s uses only z != 0 and s >= 0; the bound s^(1/z) <= s uses z <= 1.

## Paper
- Extended the P7-T002 paper (paper/main.tex) to cover both statements; retitled. Added species-
  area background (Arrhenius 1921; Tilman et al. 1994 extinction debt, doi 10.1038/371065a0;
  He & Hubbell 2011 backward-SAR critique, doi 10.1038/nature09985; both confirmed by web
  search), formal development, z = 1/2 worked example table, hypothesis-use observations,
  premise review. Added Holl et al. 2020 (doi 10.1111/1365-2664.13684) for the frontier note.
- Compiles with latexmk -pdf (checked in a temp dir; a few small overfull boxes only).
- LaTeX gotcha: listings `literate` needs entries for every Unicode glyph in the Lean file;
  added ₀, ∞ and ← tonight.

## Premise review (P7.SpeciesArea)
- E-PowerLawSAR (empirical): S = k A^z with one z in (0,1] over the range of areas.
- M-BackwardSAR (modelling): species persisting in a remnant of area aA = S(aA), regardless of
  configuration, identity of species, or time since loss (i.e. no extinction debt).

## Frontier duty: M-Nucleation
No test plan proposed tonight. Checked (metadata/search snippets only, no data file opened):
- Zenodo 4731096, "Canopy cover data from: Applied nucleation facilitates tropical forest
  recovery" (Holl et al. 2020, DOI 10.7291/D1K39B): files canopy_cover_2019_.csv (926 bytes)
  and a ReadMe. One year (2019) and, at that size, plot-level summaries for ~15 sites, not
  per-island areas. Cannot locate a sign change in island growth at a critical size.
- holl-lab.com Islas Project page: proxy refused.
- Search snippets mention the Merritt archive merritt.cdlib.org/m/ucsc_lib_hollzahawi
  (Holl & Zahawi 2020 long-term data). Not checked; may hold per-island data. Next lead.
- Search snippets (Zahawi et al. 2013): islands expanded mainly by crown growth of planted trees
  and recruitment drops sharply outside islands; a ~100 m2 minimum effective island size is
  reported for seed rain/recruitment. That is suggestive of a threshold but is not size-over-
  time data per island, so it does not let us write a plan that can come out CONTRADICTED.

## Aristotle
None submitted; none pending.

## Next steps
See run.json next_steps.
