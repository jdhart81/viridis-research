# Extension statement for P31 (rung: extension)

Queued behind P31.CoreArea and P31.FragmentCore. Proposed by P31-T004 only after both are PROVEN.

## P31.EdgeThreshold

A species lives only in core habitat. A fraction h of the region is habitat, held in square
patches of side s with an edge band of depth d (0 <= 2d < s). The fraction of the region that is
usable core is heff h s d := h * ((s - 2 * d) / s) ^ 2. In the Levins model with habitat loss
(P7.HabitatThreshold), the population persists exactly when e / c < heff, with colonisation rate
c > 0 and extinction rate e > 0.

Statement: for reals c e h s d with 0 < c, 0 < e, 0 < h, 0 <= d and 2 * d < s:

1. Persistence. e / c < heff h s d iff e * s ^ 2 < c * h * (s - 2 * d) ^ 2.
2. The edge costs habitat. heff h s d <= h, strictly when 0 < d; so persistence with the edge
   band implies persistence without it (e / c < h).
3. Bigger patches help. For every s' with s <= s': heff h s d <= heff h s' d.
4. Habitat needed. e / c < heff h s d iff (e / c) * (s / (s - 2 * d)) ^ 2 < h: the edge band
   raises the habitat threshold by the factor (s / (s - 2 * d)) ^ 2.
5. No edge. heff h s 0 = h, so d = 0 gives back the threshold of P7.HabitatThreshold.

Check before proposing: (1) multiply through by c * s^2 > 0. (2) 0 < (s - 2d)/s <= 1, and < 1
when d > 0. (3) (s - 2d)/s = 1 - 2d/s rises with s. (4) divide by ((s - 2d)/s)^2 > 0.

Sanity check: c = 2, e = 1 (threshold 1/2), s = 1000, d = 100: the factor is (5/4)^2 = 25/16, so
the habitat needed rises from 1/2 to 25/32 (about 0.78). With h = 7/10 the population persists
without the edge band and does not persist with it (heff = 0.448). With the pieces of
P31.FragmentCore, s = L / n, so splitting a landscape into more pieces raises the threshold.
Negative control: with 2 * d >= s the usable core is zero or the formula squares a negative
number into a positive "core", so the hypothesis 2 * d < s is needed.

The rationale must say: the species is assumed to use core only (edge-tolerant species are not
covered, and some benefit from edges); the edge band is sharp and of one depth; habitat is spread
evenly as equal squares; the Levins model is spatially implicit, so the arrangement of patches
enters only through heff and c. Credit Levins (1969), Temple (1986) and Laurance and Yensen (1991),
and cite P7.HabitatThreshold and its run. Cite P20 for parcel choice, where the factor favours a
compact parcel over a larger thin one. Nothing here certifies any parcel, reserve design, buffer
width or species outcome.
