# Reproduce `runs/2026-12-12_P29a49020653945`

Run date 2026-12-12. Verified by engine version `787bb4af01e1`; the verifier kit in this repository
(`engine/lean_check.py`, `engine/reproduce.py`) re-runs every check.

## Everything at once

```bash
git clone https://github.com/jdhart81/viridis-research && cd viridis-research
# the commit that added this run, so Lean and Mathlib are the ones it was verified with
git checkout "$(git log --diff-filter=A --format=%H -1 -- runs/2026-12-12_P29a49020653945/MANIFEST.sha256)"
# Lean toolchain and the Mathlib cache (pins in lean/lean-toolchain and lean/lake-manifest.json)
curl -sSfL https://elan.lean-lang.org/elan-init.sh | sh -s -- -y --default-toolchain none
(cd lean && lake exe cache get)
python3 -m engine.reproduce runs/2026-12-12_P29a49020653945
```

`engine.reproduce` checks `MANIFEST.sha256`, re-runs every Lean check below, and reports the result
for each claim. Add `--docker` to run the checks in the same sandbox the verifier uses.

## Lean checks

- Toolchain `leanprover/lean4:v4.28.0`, Mathlib `8f9d9cff6bd728b17a24e163c9402775d9e6a365`.
- `lean/` in this folder holds each sealed statement module, the candidate proof, and the check file
  the verifier generated (`ViridisCheck.lean`), which asserts the statement match and prints the axioms.

### C1: `P29.StandingRatchet` (PROVEN)

- Statement: `lean/P29.StandingRatchet/Statement.lean` (sha256 `22fa411f3e75fc1118704cbbbbb6e65f6b54a016617cff300bff652e983a7c5b`)
- Candidate: `proofs/P29.StandingRatchet.lean` (sha256 `4d659c54901ae69c0c387653d6c14ab22e2ab8ac33ecba5130b46d3b73af9be4`)
- Verifier result: stage `passed`, axioms `Classical.choice, Quot.sound, propext`

## Re-executed analyses (TESTED)

The verifier ran each script below in a sandbox with no network, with this folder's `code/` and
`data/` as the only inputs, and compared the result files it produced with `results/`. The input
files and their sources are listed in `data_pins.json`; `certification.json` (`reexecution`) records
the hashes. To repeat it: `python3 -m engine.reexec runs/2026-12-12_P29a49020653945` (add `--docker` for the
verifier's image, `docker/py/Dockerfile`).

- C2: `code/test_nucleation.py`

## Paper

`paper.pdf` is the verifier's certification page followed by the compiled paper. To rebuild the paper,
run `latexmk -pdf -no-shell-escape main.tex` in `paper/`, with `docker/tex/viridis-lean.sty` on
`TEXINPUTS` (the verifier builds it in `docker/tex/Dockerfile`).
