# Statement proposals for P13

Two statements, one Lean module each, about real numbers and finite sums only, self-contained over
Mathlib. Keep every definition inside the statement's own namespace.

## P13.CommonsDilemma

Natural n with 2 ≤ n; real r e with 1 < r, r < n, 0 < e. Contributions x : Fin n → ℝ with
0 ≤ x j ≤ e for all j.
Definition: payoff (x i) := e - x i + (r / n) * ∑ j, x j.

Statement: a conjunction of three parts.

1. Unit loss. For every i, every x, and every y : Fin n → ℝ that equals x except y i = x i + d with
   d ≥ 0: payoff y i = payoff x i - d * (1 - r / n).
2. Free-riding pays. For every i and x with x i > 0, setting x i to 0 (others unchanged) strictly raises
   payoff i.
3. Cooperation pays the group. With x j = e for all j, every payoff is r * e; with x j = 0 for all j,
   every payoff is e; and r * e > e.

Check before proposing: changing x i by d changes ∑ x j by d, so payoff changes by −d + (r/n)·d;
1 − r/n > 0 because r < n.

Sanity check to include: n = 4, r = 2, e = 10. All contribute: each gets 20. One keeps everything while
the other three contribute: that one gets 10 + (2/4)·30 = 25 > 20.
Negative control to describe: with r ≥ n part 2 fails (contributing no longer costs the individual), so
the dilemma needs r < n.

The rationale must say that payoffs are money-like and linear, play is one-shot, and r and e are inputs.

## P13.ProportionalShare

Natural n; c : Fin n → ℝ with 0 ≤ c j; C := ∑ j, c j with 0 < C; real V with 0 ≤ V.
Definition: share (i) := V * c i / C.

Statement: a conjunction of three parts.

1. Budget balance. ∑ i, share i = V.
2. Monotone. For all i j with c i ≤ c j: share i ≤ share j.
3. Nobody loses. If C ≤ V then for all i: c i ≤ share i.

Check before proposing: ∑ V·c_i/C = V·C/C = V; part 3 because V/C ≥ 1 and c_i ≥ 0.

Sanity check to include: contributions 1 and 3, V = 8: shares 2 and 6, sum 8, each ≥ contribution.
Negative control to describe: an equal split V/n fails part 3: contributions 1 and 3, V = 4.4 gives 2.2
each, and the second member loses 0.8.

The rationale must say that contributions are measured in the same unit as V, that the rule ignores need
and effort not counted in c, and credit the proportional rule in the cost- and surplus-sharing
literature (Moulin).

## Next rung: P13.MatchingFix (P13-T004, rung extension)

Add a per-unit match m ≥ 0 paid to each contributor: payoff_m (x i) := payoff (x i) + m * x i. State and
prove that if m ≥ 1 − r/n then raising one's own contribution never lowers one's payoff (full
contribution is a best response for everyone), that with m > 1 − r/n it strictly raises it, and that the
total match paid at full contribution is m·n·e. Build on `P13.CommonsDilemma`; do not restate it.
Before writing the Lean, search the literature you can reach on matching and subsidy mechanisms for
public goods and record with citations what you found; if it is already published, say so and credit it.
