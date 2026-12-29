# P33 · Learning and heat: what a power budget limits for a finite memory

The Intelligence Bound (Hart 2025) says, in its energy half, that a system cannot learn faster than
`P / (k_B T ln 2)` bits per second. Every Lean version of it takes that energy half as a premise. In
the Viridis canon the premise is the predicate `SatisfiesLandauerLimit`, whose own documentation says
it is "a predicate (hypothesis), not a derived fact". The version sealed here as
`P2.DecisionInformationCapacity` keeps it as a hypothesis too. So the bound has been a conjecture,
and it still is.

P33 asks what can be derived in place of that premise, starting from a rule of physics that is not
about bits at all.

## Finding 1: counted over a learner's history, there is no price per bit

The canon measures learning by the mutual information between the world and the learner's *path*, the
whole sequence of its states. Take a one-bit memory that flips whenever the bit it reads is 1. Every
flip is as likely as its reverse, so it gives off no heat. Yet the path of the memory records one bit
per step about what was read. With the path as the learner's record, the premise
`SatisfiesLandauerLimit` therefore fails for this device at zero power. The memory itself, at any one
time, holds nothing about the bits read (it starts from a random bit).

This does not say the premise is false for every system, and it does not refute the Intelligence
Bound as a physical conjecture. It says the premise cannot be derived for the path measure, even for a
memory of one bit.

## Finding 2: counted by what the memory holds, a bound follows

Count instead the gain in information between memory and world that the learner's own update causes,
with the world held fixed during the update, and add these gains over a run. Define heat by
microscopic reversibility (local detailed balance): a jump `m -> m'` gives the bath
`k_B T log(K(m -> m') / K(m' -> m))`. Then for a memory with `|M|` states, over `n` steps of length
`dt`, the mean gain in bits per second is at most

    P / (k_B T ln 2) + log2 |M| / (n dt)

where `P` is any upper limit on the mean heat given off per second. No energy price per bit is
assumed. The second term is the memory being filled once; it fades as the run gets longer.

## What is known, and what this project claims

The physics is not new. The second law for a system that learns about a changing environment is due to
Barato, Hartich and Seifert (2014, New Journal of Physics 16, 103024, arXiv:1405.7241) and Horowitz
and Esposito (2014, Physical Review X 4, 031015, arXiv:1402.3276). Goldt and Seifert (2017, Physical
Review Letters 118, 010601, arXiv:1611.09428) apply it to learning in neural networks; Still, Sivak,
Bell and Crooks (2012, Physical Review Letters 109, 120604, arXiv:1203.3271) treat prediction; Bennett
(1982, 2003) is the source for reversible devices that compute without a minimum cost. P33 states
these for a finite memory in discrete time and has a computer check the proof. At most the Lean proof
may be new; that has not been searched exhaustively and is not claimed.

## What a PROVEN label would and would not mean here

It certifies the mathematics of the two statements only. It does not certify:

- that any real learner, brain, computer or ecosystem obeys the model, or that microscopic
  reversibility at one fixed temperature describes it;
- a bound on any other measure of learning. Losses when the memory goes out of date are not
  subtracted, and the world's own energy costs are not counted;
- the factor `D` of the Intelligence Bound (`P * D / (k_B T ln 2)`), which is not part of this
  project;
- the Intelligence Bound. It stays labelled a conjecture. Any change to that wording is Justin
  Hart's decision, after the checks here have passed, and not something a run may make.

## Ladder

- Rung `known`: P33-T001 proposes the two statements, P33-T002 and P33-T003 prove them. Both sit on the
  known rung because the physics is published.
- No further rung is queued.

## Tasks

- **P33-T001** proposes `P33.ToggleMemory` and `P33.LearningPowerBound`, as specified in
  `context/STATEMENT_PROPOSAL.md`. Complete drafts are in `context/DRAFT_*.lean`.
- **P33-T002** proves `P33.ToggleMemory`.
- **P33-T003** proves `P33.LearningPowerBound`.

The proof tasks name no dependency on P33-T001. A proof task cannot start until its own statement is
sealed, so this is safe, and it means one statement held back does not hold up the proof of the other.

Seals follow the standing sealing policy (D-018). The project is not announceable: no LinkedIn post may
be made from it automatically.

## Reconciled with the canon, 29 December 2026

Since this project was drafted, the Viridis canon gained a hand-built proof of the same bound:
`FiniteMemoryIntelligenceBound.lean` (viridis-canon main `04afefb`, pull request 289), which also
proves the richness and conditional core statements queued in P34. That file carries no engine seal
and no verifier label. P33 remains the certified route: the statements here are sealed and proved by
the engine independently, and a run that proves `P33.LearningPowerBound` should name the canon file
as related work, not as its proof. Nothing here changes the status of the 2025 Intelligence Bound,
which stays a conjecture. Approved for the queue by Justin Hart on 29 December 2026.
