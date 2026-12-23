# 阶段 2 · 数据字典：Eurostat ESAW 按 ISCO 职业大类的事故份额面板（2008–2024）

> 2026-12-23 ｜ round-007 候选 2 ｜ 离线构建自阶段 1 缓存 `../阶段1-Eurostat职业大类/_cache/hsw_mi05_NR_all.json`、`hsw_mi05_PC_2024.json`（只读 Eurostat dissemination API 原始响应）
> 脚本：`build_occupation_panel.py` → `occupation_share_panel.csv`、`results_stage2.json`

## 1. 数据来源与口径

- 主数据集：Eurostat ESAW `hsw_mi05`，标题 "Accidents at work by ISCO (NACE Rev. 2 activity A, C-N)"，DOI 10.2908/HSW_MI05，官方更新时间 2026-09-25。
- 筛选：`unit=NR`，`nace_r2=A_C-N`（仅此一个口径），`isco88` 取 14 类（TOTAL、ISCO1-5、ISCO7-9、ISCO1–ISCO9、ISCO0、UNK），`severity` 取 `TOTAL`、`D_GE4`、`FAT`，`geo` 保留两字母国家代码，`time` 为 2008–2024。
- `D_GE4`：非致死事故（事故后至少 4 个完整日历日缺勤）官方计数。`FAT`：致死事故（事故后 1 年内死亡）。`TOTAL`：全部事故。
- 维度限制：无 age、无 sex 维度，不能做年龄或性别分层，只按 ISCO 职业大类与 severity 展开。
- 份额一律由 NR 计数自算。`unit=PC` 的分母是 TOTAL（含 UNK），2024 年 30 国 ISCO7-9 的 PC 值与 ISCO7-9/TOTAL 完全一致（最大绝对差 0.0001，Spearman 1.0000）。PC 只作交叉核对，不进入主指标。
- 主指标：ISCO7-9（体力类职业）份额 =（ISCO7 + ISCO8 + ISCO9）/ 九类合计。次要指标：ISCO1-5（非体力类职业）份额 = ISCO1-5 / 九类合计，以及九个 ISCO 类别的各自份额。

## 2. 面板规模

- `occupation_share_panel.csv`：31 国 × 17 年（2008–2024）共 515 个国年。其中 D_GE4 有 TOTAL 的 515 个国年，九类合计大于 0 可算份额的 502 个。FAT 有 TOTAL 的 512 个国年，九类合计大于 0 的 495 个。
- D_GE4 有 13 个国年 TOTAL 大于 0 但九类合计为 0（该年全部计数计入 UNK），为 FI 2008、2009、2010、2012，IS 2014–2019，LU 2012–2014。FAT 有 17 个此类国年，为 BE 2012，FI 2008、2009、2010、2012，IS 2014–2019，LU 2012–2014，NL 2008、2009、2010。这些国年 `cov_*` 记 0，`valid_*` 记 0，不参与份额计算。
- 覆盖国家：AT BE BG CH CY CZ DE DK EE EL ES FI FR HR HU IE IS IT LT LU LV MT NL NO PL PT RO SE SI SK UK。
- `results_stage2.json` 的 `results` 存主分析、门槛敏感性、断点年份单列与 PC 对照，`assertions` 存与阶段 1 对账的 24 项断言，全部通过。

## 3. 字段说明（occupation_share_panel.csv）

| 字段 | 类型 | 说明 |
|---|---|---|
| geo | 字符 | 两字母国家代码 |
| year | 整数 | 年份，2008–2024 |
| flag_b | 0/1 | 该国年任一 severity 单元格带 `b`（时间序列断点）旗标 |
| flag_b_full | 0/1 | `flag_b=1` 且年份为 2011 或 2020（全表级断点） |
| flag_b_partial | 0/1 | `flag_b=1` 且年份不是 2011 或 2020（局部断点） |
| nine_ge4 | 数值 | D_GE4 的九类计数合计（ISCO1–ISCO9） |
| total_ge4 | 数值 | D_GE4 的 TOTAL 计数 |
| unk_ge4 | 数值 | D_GE4 的 UNK 计数 |
| cov_ge4 | 数值 | D_GE4 覆盖比 `nine_ge4 / total_ge4`，`total_ge4` 缺失或为 0 时为空 |
| unk_share_ge4 | 数值 | D_GE4 的 UNK 占 TOTAL 份额 |
| share79_ge4 | 数值 | D_GE4 的 ISCO7-9 占九类合计份额 |
| share15_ge4 | 数值 | D_GE4 的 ISCO1-5 占九类合计份额 |
| share_ISCO1_ge4 等 9 个 | 数值 | D_GE4 九个职业类别各自占九类合计份额 |
| valid_ge4 | 0/1 | `nine_ge4` 大于 0 |
| main_ge4 | 0/1 | 主样本 D_GE4：`valid_ge4=1`、`cov_ge4≥0.95`、年份不在 2011 与 2020 |
| main_ge4_strict | 0/1 | 在 `main_ge4=1` 基础上再要求 `flag_b=0` |
| nine_fat | 数值 | FAT 的九类计数合计 |
| total_fat | 数值 | FAT 的 TOTAL 计数 |
| unk_fat | 数值 | FAT 的 UNK 计数 |
| cov_fat | 数值 | FAT 覆盖比 `nine_fat / total_fat`，`total_fat` 缺失或为 0 时为空 |
| unk_share_fat | 数值 | FAT 的 UNK 占 TOTAL 份额 |
| share79_fat | 数值 | FAT 的 ISCO7-9 占九类合计份额 |
| share15_fat | 数值 | FAT 的 ISCO1-5 占九类合计份额 |
| share_ISCO1_fat 等 9 个 | 数值 | FAT 九个职业类别各自占九类合计份额 |
| valid_fat | 0/1 | `nine_fat` 大于 0 |
| main_fat | 0/1 | 主样本 FAT：`valid_fat=1`、`cov_fat≥0.95`、年份不在 2011 与 2020、`nine_fat≥20` |
| main_fat_strict | 0/1 | 在 `main_fat=1` 基础上再要求 `flag_b=0` |
| fat_min20 | 0/1 | `nine_fat≥20` |
| fat_min50 | 0/1 | `nine_fat≥50` |
| main_ge4_nob | 0/1 | 与 `main_ge4_strict` 相同 |

## 4. 缺失与旗标实测

- 覆盖比 `nine/total`：D_GE4 中位 0.9977（Q1 0.9788，Q3 1.0000），≥0.90 占 88.54%，≥0.95 占 82.52%。FAT 中位 1.0000（Q1 0.9747，Q3 1.0000），≥0.95 占 78.91%。
- UNK 份额：D_GE4 中位 0.17%，Q3 1.93%。FAT 中位 0，Q3 2.17%。
- 旗标：国家年层面带 `b` 旗标共 71 个国年。按年：2011 年 31 国、2013 年 1 国、2014 年 5 国、2017 年 2 国、2019 年 1 国、2020 年 28 国、2022 年 1 国、2023 年 2 国。2011 与 2020 为全表级断点（2011 年 1302 格、2020 年 1176 格），其余 12 个国年为局部旗标：BE 2014，DE 2017，EL 2014 与 2023，ES 2013 与 2019，FR 2014、2017 与 2022，NL 2014，NO 2014 与 2023。
- FAT 小计数：2024 年 30 国九类合计中位 34.0 起，不足 20 起 8 国（CY EE IS LU MT NO SI SK），不足 10 起 4 国（CY IS LU MT），不足 50 起 18 国。阶段 1 简报写「7 国不足 20 起、中位 34.5 起」，复算为 8 国、中位 34.0 起，以本阶段复算为准。
- 2024 年 D_GE4 的 FR 覆盖比 0.7192（UNK 份额 28.08%），在主样本中被排除。

## 5. 主样本定义

- 主样本 D_GE4：`valid_ge4=1`、`cov_ge4≥0.95`、年份不在 2011 与 2020。
- 主样本 FAT：在同等条件上增加九类合计 ≥20 起的最低计数门槛。
- 严格敏感性：再剔除全部 `flag_b=1` 的国年。2011 与 2020 单列并报告含断点结果。

## 6. 与阶段 1 的一致性

`build_occupation_panel.py` 内置 24 项断言，全部通过：31 国、17 年，D_GE4 有 TOTAL 的 515 国年、FAT 512 国年，覆盖比中位 0.9977 与 Q1 0.9788，D_GE4 覆盖比 ≥0.95 占 0.8252，FAT 覆盖比中位 1.0 与 ≥0.95 占 0.7891，2024 年全有效 30 国 D_GE4 中位 0.7033（Q1 0.6646，Q3 0.7364）与 FAT 中位 0.7836（Q1 0.7105，Q3 0.8070），两端国别（D_GE4 低端 NL IE HR、高端 HU LU IS，FAT 低端 AT NO FI、高端 SI EL MT），ISCO1-5 中位 0.2670 与 0.1589，2024 年同国配对 30 国差值中位 +0.0801 与 23 国 FAT 更高，b 旗标 71 国年（2011 年 31 国 1302 格、2020 年 28 国 1176 格），PC 格数 420 与 ISCO7-9 中位 70.16。
