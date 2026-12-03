# P12-IndependentRoutesUnderpasses: do alternative wildlife underpasses "fail" independently?

Tests premise **M-IndependentRoutes** (rests under the proved statement P6.SerialParallel):
"Alternative corridor routes between two patches fail independently (no shared links or common
disturbance), so the probability that at least one succeeds equals 1 minus the product of their
failure probabilities."

Registered 2026-12-03 by the P12-T001 session. No detection-history file of the outcome data was
opened when this plan was written. Only the record's metadata (title, abstract, file names, sizes)
and its README (study design and the coding 1/0/'-') were read.

## Hypothesis

For a given species, weekly use of one road underpass is statistically independent of weekly use
of another underpass on the same road, so the parallel formula `1 - (1 - q_i)(1 - q_j)` predicts
the weekly probability that at least one of the two is used.

## Data (outcome inputs, not opened)

Goldingay, Rohweder, Taylor and Parkyn, *Use of road underpasses by mammals and a monitor lizard
in eastern Australia and consideration of the prey-trap hypothesis*, Ecology and Evolution 12, e9075 (2022), doi:10.1002/ece3.9075;
data deposited as Dryad doi:10.5061/dryad.cvdncjt6m and mirrored on Zenodo record 6622285
(CC0). There are 20 species-by-location detection-history files (Port Macquarie: 5 underpasses on
the Oxley Highway, 165 weeks; Grafton: 7 underpasses on the Pacific Motorway, 201 weeks; plus 6
forest cameras per location, which this test ignores). Each file records, per site and week,
1 (detected), 0 (not detected) or '-' (camera absent or failed). Files are downloaded to
`data/<file name>` from `https://zenodo.org/api/records/6622285/files/<file name>/content`.

The `data/` folder is empty at registration: nothing is fixed in advance besides the code.

## Operationalisation

The underpasses along one road connect the same forest blocks on either side, so they are
alternative routes between the same two patches. A route "succeeds" for a species in a week if
the species was detected passing through it, and "fails" otherwise. For each species file and
each pair of underpasses (i, j), the weeks in which both were monitored form a 2x2 table.

Parsing (fixed now, because the layout was not inspected): the script accepts site-per-row or
week-per-row layouts, whitespace, comma or semicolon separators, and concatenated 0/1/- strings.
Underpasses are the sites labelled `U<n>`; if no labels are present and the file has the
expected number of sites (11 at Port, 13 at Grafton), the first 5 (Port) or 7 (Grafton) sites are
the underpasses, following the README's numbering of underpasses before forest sites. Files that
cannot be parsed this way are skipped and logged.

## Decision rule (thresholds fixed now)

Eligible pair: at least 30 jointly monitored weeks and both weekly detection rates within
[0.05, 0.95]. For each eligible pair: two-sided Fisher exact test of independence and the phi
coefficient. Benjamini-Hochberg at q = 0.05 across all eligible pairs gives the fraction `s` of
pairs with significant dependence. `Phi` is the n-weighted mean of the signed phi coefficients.

- fewer than 8 eligible pairs: **NOT_ESTIMABLE**;
- `s >= 0.25` and `|Phi| >= 0.10`: **CONTRADICTED**;
- `s <= 0.10` and `|Phi| < 0.10`: **SUPPORTED**;
- otherwise: **NOT_SUPPORTED**.

The verdict goes to `results/verdict.json` under key `verdict`, with every pair's table, phi,
p-value and the observed and independence-predicted probability that at least one route is used.

## What would contradict the premise

Weeks in which one underpass is used being weeks in which others are used too (seasonal
movement, weather, local abundance, a shared disturbance such as roadworks), or the reverse
(animals choosing one route instead of another), at a rate where a quarter or more of pairs show
significant dependence and the average correlation is at least 0.1 in magnitude. Then the
parallel formula misstates the chance that at least one route is used.

## Limitations, stated in advance

- Detection is a proxy for successful crossing. A week without detection may mean no attempt,
  not a failed attempt, so the test is of independence of route *use*, which is what the
  parallel formula needs when it is applied to observed use rates.
- Pairs within one species share weeks, so the tests are not independent; BH is used, which is
  valid under positive dependence, and the verdict also uses the pooled effect size.
- A camera can miss a passage. Missed detections that are independent between cameras weaken any
  dependence, which makes CONTRADICTED harder to reach, not easier.
- Two locations in one region; the result does not generalise to other corridors.

## Fixtures

`fixtures/supported/data/` holds made-up independent histories (each underpass detected at its
own constant weekly rate) in a site-per-row layout; the script returns SUPPORTED.
`fixtures/contradicted/data/` holds made-up histories in which a shared weekly condition drives
every underpass (detection rate 0.85 or 0.10), in a week-per-row layout; the script returns
CONTRADICTED. Both fixtures contain every outcome input path.
