# P13-T002 lab notebook (2026-12-14)

140-minute budget. Task: prove the sealed statement `P13.CommonsDilemma`
(sha256 b699668e...fbad9a, sealed by D-049).

## Prior runs and Aristotle
- One prior run, `runs/2026-12-05_P13` (P13-T001, the proposals). It submitted no Aristotle
  projects, so nothing was pending to fetch.
- This session submitted no Aristotle jobs because the proof closed by hand on the first try.

## Frontier duty (M-ClassBasinEquivalence, FD5): no plan proposed
Premise: a node's standing complexity can be replaced by gain at another node in the same basin
and of the same or a higher condition class, so cover between such nodes restores ecologically
equivalent value. It is used by P29.KindSeparatedCover and P29.LikeForLikeCover. I read only
the docstring of `inputs/statements/P29.LikeForLikeCover.lean`.

A test that decides this needs paired outcome data. For each loss site and the gain site that
"covers" it, we need (a) the basin, (b) a condition class assigned *before* the outcome, and
(c) an independent ecological outcome measured at both sites (species composition, a
functional metric) to compare. Then we could ask whether same-basin, same-or-higher-class
pairs reach equivalence more often than a fixed threshold.

- Search: "biodiversity offset like-for-like same catchment ecological equivalence outcome
  monitoring dataset csv". The most relevant work is zu Ermgassen et al. 2019 (Conservation
  Letters 12:e12664, doi:10.1111/conl.12664, confirmed via Crossref). It is a global review of
  only 26 offset projects, with outcome information in supplementary tables. It is not a
  per-pair dataset served as a CSV at a fixed URL. The Brazil mine case (doi:10.1111/cobi.14094)
  compares affected and offset areas, but its data was not located as a direct file.
- Offset registries (NSW Biodiversity Offsets Scheme, Victorian native vegetation credit
  register, US RIBITS) record credits and service areas. They do not record independent
  ecological outcomes at both ends of a transaction. Testing on them would measure the
  bookkeeping, not the equivalence.
- "Condition class" in the P29 model is an input, not tied to any public scheme. Without
  knowing which classification the Standing Ledger would use in practice, any rule I fixed
  tonight could test a different quantity from the premise.

Conclusion: I could not name public outcome data, served as a non-archive file at a URL I had
not opened, that decides the premise. No plan was proposed. Next step: look for a Dryad/Zenodo
dataset of paired impact/offset (or reference/restored) wetland or stream sites with
pre-assigned condition classes and independent biotic indices, for example compensatory
wetland mitigation studies that sample both the impacted and mitigation sites.

## Main task: what I did
1. Read the sealed module, README.md, and the prior run's notes, rationale and paper.
2. Wrote `proofs/P13.CommonsDilemma.lean` with three helper lemmas:
   - `sum_eq_add`: if y = x except y i = x i + d, then sum y = sum x + d (split off i with
     `Finset.add_sum_erase` on both sides, `Finset.sum_congr` on the erased sets, `ring`).
   - `unit_loss`: the payoff identity, which uses no feasibility or sign hypothesis.
   - `mpcr_lt_one`: r/n < 1 from r < n and n >= 2 (`div_lt_one`).
   - Part 2: apply `unit_loss` with source profile `Function.update x i 0` and d = x i, then
     `mul_pos` and `linarith`.
   - Part 3a: `Finset.sum_const`, `card_univ`, `Fintype.card_fin`, `nsmul_eq_mul`, then
     `field_simp`; `ring`. Part 3b: `simp [payoff]`. Part 3c: `nlinarith`.
3. `viridis-lean-check` PASSED on the first attempt (preview). The axioms are propext,
   Classical.choice and Quot.sound.
4. Observation: the hypotheses `0 <= x j <= e` and `0 <= d` in part 1, and feasibility in
   part 2, are not used. Part 1 is a pure identity. Part 2 needs only x i > 0 and r < n with
   n > 0. Part 3 needs 1 < r and e > 0, and uses n > 0 for the cancellation n*(r/n) = r.
   `2 <= n` is used only to get n > 0.
5. Paper updated from the T001 paper: now about the proof. The ProportionalShare material is
   kept short as context for T003.
6. Premise review written in run.json. The module disclaims real-world claims, but the README
   ties the model to co-ops, so I list modelling premises (linear money-like payoffs, a
   one-shot game with self-interested agents, MPCR r/n < 1).

## Open questions
- None blocking. P13-T003 (ProportionalShare) is the next proof. The prior notes list the
  lemmas for it.

## Next steps
See run.json `next_steps`.
