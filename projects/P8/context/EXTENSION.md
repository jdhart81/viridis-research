# Extension statement for P8 (rung: extension)

Queued behind P8.LandEquivalentRatio and P8.LightBudget, both PROVEN. Proposed by P8-T004.

## P8.LightLimitedLER

Joins the two known statements: when each component's yield is proportional to the light it
intercepts (radiation-use efficiency, Monteith 1977), what is the land equivalent ratio of a tree
layer above a crop? Use the definitions of P8.LightBudget, restated in this namespace:
tau := Real.exp (-(kt * Lt)), sigma := Real.exp (-(kc * Lc)). With radiation-use efficiencies
et > 0 and ec > 0, the sole-stand yields are Mt := et * (1 - tau) and Mc := ec * (1 - sigma). In
the mixture both layers keep their sole leaf areas over the whole unit area, trees above, so the
yields are Yt := et * (1 - tau) and Yc := ec * tau * (1 - sigma), and
ler := Yt / Mt + Yc / Mc.

Statement: for reals et ec kt Lt kc Lc with 0 < et, 0 < ec, 0 < kt * Lt and 0 < kc * Lc:

1. Closed form. ler = 1 + tau.
2. Bounds. 1 < ler and ler < 2.
3. More tree leaf area. For every Lt' with Lt <= Lt' (and 0 < kt): the ler with Lt' is at most
   the ler with Lt.
4. Land saving. 1 - 1 / ler = tau / (1 + tau), and 0 < 1 - 1 / ler < 1 / 2.

Check before proposing: 0 < kt * Lt gives 0 < tau < 1, so Mt > 0 and Yt / Mt = 1; similarly
Mc > 0 and Yc / Mc = tau. (3) tau falls as Lt rises when kt > 0 (Real.exp_le_exp). (4) is
arithmetic on 1 + tau with 0 < tau < 1.

Sanity check: kt * Lt = Real.log 2 gives tau = 1/2, ler = 3/2 and a land saving of 1/3; the
efficiencies et and ec cancel. Negative control: with kt * Lt = 0 (no tree leaf area) Mt = 0 and the
tree ratio is 0 / 0, which Lean reads as 0, so ler = 1 rather than 2; the hypothesis 0 < kt * Lt is
needed for part 1.

The rationale must say: the gain comes only from stacking the layers vertically with each keeping
its sole leaf area, which real alley and row systems do not (trees are thinned, crops are set back
from rows); belowground competition for water and nitrogen, which can wipe out the gain, is not in
the model; yield proportional to intercepted light ignores shade acclimation and saturation. State
the link to the central agroforestry hypothesis (Cannell, van Noordwijk and Ong 1996, Agroforestry
Systems 34): the mixture gains only through light the crop would not otherwise intercept. Credit
Monteith (1977), Mead and Willey (1980) and Monsi and Saeki (1953), cite both P8 runs, P12 for
the other limiting resource (nitrogen) and P15 for light as the energy budget of the system.
Nothing here certifies any yield, design or Agroforestry Designer output.
