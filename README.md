# eurostat-esaw-occupation-share

Analysis code and derived results for a descriptive ecological analysis of the occupational group composition of recorded fatal and non-fatal occupational injuries in 31 European countries, 2008–2024, using public Eurostat ESAW data and a Eurostat Labour Force Survey (LFS) employment-share benchmark.

## Study summary

- Data: Eurostat table "Accidents at work by ISCO (NACE Rev. 2 activity A, C-N)" (`hsw_mi05`; DOI `10.2908/HSW_MI05`; last updated 25 September 2026; retrieved from the Eurostat dissemination API (JSON-stat 2.0) on 23 December 2026), `unit = NR`, `nace_r2 = A_C-N` (the only activity aggregate in the table), `severity = D_GE4` (non-fatal accidents, at least four completed calendar days of absence), `FAT` (fatal accidents within one year) and `TOTAL`, `isco88` = 14 categories (`TOTAL`, `ISCO1-5`, `ISCO7-9`, `ISCO1`–`ISCO9`, `ISCO0`, `UNK`). The table has no age or sex dimension. For the employment-share benchmark, Eurostat LFS table `lfsa_egais` (`freq = A`, `unit = THS_PER`, `sex = T`, `age = Y15-74`, `wstatus = EMP`, `isco08` = `OC1`–`OC9`, `TOTAL`, `OC0`, `NRP`, 2008–2024) was retrieved for the same 31 countries.
- Period and sample: 31 two-letter country codes (AT, BE, BG, CH, CY, CZ, DE, DK, EE, EL, ES, FI, FR, HR, HU, IE, IS, IT, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK, UK), 2008–2024, 527 potential country-year cells. Of 515 country-years with D_GE4 TOTAL count, 502 had a positive sum of the nine ISCO categories; for FAT 512 had a TOTAL count and 495 a positive nine-category sum. The main D_GE4 sample required coverage (nine-category sum divided by TOTAL count) of at least 0.95 and excluded 2011 and 2020 (full-table break-in-series years), giving 374 country-years from 31 countries (2024: 29 countries). The main FAT sample added a minimum count of 20 fatal accidents, giving 290 country-years from 27 countries (2024: 18 countries).
- Measures: the manual occupational group (ISCO7-9) accident share, defined as (ISCO7 + ISCO8 + ISCO9) divided by the sum of the nine ISCO categories; the complementary ISCO1-5 share; the nine individual category shares; the corresponding LFS ISCO7-9 employment share over the same nine-category denominator; and the accident-to-employment share ratio (ISCO7-9 accident share divided by ISCO7-9 employment share). Coverage ratio, UNK share and LFS matching were computed for every country-year and stored in Table S1 (515 rows × 26 columns).
- Main results: in 2024, the median ISCO7-9 accident share was 0.7035 (IQR 0.6646–0.7440, n = 29) for D_GE4 and 0.7740 (IQR 0.7000–0.8026, n = 18) for FAT, against median LFS employment shares of 0.2787 and 0.2611. The median accident-to-employment share ratio was 2.4495 (IQR 2.2616–3.0053; 29 of 29 countries above 1; 95% country-cluster bootstrap CI 2.2830–2.8218) for D_GE4 and 2.7367 (IQR 2.3840–3.3314; 18 of 18 above 1; CI 2.4069–3.3314) for FAT. Over the whole main sample the median ratio was 2.3619 (374 country-years, CI 2.2044–2.7135) for D_GE4 and 2.4133 (290 country-years, CI 2.2495–2.7068) for FAT. The D_GE4 median ISCO7-9 share fell from 0.7755 in 2008 to 0.7035 in 2024 (median within-country change −0.0652, 17 of 19 paired countries decreasing), while the FAT median showed no monotonic trend (0.7780 to 0.7740). In paired country-years, the FAT ISCO7-9 share exceeded the D_GE4 share by a median 0.0801 in 2024 (18 pairs, 14 higher) and 0.0458 over all years (273 pairs, 195 higher). Coverage-threshold, count-threshold, break-flag and PC-unit checks were consistent.
- Interpretation: the analysis is descriptive and ecological. The employment-share ratio is a composition benchmark for the same country-year (the LFS denominator covers all economic activities, all occupations and self-reported employment aged 15–74, whereas ESAW covers NACE A, C–N recorded accidents), not an individual-level or per-worker risk rate. No causal claims and no significance testing.

## Repository contents

- `code/stage1_isco_check.py` — stage-1 Eurostat API downloads and metadata/coverage checks for `hsw_mi05`; writes `data_cache/hsw_mi05_*.json` and `results/stage1_isco_check.json`.
- `code/lfs_employment_probe.py` — retrieves Eurostat LFS `lfsa_egais` and checks country-year alignment with `hsw_mi05`; writes `data_cache/lfsa_egais_2008_2024.json`, `results/lfs_occupation_availability.json`, `results/lfs_employment_check.json` and `results/lfs_occupation_panel.csv`.
- `code/build_occupation_panel.py` — builds the country-year panel and runs the stage-2 analyses; writes `results/occupation_share_panel.csv` and `results/results_stage2.json`.
- `code/employment_ratio_analysis.py` — builds the accident-to-employment share ratio panel and its sensitivity analyses; writes `results/accident_employment_ratio_panel.csv` and `results/results_lfs_ratio.json`.
- `code/bootstrap_share_ci.py` — country-cluster bootstrap confidence intervals (2,000 resamples, seed 20261223); writes `results/share_bootstrap_ci.json`.
- `code/make_lfs_ratio_report.py` — renders the employment-benchmark results document from the ratio JSON.
- `code/make_figures.py` — Figures 1–4 (600 dpi PNG/TIF) and `figures/figure_sources.json`.
- `code/check_numbers_v02.py` — assertions confirming manuscript v0.2 numbers against `results_stage2.json`, `results_lfs_ratio.json`, `share_bootstrap_ci.json` and the panel CSV.
- `results/` — stage-1 metadata/coverage JSON, country-year panels, stage-2 and LFS-ratio results JSON, bootstrap CI JSON and Table S1.
- `figures/` — Figures 1–4 (600 dpi PNG), figure captions and `figure_sources.json`.
- `docs/` — API query log (`api_queries.md`), stage-1 pre-check and feasibility/search briefs, data dictionary, analysis plan, results summary, employment-share feasibility check, employment-ratio results, adversarial self-review (v0.1), v0.2 revision notes, numbers traceability, verified references, gate checks (v0.2), STROBE checklist (v0.2).
- `data_cache/` — raw Eurostat JSON-stat responses used by stages 1–2.
- `manuscript/Manuscript_draft_v0.2.md` — manuscript draft v0.2 (Industrial Health format).

## Reproducing

1. Run `python code/stage1_isco_check.py` and `python code/lfs_employment_probe.py` to retrieve the Eurostat tables from the dissemination API (or use the cached JSON-stat files in `data_cache/`).
2. Run `python code/build_occupation_panel.py` to rebuild the occupation-share panel and `results_stage2.json`.
3. Run `python code/lfs_employment_probe.py`, `python code/employment_ratio_analysis.py`, `python code/bootstrap_share_ci.py`, `python code/make_lfs_ratio_report.py`, `python code/make_figures.py` and `python code/check_numbers_v02.py`.

Stage 2 and later scripts read the stage-1 cache from the original project directory layout (`阶段1-Eurostat职业大类/_cache`, `阶段2-Eurostat职业大类/_cache_lfs`); adjust the path constants at the top of a script if you clone the repository elsewhere.

## Data availability

Eurostat tables `hsw_mi05` and `lfsa_egais` are publicly available from the Eurostat Data Browser (https://ec.europa.eu/eurostat/databrowser/) and the Eurostat dissemination API; exact request parameters, dataset identifiers and retrieved dates are recorded in `docs/api_queries.md`. This repository contains aggregate derived data, analysis code, results, figures and documentation only; no individual-level data are included.

## Contact

Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. ORCID: 0009-0002-9609-2968.
