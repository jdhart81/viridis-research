# Extension statement for P30 (rung: extension)

Queued behind P30.RegenerationReach and P30.TwoNodeGap. Proposed by P30-T004 only after both are
PROVEN.

## P30.SourceMixing

Between two nodes s apart (the setting of P30.TwoNodeGap), the seed rain at x comes from the
near node with weight w and from the far node with weight 1 - w, where
w L s x := Real.exp (-(x / L)) / (Real.exp (-(x / L)) + Real.exp (-((s - x) / L))).
The effective number of source nodes is the inverse Simpson index (Hill number of order 2),
neff w := 1 / (w ^ 2 + (1 - w) ^ 2).

Statement: for reals L s x with 0 < L and 0 <= s, and any w0 with 0 <= w0 <= 1:

1. Bounds. 0 < w L s x < 1, and 1 <= neff w0 <= 2.
2. Evenness. neff w0 = 2 iff w0 = 1/2.
3. Where it is even. w L s x = 1/2 iff x = s / 2, so neff (w L s x) = 2 iff x = s / 2.
4. The trade. At x = s / 2 the seed rain pair is smallest (P30.TwoNodeGap part 1) and neff is
   largest: the sparsest point of the gap is where the two sources mix most evenly.
5. Many nodes. For k >= 1 weights w_i >= 0 summing to 1, 1 <= 1 / (sum of w_i ^ 2) <= k, with
   the upper bound reached when every w_i = 1/k.

Check before proposing: w0^2 + (1 - w0)^2 = 1 - 2 w0 (1 - w0), which lies in [1/2, 1] on [0, 1]
and equals 1/2 only at w0 = 1/2. Part 3: w = 1/2 iff the two exponentials are equal iff
x/L = (s - x)/L. Part 5 is the Cauchy-Schwarz bound sum w_i^2 >= 1/k and sum w_i^2 <= (sum w_i)^2.

Sanity check: w0 = 1/2 gives neff = 2; w0 = 1 gives neff = 1; w0 = 1/4 gives neff = 8/5. With
k = 4 equal weights of 1/4, neff = 4. Negative control: weights that do not sum to 1 (all w_i = 1,
k = 2) give 1/2, below the lower bound, so the normalisation is needed.

The rationale must say: treating each node as one source is a simplification (a node holds many
mother trees, and their relatedness and pollen flow set the genetic diversity of the seed, which
neff of nodes does not measure); credit Hill (1973, Ecology 54) for the diversity numbers and the
effective number of pollen donors in Smouse et al. (2001, Evolution 55) as the genetic analogue.
Cite P17 for seed-mix design and effective size, and P14 for diversity as information. Nothing
here certifies any seed source, seed mix or genetic outcome.
