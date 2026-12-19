# Reproduce `runs/2026-12-19_P8`

Run date 2026-12-19. Verified by engine version `354d1ef59e62`; the verifier kit in this repository
(`engine/lean_check.py`, `engine/reproduce.py`) re-runs every check.

## Everything at once

```bash
git clone https://github.com/jdhart81/viridis-research && cd viridis-research
# the commit that added this run, so Lean and Mathlib are the ones it was verified with
git checkout "$(git log --diff-filter=A --format=%H -1 -- runs/2026-12-19_P8/MANIFEST.sha256)"
# Lean toolchain and the Mathlib cache (pins in lean/lean-toolchain and lean/lake-manifest.json)
curl -sSfL https://elan.lean-lang.org/elan-init.sh | sh -s -- -y --default-toolchain none
(cd lean && lake exe cache get)
python3 -m engine.reproduce runs/2026-12-19_P8
```

`engine.reproduce` checks `MANIFEST.sha256`, re-runs every Lean check below, and reports the result
for each claim. Add `--docker` to run the checks in the same sandbox the verifier uses.

## Lean checks

- Toolchain `leanprover/lean4:v4.28.0`, Mathlib `8f9d9cff6bd728b17a24e163c9402775d9e6a365`.
- `lean/` in this folder holds each sealed statement module, the candidate proof, and the check file
  the verifier generated (`ViridisCheck.lean`), which asserts the statement match and prints the axioms.

### C1: `P8.LightBudget` (PROVEN)

- Statement: `lean/P8.LightBudget/Statement.lean` (sha256 `10b950fa3a1f37911c8c298775e2c5174f54e82f283c6ba2ca1f0d181a0b6b75`)
- Candidate: `proofs/P8.LightBudget.lean` (sha256 `00bc6e2dd1a77035e088bea68c150b3f65f6852eb441bb7ec9f120a552dd9862`)
- Verifier result: stage `passed`, axioms `Classical.choice, Quot.sound, propext`

## Re-executed analyses (TESTED)

The verifier ran each script below in a sandbox with no network, with this folder's `code/` and
`data/` as the only inputs, and compared the result files it produced with `results/`. The input
files and their sources are listed in `data_pins.json`; `certification.json` (`reexecution`) records
the hashes. To repeat it: `python3 -m engine.reexec runs/2026-12-19_P8` (add `--docker` for the
verifier's image, `docker/py/Dockerfile`).

- C2: `code/analyze.py`

## Paper

`paper.pdf` is the verifier's certification page followed by the compiled paper. To rebuild the paper,
run `latexmk -pdf -no-shell-escape main.tex` in `paper/`, with `docker/tex/viridis-lean.sty` on
`TEXINPUTS` (the verifier builds it in `docker/tex/Dockerfile`).
