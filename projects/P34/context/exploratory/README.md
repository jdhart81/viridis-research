# Exploratory package: richness, independent change and restoration (28 and 29 December 2026)

Status: exploratory. Not an engine run; no verifier label. See `../EXPLORATORY_RESULTS.md` for what
each test found and its limits. Research program: Justin Hart (Viridis LLC). AI use: an AI assistant
wrote and ran this code under his direction.

## What is here

- `notebook.ipynb`: the cells exactly as they ran, with their printed outputs.
- `code/`: the same cells as plain Python files, in run order.
- `results/`: the tables the cells wrote.
- `PLANS.md`: what each test fixed before its outcome was seen.

## Running it again

The cells were run in order in one work folder. They read and write intermediate files under
`$CS_WORKDIR/.cache/` (set `CS_WORKDIR` to an empty folder) and write result tables to the current
folder. They need Python 3 with numpy, pandas and scipy, and network access to the hosts below.
They are a record of what was run, not a packaged pipeline: a registered re-run should freeze its
own script and pin its inputs by hash. The satellite fetches (cells 20 and 22) take 45 to 75 minutes.

## Data sources (none is redistributed here)

| Data | Source | Terms |
|---|---|---|
| North American Breeding Bird Survey 1966 to 2023, 50-stop data | USGS ScienceBase, doi:10.5066/P136CRBV | US Government work, public domain |
| BioTIME, 2021 release | Zenodo record 5026943 | See the record; individual studies carry their own licences |
| MODIS land products MOD11A2, MOD16A2GF, MOD17A3HGF | ORNL DAAC subset service, modis.ornl.gov | NASA open data |
| Forest Inventory and Analysis plot, condition and tree tables | USDA Forest Service FIA DataMart | US Government work, public domain. Public plot coordinates are blurred |
| Restoration studies used in tests 9 to 11 | Zenodo records 5533358, 6562629, 4015462, 8360228, 5507748, 4995012, 4731130, 5012595 | CC0 |
| MODIS vegetation continuous fields MOD44B (test 11) | ORNL DAAC subset service, modis.ornl.gov | NASA open data |

The result tables hold derived values only. `forest_plot_pairs.csv` carries the blurred public plot
coordinates as published.

## Cells

| Cell | File | What it does |
|---|---|---|
| 1 | `code/cell_01_fetch_the_bbs_1966_2023_50_stop_data_from_usgs_sciencebase.py` | Fetch the BBS 1966-2023 50-stop data from USGS ScienceBase |
| 2 | `code/cell_02_download_bbs_files_and_reduce_50_stop_counts_to_odd_even_hal.py` | Download BBS files and reduce 50-stop counts to odd/even half-route sums |
| 3 | `code/cell_03_split_half_true_change_neighbour_shared_change_and_news_vs_i.py` | Split-half true-change, neighbour-shared change, and news-vs-intactness on BBS routes |
| 4 | `code/cell_04_post_hoc_checks_on_the_p4_conflict_labelled_post_hoc.py` | Post hoc checks on the P4 conflict (labelled post hoc) |
| 5 | `code/cell_05_route_total_news_versus_the_two_proxies_post_hoc.py` | Route-total news versus the two proxies (post hoc) |
| 6 | `code/cell_06_holdout_test_route_total_cross_validated_real_news_vs_native.py` | Holdout test: route-total cross-validated real news vs native richness (BBS routes with 10-19 years) |
| 7 | `code/cell_07_scaling_exponent_of_route_total_real_news_against_native_ric.py` | Scaling exponent of route-total real news against native richness in the holdout (post hoc) |
| 8 | `code/cell_08_cross_scale_effective_independent_modes_of_real_change_vs_sp.py` | Cross-scale effective independent modes of real change vs species richness (BBS) |
| 9 | `code/cell_09_sensitivity_of_the_cross_scale_exponent_to_the_single_whole.py` | Sensitivity of the cross-scale exponent to the single whole-area point and to edge blocks (post hoc) |
| 10 | `code/cell_10_check_access_to_neon_plant_presence_and_cover_data_and_its_f.py` | Check access to NEON plant presence and cover data and its file layout (no outcomes) |
| 11 | `code/cell_11_find_which_host_refused_the_neon_file_download_and_the_refus.py` | Find which host refused the NEON file download and the refusal's words |
| 12 | `code/cell_12_check_access_to_the_edi_repository_s_konza_plant_composition.py` | Check access to the EDI repository's Konza plant composition package and its file layout (no outcomes) |
| 13 | `code/cell_13_read_the_refusal_s_words_for_edi_and_check_that_sciencebase.py` | Read the refusal's words for EDI, and check that ScienceBase (used for the bird data) still answers |
| 14 | `code/cell_14_list_candidate_second_datasets_biotime_on_zenodo_amphibian_r.py` | List candidate second datasets (BioTIME on Zenodo, amphibian routes on ScienceBase): file names and sizes only |
| 15 | `code/cell_15_download_biotime_2021_release_from_zenodo_and_look_at_its_la.py` | Download BioTIME (2021 release) from Zenodo and look at its layout only: columns, study counts, sampling structure |
| 16 | `code/cell_16_run_the_pre_declared_biotime_test_modes_of_real_change_again.py` | Run the pre-declared BioTIME test: modes of real change against richness across studies, non-birds primary |
| 17 | `code/cell_17_run_the_pre_declared_all_kingdoms_biotime_test_modes_of_real.py` | Run the pre-declared all-kingdoms BioTIME test: modes of real change against richness for flora, fauna, fungi, micro and macro |
| 18 | `code/cell_18_check_that_the_open_satellite_subset_service_answers_for_one.py` | Check that the open satellite subset service answers for one point (layout and speed only, no outcomes) |
| 19 | `code/cell_19_pick_100_neighbouring_route_pairs_and_fetch_satellite_plant.py` | Pick 100 neighbouring route pairs and fetch satellite plant growth, evaporation flux and summer surface temperature for each route (cached per route) |
| 20 | `code/cell_20_run_the_approved_paired_route_tests_cooling_steadiness_richn.py` | Run the approved paired-route tests: cooling, steadiness, richness against the ceiling, exponential against power law, shuffled-pair control |
| 21 | `code/cell_21_check_that_the_us_forest_inventory_download_site_answers_and.py` | Check that the US forest inventory download site answers, and the file sizes for a few states (no outcomes) |
| 22 | `code/cell_22_download_forest_inventory_files_for_five_states_build_plot_r.py` | Download forest inventory files for five states, build plot richness, pick 100 neighbouring plot pairs, fetch satellite values (cached) |
| 23 | `code/cell_23_run_the_declared_forest_plot_tests_tree_richness_against_cei.py` | Run the declared forest-plot tests: tree richness against ceiling, plant growth and daytime temperature within neighbouring pairs |
| 24 | `code/cell_24_run_the_declared_no_cheap_substitute_test_on_the_bird_survey.py` | Run the declared no-cheap-substitute test on the bird survey: share of real change predictable from own past, neighbours and region |
