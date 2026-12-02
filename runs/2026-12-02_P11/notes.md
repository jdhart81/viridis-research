# P11-T001 lab notebook (2026-12-02)

Task: propose sealed statements P11.WaterBalance and P11.BudykoFu (proposal task).
Prior runs: none. There are no pending Aristotle projects, and none were submitted tonight
(nothing to prove; this is a proposal task).

## Frontier duty: test plan for M-IndependentLinks (not registered)

The premise to test: success at each corridor link is independent, so route success is the
product of the per-link crossing probabilities (rests under P6.SerialParallel).

What I looked for: public individual-level data with success or failure at several successive
links. Candidates found (by web search, metadata pages only; no outcome data opened):
- Bournemouth University BORDaR record 453, "Weir approach and passage details for twaite shad
  and sea lamprey at 'Unlocking the Severn' project weirs" (Yeldham et al. 2025; used in
  J. Appl. Ecol. doi:10.1111/1365-2664.70093). Acoustic telemetry, approach and passage at
  successive weirs, 2018-2023. Single .xlsx file. https://bordar.bournemouth.ac.uk/453/
- Zenodo 4635339 (Dryad doi:10.5061/dryad.m63xsj41t), "Selective effects of small barriers on
  river-resident fish", FishPassageData_Dryad.csv (15 kB). It looks like a single-barrier design,
  so it is not a serial route.
- Lothian & Lucas Dryad doi:10.5061/dryad.bnzs7h4bn: repeated attempts at one fishway; not
  serial links.

Why no plan was proposed:
1. Circularity. In a serial route an animal attempts link k+1 only after passing link k. Per-link
   rates estimated as passed/approached at each link are already conditional on earlier success,
   so their product equals observed route success by the chain rule. A test built that way
   cannot come out CONTRADICTED, so it is not a test.
2. A real test needs a baseline rate for link k+1 among animals that did not have to pass link k,
   for example animals tagged or released between barriers, compared with animals that arrived
   from below. Independence (no carry-over or selection) predicts equal rates. I could not confirm
   from the metadata that the BORDaR file records tagging location relative to each weir, nor
   its sheet and column layout, without opening it. Opening it would spoil it as unseen outcome
   data.
3. I could not confirm whether bordar.bournemouth.ac.uk is an allowed outcome host.

Suggestion for a future night: read only the BORDaR record's documentation (not the data). If it
records the tagging site per fish, register a plan that compares passage at weir k+1 between
fish tagged just below weir k+1 and fish that passed weir k. Use a two-proportion test with a
pre-fixed equivalence margin, for example |difference| <= 0.10 means SUPPORTED, and a
significant difference beyond it means CONTRADICTED. Fish behaviour at weirs carries
individual-heterogeneity confounds (size, tagging site, timing), which the plan must stratify
for.

## Main task log

1. Read README.md, STATEMENT_PROPOSAL.md and EXTENSION.md, and the module style of
   P6.SerialParallel and P8.LightBudget.
2. Wrote proposals/P11.WaterBalance.lean:
   - `Balance P E Q S`: the recursion S(i+1) = S i + P i - E i - Q i for all i.
   - `Statement`: for all P E Q S with Balance, for all n, the conjunction of telescoping,
     closure, runoff bound (S0 <= Sn, E >= 0 on i<n) and runoff ratio (plus sum P > 0).
   - Controls: decide witness on integers (P=10,8,6; E=4,4,4; Q=5,4,3; S=20,21,21,20); a real
     Balance witness via List.getD (extended by zero fluxes, storage stays at 20); real sums
     closure; decide negative control (S0=10, P=5, E=0, Q=8 gives S1=7 and 8>5).
   - First attempt used `![...]` vectors indexed by ℕ, which gave a type error (they need Fin);
     switched to `List.getD`.
3. Wrote proposals/P11.BudykoFu.lean:
   - `fu φ w := 1 + φ - (1 + φ ^ w) ^ (1 / w)` (Real.rpow), and a four-part Statement.
   - Controls: fu 1 2 = 2 - √2 (via Real.sqrt_eq_rpow); 0 ≤ 2-√2 ≤ 1; a decide integer check
     of the polynomial sign change; fu 0 w = 0 for w ≥ 1; fu 3 1 = 0; negative control
     fu 1 (1/2) = -2, with a decide integer arithmetic check.
   - `decide` over ℚ failed (Rat decidability does not reduce), so I used ℤ.
4. Hand checks of the "check before proposing" notes:
   - #check against the pinned Mathlib:
     Real.rpow_add_rpow_le_add : 0 ≤ a → 0 ≤ b → 1 ≤ p → (a^p + b^p)^(1/p) ≤ a + b
     Real.add_rpow_le_rpow_add : 0 ≤ a → 0 ≤ b → 1 ≤ p → a^p + b^p ≤ (a+b)^p
   - Part 1 is the first with a = 1. Part 2 uses Real.one_le_rpow. Part 3 uses
     Real.rpow_le_rpow, Real.rpow_mul and Real.rpow_one. Part 4 is simp [fu].
   - As a sanity check that the drafts are true, I proved both statements in scratch files under
     /tmp (not in out/, not claimed). WaterBalance goes by induction with Finset.sum_range_succ,
     then sum_sub_distrib, sum_nonneg and div_le_one. These are good starting points for
     P11-T002 and P11-T003.
   - Probes: `simp [Statement, fu]` leaves goals on BudykoFu; simp, norm_num and aesop do not
     close WaterBalance.
5. Wrote the rationales (.md), the paper (compiles with latexmk, no undefined citations), and
   run.json.

## Open questions
- Should WaterBalance also require P ≥ 0 or Q ≥ 0? Not needed for any part, so I left them out
  to keep the statement general.
- BudykoFu part 4 carries the guard `0 ≤ φ` (as specified) although it holds for every real φ (Real.rpow_one).

## Next steps
- After sealing: P11-T002 (WaterBalance) and P11-T003 (BudykoFu). The scratch proof routes
  above are short.
