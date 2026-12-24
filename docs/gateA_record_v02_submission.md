# 投稿包与门 A 目检记录 — Eurostat ESAW 职业大类稿 v0.2_submission

- 日期：2026-12-23
- 稿件：`Manuscript_draft_v0.2_submission.md`（v0.2 投稿版，摘要 195 词，18 条文献，6 表，4 图题）
- 投稿包目录：`C:\Users\ThinkBook\Desktop\Industrial Health-Eurostat职业大类\`
- 构建脚本：`_src\round007_eurostat_occupation\build_submission_v02.py`、`convert_round007_pdf.py`、`verify_submission_v02.py`、`check_manuscript_text.py`

## 投稿包内容（14 件）

| 文件 | 说明 |
|---|---|
| `Eurostat_Occupation_IH_Manuscript.docx` | 按 Industrial Health 排版：题名页、非结构摘要 195 词、6 关键词、上标数字引用 1–18、6 表（13 个表对象：Table 1 一个，Table 2 两个 Panel，Table 3 一个，Table 4 一个，Table 5 四个 Panel，Table 6 四个 Panel）、18 条参考文献、4 图题、SUPPORTING INFORMATION（Table S1 与 STROBE checklist） |
| `Eurostat_Occupation_IH_Manuscript.pdf` | Word 导出，30 页 |
| `Eurostat_Occupation_CoverLetter.docx` / `.md` / `.pdf` | 投稿信，数字与摘要一致，含 3 条 Industrial Health 本刊自引与仓库链接 |
| `Eurostat_Occupation_Declaration_of_Competing_Interests.docx` | 利益冲突声明，电子签名已签，`_ops\signatures.md` 已记 Eurostat 职业大类稿 |
| `Eurostat_Occupation_STROBE_checklist.docx` / `.pdf` | STROBE 清单 34 子项 + 汇总表（Reported 33、Partial 0、Pending 0、N/A 1），横向 4 页 |
| `Eurostat_Occupation_Table_S1.docx` / `.pdf` | Table S1，515 国年全表 515 行 × 26 列，横向 A4，表头跨页重复，缩写表头并在表前说明列给出全名对照，8 页 |
| `Figure1.tif`–`Figure4.tif` | 600 dpi RGB LZW TIFF，与阶段 3 figures 一致 |

## 自动核对（verify_submission_v02.py 与 check_manuscript_text.py）

- PDF 30 页，Word 导出无报错。DOCX 13 个表对象（各 Panel 分别成表），0 内嵌图（图作独立 TIF）。摘要 195 词（≤200），6 关键词，引文 18 条，首现顺序 1–18。
- `check_manuscript_text.py`：Introduction 至 Conclusions 正文（含 3 个公式段落与 12 处二级小节标题）与投稿版 md 去空白后逐字符一致，29763 = 29763 字符。6 张表共 108 行（含表头）与 md 逐行逐格一致，0 差异。
- 3 个 LaTeX 公式在排版稿中排为居中的可读表达式，分别是事故份额、就业份额与事故/就业份额比，数值与含义与原式一致：`ISCO7-9 accident share = (ISCO7 + ISCO8 + ISCO9) / (ISCO1 + ... + ISCO9)`、`ISCO7-9 employment share = (LFS OC7 + LFS OC8 + LFS OC9) / (LFS OC1 + ... + LFS OC9)`、`Accident-to-employment share ratio = (ISCO7-9 accident share) / (ISCO7-9 employment share)`。
- 关键数值在 PDF 文本中全部命中：0.7035、0.7740、0.2787、0.2611、2.4495、2.7367、0.7755、0.0801、0.7232、0.7625、0.9977、0.2283、0.2161、0.3719、195、374、290、29、18、515、502、495、DOI 10.2908/HSW_MI05、Table S1、STROBE、仓库链接、三处公式标题。
- 数字 token 对账（按段落与单元格切分）：md 2050 vs docx 2039。md 独有项来自版本说明块（v0.2、23、2026、6、4、1 等）、作者块重排（221116 重复 1 个）、Markdown 图片行与节标题编号。docx 独有 5 个为题名页计数行 references: 18 与支持信息条目 515、31、2008、2024。正文与 6 张表的数字逐项一致。
- 图注正文与表注（含 Table 2、Table 4、Table 5、Table 6 各 Panel 注）按原稿位置随 Panel 排列，未错位。

## 门 A 逐页目检

- 30 页 contact sheet 全览，另以 110 dpi 高清目检 p01 题名页、p05–p06（含 3 个公式）、p24 Table 1、p25 Table 2、p26 Table 3、p27 Table 4、p28 Table 5、p29 Table 6、p30 图注与支持信息。
- 首轮构建中 Table 3 与 Table 5 部分列宽过窄，表头出现 `D_GE 4 n`、`employme nt share`、`Countrie s, n` 等断字。调整列宽后重建并复检 p26 与 p28，表头断字消除，无裁切、无重叠、无乱码。
- STROBE 清单 PDF 4 页 contact sheet 全览，CoverLetter PDF 1 页目检，Table S1 已在上轮完成 13 项断言与 p01/p08 目检。
- 结论：门 A 通过（正文 30/30 页，另 STROBE 4 页与 CoverLetter 1 页）。

## 既有门禁结果（投稿版 v0.2_submission，前轮已核）

- `check_numbers_v02_submission.py` FAILS 0。`writing_check.py` 稿件与 STROBE 均通过。`gate_text.py` FAIL 0 / WARN 0。`writing-gate.py` PASS_WITH_WARN（AI 率 64.4 medium，正文数字未改）。

## 下一步

公开仓库同步 v0.2_submission 与 STROBE 投稿版，随后 ScholarOne（Industrial Health）登录上传投稿包关键件（manuscript、CoverLetter、签名版 Declaration、STROBE、Table S1、Figure1–4.tif），填关键词 6、作者、Step 6 声明项，核对合并 proof 后提交，提交后上锁、记投稿台账、同步看板 T-0086 并在拿到稿号后推飞书一次。
