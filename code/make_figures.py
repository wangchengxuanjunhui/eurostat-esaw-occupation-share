# -*- coding: utf-8 -*-
"""Make Figures 1-4 for the Eurostat ESAW ISCO occupation-share manuscript v0.1.

All plotted values are read from the stage-2 outputs (results_stage2.json,
occupation_share_panel.csv) and asserted against the manuscript values.
Outputs: figures/Figure1-4.{png,tif} (600 dpi, TIFF RGB LZW),
figures/figure_sources.json, figures/figure_captions.md.
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
from PIL import Image
from scipy.stats import spearmanr

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

BASE = Path(__file__).resolve().parent.parent
ST2 = BASE / "阶段2-Eurostat职业大类"
HERE = Path(__file__).resolve().parent
OUT = HERE / "figures"
OUT.mkdir(parents=True, exist_ok=True)

res = json.loads((ST2 / "results_stage2.json").read_text(encoding="utf-8"))["results"]
panel = pd.read_csv(ST2 / "occupation_share_panel.csv")

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

BLUE = "#0072B2"
ORANGE = "#D55E00"
GREEN = "#009E73"
GREY = "#8C8C8C"
PURPLE = "#6A3D9A"

sources = {"manuscript": "Manuscript_draft_v0.1.md", "generated_by": "make_figures.py"}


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


# ---------- shared data checks against the manuscript ----------
assert len(panel) == 515 and panel["geo"].nunique() == 31
assert int((panel["total_ge4"] > 0).sum()) == 515
assert int((panel["total_fat"] > 0).sum()) == 512
valid_ge4 = panel[panel["valid_ge4"] == 1]
valid_fat = panel[panel["valid_fat"] == 1]
assert len(valid_ge4) == 502 and len(valid_fat) == 495

cov = res["coverage"]
assert cov["valid_ge4_country_years"] == 502 and cov["valid_fat_country_years"] == 495
assert abs(cov["cov_ge4_median"] - 0.9977) < 1e-9
assert abs(cov["cov_ge4_q1"] - 0.9788) < 1e-9 and abs(cov["cov_ge4_q3"] - 1.0) < 1e-9
assert abs(cov["cov_ge4_ge090"] - 0.8854) < 1e-9
assert abs(cov["cov_ge4_ge095"] - 0.8252) < 1e-9
assert abs(cov["cov_fat_median"] - 1.0) < 1e-9
assert abs(cov["cov_fat_q1"] - 0.9747) < 1e-9 and abs(cov["cov_fat_q3"] - 1.0) < 1e-9
assert abs(cov["cov_fat_ge095"] - 0.7891) < 1e-9

ge4_cov95 = valid_ge4[valid_ge4["cov_ge4"] >= 0.95]
fat_cov95 = valid_fat[valid_fat["cov_fat"] >= 0.95]
assert len(ge4_cov95) == 425 and len(fat_cov95) == 404
main_ge4 = ge4_cov95[~ge4_cov95["year"].isin([2011, 2020])]
fat_cov95_ex = fat_cov95[~fat_cov95["year"].isin([2011, 2020])]
main_fat = fat_cov95_ex[fat_cov95_ex["fat_min20"] == 1]
assert len(main_ge4) == 374 and main_ge4["geo"].nunique() == 31
assert len(fat_cov95_ex) == 356
assert len(main_fat) == 290 and main_fat["geo"].nunique() == 27
assert int(panel["flag_b"].sum()) == 71 and int(panel["flag_b_partial"].sum()) == 12
assert int(((valid_ge4["cov_ge4"] < 0.95)).sum()) == 77
assert int(((valid_fat["cov_fat"] < 0.95)).sum()) == 91

by_year = {int(r["year"]): r for r in res["by_year"]}
assert by_year[2008]["ge4_main"]["n"] == 21 and abs(by_year[2008]["ge4_main"]["median"] - 0.7755) < 1e-9
assert abs(by_year[2008]["ge4_main"]["q1"] - 0.7552) < 1e-9
assert abs(by_year[2008]["ge4_main"]["q3"] - 0.8133) < 1e-9
assert by_year[2024]["ge4_main"]["n"] == 29 and abs(by_year[2024]["ge4_main"]["median"] - 0.7035) < 1e-9
assert abs(by_year[2024]["ge4_main"]["q1"] - 0.6646) < 1e-9
assert abs(by_year[2024]["ge4_main"]["q3"] - 0.7440) < 1e-9
assert by_year[2008]["fat_main"]["n"] == 18 and abs(by_year[2008]["fat_main"]["median"] - 0.7780) < 1e-9
assert by_year[2024]["fat_main"]["n"] == 18 and abs(by_year[2024]["fat_main"]["median"] - 0.7740) < 1e-9
assert abs(by_year[2024]["fat_main"]["q1"] - 0.7000) < 1e-9
assert abs(by_year[2024]["fat_main"]["q3"] - 0.8026) < 1e-9
assert by_year[2011]["ge4_main"] is None and by_year[2020]["ge4_main"] is None
assert by_year[2011]["fat_main"] is None and by_year[2020]["fat_main"] is None
assert abs(by_year[2011]["ge4_cov95_incl"]["median"] - 0.7426) < 1e-9
assert abs(by_year[2020]["ge4_cov95_incl"]["median"] - 0.7248) < 1e-9
assert abs(by_year[2011]["fat_cov95_min20_incl"]["median"] - 0.7755) < 1e-9
assert abs(by_year[2020]["fat_cov95_min20_incl"]["median"] - 0.7778) < 1e-9
assert abs(by_year[2019]["ge4_main"]["median"] - 0.6978) < 1e-9

paired = res["paired_fat_minus_ge4_by_year"]
assert paired["2008"] == {"n": 20, "diff_median": 0.026, "fat_higher": 15, "fat_lower": 5}
assert paired["2024"] == {"n": 25, "diff_median": 0.0825, "fat_higher": 20, "fat_lower": 5}
assert paired["2011"]["n"] == 0 and paired["2020"]["n"] == 0
assert len([y for y, r in paired.items() if r["n"] > 0]) == 15

cat = res["y2024_category_medians_all_valid"]
assert abs(cat["D_GE4"]["ISCO7"] - 0.2865) < 1e-9
assert abs(cat["FAT"]["ISCO8"] - 0.2801) < 1e-9
assert abs(cat["D_GE4"]["ISCO5"] - 0.1210) < 1e-9
assert abs(cat["FAT"]["ISCO5"] - 0.0316) < 1e-9
assert cat["D_GE4"]["ISCO1"] + 0 < 0.013 and cat["FAT"]["ISCO2"] < 0.005

# ---------- Figure 1. Sample construction flow diagram ----------
def box(ax, x, y, w, h, text, fc="#FFFFFF", ec="#333333", fs=9.0, weight="normal"):
    p = FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                       boxstyle="round,pad=0.02,rounding_size=0.18",
                       linewidth=1.1, edgecolor=ec, facecolor=fc)
    ax.add_patch(p)
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, linespacing=1.5,
            fontweight=weight)


def arrow(ax, x1, y1, x2, y2):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2),
                                 arrowstyle="-|>", mutation_scale=11,
                                 linewidth=1.1, color="#333333"))


fig, ax = plt.subplots(figsize=(6.8, 7.7))
ax.set_xlim(0, 10)
ax.set_ylim(0, 12.6)
ax.axis("off")

box(ax, 5.0, 11.55, 8.9, 1.45,
    "Eurostat ESAW hsw_mi05 · recorded accidents by ISCO-88 major group\n"
    "NACE A–C–N · 31 European countries, 2008–2024\n"
    "527 potential country-years (31 countries × 17 years)",
    fc="#EAF2FA", fs=8.4, weight="bold")
arrow(ax, 5.0, 10.82, 5.0, 10.25)
box(ax, 5.0, 9.62, 8.9, 1.15,
    "Country-years with a total count reported\n"
    "D_GE4: 515 · FAT: 512 (FAT total = 0 in 3 country-years)",
    fc="#FFFFFF", fs=8.4)
arrow(ax, 5.0, 9.04, 5.0, 8.45)
box(ax, 5.0, 7.78, 8.9, 1.25,
    "Valid occupational composition (nine ISCO categories sum > 0)\n"
    "D_GE4: 502 · FAT: 495\n"
    "excluded (nine categories sum = 0): D_GE4 13, FAT 17 country-years",
    fc="#FFFFFF", fs=7.9)
arrow(ax, 4.65, 7.15, 2.75, 6.55)
arrow(ax, 5.35, 7.15, 7.25, 6.55)

box(ax, 2.55, 5.78, 4.45, 1.25,
    "Coverage ≥ 0.95\n425 country-years\nexcluded: 77 below 0.95",
    fc="#E8F5EF", ec=GREEN, fs=8.0)
box(ax, 7.45, 5.78, 4.45, 1.25,
    "Coverage ≥ 0.95\n404 country-years\nexcluded: 91 below 0.95",
    fc="#E8F5EF", ec=GREEN, fs=8.0)
arrow(ax, 2.55, 5.15, 2.55, 4.55)
arrow(ax, 7.45, 5.15, 7.45, 4.55)
box(ax, 2.55, 3.95, 4.45, 1.15,
    "Exclude 2011 and 2020\nbreak-flagged years\n374 country-years · 31 countries",
    fc="#FBEEE6", fs=7.9)
box(ax, 7.45, 3.95, 4.45, 1.15,
    "Exclude 2011 and 2020\nbreak-flagged years\n356 country-years · 30 countries",
    fc="#FBEEE6", fs=7.9)
arrow(ax, 2.55, 3.37, 2.55, 2.95)
arrow(ax, 7.45, 3.37, 7.45, 2.95)
box(ax, 2.55, 2.2, 4.45, 1.45,
    "Main sample D_GE4\n374 country-years · 31 countries\n2024: 29 countries",
    fc="#E8F5EF", ec=GREEN, fs=8.5, weight="bold")
box(ax, 7.45, 2.2, 4.45, 1.45,
    "Main sample FAT\n≥ 20 fatal accidents\n290 country-years · 27 countries\n2024: 18 countries",
    fc="#E8F5EF", ec=GREEN, fs=7.8, weight="bold")
ax.text(5.0, 0.62,
        "Break-in-series flag (b): 71 country-years — 2011 (31 countries), 2020 (28 countries),\n"
        "partial flags in 12 country-years; both years are excluded from the main sample.",
        ha="center", va="center", fontsize=7.3, color="#444444", linespacing=1.45)
save(fig, "Figure1", {
    "kind": "flow_diagram",
    "data": "occupation_share_panel.csv (valid_ge4, valid_fat, cov_ge4, cov_fat, main_ge4, main_fat, fat_min20) and results_stage2.json",
    "nodes": {
        "potential_country_years": 527,
        "total_ge4_reported": 515,
        "total_fat_reported": 512,
        "valid_ge4": 502,
        "valid_fat": 495,
        "coverage_ge_0.95_ge4": 425,
        "coverage_ge_0.95_fat": 404,
        "main_ge4": 374,
        "main_fat_min20": 290,
        "main_ge4_countries": 31,
        "main_fat_countries": 27,
        "main_ge4_2024": 29,
        "main_fat_2024": 18,
        "flag_b_country_years": 71,
        "flag_b_partial_country_years": 12,
    },
})

# ---------- Figure 2. Annual median ISCO7-9 share, main sample ----------
years = list(range(2008, 2025))
breaks = [2011, 2020]


def series(vals, err_lo, err_hi, mask):
    return (np.array(years)[mask], np.array(vals)[mask],
            np.array(err_lo)[mask], np.array(err_hi)[mask])


ge4_med = np.array([by_year[y]["ge4_cov95_incl"]["median"] for y in years])
ge4_q1 = np.array([by_year[y]["ge4_cov95_incl"]["q1"] for y in years])
ge4_q3 = np.array([by_year[y]["ge4_cov95_incl"]["q3"] for y in years])
ge4_n = np.array([by_year[y]["ge4_cov95_incl"]["n"] for y in years])
fat_med = np.array([by_year[y]["fat_cov95_min20_incl"]["median"] for y in years])
fat_q1 = np.array([by_year[y]["fat_cov95_min20_incl"]["q1"] for y in years])
fat_q3 = np.array([by_year[y]["fat_cov95_min20_incl"]["q3"] for y in years])
fat_n = np.array([by_year[y]["fat_cov95_min20_incl"]["n"] for y in years])
isbreak = np.array([y in breaks for y in years])

fig, ax = plt.subplots(figsize=(7.0, 4.8))
for y in breaks:
    ax.axvspan(y - 0.45, y + 0.45, color="#EDEDED", zorder=0)

for series_vals, q1v, q3v, vals_mask, col, mk, lab in (
        (ge4_med, ge4_q1, ge4_q3, ~isbreak, BLUE, "o", "D_GE4, main sample"),
        (fat_med, fat_q1, fat_q3, ~isbreak, ORANGE, "s", "FAT ≥ 20, main sample")):
    xx = np.array(years)[vals_mask]
    ax.errorbar(xx, series_vals[vals_mask],
                yerr=[series_vals[vals_mask] - q1v[vals_mask], q3v[vals_mask] - series_vals[vals_mask]],
                fmt=mk + "-", color=col, ecolor=col, elinewidth=1.1, capsize=2.6,
                markersize=4.2, linewidth=1.4, zorder=3, label=lab)

ax.errorbar(np.array(years)[isbreak], ge4_med[isbreak],
            yerr=[ge4_med[isbreak] - ge4_q1[isbreak], ge4_q3[isbreak] - ge4_med[isbreak]],
            fmt="o", mfc="white", mec=BLUE, ecolor=BLUE, elinewidth=1.0, capsize=2.6,
            markersize=4.8, zorder=4)
ax.errorbar(np.array(years)[isbreak], fat_med[isbreak],
            yerr=[fat_med[isbreak] - fat_q1[isbreak], fat_q3[isbreak] - fat_med[isbreak]],
            fmt="s", mfc="white", mec=ORANGE, ecolor=ORANGE, elinewidth=1.0, capsize=2.6,
            markersize=4.8, zorder=4)
ax.plot([], [], marker="o", mfc="white", mec="#444444", linestyle="none",
        markersize=4.8, label="Break year (2011, 2020; shown separately)")

# endpoint values printed in the panel header (avoid colliding point labels)
ax.text(0.012, 0.985,
        "Median 2008 → 2024:  D_GE4 0.7755 → 0.7035  ·  FAT 0.7780 → 0.7740",
        transform=ax.transAxes, ha="left", va="top", fontsize=6.9, color="#333333")

ax.set_xlabel("Year (number of countries below each tick: D_GE4 / FAT ≥ 20)")
ax.set_ylabel("ISCO7-9 share of recorded accidents (proportion)")
ax.set_xticks(years)
ax.set_xticklabels([f"{y}\n{nd}/{nf}" for y, nd, nf in zip(years, ge4_n, fat_n)], fontsize=6.2)
ax.set_ylim(0.60, 0.905)
ax.set_yticks(np.arange(0.60, 0.86, 0.05))
ax.grid(axis="y", color="#E0E0E0", linewidth=0.6)
ax.set_title("Median ISCO7-9 share with interquartile range, main sample, 2008–2024",
             fontsize=9.8)
ax.legend(loc="lower left", frameon=False, fontsize=7.2, ncol=1)
save(fig, "Figure2", {
    "kind": "annual_distribution",
    "data": "results_stage2.json (by_year[].ge4_main / ge4_cov95_incl / fat_main / fat_cov95_min20_incl) and occupation_share_panel.csv",
    "years": years,
    "ge4_median": [round(float(x), 4) for x in ge4_med],
    "ge4_q1": [round(float(x), 4) for x in ge4_q1],
    "ge4_q3": [round(float(x), 4) for x in ge4_q3],
    "ge4_n": ge4_n.tolist(),
    "fat_median": [round(float(x), 4) for x in fat_med],
    "fat_q1": [round(float(x), 4) for x in fat_q1],
    "fat_q3": [round(float(x), 4) for x in fat_q3],
    "fat_n": fat_n.tolist(),
    "break_years": breaks,
})

# ---------- Figure 3. Country-specific ISCO7-9 share, 2024 ----------
y24_all = panel[(panel["year"] == 2024) & (panel["valid_ge4"] == 1)].copy()
assert len(y24_all) == 30
assert abs(y24_all["share79_ge4"].median() - 0.7033) < 1e-4
y24_fat = panel[(panel["year"] == 2024) & (panel["main_fat"] == 1) & (panel["fat_min20"] == 1)].copy()
assert len(y24_fat) == 18
assert abs(y24_fat["share79_fat"].median() - 0.7740) < 1e-4
lo = y24_all.sort_values("share79_ge4").iloc[0]
hi = y24_all.sort_values("share79_ge4").iloc[-1]
assert lo["geo"] == "NL" and abs(lo["share79_ge4"] - 0.503077) < 1e-4
assert hi["geo"] == "IS" and abs(hi["share79_ge4"] - 0.794146) < 1e-4
assert y24_all[y24_all["main_ge4"] == 0]["geo"].tolist() == ["FR"]

d3 = y24_all.sort_values("share79_ge4", ascending=True).reset_index(drop=True)
fat_map = dict(zip(y24_fat["geo"], y24_fat["share79_fat"]))
ypos = np.arange(len(d3))

fig, ax = plt.subplots(figsize=(6.9, 7.3))
for i, r in d3.iterrows():
    if r["geo"] in fat_map:
        ax.plot([r["share79_ge4"], fat_map[r["geo"]]], [i, i], color="#C8C8C8",
                linewidth=1.2, zorder=1)
for i, r in d3.iterrows():
    if r["geo"] == "FR":
        ax.scatter(r["share79_ge4"], i, s=30, facecolors="white", edgecolors=BLUE,
                   linewidth=1.2, zorder=4)
    else:
        ax.scatter(r["share79_ge4"], i, s=28, color=BLUE, edgecolor="white",
                   linewidth=0.5, zorder=4)
for geo, val in fat_map.items():
    i = int(d3.index[d3["geo"] == geo][0])
    ax.scatter(val, i, s=34, color=ORANGE, marker="D", edgecolor="white",
               linewidth=0.5, zorder=5)

ax.set_yticks(ypos)
ax.set_yticklabels(d3["geo"].tolist(), fontsize=7.4)
ax.set_xlim(0.32, 1.0)
ax.set_xticks(np.arange(0.4, 1.01, 0.1))
ax.set_xlabel("ISCO7-9 share of recorded accidents, 2024 (proportion)")
ax.set_ylabel("Country (ordered by D_GE4 share)")
ax.set_title("Country-specific ISCO7-9 share, 2024: D_GE4 (all 30 valid) and FAT (main sample, 18)",
             fontsize=9.3)
ax.grid(axis="x", color="#E0E0E0", linewidth=0.6)
ax.set_ylim(-0.7, len(d3) - 0.3)

# annotate extremes
ax.annotate("NL 0.5031", (0.503077, 0), textcoords="offset points", xytext=(6, 0),
            va="center", fontsize=6.6, color=BLUE)
ax.annotate("IS 0.7941", (0.794146, len(d3) - 1), textcoords="offset points", xytext=(6, 0),
            ha="left", va="center", fontsize=6.6, color=BLUE)
ax.annotate("AT 0.3789", (fat_map["AT"], int(d3.index[d3["geo"] == "AT"][0])),
            textcoords="offset points", xytext=(6, 0), va="center", fontsize=6.6, color=ORANGE)
ax.annotate("EL 0.9630", (fat_map["EL"], int(d3.index[d3["geo"] == "EL"][0])),
            textcoords="offset points", xytext=(-6, 0), ha="right", va="center",
            fontsize=6.6, color=ORANGE)
fr_i = int(d3.index[d3["geo"] == "FR"][0])
ax.annotate("FR: coverage 0.72,\nexcluded from main sample",
            (0.693108, fr_i), textcoords="offset points", xytext=(10, -2),
            va="center", fontsize=6.0, color="#555555")
ax.legend(handles=[
    Line2D([0], [0], marker="o", color="none", markerfacecolor=BLUE, markersize=5,
           label="D_GE4, all valid countries (n = 30)"),
    Line2D([0], [0], marker="D", color="none", markerfacecolor=ORANGE, markersize=5,
           label="FAT, main sample, ≥ 20 fatal accidents (n = 18)"),
    Line2D([0], [0], marker="o", color="none", markerfacecolor="white",
           markeredgecolor=BLUE, markersize=5,
           label="D_GE4, coverage < 0.95 (FR, shown for reference)"),
    Line2D([0], [0], color="#C8C8C8", linewidth=1.2,
           label="Country with both severities in the main sample"),
], loc="upper left", frameon=False, fontsize=6.5, handlelength=1.4)
save(fig, "Figure3", {
    "kind": "country_dot_plot",
    "data": "occupation_share_panel.csv 2024 valid_ge4 rows (30) and main_fat & fat_min20 rows (18)",
    "countries_ordered": d3["geo"].tolist(),
    "d_ge4_share": [round(float(x), 4) for x in d3["share79_ge4"]],
    "fat_share": {g: round(float(v), 4) for g, v in fat_map.items()},
    "n_d_ge4": 30, "n_fat": 18,
    "fr_coverage": round(float(y24_all.loc[y24_all["geo"] == "FR", "cov_ge4"].iloc[0]), 4),
    "extremes": {
        "d_ge4_low": ["NL", 0.503077], "d_ge4_high": ["IS", 0.794146],
        "fat_low": ["AT", 0.378947], "fat_high": ["EL", 0.962963],
    },
})

# ---------- Figure 4. Paired difference by year and category medians 2024 ----------
fig = plt.figure(figsize=(7.0, 7.9))
gs = fig.add_gridspec(2, 1, height_ratios=[1.0, 1.05], hspace=0.52)
ax1 = fig.add_subplot(gs[0, 0])
ax2 = fig.add_subplot(gs[1, 0])

yrs = list(range(2008, 2025))
diff_vals = [paired[str(y)]["diff_median"] for y in yrs]
pair_n = [paired[str(y)]["n"] for y in yrs]
for i, y in enumerate(yrs):
    if pair_n[i] > 0:
        ax1.bar(i, diff_vals[i], color=ORANGE, width=0.68, edgecolor="white", linewidth=0.4)
        ax1.text(i, diff_vals[i] + 0.0018, f"{diff_vals[i]:.4f}".lstrip("0"),
                 ha="center", va="bottom", fontsize=6.0, color="#333333")
        ax1.text(i, -0.0065, f"n={pair_n[i]}", ha="center", va="top", fontsize=5.8,
                 color="#666666")
    else:
        ax1.text(i, 0.004, "no\npairs", ha="center", va="bottom", fontsize=5.8, color="#888888")
ax1.axhline(0, color="#333333", linewidth=0.9)
ax1.set_xticks(range(len(yrs)))
ax1.set_xticklabels([str(y) for y in yrs], fontsize=6.5)
ax1.set_ylim(-0.025, 0.108)
ax1.set_yticks(np.arange(0.0, 0.101, 0.02))
ax1.set_ylabel("Median difference in share (FAT − D_GE4)")
ax1.set_xlabel("Year (n = paired country-years)")
ax1.set_title("A. Within-country-year FAT − D_GE4 difference in ISCO7-9 share, main sample", fontsize=9.4)
ax1.grid(axis="y", color="#E0E0E0", linewidth=0.6)

cats = ["ISCO1", "ISCO2", "ISCO3", "ISCO4", "ISCO5", "ISCO6", "ISCO7", "ISCO8", "ISCO9"]
names = {
    "ISCO1": "ISCO1 Legislators, senior officials & managers",
    "ISCO2": "ISCO2 Professionals",
    "ISCO3": "ISCO3 Technicians & associate professionals",
    "ISCO4": "ISCO4 Clerks",
    "ISCO5": "ISCO5 Service, shop & sales workers",
    "ISCO6": "ISCO6 Skilled agricultural & fishery workers",
    "ISCO7": "ISCO7 Craft & related trades workers",
    "ISCO8": "ISCO8 Plant & machine operators & assemblers",
    "ISCO9": "ISCO9 Elementary occupations",
}
order = sorted(cats, key=lambda c: cat["D_GE4"][c])  # ascending -> lowest at bottom
ypos = np.arange(len(order))
h = 0.36
v_ge4 = [cat["D_GE4"][c] for c in order]
v_fat = [cat["FAT"][c] for c in order]
ax2.barh(ypos - h / 2, v_ge4, height=h, color=BLUE, label="D_GE4 (n = 30)")
ax2.barh(ypos + h / 2, v_fat, height=h, color=ORANGE, label="FAT (n = 30)")
for i, (a, b) in enumerate(zip(v_ge4, v_fat)):
    ax2.text(a + 0.004, i - h / 2, f"{a:.4f}", va="center", ha="left", fontsize=6.2, color=BLUE)
    ax2.text(b + 0.004, i + h / 2, f"{b:.4f}", va="center", ha="left", fontsize=6.2, color=ORANGE)
ax2.set_yticks(ypos)
ax2.set_yticklabels([names[c] for c in order], fontsize=7.0)
ax2.set_xlim(0, 0.345)
ax2.set_xlabel("Median share of recorded accidents, 2024 (proportion)")
ax2.set_title("B. Median share by occupational category, 2024 (all 30 valid countries)", fontsize=9.4)
ax2.grid(axis="x", color="#E0E0E0", linewidth=0.6)
ax2.legend(frameon=False, fontsize=7.2, loc="lower right")

save(fig, "Figure4", {
    "kind": "paired_difference_and_category_medians",
    "data": "results_stage2.json (paired_fat_minus_ge4_by_year, y2024_category_medians_all_valid)",
    "paired_by_year": {str(y): paired[str(y)] for y in yrs},
    "category_medians_2024": {c: {"D_GE4": cat["D_GE4"][c], "FAT": cat["FAT"][c]} for c in cats},
})

# ---------- captions & sources ----------
caps = """# Figure captions (Manuscript_draft_v0.1.md)

- **Figure 1.** Flow diagram of sample construction: Eurostat ESAW hsw_mi05 country-years for 31 countries, 2008–2024 (527 potential country-years), 515 country-years with a D_GE4 total and 512 with a FAT total, 502 valid D_GE4 and 495 valid FAT country-years, coverage ≥0.95 selection, exclusion of 2011 and 2020, and the main samples in 2024 (29 countries for D_GE4; 18 countries for FAT with at least 20 fatal accidents).
- **Figure 2.** Annual median ISCO7-9 occupational group share with interquartile range and number of countries, 2008–2024, for D_GE4 and FAT in the main sample; 2011 and 2020 are shown separately.
- **Figure 3.** Country-specific ISCO7-9 share in 2024, for D_GE4 (all 30 valid countries) and FAT (main sample, 18 countries), ordered by the country-specific share.
- **Figure 4.** Within-country-year difference between FAT and D_GE4 ISCO7-9 shares, main sample, by year, and the nine occupational category median shares in 2024 for D_GE4 and FAT.
"""
(OUT / "figure_captions.md").write_text(caps, encoding="utf-8")
sources["captions_file"] = "figure_captions.md"
sources["asserts"] = {
    "panel_rows": int(len(panel)),
    "valid_ge4": int(len(valid_ge4)),
    "valid_fat": int(len(valid_fat)),
    "main_ge4": int(len(main_ge4)),
    "main_fat_min20": int(len(main_fat)),
    "ge4_median_2008": 0.7755,
    "ge4_median_2024": 0.7035,
    "fat_median_2008": 0.7780,
    "fat_median_2024": 0.7740,
    "paired_2024_median_diff": 0.0825,
    "paired_2024_n": 25,
    "y2024_category_medians": cat,
}
(OUT / "figure_sources.json").write_text(
    json.dumps(sources, ensure_ascii=False, indent=2), encoding="utf-8")

# ---------- console check ----------
print("Figure1 nodes:", sources["Figure1"]["nodes"])
print("Figure2 ge4:", sources["Figure2"]["ge4_median"][:3], "...", sources["Figure2"]["ge4_median"][-3:])
print("Figure3 extremes:", sources["Figure3"]["extremes"])
print("Figure4 paired 2008/2024:", paired["2008"], paired["2024"])
print("ALL ASSERTIONS PASSED")
