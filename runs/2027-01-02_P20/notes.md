# P20-T003 lab notebook (2027-01-02)

Task: prove sealed P20.BestSingleParcel (sha256 af8daff0…9bfaa, sealed by D-082).
Prior runs: 2027-01-01_P20 (T002, proved CoverageSubmodular), 2026-12-31_P20 (T001, proposals).
No Aristotle projects pending in either prior notebook.

## Log
- Read sealed module, README, STATEMENT_PROPOSAL, prior notes/paper.
- Wrote out/proofs/P20.BestSingleParcel.lean using the route noted by T002:
  `Finset.exists_max_image` picks x ∈ A maximising (cover x).card; then
  `Finset.card_biUnion_le` (union ≤ sum of sizes), `Finset.sum_le_sum` (each size ≤ max),
  `Finset.sum_const` + `smul_eq_mul` (sum of a constant = A.card * max).
- viridis-lean-check: PASSED on first attempt (axioms: propext, Classical.choice, Quot.sound).

## Aristotle
None submitted (not needed; proof closed directly).

## Frontier duty (M-IndependentLinks, rests under P6.SerialParallel)
No plan proposed tonight. I opened no outcome data files. I read only repository metadata (Zenodo API
record listings) and abstracts.

What a test must show. The premise says an animal's success on each corridor link is independent
of its success on the others, so route success = product of per-link crossing probabilities.
On a strictly serial route, link j+1 can only be attempted by animals that crossed link j.
So route success = product of *conditional* per-link rates holds by the chain rule in any data set.
A reach-by-reach CJS telemetry analysis therefore cannot contradict it. The premise has
content only when per-link rates are estimated on animals *not* selected by earlier links (paired or
staged releases, or each link tested on a fresh sample) and then compared with end-to-end success
of one cohort. Individual heterogeneity (some animals are better crossers) makes the product of
unselected per-link rates underestimate route success. That would contradict the premise.

Candidates considered:
- Central Valley SRJPE smolt survival model (Delta Stewardship Council draft, Feb 2026): capture
  histories Sac_data.csv / FeaBut_data.csv. These are reach-wise CJS histories of one release, so
  there is no unselected per-reach sample and the chain-rule problem applies. I also found no stable direct URL.
- Lothian & Lucas 2021 (Ecol. Evol., doi:10.1002/ece3.7964; Zenodo 7076199, CC0, CSVs
  Fish_Retrials.csv, Fish_Behav_Telm_Comb.csv, Telemetry_Data.csv). Juvenile brown trout at
  a single fishway, with repeated attempts. The "links" would be repeated attempts at one structure,
  not distinct links. The column schema is documented only in README.xlsx, and I did not open it.
  An analysis could not be written blind to the file layout, so I set this source aside.
- Crawford et al. 2025 (PLOS One, doi:10.1371/journal.pone.0329371; Zenodo 14194951): lab raceway,
  repeated exposure of the same fish. xlsx only, so ruled out. The abstract also already reports
  rising success over days.
- Davies et al. (Can. J. Fish. Aquat. Sci., doi:10.1139/cjfas-2022-0196), twaite shad over successive
  weirs: the abstract already reports that previous passage success raises passage rate (HR 3.58).
  A plan would not be blind, and I found no open data.
Next night: look for a staged or paired-release telemetry design with a directly served CSV (e.g.
Columbia Basin Research DART JSATS release-group survival tables, if the host is allowed). Also look
for road-crossing studies where the same marked animals are observed at several distinct crossing
structures with per-structure attempt and success counts.

## Premise reviews
- P20.CoverageSubmodular: my independent reading found no premise. The module defines coverage as
  the size of a union of given finite sets, proves a set-function inequality, and states that
  species lists are inputs and that no claim is made about any real landscape, survey or reserve.
  This agrees with the 2027-01-01 review (second independent empty list).
- P20.BestSingleParcel (proved tonight): no premise. This is pure pigeonhole on finite sets. The
  module disclaims real-system claims. Equal cost per parcel is a scope choice (budget =
  A.card), not an assertion about nature.

## Paper
out/paper/main.tex extended from the T002 paper. It adds a section on BestSingleParcel (statement, proof,
listing, sanity-check table), a section on how the two results combine toward GreedyGuarantee, a
premise-review section, the M-IndependentLinks frontier duty, and a changelog entry. It compiles cleanly with
latexmk -pdf in a temp copy. New ref: Lothian & Lucas 2021 (doi 10.1002/ece3.7964, confirmed via
web search / PMC8427575).

## Open questions / next steps
- T004 GreedyGuarantee: see run.json next_steps.
- Could a stronger sealed variant name the witness as argmax |cover x|? The proof gives this for free,
  and it is what the greedy analysis uses (greedy's first pick maximises |cover x| over all parcels).
