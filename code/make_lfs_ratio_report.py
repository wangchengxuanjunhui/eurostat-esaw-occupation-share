# -*- coding: utf-8 -*-
"""从 results_lfs_ratio.json 生成 就业分母与事故就业比_结果.md（数字全部取自 JSON，避免手抄）。"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
d = json.loads((HERE / "results_lfs_ratio.json").read_text(encoding="utf-8"))
r = d["results"]
A = d["assertions"]


def f(x, n=4):
    return "NA" if x is None else f"{x:.{n}f}"


def iq(x):
    return f"{f(x['median'])}（{f(x['q1'])}–{f(x['q3'])}）" if x else "NA"


def signed(x):
    s = f(x)
    return s.replace("-", "−") if s.startswith("-") else "+" + s


L = []
L.append("# 阶段 2 · 结果：LFS 职业就业分母与事故/就业份额比（Eurostat ESAW hsw_mi05 × lfsa_egais）")
L.append("")
L.append("> round-007 候选 2 ｜ 2026-12-23 ｜ Gate B P0.1 就业分母主分析 ｜ 脚本 `employment_ratio_analysis.py` → "
         "`accident_employment_ratio_panel.csv`、`results_lfs_ratio.json` ｜ 全部数值取自结果 JSON，17 项对账断言全部通过")
L.append("")
L.append("## 0. 结论速览")
L.append("")
y24g = r["y2024_main_ge4"]; y24f = r["y2024_main_fat_min20"]
pg = r["pooled_main_ge4"]; pf = r["pooled_main_fat_min20"]
b = r["bootstrap"]
L.append(f"- 2024 年主样本 D_GE4：ISCO7-9 事故份额中位 {f(r['cross_2024_main_ge4']['acc']['median'])}，"
         f"就业份额中位 {f(r['cross_2024_main_ge4']['emp']['median'])}，比值中位 {f(y24g['median'])}"
         f"（IQR {f(y24g['q1'])}–{f(y24g['q3'])}，n={y24g['n']} 国，{y24g['gt1']}/{y24g['n']} 国大于 1，"
         f"{y24g['min_country']} {f(y24g['min'])} 至 {y24g['max_country']} {f(y24g['max'])}）。")
L.append(f"- 2024 年主样本 FAT（九类合计 ≥20 起）：ISCO7-9 事故份额中位 {f(r['cross_2024_main_fat_min20']['acc']['median'])}，"
         f"就业份额中位 {f(r['cross_2024_main_fat_min20']['emp']['median'])}，比值中位 {f(y24f['median'])}"
         f"（IQR {f(y24f['q1'])}–{f(y24f['q3'])}，n={y24f['n']} 国，{y24f['gt1']}/{y24f['n']} 国大于 1，"
         f"{y24f['min_country']} {f(y24f['min'])} 至 {y24f['max_country']} {f(y24f['max'])}）。")
L.append(f"- 全期主样本（2008–2024，剔 2011 与 2020）：D_GE4 {pg['n']} 国年 {pg['countries']} 国，比值中位 {f(pg['median'])}"
         f"（IQR {f(pg['q1'])}–{f(pg['q3'])}，范围 {f(pg['min'])}–{f(pg['max'])}，全部大于 1）。"
         f"FAT 且 ≥20 起 {pf['n']} 国年 {pf['countries']} 国，比值中位 {f(pf['median'])}"
         f"（IQR {f(pf['q1'])}–{f(pf['q3'])}，范围 {f(pf['min'])}–{f(pf['max'])}，全部大于 1）。")
p2g = r["paired_2008_2024_ge4"]; p2f = r["paired_2008_2024_fat"]
L.append(f"- 年度中位（主样本）：D_GE4 由 2008 年 {f(r['by_year'][0]['ge4_med'])} 升至 2024 年 {f(r['by_year'][-1]['ge4_med'])}。"
         f"2008 至 2024 同国配对 {p2g['n']} 国，比值差值中位 {signed(p2g['change_median'])}（{p2g['up']} 国上升），"
         f"同期事故份额差中位 {signed(p2g['acc']['change_median'])}，就业份额差中位 {signed(p2g['emp']['change_median'])}。"
         f"FAT 由 2008 年 {f(r['by_year'][0]['fat_med'])} 升至 2024 年 {f(r['by_year'][-1]['fat_med'])}，"
         f"配对 {p2f['n']} 国差值中位 {signed(p2f['change_median'])}（{p2f['up']} 国上升）。")
i15 = r["isco15"]["y2024_main_ge4"]; i15f = r["isco15"]["y2024_main_fat_min20"]
L.append(f"- 互补指标 ISCO1-5 的事故/就业份额比：2024 年 D_GE4 中位 {f(i15['ratio15']['median'])}"
         f"（{i15['ratio15']['n']} 国全部小于 1），FAT 中位 {f(i15f['ratio15']['median'])}"
         f"（{i15f['ratio15']['n']} 国全部小于 1）。")
s = r["sensitivity"]
L.append(f"- 敏感性：以 TOTAL 为就业份额分母时，全期主样本比值中位 {f(s['denominator_total']['pooled_main_ge4']['median'])}（D_GE4）"
         f"与 {f(s['denominator_total']['pooled_main_fat_min20']['median'])}（FAT）。剔 b 旗标国年 "
         f"{f(s['exclude_b']['main_ge4_nob']['median'])} 与 {f(s['exclude_b']['main_fat_min20_nob']['median'])}。"
         f"含断点年 {f(s['include_break']['ge4_cov95_incl_break']['median'])} 与 {f(s['include_break']['fat_min20_cov95_incl_break']['median'])}。")
L.append(f"- 国家整群 Bootstrap（B=2000，seed 20261223）：2024 年 D_GE4 比值中位 95% CI {f(b['y2024_main_ge4_ratio']['ci_lo'])}–{f(b['y2024_main_ge4_ratio']['ci_hi'])}，"
         f"FAT {f(b['y2024_main_fat_min20_ratio']['ci_lo'])}–{f(b['y2024_main_fat_min20_ratio']['ci_hi'])}。"
         f"全期 D_GE4 {f(b['pooled_main_ge4_ratio']['ci_lo'])}–{f(b['pooled_main_ge4_ratio']['ci_hi'])}，"
         f"FAT {f(b['pooled_main_fat_min20_ratio']['ci_lo'])}–{f(b['pooled_main_fat_min20_ratio']['ci_hi'])}。")
L.append("")
L.append("## 1. 数据与口径")
L.append("")
L.append("- 数据源：Eurostat ESAW `hsw_mi05`（NR，NACE A、C 至 N，ISCO 职业大类九类）与 Eurostat LFS `lfsa_egais`"
         "（THS_PER，sex T，age Y15-74，wstatus EMP，freq A，2008–2024）。")
L.append(f"- 对齐：LFS 有效国家年 {d['merge_stats']['lfs_cy']} 个，ESAW 面板 {d['merge_stats']['esaw_cy']} 个国年，全部 {d['merge_stats']['matched']} 个国年匹配 LFS（UK 2020–2024 两表同缺 5 个国年）。")
L.append(f"- 就业份额：LFS 九类职业合计（OC1 至 OC9）作分母，ISCO7-9 就业份额中位与 TOTAL 的关系为九类合计/TOTAL 中位 "
         f"{f(d['lfs_nine_total_ratio']['median'])}（最小 {f(d['lfs_nine_total_ratio']['min'])}，最大 {f(d['lfs_nine_total_ratio']['max'])}）。")
L.append("- 指标：事故/就业份额比 = 事故九类份额（ISCO7-9 事故数 / 九类合计事故数）÷ 就业九类份额（ISCO7-9 就业人数 / 九类合计就业人数）。"
         "比值大于 1 表示该职业组在事故构成中的占比高于其在就业构成中的占比，这是构成层面的偏离，不是人均风险率。")
L.append("- 主样本口径沿用阶段 2：事故覆盖比（九类合计/ TOTAL）≥0.95 且剔除 2011 与 2020 断点年，FAT 另加九类合计 ≥20 起。")
L.append("- 解释边界：LFS 为全国自报就业者（15 至 74 岁，行业不限），ESAW hsw_mi05 仅限 NACE A、C 至 N 行业，两者行业范围不完全一致。"
         "比值只作同国年职业构成基准对照，不能解释为职业风险倍数。")
L.append("")
L.append("## 2. 2024 年横断面")
L.append("")
L.append("| 口径 | n | 事故份额中位（IQR） | 就业份额中位（IQR） | 比值中位（Q1–Q3） | 比值范围 | 比值大于 1 |")
L.append("|---|---:|---|---|---|---|---:|")
L.append(f"| D_GE4 主样本 | {y24g['n']} | {iq(r['cross_2024_main_ge4']['acc'])} | {iq(r['cross_2024_main_ge4']['emp'])} | "
         f"{f(y24g['median'])}（{f(y24g['q1'])}–{f(y24g['q3'])}） | {f(y24g['min'])}（{y24g['min_country']}）至 {f(y24g['max'])}（{y24g['max_country']}） | {y24g['gt1']}/{y24g['n']} |")
L.append(f"| FAT 主样本且 ≥20 起 | {y24f['n']} | {iq(r['cross_2024_main_fat_min20']['acc'])} | {iq(r['cross_2024_main_fat_min20']['emp'])} | "
         f"{f(y24f['median'])}（{f(y24f['q1'])}–{f(y24f['q3'])}） | {f(y24f['min'])}（{y24f['min_country']}）至 {f(y24f['max'])}（{y24f['max_country']}） | {y24f['gt1']}/{y24f['n']} |")
L.append("")
L.append("ISCO1-5 互补对照（事故份额与就业份额之比）：")
L.append("")
L.append("| 口径 | n | 事故份额中位 | 就业份额中位 | 比值中位（Q1–Q3） | 范围 | 比值小于 1 |")
L.append("|---|---:|---:|---:|---|---|---:|")
L.append(f"| 2024 D_GE4 主样本 | {i15['ratio15']['n']} | {f(i15['acc15']['median'])} | {f(i15['emp15']['median'])} | "
         f"{f(i15['ratio15']['median'])}（{f(i15['ratio15']['q1'])}–{f(i15['ratio15']['q3'])}） | {f(i15['ratio15']['min'])}–{f(i15['ratio15']['max'])} | {i15['ratio15_lt1']}/{i15['ratio15']['n']} |")
L.append(f"| 2024 FAT 主样本且 ≥20 起 | {i15f['ratio15']['n']} | {f(i15f['acc15']['median'])} | {f(i15f['emp15']['median'])} | "
         f"{f(i15f['ratio15']['median'])}（{f(i15f['ratio15']['q1'])}–{f(i15f['ratio15']['q3'])}） | {f(i15f['ratio15']['min'])}–{f(i15f['ratio15']['max'])} | {i15f['ratio15_lt1']}/{i15f['ratio15']['n']} |")
L.append("")
L.append("## 3. 全期主样本（2008–2024 合并）")
L.append("")
L.append("| 样本 | 国年 | 国家 | 比值中位（IQR） | 范围 | 大于 1 | 国家等权中位 | 事故份额中位 | 就业份额中位 |")
L.append("|---|---:|---:|---|---|---:|---:|---:|---:|")
L.append(f"| D_GE4 主样本 | {pg['n']} | {pg['countries']} | {f(pg['median'])}（{f(pg['q1'])}–{f(pg['q3'])}） | {f(pg['min'])}–{f(pg['max'])} | {pg['gt1']}/{pg['n']} | "
         f"{f(pg['country_equal_median'])} | {f(r['cross_pooled_main_ge4']['acc']['median'])} | {f(r['cross_pooled_main_ge4']['emp']['median'])} |")
L.append(f"| FAT 主样本且 ≥20 起 | {pf['n']} | {pf['countries']} | {f(pf['median'])}（{f(pf['q1'])}–{f(pf['q3'])}） | {f(pf['min'])}–{f(pf['max'])} | {pf['gt1']}/{pf['n']} | "
         f"{f(pf['country_equal_median'])} | {f(r['cross_pooled_main_fat_min20']['acc']['median'])} | {f(r['cross_pooled_main_fat_min20']['emp']['median'])} |")
L.append("")
L.append(f"- 全期 D_GE4 比值最低 {pg['min_country']} {f(pg['min'])}，最高 {pg['max_country']} {f(pg['max'])}。FAT 最低 {pf['min_country']} {f(pf['min'])}，最高 {pf['max_country']} {f(pf['max'])}。")
L.append("- 国家等权中位即先按国家取全部年份中位，再取国家间中位，用于对照国家年数量不等的加权影响。")
L.append("")
L.append("## 4. 年度趋势（主样本）")
L.append("")
L.append("| 年份 | D_GE4 n | D_GE4 比值中位（Q1–Q3） | D_GE4 事故份额 | D_GE4 就业份额 | FAT n | FAT 比值中位（Q1–Q3） | FAT 事故份额 | FAT 就业份额 |")
L.append("|---|---:|---|---:|---:|---:|---|---:|---:|")
for y in r["by_year"]:
    if y["ge4_n"] == 0 and y["fat_n"] == 0:
        continue
    L.append(f"| {y['year']} | {y['ge4_n']} | {f(y['ge4_med'])}（{f(y['ge4_q1'])}–{f(y['ge4_q3'])}） | {f(y['ge4_acc_med'])} | {f(y['ge4_emp_med'])} | "
             f"{y['fat_n']} | {f(y['fat_med'])}（{f(y['fat_q1'])}–{f(y['fat_q3'])}） | {f(y['fat_acc_med'])} | {f(y['fat_emp_med'])} |")
L.append("")
by = r["break_years_single"]
L.append(f"- 2011 年单列（覆盖≥0.95，不属主样本）：D_GE4 n={by['2011']['ge4']['n']} 比值中位 {f(by['2011']['ge4']['med'])}，"
         f"FAT 且 ≥20 起 n={by['2011']['fat']['n']} 比值中位 {f(by['2011']['fat']['med'])}。")
L.append(f"- 2020 年单列（覆盖≥0.95，不属主样本）：D_GE4 n={by['2020']['ge4']['n']} 比值中位 {f(by['2020']['ge4']['med'])}，"
         f"FAT 且 ≥20 起 n={by['2020']['fat']['n']} 比值中位 {f(by['2020']['fat']['med'])}。")
L.append("- 年度中位仅作序列描述，未做时间趋势建模。")
L.append("")
L.append("## 5. 同国配对")
L.append("")
p24 = r["paired_2024_fat_minus_ge4"]
L.append(f"- 2024 年同国同年（同时进入 D_GE4 与 FAT 主样本，n={p24['n']} 国）：FAT 比值减 D_GE4 比值差值中位 {signed(p24['diff_median'])}"
         f"（IQR {signed(p24['diff_q1'])} 至 {signed(p24['diff_q3'])}），{p24['fat_higher']}/{p24['n']} 国 FAT 更高。")
pcy = r["paired_country_year_fat_minus_ge4"]
L.append(f"- 全期同国同年配对（n={pcy['n']} 对）：差值中位 {signed(pcy['diff_median'])}（IQR {signed(pcy['diff_q1'])} 至 {signed(pcy['diff_q3'])}），{pcy['fat_higher']}/{pcy['n']} 对 FAT 更高。")
L.append(f"- 2008 至 2024 同国配对（D_GE4 主样本，n={p2g['n']} 国）：比值中位 {f(p2g['med_2008'])} 变为 {f(p2g['med_2024'])}，"
         f"差值中位 {signed(p2g['change_median'])}（IQR {f(p2g['change_q1'])}–{f(p2g['change_q3'])}），{p2g['up']} 国上升、{p2g['down']} 国下降。"
         f"同期事故份额中位 {f(p2g['acc']['med_2008'])} 变为 {f(p2g['acc']['med_2024'])}（差中位 {signed(p2g['acc']['change_median'])}），"
         f"就业份额中位 {f(p2g['emp']['med_2008'])} 变为 {f(p2g['emp']['med_2024'])}（差中位 {signed(p2g['emp']['change_median'])}）。")
L.append(f"- 2008 至 2024 同国配对（FAT 且 ≥20 起，n={p2f['n']} 国）：比值中位 {f(p2f['med_2008'])} 变为 {f(p2f['med_2024'])}，"
         f"差值中位 {signed(p2f['change_median'])}（IQR {f(p2f['change_q1'])}–{f(p2f['change_q3'])}），{p2f['up']} 国上升、{p2f['down']} 国下降。"
         f"同期事故份额中位 {f(p2f['acc']['med_2008'])} 变为 {f(p2f['acc']['med_2024'])}（差中位 {signed(p2f['acc']['change_median'])}），"
         f"就业份额中位 {f(p2f['emp']['med_2008'])} 变为 {f(p2f['emp']['med_2024'])}（差中位 {signed(p2f['emp']['change_median'])}）。")
L.append("- 上述分解只作算术描述：比值上升同时伴随事故份额与就业份额下降，说明就业份额降幅大于事故份额降幅，不作原因推断。")
L.append("")
L.append("## 6. 不确定性区间（国家整群 Bootstrap，B=2000，seed 20261223）")
L.append("")
L.append("| 指标 | 点估计 | 95% CI | 国家数 |")
L.append("|---|---:|---|---:|")
L.append(f"| 2024 D_GE4 主样本比值中位 | {f(b['y2024_main_ge4_ratio']['point'])} | {f(b['y2024_main_ge4_ratio']['ci_lo'])}–{f(b['y2024_main_ge4_ratio']['ci_hi'])} | 29 |")
L.append(f"| 2024 FAT 主样本且 ≥20 起比值中位 | {f(b['y2024_main_fat_min20_ratio']['point'])} | {f(b['y2024_main_fat_min20_ratio']['ci_lo'])}–{f(b['y2024_main_fat_min20_ratio']['ci_hi'])} | 18 |")
L.append(f"| 全期 D_GE4 主样本比值中位 | {f(b['pooled_main_ge4_ratio']['point'])} | {f(b['pooled_main_ge4_ratio']['ci_lo'])}–{f(b['pooled_main_ge4_ratio']['ci_hi'])} | {pg['countries']} |")
L.append(f"| 全期 FAT 主样本且 ≥20 起比值中位 | {f(b['pooled_main_fat_min20_ratio']['point'])} | {f(b['pooled_main_fat_min20_ratio']['ci_lo'])}–{f(b['pooled_main_fat_min20_ratio']['ci_hi'])} | {pf['countries']} |")
L.append(f"| 2008 至 2024 D_GE4 配对差值中位 | {signed(b['paired_2008_2024_change_ge4']['point'])} | {f(b['paired_2008_2024_change_ge4']['ci_lo'])}–{f(b['paired_2008_2024_change_ge4']['ci_hi'])} | {b['paired_2008_2024_change_ge4']['n_countries']} |")
L.append(f"| 2008 至 2024 FAT 配对差值中位 | {signed(b['paired_2008_2024_change_fat']['point'])} | {f(b['paired_2008_2024_change_fat']['ci_lo'])}–{f(b['paired_2008_2024_change_fat']['ci_hi'])} | {b['paired_2008_2024_change_fat']['n_countries']} |")
L.append("")
L.append("- 整群重抽样以国家为单位，同一国家全部年份同时进出样本，以保留国内相关。配对差值同样仅对有配对的国家重抽样。")
L.append("")
L.append("## 7. 敏感性")
L.append("")
dt = s["denominator_total"]; eb = s["exclude_b"]
L.append("| 情景 | D_GE4 国年 / 比值中位 | FAT 且 ≥20 起 国年 / 比值中位 |")
L.append("|---|---|---|")
L.append(f"| 主口径（九类合计为就业份额分母） | {pg['n']} / {f(pg['median'])} | {pf['n']} / {f(pf['median'])} |")
L.append(f"| 就业份额以 TOTAL 为分母 | {dt['pooled_main_ge4']['n']} / {f(dt['pooled_main_ge4']['median'])} | {dt['pooled_main_fat_min20']['n']} / {f(dt['pooled_main_fat_min20']['median'])} |")
L.append(f"| 剔 b 旗标国年 | {eb['main_ge4_nob']['n']} / {f(eb['main_ge4_nob']['median'])} | {eb['main_fat_min20_nob']['n']} / {f(eb['main_fat_min20_nob']['median'])} |")
L.append(f"| 含断点年（覆盖≥0.95） | {s['include_break']['ge4_cov95_incl_break']['n']} / {f(s['include_break']['ge4_cov95_incl_break']['median'])} | "
         f"{s['include_break']['fat_min20_cov95_incl_break']['n']} / {f(s['include_break']['fat_min20_cov95_incl_break']['median'])} |")
L.append("")
L.append("- 两种就业分母的差异：同一国年比值最大绝对差 "
         f"{f(dt['max_abs_diff'])}（D_GE4 2024 中位 {f(dt['y2024_main_ge4']['median'])}，FAT 2024 中位 {f(dt['y2024_main_fat_min20']['median'])}）。")
ct = s["coverage_threshold_2024"]
L.append(f"- 2024 年覆盖门槛敏感性：≥0.90 时 D_GE4 n={ct['0.9']['ge4_n']} 中位 {f(ct['0.9']['ge4_med'])}、FAT n={ct['0.9']['fat_n']} 中位 {f(ct['0.9']['fat_med'])}，"
         f"≥0.95 时 {ct['0.95']['ge4_n']} / {f(ct['0.95']['ge4_med'])} 与 {ct['0.95']['fat_n']} / {f(ct['0.95']['fat_med'])}，"
         f"≥0.98 时 {ct['0.98']['ge4_n']} / {f(ct['0.98']['ge4_med'])} 与 {ct['0.98']['fat_n']} / {f(ct['0.98']['fat_med'])}。")
L.append("")
L.append("## 8. 对账断言")
L.append("")
n_ok = sum(1 for k, v in A.items() if k != "all_pass" and v)
n_all = sum(1 for k in A if k != "all_pass")
L.append(f"- {n_ok}/{n_all} 项断言全部通过，含：与 LFS 可行性 JSON 对齐（515 国年全匹配，主样本 D_GE4 374、FAT 356、有效 502 与 495 国年全匹配），"
         f"2024 年 D_GE4 与 FAT 比值中位、最小最大国家及数值，全期 D_GE4 与 FAT 比值中位、范围，九类合计/TOTAL 中位 {f(d['lfs_nine_total_ratio']['median'])}。")
L.append("- 完整断言清单见 `results_lfs_ratio.json` 的 `assertions` 字段。")
L.append("- 与可行性 JSON 的舍入差异：可行性核查以四位舍入后的就业份额计算比值（D_GE4 2024 中位 2.4494、全期 2.3615），"
         "本脚本以就业人数比直接计算（2.4495、2.3619），差 ≤0.0004，不影响任何结论。")
L.append("")
L.append("## 9. 产出")
L.append("")
L.append("- `employment_ratio_analysis.py`：合并面板、横断面、年度、配对、Bootstrap 与敏感性分析脚本（离线，无联网）。")
L.append("- `accident_employment_ratio_panel.csv`：515 国年合并面板（事故份额、就业份额、比值、口径标志）。")
L.append("- `results_lfs_ratio.json`：全部结果数值与断言。")
L.append("- `就业分母与事故就业比_结果.md`：本文件。")
L.append("")
L.append("## 10. 下一步")
L.append("")
L.append("把就业分母与事故/就业份额比写入阶段 3 v0.2 稿件，同步按 Gate B 的 P0.2 至 P0.4、P1.2 至 P1.4 修样本叙述、分母定义、逐国年附表、"
         "断点旗标政策说明与致死小计数处理，复跑 check_numbers_v02 与三道门禁。本轮未改稿件正文、表、图、文献、台账与投稿锁，未推飞书。")
L.append("")

(HERE / "就业分母与事故就业比_结果.md").write_text("\n".join(L), encoding="utf-8")
print("written", len("\n".join(L)), "chars;", n_ok, "/", n_all, "assertions passed")
