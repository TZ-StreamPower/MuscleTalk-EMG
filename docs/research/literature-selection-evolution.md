# 选文思路演化 · MuscleTalk（活文档）

[文献综述](literature-review.md) · [最终实验设计草案](v0.3.0-draft/final-integrated-experiment.md) · [v0.2.0 研究问题演化](v0.2.0/research-question-development.md) · [AAC 决策演化](https://github.com/TZ-StreamPower/MuscleTalk-AAC/blob/docs/agent-handoff-v1/docs/rmms/01-decisions.md) · [Codex 需求](../rmms/codex-literature-request.md)

本文回答一个问题：**参考文献是按什么思路一步步选进来的，每一步为什么换方向**。它把负责人 Zotero 库的入库时间和分类、两仓的决策记录、2026-12-14 的检索日志对在一起。论文的 Literature Review 和 Methodology 可以据此说明“为什么引用这些、为什么不引用那些”。

## 0. 证据来源与边界

|来源|读到什么|边界|
|---|---|---|
|负责人 Zotero 库（只读，2026-12-14 经负责人授权从本机复制数据库副本）|条目、DOI、入库时间（dateAdded）、分类结构、PDF 附件数；未读批注（库中没有笔记）|只说明**何时入库、放在哪一类**，不说明当时读了多少、为什么选。PDF 不进仓库（版权）。与本项目无关的 FGTDD Group Work 分类未读|
|Zotero 目录中的备份文件 `zotero.sqlite.literature-agent-1795553385364.bak`|文件名中的时间戳换算为 2026-11-24 20:49:45 UTC|只能推断：某个“文献 agent”在这一刻前后改动过库。06 个子分类的修改时间正好是 20:50:31，见阶段 C|
|EMG v0.2.0 research-question-development.md、AAC 01-decisions.md|阶段表、导师反馈、v0.2.0 文献链 [1]–[8]|已是负责人审过的文字|
|[literature-review.md](literature-review.md) 检索日志 #1–#25（2026-12-14，Claude）|关键词、命中、结论|Claude 的网页检索，不含 Zotero 外的个人笔记|
|**缺**：Codex / 文献 agent 当时的选文理由、负责人 review 过的文献清单与取舍记录|—|已在 [Codex 需求 §5](../rmms/codex-literature-request.md#5-选文思路演化请-codex-按记忆补充) 请 Codex 补。未补前，下文的“当时理由”栏标为**推断**|

## 1. 时间线

|阶段|时间|Zotero 证据|研究问题当时的形态|选文思路（证据或推断）|放下了什么|
|---|---|---|---|---|---|
|A · AI 辅助 AAC|2026-11-06|新建分类 *AI-assisted AAC for Chronic Post-stroke Aphasia*；入库 Simmons-Mackie 2016（沟通伙伴训练系统综述）、Bailey 2026（Aphasia-GPT 先导）、Al-Tamimi 2026（R-SPEAK 智能手机 AI 应用）、Dietz 2020（AAC 在失语康复中的角色，重复 2 条）、Anemaat 2024（失语者需求与优先事项）、Guo 2025（便携卒中偏瘫康复系统，CHI EA）|CareThread：平板、TTS、候选短句、修复；家庭日常交流中如何减少表达负担（AAC 01-decisions 第一行）|**证据**：全部是失语人群与 AAC / 生成式 AI 交流支持。**推断**：先确立人群需求（Anemaat）、AAC 的正当性（Dietz）、伙伴角色（Simmons-Mackie），再看 LLM 能做到什么（Bailey、Al-Tamimi） **Codex 记忆与文件补核**：11-20 Progress Update [7–8,10–11] 已引用 Dietz、Simmons-Mackie、Bailey、Al-Tamimi。不能推断六篇均精读。|—|
|B · 转向“访问方式”|2026-11-19|新建分类 *EMG-based Accessible HCI*；入库 Judge 2025（干电极 EMG 开关）、Cler 2016（面部 sEMG 控制音素界面，AAC 期刊）、CTRL-labs 2024（通用无创神经运动接口）、Li 2018（偏瘫步态）|导师反馈（11-18 至 11-23）收窄人群与任务：从“完成的手势”转向“运动尝试时可检出的活动”（v0.2.0 §2 阶段 02）|**证据**：第一次出现“EMG 用于 AAC / 辅助技术”的直接文献（Judge、Cler）。**推断**：问题从“说什么”转为“怎么选”——上肢受限的失语者连按键都困难，界面再好也用不上 **Codex 记忆与文件补核**：11-20 Progress Update 明确提到导师反馈和按钮用力要求，未确认首篇触发文献。|AI 生成内容不再是主线（后来 D004 正式写入局限）|
|B′ · 高端 EMG 解码的上限|2026-11-20|Zhao 2026 DexEMG（EMG2Pose 灵巧遥操作）|同上|**推断**：了解 EMG 解码能做到的上限，结果是“太复杂”；与 CTRL-labs 一起作为对照，而不是方法来源|深度学习手势解码（后来 EMG AGENTS 禁止深度学习）|
|C · 卒中残余 EMG 与 MCI 方法|2026-11-21 至 11-22|López-Larraz 2025（35 名慢性卒中残余 EMG）、Meilink 2008、Wilson 2016（EMG 触发电刺激）、Simão 2019（EMG 识别综述）、Eddy 2026（CHI 免校准 MCI）；Saponas 2008 / 2009、Amma 2015、Wei 2019（MCI 与 HD-sEMG）|考虑过 FES，后因临床执行超范围排除（v0.2.0 阶段 02）|**证据**：[Meilink 2008](https://pubmed.ncbi.nlm.nih.gov/18390973/) 是系统综述，Wilson 2016 是试验，两者涉及刺激康复，入库后 FES 被排除，二者与此吻合。**推断**：López-Larraz 回答“卒中后有没有可用的残余 EMG”；Saponas / Amma / Eddy 提供 MCI 术语和交互评估范式 **Codex 记忆与文件补核**：11-20 已将 FES 列为范围外，11-22 对话还提到医学方向和工期。后入库的文献不足以证明决策起因。|FES / 肌电刺激、HD-sEMG、多类手势分类|
|D · EMG 开关作为 AAC 输入|2026-11-24|Lee 2019（sEMG 开关 + 项链按钮作为 AAC 输入，含卒中偏瘫者）、Jochumsen 2020（15 名卒中，前臂 3 通道残余 EMG 解 9 类动作）、Judge 2025 第二条。**同日 20:49 备份文件时间与 20:50 分类时间相邻；执行者和逐条事务未核实**|RMMS EMG 编码方法与已有 EMG 开关先例塑造出可行的单通道 MCI；选 MyoWare 与无线采集（v0.2.0 阶段 03，11-24 至 11-30）|**证据**：Lee 2019 是第一篇“EMG 开关 → AAC 扫描 → 卒中参与者”的直接先例；六个子分类（失语与运动障碍 / sEMG 基础 / MCI / AAC 与无障碍 HCI / 实验方法 / 核心参考）把库从“主题堆”整理成论文章节结构。**推断**：Jochumsen 支撑“前臂残余 EMG 在卒中中可解码”，但本项目只用其中最简单的“静息 vs 激活” **Codex 记忆与文件补核**：11-24 原始配置证实六组，历史对话称 06 为与当前 RQ 高度相关的候选。具体成员及理由仍待回执。|多类别解码（Jochumsen 的 9 类），保留单通道二值|
|E · 设备手册|2026-11-26|子分类 *sEMG Handbook*：Stepp Lab 的 4 份操作说明 PDF（含中英对照）|预试验基线：张手 / 握拳候选、先阈值、一开关回退（12-01）|**证据**：从“读论文”进入“照手册搭硬件”；对应 v0.2.0 文献 [4] Stepp Lab 开关设计|—|
|F · v0.2.0 收敛|2026-12-02|无新条目（最后一次条目修改 2026-12-06）|改为 CoreS3 二元终端（12-02 导师同意）|**证据**：v0.2.0 文献链只保留 8 条：Dietz、Wobbrock（能力导向设计，Zotero 中没有）、López-Larraz、Stepp Lab、Judge、Eddy、CoreS3、MyoWare 文档。每条都写明“支持什么 / 不支持什么”|阶段 A 的 AI-AAC 文献全部退出核心链，只留 Dietz 作人群背景|
|G · 新颖性审查|2026-12-14|未改库（Claude 只读）|最终联动实验设计 v0–v9|**证据**：25 次检索（见综述 §4）。目的从“找支持”变为“找最接近的已有工作，划清边界”。发现 C3 / C9 / C10 专利（rest re-arm、多级阈值已有先例）后，贡献改为“沟通完整性评估 + 开放嵌入式终端 + 分层首差定位”|把“静息再触发”“EMG 驱动扫描”当作创新的写法|

## 2. 四条贯穿的选择标准

从上表能读出几条一直起作用的标准。它们可以直接写进论文 Literature Review 的开头，说明检索策略。

1. **人群先于技术。** 每个阶段都至少保留一条失语或卒中人群证据（A：Anemaat、Dietz；C：López-Larraz；D：Lee、Jochumsen）。技术文献只用来回答“能否为这个人群提供访问”。
2. **从“能做多少”退到“最少需要什么”。** CTRL-labs、DexEMG、Amma、Wei 代表高端多通道解码；它们入库后被放到对照位置，方法来源换成单通道阈值开关（Stepp Lab、Judge、Lee）。这与 D004（LLM 写入局限）和 AGENTS“禁止深度学习”是同一方向。
3. **评价指标跟着失败模式走。** Judge 的误触与设置负担、Lee 的“设置复杂”、Eddy 的误激活测量，依次把评价从“准确率”推向“误触、漏触、设置负担”，再到本次设计中的“误发声、取消后发声、断连后旧答案”。
4. **新颖性以最近的先例为界，而不是以最远的。** 阶段 G 专门找“和我们最像的”（Lee、Garcia-Conde、Iqbal、Control Bionics 专利），并承认它们已覆盖的部分。

## 3. 对论文写法的直接建议

- Literature Review 可按 Zotero 01–06 子分类组织：失语与运动障碍 → sEMG 基础 → MCI → AAC 与无障碍 HCI → 实验方法；核心参考（06）是当时的优先复核池，逐篇证据决定是否引用。
- 在“为什么不用 AI 生成内容 / 深度学习”处，引用阶段 A 与 B′ 的文献作为“考虑过但超出范围”，与 D004 对应。
- 在“为什么不做 FES”处，Meilink 2008、Wilson 2016 可作为“考虑过的路径”一笔带过。
- Lee 2019 必须作为最接近的已发表实验正面讨论（见综述 C1 的全文核对结果）。

## 4. 未解决的问题

|#|问题|谁能回答|
|---|---|---|
|1|11-24 的文献 agent 很可能是 literature-management-agent（其原始 CLI 会生成“带理由的分类提案”并在写入前备份库；仓库 README）。请 Codex 确认，并说明它按什么规则建了 01–06 分类、选了哪些“核心参考”？|Codex / 负责人|
|2|阶段 A 的 6 条 AI-AAC 文献当时读到什么程度，为什么最后只留 Dietz？|负责人 / Codex|
|3|Wobbrock 2011（能力导向设计）在 v0.2.0 中引用，但 Zotero 中没有条目|负责人补入库|
|4|Garcia-Conde 2016、Iqbal 2024、Control Bionics 专利、Candrea 2024 等 12-14 新增的相近工作尚未入库|负责人决定是否入库|
|5|负责人 review 过的 literature review list 在哪里？[literature-management-agent](https://github.com/TZ-StreamPower/literature-management-agent) 是负责人为整理 Zotero 而建的工具，它把复核过的分类决定、证据摘录与综述矩阵存在本机被 Git 忽略的 `workspace/research-workspace/`，仓库里没有。若要用作选文理由的一手证据，需负责人授权读取该本机目录（只读）|负责人 / Codex|
|6|Zotero 中有重复条目：Dietz 2020（10 / 14）、CTRL-labs 2024（36 / 37）、Judge 2025（29 / 73）|负责人合并（Claude 不改库）|

[针对 §4 的核对结果](../rmms/codex-literature-request.md#codex-audit-2026-12-14)。历史判断与证据不足处保留原标签。
