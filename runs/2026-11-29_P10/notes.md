# P10-T001 lab notebook (2026-11-29)

## Task
Propose the sealed statements `P10.InventoryPartition` and `P10.FactorInterval`, following
`inputs/context/STATEMENT_PROPOSAL.md`. There are no prior runs of P10, and no Aristotle jobs are
pending from earlier runs. I did not submit any Aristotle jobs tonight; the task is a proposal.

## Frontier duty (M-HasteNeglect, test plan)
The premise is that the cost per unit time of monitoring a site at interval t is h/t + n*t, with
constant h and n. A test needs outcome data in which the monitoring interval changes for
comparable sites or for one site, and in which both the per-visit (haste) cost and the
neglect-related loss are recorded, so that the functional form can be fitted and checked. I ran
one web search (restoration and maintenance visit-interval cost data). It found only
single-site maintenance plans with fixed visit counts (Alliance of Rouge Communities plans), one
DOE/NRC surveillance cost estimate, a NOAA restoration-cost memo with no visit frequency, and
method papers. None of these is a public outcome dataset that varies the interval and records the
neglect cost. I cannot name public outcome data that could decide the premise, so **I propose no
plan tonight**. A future run could look at preventive-maintenance datasets in reliability
engineering, where the age-replacement cost rate C_p/T + c*T has the same shape. They would test
the analogous form in another domain, not in stewardship monitoring, and that would have to be
argued in the plan.

## What I did
1. Read README.md, STATEMENT_PROPOSAL.md and EXTENSION.md. Used the sealed P2.Tempo and
   P6.SerialParallel modules as style references.
2. Checked the numbers by hand:
   - 1000 * 2/5 = 400 and 100 * 27/10 = 270, total 670.
   - Scope totals (Fin 3 index 0 = Scope 1, 1 = Scope 2, 2 = Scope 3) are 270, 400 and 0.
   - Interval: 1000*7/20 + 270 = 620 and 1000*9/20 + 270 = 720, width 100.
   - Negative controls: a=-1, f=1, f'=2 gives -1 > -2; a=-1, lo=0, f=1 gives -1 < 0.
3. Wrote `proposals/P10.InventoryPartition.lean` and `proposals/P10.FactorInterval.lean`. Both
   compile with `lean` against the pinned Mathlib, with no warnings.
   - The sanity checks use `norm_num`/`simp`/`fin_cases`, not `decide`. Equality on ℝ is not
     decidable. This follows the sealed ℝ modules (P2.Tempo says so explicitly).
   - `exFactor` and the other bounds had to be `noncomputable`, because real division has no
     executable code.
4. Design choice in FactorInterval part 3 ("Tight"): I first wrote it literally as
   "lo and hi satisfy the hypotheses" (lo ≤ lo ≤ hi, ...). I replaced that with an existential:
   some admissible g has total = total at lo, and some has total = total at hi. It is the same
   content (the witnesses are lo and hi), stated as attainment of the ends, which is what
   "tight" means.
5. Extra negative controls beyond the brief: additivity fails without disjointness (670 vs 1340),
   and the width is negative for crossed bounds.
6. Scratch check, outside out/ and not submitted: I proved both Statements in /tmp to make sure
   they are true and not vacuous. InventoryPartition: sum_fiberwise, sum_union, sum_nonneg,
   sum_le_sum, mul_sum. FactorInterval: sum_le_sum, sum_sub_distrib, linarith. Each was a few
   lines. **No proof is claimed.** P10-T002 and P10-T003 should prove them under the sealed text.

## Open questions
- Should Part 1 of InventoryPartition generalise from `Fin 3` to any Fintype of categories? The
  brief fixes Fin 3, so I kept it.
- Both modules define their own `total`. A later shared module could unify them. The
  self-contained rule forbids that for now.

## Next steps
- After sealing: P10-T002 (prove InventoryPartition) and P10-T003 (prove FactorInterval). The
  proofs should take only a few lines; see the lemma list above.
- Frontier duty for M-HasteNeglect is still open. It needs a dataset that varies the
  monitoring interval.
