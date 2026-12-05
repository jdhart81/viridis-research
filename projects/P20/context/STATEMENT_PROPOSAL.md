# Statement proposals for P20

Two statements, one Lean module each, over real numbers, finite sums and finite sets only, self-contained over
Mathlib. Keep every definition inside the statement's own namespace.

## P20.CoverageSubmodular

Types alpha beta with DecidableEq beta; cover : alpha -> Finset beta. Definition: cov (A : Finset alpha) := (A.biUnion cover).card.
Statement: for A ⊆ B and any x: (1) cov A <= cov B; (2) cov (insert x B) - cov B <= cov (insert x A) - cov A.

Check before proposing: New species from x relative to B are a subset of new species relative to A because A's union is inside B's.

Sanity check to include: Parcels a {1,2,3}, b {3,4}, x {3,4,5}: gain of x after {a} is 2, after {a,b} is 1.
Negative control to describe: Counting area with overlaps double-counted (sum of parcel areas) is additive, not submodular; the gain needs the union.

The rationale must say what the model leaves out: species lists per parcel are inputs; occupancy errors (P16) carry through.

## P20.BestSingleParcel

Types alpha beta with DecidableEq beta; cover : alpha -> Finset beta; A : Finset alpha with A.Nonempty.
Statement: there is x in A with (A.biUnion cover).card <= A.card * (cover x).card.

Check before proposing: The union's size is at most the sum of the sizes, which is at most k times the largest.

Sanity check to include: Three parcels covering 12 species together: one of them covers at least 4.
Negative control to describe: With A empty the statement is vacuous; it needs at least one parcel.

The rationale must say what the model leaves out: equal cost per parcel; budgets with unequal costs are the extension.

## Next rung: P20.GreedyGuarantee (P20-T004, rung extension)

Building on P20.CoverageSubmodular and P20.BestSingleParcel, prove the classical bound: k greedy picks cover at least (1 - (1 - 1/k)^k) >= 1 - 1/e of the best k-parcel coverage. Credit Nemhauser, Wolsey and Fisher (1978) and the reserve-selection literature (Margules and Pressey 2000); it is a known result, verified by computer if proved. Link P6 corridors and P7 thresholds as the coverage targets.
