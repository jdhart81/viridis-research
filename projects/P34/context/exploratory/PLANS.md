# What each test fixed before its outcome was seen

Condensed from the plans written before each run on 28 December 2026. The full plan texts are kept
in the Viridis project record. "Post hoc" marks anything decided after an outcome.

1. **Field run (BBS, routes with at least 20 years).** Split each route-year into odd and even stops.
   Change = difference of log(count + 1) between consecutive years run by the same observer, standard
   protocol runs only, three introduced species set aside. Predictions: the two halves share change
   beyond an unpaired control; change shared with neighbours is a lower limit on what is not local;
   news per native species rises with intactness and with native richness.
2. **Holdout (BBS, routes with 10 to 19 years, untouched by test 1).** Primary: Spearman correlation of
   route-total real news with native richness, using a cross-validated estimator. Reason for the
   holdout: an estimator used after test 1 was biased toward the hypothesis.
3. **Cross-scale (BBS, all routes with at least 10 good years).** Measure fixed as modes M = T_A * T_B / Q
   across even and odd calendar years. Square blocks of 100 to 3,200 km plus the whole area, at least
   3 routes per block. Primary: slope of log median M on log median species count. Diagnostics fixed:
   M per route, correlation by distance, species-area slope. Stated in advance: larger regions are
   also bigger and more surveyed.
4. **Second dataset, fixed sites (BioTIME).** Counts or densities only; sites sampled in at least 80% of
   years; at least 4 sites, 10 years, 8 transitions; halves by alternating sorted sites. Primary:
   slope of log M on log S for non-bird studies holding sites, years and taxon group fixed. Fewer
   than 30 studies: "cannot tell".
5. **All groups (BioTIME).** Samples split within year; at least 4 samples per year and 10 years.
   Groups fixed: flora, fauna, fungi, mixed; micro by keyword; extent thirds. Primary: slope on
   studies not used in test 4, holding samples per year, years and group fixed. Control fixed:
   shift one half's changes by half the series length.
6. **Paired routes with satellite values (BBS with MODIS).** 100 pairs 20 to 60 km apart in the same
   bird region, seed 20261228. Ceiling = evaporation heat flux / (k_B T ln 2). Predictions: greener
   is cooler; greener is steadier; primary, log ceiling rises with log native bird richness within
   pairs. Controls fixed: random re-pairing; plant growth in place of evaporation.
7. **Forest plots (FIA with MODIS).** Most recent visit from 2012, sampled, standard design, one fully
   forested natural condition, at least 5 live trees of 5 inches or more. 20 pairs per state, 5 to 30
   km apart, elevation within 500 feet, seed 20261228. Primary: within-pair slope of log ceiling on
   log tree richness. Also fixed: the same holding basal area; random re-pairing within state.
   Departure: Oregon had no eligible plot.
8. **No cheap substitute (BBS).** Substitutes fixed: own change the year before and own distance from
   running average (both from the other half), same species within 100 km, same species across the
   rest of the bird region. Linear predictor fitted on even years and scored on odd, and the reverse;
   per species where at least 2,000 fitting rows. Primary: share of real change not recovered.
   Reading fixed: above 0.5 with the interval clear supports the premise.
9. **RESTORE (five Zenodo restoration datasets).** Measure: Shannon entropy in bits of the species mix
   at equal effort, all species; 200 subsampling draws. Primary: birds, mean within-pair difference
   restored minus unrestored; sage scrub, actively restored minus not, 2015/2017/2019, stratified by
   habitat. Rule: supported if both are positive with 95% intervals clear of zero; not supported if
   either is negative and clear, or both are zero or below; otherwise mixed. Secondary: entropy
   against age in prairies and vernal pools; Nachusa plantings against other transects. Controls:
   label shuffle; benchmark position.
10. **RESTORE replication.** Datasets from ten fixed Zenodo searches, included if species-level
   abundance with at least 8 restored and 8 unrestored units. Rivers collapsed to one value per river.
   Primary: DerSimonian and Laird pooled difference over three independent studies. Rule: replicated
   if positive and clear of zero; contradicted if negative and clear; otherwise still cannot tell.
11. **Connectivity.** Western Ghats birds only (the one controlled dataset with coordinates). Primary:
   slope of the round 1 gain on MOD44B 2019 percent tree cover within 2 km across 23 pairs. Secondary:
   site entropy on tree cover; both on distance to the nearest benchmark point. Rule: supported if the
   primary slope is positive and clear of zero; contradicted if negative and clear; else cannot tell.
