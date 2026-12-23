# Revision notes v0.1 → v0.2 — Eurostat ESAW 按 ISCO 职业大类的事故份额（hsw_mi05）

- 日期：2026-12-23
- 依据：`对抗自审_v01.md`（Gate B，deepseek-v4-pro，Major revision）P0.1–P0.4、P1.1–P1.4 与 P2 可执行项
- 产出：`Manuscript_draft_v0.2.md`（v0.1 原样保留），阶段 2 新增 `bootstrap_share_ci.py`、`share_bootstrap_ci.json`（阶段 3 目录），`Table_S1_country_year_full.csv`

## 逐项回应

| Gate B 项 | 处理 |
|---|---|
| P0.1 缺就业/职业分母 | 新增 Eurostat LFS `lfsa_egais`（THS_PER，sex T，age Y15-74，wstatus EMP，2008–2024）同国年就业份额面板。515 个 ESAW 国年 100% 匹配 LFS，2024 主样本 D_GE4 29 国事故份额中位 0.7035、就业份额 0.2787、事故/就业份额比中位 2.4495（IQR 2.2616–3.0053，29/29 大于 1），FAT ≥20 起 18 国 0.7740 / 0.2611 / 2.7367（2.3840–3.3314，18/18 大于 1）。全期 D_GE4 374 国年 2.3619（2.2044–2.7135），FAT 290 国年 2.4133（2.2495–2.7068）。全文统一说明比值为构成基准、不是人均风险率，新增 Table 5（四面板）、Table 6 Panel D 与 §3.3、§3.4、§3.6、§4 对应文字。 |
| P0.2 样本构成与分析单元 | 标题保留 31 国为数据覆盖框架，摘要明确 2024 主样本 D_GE4 29 国、FAT 18 国，§2.2、§2.4、§3.1、Table 1 同步，新增 `Table_S1_country_year_full.csv`（515 行 × 26 列）逐国年给出计数、覆盖比、unknown 份额、valid/main 标志、2024 纳入旗标、就业份额与比值。 |
| P0.3 分母与 PC 一致性表述 | §2.1 明确主份额分母为九类合计，Eurostat PC 分母为含 unknown 的 total accidents，PC 仅作一致性核对（2024 30 国中位绝对差 0.0000、最大 0.0001、Spearman 1.0000），不得混同。§3.6 与 Table 6 注重申。 |
| P0.4 逐国份额与计数附表 | `Table_S1_country_year_full.csv` 已产出并在 §2.2、§3.1、Table 1 注引用，投稿时转 Word 附表。 |
| P1.1 中位数不确定性 | 新增国家整群 bootstrap（B=2000，seed=20261223）95% CI。2024 主样本 D_GE4 份额中位 0.6748–0.7349、FAT 0.7219–0.8048，全期 D_GE4 0.7001–0.7391、FAT 0.7193–0.7941，比值 CI 见 Table 5（2.2830–2.8218、2.4069–3.3314、2.2044–2.7135、2.2495–2.7068），配对差与 2008→2024 变化 CI 均已报告。 |
| P1.2 覆盖率、unknown 份额与断点政策 | §3.1 正文报告 D_GE4 覆盖中位 0.9977（<0.95 占 17.48%）、FAT 1.0000、unknown 中位 0.17%/0%、法国 2024 覆盖 0.7192（unknown 28.08%），§2.2 说明 2011（31 国 1,302 格）与 2020（28 国 1,176 格）为全表断点年而排除，12 个局部 b 旗标国年保留并做剔除全部 71 个 b 旗标国年的敏感性（D_GE4 0.7246 vs 0.7232，FAT 0.7619 vs 0.7625，比值 2.3474 / 2.4069）。 |
| P1.3 职业就业构成与行业结构 | 职业就业构成已作为主分析（P0.1），行业结构不可按 ISCO 拆解，已在 §2.1、§4、Limitations 明写 LFS 全行业 vs ESAW NACE A、C–N 不匹配及不自洽风险。 |
| P1.4 致死小计数 | §2.4、§3.1、§3.2、§4 明确 2024 年 8 国 <20 起、4 国 <10 起，FAT 国别极值仅限 ≥20 起主样本，不作低于门槛国别排名，Table 6 Panel A 给 0–100 起门槛敏感性（中位 0.7740–0.8048）。 |
| P2.1 实图 | 正文 Figure legends 后嵌入 Figure1–4 相对路径图件（`figures/Figure1.png` 等）。 |
| P2.2 外推限制 | §4 与 Limitations 保留并强化 NACE A、C–N 与九大类外推限制。 |
| P2.3 公开仓库 | 待投稿版本前执行（本版仅草稿，未改投稿锁与台账）。 |
| P2.4 术语 | 摘要、结果、讨论、结论统一使用 recorded accidents/injuries 与 composition，"burden" 仅保留在引言引用全球疾病负担估计的一句。 |
| P2.5 TOTAL 严重度 | 未新增 TOTAL 主分析，已在 §4 局限第七条明列未单独分析。 |

## 同时修正的 v0.1 内部口径问题（非 Gate B 提出）

- v0.1 Table 4 注称配对要求 FAT ≥20 起，但原 `results_stage2.json` 的 `paired_fat_minus_ge4_by_year` 实际按 FAT 覆盖≥0.95（无 ≥20 起门槛）计算，2024 为 25 对（+0.0825，20 对更高）。v0.2 按表注所述一致口径（D_GE4 主样本且 FAT≥20 起）重算为 15 个年份、2024 年 18 对（+0.0801，14 对更高），全期 273 对（+0.0458，195 对更高），原 25 对口径不再作为主报告，30 个全有效国年 2024 差 +0.0801（23 对更高）仅作对照保留在 Table 4 注。该修正已写入 `bootstrap_share_ci.json`（`paired_by_year_share79_min20`、`paired_all_years_share79_min20`）。
- 新增参考文献编号重排：LFS 官方数据集为第 8 条，原文献 8–16 顺延为 9–17，STROBE 仍为 18，引文首现顺序 1–18 连续，Industrial Health 本刊自引 3 条（Win 2021、Ichihara 2019、Park 2026）。
- 摘要由 188 词调整为 195 词（≤200），纳入 2024 主样本 29/18 国与就业份额比值。
- 新增结果未引入新 DOI 文献，LFS 为 Eurostat 官方数据库（无 DOI，给官方 databrowser 链接）。

## 未完成（下一步）

- STROBE 清单 v0.2、公开仓库更新至 v0.2、`Manuscript_draft_v0.2_submission.md`（作者块与全部声明）、Table S1 转 Word、Industrial Health 排版 review copy、门 A 逐页目检后投稿。
- writing-gate 为 PASS_WITH_WARN（AI 率 64.3，高于 60 警戒），下一步语言润色降告警。
