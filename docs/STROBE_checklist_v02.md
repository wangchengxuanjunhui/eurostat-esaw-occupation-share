# STROBE checklist · Eurostat ESAW occupational-group composition manuscript v0.2

> 2026-12-23｜对应稿件 `Manuscript_draft_v0.2.md`（398 行）｜状态说明：Reported = 已写，Partial = 部分写或待补充，Pending = 待补（作者声明），N/A = 不适用
> 依据：STROBE Statement（von Elm E, et al. Lancet 2007, 370:1453–1457，稿件参考文献 [18]），按观察性研究合并清单 22 个编号项展开 34 个子项（含 17 Other analyses 与 21 Generalisability 官方编号）。本稿为 Eurostat hsw_mi05 与 LFS lfsa_egais 公开汇总统计的生态学国家-年描述（participants = 国家/国家-年，结局 = 记录事故的 ISCO7-9 职业大类构成份额与事故/就业份额比，无暴露变量）。
> 本表为报告完整性核查，不代表统计结论正确或可投稿。

| # | STROBE 条目 | 稿件位置 | 状态 | 说明 |
|---|---|---|---|---|
| 1a | 标题或摘要中用通用术语指明研究设计 | Title L3, Abstract L15 | Reported | Title 写明 "a descriptive ecological analysis with an employment-share benchmark"，Abstract 首句 "We analysed Eurostat European Statistics on Accidents at Work data (hsw_mi05 ...) covering 31 countries, 2008–2024, and compared accident shares with labour force survey employment shares (lfsa_egais)" |
| 1b | 摘要给出信息均衡的概述 | Abstract L15 | Reported | 非结构摘要 195 词（≤200，`check_numbers_v02.py` 断言），含 31 国 2008–2024、覆盖度 ≥0.95 且剔 2011 与 2020 的主样本口径、2024 主样本 29 国（D_GE4）与 18 国（FAT ≥20 起）、中位份额 0.7035 与 0.7740、就业份额 0.2787 与 0.2611、事故/就业份额比 2.45（29/29 大于 1）与 2.74（18/18 大于 1）、D_GE4 份额 0.7755→0.7035（17/19 国下降）、FAT 无单向趋势、2024 年 18 对 FAT−D_GE4 差 +0.0801 |
| 2 | 科学背景与立论依据 | 1. INTRODUCTION L23–29 | Reported | 全球职业伤害负担 [1]、ESAW 定义与 Eurostat 按 ISCO 大类发布 [2,3]、LFS 自报统计 [4]、德国与法国单国研究 [5,6]、农业口径差异 [7]、构成基准概念 [8]、ESAW 编码信效度与漏报 [9–11]、跨国事故率差异 [12,13]、文莱/日本/韩国与建筑业研究 [14–17]，空白为 ESAW 职业大类构成及与就业构成之比此前未被描述 |
| 3 | 明确研究目标（含假设） | 1. INTRODUCTION L31 | Reported | 五个问题：(i) 手工职业组（ISCO7-9）占记录事故份额，(ii) 跨国与跨年差异，(iii) 与同国年就业份额比较，(iv) 同国年 FAT 与 D_GE4 构成差异，(v) 对覆盖度、最小致死计数与断点年的敏感性。明示 descriptive and ecological，不设方向性假设 |
| 4 | 在正文早期给出研究设计要素 | Title L3, Abstract L15, §2.1 L39–43, §2.2 L63–65 | Reported | 基于 Eurostat ESAW hsw_mi05 与 LFS lfsa_egais 已发布汇总统计的跨国生态学国家-年描述，31 国 × 17 年，2008–2024 |
| 5 | 研究现场、地点、相关日期 | §2.1 L39, L43 | Reported | Eurostat dissemination API（JSON-stat 2.0）2026-12-23 检索，hsw_mi05 更新日 2026-09-25，DOI 10.2908/HSW_MI05，31 个两字母国家码逐一列出，研究期 2008–2024，排除聚合码，活动口径 NACE A–C–N，LFS lfsa_egais 同日提取，2008–2024，sex=T、age=Y15-74、wstatus=EMP |
| 6a | 纳入/排除标准、来源与选择方法 | §2.2 L63–65, §3.1 L89–93, Table 1 L179–202, Table S1 | Reported | 有效国年 = 九类职业合计 >0（D_GE4 515 有总数中 502 有效，FAT 512 中 495 有效），全为 unknown 的 13/17 个国年排除，覆盖率 = 九类合计 / 严重度总数，主样本覆盖率 ≥0.95 且剔除 2011 与 2020（全表断点年），FAT 另需九类合计 ≥20 起，2024 主样本 29 国（D_GE4）与 18 国（FAT），71 个断点旗标国年（2011 年 31 国、2020 年 28 国、局部 12 国年），覆盖率阈值 0.80–0.99 敏感性，Table S1 给全 515 国年纳入旗标 |
| 6b | 配对研究给出配对标准 | §2.2 L63–65, §2.3 L69–71, §3.4 L115, §3.5 L121 | N/A | 非配对研究设计。2008/2024 同国比较与同国年 FAT−D_GE4 差均为同一国家内部比较，不是匹配对照设计 |
| 7 | 明确定义结局、暴露、预测因子、混杂因素、效应修饰因子 | §2.1 L45–57, §2.2 L63–65, §2.3 L69–77 | Reported | 结局 = ISCO7-9 份额（(ISCO7+8+9)/九类合计，公式 L47），次要指标 = ISCO1-5 份额、九类份额、同国年 FAT−D_GE4 差、就业份额（公式 L51）与事故/就业份额比（公式 L55），无暴露变量、无混杂调整、无交互检验，明示生态学描述，hsw_mi05 无 age 与 sex 维度（L41）故无法分层 |
| 8 | 给出诊断标准（如有） | §2.1 L39–43, L59, §2.2 L65 | Reported | hsw_mi05 severity 三类 TOTAL、D_GE4（≥4 个完整日历日缺勤的非致死事故）、FAT 逐一定义（L41），isco88 14 类逐一列明（含 ISCO1–9 全名、ISCO0、ISCO1-5、ISCO7-9、UNK），unit=NR 为唯一可用单位，nace_r2=A_C-N，Eurostat PC 以含 unknown 的 TOTAL 为分母，仅作一致性核对（L59），LFS 查询参数 L43，b 断点旗标按欧统局定义计数（L65, L93） |
| 9 | 说明为控制潜在偏倚所做的努力 | §2.4 L81, §4 L143–151, Limitations L155 | Reported | 列举国家报告制度在记录与职业分类上的差异、unknown 份额、断点旗标、致死小计数、报告实践随时间变化、就业结构与行业构成的生态混杂、LFS 与 ESAW 人群及行业口径不一致，应对含剔 2011/2020、覆盖率阈值、FAT 最小计数、剔全部断点旗标的敏感性、国家整群 bootstrap、国家等权中位与就业构成基准，明示未预注册，未纳入报告质量或工时信息 |
| 10 | 说明样本量如何确定 | §2.4 L81, §3.1 L89–93, Table 1, Table 6 Panel C | Reported | 无先验样本量或功效计算（描述性，纳入全部有效国年），527 潜在国年 → D_GE4 515 / FAT 512 有总数 → 502 / 495 有效 → 覆盖 ≥0.95 并剔断点年后主样本 374 国年 31 国（D_GE4）与 290 国年 27 国（FAT ≥20 起），2024 年 29 / 18 国 |
| 11 | 说明定量变量如何处理 | §2.1 L45–57, §2.3 L69–77, §3.2–3.6 | Reported | 份额由计数计算并给三个公式（L47, L51, L55），中位与四分位（全文同一 index-based 方法，L69），bootstrap 2,000 次百分位法（seed 20261223，按国家整群重抽样，L73），2008–2024 同国配对差与比值算术分解（L75, L115），Spearman 秩相关（L77, L135），覆盖率与最小计数阈值网格，缺失不插补（L81） |
| 12a | 统计方法（含混杂控制） | §2.3 L69–77 | Reported | 描述性汇总（中位、四分位、极差、国家计数）、国家整群 bootstrap 区间、国家等权中位、配对差、Spearman 秩相关、比值变化的算术分解（不作因果解释），明示未做假设检验、无趋势建模、无因果或预测模型，软件版本 Python 3.14.7、NumPy 2.5.3、pandas 3.1.1、SciPy 1.18.1（L77） |
| 12b | 亚组与交互分析方法 | §2.3 L71–77, §3.2–3.6, Tables 2–6 | Reported | 按严重度（D_GE4/FAT）、年份、覆盖率阈值、致死最小计数阈值、断点年（剔/含/剔全部旗标）、就业分母（九类合计 vs LFS 总就业）、PC 与计数分母一致性分层描述，未做交互检验（描述性设计） |
| 12c | 缺失数据处理 | §2.2 L63, §2.3 L77, §2.4 L81, §3.1 L89–93, Table 1, Table S1 | Reported | 不插补，全为 unknown 的国年排除并逐一列名（D_GE4 13 个：芬兰 2008/2009/2010/2012、冰岛 2014–2019、卢森堡 2012–2014，FAT 17 个另含比利时 2012、荷兰 2008/2009/2010），UK 2020–2024 两数据集同缺，法国 2024 因覆盖 0.7192（unknown 28.08%）被排除，Table S1 列全 515 国年计数、覆盖比、unknown 份额与纳入旗标 |
| 12d | 抽样策略与权重 | §2.3 L75, §3.4 L117, Table 5 Panel B/D | Reported | 使用已发布汇总计数、无个体抽样权重，每个国年贡献一个份额，跨国中位按国年等权，并报国家等权中位（全期 D_GE4 2.4742、FAT 2.4321）与国家整群 bootstrap，说明 LFS 就业者自报、全行业全年龄，ESAW 仅 NACE A、C–N |
| 12e | 敏感性分析 | §2.3 L77, §3.6 L127–135, Table 6 | Reported | FAT 最小计数 0/5/10/20/50/100（2024 中位 0.7740–0.8048，Table 6 Panel A），覆盖率阈值 0.80–0.99（Table 6 Panel B），剔断点年 374/含 425/剔全部旗标 367（D_GE4），290/328/284（FAT），LFS 总就业分母 2.3797 / 2.4341，PC 一致性，覆盖率与份额 Spearman 0.2283，bootstrap 区间 |
| 13a | 各阶段参加（国家-年/国家）数 | §2.3 L73, §3.1 L89–93, §3.2 L97–99, §3.4 L111–117, §3.5 L121, Table 1, Table S1, Figure 1 L361 | Reported | 527 潜在 → 515 D_GE4 / 512 FAT 有总数 → 502 / 495 有效 → 主样本 374 国年 31 国 / 290 国年 27 国 → 2024 年 29 / 18 国，19 国 2008/2024 D_GE4 配对，12 国 FAT 配对，2024 年 18 对同日 FAT−D_GE4，全期 273 对、15 个年份，各 n 口径由 `check_numbers_v02.py` 断言 |
| 13b | 未参加原因 | §3.1 L89–93, Table 1 L184–200, Table S1, L202 | Reported | 全为 unknown 的国年按国家逐一列出（D_GE4 13 个国年、FAT 17 个国年），UK 2020–2024 两表同缺，法国 2024 覆盖 0.7192（unknown 28.08%）被排除，2024 年 FAT 计数 <20 的 8 国（CY、EE、IS、LU、MT、NO、SI、SK）与 <10 的 4 国（CY、IS、LU、MT）列名，71 个断点旗标国年与 12 个局部旗标国年（BE 2014、DE 2017、EL 2014/2023、ES 2013/2019、FR 2014/2017/2022、NL 2014、NO 2014/2023）列名 |
| 13c | 流程图 | Figure 1 legend L361, `figures/Figure1–4.png/.tif` | Reported | Figure 1 呈现 527 → 515/512 → 502/495 → 覆盖 ≥0.95 → 剔 2011 与 2020 → 2024 主样本 29 / 18 国，Figure 1–4 为 600 dpi PNG 与 RGB LZW TIFF，`make_figures.py` 断言与 `figure_sources.json` 一致，`figure_captions.md` 已与 v0.2 图注逐条一致（标题同步为 v0.2） |
| 14a | 参与者特征（含暴露/结局分布） | §3.1 L89–93, §3.2 L97–101, §3.3 L105–107, §3.4 L111–117, §3.5 L121–123, Tables 1–5 | Reported | 覆盖率中位 D_GE4 0.9977（Q1 0.9788–Q3 1.0000，≥0.95 占 82.52%）、FAT 1.0000（≥0.95 占 78.91%），unknown 中位 0.17% / 0%，2024 全有效 30 国 D_GE4 0.7033、FAT 0.7836，主样本 0.7035 / 0.7740，2024 D_GE4 国别范围 0.5031（NL）至 0.7941（IS），FAT 主样本 0.3789（AT）至 0.9630（EL），九类中位份额 ISCO7 0.2865/0.2697、ISCO8 0.1819/0.2801 等，就业份额与比值见 Table 5 |
| 14b | 各变量缺失数 | §2.4 L81, §3.1 L89–93, Table 1 L184–200, Table S1 | Reported | 有效国年无缺失职业计数，全为 unknown 的国年 D_GE4 13 个、FAT 17 个，unknown 份额中位 0.17%（Q3 1.93%）与 0%（Q3 2.17%），LFS 522 国年与 ESAW 515 国年全匹配，UK 2020–2024 同缺，71 个断点旗标国年，8 国 FAT <20 起、4 国 <10 起，Table S1 列全 515 国年数值与旗标 |
| 14c | 随访时间概述 | §2.1 L39, L43, §3.1 L89, Table 1, Table 3 | Reported | 2008–2024 共 17 个日历年，527 潜在国年、515 D_GE4 / 512 FAT 有总数、502 / 495 有效，非平衡面板（主样本 D_GE4 374 国年 31 国、FAT 290 国年 27 国，2024 年 29/18 国），年度横断面汇总，非随访研究 |
| 15 | 报告结局事件数或汇总测量 | §3.1–3.6, Tables 1–5, Table S1 | Reported | 报国年计数、覆盖率、unknown 份额、合并与年度中位份额、2024 国别份额范围、九类中位份额、就业份额与事故/就业份额比、配对差与 bootstrap 95% 区间，结局为汇总构成份额而非个体事件 |
| 16a | 主要结果（含 CI） | §3.2 L97–101, §3.3 L105–107, §3.4 L111–117, §3.5 L121–123, §3.6 L127–135, Tables 2–6 | Reported | 2024 主样本 D_GE4 0.7035（bootstrap 95% CI 0.6748–0.7349，n=29）、FAT 0.7740（0.7219–0.8048，n=18），比值 2.4495（2.2830–2.8218，29/29 大于 1）与 2.7367（2.4069–3.3314，18/18 大于 1），2008→2024 配对 D_GE4 差 −0.0652（CI −0.1181 至 −0.0457，17/19 下降），FAT −0.0067（CI −0.0615 至 0.0595，5 升 7 降），2024 FAT−D_GE4 差 +0.0801（CI 0.0175–0.1092），273 对 +0.0458（195 对更高），全期比值 2.3619（2.2044–2.7135）与 2.4133（2.2495–2.7068），明示区间为描述性精度、非假设检验 |
| 16b | 类别边界 | §2.1 L41, §2.2 L63–65, §2.3 L73, Tables 2–6 notes | Reported | ISCO7-9 = ISCO7+8+9，分母为九类合计（非 TOTAL、非 PC），覆盖比 ≥0.95 且剔除 2011 与 2020，FAT 另需九类合计 ≥20 起，NACE A、C–N，isco88 九大类，无 age/sex 维度，阈值网格 0.80–0.99 与 0–100 起，bootstrap seed 20261223，31 个两字母国家码，unknown 不插补 |
| 16c | 绝对风险或绝对水平 | §3.2 L97–99, Table 2, Table 5, L231, L309 | Reported | 报绝对水平与范围：2024 D_GE4 国别份额 0.5031（NL）至 0.7941（IS），FAT 主样本 0.3789（AT）至 0.9630（EL），中位 0.7035 / 0.7740、就业份额 0.2787 / 0.2611、比值 2.4495 / 2.7367，明示为九类总和的构成份额，不是人均或每工时风险（L57, L105, L231, L309） |
| 17 | 其他分析 | §3.3 L105–107, §3.4 L111–117, §3.5 L121–123, §3.6 L127–135, Tables 3–6 | Reported | 就业构成基准与事故/就业份额比（2024 与全期、互补 ISCO1-5、FAT−D_GE4 比值差）、2008–2024 配对变化与算术分解、国家等权中位、国家整群 bootstrap、FAT 阈值/覆盖率阈值/断点年/总就业分母/PC 一致性敏感性、覆盖率与份额 Spearman 0.2283，未做趋势建模 |
| 18 | 主要发现的总结 | §4. DISCUSSION L141 | Reported | 总结合并结论：手工职业组占记录事故多数（2024 主样本 D_GE4 0.7035、FAT 0.7740），事故份额在每一主样本国家超过就业份额（2.4495 从 29/29、2.7367 从 18/18，全期 2.3619/2.4133），FAT 较 D_GE4 更集中于手工组（2024 +0.0801，195/273 对更高），2008–2024 D_GE4 中位从 0.7755 降至 0.7035（17/19 国下降）而 FAT 无单向趋势，与五个研究问题对应 |
| 19 | 局限性 | §4 L151, Limitations L155 | Reported | 七点测量局限：ESAW 职业编码依国家记录实践且 unknown 未插补，NACE A–C–N 排除采矿与部分服务业不可外推全经济，无 age/sex 维度，事故/就业比只比较两种构成非风险率，年度汇总、部分年份合格国家少、未做趋势建模、bootstrap 仅描述中位精度，FAT 与 D_GE4 定义不同不可等同，TOTAL 未单独分析，并明示生态学汇总不可估计个体风险或政策因果、未预注册 |
| 20 | 研究结果的可解释性 | §4 L143–151 | Reported | 谨慎解释并与文献并列：构成基准与单国/调查证据一致（[5,6,4]）但不等同风险率，FAT 与非致死构成差异只作记录构成解释，2008–2024 下降归因于报告与编码实践、行业与就业构成变化或真实分布变化等无法用本数据区分，明写 "cannot be distinguished with these data" 与 "should be read as a change in the recorded composition rather than as evidence of a change in occupational risk"，未评价预防措施优先级 |
| 21 | 研究结果的可推广性 | §4 L151, L155, Conclusions L159 | Reported | 明示活动范围限 NACE A、C–N 且 "cannot be generalised to the whole economy"，生态学汇总不可估计个体风险，结论限定 31 个欧洲国家 2008–2024 已发布汇总数据，LFS 就业分母为全行业全年龄自报数据，构成基准非独立风险测度 |
| 22 | 资金 | DECLARATIONS L165–173, 作者块 L7/L9 | Pending | 声明区与作者块仍为占位（Ethics L165、Competing interests L168、Funding L169、Authors' contributions L170、Acknowledgements L171、AI 使用 L172 为 [To be completed]，作者块与通讯 L7/L9 为 [To be confirmed]），投稿版 v0.2_submission 按稿件事实统一填写并核对（资金为无资助，改 Reported） |

## 汇总

| 状态 | 条数 | 条目 |
|---|---:|---|
| Reported | 32 | 1a 1b 2 3 4 5 6a 7 8 9 10 11 12a 12b 12c 12d 12e 13a 13b 13c 14a 14b 14c 15 16a 16b 16c 17 18 19 20 21 |
| Partial | 0 | 无 |
| Pending | 1 | 22（资金与其余声明占位，待投稿版 v0.2_submission 填写） |
| N/A | 1 | 6b（非配对研究） |

说明：34 个展开子项中 Reported 32、Partial 0、Pending 1、N/A 1。核对依据：`Manuscript_draft_v0.2.md` 398 行、Table 1–6（L179–357）、Figure 1–4（`figures/`，600 dpi PNG 与 TIFF，图注 L361–373，内嵌图 L363/367/371/375）、`figure_captions.md`、`figure_sources.json`、`Table_S1_country_year_full.csv`（515 数据行 × 26 列，2024 纳入旗标 29/18）、`results_stage2.json`、`results_lfs_ratio.json`、`share_bootstrap_ci.json` 与 `check_numbers_v02.py`（FAILS 0，摘要 195 词，引文首现 1–18）。本表按 STROBE 官方编号 17–22 展开（17 Other analyses、18 Key results、19 Limitations、20 Interpretation、21 Generalisability、22 Funding）。

## 本轮同步与未改项

- 对照 v0.2 稿件新建本清单，同步 `figures/figure_captions.md` 标题由 v0.1 改为 v0.2（四条图注与稿 L361–373 逐字一致，图件未改）。
- 未改 `Manuscript_draft_v0.2.md`、表图数据、`Table_S1_country_year_full.csv`、投稿锁、台账与看板。

## 参考文献核验附记

References L381–398 共 18 条：16 条带 DOI 条目（含 Eurostat 数据集 hsw_mi05 DOI 10.2908/HSW_MI05 与 ESAW 方法说明 DOI 10.2785/40882）与 2 条 Eurostat 官方网页（[4] Statistics Explained、[8] lfsa_egais databrowser）。文献核验记录见 `References_verified.md`（v0.1 编号，16 条带 DOI 文献 reference_verify 全部 VERIFIED，0 CHECK，0 NOT FOUND，v0.2 仅重排编号：LFS 官方数据集为 [8]，原 8–16 顺延为 9–17，STROBE [18]，未新增 DOI 文献）。含 3 条 Industrial Health 本刊自引 [14] Win 2021、[15] Ichihara 2019、[16] Park 2026（≥2 且 ≤3，满足全局规则 20）。正文引用首现顺序 1–18 与编号一致（`check_numbers_v02.py` 断言通过）。

## 下一步

1. 公开仓库同步 v0.2（Manuscript_draft_v0.2、Table S1、results_lfs_ratio.json、share_bootstrap_ci.json、修订说明与 API/数据查询说明）。
2. 投稿版 `v0.2_submission.md`（作者块与全部 DECLARATIONS，解析 `figure_captions.md` 与数据可得性仓库链接，STROBE 第 22 项资金改 Reported 并同步 `STROBE_checklist_v0.2_submission.md`）。
3. Table S1 转 Word 附表、Industrial Health 排版 review copy 与 Cover Letter、writing-gate 语言润色降 AI 率告警、门 A 逐页目检后投稿，投稿后上锁、记台账、同步看板 T-0086 并推飞书一次。

（本表 2026-12-23 自动事件轮次对照 `Manuscript_draft_v0.2.md` 新建，稿件本体、表图数据未改。）
