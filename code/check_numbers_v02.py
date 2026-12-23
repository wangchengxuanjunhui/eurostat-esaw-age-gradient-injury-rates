# -*- coding: utf-8 -*-
"""Validate key numbers, bootstrap CIs, common-country results, abstract length and
citation order in Manuscript_draft_v0.2.md against stage-2 results.json and the
v0.2 revision package results_v02_revision.json."""
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent
RES = json.loads((BASE.parent / "阶段2-Eurostat年龄梯度" / "results.json").read_text(encoding="utf-8"))
REV = json.loads((BASE / "results_v02_revision.json").read_text(encoding="utf-8"))
TXT = (BASE / "Manuscript_draft_v0.2.md").read_text(encoding="utf-8")

fails = []
warns = []


def close(a, b, tol=0.01):
    return abs(float(a) - float(b)) <= tol


def chk(label, src, stated, tol):
    if not close(src, stated, tol):
        fails.append(f"{label}: source={src} vs draft={stated}")


def _fmt(x, nd):
    from decimal import Decimal, ROUND_HALF_UP
    q = Decimal("1").scaleb(-nd)
    return str(Decimal(str(x)).quantize(q, rounding=ROUND_HALF_UP))


def ci(a, b, nd=3):
    return f"{_fmt(a, nd)}–{_fmt(b, nd)}"


def pct(a, b):
    return f"{_fmt(a * 100, 1)}–{_fmt(b * 100, 1)}"


# --- Abstract word count (<= 200) ---
m = re.search(r"## Abstract\n\n(.*?)\n\n\*\*Key words", TXT, re.S)
abstract = m.group(1)
n_words = len(abstract.split())
print("abstract words:", n_words)
if n_words > 200:
    fails.append(f"abstract too long: {n_words}")

# --- panel ---
chk("panel_rows", RES["panel_rows"], 1030, 0)
chk("panel D_GE4", RES["panel_by_sev"]["D_GE4"], 515, 0)
chk("panel FAT", RES["panel_by_sev"]["FAT"], 515, 0)

# --- D_GE4 selected years ---
sel = {
    "2008": (28, 1.3591, 1.0971, 1.7240, 0.8571, 0.5091, 2.4992),
    "2010": (30, 1.4439, 1.1726, 1.6648, 0.8000, 0.7774, 3.2398),
    "2015": (31, 1.4089, 1.0532, 1.8362, 0.9032, 0.4594, 2.7712),
    "2020": (30, 1.7192, 1.2226, 1.9247, 0.9000, 0.4407, 2.7420),
    "2021": (29, 1.8529, 1.3503, 2.2060, 0.8621, 0.5482, 3.0768),
    "2022": (30, 1.7818, 1.3320, 1.9940, 0.9333, 0.6810, 3.2925),
    "2023": (30, 1.7579, 1.1618, 2.0679, 0.9000, 0.7427, 4.9904),
    "2024": (29, 1.7177, 1.1581, 2.2216, 0.8276, 0.5359, 3.8936),
}
for y, (n, med, q1, q3, sh, lo, hi) in sel.items():
    p = RES["dge4_annual"][y]["pairs"]
    for key, val, tol in (("n", n, 0), ("median", med, 0.001), ("q1", q1, 0.0015),
                          ("q3", q3, 0.0015), ("share_gt1", sh, 0.0006),
                          ("min", lo, 0.0015), ("max", hi, 0.0015)):
        chk(f"dge4 annual {y} {key}", p[key], val, tol)

# --- D_GE4 pooled ---
pooled = [
    ("dge4_pooled_excl2020", 483, 1.5433, 1.1595, 1.8509, 0.8592, 0.2873, 4.9904),
    ("dge4_pooled_incl2020", 513, 1.5522, 1.1623, 1.8567, 0.8616, 0.2873, 4.9904),
    ("dge4_pooled_excl2020_excl_b", 470, 1.5514, 1.1612, 1.8549, 0.8617, 0.2873, 4.9904),
    ("dge4_pooled_wide_excl2020", 428, 1.6112, 1.1848, 1.9492, 0.8505, 0.2889, 5.1275),
    ("dge4_pooled_wide_incl2020", 458, 1.6318, 1.1851, 1.9533, 0.8515, 0.2889, 5.1275),
]
for key, n, med, q1, q3, sh, lo, hi in pooled:
    p = RES[key]
    for f, val, tol in (("n", n, 0), ("median", med, 0.001), ("q1", q1, 0.0015),
                        ("q3", q3, 0.0015), ("share_gt1", sh, 0.0006),
                        ("min", lo, 0.0015), ("max", hi, 0.0015)):
        chk(f"{key} {f}", p[f], val, tol)

# --- age-group median rates ---
for yr in ("2008", "2024"):
    for age in ("Y18-24", "Y25-34", "Y35-44", "Y45-54", "Y55-64"):
        src = RES["dge4_median_rate_by_age"][yr][age]
        stated = {"Y18-24": 2939.14 if yr == "2008" else 1516.41,
                  "Y25-34": 2119.3 if yr == "2008" else 1078.05,
                  "Y35-44": 1795.1 if yr == "2008" else 944.12,
                  "Y45-54": 1852.78 if yr == "2008" else 814.17,
                  "Y55-64": 1890.17 if yr == "2008" else 754.59}[age]
        chk(f"median rate {yr} {age}", src, stated, 0.005)

# --- FAT main periods ---
fat_main = {
    "2008-2012": (24, 7, 29, 77, 0.5387, 0.4464, 0.7149, 0.0833),
    "2013-2017": (21, 10, 25, 91, 0.4534, 0.3990, 0.6377, 0.0000),
    "2018-2024": (19, 12, 21, 106, 0.4795, 0.4275, 0.5629, 0.0526),
}
for per, (n, exc, c1, c2, med, q1, q3, sh) in fat_main.items():
    d = RES["fat_periods_main_drop2020"][per]
    for f, val, tol in (("n", n, 0), ("median", med, 0.001), ("q1", q1, 0.0015),
                        ("q3", q3, 0.0015), ("share_gt1", sh, 0.0006)):
        chk(f"fat main {per} {f}", d["pairs"][f], val, tol)
    chk(f"fat main {per} excluded", d["counts"]["n_excluded_by_threshold"], exc, 0)
    chk(f"fat main {per} median_c1", d["counts"]["median_c1"], c1, 0)
    chk(f"fat main {per} median_c2", d["counts"]["median_c2"], c2, 0)

# --- FAT single-year range ---
fas = RES["fat_annual_single_year"]
mins = min(v["median"] for v in fas.values())
maxs = max(v["median"] for v in fas.values())
miny = min(fas, key=lambda y: fas[y]["median"])
maxy = max(fas, key=lambda y: fas[y]["median"])
if not (miny == "2020" and close(mins, 0.223, 0.001) and maxy == "2015" and close(maxs, 0.578, 0.001)):
    fails.append("FAT single-year median range mismatch")
shmin = min(fas.items(), key=lambda kv: kv[1]["share_gt1"])
shmax = max(fas.items(), key=lambda kv: kv[1]["share_gt1"])
if not (shmin[0] == "2016" and close(shmin[1]["share_gt1"], 0.0667, 0.001)
        and shmax[0] == "2011" and close(shmax[1]["share_gt1"], 0.2069, 0.001)):
    fails.append("FAT single-year share>1 range mismatch")

# --- FAT sensitivity: thresholds ---
for tname, vals in {
    "none": [(30, 0.4987, 0.4167, 0.7019), (31, 0.4451, 0.3755, 0.6349), (31, 0.4333, 0.3271, 0.5629)],
    "ge5": [(26, 0.5387, 0.4397, 0.7159), (24, 0.4728, 0.3952, 0.6335), (26, 0.4433, 0.3468, 0.5544)],
    "ge20": [(15, 0.5047, 0.4707, 0.6895), (12, 0.5449, 0.4339, 0.6525), (11, 0.5085, 0.4283, 0.5605)],
}.items():
    for per, (n, med, q1, q3) in zip(("2008-2012", "2013-2017", "2018-2024"), vals):
        d = RES["fat_periods_threshold_sensitivity"][tname][per]
        chk(f"fat thresh {tname} {per} n", d["n"], n, 0)
        chk(f"fat thresh {tname} {per} median", d["median"], med, 0.001)
        chk(f"fat thresh {tname} {per} q1", d["q1"], q1, 0.0015)
        chk(f"fat thresh {tname} {per} q3", d["q3"], q3, 0.0015)

# --- FAT incl2020, excl b, wide ---
d = RES["fat_periods_incl2020"]["2018-2024"]
chk("fat incl2020 n", d["n"], 20, 0)
chk("fat incl2020 median", d["median"], 0.4724, 0.001)
chk("fat incl2020 share", d["share_gt1"], 0.05, 0.0006)
for per, (n, med) in {"2008-2012": (24, 0.5387), "2013-2017": (21, 0.4922), "2018-2024": (19, 0.4795)}.items():
    x = RES["fat_periods_excl_b_flags"][per]
    chk(f"fat exclb {per} n", x["n"], n, 0)
    chk(f"fat exclb {per} median", x["median"], med, 0.001)
for per, (n, med) in {"2008-2012": (16, 0.5552), "2013-2017": (21, 0.4518), "2018-2024": (19, 0.4259)}.items():
    x = RES["fat_periods_wide"][per]["pairs"]
    chk(f"fat wide {per} n", x["n"], n, 0)
    chk(f"fat wide {per} median", x["median"], med, 0.001)

# --- FAT rolling 3-year windows ---
rw = RES["fat_rolling3_drop2020"]
rmed = {y: v["median"] for y, v in rw.items()}
lo = min(rmed, key=rmed.get)
hi = max(rmed, key=rmed.get)
if not (lo == "2017-2019" and close(rmed[lo], 0.4333, 0.001) and hi == "2020-2022" and close(rmed[hi], 0.6217, 0.001)):
    fails.append("rolling3 median range mismatch")
if len(rw) != 14 or any(v >= 1 for v in rmed.values()):
    fails.append("rolling3 count or direction mismatch")
post2018 = [y for y in rw if y.startswith("2018") or y.startswith("2019") or y.startswith("2020") or y.startswith("2021")]
post_ns = [rw[y]["n"] for y in post2018]
if not (min(post_ns) == 7 and max(post_ns) == 11):
    fails.append("rolling3 post-2018 n range mismatch")

# --- flags and coverage ---
chk("fat b flags", RES["fat_b_flag_country_years_2008_2024"], 44, 0)
chk("dge4 b flags excl2020", RES["dge4_b_flag_country_years_excl2020"], 13, 0)

# ===================== v0.2 revision checks =====================
rc = REV["p0_1_reconciliation"]
chk("dge4_published_rows", rc["dge4_published_rows"], 515, 0)
chk("dge4_valid_pairs", rc["dge4_valid_pairs"], 513, 0)
chk("dge4_pairs_excl_2020", rc["dge4_pairs_excl_2020"], 483, 0)
if not (rc["check_515_minus_2_equals_513"] and rc["check_513_minus_30_equals_483"]):
    fails.append("reconciliation arithmetic flags false")
if [(x["geo"], x["year"]) for x in rc["dge4_invalid_country_years"]] != [("IS", 2021), ("IS", 2024)]:
    fails.append("invalid pair country-years mismatch")
chk("fat_valid_pairs", rc["fat_valid_pairs"], 492, 0)
chk("fat_valid_pairs_excl_2020", rc["fat_valid_pairs_excl_2020"], 462, 0)

bc = REV["p0_2_bootstrap_ci"]
# D_GE4 bootstrap CIs
for key, label in [
    ("dge4_pooled_excl2020", "1.543 (95% CI 1.343–1.689)"),
    ("dge4_pooled_incl2020", "1.552 (95% CI 1.343–1.703)"),
    ("dge4_2008", "1.359 in 2008 (n = 28; bootstrap 95% CI 1.194–1.671)"),
    ("dge4_2024", "1.718 in 2024 (n = 29; 95% CI 1.230–1.966)"),
    ("dge4_wide_excl2020", "1.611 (95% CI 1.395–1.776)"),
    ("dge4_pooled_excl2020_excl_b", "1.551 (95% CI 1.346–1.701)"),
]:
    d = bc[key]
    expect = ci(d["median_ci_low"], d["median_ci_high"])
    if expect not in TXT:
        fails.append(f"{key}: median CI {expect} not found in draft")
    if pct(d["share_gt1_ci_low"], d["share_gt1_ci_high"]) not in TXT:
        fails.append(f"{key}: share CI {pct(d['share_gt1_ci_low'], d['share_gt1_ci_high'])} not found in draft")
# exact string checks for key expressions
for s in ["1.543 (95% CI 1.343–1.689)", "1.552 (95% CI 1.343–1.703)",
          "1.551 (95% CI 1.346–1.701)", "1.611 (95% CI 1.395–1.776)",
          "85.9% (95% CI 77.3–93.4)", "86.2% above 1 (95% CI 77.8–93.5)",
          "86.2% above 1 (95% CI 77.8–93.6)", "85.1% above 1 (95% CI 75.7–93.3)",
          "85.7% (95% CI 71.4–96.4)", "82.8% (95% CI 69.0–96.6)"]:
    if s not in TXT:
        fails.append(f"v0.2 CI string not found: {s}")

# FAT period bootstrap CIs
fat_ci_strings = [
    ("2008-2012", "0.539 (95% CI 0.463–0.665)", "8.3% (95% CI 0.0–20.8)"),
    ("2013-2017", "0.453 (95% CI 0.417–0.632)", "0.0% (0.0–0.0)"),
    ("2018-2024", "0.480 (95% CI 0.432–0.556)", "5.3% (0.0–15.8)"),
]
for per, med_s, sh_s in fat_ci_strings:
    d = bc["fat_periods_main_drop2020"][per]
    exp_ci = ci(d["median_ci_low"], d["median_ci_high"])
    if med_s.split("–")[0].split("(")[0].strip() not in TXT or exp_ci not in TXT:
        fails.append(f"FAT {per} median/CI missing: {exp_ci}")
    exp_sh = pct(d["share_gt1_ci_low"], d["share_gt1_ci_high"])
    if exp_sh not in TXT:
        fails.append(f"FAT {per} share CI missing: {exp_sh}")
for s in ["0.539 (95% CI 0.463–0.665)", "0.453 (95% CI 0.417–0.632)",
          "0.480 (95% CI 0.432–0.556)", "8.3% (95% CI 0.0–20.8)",
          "0.0% (0.0–0.0)", "5.3% (0.0–15.8)"]:
    if s not in TXT:
        fails.append(f"FAT CI string not found: {s}")

# P0.3 common-country
cc = REV["p0_3_common_country_fat"]
chk("common n", cc["n_common"], 18, 0)
if cc["n_common"] != len(cc["common_countries"]):
    fails.append("common country list length mismatch")
for per, s in [("2008-2012", "0.500 (95% CI 0.436–0.690)"),
               ("2013-2017", "0.442 (95% CI 0.399–0.598)"),
               ("2018-2024", "0.477 (95% CI 0.428–0.560)")]:
    d = cc["periods"][per]
    if s not in TXT:
        fails.append(f"common-country string missing: {s}")
    if ci(d["median_ci_low"], d["median_ci_high"]) not in s:
        fails.append(f"common-country CI mismatch {per}: {ci(d['median_ci_low'], d['median_ci_high'])}")
if cc["n_all_three_periods_lt1"] != 17:
    fails.append("n_all_three_periods_lt1 mismatch")
if "Seventeen of the 18 countries had a ratio below 1 in every period" not in TXT:
    fails.append("common-country 17/18 sentence missing")
if "1.755" not in TXT:
    fails.append("Belgium 1.755 missing")
if "−0.021 (IQR −0.175 to 0.072)" not in TXT:
    fails.append("within-country change string missing")
chgc = cc["within_country_change_last_minus_first"]
chk("within-country median", chgc["median"], -0.0213, 0.0006)
chk("within-country q1", chgc["q1"], -0.1745, 0.001)
chk("within-country q3", chgc["q3"], 0.0722, 0.001)

# P1.4 wide FAT coverage 2010-2012
wc = REV["p1_4_wide_fat_coverage"]
if wc["2008-2012"]["years_with_ge20_countries"] != [2010, 2011, 2012]:
    fails.append("wide FAT >=20 countries years mismatch")
for s in ["2010–2012", "one country each with wide-band data in 2008 and 2009"]:
    if s not in TXT:
        fails.append(f"wide FAT 2010-2012 annotation missing: {s}")

# P1.5 excluding all b-flagged country-years
eb = REV["p1_5_excl_all_b_years"]
chk("excl_all_b dge4 n", eb["dge4_excl_all_b_years"]["n"], 470, 0)
chk("excl_all_b dge4 median", eb["dge4_excl_all_b_years"]["median"], 1.5514, 0.001)
for per, (n, med) in {"2008-2012": (24, 0.5387), "2013-2017": (21, 0.4922), "2018-2024": (19, 0.4795)}.items():
    x = eb["fat_periods_excl_all_b_years"][per]
    chk(f"excl_all_b fat {per} n", x["n"], n, 0)
    chk(f"excl_all_b fat {per} median", x["median"], med, 0.001)
if "0.492 (21)" not in TXT:
    fails.append("excl-all-b FAT 2013-2017 0.492 (21) missing")

# P1.2 linear slope removed
tr = RES["dge4_median_trend"]
for bad in ["+0.0257", "0.767", "slope", "R²"]:
    if bad.lower() in TXT.lower():
        fails.append(f"removed trend/slope residue still in draft: {bad}")
if f"{tr['slope_per_year']:.4f}" in TXT or f"{tr['r2']:.3f}" in TXT:
    fails.append("trend values still present in draft")

# P1.3 wording and untested monitoring claim
for bad in ["were more frequent among younger workers", "were more frequent among older workers",
            "may obscure opposite patterns", "stable across alternative"]:
    if bad.lower() in TXT.lower():
        fails.append(f"over-strong wording residue: {bad}")
if "reported non-fatal rates were higher" not in TXT.lower() and "Reported non-fatal rates were higher" not in TXT:
    fails.append("abstract P1.3 wording missing")

# Table S1 / S2 files and row counts
for fn, rows in [("Table_S1_FAT_country_period.csv", 93), ("Table_S2_DGE4_country_year.csv", 483)]:
    p = BASE / fn
    if not p.exists():
        fails.append(f"supplementary file missing: {fn}")
    else:
        nlines = len([l for l in p.read_text(encoding="utf-8").splitlines() if l.strip()])
        if nlines - 1 != rows:
            fails.append(f"{fn}: data rows {nlines - 1} != {rows}")
if "Table S1" not in TXT or "Table S2" not in TXT:
    fails.append("Table S1/S2 citations missing in draft")

# --- citation first-appearance order 1..15 ---
body = TXT.split("## References")[0]
cites = re.findall(r"\[(\d+(?:\s*[,–\-]\s*\d+)*)\]", body)
seen = []
for group in cites:
    for part in re.split(r"\s*,\s*", group):
        part = part.strip()
        if "–" in part or "-" in part:
            a, b = re.split(r"[–\-]", part)
            nums = range(int(a), int(b) + 1)
        else:
            nums = [int(part)]
        for n in nums:
            if n not in seen:
                seen.append(n)
print("citation first-appearance order:", seen)
if seen != list(range(1, 16)):
    fails.append(f"citation order mismatch: {seen}")

# --- self-citations ---
refs_block = TXT.split("## References")[1]
for title in ("Non-fatal occupational accidents in Brunei Darussalam",
              "Air temperatures and occupational injuries in the construction industries",
              "Disparities in work-related fatal injuries between foreign and Korean workers"):
    if title not in refs_block:
        fails.append(f"missing Industrial Health self-citation: {title}")
if refs_block.count("Ind Health") < 3:
    fails.append("fewer than 3 Industrial Health references in reference list")

# --- key printed values ---
must = ["1.543", "1.160–1.851", "85.9", "483", "513", "515", "470", "428",
        "0.539", "0.453", "0.480", "0.472", "0.492",
        "1.359", "1.718", "1.853", "0.287", "4.990",
        "2,939.1", "1,890.2", "1,516.4", "754.6", "44", "13",
        "Iceland 2021 and 2024"]
for s in must:
    if s not in TXT:
        fails.append(f"value string not found in draft: {s}")

print("FAILS:", len(fails))
for f in fails:
    print(" -", f)
print("WARNS:", len(warns))
raise SystemExit(1 if fails else 0)
