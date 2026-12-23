# Eurostat ESAW 按 ISCO 职业大类事故份额：LFS 就业分母可行性核查

日期：2026-12-23
用途：round-007 候选 2（hsw_mi05）Gate B P0.1 前置核查，确认 Eurostat LFS 按 ISCO 职业大类的就业份额能否与 ESAW 事故份额同国年对齐。

## 结论

可得且完整对齐。Eurostat LFS 数据集 lfsa_egais 覆盖全部 515 个 ESAW 国家年与全部主样本国家年。2024 年主样本 29 国的 ISCO7-9 事故份额中位 0.7035，同期就业份额中位 0.2787，事故份额与就业份额之比中位 2.45（RO 1.78 至 LU 5.73）。Gate B P0.1 的就业分母路径可行，无需把全文降级为纯记录构成。

## 数据与口径

- 数据源：Eurostat lfsa_egais，Employed persons by sex, age, employment status and occupation。
- 取数参数：freq A，unit THS_PER（千人），sex T，age Y15-74，wstatus EMP，isco08 取 OC1 至 OC9、TOTAL、OC0、NRP，geo 取 ESAW 31 国，2008 至 2024 年。
- 下载结果：5947 个数值，31 国，2008 至 2024 年，原始响应缓存于 `_cache_lfs/lfsa_egais_2008_2024.json`。
- 覆盖情况：有效国家年 522 个。缺 5 个为 UK 2020 至 2024，UK 2020 年起 ESAW 同样无数据。
- 九类合计与 TOTAL 的比值：中位 0.9928，最小 0.9492，最大 0.9995，说明九类职业合计可代表全部就业者。
- 就业口径：LFS 为自报全国就业者（15 至 74 岁），行业不限。ESAW hsw_mi05 仅限 NACE A、C 至 N 行业，两者行业范围不完全一致，事故份额与就业份额之比只作职业构成基准对照，不是人均风险率。

## 与 hsw_mi05 的对齐结果

| ESAW 样本层级 | 国家年数 | LFS 匹配数 |
|---|---:|---:|
| hsw_mi05 全部国家年 | 515 | 515 |
| 主样本 D_GE4（main_ge4） | 374 | 374 |
| 主样本 D_GE4 严口径（main_ge4_strict） | 365 | 365 |
| 主样本 FAT（main_fat） | 356 | 356 |
| 有效 D_GE4（valid_ge4） | 502 | 502 |
| 有效 FAT（valid_fat） | 495 | 495 |

## 事故份额与就业份额初步对照（ISCO7-9）

| 样本 | n | 事故份额中位 | 就业份额中位 | 比值中位 | 比值范围 |
|---|---:|---:|---:|---:|---:|
| 2024 主样本 D_GE4 | 29 | 0.7035 | 0.2787 | 2.45 | 1.78（RO）至 5.73（LU） |
| 2024 主样本 FAT 且九类合计≥20 起 | 18 | 0.7740 | 0.2611 | 2.74 | 1.56 至 4.42 |
| 2008 至 2024 主样本 D_GE4 | 374 | 未汇总 | 未汇总 | 2.36 | 1.75 至 5.73 |
| 2008 至 2024 主样本 FAT 且≥20 起 | 290 | 未汇总 | 未汇总 | 2.41 | 1.08 至 4.42 |

2024 年 D_GE4 比值最低为 RO，最高为 LU。FAT 的 2024 年国家数为 18，与阶段 2 主样本口径一致（main_fat 且 fat_min20）。

## 产出

- `lfs_employment_probe.py`：下载与对齐脚本，只读 API，离线可复跑。
- `lfs_occupation_availability.json`：对齐与匹配统计。
- `lfs_employment_check.json`：2024 与全主样本的份额及比值摘要。
- `lfs_occupation_panel.csv`：522 个国家年就业面板，含九类就业人数、九类合计、TOTAL 与 ISCO7-9 及 ISCO1-5 就业份额。
- `_cache_lfs/lfsa_egais_2008_2024.json`：原始 JSON-stat 响应。

## 下一步

在阶段 2 增设职业就业分母面板与事故/就业份额比分析，按 2024 横断面、年度趋势、同国配对与 bootstrap 区间重跑描述与敏感性，再按 Gate B 的 P0.2 至 P0.4、P1.1 至 P1.4 出 v0.2 稿件。本轮未改稿件正文、表、图、文献、台账与投稿锁。
