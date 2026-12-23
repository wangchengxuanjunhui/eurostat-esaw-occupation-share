# -*- coding: utf-8 -*-
"""round-007 候选 2 · Gate B P0.1 前置：Eurostat LFS 按 ISCO 职业大类就业份额能否与 hsw_mi05 同国年对齐。
只读 Eurostat dissemination API（lfsa_egais），缓存原始响应；输出对齐统计 JSON 与就业面板 CSV。"""
import json, urllib.request, urllib.parse, csv, statistics as st, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CACHE = HERE / "_cache_lfs"
CACHE.mkdir(exist_ok=True)
GEOS = ['AT','BE','BG','CH','CY','CZ','DE','DK','EE','EL','ES','FI','FR','HR','HU','IE','IS','IT','LT','LU','LV','MT','NL','NO','PL','PT','RO','SE','SI','SK','UK']
ISCO9 = ["OC1","OC2","OC3","OC4","OC5","OC6","OC7","OC8","OC9"]
RAW = CACHE / "lfsa_egais_2008_2024.json"

def fetch():
    q = {"format":"JSON","lang":"EN","freq":"A","unit":"THS_PER","sex":"T","age":"Y15-74","wstatus":"EMP",
         "isco08": ISCO9+["TOTAL","OC0","NRP"], "geo": GEOS, "sinceTimePeriod":"2008","untilTimePeriod":"2024"}
    url = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/lfsa_egais?" + urllib.parse.urlencode(q, doseq=True)
    req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=180) as r:
        raw = r.read()
    RAW.write_bytes(raw)
    return json.loads(raw.decode("utf-8"))

def unpack(d):
    ids = d["id"]; sizes = d["size"]
    strides = {}
    s = 1
    for dim in reversed(ids):
        strides[dim] = s; s *= sizes[ids.index(dim)]
    rev = {}
    for dim in ids:
        cat = d["dimension"][dim]["category"]
        idx = cat.get("index", {})
        if isinstance(idx, list): idx = {k: i for i, k in enumerate(idx)}
        rev[dim] = {i: n for n, i in idx.items()}
    rows = []
    for k, v in d.get("value", {}).items():
        pos = int(k)
        rec = {dim: rev[dim][pos // strides[dim] % sizes[ids.index(dim)]] for dim in ids}
        rows.append((rec, v))
    return rows

def main():
    if not RAW.exists():
        d = fetch()
    else:
        d = json.loads(RAW.read_text(encoding="utf-8"))
    rows = unpack(d)
    emp = {}
    for rec, v in rows:
        g = rec["geo"]; t = int(rec["time"]); ic = rec["isco08"]
        emp[(g, t, ic)] = float(v)
    out = {"generated": "2026-12-23", "source": "Eurostat dissemination API JSON-stat, lfsa_egais (unit THS_PER, sex T, age Y15-74, wstatus EMP, freq A)", "n_values": len(rows),
           "n_geos": len(set(k[0] for k in emp)), "years": [min(k[1] for k in emp), max(k[1] for k in emp)]}
    # coverage by country-year
    cy = {}
    for (g,t,ic), v in emp.items():
        cy.setdefault((g,t), {})[ic] = v
    valid_lfs = 0; partial = 0; none = 0
    lfs_detail = []
    for (g,t) in sorted(cy):
        rec = cy[(g,t)]
        nine = [rec.get(ic) for ic in ISCO9]
        n_present = sum(1 for x in nine if x is not None)
        tot = rec.get("TOTAL"); nine_sum = sum(x for x in nine if x is not None) if n_present==9 else None
        if nine_sum is not None and nine_sum > 0 and tot and tot > 0:
            valid_lfs += 1
            share79 = sum(rec[ic] for ic in ("OC7","OC8","OC9")) / nine_sum
            share15 = sum(rec[ic] for ic in ("OC1","OC2","OC3","OC4","OC5")) / nine_sum
            lfs_detail.append({"geo":g,"year":t,"nine_sum":nine_sum,"total":tot,"isco0":rec.get("OC0"),"nrp":rec.get("NRP"),
                               "emp_share79":round(share79,4),"emp_share15":round(share15,4),
                               "isco1":rec["OC1"],"isco2":rec["OC2"],"isco3":rec["OC3"],"isco4":rec["OC4"],"isco5":rec["OC5"],
                               "isco6":rec["OC6"],"isco7":rec["OC7"],"isco8":rec["OC8"],"isco9":rec["OC9"]})
        elif n_present > 0:
            partial += 1
        else:
            none += 1
    out["lfs_country_year"] = {"valid_nine_and_total": valid_lfs, "partial": partial, "none": none}
    # overlap with ESAW hsw_mi05 panel
    esaw = {}
    with open(HERE / "occupation_share_panel.csv", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            esaw[(r["geo"], int(r["year"]))] = r
    emap = {(x["geo"], x["year"]): x for x in lfs_detail}
    def fv(s):
        return float(s) if s not in ("", None, "NA") else None
    stats = {"esaw_total_cy": len(esaw)}
    for flag in ["main_ge4", "main_ge4_strict", "main_fat", "valid_ge4", "valid_fat"]:
        keys = [(g,t) for (g,t), r in esaw.items() if r.get(flag) in ("1","true","True")]
        hit = [k for k in keys if k in emap]
        stats[flag] = {"n": len(keys), "matched_lfs": len(hit)}
    stats["matched_all_esaw"] = sum(1 for k in esaw if k in emap)
    # 2024 main comparisons: accident share vs employment share ISCO7-9
    comp = []
    for (g,t), r in sorted(esaw.items()):
        if t == 2024 and r.get("main_ge4") in ("1","true","True") and (g,t) in emap:
            a = fv(r.get("share79_ge4")); e = emap[(g,t)]["emp_share79"]
            comp.append({"geo":g,"acc_share79":a,"emp_share79":e,"ratio": round(a/e,4) if a and e else None})
    if comp:
        ratios = [x["ratio"] for x in comp if x["ratio"]]
        out["y2024_main_ge4"] = {"n": len(comp), "acc_median": round(st.median([x["acc_share79"] for x in comp]),4),
            "emp_median": round(st.median([x["emp_share79"] for x in comp]),4),
            "ratio_median": round(st.median(ratios),4), "ratio_min": min(ratios), "ratio_max": max(ratios)}
    out["overlap"] = stats
    (HERE / "lfs_occupation_availability.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    with open(HERE / "lfs_occupation_panel.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["geo","year","nine_sum","total","isco0","nrp","emp_share79","emp_share15","isco1","isco2","isco3","isco4","isco5","isco6","isco7","isco8","isco9"])
        w.writeheader(); [w.writerow(x) for x in lfs_detail]
    print(json.dumps(out, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()
