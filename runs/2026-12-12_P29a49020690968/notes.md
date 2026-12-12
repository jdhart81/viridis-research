# P29-T003 lab notebook (2026-12-12)

Task: prove sealed `P29.LikeForLikeCover` (sha256 317d16f0...3178).
Prior runs: P29-T001 (proposals). Aristotle: no pending projects in prior notes; none submitted
tonight (not needed). Sealed statements are byte-identical to the T001 proposals (diff checked).

## What was done
1. Read the sealed module, README, prior notes/paper, and the list of lemmas in
   context/StandingLedger.lean (did not copy; wrote the proof afresh for Mathlib).
2. Proof structure (out/proofs/P29.LikeForLikeCover.lean):
   - pair_conservation, no_overspend, no_overcover: unfold applyCover; split_ifs; omega.
   - attempt_static: attempt preserves cls/basin/repl of every node.
   - attempt_cover: if attempt changes node j's cover then t.2.1 = j, t.1 != j, coverOK holds.
   - like_for_like, irreversible: induction on ts generalising L, transporting hypotheses with
     attempt_static, contradiction via attempt_cover.
   - sum_upd: for i < n, sum f(upd L i a) + f(L i) = sum f(L) + f a (Finset.add_sum_erase).
   - attempt_double_entry: 4 uses of sum_upd + pair_conservation, omega; double_entry by induction.
3. First check failed on 3 goal-shape issues (simp -> simp_all for an impossible case ¬ j = j;
   `if_pos rfl` -> `if_true`; `dsimp only` to beta-reduce lambdas before omega). Second check:
   `viridis-lean-check ... P29.LikeForLikeCover` -> PASSED, axioms propext, Classical.choice,
   Quot.sound. ~15 s.
4. Registered plan P12-NucleationIslandSize (first in queue): copied code unchanged (sha256
   ac63823f... matches REGISTRATION), downloaded data/tree_recruits-2007-2013.csv from the
   registered Zenodo URL, sha256 b35a35bb...d861f (same as T001's download). Ran from out/ with
   empty results/: NOT_ESTIMABLE, "no header row with Site, Treat, Isz" (file header uses `Trt`).
   Re-run byte-identical. Analysis not changed. Same defect as T001 noted; plan needs
   re-registration by its owner with a Trt alias. Re-running it on future nights is pointless
   until then.
5. References re-confirmed by web search (Ekins et al. 2003, Daly & Farley 2011, mathlib 2020,
   Zahawi et al. 2013).
6. Paper extended from T001's main.tex: new title/abstract, proof section with listings,
   results, limitations, changelog. Compiles with latexmk.

## Premise review
- One modelling premise listed (M-ClassBasinEquivalence): the statement is pure bookkeeping
  about its own definitions, but its use as "like for like" ties it to ecological equivalence
  via class+basin. Listed rather than left empty, per "when unsure, list the premise".

## Open questions
- Part 2 is one-step only; an over-history version (invariants out <= gain - reserve and
  cover <= shortfall preserved by attempts) would be a natural strengthening. Note: across an
  attempt the *source's* cover/shortfall and the *target's* out are unchanged, so it should follow
  directly.

## Next steps
- P29-T002: prove P29.StandingRatchet (route: listMin_le_of_mem, take/window lemmas, step_ok
  invariant w <= h, induction over readings).
- P29-T004 (after T002): propose P29.RedundancyBounds.
