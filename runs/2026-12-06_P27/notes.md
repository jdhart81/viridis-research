# P27-T001 lab notebook (2026-12-06)

Task: propose sealed statements P27.BitBudget and P27.NetRegenerative.
Prior runs: none, so there are no pending Aristotle projects. No Aristotle jobs were submitted
tonight, because the task is a proposal and needs no proofs.

## Frontier duty (M-IndependentRoutes): no plan proposed
The premise says alternative corridor routes fail independently, so
P(at least one succeeds) = 1 - prod(1 - q_i). Deciding it needs repeated, simultaneous
success or failure outcomes of two or more alternative routes between the same patches, so
that the joint failure rate can be compared with the product of the marginal rates.
Searches (WebSearch only; no data files opened) found:
- camera-trap use data at crossing structures (e.g. Dryad doi:10.5061/dryad.qz612jmp4, a global
  review of 70 studies, which is metadata about studies rather than raw data; Banff TCH
  structures 2005-2012; Singapore, Tay 2024);
- fence-crossing use (Dryad doi:10.5061/dryad.n8pk0p2zs);
- seismic-line intensity of use (Dryad doi:10.5061/dryad.8s27g9f).
All of these record use or detections, not route failure. Use is driven by abundance and
activity cycles common to all structures, so a correlation in use would not decide the premise
and neither would its absence. I also could not write a fixed parser and decision rule without
opening the file schemas, and I do not know which hosts are allowed. I proposed no plan rather
than register a test that could not decide the premise.
Next: look for multi-route telemetry or translocation/homing studies that report per-route
outcomes, or experimental corridor-closure studies.

## Main task
- Wrote proposals/P27.BitBudget.lean (def maxBits eps E := E / eps) and
  proposals/P27.NetRegenerative.lean (def netRegenerative, def istar c E rho := c*E/rho).
  Both compile with `lean` under v4.28.0. They import only Mathlib, have no forbidden tokens,
  and keep every definition in the statement's namespace.
- Hand checks: done for every part (see the rationale files). Parts 1-2 of BitBudget divide by
  eps > 0; part 3 holds for any eps. NetRegenerative part 1 divides by rho > 0, part 2 needs
  c >= 0, part 3 needs c*E >= 0 and rho > 0. Unused hypotheses (kept because the spec lists
  them): P >= 0 and tau >= 0 in BitBudget, I >= 0 in NetRegenerative.
- To make sure the targets are true, I checked them privately in /tmp (outside out/; nothing
  claimed). Lemmas that work: le_div_iff₀, mul_div_assoc, div_le_iff₀,
  div_le_div_of_nonneg_right, div_le_div_of_nonneg_left. These are hints for T002 and T003.
- **Spec discrepancy:** the spec's sanity line says eps = 2.9e-21 J and E = 1 J give "at most
  3.4e20" erasures. The true bound is 1/2.9e-21 ≈ 3.448e20, so 3.4e20 is a truncation and not
  a valid upper bound. The module brackets the value (3.4e20 < maxBits < 3.5e20, norm_num) and
  checks the exact floor 344827586206896551724 by decide.
- Sanity checks by `decide` are on ℕ, since ℝ is not decidable. Checks over ℝ use norm_num, as
  the existing sealed modules do.
- Negative controls are checked as examples: eps = 0 (part 1 false at n = 1, E = 0 under x/0 = 0)
  and rho = 0 (nothing offsets, and part 1 is false at I = 0).
- Monotonicity of istar in c is not in the spec. I left it out to match the spec, and it is noted
  in the rationale.
- Paper: out/paper/main.tex compiles with latexmk -pdf. References were confirmed by
  WebSearch: Landauer 1961, Bennett 1982, Bérut 2012, Koomey 2011, Hart 2025 (GitHub,
  self-published), Mathlib CPP 2020.

## Open questions
- Should BitBudget drop the unused hypotheses 0 <= P and 0 <= tau? I kept them to match the spec.
- Should NetRegenerative add monotonicity in c? This is for Justin to decide at sealing.

## Next steps
After sealing: prove T002 and T003 and write premise reviews. Then T004 (RegenerationPerBit).
