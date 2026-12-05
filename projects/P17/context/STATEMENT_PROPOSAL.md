# Statement proposals for P17

Two statements, one Lean module each, over real numbers, finite sums and finite sets only, self-contained over
Mathlib. Keep every definition inside the statement's own namespace.

## P17.HeterozygosityDecay

H : Nat -> R with 0 <= H 0; N : Nat -> R with 1 <= N t and H (t+1) = (1 - 1/(2 * N t)) * H t.
Statement: (1) H t = H 0 * prod i in range t, (1 - 1/(2 * N i)); (2) H (t+1) <= H t; (3) if N i = c for all i then H t = H 0 * (1 - 1/(2*c))^t.

Check before proposing: Induction on t; each factor lies in [1/2, 1) because N >= 1, so H stays nonnegative and decreases.

Sanity check to include: N = 50, H_0 = 0.8, t = 20: H_20 = 0.8 * 0.99^20 = 0.654.
Negative control to describe: With N < 1/2 the factor is negative: the model needs N >= 1 (or at least N > 1/2).

The rationale must say what the model leaves out: Wright-Fisher drift only: no mutation, migration or selection; N is the effective, not census, size.

## P17.HarmonicNe

Natural t with 1 <= t; N : Fin t -> R with 0 < N i. Definition: ne N := t / sum i, 1 / N i.
Statement: (1) min_i N i <= ne N; (2) ne N <= (sum N) / t; (3) ne N <= t * N j for every j.

Check before proposing: Each 1/N_i <= 1/min gives (1); AM-HM gives (2); sum 1/N_i >= 1/N_j gives (3).

Sanity check to include: N = (1000, 1000, 10): Ne = 3/(0.001+0.001+0.1) = 29.4, near the bottleneck, far below the mean 670.
Negative control to describe: Using the arithmetic mean instead overstates Ne 23-fold here, which is the planning error the statement guards against.

The rationale must say what the model leaves out: census and effective size differ; N_i here are effective sizes per generation.

## Next rung: P17.SeedMix (P17-T004, rung extension)

With heterozygosity H(p) = 1 - sum p_a^2 at a locus, prove that a seed mix with weights w_j over sources with allele frequencies p_j has H(sum w_j p_j) >= sum w_j H(p_j) (concavity), with the gain equal to the weighted spread between sources. Build on P17.HeterozygosityDecay and link to P14.SimpsonBounds (H = 1 - S). Search the provenance and seed-zone literature (for example composite and admixture provenancing) and credit it; say that local adaptation can make a mix worse in the field, which the statement does not cover.
