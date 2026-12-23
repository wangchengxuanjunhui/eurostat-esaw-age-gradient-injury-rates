# -*- coding: utf-8 -*-
"""round-006 候选 1 · 阶段 2：Eurostat ESAW 职业事故年龄梯度国家年面板与主分析。

只读阶段 1 缓存（_cache/hsw_mi01_RT_SINC.json 与 hsw_mi01_NR.json），不联网。
输出：age_gradient_panel.csv、results.json。
设计（按阶段 1 简报第 6 节）：
1) 主指标：同国同年 18–24 岁对 55–64 岁 RT_SINC 率比，D_GE4 逐年，FAT 分期合并。
2) FAT 主分析用三个分期（2008–2012、2013–2017、2018–2024，主口径剔除 2020 年），
   每国在期内先对逐年率取均值，再算率比；计数门槛：期内两年龄组 NR 合并计数均 >=10。
   门槛（>=5 / >=20 / 无门槛）作敏感性。
3) 敏感性：含 2020、剔除 b 旗标国家年、宽口径 <25 vs >=55、FAT 3 年滚动窗。
4) 与阶段 1 feasibility_age_gradient.json 的重叠指标做断言交叉核对。
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
STAGE1 = HERE.parent / "阶段1-Eurostat年龄梯度"
CACHE = STAGE1 / "_cache"
OUT_CSV = HERE / "age_gradient_panel.csv"
OUT_JSON = HERE / "results.json"
FEAS = STAGE1 / "feasibility_age_gradient.json"

AGES = ["Y18-24", "Y25-34", "Y35-44", "Y45-54", "Y55-64"]
AGEP = ["Y_LT25", "Y_GE55"]
YEARS = list(range(2008, 2025))
PERIODS = [("2008-2012", 2008, 2012), ("2013-2017", 2013, 2017), ("2018-2024", 2018, 2024)]


def unpack(d):
    ids, sizes = d["id"], d["size"]
    strides, s = {}, 1
    for dim in reversed(ids):
        strides[dim] = s
        s *= sizes[ids.index(dim)]
    rev = {}
    for dim in ids:
        idx = d["dimension"][dim]["category"].get("index", {})
        if isinstance(idx, list):
            idx = {k: i for i, k in enumerate(idx)}
        rev[dim] = {i: n for n, i in idx.items()}
    rows = []
    for k, v in d.get("value", {}).items():
        pos = int(k)
        rec = {dim: rev[dim][pos // strides[dim] % sizes[ids.index(dim)]] for dim in ids}
        rows.append((rec, float(v)))
    flags = {}
    for k, f in (d.get("status") or {}).items():
        pos = int(k)
        rec = tuple(rev[dim][pos // strides[dim] % sizes[ids.index(dim)]] for dim in ids)
        flags[rec] = f
    return rows, flags


def load_from_cache(fname):
    d = json.loads((CACHE / fname).read_text(encoding="utf-8"))
    rows, flags = unpack(d)
    recs = []
    for rec, v in rows:
        g = rec["geo"]
        if not (len(g) == 2 and g.isalpha()):
            continue
        key = tuple(rec[x] for x in d["id"])
        recs.append({"geo": g, "year": int(rec["time"]), "sev": rec["severity"],
                     "age": rec["age"], "value": v, "flag": flags.get(key, "")})
    return pd.DataFrame(recs)


def quant(xs):
    a = np.asarray([x for x in xs if x is not None and np.isfinite(x)], dtype=float)
    if len(a) == 0:
        return {"n": 0}
    return {"n": int(len(a)), "median": round(float(np.median(a)), 4),
            "q1": round(float(np.percentile(a, 25)), 4),
            "q3": round(float(np.percentile(a, 75)), 4),
            "share_gt1": round(float((a > 1).mean()), 4),
            "min": round(float(a.min()), 4), "max": round(float(a.max()), 4)}


def main():
    rate = load_from_cache("hsw_mi01_RT_SINC.json")
    cnt = load_from_cache("hsw_mi01_NR.json")

    # ---------- 面板 ----------
    pr = rate.pivot_table(index=["sev", "geo", "year"], columns="age", values="value", aggfunc="first")
    pc = cnt.pivot_table(index=["sev", "geo", "year"], columns="age", values="value", aggfunc="first")
    pf = rate[rate.flag != ""].groupby(["sev", "geo", "year"]).flag.first()
    idx = pr.index
    pn = pr.copy()
    pn.columns = [c + "_rate" for c in pn.columns]
    cn = pc.reindex(idx)
    cn.columns = [c + "_cnt" for c in cn.columns]
    panel = pd.concat([pn, cn], axis=1).reset_index()
    panel["flag_any"] = [pf.get((s, g, y), "") for s, g, y in zip(panel.sev, panel.geo, panel.year)]
    for age in AGES + AGEP:
        if age + "_rate" not in panel.columns:
            panel[age + "_rate"] = np.nan
    for age in AGES + AGEP:
        if age + "_cnt" not in panel.columns:
            panel[age + "_cnt"] = np.nan
    panel["ratio_18_24_vs_55_64"] = np.where(
        panel["Y55-64_rate"] > 0, panel["Y18-24_rate"] / panel["Y55-64_rate"], np.nan)
    panel["ratio_wide"] = np.where(
        panel["Y_GE55_rate"] > 0, panel["Y_LT25_rate"] / panel["Y_GE55_rate"], np.nan)
    panel = panel.sort_values(["sev", "geo", "year"]).reset_index(drop=True)
    panel.to_csv(OUT_CSV, index=False, encoding="utf-8-sig")

    out = {"source": "Eurostat ESAW hsw_mi01 RT_SINC + NR, NACE A_C-N, sex=T, 2008-2024 (offline from stage1 cache)",
           "panel_rows": int(len(panel)),
           "panel_by_sev": {s: int((panel.sev == s).sum()) for s in ("D_GE4", "FAT")},
           "years": YEARS}

    # ---------- D_GE4 逐年梯度（主：剔 2020；敏感性：含 2020） ----------
    dge = panel[panel.sev == "D_GE4"].copy()
    annual = {}
    for y in YEARS:
        sy = dge[dge.year == y]
        rr = sy["ratio_18_24_vs_55_64"].dropna().tolist()
        rr = [float(x) for x in rr if x != np.inf]
        ww = sy["ratio_wide"].dropna().tolist()
        annual[str(y)] = {"pairs": quant(rr), "wide": quant(ww) if len(ww) else {"n": 0}}
    out["dge4_annual"] = annual
    dge_excl = dge[dge.year != 2020]
    out["dge4_pooled_excl2020"] = quant(dge_excl["ratio_18_24_vs_55_64"].dropna().tolist())
    out["dge4_pooled_incl2020"] = quant(dge["ratio_18_24_vs_55_64"].dropna().tolist())
    out["dge4_pooled_wide_excl2020"] = quant(dge_excl["ratio_wide"].dropna().tolist())
    out["dge4_pooled_wide_incl2020"] = quant(dge["ratio_wide"].dropna().tolist())
    # b 旗标敏感性：剔除任一年龄带 b 的国家年
    dge_clean = dge_excl[dge_excl["flag_any"] == ""]
    out["dge4_pooled_excl2020_excl_b"] = quant(dge_clean["ratio_18_24_vs_55_64"].dropna().tolist())
    out["dge4_b_flag_country_years_excl2020"] = int((dge_excl["flag_any"] != "").sum())
    # 首末年关键值
    out["dge4_2008"] = annual["2008"]["pairs"]
    out["dge4_2024"] = annual["2024"]["pairs"]
    # 年度中位率比描述性 OLS（剔 2020）
    ys, ms = [], []
    for y in YEARS:
        if y == 2020:
            continue
        q = annual[str(y)]["pairs"]
        if q.get("n", 0) > 0:
            ys.append(y)
            ms.append(q["median"])
    if len(ys) >= 5:
        slope, intercept = np.polyfit(ys, ms, 1)
        pred = slope * np.asarray(ys) + intercept
        ss_res = float(((np.asarray(ms) - pred) ** 2).sum())
        ss_tot = float(((np.asarray(ms) - np.mean(ms)) ** 2).sum())
        out["dge4_median_trend"] = {"years": int(len(ys)), "slope_per_year": round(float(slope), 5),
                                    "r2": round(1 - ss_res / ss_tot, 4) if ss_tot > 0 else None}
    # 各年龄组中位率（探针）
    med_by_age = {}
    for y in (2008, 2024):
        sy = dge[dge.year == y]
        med_by_age[str(y)] = {a: (round(float(sy[a + "_rate"].dropna().median()), 2)
                                 if sy[a + "_rate"].notna().any() else None) for a in AGES}
    out["dge4_median_rate_by_age"] = med_by_age

    # ---------- FAT 分期合并 ----------
    fat = panel[panel.sev == "FAT"].copy()
    fat_by_year = {}
    for y in YEARS:
        sy = fat[fat.year == y]
        fat_by_year[str(y)] = quant(sy["ratio_18_24_vs_55_64"].dropna().tolist())
    out["fat_annual_single_year"] = fat_by_year

    def fat_period(period_name, y0, y1, threshold=10, drop2020=True, wide=False):
        rows = []
        for g, sub in fat.groupby("geo"):
            sub = sub[(sub.year >= y0) & (sub.year <= y1)]
            if drop2020:
                sub = sub[sub.year != 2020]
            if wide:
                ok = sub.dropna(subset=["Y_LT25_rate", "Y_GE55_rate"])
                if len(ok) == 0:
                    continue
                r1 = ok["Y_LT25_rate"].mean()
                r2 = ok["Y_GE55_rate"].mean()
                c1 = ok["Y_LT25_cnt"].sum()
                c2 = ok["Y_GE55_cnt"].sum()
            else:
                ok = sub.dropna(subset=["Y18-24_rate", "Y55-64_rate"])
                if len(ok) == 0:
                    continue
                r1 = ok["Y18-24_rate"].mean()
                r2 = ok["Y55-64_rate"].mean()
                c1 = ok["Y18-24_cnt"].sum()
                c2 = ok["Y55-64_cnt"].sum()
            rows.append({"geo": g, "years": int(len(ok)), "r1": float(r1), "r2": float(r2),
                         "c1": float(c1), "c2": float(c2)})
        df = pd.DataFrame(rows)
        if len(df) == 0:
            return {"pairs": {"n": 0}, "excluded_by_threshold": 0}
        if threshold is not None:
            keep = df[(df.c1 >= threshold) & (df.c2 >= threshold)].copy()
            n_excl = int(len(df) - len(keep))
        else:
            keep = df.copy()
            n_excl = 0
        keep = keep[keep.r2 > 0]
        keep["ratio"] = keep.r1 / keep.r2
        cstats = {"n_countries_before_threshold": int(len(df)),
                  "n_excluded_by_threshold": n_excl,
                  "median_c1": round(float(keep.c1.median()), 1) if len(keep) else None,
                  "median_c2": round(float(keep.c2.median()), 1) if len(keep) else None,
                  "median_years": round(float(keep.years.median()), 1) if len(keep) else None}
        return {"pairs": quant(keep.ratio.tolist()) if len(keep) else {"n": 0},
                "counts": cstats, "threshold": threshold}

    periods = {}
    for name, y0, y1 in PERIODS:
        periods[name] = fat_period(name, y0, y1, threshold=10, drop2020=True)
    out["fat_periods_main_drop2020"] = periods

    # 门槛敏感性
    sens_thr = {}
    for thr in (None, 5, 20):
        label = "none" if thr is None else "ge%d" % thr
        sens_thr[label] = {name: fat_period(name, y0, y1, threshold=thr, drop2020=True)["pairs"]
                           for name, y0, y1 in PERIODS}
    out["fat_periods_threshold_sensitivity"] = sens_thr

    # 含 2020、剔 b 旗标
    inc2020 = {}
    for name, y0, y1 in PERIODS:
        if y0 <= 2020 <= y1:
            inc2020[name] = fat_period(name, y0, y1, threshold=10, drop2020=False)["pairs"]
    out["fat_periods_incl2020"] = inc2020
    b_sens = {}
    for name, y0, y1 in PERIODS:
        vals = []
        sub = fat[(fat.year >= y0) & (fat.year <= y1) & (fat.year != 2020) & (fat.flag_any == "")]
        for g, s2 in sub.groupby("geo"):
            ok = s2.dropna(subset=["Y18-24_rate", "Y55-64_rate"])
            if len(ok) == 0:
                continue
            c1, c2 = ok["Y18-24_cnt"].sum(), ok["Y55-64_cnt"].sum()
            if c1 >= 10 and c2 >= 10 and ok["Y55-64_rate"].mean() > 0:
                vals.append(float(ok["Y18-24_rate"].mean() / ok["Y55-64_rate"].mean()))
        b_sens[name] = quant(vals) if vals else {"n": 0}
    out["fat_periods_excl_b_flags"] = b_sens
    out["fat_b_flag_country_years_2008_2024"] = int((fat["flag_any"] != "").sum())

    # 宽口径分期
    fat_wide = {}
    for name, y0, y1 in PERIODS:
        res = fat_period(name, y0, y1, threshold=10, drop2020=True, wide=True)
        fat_wide[name] = res
    out["fat_periods_wide"] = fat_wide

    # FAT 3 年滚动窗（剔 2020 的窗口：2008-2010 ... 2022-2024，窗口内含 2020 也剔该年）
    roll = {}
    for start in range(2008, 2022):
        y0, y1 = start, start + 2
        rr = []
        for g, sub in fat.groupby("geo"):
            sub = sub[(sub.year >= y0) & (sub.year <= y1) & (sub.year != 2020)]
            ok = sub.dropna(subset=["Y18-24_rate", "Y55-64_rate"])
            if len(ok) < 2:
                continue
            c1, c2 = ok["Y18-24_cnt"].sum(), ok["Y55-64_cnt"].sum()
            if c1 >= 10 and c2 >= 10 and ok["Y55-64_rate"].mean() > 0:
                rr.append(float(ok["Y18-24_rate"].mean() / ok["Y55-64_rate"].mean()))
        roll["%d-%d" % (y0, y1)] = quant(rr)
    out["fat_rolling3_drop2020"] = roll

    # ---------- 交叉核对阶段 1 ----------
    fe = json.loads(FEAS.read_text(encoding="utf-8"))
    checks = []

    def eq(a, b, tol=1e-3):
        ok = (a is not None and b is not None and abs(float(a) - float(b)) <= tol)
        checks.append((ok, a, b))
        return ok

    # 阶段 1：dge4 2024 median 1.718 n=29；2008 median 1.359 n=28；pooled D_GE4 n=513 median 1.552
    eq(out["dge4_2024"]["median"], fe["gradient_by_year"]["D_GE4"]["2024"]["ratio_18_24_vs_55_64"]["median"])
    eq(out["dge4_2008"]["median"], fe["gradient_by_year"]["D_GE4"]["2008"]["ratio_18_24_vs_55_64"]["median"])
    eq(out["dge4_pooled_incl2020"]["median"], fe["pooled_ratio"]["D_GE4"]["median"])
    eq(out["dge4_pooled_incl2020"]["n"], fe["pooled_ratio"]["D_GE4"]["n"])
    eq(out["fat_annual_single_year"]["2024"]["median"], fe["gradient_by_year"]["FAT"]["2024"]["ratio_18_24_vs_55_64"]["median"])
    eq(out["fat_annual_single_year"]["2008"]["median"], fe["gradient_by_year"]["FAT"]["2008"]["ratio_18_24_vs_55_64"]["median"])
    eq(out["fat_annual_single_year"]["2023"]["median"], fe["gradient_by_year"]["FAT"]["2023"]["ratio_18_24_vs_55_64"]["median"])
    eq(out["dge4_pooled_wide_incl2020"]["median"], fe["pooled_wide_ratio"]["D_GE4"]["median"])
    eq(out["dge4_pooled_wide_incl2020"]["n"], fe["pooled_wide_ratio"]["D_GE4"]["n"])
    out["feasibility_cross_checks"] = [
        {"ok": bool(ok), "stage2": a, "stage1": b} for ok, a, b in checks]
    assert all(ok for ok, _, _ in checks), "阶段 1 交叉核对失败: %s" % [c for c in checks if not c[0]]

    OUT_JSON.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print("wrote", OUT_CSV, OUT_JSON, "rows", len(panel), "checks", len(checks))
    print(json.dumps({k: out[k] for k in ("dge4_pooled_excl2020", "dge4_pooled_incl2020",
                                          "dge4_pooled_excl2020_excl_b", "fat_periods_main_drop2020")},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
