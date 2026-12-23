# -*- coding: utf-8 -*-
"""round-007 候选 2 · ESAW 按 ISCO 职业大类的事故份额（hsw_mi05）阶段 1 数据核查。

只读 Eurostat dissemination API，原始响应缓存 _cache/，结果写 stage1_isco_check.json。
核查：
  1. 维度、isco88 14 类标签、severity/unit 类别；
  2. 2008–2024 国家年覆盖（NR，severity TOTAL/D_GE4/FAT）；
  3. ISCO 分类合计与 TOTAL 的覆盖比、UNK 份额、2024 各国门槛；
  4. 2024 年 ISCO7-9 与 ISCO1-5 份额（D_GE4 与 FAT）；
  5. 年度中位走势（2008/2015/2020/2023/2024）；
  6. status 旗标（b/u/e 等）逐年统计；
  7. PC 单位是否可用（2024 抽查）；
  8. 各 ISCO 类别 2024 年中位份额排序（D_GE4 与 FAT）。
"""
import json, urllib.request, urllib.parse, collections, statistics as st
from pathlib import Path

HERE = Path(__file__).resolve().parent
CACHE = HERE / "_cache"
OUT = HERE / "stage1_isco_check.json"
CACHE.mkdir(exist_ok=True)

ISCO9 = ["ISCO1", "ISCO2", "ISCO3", "ISCO4", "ISCO5", "ISCO6", "ISCO7", "ISCO8", "ISCO9"]
ALL_ISCO = ["TOTAL", "ISCO1-5", "ISCO7-9", "ISCO0", "UNK"] + ISCO9
SEV = ["TOTAL", "D_GE4", "FAT"]


def ea(ds, params, tag=None):
    q = {"format": "JSON", "lang": "EN"}
    q.update(params)
    url = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/%s?%s" % (
        ds, urllib.parse.urlencode(q, doseq=True))
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=180) as r:
        raw = r.read()
    if tag:
        (CACHE / (tag + ".json")).write_bytes(raw)
    return json.loads(raw.decode("utf-8"))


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


def main():
    out = {"generated": "2026-12-23", "source": "Eurostat dissemination API (JSON-stat 2.0), hsw_mi05"}

    # ---------- 1. 主查询：NR, 全部 ISCO, 三 severity, 2008–2024 ----------
    d = ea("hsw_mi05", {
        "unit": "NR", "severity": SEV, "isco88": ALL_ISCO,
        "time": [str(y) for y in range(2008, 2025)]}, "hsw_mi05_NR_all")
    isco_lbl = d["dimension"]["isco88"]["category"].get("label", {})
    sev_lbl = d["dimension"]["severity"]["category"].get("label", {})
    out["dataset"] = {
        "id": d.get("extension", {}).get("id"),
        "label": d.get("label"),
        "updated": d.get("updated"),
        "doi": "10.2908/HSW_MI05",
        "dimensions": d["id"],
        "sizes": d["size"],
        "severity_labels_returned": sev_lbl,
        "isco_labels": {k: isco_lbl.get(k) for k in ALL_ISCO},
        "nace_label": d["dimension"]["nace_r2"]["category"].get("label", {}),
        "geo_labels": d["dimension"]["geo"]["category"].get("label", {}),
    }

    rows = unpack(d)
    data = collections.defaultdict(dict)   # (geo, time, severity) -> isco -> value
    for _pos, rec, v in rows:
        g = rec["geo"]
        if is_country(g):
            data[(g, rec["time"], rec["severity"])][rec["isco88"]] = float(v)

    status = d.get("status") or {}
    pos2rec = {p: rec for p, rec, _ in rows}
    flag_year = collections.Counter()
    flag_geo_year = collections.defaultdict(set)
    country_status = 0
    agg_status = 0
    for k, fl in status.items():
        rec = pos2rec[int(k)]
        if is_country(rec["geo"]):
            country_status += 1
            flag_year[(rec["time"], fl)] += 1
            flag_geo_year[fl].add((rec["geo"], rec["time"]))
        else:
            agg_status += 1
    out["status_flags"] = {
        "total_status_cells": len(status),
        "country_status_cells": country_status,
        "agg_status_cells": agg_status,
        "by_flag_country_cells": {fl: len(v) for fl, v in sorted(flag_geo_year.items())},
        "by_year_flag": {"%s|%s" % k: v for k, v in sorted(flag_year.items())},
    }

    # ---------- 2. 覆盖与份额 ----------
    years = [str(y) for y in range(2008, 2025)]
    cov = {"by_year": {}, "flag_2020": None}
    per_year = collections.defaultdict(list)  # severity -> list

    # 覆盖比：九类合计 / TOTAL；九类合计 / severity
    for sev in SEV:
        ratios = []
        unk_shares = []
        per_year_share = collections.defaultdict(list)   # year -> [(geo, share79, share15)]
        for (g, t, s), dd in sorted(data.items()):
            if s != sev:
                continue
            nine = sum(dd.get(k, 0.0) or 0.0 for k in ISCO9)
            total = dd.get("TOTAL")
            if total and total > 0:
                ratios.append(nine / total)
                unk = dd.get("UNK", 0.0) or 0.0
                unk_shares.append(unk / total)
            if nine > 0:
                s79 = (dd.get("ISCO7-9") or (dd.get("ISCO7", 0) + dd.get("ISCO8", 0) + dd.get("ISCO9", 0)) or 0) / nine
                s15 = (dd.get("ISCO1-5") or sum(dd.get(k, 0) for k in ISCO9[:5]) or 0) / nine
                per_year_share[t].append((g, s79, s15))
        out.setdefault("isco_coverage", {})[sev] = {
            "n_country_years_with_TOTAL": len(ratios),
            "nine_over_total_median": med(ratios),
            "nine_over_total_q1": q1q3(ratios)[0],
            "nine_over_total_q3": q1q3(ratios)[1],
            "frac_ge_0.95": round(sum(1 for x in ratios if x >= 0.95) / len(ratios), 4) if ratios else None,
            "unk_share_median": med(unk_shares),
            "unk_share_q3": q1q3(unk_shares)[1],
            "by_year": {
                t: {
                    "n": len(v),
                    "share79_median": med([x[1] for x in v]),
                    "share79_q1": q1q3([x[1] for x in v])[0],
                    "share79_q3": q1q3([x[1] for x in v])[1],
                    "share15_median": med([x[2] for x in v]),
                } for t, v in sorted(per_year_share.items())
            },
        }
        per_year[sev] = per_year_share

    # ---------- 3. 2024 国别明细（D_GE4 与 FAT） ----------
    for sev in ("D_GE4", "FAT"):
        v24 = sorted(per_year[sev].get("2024", []), key=lambda x: x[1])
        out["y2024_%s" % sev] = {
            "n": len(v24),
            "share79_median": med([x[1] for x in v24]),
            "share79_q1": q1q3([x[1] for x in v24])[0],
            "share79_q3": q1q3([x[1] for x in v24])[1],
            "share15_median": med([x[2] for x in v24]),
            "bottom3": [(g, round(s, 4)) for g, s, _ in v24[:3]],
            "top3": [(g, round(s, 4)) for g, s, _ in v24[-3:]],
            "by_country": [{"geo": g, "share79": round(s79, 4), "share15": round(s15, 4)}
                           for g, s79, s15 in v24],
        }
        # 九类 2024 中位份额（分母九类合计）
        cat_shares = collections.defaultdict(list)
        for g, _s79, _s15 in v24:
            dd = data.get((g, "2024", sev), {})
            nine = sum(dd.get(k, 0.0) or 0.0 for k in ISCO9)
            if nine > 0:
                for k in ISCO9:
                    cat_shares[k].append((dd.get(k, 0.0) or 0.0) / nine)
        out["y2024_%s_cat_median" % sev] = {
            k: {"median": med(v), "q1": q1q3(v)[0], "q3": q1q3(v)[1], "n": len(v)}
            for k, v in sorted(cat_shares.items())
        }

    # ---------- 4. 2024 配对：同国 D_GE4 vs FAT 的 ISCO7-9 差 ----------
    d24 = {x["geo"]: x for x in out["y2024_D_GE4"]["by_country"]}
    f24 = {x["geo"]: x for x in out["y2024_FAT"]["by_country"]}
    paired = [(g, d24[g]["share79"], f24[g]["share79"]) for g in sorted(set(d24) & set(f24))]
    diffs = [f - d for _, d, f in paired]
    out["paired_2024_GE4_vs_FAT"] = {
        "n": len(paired),
        "diff_median": med(diffs),
        "fat_higher_count": sum(1 for x in diffs if x > 0),
        "fat_lower_count": sum(1 for x in diffs if x < 0),
        "tie_count": sum(1 for x in diffs if x == 0),
        "dge4_median": med([d for _, d, _ in paired]),
        "fat_median": med([f for _, _, f in paired]),
    }

    # ---------- 5. PC 单位抽查（2024） ----------
    try:
        dp = ea("hsw_mi05", {
            "unit": "PC", "severity": ["D_GE4"], "isco88": ALL_ISCO, "time": "2024"},
            "hsw_mi05_PC_2024")
        pcs = [float(v) for _p, r, v in unpack(dp) if is_country(r["geo"])]
        pc_by_isco = collections.defaultdict(list)
        for _p, r, v in unpack(dp):
            if is_country(r["geo"]):
                pc_by_isco[r["isco88"]].append(float(v))
        out["pc_unit_2024"] = {
            "n_values": len(pcs),
            "min": round(min(pcs), 3) if pcs else None,
            "max": round(max(pcs), 3) if pcs else None,
            "all_equal_100": all(abs(x - 100.0) < 1e-6 for x in pcs) if pcs else None,
            "isco_median_pc": {k: med(v) for k, v in sorted(pc_by_isco.items())},
        }
    except Exception as e:
        out["pc_unit_2024"] = {"error": repr(e)}

    # ---------- 6. 数据可用性概况 ----------
    countries = sorted({g for (g, t, s) in data})
    by_year_n = {}
    for t in years:
        tc = set()
        for s in SEV:
            for (g, tt, ss) in data:
                if tt == t and ss == s:
                    tc.add((g, s))
        by_year_n[t] = len(tc)
    out["availability"] = {
        "countries_n": len(countries),
        "countries": countries,
        "years": years,
        "country_severity_cells": len({(g, s) for (g, t, s) in data}),
        "by_year_n_country_severity": by_year_n,
        "has_age_or_sex_dim": any(x in d["id"] for x in ("age", "sex")),
    }

    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({
        "dataset_label": out["dataset"]["label"],
        "updated": out["dataset"]["updated"],
        "dims": out["dataset"]["dimensions"],
        "status_flags": out["status_flags"],
        "isco_coverage": {k: {kk: vv for kk, vv in v.items() if kk != "by_year"}
                          for k, v in out["isco_coverage"].items()},
        "availability_n": out["availability"]["countries_n"],
        "has_age_or_sex": out["availability"]["has_age_or_sex_dim"],
    }, ensure_ascii=False, indent=1)[:4000])
    for sev in ("D_GE4", "FAT"):
        s = out["y2024_%s" % sev]
        print("2024", sev, "n=", s["n"], "share79 med", s["share79_median"],
              "IQR", s["share79_q1"], s["share79_q3"], "share15 med", s["share15_median"],
              "bottom3", s["bottom3"], "top3", s["top3"])
        print("  cat median:", {k: v["median"] for k, v in out["y2024_%s_cat_median" % sev].items()})
    print("paired:", out["paired_2024_GE4_vs_FAT"])
    print("pc:", out.get("pc_unit_2024"))
    print("by_year D_GE4:", {t: (v["n"], v["share79_median"]) for t, v in out["isco_coverage"]["D_GE4"]["by_year"].items()})
    print("by_year FAT:", {t: (v["n"], v["share79_median"]) for t, v in out["isco_coverage"]["FAT"]["by_year"].items()})


if __name__ == "__main__":
    main()
