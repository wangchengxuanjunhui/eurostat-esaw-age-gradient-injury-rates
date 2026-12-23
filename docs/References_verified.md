# 参考文献核验 · 阶段3-Eurostat年龄梯度 Manuscript_draft_v0.1

> 核验日期：2026-12-23 ｜ 工具：`reference_verify`（14 条 DOI 文献全部 VERIFIED）＋ `paper_get` / `paper_cite`（核实作者、卷期页）＋ Eurostat 官方数据库（1 条）
> 结果：15 条参考文献中 14 条经 `reference_verify` 核验 VERIFIED（含 3 条 Industrial Health 本刊自引），1 条为 Eurostat 官方数据库 hsw_mi01。

| # | 文献 | DOI / 链接 | 核验 |
|---|---|---|---|
| 1 | Takala J, Hämäläinen P, Sauni R, Nygård CH, Gagliardi D, Neupane S (2023) Global-, regional- and country-level estimates of the work-related burden of diseases and accidents in 2019. Scand J Work Environ Health 50, 73–82. | 10.5271/sjweh.4132 | VERIFIED |
| 2 | Eurostat. Accidents at work by sex, age and severity (NACE Rev. 2 activity A, C-N), standardised incidence rate (RT_SINC) and number of accidents (NR), indicator hsw_mi01 [online database]. | https://ec.europa.eu/eurostat/databrowser/ | 官方数据源（JSON-stat API 下载，表更新时间 2026-09-25） |
| 3 | European Commission, Eurostat (2013) European Statistics on Accidents at Work (ESAW): summary methodology. Publications Office of the European Union, Luxembourg. | 10.2785/40882 | VERIFIED |
| 4 | Chau N, Bhattacherjee A, Kunar BM, Lorhandicap Group (2009) Relationship between job, lifestyle, age and occupational injuries. Occup Med (Lond) 59, 114–119. | 10.1093/occmed/kqp002 | VERIFIED |
| 5 | Smith SMC, Pegula S (2020) Fatal occupational injuries to older workers. Monthly Labor Review. | 10.21916/mlr.2020.2 | VERIFIED |
| 6 | Ahonen EQ, Benavides FG (2006) Risk of fatal and non-fatal occupational injury in foreign workers in Spain. J Epidemiol Community Health 60, 424–426. | 10.1136/jech.2005.044099 | VERIFIED |
| 7 | Lombardi M, Fargnoli M, Parise G (2019) Risk profiling from the European Statistics on Accidents at Work (ESAW) accidents' databases: a case study in construction sites. Int J Environ Res Public Health 16, 4748. | 10.3390/ijerph16234748 | VERIFIED |
| 8 | Merisalu E, Leppälä J, Jakob M, Rautiainen RH (2019) Variation in Eurostat and national statistics of accidents in agriculture. Agronomy Research. | 10.15159/ar.19.190 | VERIFIED |
| 9 | Lim SS, Yoon JH, Rhie J, Bae SW, Kim J, Won JU (2018) The relationship between free press and under-reporting of non-fatal occupational injuries with data from representative national indicators, 2015: focusing on the lethality rate of occupational injuries among 39 countries. Int J Environ Res Public Health 15, 2856. | 10.3390/ijerph15122856 | VERIFIED |
| 10 | Benavides FG, Benach J, Martínez JM, González S (2005) Description of fatal occupational injury rates in five selected European Union countries: Austria, Finland, France, Spain and Sweden. Safety Science 43, 497–502. | 10.1016/j.ssci.2005.04.005 | VERIFIED |
| 11 | Castaldo A, Germani AR, Marrocco A, Forti M, Salustri A (2023) Drivers and frictions of workplace accidents: an empirical investigation of cross-country European heterogeneity. Applied Economics 56, 2931–2946. | 10.1080/00036846.2023.2203458 | VERIFIED |
| 12 | Win KN, Trivedi A, Lai A, Hasylin H, Abdul-Mumin KH (2021) Non-fatal occupational accidents in Brunei Darussalam. Ind Health 59, 193–200. | 10.2486/indhealth.2020-0174 | VERIFIED · **Industrial Health 自引 1** |
| 13 | Riccò M, Vezzosi L, Balzarini F, Odone A, Signorelli C (2020) Air temperatures and occupational injuries in the construction industries: a report from Northern Italy (2000–2013). Ind Health 58, 182–192. | 10.2486/indhealth.2018-0268 | VERIFIED · **Industrial Health 自引 2** |
| 14 | Park J, Park JS, Jung Y, Na M, Jang J, Lee S, Kim Y (2026) Disparities in work-related fatal injuries between foreign and Korean workers. Ind Health. Epub ahead of print. | 10.2486/indhealth.2026-0087 | VERIFIED · **Industrial Health 自引 3** |
| 15 | von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP (2007) The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet 370, 1453–1457. | 10.1016/S0140-6736(07)61602-X | VERIFIED |

## 本刊自引检查（全局第 20 条）

- 拟投 Industrial Health，自引 3 条（编号 12、13、14），均为 Industrial Health 2020–2026 年真实文章，经 `reference_verify` 核实：≥2 且 ≤3，满足。
- 三条均与主题相关：文莱非致死职业事故（#12）对应非致死统计，意大利北部建筑业职业伤害（#13）对应欧洲区域数据，韩国劳动者致命职业伤害差异（#14）对应致死结局与工人群体差异。
- 正文引用与文献编号一一对应：首次出现顺序 1–15 与编号一致（`check_numbers_v01.py` 断言通过）。

## 核验说明

- 阶段 1 曾两次 `reference_verify` 超时的 Merisalu 2019（10.15159/ar.19.190）本轮复核为 VERIFIED。
- ESAW 方法学手册（10.2785/40882）本轮 `reference_verify` 返回 VERIFIED（记录首作者字段 European Commission. Eurostat.，题名与年份一致）。
- 14 条 DOI 文献全部 VERIFIED，0 CHECK，0 NOT FOUND。
