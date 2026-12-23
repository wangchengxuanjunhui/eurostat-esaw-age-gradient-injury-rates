# -*- coding: utf-8 -*-
"""Make Figures 1-4 for the Eurostat ESAW age-gradient manuscript v0.2.

All plotted values are read from the stage-2 outputs (results.json,
age_gradient_panel.csv) and asserted against the manuscript/table values.
Outputs: figures/Figure1-4.{png,tif} (600 dpi, TIFF RGB LZW),
figures/figure_sources.json, figures/figure_captions.md.
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
from PIL import Image

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from matplotlib.lines import Line2D

BASE = Path(__file__).resolve().parent.parent
ST2 = BASE / "阶段2-Eurostat年龄梯度"
HERE = Path(__file__).resolve().parent
OUT = HERE / "figures"
OUT.mkdir(parents=True, exist_ok=True)

res = json.loads((ST2 / "results.json").read_text(encoding="utf-8"))
panel = pd.read_csv(ST2 / "age_gradient_panel.csv")
dge = panel[panel.sev == "D_GE4"].copy()
fat = panel[panel.sev == "FAT"].copy()

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

sources = {"manuscript": "Manuscript_draft_v0.2.md", "generated_by": "make_figures.py"}


def save(fig, name, meta):
    for ext in ("png", "tif"):
        path = OUT / f"{name}.{ext}"
        fig.savefig(path, dpi=600, bbox_inches="tight", facecolor="white",
                    pil_kwargs={"compression": "tiff_lzw"} if ext == "tif" else None)
    plt.close(fig)
    im = Image.open(OUT / f"{name}.png")
    if im.mode != "RGB":
        im = im.convert("RGB")
        im.save(OUT / f"{name}.png", dpi=(600, 600))
    im.save(OUT / f"{name}.tif", dpi=(600, 600), compression="tiff_lzw")
    im = Image.open(OUT / f"{name}.tif")
    assert im.mode == "RGB" and im.info.get("compression") == "tiff_lzw"
    print(name, im.size, im.info.get("dpi"), im.mode, im.info.get("compression"))
    sources[name] = meta


# ================================================================ assertions
assert res["panel_rows"] == 1030
assert len(panel) == 1030 and res["panel_by_sev"] == {"D_GE4": 515, "FAT": 515}
assert len(dge) == 515 and len(fat) == 515

geos = sorted(panel["geo"].unique())
assert len(geos) == 31
all_cells = {(g, y) for g in geos for y in range(2008, 2025)}
miss = sorted(all_cells - set(zip(dge["geo"], dge["year"])))
miss_fat = sorted(all_cells - set(zip(fat["geo"], fat["year"])))
assert miss == miss_fat and len(miss) == 12
assert miss == [("HR", 2008), ("HR", 2009), ("IS", 2008), ("IS", 2009), ("IS", 2010),
                ("PT", 2008), ("UK", 2019), ("UK", 2020), ("UK", 2021), ("UK", 2022),
                ("UK", 2023), ("UK", 2024)]
assert 31 * 17 == 527 and 527 - 12 == 515
assert int((dge.year == 2020).sum()) == 30 and int((fat.year == 2020).sum()) == 30
assert (dge[dge.year == 2020]["flag_any"] == "b").all()
assert (fat[fat.year == 2020]["flag_any"] == "b").all()
assert int((dge.year != 2020).sum()) == 485 and int((fat.year != 2020).sum()) == 485

# non-fatal: 513 paired ratios incl 2020, 483 excl 2020, 2 zero-rate country-years
assert int(dge["ratio_18_24_vs_55_64"].notna().sum()) == 513
main_dge = dge[(dge.year != 2020) & dge["ratio_18_24_vs_55_64"].notna()]
assert len(main_dge) == 483 and main_dge["geo"].nunique() == 31
zero_rows = dge[dge["ratio_18_24_vs_55_64"].isna()]
assert sorted(zip(zero_rows.geo, zero_rows.year)) == [("IS", 2021), ("IS", 2024)]
assert (zero_rows[["Y18-24_rate", "Y55-64_rate"]] == 0.0).all().all()
assert res["dge4_pooled_excl2020"]["n"] == 483
assert round(res["dge4_pooled_excl2020"]["median"], 4) == 1.5433
assert round(res["dge4_pooled_excl2020"]["q1"], 4) == 1.1595
assert round(res["dge4_pooled_excl2020"]["q3"], 4) == 1.8509
assert round(res["dge4_pooled_excl2020"]["share_gt1"], 4) == 0.8592

# fatal: period recomputation reproducing results.json exactly (to 4 decimals)
PERIODS = [("2008–2012", 2008, 2012), ("2013–2017", 2013, 2017), ("2018–2024", 2018, 2024)]
KEYMAP = {"2008–2012": "2008-2012", "2013–2017": "2013-2017", "2018–2024": "2018-2024"}
fat_ratios = {}
fat_meta = {}
for label, y0, y1 in PERIODS:
    rows = []
    for g, sub in fat.groupby("geo"):
        s = sub[(sub.year >= y0) & (sub.year <= y1) & (sub.year != 2020)]
        ok = s.dropna(subset=["Y18-24_rate", "Y55-64_rate"])
        if len(ok) == 0:
            continue
        r1 = ok["Y18-24_rate"].mean()
        r2 = ok["Y55-64_rate"].mean()
        rows.append({"geo": g, "r1": float(r1), "r2": float(r2),
                     "c1": float(ok["Y18-24_cnt"].sum()), "c2": float(ok["Y55-64_cnt"].sum())})
    df = pd.DataFrame(rows)
    assert len(df) == 31  # countries before threshold in each period
    keep = df[(df.c1 >= 10) & (df.c2 >= 10)].copy()
    n_excl = int(len(df) - len(keep))
    keep = keep[keep.r2 > 0].copy()
    keep["ratio"] = keep.r1 / keep.r2
    vals = keep["ratio"].to_numpy()
    ref = res["fat_periods_main_drop2020"][KEYMAP[label]]
    assert len(keep) == ref["pairs"]["n"]
    assert n_excl == ref["counts"]["n_excluded_by_threshold"]
    assert round(float(np.median(vals)), 4) == ref["pairs"]["median"]
    assert round(float(np.percentile(vals, 25)), 4) == ref["pairs"]["q1"]
    assert round(float(np.percentile(vals, 75)), 4) == ref["pairs"]["q3"]
    assert round(float((vals > 1).mean()), 4) == ref["pairs"]["share_gt1"]
    assert ref["pairs"]["n"] == {"2008–2012": 24, "2013–2017": 21, "2018–2024": 19}[label]
    assert n_excl == {"2008–2012": 7, "2013–2017": 10, "2018–2024": 12}[label]
    fat_ratios[label] = keep
    fat_meta[label] = {"n": int(len(keep)), "excluded": n_excl,
                       "median": float(np.median(vals)),
                       "q1": float(np.percentile(vals, 25)),
                       "q3": float(np.percentile(vals, 75)),
                       "share_gt1": float((vals > 1).mean()),
                       "min": float(vals.min()), "max": float(vals.max())}
assert round(fat_meta["2008–2012"]["median"], 3) == 0.539
assert round(fat_meta["2013–2017"]["median"], 3) == 0.453
assert round(fat_meta["2018–2024"]["median"], 3) == 0.480

# age-group median rates (D_GE4) recomputed from the panel
AGES = ["Y18-24", "Y25-34", "Y35-44", "Y45-54", "Y55-64"]
med_rates = {}
for y in (2008, 2024):
    sy = dge[dge.year == y]
    med_rates[y] = {a: float(sy[a + "_rate"].dropna().median()) for a in AGES}
    for a in AGES:
        assert abs(med_rates[y][a] - res["dge4_median_rate_by_age"][str(y)][a]) <= 0.01
assert int(dge[dge.year == 2008]["Y18-24_rate"].notna().sum()) == 28
assert int(dge[dge.year == 2024]["Y18-24_rate"].notna().sum()) == 30
assert round(med_rates[2008]["Y18-24"], 1) == 2939.1 and round(med_rates[2024]["Y55-64"], 1) == 754.6

# ================================================================ Figure 1
fig, ax = plt.subplots(figsize=(10.2, 7.6))
ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis("off")


def box(x, y, w, h, text, fc="#eef4fb", ec="#2c5aa0", fs=8.2, bold=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.6,rounding_size=1.2",
                                linewidth=0.9, edgecolor=ec, facecolor=fc))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs,
            fontweight="bold" if bold else "normal", linespacing=1.45)


def arrow(x1, y1_, x2, y2):
    ax.add_patch(FancyArrowPatch((x1, y1_), (x2, y2), arrowstyle="-|>", mutation_scale=10,
                                 linewidth=0.9, color="#333333", shrinkA=0, shrinkB=0))


ax.text(50, 97.6, "Figure 1. Flow diagram of sample construction", ha="center", va="center",
        fontsize=11.5, fontweight="bold")

box(4, 82.5, 92, 11.5,
    "Eurostat ESAW indicator hsw_mi01 (NACE Rev. 2 sections A and C–N; both sexes; 2008–2024)\n"
    "Standardised incidence rate (RT_SINC) and number of accidents (NR)\n"
    "31 countries × 17 years = 527 potential country-year cells per severity",
    fc="#e8f0fb", fs=8.4)

box(12, 65.0, 76, 11.5,
    "Missing country-year cells in both severities: 12\n"
    "Croatia 2008–2009 · Iceland 2008–2010 · Portugal 2008 · United Kingdom 2019–2024\n"
    "Published country-years per severity: 515",
    fc="#fff6e5", ec="#b26a00", fs=8.2)

box(3, 33.0, 45, 24.5,
    "Non-fatal accidents (D_GE4): 515 published country-years\n"
    "− 2 country-years with zero rates in both age groups\n"
    "   (Iceland 2021, 2024) → 513 valid paired ratios\n"
    "− 2020: 30 country-years, break flag b in all\n"
    "   reporting countries → 483 remaining\n"
    "Main analysis: 483 country-years across 31 countries",
    fc="#e4f2e8", ec="#2e7d32", fs=7.9)

box(52, 33.0, 45, 24.5,
    "Fatal accidents (FAT): 515 published country-years\n"
    "2020 excluded; years pooled into 3 periods\n"
    "Threshold: ≥10 fatal cases per age group\n"
    "per country-period\n"
    "2008–2012: 24 included (7 excluded)\n"
    "2013–2017: 21 included (10 excluded)\n"
    "2018–2024: 19 included (12 excluded)\n"
    "31 countries before threshold each period",
    fc="#fdecea", ec="#b23b3b", fs=7.8)

box(8, 11.5, 84, 13.0,
    "Main non-fatal analysis: 483 country-years; median ratio 1.543 (IQR 1.160–1.851); 85.9% > 1\n"
    "Main fatal analysis: 24 / 21 / 19 countries per period; median ratios 0.539 / 0.453 / 0.480\n"
    "Proportion of countries with a fatal ratio > 1: 8.3% / 0.0% / 5.3%",
    fc="#eef2f7", ec="#44546a", fs=8.0, bold=False)

ax.text(50, 4.0,
        "RT_SINC: standardised incidence rate (EU activity-structure weights). D_GE4: non-fatal accident with ≥4 complete calendar days of absence.\n"
        "FAT: death within one year of the accident. 2020 is excluded from all main analyses because every reporting country carried a break-in-series flag.",
        ha="center", va="center", fontsize=7.1, color="#333333", linespacing=1.5)

arrow(50, 82.5, 50, 76.5)
arrow(40, 65.0, 26, 57.5)
arrow(60, 65.0, 74, 57.5)
arrow(25.5, 33.0, 42, 24.5)
arrow(74.5, 33.0, 58, 24.5)

save(fig, "Figure1", {
    "sources": ["阶段2-Eurostat年龄梯度/results.json",
                "阶段2-Eurostat年龄梯度/age_gradient_panel.csv"],
    "values": {"potential_cells_per_severity": 527, "missing_cells": 12,
               "published_country_years_per_severity": 515,
               "year_2020_country_years": 30,
               "non_fatal_zero_rate": 2, "non_fatal_valid_pairs": 513,
               "non_fatal_paired": 483, "non_fatal_countries": 31,
               "fatal_before_threshold_per_period": 31,
               "fatal_included": {"2008–2012": 24, "2013–2017": 21, "2018–2024": 19},
               "fatal_excluded": {"2008–2012": 7, "2013–2017": 10, "2018–2024": 12},
               "dge4_pooled_median": 1.5433, "dge4_pooled_q1": 1.1595,
               "dge4_pooled_q3": 1.8509, "dge4_pooled_share_gt1": 0.8592,
               "fat_medians": [0.539, 0.453, 0.480],
               "fat_share_gt1": [0.083, 0.0, 0.053]},
})

# ================================================================ Figure 2
years = list(range(2008, 2025))
med = np.array([res["dge4_annual"][str(y)]["pairs"]["median"] for y in years])
q1 = np.array([res["dge4_annual"][str(y)]["pairs"]["q1"] for y in years])
q3 = np.array([res["dge4_annual"][str(y)]["pairs"]["q3"] for y in years])
share = np.array([res["dge4_annual"][str(y)]["pairs"]["share_gt1"] for y in years])
ns = np.array([res["dge4_annual"][str(y)]["pairs"]["n"] for y in years])
ymask = np.array([y != 2020 for y in years])
assert round(med[0], 3) == 1.359 and round(med[-1], 3) == 1.718
assert round(med[12], 3) == 1.719  # 2020 index 12

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9.8, 7.2), sharex=True,
                               gridspec_kw={"height_ratios": [3.0, 1.25], "hspace": 0.12})
yrs = np.array(years)
ax1.errorbar(yrs[ymask], med[ymask],
             yerr=np.vstack([med[ymask] - q1[ymask], q3[ymask] - med[ymask]]),
             fmt="o-", color="#2f5d8a", markersize=5.0, lw=1.4,
             elinewidth=1.0, capsize=3, capthick=1.0, zorder=4,
             label="Median country-year ratio (IQR); 2020 excluded")
ax1.errorbar([2020], [med[12]],
             yerr=[[med[12] - q1[12]], [q3[12] - med[12]]],
             fmt="D", mfc="white", mec="#c0504d", ecolor="#c0504d", color="#c0504d",
             markersize=6.5, elinewidth=1.2, capsize=3, zorder=5,
             label="2020 (break flag in all countries; shown separately)")
ax1.axhline(1.0, color="0.55", ls=":", lw=1.1, zorder=1)
ax1.text(2008.05, 0.965, "Equal rates (ratio = 1)", fontsize=7.3, color="0.35", va="top")
ax1.set_ylim(0.90, 2.45)
ax1.set_xlim(2007.5, 2024.7)
ax1.set_ylabel("Ratio of RT_SINC, ages 18–24 / 55–64")
ax1.grid(True, axis="y", color="0.9", lw=0.6, zorder=0)
ax1.set_axisbelow(True)
ax1.set_title("Figure 2. Annual median ratio of non-fatal (D_GE4) standardised incidence rates, "
              "ages 18–24 to 55–64, 2008–2024", fontsize=10.4, fontweight="bold", pad=10)
ax1.legend(loc="upper left", fontsize=7.6, frameon=True, framealpha=0.95)
ax1.annotate("1.359", xy=(2008, med[0]), xytext=(2008.15, med[0] - 0.17),
             fontsize=7.6, color="#1f3f5c")
ax1.annotate("1.719", xy=(2020, q3[12]), xytext=(2019.55, q3[12] + 0.16),
             fontsize=7.6, color="#8c2f2c")
ax1.annotate("1.718", xy=(2024, med[-1]), xytext=(2023.25, med[-1] - 0.21),
             fontsize=7.6, color="#1f3f5c")
ax1.text(0.985, 0.035,
         "Pooled 2008–2024 (excluding 2020): median 1.543 (IQR 1.160–1.851)\n"
         "85.9% of 483 country-years > 1 (range 0.287–4.990)",
         transform=ax1.transAxes, ha="right", va="bottom", fontsize=7.8,
         bbox=dict(boxstyle="round,pad=0.35", facecolor="white", edgecolor="0.75", alpha=0.95))

colors = ["#4c78a8"] * len(years)
colors[12] = "#e8a09a"
bars = ax2.bar(yrs, share * 100, width=0.72, color=colors, edgecolor="#33475b", lw=0.6, zorder=3)
bars[12].set_hatch("///")
for x, s in zip(yrs, share * 100):
    ax2.text(x, s + 1.5, f"{s:.1f}", ha="center", va="bottom", fontsize=6.4)
ax2.axhline(85.92, color="#2f5d8a", ls="--", lw=1.0, zorder=2)
ax2.set_ylim(0, 108)
ax2.set_ylabel("Countries with\nratio > 1 (%)")
ax2.grid(True, axis="y", color="0.9", lw=0.6, zorder=0)
ax2.set_axisbelow(True)
ax2.set_xticks(yrs)
ax2.set_xticklabels([f"{y}\n(n={n})" for y, n in zip(years, ns)], fontsize=7.2)
ax2.set_xlabel("Year (number of countries with a paired ratio)")
save(fig, "Figure2", {
    "sources": ["阶段2-Eurostat年龄梯度/results.json"],
    "values": {"years": years,
               "median": [round(float(x), 4) for x in med],
               "q1": [round(float(x), 4) for x in q1],
               "q3": [round(float(x), 4) for x in q3],
               "share_gt1": [round(float(x), 4) for x in share],
               "n": [int(x) for x in ns],
               "pooled_n": 483, "pooled_median": 1.5433,
               "pooled_q1": 1.1595, "pooled_q3": 1.8509,
               "pooled_share_gt1": 0.8592, "pooled_min": 0.2873, "pooled_max": 4.9904},
})

# ================================================================ Figure 3
rng = np.random.default_rng(20261223)
fig, ax = plt.subplots(figsize=(9.4, 5.9))
xs = np.arange(3)
for i, (label, _, _) in enumerate(PERIODS):
    vals = fat_ratios[label]["ratio"].to_numpy()
    jit = rng.uniform(-0.13, 0.13, len(vals))
    ax.scatter(i + jit, vals, s=22, facecolor="#9fb8d8", edgecolor="#41587a",
               linewidth=0.45, alpha=0.75, zorder=2,
               label="Included country ratios" if i == 0 else None)
    ax.errorbar([i], [fat_meta[label]["median"]],
                yerr=[[fat_meta[label]["median"] - fat_meta[label]["q1"]],
                      [fat_meta[label]["q3"] - fat_meta[label]["median"]]],
                fmt="o", color="#c0504d", ecolor="#c0504d", markersize=7.5,
                elinewidth=1.7, capsize=5, capthick=1.4, zorder=5,
                label="Median (IQR)" if i == 0 else None)
    ax.text(i, fat_meta[label]["q3"] + 0.075, f"{fat_meta[label]['median']:.3f}",
            ha="center", va="bottom", fontsize=8.6, fontweight="bold", color="#8c2f2c")
ax.axhline(1.0, color="0.4", ls="--", lw=1.2, zorder=1, label="Equal rates (ratio = 1)")
ax.set_xticks(xs)
ax.set_xticklabels([f"{label}\nn = {fat_meta[label]['n']}; "
                    f"{fat_meta[label]['share_gt1']*100:.1f}% > 1" for label, _, _ in PERIODS],
                   fontsize=8.8)
ax.set_xlim(-0.55, 2.55)
ax.set_ylim(0.05, 1.62)
ax.set_ylabel("Ratio of RT_SINC, ages 18–24 / 55–64\n(period-pooled; 2020 excluded)")
ax.grid(True, axis="y", color="0.9", lw=0.6, zorder=0)
ax.set_axisbelow(True)
ax.set_title("Figure 3. Period-pooled fatal (FAT) age ratio by period, threshold ≥10 fatal cases "
             "per age group", fontsize=10.4, fontweight="bold", pad=10)
leg1 = ax.legend(loc="upper right", fontsize=8.0, frameon=True, framealpha=0.95)
ax.text(0.012, 0.975,
        "Grey dots: included countries; red marker and whiskers: median (Q1–Q3).\n"
        "Periods: 2008–2012, 2013–2017, 2018–2024.",
        transform=ax.transAxes, va="top", ha="left", fontsize=7.2, color="0.3")
save(fig, "Figure3", {
    "sources": ["阶段2-Eurostat年龄梯度/results.json",
                "阶段2-Eurostat年龄梯度/age_gradient_panel.csv"],
    "values": {label: {"n": fat_meta[label]["n"], "excluded": fat_meta[label]["excluded"],
                       "median": round(fat_meta[label]["median"], 4),
                       "q1": round(fat_meta[label]["q1"], 4),
                       "q3": round(fat_meta[label]["q3"], 4),
                       "share_gt1": round(fat_meta[label]["share_gt1"], 4),
                       "min": round(fat_meta[label]["min"], 4),
                       "max": round(fat_meta[label]["max"], 4)} for label, _, _ in PERIODS},
    "note": "Country ratios recomputed from age_gradient_panel.csv with the stage-2 "
            "fat_period rule and asserted to match results.json at 4 decimals.",
})

# ================================================================ Figure 4
age_labels = ["18–24", "25–34", "35–44", "45–54", "55–64"]
v08 = [med_rates[2008][a] for a in AGES]
v24 = [med_rates[2024][a] for a in AGES]
assert [round(v, 1) for v in v08] == [2939.1, 2119.3, 1795.1, 1852.8, 1890.2]
assert [round(v, 1) for v in v24] == [1516.4, 1078.1, 944.1, 814.2, 754.6]
fig, ax = plt.subplots(figsize=(9.4, 5.7))
x = np.arange(len(AGES))
w = 0.36
b08 = ax.bar(x - w / 2, v08, width=w, color="#2f5d8a", edgecolor="#1f3f5c",
             lw=0.6, label="2008 (n = 28 countries)", zorder=3)
b24 = ax.bar(x + w / 2, v24, width=w, color="#9ecae1", edgecolor="#35586f",
             lw=0.6, label="2024 (n = 30 countries)", zorder=3)
for bars, vals in ((b08, v08), (b24, v24)):
    for rect, v in zip(bars, vals):
        ax.text(rect.get_x() + rect.get_width() / 2, v + 45, f"{v:,.1f}",
                ha="center", va="bottom", fontsize=7.6)
ax.set_xticks(x)
ax.set_xticklabels(age_labels, fontsize=9.4)
ax.set_xlabel("Age group (years)")
ax.set_ylabel("Median standardised incidence rate per 100,000")
ax.set_ylim(0, 3450)
ax.grid(True, axis="y", color="0.9", lw=0.6, zorder=0)
ax.set_axisbelow(True)
ax.legend(loc="upper right", fontsize=8.4, frameon=True, framealpha=0.95)
ax.set_title("Figure 4. Median standardised non-fatal (D_GE4) injury rate by age group, "
             "2008 and 2024", fontsize=10.4, fontweight="bold", pad=10)
fig.tight_layout()
save(fig, "Figure4", {
    "sources": ["阶段2-Eurostat年龄梯度/results.json",
                "阶段2-Eurostat年龄梯度/age_gradient_panel.csv"],
    "values": {"age_groups": age_labels,
               "2008": [round(v, 2) for v in v08],
               "2024": [round(v, 2) for v in v24],
               "n_countries_2008": 28, "n_countries_2024": 30},
    "note": "Medians computed from age_gradient_panel.csv D_GE4 RT_SINC rates and asserted "
            "against dge4_median_rate_by_age in results.json.",
})

(OUT / "figure_sources.json").write_text(
    json.dumps(sources, ensure_ascii=False, indent=2), encoding="utf-8")
print("wrote", OUT / "figure_sources.json")

# figure captions, copied from the manuscript legends
ms = (HERE / "Manuscript_draft_v0.2.md").read_text(encoding="utf-8")
leg_start = ms.index("### Figure legends")
leg_end = ms.index("---", leg_start)
legends = ms[leg_start:leg_end].strip()
(OUT / "figure_captions.md").write_text(
    "# Figure legends (Manuscript_draft_v0.2.md)\n\n" + legends + "\n", encoding="utf-8")
print("wrote", OUT / "figure_captions.md")
