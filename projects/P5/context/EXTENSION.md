# Next rung for P5 (rung extension)

One statement, one Lean module, over real numbers and lists only, self-contained over Mathlib. Keep
every definition inside the statement's own namespace. It builds on the sealed statement
P5.CompensationUnderCeiling (parts 1 and 2) and its proof (runs/2026-11-19_P5,
doi:10.5281/zenodo.24456129); cite that run.

## P5.CumulativeHeadroom

Reals P D C Pmax with 0 < C, 0 < P, 0 < D, P <= Pmax. Definitions: cap (P D C : R) : R := P * D / C
(as in P5.CompensationUnderCeiling), and the power after compensating a list of losses one at a time:

    comp (P D : R) : List R -> R
    | []      => P
    | d :: ds => comp (P * D / (D - d)) (D - d) ds

Statement: a conjunction of four parts, for every list ds of losses with every d in ds satisfying
0 <= d and ds.sum < D.

1. Telescoping. comp P D ds = P * D / (D - ds.sum), and cap (comp P D ds) (D - ds.sum) C = cap P D C.
2. Order does not matter. If ds is a permutation of ds' (List.Perm), comp P D ds = comp P D ds'.
3. Shared headroom. comp P D ds <= Pmax iff ds.sum <= D * (1 - P / Pmax).
4. Equal losses. For delta > 0 and natural n with n * delta < D: compensating n losses of size delta
   stays under Pmax iff n * delta <= D * (1 - P / Pmax).

Check before proposing: in part 1, every prefix leaves D minus the prefix sum positive because the
losses are non-negative and the total is below D; the induction step is
(P * D / (D - d)) * (D - d) / (D - d - rest) = P * D / (D - d - rest). Part 3 is part 2 of
P5.CompensationUnderCeiling applied to the total loss. Part 4 is part 3 for List.replicate n delta.

Sanity checks to include: P = D = C = 1, Pmax = 2 (headroom 1/2): losses [1/4, 1/4] need power 4/3
after the first and exactly 2 after the second, within the ceiling; losses [1/4, 1/4, 1/8] (sum 5/8)
exceed it, and so does any reordering.
Negative control to describe: without the hypothesis ds.sum < D the formula is meaningless (division
by zero at ds.sum = D, a negative D at larger sums); give the instance [1/2, 1/2] with D = 1.

Link P14 (ecological information: D read as information in the biota) and P27 (compute and
regeneration: P as a power budget). The rationale must say plainly that this is algebra about
cap = P * D / C, the model in the historical sources; it says nothing about the Intelligence Bound as a
physical claim, which remains a conjecture, nothing about any measured D or P, and nothing about
whether any agent preserves biodiversity. Its reading is only this: inside the model, separate losses
of D draw on one shared headroom, D * (1 - P / Pmax), whatever their order.
