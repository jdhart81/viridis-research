# Statement proposals for P33 (rung known)

Two statements, one Lean module each, finite sums only, self-contained over Mathlib. Every definition
stays inside the statement's own namespace, so the few definitions both need are written out in both.

## P33.ToggleMemory

**In one sentence.** A one-bit memory that starts from a random bit and flips whenever it reads a 1
gives off no heat, yet the full sequence of its states records one bit per step about the fair bits it
read, while the memory at any one time holds nothing about them; so no positive energy price per bit
holds when the bits counted are those in a learner's history.

**The text.** `inputs/context/DRAFT_ToggleMemory.lean` is a complete draft module. It compiled under
Lean 4.28.0 at the pinned Mathlib revision with the narrower imports it needs. Propose it as it
stands, unless you find a fault. If you do, propose the corrected statement and explain the change in
the rationale.

**Parts**, for every number of steps n:

1. the memory follows the jump probabilities `K`, and every step gives off heat 0;
2. `I(history; world) = n log 2` (nats);
3. `I(memory at time t; world) = 0` for every `t <= n`;
4. for `n >= 1` and every `eps > 0`, `eps * I(history; world) <= heat` is false.

**Check before proposing.** The history fixes the inputs (`w t = mem t xor mem (t+1)`), so
`H(history) = (n+1) log 2 = H(history, world)` and `H(world) = n log 2`; part 2 follows. For part 3,
`mem t` is the starting bit xor something fixed by the world, so it is a fair bit whatever the world
is. The kernel is symmetric, `K b m m' = K b m' m`, so every log ratio is `log 1` or `log (0/0)`; the
second only meets jumps of probability 0 and adds 0.

**Sanity checks to keep** (all in the draft): a worked three-step run; the kernel sums to 1; the kernel
is symmetric; two runs with the same history are the same.

**Negative controls to describe.** (a) With jump probabilities 3/4 and 1/4 in place of 1 and 1 the same
rule gives heat `log 3` for the likelier jump, so heat is not zero by definition. (b) From a known
starting bit the memory holds the parity of what it read, one full bit, so the random start in part 3
is needed.

**The rationale must say:** that this is elementary and the physics is known (credit Bennett 1982 and
2003 for reversible devices, and Horowitz and Esposito 2014 and Barato, Hartich and Seifert 2014 for
the difference between information in a path and information in a state); that the cost of supplying
the bits or of recording the history elsewhere is outside the model; that part 4 follows at once from
parts 1 and 2; that it concerns how information is counted, and neither refutes nor proves the
Intelligence Bound, which stays a conjecture.

## P33.LearningPowerBound

P33.ToggleMemory shows why learning is counted here by what the memory holds and not by what its history
shows.

**In one sentence.** For a learner with a finite memory that only reads its world, whose every
possible jump can also run backwards, the information its memory gains in its own updates, added up
over a run and divided by the time, is at most (heat given off per second) / (k_B T ln 2) bits per
second plus the size of its memory in bits divided by the length of the run.

**The text.** `inputs/context/DRAFT_LearningPowerBound.lean` is a complete draft module. It compiled
under Lean 4.28.0 at the pinned Mathlib revision with the narrower imports it needs. Propose it as it
stands, unless you find a fault. If you do, propose the corrected statement and explain the change in
the rationale.

**Parts:**

1. one step: `learned <= heat + H(M') - H(M)` (nats; heat in units of k_B T);
2. for `n >= 1` steps of length `dt`, if `k_B T` times the total heat is at most `P n dt`, the mean gain
   in bits per second is at most `P / (k_B T log 2) + log2 |M| / (n dt)`;
3. some one-bit learner gains a full bit at zero heat, so the memory term cannot be dropped;
4. some one-bit learner gains at least a fixed positive amount in every step for ever, with bounded
   heat, so the bound is not empty.

**Inputs from physics, stated as definitions or hypotheses and not derived:** heat is the log ratio of
forward and backward jump probabilities (local detailed balance); one bath at one fixed temperature; a
step is one jump under fixed conditions, so a slowly driven operation is a sequence of steps; the world
does not change during an update.

**Is the conclusion assumed?** No. There is no price per bit among the hypotheses, and no field of
`Update` or `Run` mentions information or energy. Say so in the rationale and check it.

**Check before proposing.** Part 1: for fixed `w`, with `p` the law before and `q` the law after, use
`a - b <= a log (a / b)` with `a = p(m) K(m, m')` and `b = q(m') K(m', m)`, sum over `m, m'` (both sides
sum to the same total), then over `w`. This gives `H(M, W) - H(M', W) <= heat`; the marginal of `W` does
not change. Part 2: sum part 1 over the run; `H(M)` telescopes because the world's changes keep the
law of the memory; `0 <= H <= log |M|`.

**Sanity checks to keep** (all in the draft): zero heat for the toggle; heat `(3/4) log 3` for a memory
relaxing from its unlikely state; the size of the bound for one watt at 300 K.

**Negative controls to describe.** (a) Reversible support (`rev`) is needed: copying the world bit over
a random memory bit with a one-way kernel gains `log 2`, leaves `H(M)` unchanged, and would be given
heat 0 by `log (1/0) = 0`; the true cost is not finite. (b) Reading only is needed: a learner that swaps
its memory with a fresh tape gains one bit about the tape's old contents at every step for no heat, by
using up the tape. (c) Path information is not bounded: P33.ToggleMemory.

**The rationale must say:** the physics is already published (credit Barato, Hartich and Seifert 2014;
Horowitz and Esposito 2014; Goldt and Seifert 2017; Still et al. 2012), and at most the Lean proof may
be new; gains are added up and losses between updates are not subtracted; the world may change between
updates in any way, even depending on the memory; `P` is heat given off, not power supplied; nothing is
said about the factor `D`, about any real system, or about whether power is spent on learning; the
Intelligence Bound stays a conjecture.
