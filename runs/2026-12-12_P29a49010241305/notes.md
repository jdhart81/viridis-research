# P29-T001 lab notebook (2026-12-12)

Task: propose `P29.StandingRatchet` and `P29.LikeForLikeCover` as statement modules.
Prior runs: none. Aristotle: no pending projects from prior runs; none submitted tonight (not needed).

## What was done
1. Read README.md, STATEMENT_PROPOSAL.md and context/StandingLedger.lean (Lean 4.36, core only).
2. Wrote `proposals/P29.StandingRatchet.lean` following the spec: Node fields h w x win, listMin,
   init, effReading (one `match r, cap`), step, run; Statement = 5-part conjunction. Sanity checks:
   all five (h,w,x) vectors from the spec, an extra "missing reading does not vest" check,
   listMin values, and the part-2 negative control (V=1,b=100,[120,120] gives w=120), all `decide`.
   Compiles silently under lean v4.28.0 (~20 s).
3. Wrote `proposals/P29.LikeForLikeCover.lean`: flat Acct (w x base cls basin repl cover out),
   coverOK as a Prop with a Decidable instance (via `unfold; infer_instance`), applyCover, Ledger,
   upd, attempt, attempts, sumOut/sumCover as `Finset.range` sums. Six cover checks from the spec
   plus direct checks of assignable=90 / openOb=40 / openOb=200, the part-3 negative control in a
   two-node ledger (cover 0 -> 40, sums 40/40), and self-cover ignored. `decide` evaluates
   Finset.range sums fine. Compiles silently.
   - Choice: for "amount 91 vs assignable 90" I used target (300,100,100,3,1,10) (openOb 200) so
     the gain limit alone binds; spec's other checks are variants of the first check.
4. Hand checks in the spec: confirmed, and in addition wrote SCRATCH proofs of both full
   statements (outside out/, not submitted, not claimed). Both compiled first or near-first try.
   Key differences from the core-only proof: `List.take_succ_cons`, `List.mem_cons_self` without
   args, Finset.add_sum_erase for sums under `upd`, `refused` lemma (`simp [applyCover, h]`).
5. Probes: `simp [Statement]`, `aesop`, `omega`, `decide`, `simp_all [Statement, run, step, attempts]`
   close neither statement.
6. Registered plan P12-NucleationIslandSize: copied code unchanged (sha256 ac63823f... matches
   REGISTRATION), downloaded data/tree_recruits-2007-2013.csv from the registered Zenodo URL
   (download OK; sha256 b35a35bb...d861f; template had no expected hash to compare). Ran from out/
   with empty results/: verdict NOT_ESTIMABLE, note "no header row with Site, Treat, Isz".
   Cause: file header is `Site,Trt,Isz,FQ,...`; frozen find_header requires "treat". This is a
   defect in the frozen code, not a field result. Analysis NOT changed. Re-run reproduces the file.
7. Paper written from scratch (no prior paper); compiled with latexmk in a scratch copy.

## Open questions
- Should part 2 of LikeForLikeCover be stated over histories (invariant preserved by `attempts`)?
  Kept to one attempt as specified.
- `listMin [] = 0` junk value: harmless (window never empty after a step), noted in rationale.
- P12 plan needs re-registration with a header alias (Trt) by the plan owner; cannot be fixed here.

## Next steps
- After sealing: P29-T002 / P29-T003 prove the statements (scratch proofs show the route).
- P29-T004 proposes P29.RedundancyBounds.
