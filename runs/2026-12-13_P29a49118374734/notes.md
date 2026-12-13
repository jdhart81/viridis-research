# P29-T005 lab notebook (2026-12-13)

Task: propose `P29.KindSeparatedCover` (third rung). The spec is "Third rung" in
context/STATEMENT_PROPOSAL.md.

Prior runs:
- T001 proposed the first two statements.
- T002 proved StandingRatchet; it PASSED.
- T003 proved LikeForLikeCover; it PASSED.
- T004 proposed RedundancyBounds.

Aristotle: the notes of all three prior runs list no submitted projects, so none were pending.
None were submitted tonight because this is a proposal task.

## Frontier duty (M-Nucleation): no plan proposed

I repeated a web search for island-size-resolved applied-nucleation data. It returned the same
sources that T004 examined:
- the Zahawi 2013 Dryad/Zenodo recruit file:
  - it was already downloaded by earlier P29 runs;
  - it is the outcome file of the registered plan P12-NucleationIslandSize;
  - its island-size result is published.
- the Kulikowski et al. 2022 demography files, which have no island-size code;
- a seed-rain dataset (NSF PAR 10677798), which is about seed input, not whether clusters shrink
  or grow.

Dryad itself is blocked by the proxy. No public outcome data that is unopened and can decide
M-Nucleation was found, so no plan was proposed and the premise stays untested.

## Main task: what was done

1. Read the README, STATEMENT_PROPOSAL.md, the sealed P29.LikeForLikeCover, the source rule L5 in
   context/StandingLedger.lean (`economic_cannot_cover_ecological`, `like_for_like_forever`), and
   the prior notes and paper.
2. Checked the two "check before proposing" notes by hand:
   - **Statics.** `applyCover` writes only `s.out` and `d.cover`, and `upd` swaps whole accounts.
     So kind, cls, basin and repl are unchanged by an attempt (this gives part 3), and part 2's
     hypothesis carries through the induction.
   - **Part 2.** An attempt into j has source j (ignored) or a source i ≠ j. If i is economic, the
     kind disjunct `d.kind ≠ 0 ∨ s.kind = 0` fails, because d.kind = 0 and s.kind ≠ 0. If i has
     a lower class, `d.cls ≤ s.cls` fails. If i is in another basin, the basin equality fails.
     In every case coverOK is false.
3. Wrote `proposals/P29.KindSeparatedCover.lean`:
   - It imports only Mathlib, and every definition is in its own namespace.
   - Acct is the sealed record plus `kind` (placed after `repl`).
   - The kind condition is the leading disjunction in coverOK.
   - The Statement has 4 parts, exactly as specified.
4. Added these checks, all closed by `decide`:
   - the 4 spec checks: eco→eco (40,40), econ→eco refused (0,0), eco→econ (40,40) and
     econ→econ (40,40);
   - kind code 7 refused against an ecological target;
   - a 3-node history covering parts 2, 3 and 4;
   - a negative control for part 2 (node 0 made ecological: cover 0→40).

   The negative control for part 1 is the eco→econ check, described in the docstring and the
   rationale.
5. Fixed one first-draft error. In my history example, the attempt (1,0,30) was refused because
   node 0 had class 5 and node 1 class 3, which fails `d.cls ≤ s.cls`. I set node 0 to class 3;
   it is still economic, so part 2's hypothesis still holds through kind. The module now compiles
   silently in about 20 s.
6. Wrote a scratch proof in /tmp, adapted from the T003 proof. It is NOT in out/ and NOT
   claimed. The whole Statement compiles, with lint warnings only, so the proposal is not false.
7. Probes on Statement: simp, aesop, omega, decide, norm_num, simp_all, tauto, trivial, linarith
   and rfl were each tried, and all fail.
8. Checked the file for forbidden tokens: none.
9. Wrote the rationale `.md`. It covers:
   - every hypothesis;
   - that the rule is one-directional by design;
   - what the statement does not settle (kind is an input, re-coding or splitting by the ledger
     keeper, the coarse equivalence, no outcome claim);
   - credit to viridis-eco-funding 0.4.0 rule L5.
10. Extended the paper:
    - new title and abstract;
    - an intro paragraph;
    - related work: Neumayer 2013 and Bull et al. 2013, both confirmed by web search, with the
      Bull DOI; I found no DOI for Neumayer, so none is given;
    - a new section (sec:kind) with a listing and a table;
    - frontier duty, limitations, reproducibility and changelog.

    It compiles with latexmk in a scratch copy, with no undefined references.
11. Premise review: an independent review of P29.LikeForLikeCover. It reuses the id and text of
    M-ClassBasinEquivalence.

## Open questions
- Should part 2 also cover irreversibles, combining the kind rule with `H < repl`? This is not
  needed, because the sealed part 4 already covers that for the kind-less rule. But it does not
  transfer automatically to the new coverOK.
- Re-coding or splitting accounts is outside the model. A future rung could model the ledger
  keeper's operations.

## Next steps
- P29-T006: prove the statement along the scratch route. Extend `attempt_static` with kind;
  prove part 1 by `unfold applyCover; rw [if_neg]` and refuting the disjunct; prove part 2 by
  induction with a 3-way case split; part 4 is T003 verbatim.
