# 门禁核验 v0.2_submission — Eurostat ESAW 按 ISCO 职业大类的事故份额（hsw_mi05）

- 日期：2026-12-23
- 对象：`Manuscript_draft_v0.2_submission.md`（投稿版，400 行）与 `STROBE_checklist_v0.2_submission.md`
- 生成脚本：`_src/round007_eurostat_occupation/make_submission_v02.py`
- 对照：`Manuscript_draft_v0.2.md`（398 行，保留，未改）

## 相对 v0.2 的改动范围（脚本断言）

- 仅版本头 1 行、作者块/通讯 L7–L11、DECLARATIONS L167–175 三处；Abstract→Conclusions 与 Tables→References 两段逐字节一致（assert 通过）。
- 正文数字 token 971 个顺序完全一致；引文 34 处、首现顺序 1–18、文献 18 条、关键词 6 个、摘要 195 词均未变。
- 占位符 0（`[To be confirmed]`、`[To be completed`、`internal review draft`、`will be deposited`、`to be finalised` 均无）。
- 作者块：Chengxuan WANG1)，School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China；通讯 16263597@cumt.edu.cn，ORCID 0009-0002-9609-2968。
- 数据可得性写入公开仓库 https://github.com/wangchengxuanjunhui/eurostat-esaw-occupation-share ，标注 Eurostat ESAW `hsw_mi05`（DOI 10.2908/HSW_MI05）与 LFS `lfsa_egais` 及 `docs/api_queries.md`。

## 门禁结果

| 检查 | 命令 | 结果 |
|---|---|---|
| 数字、措辞与引文断言 | `python check_numbers_v02_submission.py` | FAILS 0；摘要 195 词；引文首现 1–18；Industrial Health 本刊自引 3 条（Win 2021、Ichihara 2019、Park 2026）；Table S1（515×26，2024 纳入旗标 29/18）核对通过 |
| 中文写作规范（稿件） | `python _ops/scripts/writing_check.py Manuscript_draft_v0.2_submission.md` | 通过：字数 49379，引号 0、破折号 0、分号 0、省略号 0、AI 腔词无 |
| 中文写作规范（STROBE） | `python _ops/scripts/writing_check.py STROBE_checklist_v0.2_submission.md` | 通过：字数 10258，引号 0、破折号 0、分号 0、省略号 0、AI 腔词无 |
| 投稿机械门禁 | `gate_text.py Manuscript_draft_v0.2_submission.md` | 可交付：FAIL 0 / WARN 0 |
| 写作门禁 | `writing-gate.py Manuscript_draft_v0.2_submission.md` | PASS_WITH_WARN；AI 率 64.4（medium，警戒 60，阻断 75），0 AI 腔命中，1 处防御性提示（边界表述，人工复核保留），待语言润色 |

## STROBE 投稿版

- 新建 `STROBE_checklist_v0.2_submission.md`：对照 `Manuscript_draft_v0.2_submission.md`（400 行）；第 22 项资金与其余声明由 Pending 改为 Reported；汇总 Reported 33 / Partial 0 / Pending 0 / N/A 1（共 34 子项）。

## 备注

- 本轮只新增投稿版稿件、STROBE 投稿版、`check_numbers_v02_submission.py` 与本核验文件；未改 v0.2 原稿、Table S1、图件、数据、台账与投稿锁，未推飞书。
- 下一步：公开仓库同步 v0.2_submission 与 STROBE 投稿版；Table S1 转 Word 附表、Industrial Health 排版 review copy 与 Cover Letter、writing-gate 润色、门 A 逐页目检后投稿。
