> **DRAFT v0.2 — Industrial Health submission format (draft for internal review; author block and declarations to be finalised).** Prepared 2026-12-23 for round-006 candidate 1. Revision of v0.1 in response to Gate B adversarial review: sample-count reconciliation (515 → 513 → 483), national-cluster bootstrap 95% confidence intervals, common-country fatal analysis, removal of the descriptive annual-median regression summary, tightened RT_SINC wording, and one-time exclusion of all break-flagged country-years. Unstructured abstract, numeric citations in order of first citation, 5 tables, 4 figure legends, 3 Industrial Health self-citations. Descriptive ecological analysis; no causal claims.

# Age gradient in reported occupational injury rates across 31 European countries, 2008–2024: a descriptive ecological analysis of non-fatal and fatal injuries

**Running title:** AGE GRADIENT IN EUROPEAN OCCUPATIONAL INJURY RATES

**Authors and affiliations:** [To be confirmed]

**Correspondence:** [To be confirmed]

---

## Abstract

Age patterns in occupational injury rates may differ between non-fatal and fatal events, but cross-country comparisons within one reporting framework are scarce. Using Eurostat Statistics on Accidents at Work data for 31 European countries (2008–2024), we analysed the country-year ratio of standardised incidence rates (RT_SINC, NACE A and C–N) at ages 18–24 to ages 55–64, separately for non-fatal accidents with ≥4 days of absence (D_GE4) and fatal accidents (FAT). We summarised medians, interquartile ranges, proportions above 1, and bootstrap 95% confidence intervals (CI). FAT ratios were pooled over three periods with a minimum of 10 fatal cases per age group. Of 515 published country-years, 2 had zero rates in both age groups, leaving 513 paired ratios; excluding 2020 gave 483. The D_GE4 median ratio was 1.543 (95% CI 1.343–1.689), with 85.9% (77.3–93.4) above 1. Fatal median ratios were 0.539 (2008–2012, n = 24), 0.453 (2013–2017, n = 21) and 0.480 (2018–2024, n = 19), with 0–8% of countries above 1. Across 18 countries included in all three periods, 17 had ratios below 1 in every period. Reported non-fatal rates were higher at ages 18–24, whereas reported fatal rates were lower at ages 18–24 than at ages 55–64.

**Key words:** Occupational injuries, Accidents at work, Age groups, Young workers, Older workers, Eurostat

---

## 1. INTRODUCTION

Occupational injuries remain a substantial part of the global burden of work-related disease and death. Global estimates for 2019 attributed 2.9 million deaths to work, including 0.32 million from occupational injuries [1]. In Europe, national statistics on accidents at work are compiled by Eurostat under the European Statistics on Accidents at Work (ESAW) framework, which provides harmonised definitions of fatal and non-fatal events and standardised incidence rates for cross-country comparison [2,3]. Reported rates differ between countries and age groups, and their interpretation is constrained by differences in reporting systems, reference populations and recording practices [3].

Evidence on age and occupational injury comes mainly from single-country surveys, registries or single-outcome analyses. In a postal survey of 2,888 workers in north-eastern France, Chau et al. [4] found that physical job demands and lifestyle were more strongly associated with injury among workers aged 45 years or older than among younger workers. Using the U.S. Census of Fatal Occupational Injuries for 1992–2017, Smith and Pegula [5] described the fatal injury experience of older workers. Ahonen and Benavides [6] compared fatal and non-fatal injury risk between foreign and Spanish workers and reported higher risks in several age groups. Lombardi et al. [7] developed risk profiles from the Italian ESAW construction accident database, Merisalu et al. [8] documented differences between Eurostat and national statistics of agricultural accidents, and Lim et al. [9] examined the association between press freedom and under-reporting of non-fatal occupational injuries across 39 countries. These studies document the heterogeneity of age-related patterns across settings, outcomes and data systems, but they do not compare the age gradient for non-fatal and fatal injuries across countries within the same ESAW framework.

Cross-country descriptions of European injury statistics have focused on levels and their correlates rather than on age-specific patterns. Benavides et al. [10] described fatal occupational injury rates in five European Union countries, and Castaldo et al. [11] examined cross-country heterogeneity in accident rates for 27 countries and its relation to productive-system characteristics, business-cycle indicators and territorial variables. National reporting series have also been analysed for specific settings, including non-fatal occupational accidents in Brunei Darussalam [12], heat-related variation in construction injuries in northern Italy [13], and disparities in fatal injuries between foreign and Korean workers in South Korea [14]. None of these studies, however, compared the age gradient of non-fatal and fatal injuries using one harmonised indicator and the same country-year pairing.

The present study describes the age gradient in reported occupational injury rates across 31 European countries over 2008–2024 using Eurostat ESAW data. It asked: (i) whether reported non-fatal accident rates are higher among workers aged 18–24 than among those aged 55–64 within the same country-year; (ii) whether the direction differs for reported fatal accidents; and (iii) whether both patterns are directionally consistent across alternative count thresholds, break-flag exclusions and broad age-band definitions. The analysis is descriptive and ecological.

---

## 2. SUBJECTS AND METHODS

### 2.1 Data source and indicators

The analysis used published aggregate statistics from Eurostat, the statistical office of the European Union [2]. The indicator table `hsw_mi01` (Accidents at work by sex, age and severity, NACE Rev. 2 activity A, C-N) provides, for each country, year, age group and severity, the standardised incidence rate (unit `RT_SINC`) and the number of accidents (unit `NR`). The severity categories were non-fatal accidents causing at least four complete calendar days of absence from work (`D_GE4`) and fatal accidents, defined as death within one year of the accident (`FAT`) [3]. The age groups used were 18–24 and 55–64 years, with the broader groups under 25 years (`Y_LT25`) and 55 years or older (`Y_GE55`) used for a sensitivity analysis. The age group 15–17 years is also available in the table but was not analysed.

The indicator is restricted to NACE Rev. 2 sections A and C–N, which excludes mining (section B) and most service sectors (sections O–U). The standardised rate `RT_SINC` applies EU weights to the structure of economic activity, setting the relative size of each economic activity in a country to the EU average. It is standardised by activity structure only and is not standardised by age or sex. Within-country ratios of `RT_SINC` therefore compare age-specific rates after activity-structure standardisation but do not adjust for differences in the age-specific employment structure or in the sectoral composition of younger and older workers across countries. Rates were analysed for both sexes combined (`sex = T`); sex-specific strata were not analysed in this version. All records were published national aggregates and no individual-level data were used.

Data were retrieved from the Eurostat dissemination API (JSON-stat 2.0 format) on December 23, 2026; the indicator table was last updated on September 25, 2026. The sample included 31 two-letter country codes: AT, BE, BG, CH, CY, CZ, DE, DK, EE, EL, ES, FI, FR, HR, HU, IE, IS, IT, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK and UK. Aggregate codes (EU27_2020, EU28, EU27_2007 and EU15) were excluded. The study period was 2008–2024, giving up to 17 annual observations per country and 527 potential country-year cells per severity.

### 2.2 Measures and sample construction

The primary measure was the within-country-year ratio of the standardised incidence rate at ages 18–24 to the rate at ages 55–64. A ratio above 1 indicates a higher reported rate among younger workers and a ratio below 1 indicates a higher reported rate among older workers. Ratios were computed only when both rates were available and the denominator was greater than zero.

The panel contained 515 country-year rows per severity out of 527 potential cells (12 missing cells in both severities: Croatia 2008–2009, Iceland 2008–2010, Portugal 2008, United Kingdom 2019–2024). For non-fatal injuries, both rates were reported as 0.00 in two country-years (Iceland 2021 and 2024). With a zero denominator no ratio could be computed, leaving 513 country-years with a valid paired ratio: 515 − 2 = 513. Excluding the 30 country-years in 2020 gave 483 country-years for the main non-fatal analysis: 513 − 30 = 483. For fatal injuries, 23 country-years had 0.00 in both age groups, leaving 492 single-year ratios (462 excluding 2020); single-year fatal ratios were used only for descriptive ranges, and the period-pooled analysis was based on period means and the count threshold described below.

Eurostat status flags were retained. Break-in-series flags (`b`) occurred in 30 of the 30 reporting countries in 2020 for both severities, and in 44 fatal and 13 non-fatal country-years outside 2020. The primary analysis excluded 2020 because every reporting country carried a break flag in that year, indicating a common break in series; 2020 observations were evaluated separately in sensitivity analyses. Other break-flagged country-years were retained in the main analysis and examined in a one-time sensitivity analysis that excluded all break-flagged country-years, including 2020. No imputation was performed.

Fatal accidents are rare among workers aged 18–24, so the number of fatal cases in a country-year is small and single-year fatal ratios are unstable. The main fatal analysis therefore pooled years into three periods: 2008–2012, 2013–2017 and 2018–2024. Within each period and country, the annual rates were averaged for each age group and the ratio of the two period means was computed. A country was included in a period only when the summed number of fatal accidents (unit `NR`) over the period was at least 10 in each of the two age groups. Countries excluded by this threshold were counted and reported. A common-country analysis was restricted to the 18 countries that met the threshold in all three periods; within-country change was summarised as the period ratio in 2018–2024 minus the period ratio in 2008–2012.

### 2.3 Statistical analysis

For each severity and year, the distribution of country ratios was summarised by the number of countries, median, first and third quartiles (Q1, Q3), the proportion of ratios above 1, minimum and maximum. Pooled summaries across all country-years excluding 2020 were also computed. For fatal injuries, the same summary measures were computed for each pooled period and for the three-period sensitivity analyses.

Uncertainty of the core medians and proportions was summarised with a national cluster bootstrap: countries were resampled with replacement for 2,000 replicates (random seed 20261223), and all country-years of a sampled country were retained in each replicate. Bootstrap 95% confidence intervals were taken as the 2.5th and 97.5th percentiles and are reported as descriptive intervals, not as hypothesis tests. The bootstrap was applied to the main non-fatal pooled estimates, the selected-year estimates, the broad age-group sensitivity, the fatal period-pooled main analysis and the common-country analysis. All other sensitivity results are reported as point estimates. No causal or predictive model was fitted, no covariates were adjusted, and each country contributed its country-years without weighting by employment or population.

Sensitivity analyses addressed the following choices: (a) including 2020; (b) excluding all break-flagged country-years, including 2020; (c) using the broader age groups under 25 years versus 55 years or older, available from 2010 onwards; (d) for fatal injuries, changing the minimum count threshold to no threshold, at least 5 cases per age group, or at least 20 cases per age group; and (e) for fatal injuries, using rolling three-year windows in which 2020 was omitted when present (windows required at least two observed years and applied the same count threshold). Analyses were performed in Python 3.14.7 with NumPy 2.5.3, pandas 3.1.1 and SciPy 1.18.1.

### 2.4 Study size, bias and missing data

All country-years with a published value for the two age groups were included. No a priori sample size or power calculation was performed because the analysis is descriptive. Potential sources of bias include differences between national reporting systems in case definitions, coverage, reference population and reporting completeness; differences in the age structure of employment and in statutory retirement ages, which affect the denominator of age-specific rates; the economic-activity standardisation of `RT_SINC`; break-in-series flags; and the small number of fatal accidents among younger workers. Missing values and country-years with zero rates were not imputed. The study is reported in line with the STROBE statement [15].

---

## 3. RESULTS

### 3.1 Panel coverage

The panel comprised 31 countries, 17 years and two severities, giving 515 published country-years per severity out of 527 potential cells. The 12 missing country-year cells were identical in both severities (Croatia 2008–2009, Iceland 2008–2010, Portugal 2008, United Kingdom 2019–2024). Break flags were attached to 44 fatal and 13 non-fatal country-years outside 2020, and to all 30 reporting countries in 2020. The wider age groups under 25 years and 55 years or older were available from 2010 onwards (2008 and 2009 had one country each with wide-band data). Of the 515 published non-fatal country-years, 2 (Iceland 2021 and 2024) had zero rates in both age groups and no valid ratio, leaving 513 valid paired ratios; excluding 2020 left 483. For fatal injuries, 23 country-years had zero rates in both age groups, leaving 492 single-year ratios (462 excluding 2020).

### 3.2 Non-fatal injuries (D_GE4)

Table 1 shows the country-year ratio of the 18–24 to 55–64 standardised non-fatal rate in selected years. The median ratio was 1.359 in 2008 (n = 28; bootstrap 95% CI 1.194–1.671), 1.409 in 2015 (n = 31), 1.719 in 2020 (n = 30) and 1.718 in 2024 (n = 29; 95% CI 1.230–1.966). The proportion of country-years with a ratio above 1 ranged from 80.0% in 2010 to 93.3% in 2022; it was 85.7% (95% CI 71.4–96.4) in 2008 and 82.8% (95% CI 69.0–96.6) in 2024.

Pooled across all years excluding 2020, the median ratio was 1.543 (95% CI 1.343–1.689) and the IQR was 1.160–1.851 over 483 country-years, with 85.9% (95% CI 77.3–93.4) above 1 and values ranging from 0.287 to 4.990 (Table 2). Including 2020 gave a median of 1.552 (95% CI 1.343–1.703) and an IQR of 1.162–1.857 (n = 513), with 86.2% above 1 (95% CI 77.8–93.5). After excluding all break-flagged country-years, including 2020, the median was 1.551 (95% CI 1.346–1.701) and the IQR was 1.161–1.855 (n = 470), with 86.2% above 1 (95% CI 77.8–93.6). With the broader age groups under 25 versus 55 years or older, the pooled median was 1.611 (95% CI 1.395–1.776) and the IQR was 1.185–1.949 (n = 428), with 85.1% above 1 (95% CI 75.7–93.3), and 1.632 (IQR 1.185–1.953, n = 458, 85.2% above 1) when 2020 was included.

The median rate in 2008 was 2,939.1 per 100,000 for ages 18–24 and 1,890.2 for ages 55–64; the intermediate age groups were 2,119.3 (25–34), 1,795.1 (35–44) and 1,852.8 (45–54). In 2024 the median rates were 1,516.4 (18–24), 1,078.1 (25–34), 944.1 (35–44), 814.2 (45–54) and 754.6 (55–64), a monotonic decline with age. In 2008 the lowest median rate was in the 35–44 group.

### 3.3 Fatal injuries (FAT)

Table 3 shows the period-pooled fatal ratios. The median ratio was 0.539 (95% CI 0.463–0.665) with an IQR of 0.446–0.715 in 2008–2012 (24 countries included), 0.453 (95% CI 0.417–0.632) with an IQR of 0.399–0.638 in 2013–2017 (21 countries), and 0.480 (95% CI 0.432–0.556) with an IQR of 0.428–0.563 in 2018–2024 (19 countries). A ratio above 1 was present in 8.3% (95% CI 0.0–20.8), 0.0% (0.0–0.0) and 5.3% (0.0–15.8) of included countries, respectively. The count threshold excluded 7, 10 and 12 countries in the three periods. For included countries, the median fatal case count over the period was 29, 25 and 21 among workers aged 18–24, and 77, 91 and 106 among those aged 55–64.

In single-year descriptive summaries, the median fatal ratio ranged from 0.223 in 2020 to 0.578 in 2015, and the proportion of countries with a ratio above 1 ranged from 6.7% in 2016 to 20.7% in 2011.

Table 4 reports the fatal sensitivity analyses. When no count threshold was applied, the median ratios were 0.499 (n = 30), 0.445 (n = 31) and 0.433 (n = 31) in the three periods. With a threshold of at least 5 cases per age group they were 0.539 (n = 26), 0.473 (n = 24) and 0.443 (n = 26), and with at least 20 cases they were 0.505 (n = 15), 0.545 (n = 12) and 0.509 (n = 11). Including 2020 in the last period gave a median of 0.472 (n = 20, 5.0% above 1). Excluding all break-flagged country-years, including 2020, gave 0.539 (n = 24), 0.492 (n = 21) and 0.480 (n = 19). With the broader age groups the medians were 0.555 (n = 16), 0.452 (n = 21) and 0.426 (n = 19); the 2008–2012 estimate covered 2010–2012 because 2008 and 2009 had one country each with wide-band data. Across the 14 rolling three-year windows, median ratios ranged from 0.433 (2017–2019) to 0.622 (2020–2022), and all were below 1; windows after 2018 included 7 to 11 countries after the count threshold.

### 3.4 Common-country analysis of fatal injuries

Table 5 shows the fatal period ratios restricted to the 18 countries that met the threshold in all three periods. Median ratios were 0.500 (95% CI 0.436–0.690) in 2008–2012, 0.442 (95% CI 0.399–0.598) in 2013–2017 and 0.477 (95% CI 0.428–0.560) in 2018–2024. Seventeen of the 18 countries had a ratio below 1 in every period; the exception was Belgium in 2018–2024 (1.755). The within-country change in the ratio between the last and the first period had a median of −0.021 (IQR −0.175 to 0.072), and 1 of 18 countries (5.6%) had a positive change. Differences across periods were not interpreted as a time trend.

### 3.5 Consistency of the two patterns

Across the 2008–2024 period, the non-fatal median ratio exceeded 1 in every main and sensitivity summary (pooled median 1.543, 95% CI 1.343–1.689; 85.9% of 483 country-years above 1, 95% CI 77.3–93.4). For fatal injuries, median ratios were below 1 in each period and in every sensitivity variant, with bootstrap 95% confidence intervals for the median below 1 in all three periods. The proportion of countries with a fatal ratio above 1 was at most 8.3%, and its 95% confidence interval included 0 in two of the three periods. In the 18 common countries, 17 had a median ratio below 1 in all three periods. Because the intervals for the proportion above 1 included 0 in two periods, the fatal pattern is described as directionally consistent rather than as a fixed proportion.

---

## 4. DISCUSSION

This descriptive ecological analysis of Eurostat ESAW data for 31 European countries found opposite age gradients in reported non-fatal and fatal occupational injury rates. Between 2008 and 2024, the reported standardised incidence rate of non-fatal accidents with four or more days of absence was higher among workers aged 18–24 than among those aged 55–64 within the same country-year: the pooled median ratio was 1.543 (95% CI 1.343–1.689) and 85.9% (95% CI 77.3–93.4) of 483 country-years had a ratio above 1. For reported fatal injuries, the direction was reversed: the median period ratios were 0.539 (2008–2012), 0.453 (2013–2017) and 0.480 (2018–2024), the bootstrap 95% confidence intervals for every period median were below 1, and ratios above 1 were found in 0% to 8.3% of included countries. Across the 18 countries included in all three periods, 17 had a median ratio below 1 in every period. The direction of both gradients was preserved when 2020 was included, when all break-flagged country-years were excluded, when the fatal count threshold was varied, and when broader age groups were used.

The contrast between non-fatal and fatal outcomes is the main finding. A simple reading would be that younger workers experience more accidents that cause absence from work, whereas older workers die from occupational injuries more often. The data are ecological aggregates and cannot establish that interpretation at the individual level. Two features of the indicators need to be kept in view. First, `RT_SINC` is standardised to the EU economic activity structure and not to the age structure of employment, so the ratio compares rates within countries after activity-structure standardisation but not after age-specific employment weighting, and differences in the age-specific composition of employment across countries may contribute to the observed ratios. Second, a fatal accident is recorded when death occurs within one year, whereas a non-fatal accident is recorded only when it causes at least four complete calendar days of absence [3]. The two series therefore capture different thresholds of severity and potentially different reporting channels.

Earlier studies are consistent with the existence of age-related differences but do not provide the same comparison. Chau et al. [4] found that physical job demands and lifestyle had a larger association with injury among French workers aged 45 years or older than among younger workers. Smith and Pegula [5] described fatal occupational injuries among older U.S. workers, and Ahonen and Benavides [6] reported higher injury risks among foreign workers in Spain, particularly in older age groups. The present results add a cross-country descriptive layer to this literature by showing that, in the same 31 countries and years, the direction of the age contrast differs by severity. They are also consistent with analyses of ESAW and related reporting systems showing that national statistics are shaped by reporting and classification practices [7,8,9], and with cross-country studies that document broad heterogeneity in reported accident rates [10,11]. Recent national and regional descriptions [12,13,14] similarly report variations by setting and workforce group that a single summary indicator cannot capture.

Several measurement features qualify the interpretation. Standardised incidence rates use a common economic-activity structure, so the observed age gradient can reflect differences in the age composition of employment within and across countries and in the sectors in which younger and older workers are employed. Age-specific employment denominators, working-time patterns and statutory retirement ages differ across countries, and the age groups 18–24 and 55–64 sit at the boundaries of working life. For fatal injuries, the number of cases among workers aged 18–24 is small: the count threshold and period pooling reduce the influence of zero or near-zero numerator counts, but fatal ratios remain sensitive to low counts, which is why single-year fatal ratios were not used for inference. Break-in-series flags were concentrated in 2020, when all reporting countries carried a flag, and in a small number of countries in other years, and excluding all flagged observations did not change the direction of either pattern. Finally, the indicator covers NACE sections A and C–N only, so mining and most service sectors are outside the analysis.

### Limitations

This is an ecological analysis of published national aggregates. It cannot estimate individual-level risk, identify causal effects of age, job demands, retirement rules or reporting systems, or distinguish changes in occupational risk from changes in reporting and recording practices. The age groups used are broad and the panel cannot follow individuals over time. The fatal analysis pools years and applies a count threshold, which reduces small-number instability but limits the analysis to countries with sufficient fatal cases; the included country set differs across periods, which is why a common-country analysis restricted to 18 countries was used and differences across periods were not interpreted as a time trend. The non-fatal analysis retains annual ratios, whose year-to-year variation includes reporting changes. The analysis was unweighted, did not adjust for economic structure, employment or national income, and did not use the sex-specific data available in the source table. Some country-years lack published values or have zero rates in both age groups, and no imputation was applied. Reporting followed the STROBE statement [15].

### Conclusions

Across 31 European countries in 2008–2024, reported standardised incidence rates of non-fatal occupational injuries with four or more days of absence were higher at ages 18–24 than at ages 55–64, whereas reported fatal occupational injury rates were higher at ages 55–64 than at ages 18–24. These descriptive patterns were directionally consistent across alternative thresholds, flag exclusions and broader age bands, with bootstrap intervals indicating the uncertainty of the estimates. The contrast indicates that the age pattern of reported rates depends on injury severity, so descriptive analyses of occupational injury rates should specify the severity outcome separately for non-fatal and fatal events.

---

## DECLARATIONS

- **Ethics approval and consent to participate:** [To be completed in submission version: publicly available aggregate Eurostat statistics; no individual-level data.]
- **Consent for publication:** Not applicable (no individual-level data).
- **Availability of data and materials:** Eurostat ESAW data are available from https://ec.europa.eu/eurostat/databrowser/ (indicator hsw_mi01). Derived datasets, analysis scripts and results will be deposited in a public repository.
- **Competing interests:** [To be completed.]
- **Funding:** [To be completed.]
- **Authors' contributions:** [To be completed.]
- **Acknowledgements:** [To be completed.]
- **Use of artificial intelligence or AI-assisted technologies:** [To be completed.]
- **Reporting guideline:** STROBE [15]; a STROBE checklist will accompany the submission.

---

## Tables

### Table 1. Within-country-year ratio of the standardised incidence rate at ages 18–24 to the rate at ages 55–64, non-fatal occupational injuries (D_GE4), selected years and pooled, 31 European countries, 2008–2024

| Year | Countries, n | Median ratio | Q1–Q3 | Ratio > 1, % | Minimum | Maximum |
|---|---|---|---|---|---|---|
| 2008 | 28 | 1.359 | 1.097–1.724 | 85.7 | 0.509 | 2.499 |
| 2010 | 30 | 1.444 | 1.173–1.665 | 80.0 | 0.777 | 3.240 |
| 2015 | 31 | 1.409 | 1.053–1.836 | 90.3 | 0.459 | 2.771 |
| 2020 (sensitivity) | 30 | 1.719 | 1.223–1.925 | 90.0 | 0.441 | 2.742 |
| 2021 | 29 | 1.853 | 1.350–2.206 | 86.2 | 0.548 | 3.077 |
| 2022 | 30 | 1.782 | 1.332–1.994 | 93.3 | 0.681 | 3.293 |
| 2023 | 30 | 1.758 | 1.162–2.068 | 90.0 | 0.743 | 4.990 |
| 2024 | 29 | 1.718 | 1.158–2.222 | 82.8 | 0.536 | 3.894 |
| Pooled, excluding 2020 | 483 | 1.543 | 1.160–1.851 | 85.9 | 0.287 | 4.990 |

Values are country-year ratios (18–24 years / 55–64 years) of the RT_SINC standardised incidence rate (NACE Rev. 2 sections A and C–N, both sexes). The pooled row counts country-years rather than countries. 2020 is shown for sensitivity only and was excluded from the pooled row. Bootstrap 95% confidence intervals for selected rows: 2008 median 1.194–1.671 and proportion above 1 71.4–96.4; 2024 median 1.230–1.966 and proportion above 1 69.0–96.6; pooled median 1.343–1.689 and proportion above 1 77.3–93.4.

### Table 2. Pooled non-fatal (D_GE4) age ratios, bootstrap 95% confidence intervals and sensitivity analyses, 31 European countries, 2008–2024

| Analysis | Country-years, n | Median ratio (95% CI) | Q1–Q3 | Ratio > 1, % (95% CI) |
|---|---|---|---|---|
| Main analysis (excluding 2020) | 483 | 1.543 (1.343–1.689) | 1.160–1.851 | 85.9 (77.3–93.4) |
| Including 2020 | 513 | 1.552 (1.343–1.703) | 1.162–1.857 | 86.2 (77.8–93.5) |
| Excluding all break-flagged country-years (including 2020) | 470 | 1.551 (1.346–1.701) | 1.161–1.855 | 86.2 (77.8–93.6) |
| Broad age groups (<25 vs ≥55), excluding 2020 | 428 | 1.611 (1.395–1.776) | 1.185–1.949 | 85.1 (75.7–93.3) |
| Broad age groups (<25 vs ≥55), including 2020 | 458 | 1.632 | 1.185–1.953 | 85.2 |

Ratios are country-year ratios of the RT_SINC standardised incidence rate. Confidence intervals are national-cluster bootstrap 95% intervals (2,000 replicates, random seed 20261223) and are descriptive. The broad age groups were available from 2010 onwards. The main analysis excluded 2020 because all reporting countries carried a break-in-series flag in that year; 13 non-2020 country-years carried a break flag. Two country-years (Iceland 2021 and 2024) had zero rates in both age groups and no valid ratio (515 − 2 = 513; 513 − 30 = 483).

### Table 3. Period-pooled ratio of the fatal occupational injury rate at ages 18–24 to the rate at ages 55–64, 31 European countries, 2008–2024

| Period | Countries included, n | Excluded by threshold, n | Median fatal cases, 18–24 | Median fatal cases, 55–64 | Median ratio (95% CI) | Q1–Q3 | Ratio > 1, % (95% CI) |
|---|---|---|---|---|---|---|---|
| 2008–2012 | 24 | 7 | 29 | 77 | 0.539 (0.463–0.665) | 0.446–0.715 | 8.3 (0.0–20.8) |
| 2013–2017 | 21 | 10 | 25 | 91 | 0.453 (0.417–0.632) | 0.399–0.638 | 0.0 (0.0–0.0) |
| 2018–2024 | 19 | 12 | 21 | 106 | 0.480 (0.432–0.556) | 0.428–0.563 | 5.3 (0.0–15.8) |

For each country and period, annual RT_SINC rates were averaged within the period for each age group and the ratio of the two period means was computed. A country was included when the summed number of fatal accident cases (NR) over the period was at least 10 in each age group. 2020 was excluded from the main analysis. Confidence intervals are national-cluster bootstrap 95% intervals (2,000 replicates, random seed 20261223) and are descriptive. Because the included country set differs across periods, cross-period differences are not interpreted as a time trend.

### Table 4. Sensitivity analyses of the period-pooled fatal age ratio, 31 European countries, 2008–2024

| Analysis | 2008–2012 median (n) | 2013–2017 median (n) | 2018–2024 median (n) |
|---|---|---|---|
| Main analysis (threshold ≥10 per age group, excluding 2020) | 0.539 (24) | 0.453 (21) | 0.480 (19) |
| No count threshold | 0.499 (30) | 0.445 (31) | 0.433 (31) |
| Threshold ≥5 per age group | 0.539 (26) | 0.473 (24) | 0.443 (26) |
| Threshold ≥20 per age group | 0.505 (15) | 0.545 (12) | 0.509 (11) |
| Including 2020 (2018–2024 period only) | — | — | 0.472 (20) |
| Excluding all break-flagged country-years (including 2020) | 0.539 (24) | 0.492 (21) | 0.480 (19) |
| Broad age groups (<25 vs ≥55) | 0.555 (16) | 0.452 (21) | 0.426 (19) |

Values are median period-pooled ratios (number of countries included). The broad age groups were available from 2010 onwards; the 2008–2012 estimate therefore covers 2010–2012, with one country each with wide-band data in 2008 and 2009. All estimates are below 1. The 14 rolling three-year windows had medians between 0.433 and 0.622, all below 1.

### Table 5. Fatal period ratios in the 18 countries included in all three periods, 2008–2024

| Period | Countries, n | Median ratio (95% CI) | Q1–Q3 | Ratio > 1, % (95% CI) |
|---|---|---|---|---|
| 2008–2012 | 18 | 0.500 (0.436–0.690) | 0.428–0.702 | 0.0 (0.0–0.0) |
| 2013–2017 | 18 | 0.442 (0.399–0.598) | 0.388–0.624 | 0.0 (0.0–0.0) |
| 2018–2024 | 18 | 0.477 (0.428–0.560) | 0.425–0.565 | 5.6 (0.0–16.7) |

The 18 common countries were AT, BE, CH, CZ, DE, DK, ES, FR, HU, IT, LT, NL, NO, PL, PT, RO, SE and UK. Seventeen of the 18 countries had a ratio below 1 in all three periods; the exception was Belgium in 2018–2024 (1.755). The within-country change between 2018–2024 and 2008–2012 had a median of −0.021 (IQR −0.175 to 0.072), with 1 of 18 countries (5.6%) above 0. Confidence intervals are national-cluster bootstrap 95% intervals (2,000 replicates, random seed 20261223) and are descriptive.

### Figure legends

- **Figure 1.** Flow diagram of sample construction: Eurostat ESAW indicator hsw_mi01 for 31 countries, 2008–2024 (527 potential country-year cells per severity); 515 published country-years per severity; 2 non-fatal country-years with zero rates in both age groups (Iceland 2021 and 2024) leaving 513 valid paired ratios, and 483 after excluding 2020; fatal countries included by period after the minimum count threshold (24, 21 and 19) and the 18 common countries.
- **Figure 2.** Annual median ratio of the standardised non-fatal occupational injury rate at ages 18–24 to the rate at ages 55–64, 2008–2024, with interquartile range and the proportion of countries with a ratio above 1; 2020 is shown separately and is not included in the pooled summary.
- **Figure 3.** Period-pooled median ratio of the fatal occupational injury rate at ages 18–24 to the rate at ages 55–64 in 2008–2012, 2013–2017 and 2018–2024, with interquartile range and the proportion of countries with a ratio above 1.
- **Figure 4.** Median standardised non-fatal occupational injury rate (per 100,000) by age group in 2008 and 2024 across 31 European countries.

---

## Supporting Information

- **Table S1.** Fatal country-period ratios, case counts, age-specific rates and inclusion status for all 31 countries and three periods (93 rows). File: `Table_S1_FAT_country_period.csv`.
- **Table S2.** Non-fatal country-year ratios, age-specific rates, case counts and break-in-series flags for 483 country-years (excluding 2020). File: `Table_S2_DGE4_country_year.csv`.

---

## References

1. Takala J, Hämäläinen P, Sauni R, Nygård CH, Gagliardi D, Neupane S (2023) Global-, regional- and country-level estimates of the work-related burden of diseases and accidents in 2019. Scand J Work Environ Health **50**, 73–82.
2. Eurostat. Accidents at work by sex, age and severity (NACE Rev. 2 activity A, C-N), standardised incidence rate (RT_SINC) and number of accidents (NR), indicator hsw_mi01 [online database]. https://ec.europa.eu/eurostat/databrowser/ (table updated September 25, 2026; accessed December 23, 2026).
3. European Commission, Eurostat (2013) European Statistics on Accidents at Work (ESAW): summary methodology. Publications Office of the European Union, Luxembourg. DOI: 10.2785/40882.
4. Chau N, Bhattacherjee A, Kunar BM, Lorhandicap Group (2009) Relationship between job, lifestyle, age and occupational injuries. Occup Med (Lond) **59**, 114–119.
5. Smith SMC, Pegula S (2020) Fatal occupational injuries to older workers. Monthly Labor Review. DOI: 10.21916/mlr.2020.2.
6. Ahonen EQ, Benavides FG (2006) Risk of fatal and non-fatal occupational injury in foreign workers in Spain. J Epidemiol Community Health **60**, 424–426.
7. Lombardi M, Fargnoli M, Parise G (2019) Risk profiling from the European Statistics on Accidents at Work (ESAW) accidents' databases: a case study in construction sites. Int J Environ Res Public Health **16**, 4748.
8. Merisalu E, Leppälä J, Jakob M, Rautiainen RH (2019) Variation in Eurostat and national statistics of accidents in agriculture. Agronomy Research. DOI: 10.15159/ar.19.190.
9. Lim SS, Yoon JH, Rhie J, Bae SW, Kim J, Won JU (2018) The relationship between free press and under-reporting of non-fatal occupational injuries with data from representative national indicators, 2015: focusing on the lethality rate of occupational injuries among 39 countries. Int J Environ Res Public Health **15**, 2856.
10. Benavides FG, Benach J, Martínez JM, González S (2005) Description of fatal occupational injury rates in five selected European Union countries: Austria, Finland, France, Spain and Sweden. Safety Science **43**, 497–502.
11. Castaldo A, Germani AR, Marrocco A, Forti M, Salustri A (2023) Drivers and frictions of workplace accidents: an empirical investigation of cross-country European heterogeneity. Applied Economics **56**, 2931–2946.
12. Win KN, Trivedi A, Lai A, Hasylin H, Abdul-Mumin KH (2021) Non-fatal occupational accidents in Brunei Darussalam. Ind Health **59**, 193–200.
13. Riccò M, Vezzosi L, Balzarini F, Odone A, Signorelli C (2020) Air temperatures and occupational injuries in the construction industries: a report from Northern Italy (2000–2013). Ind Health **58**, 182–192.
14. Park J, Park JS, Jung Y, Na M, Jang J, Lee S, Kim Y (2026) Disparities in work-related fatal injuries between foreign and Korean workers. Ind Health. Epub ahead of print. DOI: 10.2486/indhealth.2026-0087.
15. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP (2007) The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet **370**, 1453–1457.
