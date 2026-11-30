# P9-T001 lab notebook (2026-11-30)

## Summary
- Drafted `proposals/P9.SoilTurnover.lean` and `proposals/P9.EquivalentSoilMass.lean` exactly as
  specified in `inputs/context/STATEMENT_PROPOSAL.md`, with rationales (`.md`). Both compile with
  `lean` under the pinned toolchain, with no warnings.
- No prior runs and no pending Aristotle projects. No Aristotle jobs were submitted tonight.
- Paper `paper/main.tex` (first version) compiles with latexmk in a /tmp copy. Build artefacts
  were not left in out/.

## Checks before proposing (by hand)
- Turnover: step C - I/k = (1-k)C + I - I/k = (1-k)(C - I/k). Confirmed. Witness k=1/2, I=1:
  steady 2, stocks from 0 are 1 and 3/2, and 1-2 = (1/2)(0-2). Confirmed. Negative control k=2:
  stocks 1, then 0, steady 1/2. Confirmed (overshoot and fall).
- ESM: the c0*rho0*d terms cancel, leaving c1*d*(rho1-rho0). Witness 2*1.5*30 - 2*1.2*30 = 90-72 = 18
  = 2*30*0.3. Confirmed. With c1=0 the overstatement is 0. Confirmed.

## What I tried / what failed
- `decide` on ℚ literal arithmetic fails: kernel reduction gets stuck in Rat.mul/Rat.inv. I
  replaced those checks with ℤ mirrors with denominators cleared (half-units for turnover,
  densities in tenths for ESM), closed by `decide`. Real-valued checks use `norm_num`.
- Design choice: ESM names `overstatement` as a def, used in parts 2 and 3. Part 1 spells out the
  expression as specified.
- Consistency check: private scratch proofs of both Statements (kept outside out/, in
  /home/agent/work/scratch) compiled with no errors. No proof is claimed. Proof sketch for
  P9-T002: closed form by induction, rewriting stock (n+1) C = stock n (step C) with
  Function.iterate_succ_apply, then field_simp; ring. Part 3 by pow_le_one₀ and nlinarith on the
  closed forms at n and n+1. Part 4 by div_lt_div_of_pos_right / div_lt_div_of_pos_left. ESM: ring,
  then mul_pos / mul_eq_zero / nlinarith.

## Frontier duty (M-HasteNeglect)
No plan proposed. Testing h/t + n*t with constant h, n needs outcome data that record both the
per-visit (haste) cost and the neglect losses across sites monitored at several different
intervals t. One web search (conservation monitoring visit interval, cost and loss) found only
satellite revisit statistics, a heritage microclimate sensor study and an LED-maintenance
scheduling paper. None measures both cost components against the interval. I can name no public
outcome dataset that would decide the premise, so registering a plan would not be an honest test.
Candidates for a later run: SMART ranger-patrol records (patrol effort vs. detected incidents),
or bridge/heritage inspection-interval datasets. Whether any of them is open and records the
cost side has not been checked.

## Open questions
- Should a later extension add the continuous-time version (factor exp(-k))? It is out of scope
  for this task.
- P9.Reversal (P9-T004) can reuse step/closed form; restate them self-contained as EXTENSION.md asks.

## Next steps
- After sealing: P9-T002, P9-T003 (see the sketch above).
