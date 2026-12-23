# Eurostat ESAW 按 ISCO 职业大类的事故份额：阶段 1 正式查新与可行性简报（round-007 候选 2）

> 日期：2026-12-23 ｜ 性质：阶段 1 正式查新（承接同日《可行性前置核查简报》的 GO 有条件判定）
> 数据依据：同目录 `stage1_isco_check.json`、`_cache/hsw_mi05_NR_all.json`、`_cache/hsw_mi05_PC_2024.json`（只读 Eurostat API，未改稿件、台账或锁）
> 检索工具与时间：paper_search（OpenAlex、Crossref、Europe PMC、PubMed 多源）、web_search，日期 2026-12-23 晚

## 1. 检索式与覆盖

- 检索式 A：`accidents at work by occupation ISCO European Union fatal non-fatal share cross-country ESAW`（OpenAlex、Crossref，返回 12 条，无同题）
- 检索式 B：`occupational group ISCO-08 distribution of occupational injuries Europe Eurostat`（OpenAlex、Crossref、Europe PMC，返回 12 条，无同题）
- 检索式 C：`occupational injuries by occupation manual workers higher risk Europe cross-country comparison fatal`（OpenAlex、Crossref，返回 12 条，无同题）
- 检索式 D：`occupational class differences in fatal occupational injury risk: comparative study European countries`（OpenAlex 返回 8 条，无同题，Google Scholar 源超时未返回，记为检索缺口）
- 检索式 E：`European Statistics on Accidents at Work administrative data occupation ISCO composition share fatal accidents analysis`（OpenAlex、Crossref、PubMed，返回 10 条，无同题）
- 网页核对：检索 Eurostat Statistics Explained 的 `accidents at work` 与 `occupation`、`ISCO` 相关页面，核对是否已有官方文章给出 ESAW 行政数据按 ISCO 职业大类的各国构成

## 2. 检出的邻近文献与官方统计产品

| 来源 | 做了什么 | 与本篇的差别 |
|---|---|---|
| [Self-reported accidents at work - key statistics](https://ec.europa.eu/eurostat/statistics-explained/SEPDF/cache/60465.pdf)（Eurostat Statistics Explained，2021-09 取数，LFS 2020 专项） | 按 ISCO 职业组报告过去 12 个月报告事故的就业者比例，EU 层面 craft 4.4%、plant/machine 3.4%、skilled agricultural 3.4%、elementary 3.3%，clerks 1.2%、managers 与 professionals 1.1%，并给各国分组柱 | 自报口径、按就业人数为分母的人均风险、单一调查年、EU 层面为主。本篇是 ESAW 行政登记口径下的事故内部构成份额，多国 17 年，且比较致死与非致死 |
| [Accidents at work - statistics by economic activity](https://ec.europa.eu/eurostat/statistics-explained/SEPDF/cache/70752.pdf)（Eurostat Statistics Explained，ESAW 2023） | 按 NACE 经济活动给出致死与非致死的绝对数与每 10 万就业者发生率，2023 年 EU 致死 3 298 起，采矿最高 10.8/10 万 | 按行业（NACE）非按职业（ISCO），无职业维度、无国家间构成比较 |
| [Accidents at work - statistics on causes and circumstances](https://ec.europa.eu/eurostat/statistics-explained/SEPDF/cache/70753.pdf) | 按事故地点、工作过程、身体活动与致因分析 ESAW | 无职业大类维度 |
| [The Economic Consequences of Accidents at Work](https://doi.org/10.1111/obes.12358)（Mazzolini 2020，Oxford Bulletin of Economics and Statistics） | 用英国 BHPS 面板与固定效应估计工伤后的就业与收入后果 | 个体经济后果，非跨国职业构成 |
| [The Effect of Immigration on Occupational Injuries: Evidence from Administrative Data](https://doi.org/10.1111/obes.12572)（Alacevich 与 Nicodemo 2023，Oxford Bulletin of Economics and Statistics） | 英国行政数据匹配工伤与居住地，估计移民对工伤严重度的影响 | 单国、移民效应、个体层面，非跨国职业构成 |
| [Occupational Injuries in Germany: Population-Wide National Survey Data Emphasize the Importance of Work-Related Factors](https://doi.org/10.1371/journal.pone.0148798)（Rommel 等 2016，PLoS ONE） | 德国全国调查，按职业与工作因素分析自报工伤 | 单国自报调查 |
| [Relationship between job, lifestyle, age and occupational injuries](https://doi.org/10.1093/occmed/kqp002)（Chau 等 2009，Occupational Medicine） | 法国 Lorhandicap 调查，按职业与生活方式、年龄分析工伤 | 单国自报调查 |
| [Under-reporting of non-fatal occupational injuries among precarious and non-precarious workers in Sweden](https://doi.org/10.1136/oemed-2021-107856)（Kreshpaj 等 2021，Occupational and Environmental Medicine） | 瑞典工伤漏报估计，比较不稳定就业与稳定就业 | 单国漏报方法学，可作为本篇漏报讨论的文献支撑 |
| [A systematic review of factors leading to occupational injuries and fatalities](https://doi.org/10.1007/s10389-020-01427-4)（Dodoo 与 Al-Samarraie 2021，Journal of Public Health） | 工伤与致死因素系统综述 | 综述，无 ESAW 跨国职业构成分析 |
| [Are Immigrants at Increased Risk of Occupational Injury? A Literature Review](https://doi.org/10.2174/1875934301104010125)（Salminen 2011，The Ergonomics Open Journal） | 移民工伤风险文献综述，31 项研究合并相对风险 2.13 | 移民主题 |

## 3. 查新判定

- **直接同题未检出**：五组检索式在 OpenAlex、Crossref、Europe PMC 与 PubMed 均无「ESAW 行政数据按 ISCO 职业大类、跨国、致死与非致死构成份额比较」的论文。
- **官方产品存在邻近页面但口径不同**：Statistics Explained 只在 LFS 2020 自报调查（人均比例、EU 层面、单年）与 ESAW 行业（NACE）页面给出类似问题，未见 ESAW 按 ISCO 职业大类的跨国构成份额文章。这条证据同时构成新颖性表述的依据与讨论段的对照材料。
- **与在投论文的区分**：`IH-2026-0580-OA`（ILOSTAT 行业致死率）为行业维度，`IH-2026-0575-OA`（ILOSTAT 职业伤害性别比）为性别比维度，`IH-2026-0593-OA`（ESAW 缺勤时长）为缺勤时长维度，`IH-2026-0589-OA`（ESAW 事故率趋同）为事故率趋同。本篇主指标是**职业大类内部构成份额**与**致死与非致死的份额差**，数据源为 `hsw_mi05`（ISCO × severity × geo × time），与上述五篇的数据集、维度和主指标均不重合。
- **新颖性缺口定位**：现有文献覆盖的是单一国家、自报调查、人均发生率或经济后果，缺少对 ESAW 行政数据按 ISCO 职业大类、31 国、17 年、致死与非致死双口径的构成份额描述与跨国差异刻画。致死与非致死在同一国内部的份额差（前置核查 30 国中位 +0.0801，23 国 FAT 更高）也没有现成文献报告。
- **检索缺口如实记录**：Google Scholar 源本轮超时未返回，Semantic Scholar 与 arXiv 在前置核查中已遇限流与超时，本轮未重跑。缺口不影响结论，正式写作时在方法段不宣称全库穷尽。

## 4. 阶段性结论

**GO**：正式查新未检出直接竞争论文，官方统计产品与本篇口径可区分，与 12 篇在投论文无撞题。进入阶段 2 建立 `阶段2-Eurostat职业大类/`，产出数据字典与分析计划。前置核查列出的四项条件继续作为分析计划约束：2011 与 2020 全表断点单列或剔除、致死份额设最低计数门槛（≥20 或 ≥50 起）、仅做职业构成描述、报告覆盖比与未分类比例敏感性。

## 5. 下一步

阶段 2：落数据字典（`hsw_mi05` 维度、国家码、旗标定义、覆盖比口径）与分析计划（主表 5 张、图 4 幅、敏感性清单）。沿用前置核查缓存，不再重复拉全量原始数据。
