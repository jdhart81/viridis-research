# P29-T004 lab notebook (2026-12-13)

Task: propose `P29.RedundancyBounds` (rung extension), per context/STATEMENT_PROPOSAL.md "Next rung".
Prior runs: T001 (proposals), T002 (StandingRatchet PASSED, certified), T003 (LikeForLikeCover PASSED, certified).

Aristotle: prior notes list no submitted projects, so none were pending. None were submitted
tonight because none were needed (this is a proposal task).

## Frontier duty (M-Nucleation test plan): no plan proposed

I searched for public outcome data that this project has not opened and that could decide
M-Nucleation: a critical planted-cluster size below which clusters shrink and above which they
grow. Findings:

- **Zahawi et al. 2013, tree_recruits-2007-2013.csv** (Zenodo 4731126 / Dryad 10.7291/D11681).
  This is the only public file I found that is resolved by planted-island size (`Isz`).
  - It is already the outcome file of registered plan P12-NucleationIslandSize.
  - Three earlier P29 runs downloaded it (sha256 b35a35bb...d861f) and read its header.
  - Its island-size result is published (recruit density higher in large than small islands).
  - So it is not "data you have not opened", and a new plan on it would not be blind.
  - The right fix is for the plan owner to re-register P12 with a `Trt` alias.
- **Kulikowski et al. 2022, recruits_all.csv / DBH_all.csv** (Zenodo 5766136, Dryad 10.7291/D1H10M).
  - I read only the README (metadata).
  - Its columns are Site, YP, Trt (C/I/P), FQ (subplot), HQ (quadrat), species, Surv/ht/DBH by
    year, succ_stage, time1, time2, event.
  - There is no island-size code, so it cannot separate sub- and super-critical clusters.
- **Holl et al. canopy cover 2019** (Zenodo 4731096). It is one 926-byte CSV, apparently at plot
  level. I did not open it, and it is not island-size resolved per its record page.
- **Dryad** pages were refused by the proxy.
- Recruit density inside islands tests only a weak consequence of nucleation, not shrink-vs-grow
  of the planted cluster itself.

Conclusion: no public, unopened, island-size-resolved outcome data was found that can decide
M-Nucleation. No plan was proposed, and the premise stays untested.

## Main task: what was done

1. Read the README, STATEMENT_PROPOSAL.md, the sealed P29 modules, prior notes, certifications
   and the T003 paper.
2. Literature search on similarity-sensitive diversity, all confirmed via web search:
   - Leinster & Cobbold 2012 (Ecology 93:477, doi 10.1890/10-2402.1). Properties: identical
     species, monotonicity in similarity, naive-model bound, Z=I gives Hill numbers. The full
     text (Edinburgh pure / maths.ed.ac.uk) was blocked by the proxy, so the properties were
     confirmed via the landing page and secondary listings.
   - Weitzman 1992 (QJE 107:363, doi 10.2307/2118476).
   - Solow & Polasky 1994 (EES 1:95, doi 10.1007/BF02426650).
   - Rao 1982 (TPB 21:24, doi 10.1016/0040-5809(82)90004-1).
   - Leinster & Meckes 2016 (Entropy 18:88, doi 10.3390/e18030088).

   Verdict: parts (a), (c) and (d) are analogues of published LC properties, and (b), (e) mirror
   Weitzman's nonnegative increments. They are not formally implied, because the measure is an
   absolute, order-dependent, nearest-predecessor total. This is not new mathematics, and the
   rationale says so.
3. Wrote `proposals/P29.RedundancyBounds.lean`.
   - Definitions are generic over `[Ring α] [LinearOrder α]`: maxPrev (running max from 0),
     novelty, and distinct = Finset.range sum.
   - The Statement is over ℝ with parts (a) to (d) from the spec plus (e), "appending at the end
     never lowers the total".
   - Sanity checks are over ℚ.
     - Plain `decide` gets STUCK on Rat arithmetic (elaborator whnf).
     - `decide +kernel` works. It is not on the forbidden list; only `decide +native` is.
     - Witnesses, 3 negative controls (no-copy, k<0, s>1) and the insertion counterexample
       (6 -> 2 for compositionally impossible data).
   - Compiles silently in about 20 s.
4. Scratch check (in /tmp, NOT submitted, NOT claimed): the full Statement has a short Lean proof
   using maxPrev bounds, Finset.sum_le_sum and sum_range_succ. So the proposal is not false.
5. Probes: simp, aesop, omega, decide, norm_num, simp_all, tauto, trivial, linarith and rfl all
   fail on Statement.
6. Wrote the rationale `proposals/P29.RedundancyBounds.md`. It covers the meaning, every
   hypothesis, the literature, what is not settled (insertion is open), the controls, and that
   the measure is a diagnostic only.
7. Paper:
   - Extended the T003 paper. New title and abstract.
   - Added a summary of the T002 ratchet proof, the redundancy section with a listing, a table
     of checks and the open question, related work, the frontier-duty paragraph, limitations,
     reproducibility and changelog.
   - Added 5 bib entries with DOIs.
   - Compiles with latexmk in a scratch copy.
8. Premise review: a second independent review of P29.StandingRatchet with an empty premise
   list. Its module states it makes no claim about real systems; the T002 review is pending
   concurrence (PV5).

## Open questions

- Insertion monotonicity for composition-derived similarities, e.g. s = Jaccard or
  1 - Bray-Curtis between compositions. Is distinct(order with C inserted) >= distinct(order
  without C)? For a symmetric similarity with a metric-like dissimilarity, a proof or a
  counterexample is a natural next rung.
- Order dependence: bound the gap between orders, or relate it to Weitzman's value (max over
  orders).

## Next steps

- If sealed: a proof task for P29.RedundancyBounds. The scratch route is maxPrev_nonneg,
  maxPrev_le_one, le_maxPrev, maxPrev_zero, then novelty in [0,1], then term-wise sums.
- P12 plan owner: re-register P12-NucleationIslandSize with a `Trt` header alias.
