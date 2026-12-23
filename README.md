# eurostat-esaw-age-gradient-injury-rates

Analysis code and derived results for a descriptive ecological analysis of the age gradient in reported occupational injury rates across 31 European countries, 2008–2024, using public Eurostat ESAW data.

## Study summary

- Data: Eurostat "Accidents at work by sex, age and severity (NACE Rev. 2 activity A, C–N), standardised incidence rate (RT_SINC) and number of accidents (NR)" (indicator `hsw_mi01`; non-fatal accidents with ≥4 complete calendar days of absence `D_GE4` and fatal accidents `FAT`; sex = TOTAL; NACE sections A and C–N), retrieved from the Eurostat dissemination API (JSON-stat 2.0) on 23 December 2026.
- Period and sample: 31 European countries, 2008–2024 (527 potential country-year cells per severity; 515 published country-years per severity; 12 missing cells identical in both severities: Croatia 2008–2009, Iceland 2008–2010, Portugal 2008, United Kingdom 2019–2024).
- Measures: within country-year ratio of the RT_SINC standardised incidence rate at ages 18–24 to the rate at ages 55–64, separately for D_GE4 and FAT; medians, interquartile ranges, proportions above 1, and national-cluster bootstrap 95% confidence intervals (2,000 replicates, random seed 20261223). FAT ratios were pooled over three periods (2008–2012, 2013–2017, 2018–2024) with at least 10 fatal cases per age group; 2020 was excluded from the main analysis because all reporting countries carried a break-in-series flag.
- Main results: D_GE4 had 515 published country-years − 2 double-zero country-years (Iceland 2021 and 2024) = 513 valid paired ratios; excluding 2020 gave 483 country-years. Pooled median ratio 1.543 (95% CI 1.343–1.689; IQR 1.160–1.851), with 85.9% (95% CI 77.3–93.4) above 1; the median was 1.359 in 2008 (n = 28) and 1.718 in 2024 (n = 29). FAT median period ratios were 0.539 (n = 24), 0.453 (n = 21) and 0.480 (n = 19), with 0–8.3% of countries above 1; across the 18 countries included in all three periods, 17 had ratios below 1 in every period.
- Sensitivity: including 2020 (D_GE4 median 1.552, n = 513), excluding all break-flagged country-years (1.551, n = 470), broader age groups under 25 versus 55 years or older (1.611, n = 428; available from 2010 onwards), fatal count thresholds of 0/≥5/≥20, and 14 rolling three-year windows (medians 0.433–0.622, all below 1) all preserved the direction of the two patterns.
- The analysis is descriptive and ecological; no causal claims and no significance testing. The broad age groups and break flags are retained as sensitivity analyses, and the annual median trend is presented descriptively only.

## Repository contents

- `code/stage1_age_gradient.py` — stage-1 Eurostat API download and coverage/feasibility checks.
- `code/build_age_panel.py` — panel construction and Stage 2 main analyses; writes `results/`.
- `code/revise_v02_analysis.py` — v0.2 revision analyses in response to the adversarial review: sample-count reconciliation, national-cluster bootstrap 95% confidence intervals, common-country fatal analysis, break-flag sensitivity and supplementary tables S1–S2.
- `code/make_figures.py` — Figures 1–4 (600 dpi PNG/TIF) and `figure_sources.json`.
- `code/check_numbers_v02.py` — assertions confirming manuscript numbers against the results files.
- `results/` — stage-1 feasibility JSON, the country-year panel CSV, Stage 2 results JSON, v0.2 revision results JSON and Table S1/S2 CSV files.
- `figures/` — Figures 1–4 (600 dpi PNG) and `figure_sources.json`.
- `docs/` — data dictionary, analysis plan, results summaries, adversarial self-review, v0.2 revision notes, STROBE checklist, numbers traceability, verified references and stage-1 feasibility brief.
- `data_cache/` — raw Eurostat JSON-stat responses used by stage 1 (`hsw_mi01` NR and RT_SINC tables).
- `manuscript/Manuscript_draft_v0.2.md` — manuscript draft (Industrial Health format).

## Reproducing

1. Run `python code/stage1_age_gradient.py` to retrieve the two Eurostat tables from the dissemination API (or use the cached JSON-stat files in `data_cache/`).
2. Run `python code/build_age_panel.py` to rebuild the country-year panel and `results_stage2.json`.
3. Run `python code/revise_v02_analysis.py`, `python code/make_figures.py` and `python code/check_numbers_v02.py`.

The scripts use the original project directory layout for cache paths (`阶段1-Eurostat年龄梯度/_cache` etc.); adjust the path constants at the top of a script if you clone the repository elsewhere.

## Data availability

Eurostat table `hsw_mi01` is publicly available from the Eurostat Data Browser (https://ec.europa.eu/eurostat/databrowser/) and the Eurostat dissemination API. This repository contains derived aggregate data, analysis code, results, figures and documentation only; no individual-level data are included.

## Contact

Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. ORCID: 0009-0002-9609-2968.
