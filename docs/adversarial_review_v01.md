# 独立对抗自审（Gate B）— Eurostat ESAW 按 ISCO 职业大类的事故份额（hsw_mi05）v0.1

- Date: 2026-12-23
- Reviewer: external model `deepseek-v4-pro` via DeepSeek API（配置渠道，`run_gateB.py`，原始回复 `gateB_raw_reply.txt`，16,778 tokens）
- Reviewed: `Manuscript_draft_v0.1.md` 全文（5 表、4 图注、17 条引文、摘要 188 词）
- Verdict: **Major revision (borderline，not acceptable in present form)** — 描述性结果有表支撑，但属 numerator-only 构成描述，缺就业结构分母/基准与不确定性量化。

## 四问回答（要点）

1. **贡献与证据**：贡献范围窄，记录手工职业组（ISCO7-9）在有 ISCO 编码的 ESAW 事故记录中占多数、且致死份额高于非致死。表可支撑这一描述，不能支撑任何关于伤害负担或风险的更广推断。
2. **比最笨基准强多少**：只比一张国家按职业的事故份额平表略强（增加了跨国中位数、配对变化和敏感性检验），但缺事故构成与职业就业构成的对照，无法说明 0.70 的手工份额是高、典型还是仅反映就业分布，核心分析是 numerator-only case-mix 描述。
3. **结论是否超出证据**：结论多数因果上克制且明确说明份额不是人均风险。但"concentrated"措辞与预防政策动机暗示了数据不能支持的公共卫生解释。摘要"31 countries"高估了实质分析单元（尤其致死 2024 主样本仅 18 国）。
4. **Industrial Health 是否送审**：主题在范围内，但只可能作为有清晰方法学增量的短篇描述报告。审稿人会要求就业结构分母、不确定性度量、附表完整国家年数据、以及 unknown occupation 与 break 旗标的透明处理。否则可能 desk-reject。

## P0 / P1 / P2

**P0（投稿前必修）**

- P0.1 缺乏就业/职业分母或明确基准：至少需给同国年 Eurostat LFS 按 ISCO 大类的就业份额并与事故份额对照，否则不能称手工职业"overrepresented"。若做不到，全部结果改写为纯记录构成并删除 burden/policy 语言。
- P0.2 样本构成与分析单元未说清：2024 主分析 D_GE4 为 29 国、FAT 仅 18 国，避免用"31 countries"作实质框架。须提供逐国年纳入旗标。
- P0.3 分母定义与 PC 一致性表述需修正：主份额用九类分母，Eurostat PC 用含 unknown 的 total 作分母。一致性核对只能作一致性核对，不得混同。
- P0.4 附表给出逐国份额与计数：仅中位数会掩盖稀疏和异质性数据，致死尤其如此。

**P1（应修）**

- P1.1 为中位数补不确定性度量（bootstrap 或分位数置信区间），国家样本小且变动大。
- P1.2 正文报告覆盖率与 unknown 份额，并说明为何主样本只剔除 2011 与 2020 而保留其他 break 旗标国年。
- P1.3 至少补职业就业构成和/或行业结构作为描述性比较或敏感性分析。
- P1.4 明确处理致死小计数，考虑相邻年份合并或限制计数不稳时的国别排名性表述。

**P2（可选）**

- P2.1 正文嵌入实图而不只是图注，图应展示不确定性并标注国家名。
- P2.2 讨论 NACE A,C–N 与九大 ISCO 类之外的推广限制。
- P2.3 如承诺公开仓库，评审前即上传脚本与派生数据。
- P2.4 统一术语：无分母时用 recorded accidents/injuries，不用 injury burden。
- P2.5 考虑把 TOTAL 作为另一严重度类别呈现。

## Top 3 fixes

1. 引入同国年 Eurostat LFS 职业就业构成并与事故份额对照。做不到则全部改写为纯记录构成并删去 burden/policy 语言。
2. 补不确定性度量与完整报告：逐国年份额、计数、覆盖率、unknown 份额，中位数置信区间。
3. 统一分母与样本定义：九类合计 vs total vs PC、break 年份政策、各严重度的确切分析 n。

## 下一轮动作（v0.2）

- 先核实可行性：Eurostat LFS 按 ISCO 职业大类的就业份额是否可按同国年获取（lfsa/egana 等），能否与 hsw_mi05 的 31 国、2008–2024、九类 ISCO 对齐。
- 若可得：在阶段 2 脚本补建就业份额面板与事故/就业份额比，重跑描述与敏感性。若不可得：全文改为纯记录构成表述（删 concentrated/burden/policy 语言），并在摘要与 Methods 明确 31 国潜在框架与 2024 主样本 n=29/18。
- 按 P0.2–P0.4、P1.1–P1.4 修样本叙述、PC 表述、补逐国年 Table S1、中位数 bootstrap CI、break 旗标政策说明与致死小计数处理。
- 上述完成后再出 v0.2，复跑 check_numbers_v02、writing-gate、gate_text、writing_check，并进入 STROBE 与投稿包。
