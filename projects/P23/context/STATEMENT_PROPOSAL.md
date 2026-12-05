# Statement proposals for P23

Two statements, one Lean module each, over real numbers, finite sums and finite sets only, self-contained over
Mathlib. Keep every definition inside the statement's own namespace.

## P23.SecondaryExtinction

Types A B with DecidableEq; partners : A -> Finset B; R R' : Finset B. Definition: lost R := {a | partners a ⊆ R} (as a Set or Finset over a Fintype A).
Statement: (1) a ∈ lost R iff partners a ⊆ R; (2) R ⊆ R' -> lost R ⊆ lost R'.

Check before proposing: Subset transitivity.

Sanity check to include: Pollinator x visits {oak, cherry}; removing {oak} keeps x, removing {oak, cherry} loses x.
Negative control to describe: A consumer with an empty partner set is counted as lost for every R; the rationale must say this edge case.

The rationale must say what the model leaves out: obligate dependence only; partial dependence and rewiring are left out.

## P23.GeneralistBuffer

Types A B; partners : A -> Finset B; R : Finset B.
Statement: R.card < (partners a).card -> ¬ (partners a ⊆ R).

Check before proposing: A subset is never larger than its superset (Finset.card_le_card).

Sanity check to include: A fungus partnered with 5 tree species survives any 4 losses.
Negative control to describe: With d = 0 there is nothing to buffer; the statement is about d >= 1 in practice.

The rationale must say what the model leaves out: counts partners, not interaction strengths.

## Next rung: P23.NetworkRobustness (P23-T004, rung extension)

Define the robustness of a network as the fraction of consumers surviving after removing the k most connected partners, prove it is nonincreasing in k, and compare random against targeted removal on finite examples. Link P6 (corridors as networks) and P2. Credit Memmott et al. (2004) and Simard on mycorrhizal networks, keeping claims about tree-to-tree transfer out of the statement.
