# 阶段 2 · 数据字典：Eurostat ESAW 欧洲职业事故年龄梯度面板（2008–2024）

> 2026-12-23 ｜ round-006 候选 1 ｜ 离线构建自阶段 1 缓存 `_cache/hsw_mi01_RT_SINC.json` 与 `_cache/hsw_mi01_NR.json`（原始只读 Eurostat dissemination API 响应，未重新联网）
> 脚本：`build_age_panel.py` → `age_gradient_panel.csv`、`results.json`

## 1. 数据来源与口径

- 数据集：Eurostat ESAW `hsw_mi01`，维度为 freq、unit、age、sex、severity、nace_r2、geo、time。
- 筛选：`nace_r2=A_C-N`（NACE Rev.2 的 A 与 C–N，排除 B 与 O–U），`sex=T`（合计），`severity` 取 `D_GE4`（非致死，事故后至少 4 个完整日历日缺勤）与 `FAT`（致死，事故后 1 年内死亡），`age` 取五个五岁组 `Y18-24/Y25-34/Y35-44/Y45-54/Y55-64` 与两个宽口径组 `Y_LT25/Y_GE55`，`geo` 保留两字母国家代码，`time` 为 2008–2024。
- `unit=RT_SINC`：标准化发生率，官方按经济活动结构（EU 权重，NACE A 与 C–N）标准化，不是按年龄或性别结构标准化。
- `unit=NR`：事故绝对人数（未加权计数）。
- 发布状态旗标：`b` 表示时间序列断点。面板保留每国家年是否带旗标。

## 2. 面板规模

- `age_gradient_panel.csv` 共 1,030 行，维度为 severity × geo × year，两个严重度各 515 行，31 个国家代码，17 个年份。
- 覆盖国家：AT BE BG CH CY CZ DE DK EE EL ES FI FR HR HU IE IS IT LT LU LV MT NL NO PL PT RO SE SI SK UK。

## 3. 字段说明

| 字段 | 类型 | 说明 |
|---|---|---|
| sev | 字符 | 严重度，`D_GE4` 非致死或 `FAT` 致死 |
| geo | 字符 | 两字母国家代码 |
| year | 整数 | 年份，2008–2024 |
| Y18-24_rate 等 7 个 | 数值 | 各年龄组 RT_SINC 标准化发生率（具体单位与分母以 Eurostat 元数据定义为准），缺失为空 |
| Y18-24_cnt 等 7 个 | 数值 | 各年龄组 NR 绝对事故数，缺失为空 |
| flag_any | 字符 | 该严重度该国家年任一保留年龄组带 `b` 旗标则为 `b`，否则为空 |
| ratio_18_24_vs_55_64 | 数值 | `Y18-24_rate / Y55-64_rate`，分母缺失或为 0 时为空 |
| ratio_wide | 数值 | `Y_LT25_rate / Y_GE55_rate`，宽口径，分母缺失或为 0 时为空 |

## 4. 缺失与旗标实测

- 两个严重度覆盖一致：`D_GE4` 与 `FAT` 各 515 个有值单元格（31 国 × 17 年 = 527，缺 12 格，与阶段 1 一致）。
- `b` 旗标在国家年层面：`FAT` 共 44 个国家年带旗标，其中 2020 年 30 个国家年，2014 年 5 个，2011 年 2 个，其他年份少量。`D_GE4` 剔除 2020 年后有 13 个国家年带旗标。
- 2020 年两个严重度的全部 30 个上报国家均带 `b` 旗标，主分析剔除 2020 年，含 2020 年结果作为敏感性并列。
- 宽口径 `Y_LT25/Y_GE55` 在 2008–2009 年只有 1 个国家可配对，实际可用于敏感性分析的年份为 2010–2024。

## 5. 与阶段 1 的一致性

`build_age_panel.py` 内置 9 项断言，把本面板复算的 D_GE4 逐年与合并率比、FAT 2008/2023/2024 率比、宽口径合并率比与 `阶段1-Eurostat年龄梯度/feasibility_age_gradient.json` 逐项比对，全部通过（容差 0.001）。
