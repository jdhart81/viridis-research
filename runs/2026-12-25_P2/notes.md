# Notes — P2-T011, 2026-12-25 (UTC), Re-certify the Symbiotic surplus core

## Status
- Sealed statement inputs/statements/P2.SymbioticSurplus.lean sha256 a0ecdf70...dd1dda1 matches the brief (sealed by D-047).
  Canon SymbioticIntelligenceBound.lean sha256 c3b54a74...5ea938 matches SOURCES.sha256 and the module's quoted hash.
- Proof file out/proofs/P2.SymbioticSurplus.lean (52 lines): viridis-lean-check PASSED (preview) on the FIRST attempt,
  axioms Classical.choice, Quot.sound, propext.

## Port details
- The four lemma bodies are the canon bodies verbatim; the only additions are `unfold partnerCeiling/jointCeiling/
  symbioticSurplus/extractionEfficiency` so linarith / rw [add_div] / rw [hdef, div_le_one] see the inline expressions.
- `main` is the anonymous-constructor tuple of the four lemmas.
- Part 1's hypothesis 0 < εL is unused (named `_hεL`); add_div holds for any denominator.
- Canon `no_perpetual_learning` is not in the sealed statement; not ported.

## Aristotle
- Not used. No project IDs. Prior notes (12-04, 12-13, 12-22) list nothing pending.

## Registered plan P27-FuCurveCAMELS (run after the proof)
- Copied inputs/plans/P27-FuCurveCAMELS/code/test_fu_curve.py unchanged to out/code/ (sha256 76671252...fadd8fb4 =
  registration). Plan has no fixed data/ files.
- Downloaded with curl from the registered URLs (no URL changed):
  data/camels_clim.txt  100673 bytes sha256 6a3a80256afbaea13f59f279c174d3c010156b826ffb53a4cfb5508814404f5f
  data/camels_hydro.txt 122799 bytes sha256 7dcae3ea8c28e6485fc9e39b3c5e8bb509d6354ebe9b0b98873ec47fa36e3c41
  The template gives no expected hash, so there was nothing to compare against; hashes recorded in data_pins.json.
- Ran `python3 -I code/test_fu_curve.py` from out/ with empty results/: verdict SUPPORTED.
  n=670 usable (of 671), 6 limit violations (0.9%), 655 fitted, agreement 0.896, Spearman 0.595,
  median eps_fu 2.08 vs observed 1.71 (fixed-w curve overstates sensitivity on median).
- Rerun in a fresh temp folder (copies of code/ and data/, empty results/): verdict.json byte-identical.
- No analysis change. Claim C2 carries preregistration P27-FuCurveCAMELS.

## Premise review
- P2.SymbioticSurplus: no premise listed. All physical content (IB ceilings, cancellation, stationarity, Cauchy–Schwarz)
  is an explicit hypothesis; the module says it certifies the rule for declared inputs only.

## Paper
- Extended the 2026-12-22 paper: new title/date/abstract (with the required sentence), intro sentence, new Section
  "Symbiotic surplus: the Lean proof (P2-T011)" with listing and observations, table row, results, updated Symbiotic scope
  paragraph (what the surplus threshold settles for declared accounts and what it does not say about real partners),
  new Section on the P27 Fu-curve test, limitations, reproducibility, changelog.
- Fixed an error carried since 12-04: the abbreviated canon hash in the proposal section had suffix 2b28132 (that is the
  Restoration canon's suffix); corrected to ea938.
- New refs, confirmed by WebSearch: Zhang et al. 2004 WRR doi 10.1029/2003WR002710; Sankarasubramanian et al. 2001
  WRR doi 10.1029/2000WR900330.
- latexmk -pdf builds in a temp dir with no undefined refs; no build artefacts in out/.
- STATEMENT_PROPOSAL.md is again absent from inputs/context.

## Next steps
- See run.json next_steps.
