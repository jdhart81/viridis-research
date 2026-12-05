# Statement proposals for P15

Two statements, one Lean module each, over real numbers, finite sums and finite sets only, self-contained over
Mathlib. Keep every definition inside the statement's own namespace.

## P15.TrophicCap

E : Nat -> R with 0 <= E k for all k; e : Nat -> R with 0 <= e k <= 1 and E (k+1) <= e k * E k for all k.
Statement: (1) for all m, E m <= E 0 * prod k in range m, e k; (2) if e k <= ebar for all k then E m <= E 0 * ebar ^ m; (3) E (k+1) <= E k.

Check before proposing: Induction on m: E(m+1) <= e_m E_m <= e_m * E_0 * prod = E_0 * prod_{k<=m}; monotone because e_k <= 1 and E_k >= 0, which is a hypothesis: without it a negative level would break part 3.

Sanity check to include: E_0 = 10000 kJ, e = 0.1 per link: level 3 gets at most 10 kJ.
Negative control to describe: With an efficiency above 1 (energy created) part 3 fails; the cap needs e_k <= 1.

The rationale must say what the model leaves out: e_k are inputs; real webs have omnivory and imports that this chain model leaves out.

## P15.ChainLength

Reals E0 Emin ebar with 0 < Emin <= E0 and 0 < ebar < 1; natural m.
Statement: if Emin <= E0 * ebar ^ m then (m : R) <= Real.log (E0 / Emin) / Real.log (1 / ebar).

Check before proposing: Take logs of Emin <= E0 ebar^m: log Emin <= log E0 + m log ebar; log ebar < 0, divide and flip.

Sanity check to include: E0 = 10000, Emin = 10, ebar = 0.1: m <= log(1000)/log(10) = 3.
Negative control to describe: With ebar = 1 the bound divides by zero: chains are then unbounded in this model.

The rationale must say what the model leaves out: Emin is a modelled persistence need, not a measured one.

## Next rung: P15.PowerToBits (P15-T004, rung extension)

Combine P15.TrophicCap with the Landauer cost k_B T ln 2 per erased bit: the bit-erasure rate at level m is at most E_0 ebar^m / (k_B T ln 2) per unit time. This is Landauer arithmetic only; say plainly that it does not prove the Intelligence Bound, which stays a conjecture, and credit Landauer (1961) and Lindeman (1942).
