# Extension statement for P7 (rung: extension)

Queued behind P7.HabitatThreshold, which is PROVEN. Proposed by P7-T004.

## P7.RestoreOrConnect

The question a restoration budget asks of the Levins model with habitat loss: is a unit of effort
better spent restoring habitat (raising h) or improving connectivity (raising c)? Use the
definition of P7.HabitatThreshold, restated in this namespace: pstar c e h := h - e / c, the
equilibrium occupancy, positive exactly above the threshold e / c.

Statement: for reals c e h with 0 < c and 0 < e:

1. Restoration. For every real D: pstar c e (h + D) - pstar c e h = D. Restoring habitat raises
   the equilibrium one for one.
2. Connectivity. For every c' with c <= c': pstar c' e h - pstar c e h = e / c - e / c', and
   0 <= e / c - e / c' < e / c.
3. Exchange rate. For every c' with 0 < c' and every D: pstar c e (h + D) = pstar c' e h iff
   D = e / c - e / c'.
4. The cap on connectivity. For every c' with 0 < c': pstar c' e h < h, so no gain in
   colonisation lifts occupancy to the habitat fraction, while restoration has no such cap.
   Restoration alone brings persistence (e / c < h + D) iff e / c - h < D; when 0 < h,
   connectivity alone brings it (e / c' < h) iff e < c' * h.

Check before proposing: (1) and (3) are rearrangements. (2) e/c - e/c' = e (c' - c) / (c c') >= 0
and e/c' > 0 gives the strict upper bound. (4) e/c' > 0; the last part multiplies by c' > 0 and
uses h > 0 only to state the form c' > e / h if wanted.

Sanity check: c = 2, e = 1, h = 2/5: the threshold is 1/2 and pstar = -1/10 (no persistence).
Restoring D = 1/5 gives pstar = 1/10; raising c to 4 gives pstar = 3/20; the exchange rate says
c' = 4 is worth D = 1/4 of habitat. Raising c to 1000 still gives pstar = 2/5 - 1/1000 < 2/5.
Negative control: with e = 0 the cap in part 4 fails (pstar = h), so 0 < e is needed; with c' = c
the connectivity gain is 0.

The rationale must say: the Levins model is spatially implicit, so where habitat is restored does
not matter here and a corridor network (P6) acts only through c, by an amount this statement does
not claim; the costs of raising h or c are field inputs and are not modelled; the statement is about
the equilibrium, not the time to reach it. Credit Levins (1969), Hanski (1998, Nature 396) and
Huxel and Hastings (1999, Restoration Ecology 7) on restoration in metapopulation models, and cite
P7.HabitatThreshold and its run. Cite P6 for corridors and P20 for spending a budget across parcels.
Nothing here certifies any restoration plan, corridor or species outcome.
