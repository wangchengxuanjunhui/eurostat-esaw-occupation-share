# -*- coding: utf-8 -*-
"""round-007 候选 2 · 阶段 2 数据准备与主分析：Eurostat ESAW 按 ISCO 职业大类的事故份额 hsw_mi05。

离线构建：读阶段 1 缓存 `../阶段1-Eurostat职业大类/_cache/hsw_mi05_NR_all.json` 与
`hsw_mi05_PC_2024.json`。无联网。
输出：occupation_share_panel.csv、results_stage2.json。
"""
import csv, json, collections, statistics as st
from pathlib import Path

HERE = Path(__file__).resolve().parent
S1 = HERE.parent / "阶段1-Eurostat职业大类"
CACHE1 = S1 / "_cache"
ISCO9 = ["ISCO1", "ISCO2", "ISCO3", "ISCO4", "ISCO5", "ISCO6", "ISCO7", "ISCO8", "ISCO9"]
SEV = ["TOTAL", "D_GE4", "FAT"]
BREAK_YEARS = (2011, 2020)
MAIN_COV = 0.95
FAT_MIN_N = 20


def unpack(d):
    ids = d["id"]; sizes = d["size"]
    strides = {}
    s = 1
    for dim in reversed(ids):
        strides[dim] = s
        s *= sizes[ids.index(dim)]
    rev = {}
    for dim in ids:
        cat = d["dimension"][dim]["category"]
        idx = cat.get("index", {})
        if isinstance(idx, list):
            idx = {k: i for i, k in enumerate(idx)}
        rev[dim] = {i: n for n, i in idx.items()}
    rows = []
    for k, v in d.get("value", {}).items():
        pos = int(k)
        rec = {dim: rev[dim][pos // strides[dim] % sizes[ids.index(dim)]] for dim in ids}
        rows.append((pos, rec, v))
    return rows


def is_country(g):
    return len(g) == 2 and g.isalpha() and g.isupper()


def q1q3(vals):
    sv = sorted(vals); n = len(sv)
    if n == 0:
        return None, None
    return round(sv[int(0.25 * (n - 1))], 4), round(sv[int(0.75 * (n - 1))], 4)


def med(vals):
    return round(st.median(vals), 4) if vals else None


def spearman(x, y):
    def rank(v):
        sv = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v)
        i = 0
        while i < len(sv):
            j = i
            while j + 1 < len(sv) and v[sv[j + 1]] == v[sv[i]]:
                j += 1
            avg = (i + j) / 2.0 + 1
            for k in range(i, j + 1):
                r[sv[k]] = avg
            i = j + 1
        return r
    rx, ry = rank(x), rank(y)
    n = len(x)
    if n < 3:
        return None
    mx, my = sum(rx) / n, sum(ry) / n
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = (sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry)) ** 0.5
    return round(num / den, 4) if den else None


def load():
    d = json.loads((CACHE1 / "hsw_mi05_NR_all.json").read_text(encoding="utf-8"))
    rows = unpack(d)
    status = d.get("status") or {}
    pos2rec = {p: rec for p, rec, _ in rows}
    data = collections.defaultdict(dict)   # (geo, time, severity) -> isco -> value
    for _p, rec, v in rows:
        if not is_country(rec["geo"]):
            continue
        data[(rec["geo"], rec["time"], rec["severity"])][rec["isco88"]] = float(v)
    flags_cy = collections.defaultdict(set)
    flag_cells = collections.Counter()
    for k, fl in status.items():
        rec = pos2rec[int(k)]
        if is_country(rec["geo"]):
            flags_cy[(rec["geo"], rec["time"])].add(fl)
            flag_cells[(rec["time"], fl)] += 1
    pc = {}
    dp = json.loads((CACHE1 / "hsw_mi05_PC_2024.json").read_text(encoding="utf-8"))
    for _p, rec, v in unpack(dp):
        if is_country(rec["geo"]) and rec["severity"] == "D_GE4":
            pc.setdefault(rec["geo"], {})[rec["isco88"]] = float(v)
    return d, data, flags_cy, flag_cells, pc


def build_panel(data, flags_cy):
    out = []
    keys = sorted({(g, t) for (g, t, s) in data if s in ("D_GE4", "FAT", "TOTAL")})
    for g, t in keys:
        y = int(t)
        row = {"geo": g, "year": y}
        fset = flags_cy.get((g, t), set())
        row["flag_b"] = 1 if "b" in fset else 0
        row["flag_b_full"] = 1 if (row["flag_b"] and y in BREAK_YEARS) else 0
        row["flag_b_partial"] = 1 if (row["flag_b"] and y not in BREAK_YEARS) else 0
        for sev, suf in (("D_GE4", "ge4"), ("FAT", "fat")):
            dd = data.get((g, t, sev), {})
            nine = sum((dd.get(k) or 0.0) for k in ISCO9)
            total = dd.get("TOTAL")
            unk = dd.get("UNK")
            row["nine_" + suf] = round(nine, 4) if nine > 0 else 0.0
            row["total_" + suf] = total
            row["unk_" + suf] = unk
            row["cov_" + suf] = round(nine / total, 6) if (total and total > 0) else None
            row["unk_share_" + suf] = round((unk or 0.0) / total, 6) if (total and total > 0) else None
            row["share79_" + suf] = round((dd.get("ISCO7-9", 0.0) or 0.0) / nine, 6) if nine > 0 else None
            row["share15_" + suf] = round((dd.get("ISCO1-5", 0.0) or 0.0) / nine, 6) if nine > 0 else None
            for k in ISCO9:
                row["share_%s_%s" % (k, suf)] = round((dd.get(k, 0.0) or 0.0) / nine, 6) if nine > 0 else None
            row["valid_" + suf] = 1 if nine > 0 else 0
            cov = row["cov_" + suf]
            row["main_" + suf] = 1 if (nine > 0 and cov is not None and cov >= MAIN_COV
                                       and y not in BREAK_YEARS) else 0
            row["main_%s_strict" % suf] = 1 if (row["main_" + suf] and row["flag_b"] == 0) else 0
        row["fat_min20"] = 1 if (row["nine_fat"] or 0.0) >= 20 else 0
        row["fat_min50"] = 1 if (row["nine_fat"] or 0.0) >= 50 else 0
        row["main_ge4_nob"] = row["main_ge4_strict"]
        out.append(row)
    return out


def summarize(rows, key):
    v = [r[key] for r in rows if r.get(key) is not None]
    if not v:
        return None
    q1, q3 = q1q3(v)
    return {"n": len(v), "median": med(v), "q1": q1, "q3": q3}


def sel_panel(panel, sev, year=None, couv=MAIN_COV, ex_break=True, exclude_b=False,
              min_n=None, share_key=None):
    suf = "ge4" if sev == "D_GE4" else "fat"
    key = share_key or ("share79_" + suf)
    out = []
    for r in panel:
        if r["valid_" + suf] != 1:
            continue
        if r["cov_" + suf] is None or r["cov_" + suf] < couv:
            continue
        if ex_break and r["year"] in BREAK_YEARS:
            continue
        if exclude_b and r["flag_b"]:
            continue
        if min_n is not None and (r["nine_" + suf] or 0.0) < min_n:
            continue
        if year is not None and r["year"] != int(year):
            continue
        out.append(r)
    return out


def main():
    d, data, flags_cy, flag_cells, pc = load()
    panel = build_panel(data, flags_cy)
    valid_ge4 = [r for r in panel if r["valid_ge4"]]
    valid_fat = [r for r in panel if r["valid_fat"]]

    cols = list(panel[0].keys())
    with (HERE / "occupation_share_panel.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(panel)

    res = {
        "generated": "2026-12-23",
        "dataset": "Eurostat hsw_mi05 (NR, nace_r2=A_C-N, isco88 14 categories, severity TOTAL/D_GE4/FAT)",
        "panel_rows": len(panel),
        "valid_ge4_rows": len(valid_ge4),
        "valid_fat_rows": len(valid_fat),
        "countries": len({r["geo"] for r in panel}),
        "years": sorted({r["year"] for r in panel}),
        "assertions": {}, "results": {},
    }
    A = res["assertions"]

    # ---------- 断言：对齐阶段 1 ----------
    A["countries_31"] = len(res["countries"] and {r["geo"] for r in panel}) == 31
    A["years_2008_2024"] = res["years"] == list(range(2008, 2025))
    # 515 个国年有 TOTAL（D_GE4），512 个国年有 FAT
    all_cy = {(r["geo"], r["year"]) for r in panel}
    ge4_total_present = sum(1 for r in panel if r["total_ge4"] is not None and r["total_ge4"] > 0)
    fat_total_present = sum(1 for r in panel if r["total_fat"] is not None and r["total_fat"] > 0)
    A["total_cy_515"] = ge4_total_present == 515
    A["fat_total_cy_512"] = fat_total_present == 512

    cov_ge4 = [r["cov_ge4"] for r in panel if r["total_ge4"] is not None and r["total_ge4"] > 0]
    cov_fat = [r["cov_fat"] for r in panel if r["total_fat"] is not None and r["total_fat"] > 0]
    A["cov_ge4_med_0.9977"] = med(cov_ge4) == 0.9977
    A["cov_ge4_q1_0.9788"] = q1q3(cov_ge4)[0] == 0.9788
    A["cov_ge4_ge95_0.8252"] = round(sum(1 for x in cov_ge4 if x >= 0.95) / len(cov_ge4), 4) == 0.8252
    A["cov_fat_med_1.0"] = med(cov_fat) == 1.0
    A["cov_fat_ge95_0.7891"] = round(sum(1 for x in cov_fat if x >= 0.95) / len(cov_fat), 4) == 0.7891

    # 2024 全有效（阶段 1 口径，不设覆盖门槛）
    y24g_all = [r for r in valid_ge4 if r["year"] == 2024]
    y24f_all = [r for r in valid_fat if r["year"] == 2024]
    s24g = summarize(y24g_all, "share79_ge4")
    s24f = summarize(y24f_all, "share79_fat")
    A["y2024_ge4_n30_med0.7033"] = (s24g["n"] == 30 and s24g["median"] == 0.7033
                                    and s24g["q1"] == 0.6646 and s24g["q3"] == 0.7364)
    A["y2024_fat_n30_med0.7836"] = (s24f["n"] == 30 and s24f["median"] == 0.7836
                                    and s24f["q1"] == 0.7105 and s24f["q3"] == 0.807)
    g_bottom = [r["geo"] for r in sorted(y24g_all, key=lambda r: r["share79_ge4"])[:3]]
    g_top = [r["geo"] for r in sorted(y24g_all, key=lambda r: r["share79_ge4"])[-3:]]
    f_bottom = [r["geo"] for r in sorted(y24f_all, key=lambda r: r["share79_fat"])[:3]]
    f_top = [r["geo"] for r in sorted(y24f_all, key=lambda r: r["share79_fat"])[-3:]]
    A["y2024_ge4_ends"] = (g_bottom == ["NL", "IE", "HR"] and g_top == ["HU", "LU", "IS"])
    A["y2024_fat_ends"] = (f_bottom == ["AT", "NO", "FI"] and f_top == ["SI", "EL", "MT"])
    A["y2024_ge4_share15_0.2670"] = summarize(y24g_all, "share15_ge4")["median"] == 0.267
    A["y2024_fat_share15_0.1589"] = summarize(y24f_all, "share15_fat")["median"] == 0.1589

    # 2024 配对 FAT 与 D_GE4
    g24 = {r["geo"]: r["share79_ge4"] for r in y24g_all}
    f24 = {r["geo"]: r["share79_fat"] for r in y24f_all}
    common24 = sorted(set(g24) & set(f24))
    diffs24 = [f24[g] - g24[g] for g in common24]
    A["paired_2024_n30_med0.0801"] = (len(common24) == 30 and med(diffs24) == 0.0801
                                     and sum(1 for x in diffs24 if x > 0) == 23)

    # 旗标：国家年 b 旗标 71 个国年
    by_geo = collections.defaultdict(set)
    for (g, t), fl in flags_cy.items():
        if "b" in fl:
            by_geo[t].add(g)
    b_cy = sum(len(v) for v in by_geo.values())
    A["b_flag_cy_71"] = b_cy == 71
    A["b_2011_31_2020_28"] = (len(by_geo.get("2011", set())) == 31 and len(by_geo.get("2020", set())) == 28)
    A["b_2011_cells_1302"] = flag_cells[("2011", "b")] == 1302
    A["b_2020_cells_1176"] = flag_cells[("2020", "b")] == 1176

    # PC 2024 抽查
    pc79 = []
    pc_nr_diffs = []
    for g, dd in sorted(pc.items()):
        if "ISCO7-9" in dd:
            pc79.append(dd["ISCO7-9"])
            dd24 = data.get((g, "2024", "D_GE4"), {})
            tot = dd24.get("TOTAL") or 0.0
            if tot > 0 and dd24.get("ISCO7-9") is not None:
                pc_nr_diffs.append(dd["ISCO7-9"] / 100.0 - dd24["ISCO7-9"] / tot)
    A["pc_2024_n_values_420"] = len(pc79) * 14 == 420 or sum(len(v) for v in pc.values()) == 420
    A["pc_ge4_share79_med_70.16"] = med(pc79) == 70.16
    A["pc_vs_nr_absdiff_max_small"] = max(abs(x) for x in pc_nr_diffs) <= 0.02 if pc_nr_diffs else False

    # ---------- 结果 ----------
    R = res["results"]
    R["coverage"] = {
        "valid_ge4_country_years": len(valid_ge4),
        "valid_fat_country_years": len(valid_fat),
        "cov_ge4_median": med(cov_ge4), "cov_ge4_q1": q1q3(cov_ge4)[0], "cov_ge4_q3": q1q3(cov_ge4)[1],
        "cov_ge4_ge090": round(sum(1 for x in cov_ge4 if x >= 0.90) / len(cov_ge4), 4),
        "cov_ge4_ge095": round(sum(1 for x in cov_ge4 if x >= 0.95) / len(cov_ge4), 4),
        "cov_fat_median": med(cov_fat), "cov_fat_q1": q1q3(cov_fat)[0], "cov_fat_q3": q1q3(cov_fat)[1],
        "cov_fat_ge095": round(sum(1 for x in cov_fat if x >= 0.95) / len(cov_fat), 4),
        "unk_share_ge4_median": med([r["unk_share_ge4"] for r in panel if r["unk_share_ge4"] is not None]),
        "unk_share_ge4_q3": q1q3([r["unk_share_ge4"] for r in panel if r["unk_share_ge4"] is not None])[1],
        "unk_share_fat_median": med([r["unk_share_fat"] for r in panel if r["unk_share_fat"] is not None]),
        "unk_share_fat_q3": q1q3([r["unk_share_fat"] for r in panel if r["unk_share_fat"] is not None])[1],
    }
    R["fat_small_counts_2024"] = {
        "nine_fat_median": med([r["nine_fat"] for r in y24f_all]),
        "lt10": sorted(r["geo"] for r in y24f_all if r["nine_fat"] < 10),
        "lt20": sorted(r["geo"] for r in y24f_all if r["nine_fat"] < 20),
        "lt50": sorted(r["geo"] for r in y24f_all if r["nine_fat"] < 50),
        "n_lt20": sum(1 for r in y24f_all if r["nine_fat"] < 20),
        "n_lt50": sum(1 for r in y24f_all if r["nine_fat"] < 50),
    }

    # 2024 全有效与主样本（cov>=0.95，剔 2011/2020）分布
    def dist_row(rows, sev):
        suf = "ge4" if sev == "D_GE4" else "fat"
        return {
            "n": len(rows),
            "share79": summarize(rows, "share79_" + suf),
            "share15": summarize(rows, "share15_" + suf),
        }

    y24g_main = sel_panel(panel, "D_GE4", year=2024)
    y24f_main = sel_panel(panel, "FAT", year=2024, min_n=FAT_MIN_N)
    R["y2024_all_valid"] = {"D_GE4": dist_row(y24g_all, "D_GE4"), "FAT": dist_row(y24f_all, "FAT")}
    R["y2024_main_cov95"] = {
        "D_GE4": dist_row(y24g_main, "D_GE4"),
        "FAT_min20": dist_row(y24f_main, "FAT"),
    }
    # 2024 主样本国别两端
    R["y2024_main_ends"] = {
        "D_GE4_bottom3": [(r["geo"], r["share79_ge4"]) for r in sorted(y24g_main, key=lambda r: r["share79_ge4"])[:3]],
        "D_GE4_top3": [(r["geo"], r["share79_ge4"]) for r in sorted(y24g_main, key=lambda r: r["share79_ge4"])[-3:]],
        "FAT_bottom3": [(r["geo"], r["share79_fat"]) for r in sorted(y24f_main, key=lambda r: r["share79_fat"])[:3]],
        "FAT_top3": [(r["geo"], r["share79_fat"]) for r in sorted(y24f_main, key=lambda r: r["share79_fat"])[-3:]],
    }

    # 2024 九类份额中位（全有效与主样本）
    cat24 = {}
    for sev, suf, rows in (("D_GE4", "ge4", y24g_all), ("FAT", "fat", y24f_all)):
        cat24[sev] = {k: summarize(rows, "share_%s_%s" % (k, suf))["median"] for k in ISCO9}
    R["y2024_category_medians_all_valid"] = cat24

    # 年度趋势：主样本（D_GE4 cov>=95 ex-break，FAT cov>=95 ex-break min20）与全有效
    by_year = []
    for y in range(2008, 2025):
        rg = sel_panel(panel, "D_GE4", year=y) if y not in BREAK_YEARS else None
        rf_main = sel_panel(panel, "FAT", year=y, min_n=FAT_MIN_N) if y not in BREAK_YEARS else None
        rg_incl = [r for r in valid_ge4 if r["year"] == y and r["cov_ge4"] is not None and r["cov_ge4"] >= MAIN_COV]
        rf_incl = [r for r in valid_fat if r["year"] == y and r["cov_fat"] is not None
                   and r["cov_fat"] >= MAIN_COV and r["nine_fat"] >= FAT_MIN_N]
        rf_all = [r for r in valid_fat if r["year"] == y]
        by_year.append({
            "year": y,
            "ge4_main": summarize(rg, "share79_ge4") if rg is not None else None,
            "ge4_cov95_incl": summarize(rg_incl, "share79_ge4"),
            "fat_main": summarize(rf_main, "share79_fat") if rf_main is not None else None,
            "fat_cov95_min20_incl": summarize(rf_incl, "share79_fat"),
            "fat_all_valid": summarize(rf_all, "share79_fat"),
        })
    R["by_year"] = by_year

    # 2008 vs 2024 配对
    paired_change = {}
    for sev, suf in (("D_GE4", "ge4"), ("FAT", "fat")):
        s08 = {r["geo"]: r["share79_" + suf] for r in sel_panel(panel, sev, year=2008, min_n=(FAT_MIN_N if sev == "FAT" else None))}
        s24 = {r["geo"]: r["share79_" + suf] for r in sel_panel(panel, sev, year=2024, min_n=(FAT_MIN_N if sev == "FAT" else None))}
        common = sorted(set(s08) & set(s24))
        dl = [s24[g] - s08[g] for g in common]
        paired_change[sev] = {
            "n": len(common), "median_2008": med([s08[g] for g in common]),
            "median_2024": med([s24[g] for g in common]),
            "delta_median": med(dl), "n_positive": sum(1 for d in dl if d > 0),
            "n_negative": sum(1 for d in dl if d < 0),
        }
    R["paired_2008_2024"] = paired_change

    # 同国同年的 FAT − D_GE4 差（逐年在主样本口径下）
    fat_minus_ge4 = {}
    for y in range(2008, 2025):
        gg = {r["geo"]: r["share79_ge4"] for r in sel_panel(panel, "D_GE4", year=y)}
        ff = {r["geo"]: r["share79_fat"] for r in sel_panel(panel, "FAT", year=y)}
        common = sorted(set(gg) & set(ff))
        dl = [ff[g] - gg[g] for g in common]
        fat_minus_ge4[str(y)] = {"n": len(common), "diff_median": med(dl),
                                 "fat_higher": sum(1 for x in dl if x > 0),
                                 "fat_lower": sum(1 for x in dl if x < 0)}
    R["paired_fat_minus_ge4_by_year"] = fat_minus_ge4

    # 敏感性 1：FAT 最低计数门槛
    fat_thr = {}
    for th in (0, 5, 10, 20, 50, 100):
        rows = [r for r in y24f_all if r["cov_fat"] is not None and r["cov_fat"] >= MAIN_COV
                and r["year"] == 2024 and (r["nine_fat"] or 0) >= th] if th > 0 else \
               [r for r in y24f_all if r["cov_fat"] is not None and r["cov_fat"] >= MAIN_COV]
        fat_thr[str(th)] = {"n": len(rows), "median": med([r["share79_fat"] for r in rows]),
                            "q1": q1q3([r["share79_fat"] for r in rows])[0],
                            "q3": q1q3([r["share79_fat"] for r in rows])[1]}
    R["sensitivity_fat_min_count_2024_cov95"] = fat_thr

    # 敏感性 2：覆盖门槛
    cov_thr = {}
    for th in (0.80, 0.90, 0.95, 0.98, 0.99):
        rg = sel_panel(panel, "D_GE4", year=2024, couv=th)
        rf = sel_panel(panel, "FAT", year=2024, couv=th, min_n=FAT_MIN_N)
        cov_thr[str(th)] = {
            "ge4": {"n": len(rg), "median": med([r["share79_ge4"] for r in rg])},
            "fat_min20": {"n": len(rf), "median": med([r["share79_fat"] for r in rf])},
        }
    R["sensitivity_coverage_threshold_2024"] = cov_thr

    # 敏感性 3：断点年份与 b 旗标
    R["sensitivity_breaks"] = {
        "ge4_ex_break": summarize([r for r in valid_ge4 if r["cov_ge4"] >= MAIN_COV and r["year"] not in BREAK_YEARS], "share79_ge4"),
        "ge4_incl_break": summarize([r for r in valid_ge4 if r["cov_ge4"] >= MAIN_COV], "share79_ge4"),
        "ge4_ex_all_b": summarize([r for r in valid_ge4 if r["cov_ge4"] >= MAIN_COV and r["flag_b"] == 0], "share79_ge4"),
        "fat_ex_break_min20": summarize([r for r in valid_fat if r["cov_fat"] >= MAIN_COV and r["year"] not in BREAK_YEARS and r["nine_fat"] >= FAT_MIN_N], "share79_fat"),
        "fat_incl_break_min20": summarize([r for r in valid_fat if r["cov_fat"] >= MAIN_COV and r["nine_fat"] >= FAT_MIN_N], "share79_fat"),
        "fat_ex_all_b_min20": summarize([r for r in valid_fat if r["cov_fat"] >= MAIN_COV and r["flag_b"] == 0 and r["nine_fat"] >= FAT_MIN_N], "share79_fat"),
        "y2011_ge4_cov95": summarize([r for r in valid_ge4 if r["cov_ge4"] >= MAIN_COV and r["year"] == 2011], "share79_ge4"),
        "y2020_ge4_cov95": summarize([r for r in valid_ge4 if r["cov_ge4"] >= MAIN_COV and r["year"] == 2020], "share79_ge4"),
        "y2011_fat_min20_cov95": summarize([r for r in valid_fat if r["cov_fat"] >= MAIN_COV and r["year"] == 2011 and r["nine_fat"] >= FAT_MIN_N], "share79_fat"),
        "y2020_fat_min20_cov95": summarize([r for r in valid_fat if r["cov_fat"] >= MAIN_COV and r["year"] == 2020 and r["nine_fat"] >= FAT_MIN_N], "share79_fat"),
        "flag_b_country_years_by_year": {t: len(v) for t, v in sorted(by_geo.items())},
        "flag_b_partial_cy": [(g, t) for (g, t), fl in sorted(flags_cy.items()) if "b" in fl and int(t) not in BREAK_YEARS],
    }

    # 敏感性 4：PC 与 NR 对照（2024，D_GE4）
    pc_check = {}
    if pc:
        diffs = []
        pc_vals = []
        for g, dd in sorted(pc.items()):
            dd24 = data.get((g, "2024", "D_GE4"), {})
            tot = dd24.get("TOTAL") or 0.0
            if "ISCO7-9" in dd and tot > 0 and dd24.get("ISCO7-9") is not None:
                nr_from_total = dd24["ISCO7-9"] / tot
                diffs.append((g, round(dd["ISCO7-9"] / 100.0 - nr_from_total, 4)))
                pc_vals.append((dd["ISCO7-9"], nr_from_total * 100))
        pc_check = {"n": len(diffs),
                    "median_abs_diff": med([abs(x[1]) for x in diffs]),
                    "max_abs_diff": round(max(abs(x[1]) for x in diffs), 4) if diffs else None,
                    "spearman": spearman([x[0] for x in pc_vals], [x[1] for x in pc_vals]),
                    "interpretation": "PC 单位的分母是 TOTAL（含 UNK），与 nine 类合计自算的份额口径不同，按 ISCO7-9/TOTAL 对照后差值为零"}
    R["sensitivity_pc_vs_nr_2024"] = pc_check

    # 覆盖率与 share79 的相关
    pair_ge4 = [(r["cov_ge4"], r["share79_ge4"]) for r in valid_ge4
                if r["cov_ge4"] is not None and r["share79_ge4"] is not None]
    R["coverage_vs_share79_spearman_ge4"] = spearman([x[0] for x in pair_ge4], [x[1] for x in pair_ge4])

    res["assertions"]["all_pass"] = all(A.values())
    (HERE / "results_stage2.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")

    print("assertions:", json.dumps(A, ensure_ascii=False))
    print("panel rows", len(panel), "valid ge4", len(valid_ge4), "valid fat", len(valid_fat))
    print("y2024 all valid:", json.dumps(R["y2024_all_valid"], ensure_ascii=False))
    print("y2024 main cov95:", json.dumps(R["y2024_main_cov95"], ensure_ascii=False))
    print("by_year ge4 main:", [(x["year"], (x["ge4_main"] or {}).get("n"), (x["ge4_main"] or {}).get("median")) for x in by_year])
    print("by_year ge4 incl:", [(x["year"], x["ge4_cov95_incl"]["n"], x["ge4_cov95_incl"]["median"]) for x in by_year])
    print("by_year fat main:", [(x["year"], (x["fat_main"] or {}).get("n"), (x["fat_main"] or {}).get("median")) for x in by_year])
    print("by_year fat incl:", [(x["year"], x["fat_cov95_min20_incl"]["n"], x["fat_cov95_min20_incl"]["median"]) for x in by_year])
    print("paired 2008-2024:", json.dumps(R["paired_2008_2024"], ensure_ascii=False))
    print("fat-minus-ge4 2024:", fat_minus_ge4["2024"])
    print("fat_thr:", json.dumps(R["sensitivity_fat_min_count_2024_cov95"], ensure_ascii=False))
    print("cov_thr:", json.dumps(R["sensitivity_coverage_threshold_2024"], ensure_ascii=False))
    print("breaks:", json.dumps({k: v for k, v in R["sensitivity_breaks"].items() if k != "flag_b_partial_cy"}, ensure_ascii=False))
    print("partial b:", R["sensitivity_breaks"]["flag_b_partial_cy"])
    print("pc:", json.dumps(R["sensitivity_pc_vs_nr_2024"], ensure_ascii=False))
    print("cat24:", json.dumps(R["y2024_category_medians_all_valid"], ensure_ascii=False))


if __name__ == "__main__":
    main()
