# -*- coding: utf-8 -*-
"""round-006 候选 1 · 阶段 3 · Gate B 后 v0.2 定量修订包。

响应 Gate B P0.1–P0.4、P1.4、P1.5：
- P0.1 样本计数对账（515 → 513 → 483，定位 2 个无有效配对国年）
- P0.2 国家整群 bootstrap 95% CI（核心中位数与 >1 比例，含 FAT 分期）
- P0.3 共同国家 FAT 分期分析（三期均纳入的国家）
- P0.4 Table S1（FAT 国家-分期）与 Table S2（D_GE4 国家-年）
- P1.4 宽口径分期实际覆盖年份
- P1.5 剔除全部 b 旗标年一次性敏感性

只读阶段 2 面板 CSV，不联网。输出 results_v02_revision.json、Table_S1/S2 与 修订说明_v02.md。
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
PANEL = HERE.parent / "阶段2-Eurostat年龄梯度" / "age_gradient_panel.csv"
OUT_JSON = HERE / "results_v02_revision.json"
SEED = 20261223
B = 2000
PERIODS = [("2008-2012", 2008, 2012), ("2013-2017", 2013, 2017), ("2018-2024", 2018, 2024)]


def qstats(xs):
    a = np.asarray(xs, dtype=float)
    a = a[np.isfinite(a)]
    if len(a) == 0:
        return {"n": 0}
    return {"n": int(len(a)), "median": round(float(np.median(a)), 4),
            "q1": round(float(np.percentile(a, 25)), 4),
            "q3": round(float(np.percentile(a, 75)), 4),
            "share_gt1": round(float((a > 1).mean()), 4),
            "min": round(float(a.min()), 4), "max": round(float(a.max()), 4)}


def cluster_boot(df, geo_col="geo", ratio_col="ratio", B=B, seed=SEED):
    """国家整群 bootstrap：按国家有放回重抽，重抽后合并该国全部行重算中位数与 >1 比例。"""
    rng = np.random.default_rng(seed)
    geos = sorted(df[geo_col].unique())
    garr = [df[df[geo_col] == g][ratio_col].to_numpy(dtype=float) for g in geos]
    garr = [a[np.isfinite(a)] for a in garr]
    meds, shares = [], []
    for _ in range(B):
        pick = rng.integers(0, len(garr), size=len(garr))
        vals = np.concatenate([garr[i] for i in pick])
        meds.append(np.median(vals))
        shares.append((vals > 1).mean())
    meds = np.asarray(meds); shares = np.asarray(shares)
    return {"median_ci_low": round(float(np.percentile(meds, 2.5)), 4),
            "median_ci_high": round(float(np.percentile(meds, 97.5)), 4),
            "share_gt1_ci_low": round(float(np.percentile(shares, 2.5)), 4),
            "share_gt1_ci_high": round(float(np.percentile(shares, 97.5)), 4),
            "n_countries": int(len(geos)), "B": int(B), "seed": int(seed)}


def fat_period_table(fat, y0, y1, threshold=10, drop2020=True):
    rows = []
    for g, sub in fat.groupby("geo"):
        s = sub[(sub.year >= y0) & (sub.year <= y1)]
        if drop2020:
            s = s[s.year != 2020]
        ok = s.dropna(subset=["Y18-24_rate", "Y55-64_rate"])
        if len(ok) == 0:
            rows.append({"geo": g, "years": 0, "c1": 0.0, "c2": 0.0, "r1": np.nan,
                         "r2": np.nan, "ratio": np.nan, "included": False, "reason": "no_pair"})
            continue
        r1 = float(ok["Y18-24_rate"].mean()); r2 = float(ok["Y55-64_rate"].mean())
        c1 = float(ok["Y18-24_cnt"].sum()); c2 = float(ok["Y55-64_cnt"].sum())
        ratio = r1 / r2 if r2 > 0 else np.nan
        inc = (c1 >= threshold and c2 >= threshold and np.isfinite(ratio))
        reason = ""
        if not inc:
            if c1 < threshold or c2 < threshold:
                reason = "below_threshold"
            else:
                reason = "denominator_zero"
        rows.append({"geo": g, "years": int(len(ok)), "c1": c1, "c2": c2, "r1": round(r1, 2),
                     "r2": round(r2, 2), "ratio": round(ratio, 4) if np.isfinite(ratio) else np.nan,
                     "included": bool(inc), "reason": reason})
    return pd.DataFrame(rows)


def main():
    df = pd.read_csv(PANEL)
    out = {"seed": SEED, "B": B}
    dge = df[df.sev == "D_GE4"].copy()
    fat = df[df.sev == "FAT"].copy()

    # ---------- P0.1 样本计数对账 ----------
    dge_valid = dge["ratio_18_24_vs_55_64"].notna()
    fat_valid = fat["ratio_18_24_vs_55_64"].notna()
    bad_dge = dge[~dge_valid][["geo", "year", "Y18-24_rate", "Y55-64_rate", "Y18-24_cnt", "Y55-64_cnt"]]
    out["p0_1_reconciliation"] = {
        "panel_rows_total": int(len(df)),
        "dge4_published_rows": int(len(dge)),
        "dge4_valid_pairs": int(dge_valid.sum()),
        "dge4_invalid_pairs": int((~dge_valid).sum()),
        "dge4_invalid_country_years": [{"geo": r.geo, "year": int(r.year),
                                        "rate_18_24": float(r["Y18-24_rate"]),
                                        "rate_55_64": float(r["Y55-64_rate"])}
                                       for _, r in bad_dge.iterrows()],
        "dge4_pairs_excl_2020": int((dge_valid & (dge.year != 2020)).sum()),
        "dge4_pairs_incl_2020": int(dge_valid.sum()),
        "dge4_2020_rows": int((dge.year == 2020).sum()),
        "dge4_2020_valid_pairs": int((dge_valid & (dge.year == 2020)).sum()),
        "check_515_minus_2_equals_513": int(len(dge)) - int((~dge_valid).sum()) == 513,
        "check_513_minus_30_equals_483": int(dge_valid.sum()) - 30 == 483,
        "fat_published_rows": int(len(fat)),
        "fat_valid_pairs": int(fat_valid.sum()),
        "fat_valid_pairs_excl_2020": int((fat_valid & (fat.year != 2020)).sum()),
        "fat_note": "FAT 另有 23 个国年两年龄组率为 0/0（小国零计数），不参与单年率比；分期合并用期内均值与计数门槛，不受此影响。",
    }

    # ---------- P0.2 国家整群 bootstrap CI ----------
    boot = {}
    dx = dge[dge_valid & (dge.year != 2020)].copy()
    dx["ratio"] = dx["ratio_18_24_vs_55_64"]
    boot["dge4_pooled_excl2020"] = {**qstats(dx["ratio"]), **cluster_boot(dx)}
    dx_in = dge[dge_valid].copy(); dx_in["ratio"] = dx_in["ratio_18_24_vs_55_64"]
    boot["dge4_pooled_incl2020"] = {**qstats(dx_in["ratio"]), **cluster_boot(dx_in)}
    dx_b = dx[dx["flag_any"].isna()].copy()
    boot["dge4_pooled_excl2020_excl_b"] = {**qstats(dx_b["ratio"]), **cluster_boot(dx_b)}
    for y in (2008, 2024):
        dy = dge[dge_valid & (dge.year == y)].copy(); dy["ratio"] = dy["ratio_18_24_vs_55_64"]
        boot["dge4_%d" % y] = {**qstats(dy["ratio"]), **cluster_boot(dy)}
    # 宽口径
    dw = dge[dge_valid & (dge.year != 2020)].dropna(subset=["ratio_wide"]).copy()
    dw["ratio"] = dw["ratio_24_vs_wide"] if "ratio_24_vs_wide" in dw else dw["ratio_wide"]
    boot["dge4_wide_excl2020"] = {**qstats(dw["ratio"]), **cluster_boot(dw)}

    # FAT 分期
    fat_periods = {}
    period_tables = {}
    for name, y0, y1 in PERIODS:
        t = fat_period_table(fat, y0, y1, threshold=10, drop2020=True)
        period_tables[name] = t
        inc = t[t.included].copy()
        inc["ratio"] = inc["ratio"].astype(float)
        fat_periods[name] = {**qstats(inc["ratio"]), **cluster_boot(inc)}
        fat_periods[name]["n_countries"] = int(len(inc))
        fat_periods[name]["n_excluded"] = int((~t.included).sum())
    boot["fat_periods_main_drop2020"] = fat_periods
    out["p0_2_bootstrap_ci"] = boot

    # ---------- P0.3 共同国家 FAT 分析 ----------
    sets = {name: set(period_tables[name][period_tables[name].included].geo) for name, _, _ in PERIODS}
    common = sorted(set.intersection(*sets.values()))
    common_res = {"common_countries": common, "n_common": len(common), "periods": {}}
    for name, _, _ in PERIODS:
        t = period_tables[name]
        tc = t[t.geo.isin(common)].copy()
        tc["ratio"] = tc["ratio"].astype(float)
        common_res["periods"][name] = {**qstats(tc["ratio"]), **cluster_boot(tc),
                                       "n_included_in_period": int(t.included.sum()),
                                       "n_common_included": int(tc.included.sum())}
    # 逐国三期对比：共同国家中每国三期的率比
    piv = {}
    for name, _, _ in PERIODS:
        t = period_tables[name].set_index("geo")
        piv[name] = {g: float(t.loc[g, "ratio"]) if np.isfinite(t.loc[g, "ratio"]) else None for g in common}
    common_res["country_ratio_by_period"] = piv
    # 共同国家中，三期率比均 <1 的国家数、以及 2018-2024 与 2008-2012 的变化
    all_lt1 = [g for g in common if all(v is not None and v < 1 for v in (piv[n][g] for n, _, _ in PERIODS))]
    last = "2018-2024"; first = "2008-2012"
    diffs = [piv[last][g] - piv[first][g] for g in common if piv[last][g] is not None and piv[first][g] is not None]
    common_res["n_all_three_periods_lt1"] = len(all_lt1)
    common_res["countries_all_lt1"] = all_lt1
    common_res["within_country_change_last_minus_first"] = qstats(diffs)
    out["p0_3_common_country_fat"] = common_res

    # ---------- P1.4 宽口径分期实际覆盖年份 ----------
    wide_cov = {}
    for name, y0, y1 in PERIODS:
        yrs = []
        for y in range(y0, y1 + 1):
            if y == 2020:
                continue
            s = fat[(fat.year == y)].dropna(subset=["Y_LT25_rate", "Y_GE55_rate"])
            if len(s) > 0:
                yrs.append({"year": y, "n_countries": int(len(s))})
        wide_cov[name] = {"years_with_wide_data": yrs,
                          "years_with_ge20_countries": [x["year"] for x in yrs if x["n_countries"] >= 20]}
    out["p1_4_wide_fat_coverage"] = wide_cov

    # ---------- P1.5 剔除全部 b 旗标年（含 2020） ----------
    b_all = {}
    dxb = dge[dge_valid & (dge["flag_any"].isna())].copy(); dxb["ratio"] = dxb["ratio_18_24_vs_55_64"]
    b_all["dge4_excl_all_b_years"] = {**qstats(dxb["ratio"]), **cluster_boot(dxb)}
    fat_b = {}
    for name, y0, y1 in PERIODS:
        sub = fat[(fat.year >= y0) & (fat.year <= y1) & (fat["flag_any"].isna())]
        vals = []
        for g, s2 in sub.groupby("geo"):
            ok = s2.dropna(subset=["Y18-24_rate", "Y55-64_rate"])
            if len(ok) == 0:
                continue
            c1, c2 = ok["Y18-24_cnt"].sum(), ok["Y55-64_cnt"].sum()
            if c1 >= 10 and c2 >= 10 and ok["Y55-64_rate"].mean() > 0:
                vals.append(float(ok["Y18-24_rate"].mean() / ok["Y55-64_rate"].mean()))
        fat_b[name] = qstats(vals) if vals else {"n": 0}
    b_all["fat_periods_excl_all_b_years"] = fat_b
    out["p1_5_excl_all_b_years"] = b_all

    # ---------- P0.4 附表 ----------
    # Table S1：FAT 国家-分期
    s1_rows = []
    for name, _, _ in PERIODS:
        t = period_tables[name]
        for _, r in t.sort_values("geo").iterrows():
            s1_rows.append({"period": name, "geo": r.geo, "years_with_pair": int(r.years),
                            "count_18_24": int(r.c1), "count_55_64": int(r.c2),
                            "mean_rate_18_24": r.r1, "mean_rate_55_64": r.r2,
                            "rate_ratio": r.ratio if np.isfinite(r.ratio) else "",
                            "included_main": "yes" if r.included else "no",
                            "exclusion_reason": r.reason})
    s1 = pd.DataFrame(s1_rows)
    s1.to_csv(HERE / "Table_S1_FAT_country_period.csv", index=False, encoding="utf-8-sig")

    # Table S2：D_GE4 国家-年（剔除 2020、仅有效配对）
    s2 = dge[dge_valid & (dge.year != 2020)][
        ["geo", "year", "Y18-24_rate", "Y55-64_rate", "Y18-24_cnt", "Y55-64_cnt",
         "ratio_18_24_vs_55_64", "flag_any"]].copy()
    s2 = s2.rename(columns={"ratio_18_24_vs_55_64": "rate_ratio"})
    s2["flag_any"] = s2["flag_any"].fillna("")
    s2 = s2.sort_values(["geo", "year"])
    s2.to_csv(HERE / "Table_S2_DGE4_country_year.csv", index=False, encoding="utf-8-sig")

    out["table_s1_rows"] = int(len(s1))
    out["table_s2_rows"] = int(len(s2))
    OUT_JSON.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")

    # 断言：核心统计与阶段 2 results.json 一致
    r2 = json.loads((HERE.parent / "阶段2-Eurostat年龄梯度" / "results.json").read_text(encoding="utf-8"))
    checks = [
        (boot["dge4_pooled_excl2020"]["n"], 483),
        (boot["dge4_pooled_excl2020"]["median"], r2["dge4_pooled_excl2020"]["median"]),
        (boot["dge4_pooled_excl2020"]["share_gt1"], r2["dge4_pooled_excl2020"]["share_gt1"]),
        (boot["dge4_wide_excl2020"]["n"], r2["dge4_pooled_wide_excl2020"]["n"]),
        (boot["dge4_wide_excl2020"]["median"], r2["dge4_pooled_wide_excl2020"]["median"]),
    ]
    for name, _, _ in PERIODS:
        checks.append((fat_periods[name]["n"], r2["fat_periods_main_drop2020"][name]["pairs"]["n"]))
        checks.append((fat_periods[name]["median"], r2["fat_periods_main_drop2020"][name]["pairs"]["median"]))
    assert all(abs(float(a) - float(b)) < 5e-4 for a, b in checks), checks
    print("ALL CHECKS PASS")
    print(json.dumps({
        "p0_1": out["p0_1_reconciliation"],
        "dge4_boot": boot["dge4_pooled_excl2020"],
        "fat_boot": {k: {kk: v[kk] for kk in ("n", "median", "share_gt1", "median_ci_low",
                                              "median_ci_high", "share_gt1_ci_low", "share_gt1_ci_high") if kk in v}
                     for k, v in fat_periods.items()},
        "common_n": len(common),
        "common_periods": {k: {kk: v[kk] for kk in ("n", "median", "share_gt1", "median_ci_low", "median_ci_high") if kk in v}
                           for k, v in common_res["periods"].items()},
        "n_all_lt1": len(all_lt1),
        "wide_cov": wide_cov,
    }, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
