# Extension statement for P32 (rung: extension)

Queued behind P32.IslandEquilibrium and P32.OneMigrant. Proposed by P32-T004 only after both are
PROVEN.

## P32.NodeSpacing

Two old-growth nodes stand s apart. The share of each node's gene copies that arrive from the
other each generation (by seed and pollen together) falls with spacing as
mig m0 L s := m0 * exp(-s / L), with share m0 at zero spacing (0 < m0 <= 1) and mean dispersal
distance L > 0, as in the exponential seed-rain profile of P30.RegenerationReach. Plug this
migration rate into the island model of P32.IslandEquilibrium (fstar N m), with effective size
N >= 1 per node.

Statement: for reals N m0 L s with 1 <= N, 0 < m0 <= 1, 0 < L and 0 <= s:

1. Migration falls with distance. 0 < mig m0 L s <= m0 <= 1, and for every s' with s <= s',
   mig m0 L s' <= mig m0 L s.
2. One-migrant spacing. 1 <= N * mig m0 L s iff s <= L * log (N * m0). When N * m0 < 1 the
   right side is negative, so no spacing s >= 0 qualifies.
3. Differentiation stays low. If s <= L * log (N * m0) then fstar N (mig m0 L s) < 1 / 5.
4. Farther apart, more divergent. For every s' with s <= s', fstar N (mig m0 L s) <=
   fstar N (mig m0 L s').

Check before proposing: (1) exp is positive and decreasing in s. (2) N * m0 * exp(-s/L) >= 1 iff
exp(-s/L) >= 1/(N m0) iff -s/L >= -log(N m0) iff s <= L log(N m0), using that log is monotone
and N m0 > 0. (3) is (2) with P32.OneMigrant part (2). (4) is (1) with P32.IslandEquilibrium
part (3).

Sanity check: N = 100, m0 = 1/10, L = 50 m: N m0 = 10, so the one-migrant spacing is
50 log 10, about 115 m; at that spacing fstar is about 0.198 < 1/5. With m0 = 1/200 (N m0 = 1/2)
no spacing qualifies, even s = 0. Illustrative magnitudes, not field values.
Negative control: with m0 = 0 there is no migration at any spacing and differentiation goes to
fixation (P32.IslandEquilibrium part (4)), so 0 < m0 is needed; and the result says nothing for
N * m0 < 1 except that the spacing set is empty.

The rationale must say: two nodes in a network are not an infinite set of islands, so plugging a
distance-dependent rate into the island-model equilibrium is a modelling choice, and the
stepping-stone model (Kimura and Weiss 1964) and isolation by distance (Wright 1943) give larger
differentiation at the same m; seed and pollen have different dispersal kernels and often fat
tails (Ennos 1994; Clark et al. 1999 for seed), so one exponential is a simplification; the
migration share m0 and the dispersal length L are field inputs. Cite P30.RegenerationReach and
P30.TwoNodeGap for the dispersal profile and P6 for the corridor graph. Nothing here certifies
any node spacing, seed-transfer plan or genetic outcome.
