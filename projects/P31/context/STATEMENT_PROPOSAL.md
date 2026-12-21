# Statement proposals for P31

Two statements, one Lean module each, over real numbers (and a natural number of cuts in the
second), self-contained over Mathlib. No special functions are needed. Keep every definition
inside the statement's own namespace.

## P31.CoreArea

Reals a b d with 0 < a, 0 < b, 0 <= d, 2 * d <= a and 2 * d <= b. Definitions:
core a b d := (a - 2 * d) * (b - 2 * d) (the interior left once an edge band of depth d is removed
from every side of an a by b rectangle) and edge a b d := a * b - core a b d.
Statement:
(1) 0 <= core a b d, core a b d <= a * b, and edge a b d = 2 * d * (a + b) - 4 * d ^ 2;
(2) for every d' with d <= d', 2 * d' <= a and 2 * d' <= b: core a b d' <= core a b d;
(3) compact shape: for every s with 0 < s and s * s = a * b: 2 * d <= s, core a b d <= core s s d,
    and if 0 < d then (core a b d = core s s d iff a = b);
(4) strip: core a (2 * d) d = 0.

Check before proposing: (1) both factors are nonnegative; core <= a * b because the expansion
a * b - 2d(a + b) + 4d^2 and 2d(a + b) - 4d^2 = 2d(a - 2d) + 2db >= 0. (2) each factor falls as d
rises and stays nonnegative. (3) 2d <= s because s^2 = ab >= (2d)^2 and s > 0. Then
core s s d - core a b d = 2d(a + b - 2s), and a + b >= 2s because (a + b)^2 - 4s^2 = (a - b)^2 >= 0
with a + b > 0 and s > 0; with d > 0, equality forces (a - b)^2 = 0. (4) is immediate.

Sanity checks to include: a = b = 1000, d = 100 gives core = 640000 (64 per cent of the area);
a = 4000, b = 250, d = 100 (the same area) gives core = 190000; with s = 1000, core s s d = 640000;
a = 5000, b = 200, d = 100 gives core = 0. Illustrative magnitudes in metres, not field values.
Negative control to describe: without 2 * d <= b (a = 1000, b = 100, d = 100) the formula gives
core = -80000, so part (1) fails: the product counts core only while the edge bands do not overlap.
With d = 0 part (3)'s equality holds for every shape, which is why the "iff" needs 0 < d.

The rationale must say what the model leaves out: a sharp edge band of one depth on every side;
real edge influence fades gradually and differs by variable, aspect and edge age (Chen, Franklin
and Spies 1995; Harper et al. 2005); real patches are not rectangles (credit Diamond 1975 and Game
1980 for the compact-reserve principle, which for a disk is the isoperimetric inequality); d is a
field input. Credit Temple 1986 and Laurance and Yensen 1991 for the core-area model.

## P31.FragmentCore

Reals L d and a natural number n with 1 <= n, 0 < L, 0 <= d and 2 * n * d <= L. Definition:
total n L d := (n : ℝ) ^ 2 * (L / n - 2 * d) ^ 2 (the summed core of n^2 equal squares of side L/n
that tile a square of side L).
Statement:
(1) total n L d = (L - 2 * n * d) ^ 2, and total 1 L d = (L - 2 * d) ^ 2;
(2) for every natural m with n <= m and 2 * m * d <= L: total m L d <= total n L d, and if 0 < d
    and n < m the inequality is strict;
(3) total n L d = 0 iff L = 2 * n * d;
(4) total n L d <= L ^ 2.

Check before proposing: (1) n^2 (L/n - 2d)^2 = (n (L/n - 2d))^2 = (L - 2nd)^2 since n >= 1 makes
(n : ℝ) ≠ 0. (2) 0 <= L - 2md <= L - 2nd and squaring is monotone on nonnegatives; strictness
because 2md - 2nd = 2d(m - n) > 0. (3) a square is zero iff its base is. (4) 0 <= L - 2nd <= L.

Sanity checks to include: L = 1000, d = 100: n = 1 gives 640000, n = 2 (4 pieces) gives 360000,
n = 5 (25 pieces of 200 m) gives 0. Illustrative magnitudes in metres, not field values.
Negative control to describe: with d = 0 there is no loss (total n L 0 = L ^ 2 for every n), so
strictness needs 0 < d. Without 2 * n * d <= L the formula is meaningless: n = 10, L = 1000,
d = 100 gives (1000 - 2000)^2 = 10^6, a "core" as large as the whole square.

The rationale must say that the model counts only the edge loss of splitting: it ignores the
spreading of risk, edge-loving species, the matrix between pieces and isolation, so it does not
settle the single-large-or-several-small debate (cite Fahrig 2003 on fragmentation per se and
Ewers and Didham 2006). Cite P6 for the corridor graph between pieces and P20 for parcel choice.
