# -*- coding: utf-8 -*-
"""Validate key numbers, citations, tables and supplementary file in Manuscript_draft_v0.2.md
against results_stage2.json, results_lfs_ratio.json and share_bootstrap_ci.json."""
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent
RES = json.loads((BASE.parent / "阶段2-Eurostat职业大类" / "results_stage2.json").read_text(encoding="utf-8"))
R = RES["results"]
LFS_JSON = json.loads((BASE.parent / "阶段2-Eurostat职业大类" / "results_lfs_ratio.json").read_text(encoding="utf-8"))
LFS = LFS_JSON["results"]
BOOT = json.loads((BASE / "share_bootstrap_ci.json").read_text(encoding="utf-8"))
TXT = (BASE / "Manuscript_draft_v0.2.md").read_text(encoding="utf-8")

fails = []


def close(a, b, tol=0.0005):
    return abs(float(a) - float(b)) <= tol


def must(s, label):
    if s not in TXT:
        fails.append(f"missing text: {label} -> {s}")


# --- Abstract word count ---
m = re.search(r"## Abstract\n\n(.*?)\n\n\*\*Key words", TXT, re.S)
n_words = len(m.group(1).split())
print("abstract words:", n_words)
if n_words > 200:
    fails.append(f"abstract too long: {n_words}")

# --- Panel and stage2 assertions ---
if RES["panel_rows"] != 515 or RES["valid_ge4_rows"] != 502 or RES["valid_fat_rows"] != 495 or RES["countries"] != 31:
    fails.append("stage2 panel counts mismatch")
if RES["assertions"].get("all_pass") is not True:
    fails.append("stage2 assertions not all_pass")

cov = R["coverage"]
for name, stated in [
    ("cov_ge4_median", 0.9977), ("cov_ge4_q1", 0.9788), ("cov_ge4_q3", 1.0000),
    ("cov_ge4_ge090", 0.8854), ("cov_ge4_ge095", 0.8252),
    ("cov_fat_median", 1.0000), ("cov_fat_q1", 0.9747), ("cov_fat_q3", 1.0000),
    ("cov_fat_ge095", 0.7891),
    ("unk_share_ge4_median", 0.0017), ("unk_share_ge4_q3", 0.0193),
    ("unk_share_fat_median", 0.0), ("unk_share_fat_q3", 0.0217),
]:
    if not close(cov[name], stated, 0.00015):
        fails.append(f"coverage.{name}: src={cov[name]} vs expected={stated}")
for s in ["0.9977 (Q1 0.9788; Q3 1.0000)", "88.54%", "82.52%", "78.91%", "0.17%", "1.93%", "2.17%"]:
    must(s, "coverage")

sc = R["fat_small_counts_2024"]
if not (sc["nine_fat_median"] == 34.0 and sc["n_lt20"] == 8 and sc["n_lt50"] == 18):
    fails.append(f"fat_small_counts_2024 mismatch: {sc}")
if sorted(sc["lt10"]) != ["CY", "IS", "LU", "MT"] or sorted(sc["lt20"]) != ["CY", "EE", "IS", "LU", "MT", "NO", "SI", "SK"]:
    fails.append("small count country lists mismatch")

# --- 2024 cross-section ---
av = R["y2024_all_valid"]
mn = R["y2024_main_cov95"]
for label, rec, n, med79, q1, q3, med15, q15, q35 in [
    ("D_GE4 all valid", av["D_GE4"]["share79"], 30, 0.7033, 0.6646, 0.7364, 0.2670, 0.2301, 0.3035),
    ("FAT all valid", av["FAT"]["share79"], 30, 0.7836, 0.7105, 0.8070, 0.1589, 0.1176, 0.2059),
    ("D_GE4 main", mn["D_GE4"]["share79"], 29, 0.7035, 0.6646, 0.7440, 0.2667, 0.2301, 0.3061),
    ("FAT main", mn["FAT_min20"]["share79"], 18, 0.7740, 0.7000, 0.8026, 0.1533, 0.1199, 0.1905),
]:
    if not (rec["n"] == n and close(rec["median"], med79) and close(rec["q1"], q1) and close(rec["q3"], q3)):
        fails.append(f"{label} share79 mismatch: {rec}")
for s in ["0.7033 (IQR 0.6646–0.7364)", "0.7836 (IQR 0.7105–0.8070)",
          "0.7035 (n = 29; IQR 0.6646–0.7440; bootstrap 95% CI 0.6748–0.7349)",
          "0.7740 (n = 18; IQR 0.7000–0.8026; bootstrap 95% CI 0.7219–0.8048)"]:
    must(s, "2024 shares")

ends = R["y2024_main_ends"]
if [(g, round(v, 4)) for g, v in ends["D_GE4_bottom3"]] != [("NL", 0.5031), ("IE", 0.6050), ("HR", 0.6129)]:
    fails.append("D_GE4 bottom3 mismatch")
if [(g, round(v, 4)) for g, v in ends["FAT_bottom3"]] != [("AT", 0.3789), ("FI", 0.6250), ("CH", 0.6444)]:
    fails.append("FAT bottom3 mismatch")
for s in ["0.5031 in the Netherlands", "0.3789", "0.9630"]:
    must(s, "country extremes")

# --- LFS employment benchmark (Gate B P0.1/P0.3) ---
if not LFS_JSON["assertions"].get("all_pass"):
    fails.append("LFS ratio assertions not all_pass")
for key, exp in [
    ("y2024_main_ge4", (29, 2.4495, 2.2616, 3.0053, 1.7783, 5.7282, "RO", "LU")),
    ("y2024_main_fat_min20", (18, 2.7367, 2.3840, 3.3314, 1.5623, 4.4251, "AT", "SE")),
    ("pooled_main_ge4", (374, 2.3619, 2.1272, 2.8754, 1.7469, 5.7282, "BG", "LU")),
    ("pooled_main_fat_min20", (290, 2.4133, 2.1345, 2.8691, 1.0807, 4.4251, "IE", "SE")),
]:
    rec = LFS[key]
    n, med, q1, q3, mn_, mx_, cmin, cmax = exp
    if not (rec["n"] == n and close(rec["median"], med) and close(rec["q1"], q1) and close(rec["q3"], q3)
            and close(rec["min"], mn_) and close(rec["max"], mx_) and rec["min_country"] == cmin and rec["max_country"] == cmax
            and rec["gt1"] == n):
        fails.append(f"LFS {key} mismatch: {rec}")
for key, exp in [("cross_2024_main_ge4", (0.2787, 0.2182, 0.3190, 0.7035, 0.6646, 0.7440)),
                 ("cross_2024_main_fat_min20", (0.2611, 0.2349, 0.3056, 0.7740, 0.7000, 0.8026)),
                 ("cross_pooled_main_ge4", (0.2975, None, None, 0.7232, None, None)),
                 ("cross_pooled_main_fat_min20", (0.3091, None, None, 0.7625, None, None))]:
    rec = LFS[key]
    emp, eq1, eq3, acc, aq1, aq3 = exp
    if not close(rec["emp"]["median"], emp) or not close(rec["acc"]["median"], acc):
        fails.append(f"LFS {key} medians mismatch")
    if eq1 is not None and not (close(rec["emp"]["q1"], eq1) and close(rec["emp"]["q3"], eq3)):
        fails.append(f"LFS {key} emp IQR mismatch")
for s in ["median ISCO7-9 employment share was 0.2787 (IQR 0.2182–0.3190)",
          "2.4495 (IQR 2.2616–3.0053; bootstrap 95% CI 2.2830–2.8218; range 1.7783 in Romania to 5.7282 in Luxembourg)",
          "median employment share was 0.2611 (IQR 0.2349–0.3056)",
          "2.7367 (IQR 2.3840–3.3314; bootstrap 95% CI 2.4069–3.3314; range 1.5623 in Austria to 4.4251 in Sweden)",
          "2.3619 (IQR 2.1272–2.8754; range 1.7469 in Bulgaria to 5.7282 in Luxembourg; bootstrap 95% CI 2.2044–2.7135)",
          "2.4133 (IQR 2.1345–2.8691; range 1.0807 in Ireland to 4.4251 in Sweden; bootstrap 95% CI 2.2495–2.7068)",
          "2.4742", "2.4321", "0.3719 (IQR 0.3328–0.4596", "0.2379 (IQR 0.1708–0.2695"]:
    must(s, "LFS ratio")
# ISCO1-5 complement
c15 = LFS["isco15"]
if not (c15["y2024_main_ge4"]["ratio15"]["median"] == 0.3719 and c15["y2024_main_ge4"]["ratio15_lt1"] == 29):
    fails.append("ISCO1-5 D_GE4 ratio mismatch")
if not (c15["y2024_main_fat_min20"]["ratio15"]["median"] == 0.2379 and c15["y2024_main_fat_min20"]["ratio15_lt1"] == 18):
    fails.append("ISCO1-5 FAT ratio mismatch")
if not (close(c15["y2024_main_ge4"]["emp15"]["median"], 0.6939) and close(c15["y2024_main_fat_min20"]["emp15"]["median"], 0.6805)):
    fails.append("ISCO1-5 employment shares mismatch")

# --- Paired changes 2008-2024 ---
pg = LFS["paired_2008_2024_ge4"]
pf = LFS["paired_2008_2024_fat"]
if not (pg["n"] == 19 and close(pg["change_median"], 0.3288) and pg["up"] == 17 and pg["down"] == 2
        and close(pg["acc"]["change_median"], -0.0652) and close(pg["emp"]["change_median"], -0.0727)):
    fails.append("paired 2008-2024 ge4 mismatch")
if not (pf["n"] == 12 and close(pf["change_median"], 0.4467) and pf["up"] == 11 and pf["down"] == 1
        and close(pf["acc"]["change_median"], -0.0067) and close(pf["emp"]["change_median"], -0.0655)):
    fails.append("paired 2008-2024 fat mismatch")
for s in ["2.0946", "2.3848", "median change +0.3288; IQR 0.1235–0.4103; bootstrap 95% CI 0.1498–0.4103; 17 countries increased and 2 decreased",
          "2.1719", "2.5783", "median change +0.4467; IQR 0.1251–0.5684; bootstrap 95% CI 0.1477–0.5797; 11 countries increased and 1 decreased"]:
    must(s, "paired ratio change")

# --- Bootstrap share CIs ---
for key, exp in [
    ("y2024_main_ge4_share79", (0.7035, 0.6748, 0.7349)),
    ("y2024_main_fat_min20_share79", (0.7740, 0.7219, 0.8048)),
    ("pooled_main_ge4_share79", (0.7232, 0.7001, 0.7391)),
    ("pooled_main_fat_min20_share79", (0.7625, 0.7193, 0.7941)),
    ("paired_2024_fat_minus_ge4_share79", (0.0801, 0.0175, 0.1092)),
    ("paired_2008_2024_ge4_share79_change", (-0.0652, -0.1181, -0.0457)),
    ("paired_2008_2024_fat_share79_change", (-0.0067, -0.0615, 0.0595)),
]:
    rec = BOOT[key]
    if not (close(rec["point"], exp[0]) and close(rec["ci_lo"], exp[1]) and close(rec["ci_hi"], exp[2])):
        fails.append(f"bootstrap {key} mismatch: {rec}")
must("0.7001–0.7391", "pooled ge4 CI")
must("0.7193–0.7941", "pooled fat CI")
must("0.0175–0.1092", "paired 2024 CI")
must("95% CI −0.1181 to −0.0457", "paired ge4 change CI")
must("95% CI −0.0615 to 0.0595", "paired fat change CI")

# --- Paired within-year (consistent FAT>=20 rule, Gate B correction) ---
pby = BOOT["paired_by_year_share79_min20"]
if not (pby["2024"]["n"] == 18 and close(pby["2024"]["diff_median"], 0.0801) and pby["2024"]["fat_higher"] == 14
        and pby["2024"]["fat_lower"] == 4):
    fails.append(f"paired 2024 min20 mismatch: {pby['2024']}")
if not (BOOT["paired_all_years_share79_min20"]["n"] == 273 and close(BOOT["paired_all_years_share79_min20"]["diff_median"], 0.0458)
        and BOOT["paired_all_years_share79_min20"]["fat_higher"] == 195):
    fails.append("paired all years min20 mismatch")
if not (close(pby["2008"]["diff_median"], 0.0258) and pby["2008"]["n"] == 16 and close(pby["2009"]["diff_median"], 0.0131)):
    fails.append("paired by year sample mismatch")
for s in ["+0.0131 in 2009 (17 pairs; 9 with a higher FAT share)", "+0.0801 (IQR 0.0137–0.1121; bootstrap 95% CI 0.0175–0.1092; 14 with a higher FAT share and 4 with a lower FAT share)",
          "all 273 paired country-years, the median difference was +0.0458"]:
    must(s, "paired share diff")
for s in ["median FAT minus D_GE4 ratio difference was +0.2739 (IQR +0.0307 to +0.3993), with a higher FAT ratio in 14 of 18 countries",
          "median difference was +0.1386 (IQR −0.0265 to +0.3261), with a higher FAT ratio in 195 pairs"]:
    must(s, "paired ratio diff")

# --- Sensitivity values ---
for s in ["0.7857 (n = 25)", "0.7857 (n = 21)", "0.7740 (n = 18) at a minimum of 20", "0.8048 (n = 10)", "0.7942 (n = 6)",
          "0.7814 (n = 19) at 0.90", "0.7232 (n = 374; IQR 0.6763–0.7563; bootstrap 95% CI 0.7001–0.7391)",
          "0.7625 (n = 290; IQR 0.6923–0.8241; bootstrap 95% CI 0.7193–0.7941)",
          "0.7249 (n = 425", "0.7246 (n = 367", "2.3797", "2.4341", "0.2161", "2.3474", "2.4069",
          "2.7537 (n = 19)", "2.4264 (n = 26)", "2.6656 (n = 16)", "0.2283"]:
    must(s, "sensitivity")
for key in ["sensitivity_fat_min_count_2024_cov95", "sensitivity_coverage_threshold_2024", "sensitivity_breaks", "sensitivity_pc_vs_nr_2024"]:
    if key not in R:
        fails.append(f"missing result block {key}")

# --- Gate B P0/P1 coverage in text ---
for s, label in [
    ("Table S1", "P0.2/P0.4 supplementary table reference"),
    ("29 countries for D_GE4 and 18 countries for FAT", "P0.2 sample composition"),
    ("divides by total accidents including unknown occupation, whereas the main share divides by the nine-category sum", "P0.3 PC denominator wording"),
    ("country-cluster bootstrap", "P1.1 uncertainty"),
    ("excluded the full-table break years 2011 and 2020", "P1.2 break policy"),
    ("not used for country-level ranking", "P1.4 small fatal count handling"),
    ("composition benchmark and not a per-worker injury rate", "P0.1 interpretation boundary"),
]:
    must(s, label)

# --- Supplementary Table S1 file ---
s1 = BASE / "Table_S1_country_year_full.csv"
if not s1.exists():
    fails.append("Table_S1_country_year_full.csv missing")
else:
    import pandas as pd
    df = pd.read_csv(s1)
    if df.shape != (515, 26):
        fails.append(f"Table S1 shape {df.shape} != (515, 26)")
    if int(df.loc[df["year"] == 2024, "included_2024_ge4"].sum()) != 29 or int(df.loc[df["year"] == 2024, "included_2024_fat_min20"].sum()) != 18:
        fails.append("Table S1 2024 inclusion flags mismatch")

# --- Tables, references, citations, terminology ---
if len(re.findall(r"^### Table \d", TXT, re.M)) != 6:
    fails.append("expected 6 tables")
if len(re.findall(r"^- \*\*Figure \d", TXT, re.M)) != 4:
    fails.append("expected 4 figure legends")
if len(re.findall(r"!\[Figure \d\]", TXT)) != 4:
    fails.append("expected 4 embedded figures")
refs_block = TXT.split("## References")[1]
ref_items = re.findall(r"^(\d+)\. ", refs_block, re.M)
if [int(x) for x in ref_items] != list(range(1, 19)):
    fails.append(f"reference numbering mismatch: {ref_items}")
body = TXT.split("## References")[0]
seen = []
for g in re.findall(r"\[(\d+(?:,\d+)*)\]", body):
    for n in [int(x) for x in g.split(",")]:
        if n not in seen:
            seen.append(n)
if seen != list(range(1, 19)):
    fails.append(f"citation first-appearance order mismatch: {seen}")
for author in ["Win KN", "Ichihara G", "Park J"]:
    if author not in refs_block:
        fails.append(f"missing Industrial Health self-citation {author}")
if body.count("burden") > 1:
    fails.append(f"'burden' occurs {body.count('burden')} times in body (should be only the global-estimate sentence)")

print("FAILS:", len(fails))
for f in fails:
    print(" -", f)
if fails:
    raise SystemExit(1)
print("ALL CHECKS PASSED")
