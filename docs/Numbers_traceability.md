# 数字溯源 · 阶段3-Eurostat职业大类 Manuscript_draft_v0.1

> 2026-12-23 ｜ 全部数字来自 `../阶段2-Eurostat职业大类/results_stage2.json`（24 项对账断言全过）与 `occupation_share_panel.csv`，断言脚本 `check_numbers_v01.py`（FAILS 0）。

| 稿件位置 | 数字 | 来源 |
|---|---|---|
| Abstract, §3.2, Table 2A | 2024 全有效 30 国 D_GE4 ISCO7-9 中位 0.7033（0.6646–0.7364），FAT 0.7836（0.7105–0.8070） | results_stage2.json → results.y2024_all_valid |
| Abstract, §3.2, Table 2A | 2024 主样本 D_GE4 n=29 中位 0.7035（0.6646–0.7440），FAT n=18 中位 0.7740（0.7000–0.8026） | results.y2024_main_cov95 |
| §3.2, Table 2A | ISCO1-5 中位 0.2670/0.1589（全有效）、0.2667/0.1533（主样本） | results.y2024_all_valid / y2024_main_cov95 |
| §3.2, Table 2B | 九类 2024 中位份额（D_GE4 / FAT） | results.y2024_category_medians_all_valid |
| §3.2 | 2024 国别两端：D_GE4 NL 0.5031 / IE 0.6050 / HR 0.6129，HU 0.7656 / LU 0.7890 / IS 0.7941，FAT 主样本 AT 0.3789 / FI 0.6250 / CH 0.6444，ES 0.8311 / RO 0.8514 / EL 0.9630 | results.y2024_main_ends |
| §3.1, Table 1 | 面板 515/502（D_GE4）、512/495（FAT），覆盖中位 0.9977/1.0000，≥0.90 88.54%、≥0.95 82.52%/78.91%，UNK 中位 0.17%/0%，b 旗标 71 国年（2011 31 国、2020 28 国、局部 12） | results.coverage、sensitivity_breaks.flag_b_country_years_by_year / flag_b_partial_cy |
| §3.1 | 2024 FAT 九类合计中位 34.0，<20 8 国（CY EE IS LU MT NO SI SK）、<10 4 国（CY IS LU MT），FR 覆盖 0.7192（UNK 28.08%） | results.fat_small_counts_2024、阶段 2 数据字典 §4 |
| §3.3, Table 3 | 2008–2024 年度中位与 n，2011 0.7426（23）、2020 0.7248（28）单列，FAT 2024 0.7740（18）等 | results.by_year |
| §3.3 | 2008/2024 配对：D_GE4 19 国 0.7766→0.7164 差 −0.0652（2 升 17 降），FAT 12 国 0.7847→0.7941 差 −0.0067（5 升 7 降） | results.paired_2008_2024 |
| §3.4, Table 4 | 同国同年 FAT−D_GE4 差：2008 +0.0260（15/20）、2019 +0.0852（18/24）、2024 主样本 +0.0825（20/25）、全有效 30 对 +0.0801（23 对更高），15 个可配年份中位差 0.0260–0.0852、FAT 更高 13–20 对 | results.paired_fat_minus_ge4_by_year，全有效 30 对见阶段 2 `结果.md` §4 与 `results_stage2.json` 断言 |
| §3.5, Table 5A | FAT 门槛 0/5/10/20/50/100 下 n=25/22/21/18/10/6、中位 0.7857/0.7876/0.7857/0.7740/0.8048/0.7942（2024 覆盖≥0.95） | results.sensitivity_fat_min_count_2024_cov95 |
| §3.5, Table 5B | 覆盖门槛 0.80–0.99 下 D_GE4 n/中位与 FAT≥20 n/中位 | results.sensitivity_coverage_threshold_2024 |
| §3.5, Table 5C | 断点与 b 旗标合并样本：D_GE4 374/425/367，中位 0.7232/0.7249/0.7246，FAT 290/328/284，中位 0.7625/0.7651/0.7619 | results.sensitivity_breaks |
| §3.5 | 覆盖比与 ISCO7-9 份额 Spearman 0.2283（502 有效国年），PC 对 NR n=30，中位绝对差 0.0000、最大 0.0001、Spearman 1.0000 | results.coverage_vs_share79_spearman_ge4、sensitivity_pc_vs_nr_2024 |
| §2.1, References #2 | hsw_mi05 更新时间 2026-09-25，31 国，nace_r2=A_C-N，isco88 14 类 | 阶段 1 `_cache/hsw_mi05_NR_all.json`，阶段 1 前置核查简报 |

## 与阶段 1 的更正衔接

- 阶段 1 简报 FAT 小计数写「7 国不足 20 起、九类合计中位 34.5 起」，阶段 2 复算为 8 国与 34.0 起，本稿采用阶段 2 复算值（§3.1、Table 1）。
- 阶段 1 覆盖比合并中位 0.9976 / Q1 0.9781 为 D_GE4 与 FAT 合并值，本稿按分口径报告 D_GE4 0.9977/0.9788 与 FAT 1.0000/0.9747。

## 待核/未纳入项

- 2024 年 FAT 全有效 30 对同国同年差中位 +0.0801（23 对更高）来自阶段 2 `结果.md` §4 与 `build_occupation_panel.py` 的 `paired_2024_n30_med0.0801` 断言，`results_stage2.json` 的 `paired_fat_minus_ge4_by_year` 只存主样本配对，故本稿正文同时给出主样本 25 对 +0.0825 与全有效 30 对 +0.0801。
- 稿件未纳入年龄、性别分层（hsw_mi05 无 age、sex 维度），未计算置信区间（探索性描述，阶段 2 分析计划约定）。

## v0.2 追加溯源（2026-12-23，Gate B 修订）

| 稿件位置 | 数字 | 来源 |
|---|---|---|
| Abstract, §3.3, Table 5A | 2024 主样本 D_GE4 事故份额 0.7035、就业份额 0.2787、比值 2.4495（IQR 2.2616–3.0053，CI 2.2830–2.8218，RO 1.7783 至 LU 5.7282，29/29 大于 1） | results_lfs_ratio.json results.cross_2024_main_ge4 / y2024_main_ge4 / bootstrap.y2024_main_ge4_ratio |
| Abstract, §3.3, Table 5A | 2024 主样本 FAT 事故份额 0.7740、就业份额 0.2611、比值 2.7367（IQR 2.3840–3.3314，CI 2.4069–3.3314，AT 1.5623 至 SE 4.4251，18/18 大于 1） | results_lfs_ratio.json results.cross_2024_main_fat_min20 / y2024_main_fat_min20 / bootstrap.y2024_main_fat_min20_ratio |
| §3.4, Table 5B | 全期主样本 D_GE4 374 国年 31 国比值中位 2.3619（IQR 2.1272–2.8754，CI 2.2044–2.7135，BG 1.7469 至 LU 5.7282，374/374，国家等权 2.4742），事故份额 0.7232、就业份额 0.2975 | results_lfs_ratio.json results.pooled_main_ge4 / cross_pooled_main_ge4 / bootstrap.pooled_main_ge4_ratio |
| §3.4, Table 5B | 全期主样本 FAT 290 国年 27 国比值中位 2.4133（IQR 2.1345–2.8691，CI 2.2495–2.7068，IE 1.0807 至 SE 4.4251，290/290，国家等权 2.4321），事故份额 0.7625、就业份额 0.3091 | results_lfs_ratio.json results.pooled_main_fat_min20 / cross_pooled_main_fat_min20 / bootstrap.pooled_main_fat_min20_ratio |
| §3.3, Table 5C | ISCO1-5 2024 主样本：D_GE4 比值 0.3719（0.3328–0.4596，29/29 小于 1），FAT 0.2379（0.1708–0.2695，18/18 小于 1），就业份额 0.6939 / 0.6805 | results_lfs_ratio.json results.isco15 |
| §3.4, Table 5D | 2008→2024 配对：D_GE4 19 国比值 2.0946→2.3848 差 +0.3288（IQR 0.1235–0.4103，CI 0.1498–0.4103，17 升），事故份额差 −0.0652、就业份额差 −0.0727，FAT 12 国 2.1719→2.5783 差 +0.4467（IQR 0.1251–0.5684，CI 0.1477–0.5797，11 升），事故 −0.0067、就业 −0.0655 | results_lfs_ratio.json results.paired_2008_2024_ge4 / paired_2008_2024_fat / bootstrap.paired_2008_2024_change_ge4 / _fat |
| §3.5, Table 4 | 一致口径（FAT≥20 起）配对差：2024 n=18 +0.0801（14 高 4 低，CI 0.0175–0.1092），全期 273 对 +0.0458（195 高 78 低），年度范围 +0.0131（2009，17 对）至 +0.0801（2024） | bootstrap_share_ci.json paired_by_year_share79_min20 / paired_all_years_share79_min20 / paired_2024_fat_minus_ge4_share79 |
| §3.5 | 比值配对差：2024 n=18 +0.2739（IQR 0.0307–0.3993，14/18 更高），全期 273 对 +0.1386（IQR −0.0265 至 +0.3261，195/273 更高） | results_lfs_ratio.json results.paired_2024_fat_minus_ge4 / paired_country_year_fat_minus_ge4 |
| §3.2, §3.6, Table 2/3/6 | bootstrap 95% CI：2024 D_GE4 0.6748–0.7349、FAT 0.7219–0.8048，全期 D_GE4 0.7001–0.7391、FAT 0.7193–0.7941，配对变化 D_GE4 −0.1181 至 −0.0457、FAT −0.0615 至 0.0595 | bootstrap_share_ci.json，B=2000 seed=20261223 国家整群重抽样 |
| §3.6, Table 6D | 敏感性：TOTAL 就业分母 2.3797/2.4341（最大绝对差 0.2161），剔 b 旗标 365 国年 2.3474 与 283 国年 2.4069，含断点年 425 国年 2.3604 与 328 国年 2.4133，2024 覆盖 0.90/0.95/0.98 的 D_GE4 2.4495/2.4495/2.4264（n 29/29/26）与 FAT 2.7537/2.7367/2.6656（n 19/18/16） | results_lfs_ratio.json results.sensitivity |
| §2.1, §3.1 | LFS 522 国年匹配 ESAW 515 国年，九类合计/TOTAL 就业中位 0.9927（0.9492–0.9995），UK 2020–2024 两表同缺 | lfs_occupation_panel.csv、results_lfs_ratio.json lfs_nine_total_ratio |
| Table S1 | 515 行 × 26 列逐国年计数、覆盖、unknown、flags、就业份额与比值，2024 纳入 D_GE4 29、FAT 18 | Table_S1_country_year_full.csv（bootstrap_share_ci.py 生成） |
