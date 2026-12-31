# P20-T001 lab notebook (2026-12-31)

Task: propose P20.CoverageSubmodular and P20.BestSingleParcel.
Prior runs: none. No pending Aristotle projects.

## Log
- Read README.md, STATEMENT_PROPOSAL.md, sealed P13.ProportionalShare for style.
- Drafted out/proposals/P20.CoverageSubmodular.lean and P20.BestSingleParcel.lean. Both compile with
  `lean` (about 10 s each); all sanity checks and negative controls are closed by `decide`.
  Sanity examples use `Fin` types so `decide` evaluates the Finset unions.
- Design choices: CoverageSubmodular states the gains in ℤ (casts) to avoid truncated ℕ subtraction;
  it needs `DecidableEq α` (for `insert`) in addition to the specified `DecidableEq β`.
  BestSingleParcel is division-free: `U ≤ k * |cover x|`.
- Hand checks from STATEMENT_PROPOSAL.md both hold (see rationale files).
- As an extra check that neither statement is mis-specified, I wrote short private proofs in a
  scratch file outside out/ (/tmp/scratch). They compiled with plain `lean`, but I did not run them
  through viridis-lean-check, did not submit them, and do not claim them.
  Hints for T002/T003: submodularity via `Finset.card_union_add_card_inter` plus
  `Finset.inter_subset_inter_left` and `omega`; best parcel via `Finset.exists_max_image`,
  `Finset.card_biUnion_le` and `Finset.sum_le_sum`.
- Probes: I expect simple tactics (simp, decide, omega) not to close either Statement, because
  both quantify over arbitrary types and need a cardinality argument. I did not run aesop.

## Frontier duty (M-BackwardSAR)
No plan proposed tonight. To test the premise you need, for real remnants, (i) the species count
the pre-loss species–area curve predicts at the remnant area, and (ii) the number of species that
persist in the whole remnant after a known time. The best public candidate I found is FragSAD
(Chase et al. 2019, Ecology, doi:10.1002/ecy.2861; Dryad doi:10.5061/dryad.595718c). It records
species abundances in effort-standardized samples within fragments. Those are not whole-remnant
counts, and FragSAD has no pre-loss curve and no time since loss. Sample richness inside a fragment
is not the quantity S(aA) refers to, so it cannot decide the premise. The proxy also refused
datadryad.org, so the outcome file cannot be served from an allowed host. I did not open any outcome
data. Candidates for a later night: land-bridge island systems with a dated flooding and mainland
plots, such as Thousand Island Lake, if one exists as a directly served CSV on an allowed host.

## Aristotle
None submitted (proposal task; no proofs to claim).

## Probes
In /tmp/scratch I applied each of simp, decide, aesop, omega, norm_num, tauto, trivial and exact? to
each Statement after `unfold Statement`. All failed: the errors were genuine unsolved goals
(aesop: "failed to prove the goal after exhaustive search").

## Paper
out/paper/main.tex compiles cleanly with latexmk -pdf (no undefined refs, no overfull boxes). Build
artefacts were removed from out/. References were confirmed by web search: Nemhauser et al. 1978
(doi 10.1007/BF01588971), Margules & Pressey 2000 (doi 10.1038/35012251), Moilanen et al. (eds) 2009
(OUP, ISBN 9780199547760), and Chase et al. 2019 (doi 10.1002/ecy.2861).

## Open questions / next steps
- Sealer: should `DecidableEq α` stay in CoverageSubmodular? It is needed for `insert`. An
  alternative is `Classical` decidability, but the explicit instance is simpler for provers.
- T004 (GreedyGuarantee) will need a residual-coverage form. Submodularity as stated, with A ⊆ B
  and a single x, is enough for the standard argument.
