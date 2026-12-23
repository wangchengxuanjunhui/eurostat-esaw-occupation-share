# 门禁核验 v0.2 — Eurostat ESAW 按 ISCO 职业大类的事故份额（hsw_mi05）

- 日期：2026-12-23
- 对象：`Manuscript_draft_v0.2.md`（Industrial Health 格式修订稿，基于 v0.1 + Gate B P0/P1 修订）

| 检查 | 命令 | 结果 |
|---|---|---|
| 数字与引文断言 | `python check_numbers_v02.py` | FAILS 0，摘要 195 词（≤200），6 张表、4 条图注、4 个内嵌图，18 条文献，引文首现顺序 1–18 连续，Industrial Health 自引 3 条，阶段 2、LFS 比值与 bootstrap JSON 全部关键数值命中，Table S1（515×26，2024 纳入旗标 29/18）核对通过 |
| 中文写作规范 | `python _ops/scripts/writing_check.py Manuscript_draft_v0.2.md` | 通过，引号 0、破折号 0、分号 0、省略号 0、AI 腔词无 |
| 投稿机械门禁 | `python ~/.dsh/skills/submission-gate/scripts/gate_text.py Manuscript_draft_v0.2.md` | FAIL 0 / WARN 0，可交付，7 条口径清单与 `results_stage2.json`、`results_lfs_ratio.json`、`share_bootstrap_ci.json` 一致 |
| 写作门禁 | `python ~/.dsh/tools/writing-gate/writing-gate.py Manuscript_draft_v0.2.md` | PASS_WITH_WARN，AI 率 64.3 medium（>60 警戒，<75 阻断），0 AI 腔命中，1 处防御性提示（边界表述，人工复核保留），下一步语言润色 |
| 阶段 2 对账 | `results_stage2.json`、`results_lfs_ratio.json` | 阶段 2 24 项断言全过，LFS 比值 17 项断言全过（515 国年全匹配，主样本 374/290 全匹配） |
| 附表 | `Table_S1_country_year_full.csv` | 515 行 × 26 列，覆盖计数、覆盖率、unknown 份额、valid/main 旗标、2024 纳入旗标、LFS 就业份额与比值 |

## Gate B 覆盖检查

- P0.1 就业分母与事故/就业份额比：已入摘要、§1、§2.1、§3.3、§3.4、§3.6、§4、Table 5、Table 6 Panel D。
- P0.2 样本构成与分析单元：已入标题框架说明、摘要、§2.2、§2.4、§3.1、Table 1 与 Table S1。
- P0.3 分母与 PC 表述：§2.1、§3.6、Table 6 注已明确九类与 total 两种分母，PC 仅一致性核对。
- P0.4 逐国年附表：`Table_S1_country_year_full.csv`。
- P1.1 不确定性：国家整群 bootstrap 95% CI 已入摘要、§3.2、§3.3、§3.5、§3.6、Tables 2/3/5/6。
- P1.2 覆盖率、unknown 与断点政策：§2.2、§3.1、§3.6。
- P1.3 就业构成对照：主分析 Table 5，行业结构限制见 §2.1、§4、Limitations。
- P1.4 致死小计数：§2.4、§3.1、§3.2、§4、Table 6 Panel A。

## 本轮未做 / 下一步

- writing-gate AI 率 64.3 语言润色（待下一轮，不阻断）
- STROBE 清单 v0.2、公开仓库同步 v0.2、`Manuscript_draft_v0.2_submission.md`、Table S1 转 Word
- Industrial Health 排版 review copy、Cover Letter、门 A 逐页目检与投稿
