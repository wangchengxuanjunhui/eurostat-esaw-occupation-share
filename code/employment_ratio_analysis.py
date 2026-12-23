# -*- coding: utf-8 -*-
"""round-007 候选 2 · 阶段 2 增设：LFS 职业就业分母与事故/就业份额比分析（Gate B P0.1）。

离线只读：
- occupation_share_panel.csv（Eurostat ESAW hsw_mi05 事故份额面板，阶段 2）
- lfs_occupation_panel.csv（Eurostat LFS lfsa_egais 就业面板，P0.1 可行性核查）
无联网。输出 accident_employment_ratio_panel.csv、results_lfs_ratio.json、
就业分母与事故就业比_结果.md。
"""
import csv, json, random, statistics as st
from pathlib import Path

HERE = Path(__file__).resolve().parent
BREAK_YEARS = (2011, 2020)
MAIN_COV = 0.95
FAT_MIN_N = 20
SEED = 20261223
B = 2000


def q1q3(vals):
    sv = sorted(vals); n = len(sv)
    if n == 0:
        return None, None
    return round(sv[int(0.25 * (n - 1))], 4), round(sv[int(0.75 * (n - 1))], 4)


def med(vals):
    return round(st.median(vals), 4) if vals else None


def summ(vals):
    if not vals:
        return None
    q1, q3 = q1q3(vals)
    return {"n": len(vals), "median": med(vals), "q1": q1, "q3": q3, "min": round(min(vals), 4), "max": round(max(vals), 4)}


def fnum(x):
    if x in ("", None, "NA"):
        return None
    return float(x)


def pct(vals, p):
    sv = sorted(vals); n = len(sv)
    if n == 0:
        return None
    return sv[min(n - 1, max(0, int(p * (n - 1))))]


def cluster_boot(rows, stat_fn, cluster_fn, rng, B=B):
    """Country-cluster bootstrap: resample countries with replacement, keep all their rows."""
    clusters = {}
    for r in rows:
        clusters.setdefault(cluster_fn(r), []).append(r)
    keys = sorted(clusters)
    out = []
    for _ in range(B):
        sample = []
        for _k in range(len(keys)):
            sample.extend(clusters[rng.choice(keys)])
        v = stat_fn(sample)
        if v is not None:
            out.append(v)
    if not out:
        return None
    out.sort()
    lo = out[int(0.025 * (len(out) - 1))]
    hi = out[int(0.975 * (len(out) - 1))]
    return {"point": round(stat_fn(rows), 4), "ci_lo": round(lo, 4), "ci_hi": round(hi, 4), "B": len(out)}


def main():
    acc = {}
    with open(HERE / "occupation_share_panel.csv", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            acc[(r["geo"], int(r["year"]))] = r
    lfs = {}
    with open(HERE / "lfs_occupation_panel.csv", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            lfs[(r["geo"], int(r["year"]))] = r

    # ---------- merge ----------
    panel = []
    stats = {"esaw_cy": len(acc), "lfs_cy": len(lfs), "matched": 0}
    for (g, y), a in sorted(acc.items()):
        l = lfs.get((g, y))
        if l is None:
            continue
        stats["matched"] += 1
        nine_lfs = fnum(l["nine_sum"])
        total_lfs = fnum(l["total"])
        emp79 = (fnum(l["isco7"]) + fnum(l["isco8"]) + fnum(l["isco9"])) / nine_lfs if nine_lfs else None
        emp15 = sum(fnum(l["isco%d" % i]) for i in range(1, 6)) / nine_lfs if nine_lfs else None
        emp79_tot = (fnum(l["isco7"]) + fnum(l["isco8"]) + fnum(l["isco9"])) / total_lfs if total_lfs else None
        emp15_tot = sum(fnum(l["isco%d" % i]) for i in range(1, 6)) / total_lfs if total_lfs else None

        def fl(key):
            return 1 if a.get(key) == "1" else 0

        row = {
            "geo": g, "year": y, "flag_b": fl("flag_b"),
            "cov_ge4": fnum(a.get("cov_ge4")), "cov_fat": fnum(a.get("cov_fat")),
            "valid_ge4": fl("valid_ge4"), "valid_fat": fl("valid_fat"),
            "main_ge4": fl("main_ge4"), "main_ge4_strict": fl("main_ge4_strict"),
            "main_fat": fl("main_fat"), "fat_min20": fl("fat_min20"),
            "share79_ge4": fnum(a.get("share79_ge4")), "share79_fat": fnum(a.get("share79_fat")),
            "share15_ge4": fnum(a.get("share15_ge4")), "share15_fat": fnum(a.get("share15_fat")),
            "emp79": round(emp79, 6) if emp79 is not None else None,
            "emp15": round(emp15, 6) if emp15 is not None else None,
            "emp79_totden": round(emp79_tot, 6) if emp79_tot is not None else None,
            "emp15_totden": round(emp15_tot, 6) if emp15_tot is not None else None,
            "lfs_nine_total_ratio": round(nine_lfs / total_lfs, 6) if (nine_lfs and total_lfs) else None,
        }
        row["main_fat_min20"] = 1 if (row["main_fat"] and row["fat_min20"]) else 0
        for sev in ("ge4", "fat"):
            s79 = row["share79_" + sev]; s15 = row["share15_" + sev]
            row["ratio79_" + sev] = round(s79 / emp79, 4) if (s79 is not None and emp79) else None
            row["ratio15_" + sev] = round(s15 / emp15, 4) if (s15 is not None and emp15) else None
            row["ratio79_%s_totden" % sev] = round(s79 / emp79_tot, 4) if (s79 is not None and emp79_tot) else None
        panel.append(row)

    fields = ["geo", "year", "flag_b", "cov_ge4", "cov_fat", "valid_ge4", "valid_fat", "main_ge4", "main_ge4_strict",
              "main_fat", "fat_min20", "main_fat_min20", "share79_ge4", "share79_fat", "share15_ge4", "share15_fat",
              "emp79", "emp15", "emp79_totden", "emp15_totden", "lfs_nine_total_ratio",
              "ratio79_ge4", "ratio79_fat", "ratio15_ge4", "ratio15_fat", "ratio79_ge4_totden", "ratio79_fat_totden"]
    with open(HERE / "accident_employment_ratio_panel.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in panel:
            w.writerow({k: r.get(k) for k in fields})

    def rows_where(pred, key):
        return [r for r in panel if pred(r) and r.get(key) is not None]

    # ---------- samples ----------
    g24 = rows_where(lambda r: r["year"] == 2024 and r["main_ge4"] == 1, "ratio79_ge4")
    f24 = rows_where(lambda r: r["year"] == 2024 and r["main_fat_min20"] == 1, "ratio79_fat")
    g_all = rows_where(lambda r: r["main_ge4"] == 1, "ratio79_ge4")
    f_all = rows_where(lambda r: r["main_fat_min20"] == 1, "ratio79_fat")

    def block(rows, key):
        out = summ([r[key] for r in rows])
        if not out:
            return None
        out["countries"] = len(set(r["geo"] for r in rows))
        out["gt1"] = sum(1 for r in rows if r[key] > 1)
        out["gt1_share"] = round(out["gt1"] / out["n"], 4)
        out["min_country"] = min(rows, key=lambda r: r[key])["geo"]
        out["max_country"] = max(rows, key=lambda r: r[key])["geo"]
        # country-equal median of country medians
        cm = {}
        for r in rows:
            cm.setdefault(r["geo"], []).append(r[key])
        out["country_equal_median"] = med([st.median(v) for v in cm.values()])
        return out

    y2024_ge4 = block(g24, "ratio79_ge4")
    y2024_fat = block(f24, "ratio79_fat")
    pooled_ge4 = block(g_all, "ratio79_ge4")
    pooled_fat = block(f_all, "ratio79_fat")

    def cross(rows, acc_key, emp_key):
        d = {"n": len(rows)}
        if not rows:
            return d
        a = [r[acc_key] for r in rows if r.get(acc_key) is not None]
        e = [r[emp_key] for r in rows if r.get(emp_key) is not None]
        d["acc"] = summ(a); d["emp"] = summ(e)
        return d

    cross_2024_ge4 = cross(g24, "share79_ge4", "emp79")
    cross_2024_fat = cross(f24, "share79_fat", "emp79")
    cross_pooled_ge4 = cross(g_all, "share79_ge4", "emp79")
    cross_pooled_fat = cross(f_all, "share79_fat", "emp79")

    # ISCO1-5 complementary ratio
    def comp(rows, sev):
        out = {}
        rr = [r for r in rows if r.get("ratio15_" + sev) is not None]
        out["ratio15"] = block(rr, "ratio15_" + sev)
        out["acc15"] = summ([r["share15_" + sev] for r in rr if r.get("share15_" + sev) is not None])
        out["emp15"] = summ([r["emp15"] for r in rr if r.get("emp15") is not None])
        out["ratio15_lt1"] = sum(1 for r in rr if r["ratio15_" + sev] < 1)
        return out

    isco15 = {"y2024_main_ge4": comp(g24, "ge4"), "y2024_main_fat_min20": comp(f24, "fat"),
              "pooled_main_ge4": comp(g_all, "ge4"), "pooled_main_fat_min20": comp(f_all, "fat")}

    # ---------- annual trend ----------
    by_year = []
    for y in range(2008, 2025):
        rg = rows_where(lambda r, y=y: r["year"] == y and r["main_ge4"] == 1, "ratio79_ge4")
        rf = rows_where(lambda r, y=y: r["year"] == y and r["main_fat_min20"] == 1, "ratio79_fat")
        by_year.append({"year": y,
                        "ge4_n": len(rg), "ge4_med": med([r["ratio79_ge4"] for r in rg]),
                        "ge4_q1": q1q3([r["ratio79_ge4"] for r in rg])[0] if rg else None,
                        "ge4_q3": q1q3([r["ratio79_ge4"] for r in rg])[1] if rg else None,
                        "ge4_acc_med": med([r["share79_ge4"] for r in rg]) if rg else None,
                        "ge4_emp_med": med([r["emp79"] for r in rg]) if rg else None,
                        "fat_n": len(rf), "fat_med": med([r["ratio79_fat"] for r in rf]),
                        "fat_q1": q1q3([r["ratio79_fat"] for r in rf])[0] if rf else None,
                        "fat_q3": q1q3([r["ratio79_fat"] for r in rf])[1] if rf else None,
                        "fat_acc_med": med([r["share79_fat"] for r in rf]) if rf else None,
                        "fat_emp_med": med([r["emp79"] for r in rf]) if rf else None})

    def cov95_block(y, sev):
        suf = sev
        def ok(r):
            if r["year"] != y or r.get("cov_" + suf) is None:
                return False
            if r.get("valid_" + suf) != 1 or r["cov_" + suf] < MAIN_COV:
                return False
            if sev == "fat" and r["fat_min20"] != 1:
                return False
            return True
        rr = rows_where(ok, "ratio79_" + sev)
        return {"n": len(rr), "med": med([r["ratio79_" + sev] for r in rr]),
                "q1": q1q3([r["ratio79_" + sev] for r in rr])[0] if rr else None,
                "q3": q1q3([r["ratio79_" + sev] for r in rr])[1] if rr else None}

    break_years = {"2011": {"ge4": cov95_block(2011, "ge4"), "fat": cov95_block(2011, "fat")},
                   "2020": {"ge4": cov95_block(2020, "ge4"), "fat": cov95_block(2020, "fat")}}

    # ---------- paired ----------
    g24map = {r["geo"]: r for r in g24}
    f24map = {r["geo"]: r for r in f24}
    both24 = sorted(set(g24map) & set(f24map))
    diffs24 = [f24map[g]["ratio79_fat"] - g24map[g]["ratio79_ge4"] for g in both24]
    paired_2024 = {"n": len(both24), "diff_median": med(diffs24), "diff_q1": q1q3(diffs24)[0] if diffs24 else None,
                   "diff_q3": q1q3(diffs24)[1] if diffs24 else None,
                   "fat_higher": sum(1 for d in diffs24 if d > 0), "countries": both24}

    def paired_08024(rows_all, key, acc_key, emp_key):
        m08 = {r["geo"]: r[key] for r in rows_all if r["year"] == 2008}
        m24 = {r["geo"]: r[key] for r in rows_all if r["year"] == 2024}
        common = sorted(set(m08) & set(m24))
        ch = [m24[g] - m08[g] for g in common]
        def paired_aux(k):
            a08 = {r["geo"]: r[k] for r in rows_all if r["year"] == 2008 and r["geo"] in common and r.get(k) is not None}
            a24 = {r["geo"]: r[k] for r in rows_all if r["year"] == 2024 and r["geo"] in common and r.get(k) is not None}
            cc = sorted(set(a08) & set(a24))
            return {"n": len(cc), "med_2008": med([a08[g] for g in cc]), "med_2024": med([a24[g] for g in cc]),
                    "change_median": med([a24[g] - a08[g] for g in cc]) if cc else None}
        return {"n": len(common), "countries": common,
                "med_2008": med([m08[g] for g in common]), "med_2024": med([m24[g] for g in common]),
                "change_median": med(ch),
                "change_q1": q1q3(ch)[0] if ch else None, "change_q3": q1q3(ch)[1] if ch else None,
                "up": sum(1 for c in ch if c > 0), "down": sum(1 for c in ch if c < 0),
                "acc": paired_aux(acc_key), "emp": paired_aux(emp_key),
                "pairs": {g: {"2008": m08[g], "2024": m24[g], "change": round(m24[g] - m08[g], 4)} for g in common}}

    paired_08024_ge4 = paired_08024(g_all, "ratio79_ge4", "share79_ge4", "emp79")
    paired_08024_fat = paired_08024(f_all, "ratio79_fat", "share79_fat", "emp79")

    # all-year same-country-year FAT minus D_GE4 ratio (countries in both main flags same year)
    gm = {(r["geo"], r["year"]): r for r in g_all}
    fm = {(r["geo"], r["year"]): r for r in f_all}
    keys_both = sorted(set(gm) & set(fm))
    diffs_cy = [fm[k]["ratio79_fat"] - gm[k]["ratio79_ge4"] for k in keys_both]
    paired_cy = {"n": len(keys_both), "diff_median": med(diffs_cy),
                 "diff_q1": q1q3(diffs_cy)[0] if diffs_cy else None, "diff_q3": q1q3(diffs_cy)[1] if diffs_cy else None,
                 "fat_higher": sum(1 for d in diffs_cy if d > 0)}

    # ---------- bootstrap ----------
    rng = random.Random(SEED)
    boots = {}
    boots["y2024_main_ge4_ratio"] = cluster_boot(g24, lambda rs: st.median([r["ratio79_ge4"] for r in rs]), lambda r: r["geo"], rng)
    boots["y2024_main_fat_min20_ratio"] = cluster_boot(f24, lambda rs: st.median([r["ratio79_fat"] for r in rs]), lambda r: r["geo"], rng)
    boots["pooled_main_ge4_ratio"] = cluster_boot(g_all, lambda rs: st.median([r["ratio79_ge4"] for r in rs]), lambda r: r["geo"], rng)
    boots["pooled_main_fat_min20_ratio"] = cluster_boot(f_all, lambda rs: st.median([r["ratio79_fat"] for r in rs]), lambda r: r["geo"], rng)
    # paired 2008->2024 change (cluster = country; stat = median change over resampled countries)
    def paired_boot(pairs):
        keys = sorted(pairs)
        vals = pairs
        out = []
        for _ in range(B):
            samp = [vals[rng.choice(keys)] for _k in range(len(keys))]
            out.append(st.median(samp))
        out.sort()
        return {"point": round(st.median([vals[k] for k in keys]), 4),
                "ci_lo": round(out[int(0.025 * (len(out) - 1))], 4),
                "ci_hi": round(out[int(0.975 * (len(out) - 1))], 4), "B": len(out), "n_countries": len(keys)}
    boots["paired_2008_2024_change_ge4"] = paired_boot({g: v["change"] for g, v in paired_08024_ge4["pairs"].items()})
    boots["paired_2008_2024_change_fat"] = paired_boot({g: v["change"] for g, v in paired_08024_fat["pairs"].items()})

    # ---------- sensitivity ----------
    sens = {}
    # (a) employment denominator TOTAL
    def pooled_ratio_totden(rows, sev):
        v = [r["ratio79_%s_totden" % sev] for r in rows if r.get("ratio79_%s_totden" % sev) is not None]
        return {"n": len(v), "median": med(v), "min": round(min(v), 4), "max": round(max(v), 4)}
    sens["denominator_total"] = {
        "pooled_main_ge4": pooled_ratio_totden(g_all, "ge4"),
        "pooled_main_fat_min20": pooled_ratio_totden(f_all, "fat"),
        "y2024_main_ge4": pooled_ratio_totden(g24, "ge4"),
        "y2024_main_fat_min20": pooled_ratio_totden(f24, "fat"),
    }
    # max abs diff between denominators within matched rows
    md = []
    for r in panel:
        if r["ratio79_ge4"] is not None and r["ratio79_ge4_totden"] is not None:
            md.append(abs(r["ratio79_ge4"] - r["ratio79_ge4_totden"]))
        if r["ratio79_fat"] is not None and r["ratio79_fat_totden"] is not None:
            md.append(abs(r["ratio79_fat"] - r["ratio79_fat_totden"]))
    sens["denominator_total"]["max_abs_diff"] = round(max(md), 4) if md else None

    # (b) exclude b-flag country-years
    def sub(rows, key, pred):
        rr = [r for r in rows if pred(r) and r.get(key) is not None]
        return {"n": len(rr), "median": med([r[key] for r in rr]), "min": round(min([r[key] for r in rr]), 4) if rr else None,
                "max": round(max([r[key] for r in rr]), 4) if rr else None}
    sens["exclude_b"] = {
        "main_ge4_nob": sub(g_all, "ratio79_ge4", lambda r: r["flag_b"] == 0),
        "main_fat_min20_nob": sub(f_all, "ratio79_fat", lambda r: r["flag_b"] == 0),
    }

    # (c) include break years with coverage>=0.95
    ge4_incl = rows_where(lambda r: r["valid_ge4"] == 1 and r["cov_ge4"] is not None and r["cov_ge4"] >= MAIN_COV, "ratio79_ge4")
    fat_incl = rows_where(lambda r: r["valid_fat"] == 1 and r["cov_fat"] is not None and r["cov_fat"] >= MAIN_COV and r["fat_min20"] == 1, "ratio79_fat")
    sens["include_break"] = {
        "ge4_cov95_incl_break": {"n": len(ge4_incl), "median": med([r["ratio79_ge4"] for r in ge4_incl])},
        "fat_min20_cov95_incl_break": {"n": len(fat_incl), "median": med([r["ratio79_fat"] for r in fat_incl])},
    }

    # (d) coverage threshold sensitivity on 2024
    ct = {}
    for thr in (0.90, 0.95, 0.98):
        rg = [r for r in panel if r["year"] == 2024 and r["valid_ge4"] == 1 and r["cov_ge4"] is not None and r["cov_ge4"] >= thr and r["ratio79_ge4"] is not None and r["year"] not in BREAK_YEARS]
        rf = [r for r in panel if r["year"] == 2024 and r["valid_fat"] == 1 and r["cov_fat"] is not None and r["cov_fat"] >= thr and r["fat_min20"] == 1 and r["ratio79_fat"] is not None and r["year"] not in BREAK_YEARS]
        ct[str(thr)] = {"ge4_n": len(rg), "ge4_med": med([r["ratio79_ge4"] for r in rg]),
                        "fat_n": len(rf), "fat_med": med([r["ratio79_fat"] for r in rf])}
    sens["coverage_threshold_2024"] = ct

    # ---------- assertions vs feasibility check numbers ----------
    chk = json.loads((HERE / "lfs_employment_check.json").read_text(encoding="utf-8"))
    av = json.loads((HERE / "lfs_occupation_availability.json").read_text(encoding="utf-8"))
    A = {}
    A["esaw_total_cy_515"] = stats["esaw_cy"] == 515
    A["matched_all_esaw_515"] = stats["matched"] == 515 == av["overlap"]["matched_all_esaw"]
    A["matched_main_ge4_374"] = av["overlap"]["main_ge4"]["n"] == 374 and len(g_all) == 374
    A["matched_main_fat_356"] = av["overlap"]["main_fat"]["n"] == 356
    A["matched_valid_ge4_502"] = av["overlap"]["valid_ge4"]["n"] == 502
    A["matched_valid_fat_495"] = av["overlap"]["valid_fat"]["n"] == 495
    A["y2024_ge4_n29"] = y2024_ge4["n"] == 29 == chk["main_ge4_2024"]["n"]
    A["y2024_ge4_ratio_med_2.45"] = abs(y2024_ge4["median"] - chk["main_ge4_2024"]["ratio_med"]) <= 0.01
    A["y2024_ge4_min_max"] = abs(y2024_ge4["min"] - chk["main_ge4_2024"]["ratio_min"]) <= 0.01 and abs(y2024_ge4["max"] - chk["main_ge4_2024"]["ratio_max"]) <= 0.01
    A["y2024_fat_min20_n18"] = y2024_fat["n"] == 18
    A["y2024_fat_min20_ratio_med_2.74"] = abs(y2024_fat["median"] - 2.74) <= 0.02
    A["y2024_fat_min20_min_max_1.56_4.42"] = abs(y2024_fat["min"] - 1.56) <= 0.02 and abs(y2024_fat["max"] - 4.42) <= 0.02
    A["pooled_ge4_n374_med2.36"] = pooled_ge4["n"] == 374 and abs(pooled_ge4["median"] - chk["main_ge4_allyears"]["ratio_med"]) <= 0.01
    A["pooled_ge4_min_max_1.75_5.73"] = abs(pooled_ge4["min"] - chk["main_ge4_allyears"]["min"]) <= 0.01 and abs(pooled_ge4["max"] - chk["main_ge4_allyears"]["max"]) <= 0.01
    A["pooled_fat_min20_n290_med2.41"] = pooled_fat["n"] == 290 and abs(pooled_fat["median"] - 2.41) <= 0.02
    A["pooled_fat_min20_min_max_1.08_4.42"] = abs(pooled_fat["min"] - 1.08) <= 0.02 and abs(pooled_fat["max"] - 4.42) <= 0.02
    ratios_nt = [r["lfs_nine_total_ratio"] for r in panel if r["lfs_nine_total_ratio"] is not None]
    A["lfs_nine_total_median_0.9928"] = abs(med(ratios_nt) - chk["lfs_frac_total"]["median"]) <= 0.0005
    A["all_pass"] = all(A.values())

    out = {
        "generated": "2026-12-23",
        "source": "Eurostat hsw_mi05 (NR, A_C-N) + lfsa_egais (THS_PER, sex T, age Y15-74, wstatus EMP)",
        "definitions": {
            "ratio79": "ISCO7-9 accident share (D_GE4 or FAT, nine-class denominator) divided by ISCO7-9 LFS employment share (nine-class denominator)",
            "ratio15": "ISCO1-5 accident share divided by ISCO1-5 LFS employment share",
            "caution": "LFS就业为全国自报就业者(15-74岁,行业不限)，ESAW仅NACE A、C至N，比值仅作职业构成基准对照，不是人均风险率",
        },
        "merge_stats": stats,
        "lfs_nine_total_ratio": summ(ratios_nt),
        "assertions": A,
        "results": {
            "y2024_main_ge4": y2024_ge4, "y2024_main_fat_min20": y2024_fat,
            "pooled_main_ge4": pooled_ge4, "pooled_main_fat_min20": pooled_fat,
            "cross_2024_main_ge4": cross_2024_ge4, "cross_2024_main_fat_min20": cross_2024_fat,
            "cross_pooled_main_ge4": cross_pooled_ge4, "cross_pooled_main_fat_min20": cross_pooled_fat,
            "isco15": isco15,
            "by_year": by_year,
            "break_years_single": break_years,
            "paired_2024_fat_minus_ge4": paired_2024,
            "paired_2008_2024_ge4": {k: v for k, v in paired_08024_ge4.items() if k != "pairs"},
            "paired_2008_2024_fat": {k: v for k, v in paired_08024_fat.items() if k != "pairs"},
            "paired_country_year_fat_minus_ge4": paired_cy,
            "bootstrap": boots,
            "sensitivity": sens,
        },
    }
    (HERE / "results_lfs_ratio.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=1))
    if not A["all_pass"]:
        print("ASSERTIONS FAILED:", [k for k, v in A.items() if not v])
        raise SystemExit(2)


if __name__ == "__main__":
    main()
