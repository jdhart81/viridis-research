# P8-SOCConstantInput: does a constant-management soil follow one geometric approach to one steady state?

**Premise tested:** `M-ConstantInputRate` (rests under `P9.SoilTurnover`): the yearly carbon input I
and turnover fraction k of a site stay constant, so the stock approaches I/k geometrically.

**Hypothesis.** In each treatment of a long-term arable experiment whose organic-matter management
never changed, the yearly mean topsoil SOC content follows a single geometric approach
C_t = Cs + D r^(t - t0) (r = 1 - k) to one steady state. A model in which the steady state
shifts once (a change in I/k at some year tau, with continuous trajectory) does not fit
substantially better.

**Outcome data (not opened).** `SOC_content_data.csv` in Zenodo record 15609417 (CC BY 4.0),
raw data of Sail et al. (2025, European Journal of Agronomy, doi:10.1016/j.eja.2025.127709),
"Longs Tours" trial in Belgium, topsoil (0-25 cm) SOC content per plot, 6 replicates, 1959-2021.
Only the record's `Metadata.csv` (column documentation) was read when writing this plan:
semicolon-separated columns `Trial_ID; Year; N_fert_period; Plot_ID; Column; Row; Treatment_ID;
Factor1; Factor2; Factor3; OC_content`. The record description says that mineral N
fertilisation changed between periods (1959-74, 1975-90, 1991-), which is one plausible
cause of a change in I; that is exactly what the premise must survive in the field.

**Analysis (`code/test_constant_input.py`, standard library only).**
Treatments used: RE, RR, RR+CC, CM (unchanged management since 1959). The two pig-slurry
treatments began in 1980/1993, so a change of input there is known by design; they are excluded.
For each treatment the yearly mean of OC_content over plots is fitted by least squares with
(M1) the one-pool geometric approach, 3 parameters (Cs, D, r; r on a grid 0..0.995), and
(M2) the same with one shift of steady state at a sampling year tau (at least 3 sampling years
on each side), 5 parameters (Cs1, Cs2, D, r, tau). dBIC = BIC(M1) - BIC(M2), with
BIC = n ln(RSS/n) + p ln n.

**Decision rule (fixed now).**
- A treatment is eligible with at least 8 distinct sampling years. Fewer than 3 eligible: `NOT_ESTIMABLE`.
- `CONTRADICTED` if dBIC > 10 (strong evidence of a shifted steady state) in at least half of
  the eligible treatments.
- `SUPPORTED` if dBIC > 10 in none and dBIC <= 2 in at least 75% of them.
- `NOT_SUPPORTED` otherwise.

**What would contradict the premise.** Strong evidence that the SOC trajectory of several
unchanged-management treatments heads toward one level and then toward another. That is
inconsistent with a constant I and k over the period.

**Limits.** SOC content (g/kg, Walkley-Black) stands in for stock; bulk-density change is
ignored. A one-pool model may be rejected because the soil has several pools, not because I
or k vary; a CONTRADICTED verdict says the premise's single-geometric-approach form fails,
whatever the cause. With the 10-unit threshold, small or late shifts may go undetected.

**Fixtures.** `fixtures/supported/data/` holds synthetic geometric trajectories plus noise
(-> SUPPORTED). `fixtures/contradicted/data/` holds trajectories whose steady state rises by
3 g/kg after 1989 (-> CONTRADICTED). Both are made up and use the documented layout with
decimal commas.
