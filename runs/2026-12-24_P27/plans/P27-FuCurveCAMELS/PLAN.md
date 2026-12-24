# P27-FuCurveCAMELS: a test of premise E-FuCurve on 671 CAMELS (US) catchments

Premise under test (`E-FuCurve`, used by the proved statement P11.BudykoFu): a catchment's
long-term mean evaporative fraction E/P equals F(phi) = 1 + phi - (1 + phi^w)^(1/w) at its
aridity index phi = E0/P, for one catchment-specific w >= 1 that stays constant over the record.

## Hypothesis

In CAMELS (US) catchments, (A) the long-term evaporative fraction E/P = 1 - runoff ratio lies
within the Budyko limits 0 <= E/P <= min(1, phi) that every Fu curve with w >= 1 obeys, and
(B) the year-to-year response of streamflow to precipitation matches the elasticity implied by a
single fixed w: eps_fu = 1 + phi F'(phi) / (1 - F(phi)), with w fitted to the long-term means.

Part (A) is what a fit of w to a single long-term mean can contradict. Any E/P strictly inside the
limits is fitted by some w > 1, so (A) alone cannot reject the curve. Part (B) tests the
"constant over the record" clause: if w stays fixed while P varies around its mean (E0 at its mean),
annual streamflow must follow the same curve, which fixes the elasticity.

## Data (outcome inputs; not opened when the plan was written)

CAMELS catchment attributes v2.0 (Addor et al. 2017, HESS 21, 5293, doi:10.5194/hess-21-5293-2017;
Newman et al. 2015), Zenodo mirror record 15529996 (CC BY 4.0):
- `data/camels_clim.txt` <- https://zenodo.org/records/15529996/files/camels_clim.txt
  (columns used: `gauge_id`, `p_mean`, `pet_mean`; mm/day, 1989-2009, Daymet forcing,
  Priestley-Taylor PET)
- `data/camels_hydro.txt` <- https://zenodo.org/records/15529996/files/camels_hydro.txt
  (columns used: `gauge_id`, `runoff_ratio`, `stream_elas`; stream_elas is the nonparametric
  precipitation elasticity of streamflow of Sankarasubramanian et al. 2001)

The files are semicolon-separated text. The parser finds columns by name, case-insensitively.

## Analysis (code/test_fu_curve.py, standard library only)

For each catchment with finite positive p_mean and pet_mean and finite runoff_ratio and
stream_elas: phi = pet_mean / p_mean, EF = 1 - runoff_ratio.
1. Limit violation if EF < -0.05 or EF > min(1, phi) + 0.05.
2. If 0 < EF < min(1, phi), fit w in [1, 200] by bisection (F increases with w) and compute
   eps_fu. Catchments inside the 0.05 tolerance band at a limit are neither violations nor fitted.
3. Agreement: |stream_elas - eps_fu| <= 0.5 * eps_fu. Also the Spearman rank correlation between
   stream_elas and eps_fu.

## Decision rule (fixed now)

- NOT_ESTIMABLE: fewer than 100 usable catchments, or fewer than 100 fitted catchments when the
  violation fraction is at most 0.10.
- CONTRADICTED if any: violation fraction > 0.10; agreement fraction < 0.40; Spearman < 0.10.
- SUPPORTED if all: violation fraction <= 0.05; agreement fraction >= 0.60; Spearman >= 0.30.
- NOT_SUPPORTED otherwise.

## What would contradict the premise

More than one catchment in ten whose long-term E/P falls outside the Budyko limits by more than
0.05 (no w >= 1 fits), or annual streamflow responses that a fixed-w Fu curve does not reproduce
(fewer than 40% within 50% of the predicted elasticity, or no rank association).

## Known weaknesses (stated before the data are seen)

- Limit violations can come from forcing or PET errors, groundwater exchange or inter-basin
  transfer, not only from a wrong curve. A CONTRADICTED verdict on part (A) says that the premise
  fails for these data as measured; it does not say which cause.
- Annual application of a long-term curve ignores storage carry-over, so part (B) is a generous
  test (50% relative tolerance). Elasticity estimates are noisy at low runoff.
- E0 is held at its mean in eps_fu; interannual co-variation of P and E0 is ignored.
- Each catchment gets one verdict input; catchments are not independent in space.
