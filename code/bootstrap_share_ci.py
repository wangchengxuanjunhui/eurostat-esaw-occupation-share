# -*- coding: utf-8 -*-
"""Country-cluster bootstrap 95% CIs for ISCO7-9 share medians and paired changes (v0.2, Gate B P1.1).
Read-only, seed=20261223, B=2000. Outputs share_bootstrap_ci.json and Table_S1_country_year_full.csv.
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd

BASE = Path(__file__).resolve().parent
OUT3 = BASE.parent / "阶段3-Eurostat职业大类"
rng = np.random.default_rng(20261223)
B = 2000

ratio = pd.read_csv(BASE / "accident_employment_ratio_panel.csv")
occ = pd.read_csv(BASE / "occupation_share_panel.csv")

# sanity on main flags
assert int(ratio["main_ge4"].sum()) == 374, ratio["main_ge4"].sum()
assert int(ratio["main_fat_min20"].sum()) == 290, ratio["main_fat_min20"].sum()


def cluster_boot_median(df, value_col, cluster_col="geo", B=B):
    clusters = sorted(df[cluster_col].unique())
    groups = {c: df.loc[df[cluster_col] == c, value_col].to_numpy() for c in clusters}
    point = float(np.median(df[value_col].to_numpy()))
    meds = np.empty(B)
    k = len(clusters)
    for b in range(B):
        idx = rng.integers(0, k, size=k)
        arr = np.concatenate([groups[clusters[i]] for i in idx])
        meds[b] = np.median(arr)
    lo, hi = np.percentile(meds, [2.5, 97.5])
    return {"point": round(point, 4), "ci_lo": round(float(lo), 4), "ci_hi": round(float(hi), 4),
            "n_rows": int(len(df)), "n_countries": int(k), "B": B}


def cluster_boot_median_values(values_by_country, B=B):
    keys = sorted(values_by_country)
    arr = np.array([values_by_country[k] for k in keys], dtype=float)
    point = float(np.median(arr))
    k = len(keys)
    meds = np.empty(B)
    for b in range(B):
        idx = rng.integers(0, k, size=k)
        meds[b] = np.median(arr[idx])
    lo, hi = np.percentile(meds, [2.5, 97.5])
    return {"point": round(point, 4), "ci_lo": round(float(lo), 4), "ci_hi": round(float(hi), 4),
            "n_countries": int(k), "B": B}


out = {"generated": "2026-12-23", "method": "country-cluster bootstrap percentile 95% CI, B=2000, seed=20261223"}
out["y2024_main_ge4_share79"] = cluster_boot_median(
    ratio.loc[(ratio["year"] == 2024) & (ratio["main_ge4"] == 1)], "share79_ge4")
out["y2024_main_fat_min20_share79"] = cluster_boot_median(
    ratio.loc[(ratio["year"] == 2024) & (ratio["main_fat_min20"] == 1)], "share79_fat")
out["pooled_main_ge4_share79"] = cluster_boot_median(ratio.loc[ratio["main_ge4"] == 1], "share79_ge4")
out["pooled_main_fat_min20_share79"] = cluster_boot_median(ratio.loc[ratio["main_fat_min20"] == 1], "share79_fat")

# 2024 paired difference FAT(>=20) - D_GE4 share79 (same country, consistent min-count rule)
p24 = ratio.loc[(ratio["year"] == 2024) & (ratio["main_ge4"] == 1) & (ratio["main_fat_min20"] == 1)].copy()
p24["diff79"] = p24["share79_fat"] - p24["share79_ge4"]
out["paired_2024_fat_minus_ge4_share79"] = cluster_boot_median(p24, "diff79")
assert len(p24) == 18, len(p24)

# yearly paired differences under the consistent FAT >=20 rule
by_year_pairs = {}
for y in range(2008, 2025):
    g = ratio.loc[(ratio["year"] == y) & (ratio["main_ge4"] == 1) & (ratio["main_fat_min20"] == 1)].copy()
    if len(g) == 0:
        continue
    dd = (g["share79_fat"] - g["share79_ge4"]).to_numpy()
    by_year_pairs[str(y)] = {"n": int(len(g)), "diff_median": round(float(np.median(dd)), 4),
                             "fat_higher": int((dd > 0).sum()), "fat_lower": int((dd < 0).sum())}
allp = ratio.loc[(ratio["main_ge4"] == 1) & (ratio["main_fat_min20"] == 1)].copy()
ddall = (allp["share79_fat"] - allp["share79_ge4"]).to_numpy()
out["paired_by_year_share79_min20"] = by_year_pairs
out["paired_all_years_share79_min20"] = {"n": int(len(allp)), "diff_median": round(float(np.median(ddall)), 4),
                                         "fat_higher": int((ddall > 0).sum()), "fat_lower": int((ddall < 0).sum())}

# 2008 -> 2024 paired country changes in share79, D_GE4
g = ratio.loc[ratio["main_ge4"] == 1]
piv = g.pivot_table(index="geo", columns="year", values="share79_ge4", aggfunc="first")
d = (piv[2024] - piv[2008]).dropna()
out["paired_2008_2024_ge4_share79_change"] = cluster_boot_median_values(d.to_dict())
assert len(d) == 19, len(d)
gf = ratio.loc[ratio["main_fat_min20"] == 1]
pivf = gf.pivot_table(index="geo", columns="year", values="share79_fat", aggfunc="first")
df_ = (pivf[2024] - pivf[2008]).dropna()
out["paired_2008_2024_fat_share79_change"] = cluster_boot_median_values(df_.to_dict())
assert len(df_) == 12, len(df_)

# 2024 main-sample median ratio CIs are in results_lfs_ratio.json; add a note cross-reference
out["ratio_ci_source"] = "results_lfs_ratio.json: results.bootstrap (country-cluster bootstrap B=2000 seed=20261223)"
(OUT3 / "share_bootstrap_ci.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")

# ---- Table S1: country-year full table ----
cols = ["geo", "year", "flag_b", "nine_ge4", "total_ge4", "unk_ge4", "cov_ge4", "unk_share_ge4",
        "share79_ge4", "valid_ge4", "main_ge4", "nine_fat", "total_fat", "unk_fat", "cov_fat",
        "unk_share_fat", "share79_fat", "valid_fat", "fat_min20"]
s1 = occ[cols].copy()
s1 = s1.merge(ratio[["geo", "year", "emp79", "ratio79_ge4", "ratio79_fat", "main_fat_min20", "main_ge4_strict"]],
              on=["geo", "year"], how="left", validate="one_to_one")
# explicit inclusion flags and labels
s1["included_2024_ge4"] = ((s1["year"] == 2024) & (s1["main_ge4"] == 1)).astype(int)
s1["included_2024_fat_min20"] = ((s1["year"] == 2024) & (s1["main_fat_min20"] == 1)).astype(int)
s1 = s1.sort_values(["geo", "year"]).reset_index(drop=True)
# rounding for readability (raw precision kept by 4-6 decimals)
for c in ["cov_ge4", "unk_share_ge4", "share79_ge4", "cov_fat", "unk_share_fat", "share79_fat",
          "emp79", "ratio79_ge4", "ratio79_fat"]:
    s1[c] = s1[c].astype(float).round(4)
s1.to_csv(OUT3 / "Table_S1_country_year_full.csv", index=False, encoding="utf-8-sig")

# summary for manuscript
out["table_s1_rows"] = int(len(s1))
out["table_s1_cols"] = int(s1.shape[1])
out["assert_main_ge4_2024_n"] = int(s1["included_2024_ge4"].sum())
out["assert_main_fat_min20_2024_n"] = int(s1["included_2024_fat_min20"].sum())
(OUT3 / "share_bootstrap_ci.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1))
print("Table S1:", s1.shape)
