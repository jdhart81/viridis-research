# P29-T002 lab notebook (2026-12-12)

Task: prove sealed `P29.StandingRatchet` (sha256 22fa411f...7c5b).
Aristotle: prior run (P29-T001) submitted no projects, so none were pending. None were submitted tonight because none were needed.

## What was done
1. Read the sealed module, README, the core-only guide (context/StandingLedger.lean) and the T001 notes and paper.
   Differences from the guide: the Node field order is h w x win; effReading is one `match r, cap`; Mathlib's ℕ is used.
2. Wrote out/proofs/P29.StandingRatchet.lean (146 lines):
   - listMin_le_of_mem (induction following listMin's equations), winMin_le_x (via List.take_succ_cons + simp).
   - rfl lemmas step_h/step_w/step_x/step_win expose the fields, so rw + split_ifs + omega handle each step
     with no manual `let` unfolding.
   - step_w_mono, step_backed (w' <= max w x'), step_ok (w<=h preserved), step_ceiling (needs w<=h for the none case).
   - part1 via run_aux (induction generalised over the start node); part2 via the invariant w=b, h=b, x<=b;
     part3/part4 by split on full window; part5 via induction over any start node with w<=h.
   - main := ⟨part1, part2, part3, part4, part5⟩.
   viridis-lean-check: PASSED on the first attempt (~40 s); axioms: propext, Classical.choice, Quot.sound.
3. Registered plan P12-NucleationIslandSize (run tonight as required): copied the code unchanged (sha256 ac63823f...,
   matching REGISTRATION). Downloaded data/tree_recruits-2007-2013.csv from the registered Zenodo URL; the download
   succeeded and the sha256 is b35a35bb...d861f, identical to the T001 download. The template had no expected hash.
   Ran from out/ with an empty results/. Verdict: NOT_ESTIMABLE, "no header row with Site, Treat, Isz". The cause is
   the same frozen-code defect as before: the header is `Site,Trt,...` and the script requires "treat". The analysis
   was NOT changed.
4. Paper: rewrote out/paper/main.tex from the T001 version as a proof paper (model, theorem, lemmas, proof, Lean
   excerpt, sanity-check table, P12 result, limitations, reproducibility, changelog). It compiles with latexmk in a
   scratch copy with no warnings.
5. Premise review: none listed. The module states that it makes no claim about real systems.

## Open questions
- P12 plan: rerunning it is pointless until it is re-registered with a `Trt` alias. Flag for the plan owner.

## Next steps
- P29-T003: prove P29.LikeForLikeCover. The route is in the T001 notes.
- P29-T004: propose P29.RedundancyBounds.
