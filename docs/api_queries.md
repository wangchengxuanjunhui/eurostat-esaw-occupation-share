# Eurostat API queries and retrieval log

Retrieved 23 December 2026 from the Eurostat dissemination API (JSON-stat 2.0):
`https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/<dataset>?<parameters>`

Common parameters in all requests: `format=JSON`, `lang=EN`.

## Datasets

- `hsw_mi05` — Accidents at work by ISCO (NACE Rev. 2 activity A, C-N); DOI 10.2908/HSW_MI05; data page reports last update 25 September 2026.
  - `nace_r2 = A_C-N` (the only activity aggregate in the table: agriculture, industry and construction excluding mining, and market services)
  - `unit = NR` (counts). `severity`: `D_GE4` (non-fatal accidents with at least four completed calendar days of absence), `FAT` (fatal accidents within one year), `TOTAL`.
  - `isco88` categories: `TOTAL`, `ISCO1-5`, `ISCO7-9`, `ISCO0`, `UNK` and the nine major groups `ISCO1`–`ISCO9`.
  - `time = 2008` through `2024`; `freq = A` (annual).
  - Geography: the 31 two-letter country codes AT, BE, BG, CH, CY, CZ, DE, DK, EE, EL, ES, FI, FR, HR, HU, IE, IS, IT, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK, UK; aggregate codes (e.g. EU27_2020) excluded in the analysis.
  - No age or sex dimension exists in the table.
- `lfsa_egais` — "Employed persons by professional status and occupation" (Eurostat Labour Force Survey). Used only for the occupational employment-share benchmark: `freq = A`, `unit = THS_PER`, `sex = T`, `age = Y15-74`, `wstatus = EMP`.
  - `isco08` categories: `OC1`–`OC9`, `TOTAL`, `OC0`, `NRP`.
  - `sinceTimePeriod = 2008`, `untilTimePeriod = 2024`; same 31 country codes.

## Request 1 — main accident counts (cache: `hsw_mi05_NR_all.json`)

- Dataset: `hsw_mi05`
- Parameters: `unit=NR`, `severity=TOTAL&severity=D_GE4&severity=FAT`, `isco88=TOTAL&isco88=ISCO1-5&isco88=ISCO7-9&isco88=ISCO0&isco88=UNK&isco88=ISCO1&...&isco88=ISCO9`, `time=2008...2024` (one parameter per year)
- Used by: `code/stage1_isco_check.py` (metadata, coverage ratio, occupational shares, flags), and reused offline by `code/build_occupation_panel.py`.

## Request 2 — percentage-unit check, 2024 (cache: `hsw_mi05_PC_2024.json`)

- Dataset: `hsw_mi05`
- Parameters: `unit=PC`, `severity=D_GE4`, `isco88=<same 14 categories as Request 1>`, `time=2024`
- Purpose: cross-check that `PC` values use the TOTAL (including UNK) denominator; the main shares are computed from `NR` counts over the nine ISCO categories. In 2024, PC-based ISCO7-9/TOTAL and NR-based ISCO7-9/NR TOTAL agreed to a maximum absolute difference of 0.0001 (Spearman 1.0000), e.g. France had an UNK share of 28.08%.

## Request 3 — LFS occupational employment counts (cache: `lfsa_egais_2008_2024.json`)

- Dataset: `lfsa_egais`
- Parameters: `freq=A`, `unit=THS_PER`, `sex=T`, `age=Y15-74`, `wstatus=EMP`, `isco08=OC1&...&isco08=OC9&isco08=TOTAL&isco08=OC0&isco08=NRP`, `geo=<31 countries>`, `sinceTimePeriod=2008`, `untilTimePeriod=2024`
- Used by: `code/lfs_employment_probe.py` (availability/alignment check; writes `lfs_occupation_panel.csv`) and `code/employment_ratio_analysis.py`.
- Note: LFS country-years align with 100% of the 515 ESAW `hsw_mi05` country-years (UK 2020–2024 missing from both tables). LFS covers all economic activities and self-reported employment aged 15–74; ESAW covers NACE A, C–N recorded accidents. The ratio is a same-country-year composition benchmark, not a per-worker risk rate.

## Flag handling

- Break-in-series (`b`) flags in the main NR query: 71 country-years carry a `b` flag. Two years are full-table breaks: 2011 (31 countries, 1,302 cells) and 2020 (28 countries, 1,176 cells); these years are excluded from the main sample and reported separately.
- Twelve partial-flag country-years are retained in primary analyses (BE 2014; DE 2017; EL 2014, 2023; ES 2013, 2019; FR 2014, 2017, 2022; NL 2014; NO 2014, 2023); a sensitivity analysis excludes all `b`-flagged country-years (D_GE4 367 country-years, median 0.7246 vs 0.7232; FAT ≥20 284, 0.7619 vs 0.7625; ratio 2.3474 / 2.4069).
