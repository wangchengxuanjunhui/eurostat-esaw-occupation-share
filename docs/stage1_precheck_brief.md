# Eurostat ESAW 按 ISCO 职业大类的事故份额数据可行性前置核查简报（round-007 候选 2）

> 生成时间：2026-12-23 ｜ 性质：阶段 1 前置数据核查，尚未做正式查新
> 核数脚本：`stage1_isco_check.py` → `stage1_isco_check.json`（只读 Eurostat API，原始响应存 `_cache/`，未改任何稿件、台账或锁）

## 1. 数据核对

- 数据集：`hsw_mi05`，标签 Accidents at work by ISCO (NACE Rev. 2 activity A, C-N)，Eurostat 更新时间 2026-09-25，DOI 10.2908/HSW_MI05
- 维度：freq(A)、unit(NR/PC)、isco88(14 类)、severity(TOTAL、D_GE4、FAT，本查询返回这三类)、nace_r2(A_C-N 唯一口径)、geo(35 个含 4 个聚合)、time(2008–2024)
- 维度限制：**无 age、无 sex 维度**，不能做年龄或性别分层，只按 ISCO 职业大类与 severity 展开
- ISCO 14 类：TOTAL、ISCO1-5(非体力)、ISCO7-9(体力)、ISCO1–ISCO9、ISCO0(武装力量)、UNK。2024 年 ISCO0 无任何国家有值，实际用九类
- 覆盖：
  - 国家 31 个（EU27 成员国 + EFTA 等），2008–2024 共 515 个国年有 TOTAL（D_GE4 同），FAT 有 512 个国年
  - 年度国家数：2008 年 28、2009 年 29、2010 年 30、2011–2018 年 31、2019–2024 年 30（D_GE4 与 FAT 相同）
  - 九类合计与 TOTAL 的覆盖比中位 0.9976（Q1 0.9781，Q3 1.0），≥0.95 占 82.1%（D_GE4 0.9977 与 82.5%，FAT 1.0 与 78.9%）
  - UNK 份额中位 0.17%，Q3 1.98%，unknown 占比很小
- 2024 年 D_GE4（30 国，分母九类合计）：
  - ISCO7-9 体力职业份额中位 0.7033（IQR 0.6646–0.7364），ISCO1-5 中位 0.2670
  - 国别两端：低端 NL 0.5031、IE 0.6050、HR 0.6129，高端 HU 0.7656、LU 0.7890、IS 0.7941
  - 九类中位份额：ISCO7 0.2865、ISCO9 0.2009、ISCO8 0.1819、ISCO5 0.1210、ISCO4 0.0574、ISCO3 0.0407、ISCO6 0.0220、ISCO2 0.0127、ISCO1 0.0123
- 2024 年 FAT（30 国，分母九类合计）：
  - ISCO7-9 份额中位 0.7836（IQR 0.7105–0.8070），ISCO1-5 中位 0.1589
  - 国别两端：低端 AT 0.3789、NO 0.5789、FI 0.6250，高端 SI 0.9231、EL 0.9630、MT 1.0
  - 九类中位份额：ISCO8 0.2801、ISCO7 0.2697、ISCO9 0.1947、ISCO6 0.0516、ISCO5 0.0316、ISCO3 0.0314、ISCO1 0.0228、ISCO4 0.0165、ISCO2 0.0041
- 2024 年同国配对（30 国）D_GE4 与 FAT 的 ISCO7-9 份额差：中位 +0.0801，FAT 高于 D_GE4 的有 23 国、低的 7 国（D_GE4 中位 0.7033，FAT 中位 0.7835）
- 年度走势（ISCO7-9 份额跨国中位）：
  - D_GE4：2008 年 0.7662（n=27）、2015 年 0.7064、2019 年 0.6915、2020 年 0.7248、2023 年 0.7000、2024 年 0.7033
  - FAT：2008 年 0.7880（n=26）、2016 年 0.7257、2020 年 0.7778、2024 年 0.7836
- 旗标（status，仅国家单元）：
  - 国家年 b 旗标共 71 个国年。按年分布：2011 年 1302 格（31 国 × 14 类 × 3 severity，全表断点）、2020 年 1176 格（28 国 × 14 类 × 3 severity）、2014 年 210 格（5 国）、2017 年 84 格（2 国）、2023 年 56 格（2 国）、2013 年 42 格（1 国）、2019 年 42 格（1 国）、2022 年 42 格（1 国）
  - 2011 与 2020 两年为全表级断点，须单列或在敏感性中剔除
- 小计数风险（FAT）：2024 年 30 国 FAT 的九类合计中位 34.5 起，其中 7 国不足 20 起，4 国不足 10 起（LU 3、CY 4、MT 4、IS 5）。小国致死份额极不稳定（MT 4 起得到 1.0、EL 0.9630），国家层面致死份额须设最低计数门槛（如 ≥20 或 ≥50 起），否则两端排名会被小计数噪声主导
- PC 单位可用：2024 年 PC 420 格，非全部为 100，TOTAL 中位 100、ISCO7-9 中位 70.16、ISCO1-5 中位 25.96，与 NR 自算一致。正式阶段仍以 NR 自算份额为主，PC 作交叉核对

## 2. 快速查新（非正式，仅预判）

- paper_search 两组检索式（OpenAlex / Crossref / Europe PMC，Semantic Scholar 限流、arXiv 超时）：
  - 「Eurostat ESAW accidents at work by ISCO occupation distribution cross-country Europe」：未检出同题论文。邻近 Lombardi 等 2019（IJERPH，用 ESAW 建筑工地风险画像，单行业）、Venema 等 2009（LFS 2007 专项自报事故）
  - 「occupational injury risk by occupational group ISCO manual workers fatal non-fatal comparison Europe」：未检出同题论文。邻近 Ahonen & Benavides 2006（西班牙外籍工人）、Farioli 等 2013（EWCS 肌骨痛）、Park 等 2024（韩国老年工人）
- 官方网页：Eurostat Statistics Explained 有基于 2020 年 LFS 专项调查的自报事故数据，按 ISCO 职业给出「过去 12 个月报告事故的就业者比例」（craft 4.4%、plant/machine 3.4%、skilled agricultural 3.4%、elementary 3.3%，clerks 1.2%、managers/professionals 1.1%），是自报且按就业人数的发生率，EU 层面，与 ESAW 上报事故的各国构成份额口径不同
- 初步判断：直接同题未检出，正式查新须核对 Statistics Explained 的 ESAW 职业页面是否已呈现各国构成，并明确与已投 IH-2026-0580-OA（ILOSTAT 行业维度）的区分：那一篇是**行业**，本篇是**职业**，且本篇主指标是劳动力内部构成份额与致死/非致死差异

## 3. 可行性判定

- 判定 **GO（有条件）**：数据维度（ISCO 九类 × 两个严重度 × 31 国 × 17 年）与覆盖足以支撑「欧洲各国事故按 ISCO 职业大类的构成份额及致死与非致死差异」的探索性生态描述
- 条件：
  - 2011 与 2020 两年为全表级 b 旗标断点，主分析须剔除或单列，敏感性另报
  - 致死事故小计数普遍，国家层面致死份额须设最低计数门槛（≥20 或 ≥50 起），报告阈值敏感性与 EU27 汇总口径
  - 无年龄性别维度，只能做职业构成描述，不做人群分层
  - 九类覆盖比中位 0.998，但仍有约 18% 国年不足 0.95，须报告覆盖率与门槛敏感性
  - 份额受各国职业编码精度（ISCO 版本、unk 比例）影响，讨论须写明

## 4. 下一步

阶段 1 正式查新（occupational class / ISCO + fatal accidents + cross-country + Eurostat ESAW）并核对 Eurostat Statistics Explained 职业相关页面，通过后进阶段 2 建 `阶段2-Eurostat职业大类/`，落数据字典与分析计划
