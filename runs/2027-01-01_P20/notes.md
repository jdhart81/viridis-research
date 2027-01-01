# P20-T002 lab notebook (2027-01-01)

Task: prove sealed P20.CoverageSubmodular (sha256 ff86a94a…bc3b, sealed by D-081).
Prior runs: 2026-12-31_P20 (T001, proposals). No Aristotle projects pending from it.

## Log
- Read sealed module, README, STATEMENT_PROPOSAL, prior notes/paper.
- Wrote out/proofs/P20.CoverageSubmodular.lean following the T001 hint:
  inclusion–exclusion (`Finset.card_union_add_card_inter`) on `cover x ∪ U_A`, with
  `Finset.biUnion_insert`; overlap monotone via `Finset.inter_subset_inter_left` and
  `Finset.biUnion_subset_biUnion_of_subset_left`; close with `omega` (casts to ℤ handled by omega).
- viridis-lean-check: PASSED on first attempt (axioms: propext, Classical.choice, Quot.sound).

## Aristotle
None submitted (not needed; proof closed directly).

## Frontier duty (M-BackwardSAR)
No plan proposed tonight. I looked for island or remnant systems that combine area, time since
isolation and species richness. A test could use the premise's "regardless of time since loss"
clause: regress log richness on log area and time since isolation, and take a clearly nonzero
time coefficient as contradiction. I found two candidates:
- Itescu et al. 2020 (Global Ecol. Biogeogr., doi:10.1111/geb.13024): Aegean land-bridge islands,
  richness for 15 taxa, area and time since isolation. The data are on Zenodo record 4122429 (CC0),
  but only as `Appendix_2_data_table.xlsx`. Plan outcome inputs must be directly served
  .csv/.tsv/.json/.txt files, so this source is ruled out.
- Jones et al. 2016 (Biol. Conserv., reservoir land-bridge islands, richness with time since
  isolation and area). The compiled database is in journal supplementary material. I found no directly served CSV on
  an allowed host.
A further problem is that both abstracts already report that time since isolation (or extinction
debt) matters. A plan fixed now would not be blind to the direction of the result. I opened
no data files.
Next night: look for a CSV mirror (GitHub raw, or a Zenodo CSV) of reservoir-island richness with
isolation dates, ideally with mainland control plots to give the pre-loss curve.

## Paper
out/paper/main.tex extended from the T001 paper (title, abstract, proof section, listing, frontier duty,
changelog). Compiles cleanly with latexmk -pdf in a temp copy (no undefined refs, no overfull boxes).
New refs confirmed via web search / Crossref: Itescu et al. 2020 (doi 10.1111/geb.13024),
Jones et al. 2016 (doi 10.1016/j.biocon.2016.04.036).

## Premise review
P20.CoverageSubmodular: listed no premises (module is pure finite-set mathematics and disclaims real-system
claims). Empty list counts only if a second run agrees independently.

## Open questions / next steps
- T003 BestSingleParcel: Finset.exists_max_image, Finset.card_biUnion_le, Finset.sum_le_card_nsmul.
- T004 GreedyGuarantee: submodularity in this form (A ⊆ B, single x) suffices for the standard argument;
  an iterated form (gain of a set T over B ≤ sum of single gains) will be a useful helper lemma.
