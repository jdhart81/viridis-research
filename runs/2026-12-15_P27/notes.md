# P27-T002 lab notebook (2026-12-15)

Task: prove sealed P27.BitBudget (sha256 1573000790b8...3952e, sealed by D-066).
Pending Aristotle projects from prior runs: none (P27-T001 submitted none).
Aristotle projects submitted tonight: none (the proof closed by hand at once).

## Main task: done
- out/proofs/P27.BitBudget.lean. `viridis-lean-check out/proofs/P27.BitBudget.lean P27.BitBudget`
  -> "stage: passed; axioms: Classical.choice, Quot.sound, propext; PASSED (preview)".
- Structure: lemma `le_maxBits` (unfold maxBits; rw [le_div_iff₀ heps]; exact h) serves
  part 1 and part 2 (part 2 is part 1 at E = P*tau); lemma `maxBits_two_mul` (unfold; ring),
  true for every eps, including eps = 0. `main` assembles the conjunction.
- Hypotheses 0 ≤ P and 0 ≤ tau are unused (intro'd as _hP, _htau). eps > 0 is used only in
  the le_div_iff₀ rewrite.
- Premise review: one physical premise, M-EnergyFloorPerBit (each erasure dissipates ≥ eps).
  The module disclaims physical claims, but the instructions say to list the premise when
  unsure, and this is the only link from the statement to a real device.
- Paper: extended the T001 paper into "Ledger, II". Compiles with latexmk -pdf, with no overfull
  boxes. New citation: Moreno-Mateos et al. 2012 (PLoS Biol, doi 10.1371/journal.pbio.1001247),
  confirmed by WebSearch. Re-confirmed Landauer 1961 and Hart 2025 (GitHub repo).
  The NetRegenerative proposal section of paper I was dropped from this version; it should
  return with T003.

## Frontier duty (M-ClassBasinEquivalence): no plan proposed
A deciding test needs same-basin site pairs, condition classes assigned independently of the
outcome, and an independent measure of ecological value. Prediction: class(source) ≥
class(target) in the same basin implies value(source) ≥ value(target), up to tolerance.
Searched (WebSearch/WebFetch, metadata only; no outcome file opened):
- Dryad doi:10.5061/dryad.p5hqbzm1b ("A globally influential area-condition metric is a poor
  proxy for invertebrate biodiversity"; BNG distinctiveness*condition vs pitfall richness).
  It is the best conceptual match, but: the main data file is .xlsx (not allowed as an outcome
  input; only a 2 KB supplementary CSV exists); WebFetch to datadryad.org was refused by the
  proxy, so I could not read the README to fix the column schema; the headline result is
  already published.
- Dryad doi:10.5061/dryad.n5tb2rc0k (Defra metric condition scores with plants, butterflies
  and birds across England). Same proxy problem; schema unknown; no basin field confirmed.
- Zenodo record 5533358 (Hariharan & Raman 2021, Western Ghats restored/regenerating/benchmark
  rainforest birds; Readme read). It has no condition class or basin labels, and the README
  gives no exact column names. "Class" would have to be invented from habitat structure.
- Moreno-Mateos 2012 wetland meta-analysis: restored vs reference response ratios, but no basin
  or class labels per pair.
Next session on this duty: find a reachable host (e.g. Zenodo/GitHub/figshare mirror) of the
Defra BNG condition-vs-biodiversity data, or offset impact/offset pair data with condition
classes (e.g. Victorian habitat-hectares, NSW BioBanking), as plain CSV with a documented schema.

## Open questions
- Should a future seal drop the unused 0 ≤ P, 0 ≤ tau (giving a stronger statement)?
- Should RegenerationPerBit (T004) state the integer floor n ≤ ⌊E/eps⌋?

## Next steps
P27-T003: prove P27.NetRegenerative (div_le_iff₀ / le_div_iff₀ for part 1;
div_le_div_of_nonneg_right for part 2; div_le_div_of_nonneg_left for part 3), and add premise
reviews (constant linear removal rate rho, constant carbon intensity c). Then T004.
