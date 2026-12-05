# Statement proposals for P14

Two statements, one Lean module each, over real numbers, finite sums and finite sets only, self-contained over
Mathlib. Keep every definition inside the statement's own namespace.

## P14.SimpsonBounds

Natural n with 1 <= n; p : Fin n -> R with 0 <= p i and sum p = 1. Definition: simpson p := sum i, p i ^ 2.
Statement (conjunction): (1) 1/n <= simpson p; (2) simpson p <= 1; (3) if p i = 1/n for all i then simpson p = 1/n.

Check before proposing: Cauchy-Schwarz gives (sum p)^2 <= n * sum p^2, so 1 <= n*S; p_i^2 <= p_i because 0 <= p_i <= 1, so S <= sum p = 1.

Sanity check to include: n = 4, p = (0.4, 0.3, 0.2, 0.1): S = 0.30, D = 3.33, inside [1, 4]. Even community n = 4: S = 0.25, D = 4.
Negative control to describe: Without sum p = 1 (for example raw counts) both bounds fail: counts (2, 2) give sum of squares 8.

The rationale must say what the model leaves out: the index summarises abundance only, not species identity, function or rarity.

## P14.Replication

Naturals m n; p : Fin m -> R and r : Fin n -> R, nonnegative, each summing to 1, with sum p^2 = s and sum r^2 = s.
Definition: pooled := Fin.append (fun i => p i / 2) (fun j => r j / 2).
Statement: (1) sum pooled = 1; (2) sum (pooled k)^2 = s / 2.

Check before proposing: Each term is halved, so its square is quartered: (s + s)/4 = s/2; the masses add to (1 + 1)/2 = 1.

Sanity check to include: Two even communities of 4 species each (s = 1/4): pooled s = 1/8, diversity 8 = 2 * 4.
Negative control to describe: If the two communities share species, the pooled diversity is less than double; disjointness is required.

The rationale must say what the model leaves out: species are counted as distinct labels; shared or cryptic species break the premise.

## Next rung: P14.InformationBudget (P14-T004, rung extension)

Rename D = 1/S as 2^H2 with H2 = -log2(S) the order-2 Renyi entropy in bits, and prove H2 <= log2 n, with equality for the even community, building on P14.SimpsonBounds. Connect it to the bits needed to identify a random individual's species; say plainly that this is information accounting, not a claim of the Intelligence Bound, which stays a conjecture.
