# P12-T001 lab notebook (2026-12-03)

Task: propose sealed statements P12.StoichiometricCeiling and P12.PoolStoichiometry
(proposal task). Prior runs: none, so there are no pending Aristotle projects to fetch.
Aristotle was not used tonight (no project IDs).

## Frontier duty: test plan for M-IndependentRoutes (done first in priority, written after the
## main modules because the modules were quick)

- Searched for public data with outcomes on alternative routes between the same patches.
  Dryad is refused by the sandbox proxy; Zenodo is reachable.
- Found Zenodo record 6622285 (CC0; mirror of Dryad doi:10.5061/dryad.cvdncjt6m): Goldingay et
  al., weekly detection histories of 13 taxa in 5 underpasses (Port Macquarie) and 7 underpasses
  (Grafton), NSW, Australia.
- I read only the record metadata (title, abstract, file names, sizes, md5) and the README
  (design, week counts, coding 1/0/'-'). **No detection-history file was downloaded or opened.**
  Because the exact layout is unknown, the parser accepts site-per-row and week-per-row
  layouts and identifies underpasses by `U<n>` labels or, failing that, by position (first
  5 / 7 sites), and logs files it cannot parse.
- Plan written: `plans/P12-IndependentRoutesUnderpasses/` (PLAN.md, code, empty data/, two
  made-up fixtures). Decision rule: pairwise Fisher exact tests plus BH q=0.05 and n-weighted
  phi; CONTRADICTED if >=25% of pairs significant and |phi| >= 0.10; SUPPORTED if <=10% and
  |phi| < 0.10; NOT_ESTIMABLE if < 8 eligible pairs.
- Checked locally: supported fixture -> SUPPORTED (321 pairs, 0% significant, phi 0.0004);
  contradicted fixture -> CONTRADICTED (100% significant, phi 0.56). Parser also checked on
  unlabelled wide, long (CSV) and concatenated layouts with CRLF line endings; all three gave the
  same tables. The fixture generator lives outside out/ (it is not part of the plan).
- Caveat recorded in PLAN.md: detection is a proxy for crossing success; a week without detection
  may be no attempt rather than a failure.
- The output contract table in the standing rules does not list `out/plans/`, but tonight's task
  prompt explicitly asks for `out/plans/<ID>/`; I followed the task prompt.

## Main task

1. Read README.md, STATEMENT_PROPOSAL.md, EXTENSION.md, and P6.SerialParallel /
   P10.InventoryPartition as style templates.
2. Hand checks (before writing Lean):
   - Ceiling: min a b <= a, b. Marginal: r>0, d>=0 => rN <= r(N+d); min is monotone and
     1-Lipschitz in the 2nd argument. Part 3: both minima are the 2nd argument, difference r*d.
     Part 4: both are Cpot. All correct.
   - Pool bound: termwise 0 <= r_i N_i <= rmax N_i. Transfer: termwise difference is -r_lo δ
     at lo, r_hi δ at hi (needs lo != hi), 0 elsewhere. Correct. With lo = hi the outer update
     wins and the change would be r_hi δ, so lo != hi is needed.
   - Sanity numbers: 60, 90 (=60+30), 100 (rise 40 < 90); 420; 144/5; control 1 vs 0. All
     correct by hand.
3. Wrote both modules; both compile with `lean` (no errors, no warnings).
   - Brief says sanity checks "proved by decide"; over ℝ `decide` cannot evaluate, so checks use
     `norm_num`, like the already-sealed P6/P10 modules. Noted in rationales and paper.
   - For PoolStoichiometry I named the moved-nitrogen function `transfer` (defined with two
     `Function.update`s) inside the namespace; the brief says "written with Function.update".
4. Probed with simple tactics (simp [Statement], aesop, norm_num [Statement], unfold+aesop,
   decide, intro;linarith, simp_all with defs, constructor<;>intros<;>aesop): none closes either.
5. Scratch proofs of both statements (in /tmp, not in out/) compile, so neither target is false.
   Not submitted, not claimed. Key steps for T002/T003:
   - Ceiling: `le_total Cpot (r*N)`, `min_eq_left`/`min_eq_right`, `nlinarith` for
     r*N <= r*(N+d), `min_le_min_left`.
   - Pools: `Finset.mul_sum`, `Finset.sum_le_sum`, `Finset.sum_nonneg`; transfer via
     `Finset.sum_sub_distrib`, `Finset.add_sum_erase` (lo, then hi in s.erase lo),
     `Finset.sum_eq_zero`, `simp [Function.update_apply, hne]`.
6. Paper written from scratch (no prior paper), compiles with latexmk (tested in a temp copy).

## Open questions

- Should Justin prefer `transfer` inlined as Function.update in the Statement? Easy to change
  before sealing; it is definitionally the same.
- Premise ids suggested for later premise reviews: M-FixedCN, M-LiebigMin.

## Next steps

- After sealing: P12-T002 and P12-T003 (proofs, sketched above). Add premise reviews then.
- A later night with no other registered plan can run P12-IndependentRoutesUnderpasses if
  the verifier registers it.
