# Statement proposals for P32

Two statements, one Lean module each, over real numbers, self-contained over Mathlib. No special
functions are needed. Keep every definition inside the statement's own namespace. Both use
q := (1 - m) ^ 2 (the chance that neither gene copy drawn in a node is a migrant) and
a := 1 / (2 * N) (the chance that two copies drawn in a node coalesce in the last generation).

## P32.IslandEquilibrium

Reals N m with 1 <= N and 0 < m <= 1. Definitions:
step N m F := (1 - m) ^ 2 * (1 / (2 * N) + (1 - 1 / (2 * N)) * F) (one generation of Wright's
island model: drift raises F, immigration from the common pool lowers it) and
fstar N m := (1 - m) ^ 2 / ((1 - m) ^ 2 + 2 * N * (1 - (1 - m) ^ 2)).
Statement:
(1) the denominator of fstar N m is positive, step N m (fstar N m) = fstar N m,
    0 <= fstar N m and fstar N m < 1;
(2) contraction: for every real F,
    |step N m F - fstar N m| <= (1 - m) ^ 2 * (1 - 1 / (2 * N)) * |F - fstar N m|, and for every
    natural t, |step N m^[t] F - fstar N m| <= ((1 - m) ^ 2 * (1 - 1 / (2 * N))) ^ t * |F - fstar N m|;
(3) more migration or a larger node means less differentiation: for every m' with m <= m' <= 1,
    fstar N m' <= fstar N m, and for every N' with N <= N', fstar N' m <= fstar N m;
(4) no migration: step N 0 1 = 1, and for every F < 1, F < step N 0 F (drift alone raises F
    towards fixation).

Check before proposing: (1) with q in [0, 1) and N >= 1, the denominator q + 2N(1 - q) > 0;
the fixed-point equation q(a + (1 - a)F) = F gives F (1 - q + q a) = q a, and multiplying top and
bottom of fstar by a gives the same value; fstar < 1 because 1 - q > 0. (2) step is affine in F
with slope q(1 - a) in [0, 1), so step F - fstar = q(1 - a)(F - fstar); iterate by induction.
(3) fstar = q / (q + 2N(1 - q)) rises with q and q = (1 - m)^2 falls as m rises on [0, 1]
(handle q = 0, where fstar = 0); for fixed q > 0 it falls as N rises. (4) step N 0 F - F =
(1 - F) / (2N).

Sanity checks to include: N = 50, m = 1/100 gives fstar = 9801 / 29701 (about 0.330);
N = 100, m = 1/100 gives fstar = 9801 / 49601 (about 0.198); m = 1 gives fstar = 0 for every N.
Illustrative magnitudes, not field values.
Negative control to describe: with m = 0 there is no fixed point below 1 (part (4)), so the
hypothesis 0 < m is needed for fstar < 1; and with N < 1/2 the factor 1 - 1/(2N) is negative and
step is no longer a contraction onto [0, 1], which is why N >= 1 is assumed.

The rationale must say what the model leaves out: many equal nodes exchanging with one common pool
(no isolation by distance; credit Kimura and Weiss 1964 for the stepping-stone model), discrete
generations, no selection, no mutation; N is an effective size and m a per-generation rate, both
field inputs. Credit Wright (1931, 1951) and Malécot (1948) for the model, and cite P17 for drift
within one node.

## P32.OneMigrant

Reals N m with 1 <= N and 0 < m <= 1, with fstar as in P32.IslandEquilibrium (define it again
inside this statement's namespace).
Statement:
(1) fstar N m < 1 / (1 + 4 * N * m) (the exact island-model equilibrium lies strictly below
    Wright's approximation);
(2) one migrant per generation: if 1 <= N * m then fstar N m < 1 / 5;
(3) for every k > 0, if k <= N * m then fstar N m < 1 / (1 + 4 * k).

Check before proposing: (1) both denominators are positive, so the claim is
q (1 + 4Nm) < q + 2N(1 - q), that is 4Nm q < 2N(1 - q), that is 2 m q < 1 - q = m (2 - m),
that is 2 (1 - m)^2 < 2 - m (dividing by m > 0), that is m (2m - 3) < 0, true for 0 < m <= 1.
(2) and (3) follow because 1 / (1 + 4x) falls as x rises.

Sanity checks to include: N = 50, m = 1/100 (Nm = 1/2): fstar = 9801 / 29701 < 1/3;
N = 1000, m = 1/1000 (Nm = 1): fstar is about 0.19976 < 1/5; N = 100, m = 1/100 (Nm = 1):
fstar = 9801 / 49601 < 1/5. Illustrative magnitudes, not field values.
Negative control to describe: the bound is about the model, not about data. Inverting it to read
Nm off a measured F_ST is not licensed (Whitlock and McCauley 1999): unequal node sizes,
isolation by distance, selection or recent founding all break the link. And with m = 0 the
bound reads fstar < 1 while the true long-run F is 1 (part (4) of P32.IslandEquilibrium), which
is why 0 < m is assumed.

The rationale must say that one migrant per generation is a rule of thumb, not a target the
mathematics certifies (credit Mills and Allendorf 1996 and Wang 2004, who argue for more than one
migrant in real populations, and Frankham et al. 2017 for current guidance), and that gene flow
can also swamp local adaptation (cite P25). Cite P17 for drift within a node and P30 for how far
seed travels.
