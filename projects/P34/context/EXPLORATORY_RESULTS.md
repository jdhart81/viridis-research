# Exploratory field tests behind P34 (28 December 2026)

Status: **exploratory**. These are not runs of the engine, carry no verifier label, and are not peer
reviewed. Every claim here is ASSUMED under this record's rules until a registered test says otherwise.
Each test's plan (measure, rules, one primary number) was written down before its outcome was seen.
Code, the recorded notebook and result tables are in `exploratory/`. Research program: Justin Hart
(Viridis LLC). AI use: the analyses were written and run by an AI assistant under his direction.

Anyone registering a test of the premises below must treat these outcomes as known. A confirmatory
test needs data these analyses did not open.

## Premises

- **RICH**: living systems with more species have more independently changing parts.
- **NOSUB**: what a living place newly supplies cannot be had from a cheaper source.
- **RESTORE**: restoration adds independently changing parts back.

## Measure used throughout

Each sample is split into two halves whose sampling noise is independent. A species' real change is
what the two halves share (their covariance), so noise cancels. "Modes" is the participation ratio
of real-change variances across species, with squares taken across two interleaved sets of years.

## Outcomes

| # | Test | Data | Primary number, as planned | Outcome |
|---|---|---|---|---|
| 1 | Replicated share of change; richer routes hold more news | BBS, 1,693 routes with at least 20 years | Replicated share above an unpaired control | 0.186 (0.182 to 0.191); control 0.001. News per species against native richness: -0.505 (-0.544 to -0.465) |
| 2 | Holdout: total real news against native richness | BBS, 1,576 routes with 10 to 19 years | Spearman correlation | 0.069 (0.020 to 0.122). Post hoc exponent 0.058 (-0.194 to 0.305) |
| 3 | Modes against richness across spatial scales | BBS, 3,310 routes in blocks of 100 to 3,200 km | Exponent k of modes on species | 1.06 (0.97 to 1.10). Post hoc: 1.68 without the whole-area point; within blocks at equal effort 0.62, 0.68, 1.23 |
| 4 | Modes against richness, non-bird studies, fixed sites | BioTIME 2021, 20 studies | Slope with controls | Cannot tell by the pre-set rule (20 of 30 needed studies). 0.63 (-0.60 to 2.07) |
| 5 | Modes against richness, all groups, samples split within year | BioTIME 2021, 86 studies not used in test 4 | Slope with controls | **0.79 (0.66 to 0.89).** Flora 1.07, fauna 0.78, micro 1.00, macro 0.75. Broken-pairing control: slope 0.49 (-0.18 to 0.99) among 31 studies, modes about nine times lower |
| 6 | Cooling, steadiness, and richness against the energy ceiling | BBS richness with MODIS, 100 neighbouring route pairs | Within-pair slope of log ceiling on log bird richness | **Not met:** -0.05 (-0.50 to 0.49). Cooling met: 3.6 K lower per doubling of plant growth (6.7 to 0.4). Steadiness: cannot tell |
| 7 | Tree richness against the energy ceiling | FIA plots (VT, MO, WI, GA) with MODIS, 80 neighbouring pairs | Within-pair slope of log ceiling on log tree richness | 0.045 (0.001 to 0.090); random re-pairing control 0.026 (-0.008 to 0.059), so not clear of the control |
| 8 | No cheap substitute | BBS, 3,428 routes, 154,149 series | Share of real change not recovered by four substitutes | **0.927 (0.926 to 0.928).** Biased upward because the substitutes are noisy records |
| 9 | RESTORE: restored against unrestored sites, entropy of the species mix at equal effort | Western Ghats birds (23 pairs); Bee Flat sage scrub and grassland (40 polygons); trajectories in 86 prairies, 53 vernal pools, Nachusa | Both controlled differences positive with intervals clear of zero | **Mixed, cannot tell.** Birds 0.144 bits (-0.002 to 0.290); sage scrub 0.076 (-0.109 to 0.259). No trajectory rises with age; native-only entropy in vernal pools falls 0.218 bits per decade (0.319 to 0.106) |
| 10 | RESTORE replication on fresh controlled studies | European rivers (20 pairs, four groups); Costa Rica birds (13 sites, random assignment); Australian rainforest ants (34 sites) | Random-effects pooled difference over the three | **Still cannot tell:** 0.261 bits (-0.095 to 0.617). Costa Rica birds 0.605 (0.411 to 0.852); rivers 0.125 (-0.053 to 0.308), aquatic plants alone 0.542 (0.290 to 0.810); ants 0.023 (-0.304 to 0.369). Not part of the verdict: all five controlled studies pooled 0.199 (0.014 to 0.384) |
| 11 | Connectivity: does the gain grow with connection to intact forest? | Western Ghats birds with MODIS MOD44B tree cover within 2 km | Slope of gain on tree cover across 23 pairs | **Cannot tell, leans against:** -0.112 bits per 10 points (-0.300 to 0.054). Tree cover spans only 32% to 54% and does not separate forest from plantation |

## What this supports

- RICH: supported (tests 3 and 5), with an exponent near 0.8 to 1, not exponential. Part of the slope
  may be mechanical (control in test 5).
- NOSUB: supported for birds against a place's own past and nearby places only (test 8).
- RESTORE: holds in some systems, not shown as a general rule (tests 9 and 10). All five controlled
  studies lean positive and the one randomised experiment is clear, but neither declared test cleared
  zero. Intact reference sites hold more than restored ones wherever a reference exists.
- Corridors (gain depends on connection to intact habitat): untested in any meaningful way (test 11).
- Richer ground captures more heat: weak (tests 6 and 7). Cooling changes the ceiling by about 1%.

## Known weaknesses

- BBS routes were reused across tests 1, 2, 3, 6 and 8 for different questions.
- Test 5 does not use fixed places, so change in where people sampled counts as change.
- Test 7 departed from its plan: Oregon had no eligible plot, so 80 pairs in four states, not 100 in five.
- Cross-species covariance is ignored, which overstates modes.
- Tests 9 to 11 use published restoration studies, which lean toward clear results; restoration was
  assigned at random only in the Costa Rica study. Test 10's ant step first returned no result
  (draws with no ants gave an undefined entropy) and was rerun scoring them as zero bits.
- Tests 9 to 11 count species, native or not. They do not measure genetic diversity.
- Tests 6 and 7 need `modis.ornl.gov`, and test 7 `apps.fs.usda.gov`; tests 1 to 3 and 8 need
  `sciencebase.gov`; tests 4, 5 and 9 to 11 need `zenodo.org`; test 11 also `modis.ornl.gov`.
