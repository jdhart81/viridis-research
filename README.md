# Viridis Research

**Part of [Viridis Conservation](https://viridisconservation.com).** Read the research findings at [viridisconservation.com/findings](https://viridisconservation.com/findings). Viridis's [paid services](https://viridisconservation.com/services) are separate from this open project.

**Working papers, not peer reviewed. Nothing here is field-validated.** A PROVEN
label means a Lean 4 proof of a statement sealed in advance; it does not mean a
result is new, and several results are formalizations of known mathematics.

This is the public research record of Viridis North LLC. Every night an AI research
agent works on one task from a project. It writes a full paper and a
reproducible package. An automated verifier then decides what that paper has
actually established. Each night leaves **one** record in this repository, and
the record is never edited.

| Where | What |
|---|---|
| `runs/<date>_<project>/` | One folder per night. It holds `paper.pdf` (certification page first), the sources, Lean proofs, `certification.json`, `provenance.json`, `REPRODUCE.md` and `MANIFEST.sha256` |
| `outcomes/<date>.json` | Exactly one per day: MERGED, IDLE or FAILED, with the reason |
| `projects/` | Research programs and their task ladders |
| `lean/ViridisStatements/` + `statements/registry.json` | Sealed formal targets, fixed before any proof attempt |
| `decisions/` | Requests and Justin Hart's recorded yes/no answers (the only source of authority) |
| `releases/` | Weekly publication records (GitHub Release, Zenodo, LinkedIn) |

## What the labels mean

| Label | Meaning |
|---|---|
| **ASSUMED** | Not verified. This is the default for every claim |
| **PROVEN** | A Lean 4 proof of a sealed statement. It compiles with the pinned toolchain, matches the statement definitionally, uses only `propext`, `Classical.choice` and `Quot.sound`, and is replayed through the kernel |
| **TESTED / REPLICATED** | Re-executed by the verifier. Not yet enabled, so empirical claims are ASSUMED for now |
| **ENDORSED / ADOPTED** | Given by people, by recorded decision |

Novelty is never a label. A sealed statement that one of the simple probe
tactics can already close is marked **TRIVIAL**. See `docs/CERTIFICATION.md`.

## Reproduce a run

```bash
curl -sSfL https://elan.lean-lang.org/elan-init.sh | sh -s -- -y --default-toolchain none
(cd lean && lake exe cache get)
python3 -m engine.reproduce runs/<date>_<project>
```

A run is reproduced with the Lean and Mathlib it was verified with. If the
repository has since moved to newer pins, `engine.reproduce` stops and prints
the commit to check out. Each run's `REPRODUCE.md` has the exact commands.

## How it works

The research engine that runs the agent is private. The verifier kit in
`engine/` is public: the Lean checker, the sandbox, and the reproduce tool.
Anyone can re-check any run with it, and none of the labels depends on trusting
the private code. `docs/CERTIFICATION.md` defines the labels, and
`docs/PUBLICATION_POLICY.md` sets out when results go to Zenodo and LinkedIn.

`index/certified.json` lists what this record has certified: every sealed
statement with its status and proof run, and every TESTED claim. It is computed
from the files in this repository and refreshed with each engine commit. Check
it with `python3 -m engine.certified_index --check`. Other Viridis systems take
the status of a result from this file at a named commit, not from prose.

Everything in `runs/`, `projects/` and `lean/` is open for others to build on,
with attribution, under CC BY 4.0.

## Part of the Viridis open-source commons

For the curated collection of machine-checked results, see [Viridis Canon](https://github.com/jdhart81/viridis-canon). [ViridisOS](https://github.com/jdhart81/viridisos) runs DOI-backed decision modules you can recompute.

This project is one of a connected set of open tools from Viridis. Each stands on its own; together they run from field evidence to checked decisions.

**Conservation commons**

- [VergeCommon](https://github.com/jdhart81/verge-common): community conservation co-ops with consent-based land mapping, field evidence and group decisions
- [Dendritic Forest Management (DFM)](https://github.com/jdhart81/hdfm-framework): compare forest-retention options around roads and waterways, with traceable inputs and portable reports
- [Global Soil Intelligence Project (GSIP)](https://github.com/global-soil-intelligence/gsip): contribute soil observations and explore open soil maps with explicit uncertainty

**Verifiable science**

- [Viridis Canon](https://github.com/jdhart81/viridis-canon): machine-checked Lean 4 mathematics for ecological decisions, with a DOI for every result
- [ViridisOS](https://github.com/jdhart81/viridisos): open reference runtime for DOI-backed decision modules and recomputable results
- **Viridis Research** (this repository): the nightly public research record, each claim labeled by what a verifier actually checked
- [ProofLens](https://github.com/jdhart81/prooflens): see what a Lean statement means before reading the proof

**Agent tools**

- [Viridis Agent Fleet](https://github.com/jdhart81/viridis-agent-fleet): open-source MCP agents with deterministic, auditable cores
- [EnergyAI MCP](https://github.com/jdhart81/energyai-mcp): energy-planning estimates and incentive sources for AI agents

Browse every project on the [Viridis profile](https://github.com/jdhart81). If this one is useful to you, a star helps other people find it.

## Credit and disclosure

The research program is directed by Justin D. Hart (Viridis North LLC,
ORCID 0009-0008-3082-2482), who is the accountable author. Every statement is
sealed by his decision: either his own approval of that statement, or a standing
policy he set by a recorded decision for statements the verifier has vetted
(`index/certified.json` marks which, as `sealed_by`). Papers and proofs are drafted by an AI research agent (Claude,
by Anthropic, run through Claude Code; the version is pinned in
`config/engine.json` and each run's `provenance.json` records the session).
Formal proof search may use Aristotle (Harmonic); each run says whether it did.
Labels come from the automated verifier, not the agent. No AI system is listed
as an author.

Code is under the MIT license ([LICENSE](LICENSE)). Papers and data are under CC BY 4.0.
Each project's living paper gets its own Zenodo concept DOI at its first weekly
publication; cite the run's Zenodo record, or this engine via [CITATION.cff](CITATION.cff).
