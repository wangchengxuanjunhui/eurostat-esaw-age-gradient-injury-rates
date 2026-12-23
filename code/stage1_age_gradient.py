# -*- coding: utf-8 -*-
"""round-006 候选 1 · 阶段 1 可行性：Eurostat ESAW 欧洲职业事故年龄梯度（2008–2024）。

只读 Eurostat dissemination API（JSON-stat 2.0），原始响应缓存到 _cache/，
结果写 feasibility_age_gradient.json。要点：
1) hsw_mi01 unit=RT_SINC（标准化发生率）与 unit=NR（人数），NACE A_C-N，sex=T，
   severity=D_GE4/FAT，年龄五组 + Y_LT25/Y_GE55，2008–2024。
2) 逐年 18–24 vs 55–64 同国配对率比（中位、IQR、>1 国家比例），宽口径 <25 vs >=55。
3) FAT 计数充足性：NR 分布、<5 与 0 计数占比、发布 flag 分布。
4) 各年龄组中位率与 2008→2024 变化；覆盖率与缺失。
"""
import json
import urllib.parse
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
CACHE = HERE / "_cache"
OUT = HERE / "feasibility_age_gradient.json"
YEARS = [str(y) for y in range(2008, 2025)]
AGES = ["Y18-24", "Y25-34", "Y35-44", "Y45-54", "Y55-64"]
AGEP = ["Y_LT25", "Y_GE55"]


def get_jsonstat(ds, params, fname):
    p = {"format": "JSON", "lang": "EN"}
    p.update(params)
    url = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/%s?%s" % (
        ds, urllib.parse.urlencode(p, doseq=True))
    CACHE.mkdir(parents=True, exist_ok=True)
    cf = CACHE / fname
    if cf.exists() and cf.stat().st_size > 0:
        raw = cf.read_bytes()
    else:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=120) as r:
            raw = r.read()
        cf.write_bytes(raw)
    return json.loads(raw.decode("utf-8")), url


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


def load_panel(unit, fname):
    params = {"unit": unit, "nace_r2": "A_C-N", "sex": "T",
              "severity": ["D_GE4", "FAT"], "age": AGES + AGEP,
              "time": YEARS}
    d, url = get_jsonstat("hsw_mi01", params, fname)
    rows, flags = unpack(d)
    recs = []
    for rec, v in rows:
        g = rec["geo"]
        if not (len(g) == 2 and g.isalpha()):
            continue
        key = tuple(rec[x] for x in d["id"])
        recs.append({"geo": g, "year": int(rec["time"]), "sev": rec["severity"],
                     "age": rec["age"], "value": v, "flag": flags.get(key, "")})
    return pd.DataFrame(recs), url, d


def quant(xs):
    if not xs:
        return None
    a = np.asarray(xs, dtype=float)
    return {"n": int(len(a)), "median": round(float(np.median(a)), 4),
            "q1": round(float(np.percentile(a, 25)), 4),
            "q3": round(float(np.percentile(a, 75)), 4),
            "share_gt1": round(float((a > 1).mean()), 4),
            "min": round(float(a.min()), 4), "max": round(float(a.max()), 4)}


def main():
    rate, url_r, raw_r = load_panel("RT_SINC", "hsw_mi01_RT_SINC.json")
    cnt, url_c, raw_c = load_panel("NR", "hsw_mi01_NR.json")

    out = {"source": "Eurostat ESAW hsw_mi01 (NACE Rev.2 A_C-N, sex=TOTAL)",
           "urls": {"RT_SINC": url_r, "NR": url_c},
           "years": [int(y) for y in YEARS],
           "rate_rows": int(len(rate)), "count_rows": int(len(cnt))}

    # 覆盖率：每年每严重度有 18-24 且 55-64 或宽口径的国家数
    cov = {}
    for sev in ("D_GE4", "FAT"):
        sub = rate[rate.sev == sev]
        ymap = {}
        for y in YEARS:
            sy = sub[sub.year == int(y)]
            pivot = sy.pivot_table(index="geo", columns="age", values="value", aggfunc="first")
            both = pivot.dropna(subset=["Y18-24", "Y55-64"]) if {"Y18-24", "Y55-64"} <= set(pivot.columns) else pd.DataFrame()
            wide = pivot.dropna(subset=["Y_LT25", "Y_GE55"]) if {"Y_LT25", "Y_GE55"} <= set(pivot.columns) else pd.DataFrame()
            ymap[y] = {
                "n_18_24": int(sy[sy.age == "Y18-24"].geo.nunique()),
                "n_55_64": int(sy[sy.age == "Y55-64"].geo.nunique()),
                "n_paired": int(len(both)),
                "n_wide_paired": int(len(wide)),
                "geos_missing_any_age": sorted(set(sy.geo.unique()) - set(both.index))[:12] if len(both) else [],
            }
        cov[sev] = ymap
    out["coverage"] = cov

    # 年度年龄梯度（同国配对）
    grad = {}
    for sev in ("D_GE4", "FAT"):
        sub = rate[rate.sev == sev]
        yg = {}
        for y in YEARS:
            sy = sub[sub.year == int(y)]
            pv = sy.pivot_table(index="geo", columns="age", values="value", aggfunc="first")
            if not {"Y18-24", "Y55-64"} <= set(pv.columns):
                continue
            b = pv.dropna(subset=["Y18-24", "Y55-64"])
            b = b[b["Y55-64"] > 0]
            ratio = (b["Y18-24"] / b["Y55-64"]).tolist()
            # 中位年龄组率
            med_age = {a: round(float(pv[a].dropna().median()), 3) if a in pv.columns and pv[a].notna().any() else None for a in AGES}
            wide = None
            if {"Y_LT25", "Y_GE55"} <= set(pv.columns):
                w = pv.dropna(subset=["Y_LT25", "Y_GE55"])
                w = w[w["Y_GE55"] > 0]
                if len(w):
                    wide = quant((w["Y_LT25"] / w["Y_GE55"]).tolist())
            yg[y] = {"ratio_18_24_vs_55_64": quant(ratio),
                     "median_rate_by_age": med_age,
                     "wide_lt25_vs_ge55": wide}
        grad[sev] = yg
    out["gradient_by_year"] = grad

    # 合并各年配对率比（2008-2024）
    for sev in ("D_GE4", "FAT"):
        sub = rate[rate.sev == sev]
        pv = sub.pivot_table(index=["geo", "year"], columns="age", values="value", aggfunc="first")
        b = pv.dropna(subset=["Y18-24", "Y55-64"])
        b = b[b["Y55-64"] > 0]
        out.setdefault("pooled_ratio", {})[sev] = quant((b["Y18-24"] / b["Y55-64"]).tolist())

    # FAT 计数充足性（NR）
    cnt_fat = cnt[cnt.sev == "FAT"]
    cnt_dge = cnt[cnt.sev == "D_GE4"]
    cstats = {}
    for label, df in (("FAT", cnt_fat), ("D_GE4", cnt_dge)):
        d = {}
        for age in AGES + AGEP:
            x = df[df.age == age]
            x = x[x.geo.str.len() == 2]
            vals = x.value.dropna()
            d[age] = {
                "n_cells": int(len(vals)),
                "median": float(vals.median()) if len(vals) else None,
                "p10": float(vals.quantile(0.10)) if len(vals) else None,
                "share_lt5": round(float((vals < 5).mean()), 4) if len(vals) else None,
                "share_zero": round(float((vals == 0).mean()), 4) if len(vals) else None,
                "share_lt20": round(float((vals < 20).mean()), 4) if len(vals) else None,
            }
        cstats[label] = d
    out["count_adequacy"] = cstats

    # FAT 计数按年（18-24 与 55-64）
    fat_year = {}
    for age in ("Y18-24", "Y55-64"):
        x = cnt_fat[(cnt_fat.age == age) & (cnt_fat.geo.str.len() == 2)]
        fat_year[age] = {}
        for y in ("2008", "2015", "2023", "2024"):
            v = x[x.year == int(y)].value.dropna()
            if len(v):
                fat_year[age][y] = {"n": int(len(v)), "median": float(v.median()),
                                    "sum": float(v.sum()), "share_lt5": round(float((v < 5).mean()), 4),
                                    "share_lt10": round(float((v < 10).mean()), 4)}
    out["fat_counts_by_year"] = fat_year

    # 发布 flag 分布（按严重度）
    fdist = {}
    for label, df in (("RT_SINC", rate), ("NR_FAT", cnt_fat), ("NR_D_GE4", cnt_dge)):
        fdist[label] = {str(k): int(v) for k, v in df.flag.value_counts().items()}
        fdist[label + "_by_sev_year"] = {
            sev: {y: int((df[(df.sev == sev) & (df.year == int(y))].flag != "").sum()) for y in YEARS}
            for sev in ("D_GE4", "FAT")
        }
    out["flag_distribution"] = fdist

    # 宽口径（<25 vs >=55）合并结果
    for sev in ("D_GE4", "FAT"):
        sub = rate[rate.sev == sev]
        pv = sub.pivot_table(index=["geo", "year"], columns="age", values="value", aggfunc="first")
        if {"Y_LT25", "Y_GE55"} <= set(pv.columns):
            b = pv.dropna(subset=["Y_LT25", "Y_GE55"])
            b = b[b["Y_GE55"] > 0]
            out.setdefault("pooled_wide_ratio", {})[sev] = quant((b["Y_LT25"] / b["Y_GE55"]).tolist())

    # 2024 极端国年样本（FAT 18-24 与 55-64 计数）
    x24 = cnt_fat[(cnt_fat.year == 2024) & (cnt_fat.age.isin(["Y18-24", "Y55-64"]))]
    pv = x24.pivot_table(index="geo", columns="age", values="value", aggfunc="first")
    out["fat_2024_counts_head"] = pv.round(1).to_dict("index") if len(pv) else {}

    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print("wrote", OUT)
    print("rate rows", len(rate), "cnt rows", len(cnt))
    print(json.dumps({k: out[k] for k in ("pooled_ratio", "pooled_wide_ratio") if k in out}, ensure_ascii=False))


if __name__ == "__main__":
    main()
