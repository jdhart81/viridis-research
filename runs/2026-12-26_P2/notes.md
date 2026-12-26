# Notes — P2-T012, 2026-12-26 (UTC), Re-certify the Ecological-thermodynamic allocation core

## Status
- Sealed statement inputs/statements/P2.EcologicalAllocation.lean sha256 5b15c80d...daacf69f matches the brief (D-048).
  Canon TRWFN_ViridisRun139.lean sha256 26144b57...30b8530 matches SOURCES.sha256 and the module's quoted hash.
- Proof out/proofs/P2.EcologicalAllocation.lean (68 lines): viridis-lean-check PASSED (preview) on the FIRST attempt,
  axioms Classical.choice, Quot.sound, propext. Re-checked PASSED after adding the optimality helper lemma.

## Port details
- Five lemmas with the canon names; bodies are the canon bodies. Changes: part 2 adds `unfold clippedAllocation`
  (the canon closes it by `exact min_le_left 1 _` with defeq unfolding; I unfold explicitly); part 3 hypothesis is the
  sealed `(q != 0) = true` (canon `q != 0` coerces to the same); `simpa using hq` still yields q ≠ 0. Part 5 is proved
  once by `norm_num [clippedAllocation]` and used for both conjuncts.
- The canon's `coordinate_improvement_identity` is not in the sealed statement; not ported.
- Extra helper lemma `clippedAllocation_optimal` (NOT in the sealed statement): for q > 0 and y in [0,1],
  f(y) <= f(clip) with f(x) = b x - (q/2) x^2 - lambda c x. Proof: f(x) = (q/2)(r^2 - (x - r)^2), r = (b - lambda c)/q,
  and clip is the projection of r on [0,1]; three cases, nlinarith. Compiled first try. Recorded as conjecture C3
  in run.json since it has no sealed target. No budget (sum of shares = energy total) result proved.

## Aristotle
- Not used. No project IDs. Prior notes (12-13, 12-22, 12-25) list nothing pending.

## Registered plan P12-NucleationIslandSize2 (run after the proof)
- Copied inputs/plans/P12-NucleationIslandSize2/code/test_nucleation.py unchanged to out/code/
  (sha256 92fac9ec...66813dd = REGISTRATION.json). The plan has no fixed data/ files.
- Downloaded with curl from the registered URL (unchanged): data/tree_recruits-2007-2013.csv, 382488 bytes,
  sha256 b35a35bbb5c89f3a717dbee677e96f45655177054b4aff8603783cd517fd861f. The template gives no expected hash; the
  hash equals what the 2026-12-13 run recorded for the same URL. Recorded in data_pins.json.
- Ran `python3 -I code/test_nucleation.py` from out/ with empty results/: verdict SUPPORTED.
  13 paired sites, median D = g_L - g_S = 0.839, one-sided Wilcoxon p = 0.0212 (opposite 0.983).
  Per-site D: AC -0.10, BB -0.59, EC -0.06, GN 0, HB 0.92, JG 0.84, LL 5.59, MM 0.09, OM 1.55, RS 2.96, SC 1.30, SG -0.32, SP 0.96.
- Rerun in a fresh /tmp folder (copies of code/ and data/, empty results/): verdict.json byte-identical.
- Observation (not part of the frozen rule): in 32 of 39 site-size cells the 2007 alive count is 0, so g is mostly
  ln(2*alive_2013 + 1) and D mostly compares 2013 live-recruit counts between L and S quadrats; it is closer to a
  density/abundance contrast than to per-capita growth. LL has S counts (1 -> 0), giving its large D of 5.59.
- No analysis change. Claim C2 carries preregistration P12-NucleationIslandSize2.

## Premise reviews
- P2.SymbioticSurplus: no premise (independent reading; agrees with 12-25). All physical content is hypotheses.
- P2.EcologicalAllocation (proved tonight): listed M-QuadraticRetrofitBenefit (modelling) because the module's
  definition ties the clip to the quadratic site objective and part 3's meaning depends on it; unsure, so listed.

## Paper
- Extended the 2026-12-25 paper: title/date/abstract, intro sentence, new Section on the allocation proof, table row,
  results, updated allocation scope paragraph, new P12 nucleation (second registration) section, limitations,
  reproducibility, changelog. No new references needed (Zahawi 2013 already in refs.bib).

## Next steps
- See run.json next_steps.
