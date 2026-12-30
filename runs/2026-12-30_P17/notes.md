# P17-T003 lab notebook (2026-12-30)

Task: prove sealed `P17.HarmonicNe` (sha256 0e2d41c6...fdf0cc, sealed by D-079).

Aristotle: the prior runs (2026-12-28, 2026-12-29) submitted no Aristotle jobs, so none were
pending. None were submitted tonight: the hand proof passed `viridis-lean-check` on the second
compile (the first failed only on a wrong lemma name, `div_one_div`, which is not in this Mathlib;
replaced by `div_div_eq_mul_div` + `div_one`).

## Frontier duty: test plan for M-ClassBasinEquivalence (no plan proposed)

Premise (P29.KindSeparatedCover, P29.LikeForLikeCover): standing complexity at one node can be
replaced by gain at another node in the same basin and of no lower condition class, with
ecologically equivalent value.

What a decisive test needs: public outcome data pairing each loss (impact) site with its cover
(compensation) site, with basin and condition class recorded for both, and value measured on a
common scale, ideally before and after.

Searched tonight (search-result summaries only; no outcome file opened):
- Dryad, "paired impact and compensation wetland sites same watershed": nothing pairs impact sites
  with their compensation sites. The closest is a restored-vs-reference tidal marsh dataset from
  the northern Gulf of Mexico (doi:10.5061/dryad.31zcrjdwr). Restored sites were paired a priori
  with reference sites, by preference within the same watershed, and the data are per-plot
  response ratios. It has no condition class, and the reference sites are not loss sites whose
  value was replaced. At best it tests the weaker proxy "restored gain in the same watershed
  reaches reference value". Dryad file downloads also go through an API endpoint that redirects
  to object storage, so the URL may not "serve that file itself" as the plan rules require.
- USACE RIBITS: reports can be exported as CSV through the web UI, and bank ledgers link
  credits to permits. But I found no stable direct-file URL, and no documented field for
  impact-site condition or value at both ends.
- Decision: as on 2026-12-29, I can't name public outcome data that would decide this premise
  and that is served as a plain file. No plan proposed. A future night could (a) confirm whether
  the Dryad tidal-marsh file has a direct, non-redirecting URL and build a proxy test on response
  ratios (e.g. SUPPORTED if the median |ln RR| < 0.2 across metrics with a CI excluding a large
  deficit), stating clearly that it tests only the proxy; or (b) look for state mitigation
  monitoring databases (e.g. California CRAM/EcoAtlas exports) that score impact and mitigation
  sites on the same scale.

## Main task: proof (done)

- `out/proofs/P17.HarmonicNe.lean`. `viridis-lean-check` result: `PASSED`, axioms
  `Classical.choice, Quot.sound, propext`.
- Structure:
  - `recip_sum_pos`: `0 < ∑ 1/N i` from `Finset.sum_pos` (Fin t is nonempty since t ≥ 1).
  - `part1`: `le_div_iff₀`, `mul_sum`; each term `m * (1/N i) = m / N i ≤ 1` by `div_le_one`.
    This needs no case split on the sign of m.
  - `part2`: Cauchy–Schwarz `Finset.sum_mul_sq_le_sq_mul_sq` with f = √N, g = 1/√N, so
    t² ≤ (∑N)(∑1/N); then `div_le_div_iff₀` and `nlinarith`.
  - `part3`: `single_le_sum` gives 1/N j ≤ ∑ 1/N i; `div_le_div_of_nonneg_left`; t/(1/N j) = t N j.
- Observations: part 1 and part 3 need only N i > 0 and t ≥ 1. Part 3 is weak by design (factor t).
  The sharper bound is ne ≤ t·min N, with ne → t·N_j as the other sizes grow. The sanity case
  (1000,1000,10) gives 29.4 against the cap 30.

## Premise review

- P17.HarmonicNe: the module says it makes no claim about real populations. But it is read as
  "the effective size of a multi-generation period is the harmonic mean of per-generation
  sizes", which is a modelling premise (Wright 1931). I list `M-HarmonicMeanNe`, kind modelling.
  Over a period the field's long-run inbreeding/drift rate is that of a constant population at
  the harmonic mean. This holds only approximately (to first order in 1/N), with discrete,
  non-overlapping generations and no migration or selection. Following "when unsure, list".

## Next steps

1. P17-T004: propose P17.SeedMix (concavity of 1 − Σ p_a² under mixing; link P14.SimpsonBounds).
   Search the composite/admixture provenancing literature and credit it.
2. A possible future statement: the exact link between the product form of HeterozygosityDecay
   and the harmonic mean (∏(1 − 1/(2N_i)) vs (1 − 1/(2 Ne))^t, to first order).
3. Frontier: as above.
