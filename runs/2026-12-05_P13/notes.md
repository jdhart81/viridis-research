# P13-T001 lab notebook (2026-12-05)

The session started at about 02:03 UTC, with a 140-minute budget.

## Task
Propose `P13.CommonsDilemma` and `P13.ProportionalShare` exactly as specified in
`inputs/context/STATEMENT_PROPOSAL.md`.

## Prior runs
None. No Aristotle projects are pending, and none were submitted this session (proposal task,
no proof needed).

## Frontier duty (M-IndependentRoutes): no plan proposed
The premise says that alternative corridor routes between two patches fail independently, so
P(at least one succeeds) = 1 - prod(1 - q_k). A deciding test would need repeated,
route-by-route records of success or failure for at least two alternative routes between the
same pair of patches, plus enough co-occurrence data to compare the joint failure rate with the
product of the marginal rates.

- Search: "wildlife crossing structures camera trap daily detections open data". The closest
  candidate is Parks Canada's "Wildlife Crossing Structures - Banff" CSV (2014-2017) on
  open.canada.ca. The dataset landing page was refused by the sandbox proxy, so I could not read
  even its metadata or data dictionary. I did not open the outcome data.
- Even if it were reachable, camera detections at highway crossing structures measure *use*
  of a structure, not *success or failure of a route between two habitat patches*. Treating
  "no detection on day t" as "route failure" would test a different quantity. Positive
  correlation across structures from season and weather would be read as a premise violation,
  when it may only reflect animal abundance. I could not fix a decision rule that bears on the
  premise as stated without seeing the schema.
- I did not find other public datasets (telemetry of individuals choosing among alternative
  corridors, with recorded failures) at a host I could confirm is reachable.

Conclusion: no plan proposed. A future session could look for a GPS-telemetry corridor study on
Movebank, Dryad or Zenodo that records attempted transits per route, and derive per-route
failure indicators from it.

## Main task: what I did
1. Read README.md and STATEMENT_PROPOSAL.md, and used sealed modules P6.SerialParallel and
   P8.LandEquivalentRatio as style templates (docstring, namespace, `Statement`, sanity
   `example`s).
2. Hand-checked both "check before proposing" notes (written out in the rationale files).
3. Wrote `proposals/P13.CommonsDilemma.lean`:
   - `payoff {n} r e x i := e - x i + (r / n) * ∑ j, x j`;
   - Statement: for all n, r, e with 2 ≤ n, 1 < r < n, 0 < e, the conjunction of (1) unit
     loss, (2) free-riding pays via `Function.update x i 0`, and (3) payoffs r*e under full
     contribution and e under zero contribution, with e < r*e.
   - Choice: part 1 requires feasibility of x only, not of y. The identity holds regardless,
     which makes the statement slightly more general.
   - First compile failed: implicit `n` in part 3 could not be inferred. Fixed with explicit
     `Fin n` binder types. A `norm_num` witness left `![..] 2` unreduced. Fixed with
     `simp [payoff, Fin.sum_univ_four]; norm_num`.
4. Wrote `proposals/P13.ProportionalShare.lean`:
   - `share {n} V c i := V * c i / ∑ j, c j`. Hypotheses: 0 ≤ c j, 0 < ∑ c, 0 ≤ V.
   - It compiled the first time.
5. Sanity checks are `norm_num`/`simp` examples, not `decide`, because real arithmetic is not
   kernel-decidable. This matches the existing sealed modules.
6. Ran probes: simp/norm_num [Statement], aesop, decide, trivial, tauto, simp_all, and
   intros+simp_all+linarith. None closes either Statement.
7. Scratch consistency check in /tmp, not part of `out/` and not claimed: both Statements were
   proved with elementary tactics, so neither is false as drafted. Key lemmas:
   `Finset.sum_update_of_mem`, `Finset.add_sum_erase`, `Finset.sdiff_singleton_eq_erase`,
   `div_lt_one`, `Finset.sum_div`, `Finset.mul_sum`, `div_le_div_of_nonneg_right`, `le_div_iff₀`.
8. Confirmed the references with DOIs: Isaac-Walker-Thomas 1984, Olson 1965, Hardin 1968,
   Ostrom 1990, Moulin 2002, Fehr-Gächter 2000.
9. Paper written. It compiles with latexmk (built out of tree, so no aux files in out/).

## Open questions
- Should `P13.CommonsDilemma` part 1 also require the raised profile y to be feasible?
  Currently it does not (more general). Justin may prefer the literal reading.
- `P13.MatchingFix` will need `payoff` from this module. Once sealed, it must import
  `ViridisStatements.P13.CommonsDilemma`.

## Next steps
See run.json `next_steps`.
