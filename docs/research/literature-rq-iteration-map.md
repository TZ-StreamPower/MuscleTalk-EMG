# 文献 × 研究问题迭代对照 · MuscleTalk（2026-12-14）

[文献综述](literature-review.md) · [选文思路演化](literature-selection-evolution.md) · [v0.2.0 研究问题演化](v0.2.0/research-question-development.md) · [最终实验设计草案](v0.3.0-draft/final-integrated-experiment.md) · [给 Codex 的核对与同步指令](../rmms/codex-lit-check-and-emg-data-sync.md)

本文把**已读完的核心文献的粗略结论**和**负责人本地的 RQ 迭代文件**逐版对上，回答两件事：每一版 RQ 依据了哪些文献；每组文献最后落到 RQ1 还是 RQ2。逐篇细节见综述 §6、§7，这里只给结论。

## 0. 来源与边界

|来源|读法|
|---|---|
|负责人 Zotero 库（2026-12-14 只读复制 `zotero.sqlite` 与 WAL，按分类计数，按 DOI 去重）|只读条目与分类，不改库|
|本地项目文件夹 `E:\A. UCL\RMMS_ Individual Project`（只读）|INITIAL PITCH 20261103、`EMG/` 截图（2026-11-20）、Project Update #1 20261121、`Research Question Development Docs/RQ 20261123.docx`、Project Update #2 20261201（v0.2.0 三份文档）|
|仓库已有记录|`iterations/decision_log.csv` D003–D006、综述 §1–§7|

原始文件、PDF 与截图不进仓库；下文只摘 RQ 原句和文献名。

## 1. 两个 Zotero 分类各有多少文献

|分类|题录条目|有效文献|说明|
|---|---|---|---|
|**AI-assisted AAC for Chronic Post-stroke Aphasia**|7|**6**|1 条空条目（key `YDP59ECH`，2026-11-06 建，无标题、无附件），建议删除。6 篇：Simmons-Mackie 2016、Dietz 2020、Anemaat 2024、Guo 2025、Bailey 2026、Al-Tamimi 2026|
|**EMG-based Accessible HCI**（含 01–06 子分类与 sEMG Handbook）|24|**22 篇 + 2 份手册**|按 DOI 去重：Dietz 2020、Judge 2025 各重复 1 条。22 篇中有 6 篇与 AI-AAC 分类相同（即上面 6 篇，放在子分类 01/04/06），所以 **EMG 方向独有 16 篇**。sEMG Handbook 下是 4 个独立 PDF 附件（Stepp Lab 校准手册、组装手册，各有英文版与中英对照版），不算题录|
|两个分类合计（去重）|—|**22 篇 + 2 份手册**|与综述 §7 的“去重后 22 篇 + 2 份手册”一致|

子分类计数（题录条目，含重复）：01 失语与运动障碍 12 · 02 sEMG 基础 10 · 03 MCI 10 · 04 AAC 与无障碍 HCI 5 · 05 实验方法 15 · 06 核心参考 12。

## 2. 本地 RQ 迭代（按文件原文）

|版本|日期|来源文件（本地）|研究问题原句|形态|
|---|---|---|---|---|
|前史|10-30|CareThread_Breakdown_Repair_v06_final.pptx|How might an AI-assisted AAC system support people with chronic post-stroke aphasia in identifying and repairing communication breakdowns during everyday conversations?|从需求检查到家庭沟通修复|
|R0|2026-11-03|INITIAL PITCH 20261103（CareThread V2 PRD）|AI 辅助 AAC：帮助慢性卒中后失语者表达意图、修复沟通误解|AAC · LLM · 沟通修复|
|R0a|11-03 / 11-18|CareThread_V2_PRD.md §2.1、CareThread_Mentor_Review_CN.docx §02|How might a simplified, context-based AAC interface support adults with chronic post-stroke expressive aphasia in repairing everyday communication breakdowns while maintaining autonomy?|两份原文相同，11-18 是复述，保持自主权|
|R1|2026-11-20 至 11-21|`EMG/` 截图（CareThread V3 研究计划）；Project Update #1《From AI-assisted AAC to sEMG-based Accessible HCI》|长期：*How can residual muscle activity be leveraged to design accessible human–computer interactions for people with post-stroke communication and motor impairments?* 近期：*How might a single-channel sEMG interface enable intentional and reliable input for a simple communication-related task when upper-limb movement is restricted?*（截图版：*How feasible is a single-channel sEMG interface for enabling intentional selection during an AAC communication repair task?*）|V1 AI-AAC → V2 实体控制器（按钮 / FSR）→ V3 sEMG 无障碍 HCI；FES 明确排除|
|R1a|11-20|CareThread_HCI_Project_Progress_Update.docx · Current exploratory question|How can a single-channel sEMG interface translate voluntary upper-limb muscle activation into a reliable, user-controlled command for a simple AAC communication repair task?|单次否定建议。用户主动拒绝与信号分类 REJECT 不是同一事件|
|R2|2026-11-23|`RQ 20261123.docx`《Exploring Single-Action Forearm sEMG as an Accessible Digital Input Method》|*How does individual calibration affect the reliability of single-action forearm sEMG as a digital input method?*|Arduino UNO R4；单动作（尝试握拳）；固定阈值 vs 个体校准阈值|
|R2a|12-01|Research_Question_Development_v0.1.0.docx §2|How reliably can a single-channel sEMG interface distinguish voluntary hand-opening and hand-closing attempts and translate them into binary commands for an existing AAC system?|外部 AAC 版本，先于 CoreS3 决定|
|R3|2026-12-01 / 12-02|Project Update #2：RQ Development v0.2.0、Experimental Design v0.2.0、Update Report #2|*How reliably can a single-channel sEMG-based muscle-computer interface translate voluntary muscle activity into binary commands for AAC?* 实验问题：张手 / 握拳能否在同一电极位区分；否则单次激活 + 自动扫描|MyoWare 2 + Wireless Shield → CoreS3 二元终端；H1–H3；n = 1 自测写入局限|
|R3a|12-03|ACM_Manuscript_PrePilot_v0.1.0.docx §1.1|How reliably can a single-channel surface electromyography (sEMG)-based muscle-computer interface translate voluntary muscle activity into binary commands for augmentative and alternative communication?|沿用 12-02 的问题。文稿 v0.1.0 ≠ 协议 v0.1.0|
|R3b|12-05 / 12-06|Research_Question_Development_v0.3.0_EN.docx §02 与 CN 版、MuscleTalk_AAC_Paper_Reference_v0.3.0_Bilingual.docx Fig. 2|RQ1: How reliably can single-channel surface electromyography (sEMG) translate limited voluntary muscle activation into binary interaction commands for accessible human–computer interaction? RQ2: How can a low-cost, portable ESP32-based AAC system be designed and iteratively developed to support basic communication tasks through minimal-input interaction?|双 RQ 已形成；12-06 转入论文结构，未批准 H4–H6|
|R4|2026-12-14|D003、D004、D005；v0.3.0 草案|**RQ1**：单通道 sEMG 能否把有限的自主激活可靠地变成二值交互命令（本仓）。**RQ2**：低成本便携 ESP32 AAC 系统如何设计与迭代，以最少输入支持基本沟通任务（MuscleTalk-AAC）|H1–H3 归 RQ1；H4–H6（D006 提案，未获批）关于沟通完整性与跨实现一致；LLM、深度学习写入局限|

一条线始终没变：**从“说什么”转向“怎么选”，再收窄到“一次有意激活能否可靠地成为一次被确认的选择”**。R2 提出的“校准是否提升可靠性”一直保留到现在的 H2。

## 3. 每一版 RQ 依据了哪些文献（粗略结论）

|版本|主要文献|粗略结论|对 RQ 的作用|
|---|---|---|---|
|R0|AI-AAC 分类 6 篇：Anemaat 2024、Dietz 2020、Simmons-Mackie 2016、Bailey 2026（Aphasia-GPT）、Al-Tamimi 2026（R-SPEAK）、Guo 2025|失语者把“沟通可及”排在需求前列；AAC 在失语康复中有正当位置；LLM 辅助 AAC 只有 3–5 人的定性先导；伙伴训练有效|确立人群与沟通动机。后来只留 Dietz、Anemaat 作背景，Bailey、Al-Tamimi 转为“局限 / 未来工作”（D004）|
|R1|Ramos-Murguialday 2015（**本地 PDF，未入 Zotero**）、Judge 2025、Cler 2016、Lee 2019、Stepp Lab 开关、Wobbrock 2011（**未入 Zotero**）、Meilink 2008、Wilson 2016、Simão 2019（思维导图底稿）、CTRL-labs|严重慢性卒中仍可能有可解码的残余 EMG；EMG 开关做 AAC 已有先例，所以“做一个 EMG 开关”本身不是贡献；EMG 触发 FES 属于康复，超出范围；高端多通道解码是上限而不是方法|问题从内容生成转到物理访问；排除 FES 与深度学习；确立“单通道 + 有意选择”|
|R2|López-Larraz 2025、Saponas 2008/2009、Amma 2015、Eddy 2026、Jochumsen 2020（11-24 入库）|残余 EMG 的可用性因人而异（López-Larraz：准确率与损伤程度相关）；电极移位会让跨会话准确率明显下降（Amma）；免校准 MCI 需要大规模多通道数据（Eddy）|支撑“个体校准”成为研究变量，即今天的 H2|
|R3|v0.2.0 核心链 8 条：Dietz、Wobbrock、López-Larraz、Stepp Lab、Judge、Eddy、CoreS3、MyoWare|EMG 开关的主要问题是误触与设置负担（Judge），不能只报准确率；Stepp Lab 提供电极放置与每次使用前校准流程|评价指标加入误触、漏触、设置负担；输出改为自建 CoreS3 终端|
|R4|综述 §1 相近实验 C1–C11、方法 M1–M13；Zotero 第二轮全读（§7）|与“EMG 开关驱动 AAC”直接重叠的只有 Lee 2019、Judge 2025、Cler 2016、Stepp Lab；没有一篇评估确认 / 取消、误发声或断连后的旧答案|RQ1 保持技术可行性；RQ2 的贡献落在沟通完整性评估 + 开放嵌入式终端 + 分层首差定位|

## 4. 文献组到 RQ1 / RQ2 的落点

|文献组（Zotero 子分类）|RQ1（sEMG → 二值命令）|RQ2（ESP32 AAC 设计）|论文章节|
|---|---|---|---|
|01 失语与运动障碍|López-Larraz、Jochumsen（残余 EMG 可用）|Anemaat、Dietz（人群与需求）|Introduction|
|02 sEMG 基础 + sEMG Handbook|Simão、Stepp Lab 手册（包络、阈值、电极放置、校准）|—|Method（RQ1）|
|03 MCI|Saponas、Amma、Eddy（术语、校准与电极移位）；CTRL-labs、Wei、DexEMG 作对照|—|Related Work|
|04 AAC 与无障碍 HCI|Lee 2019、Cler 2016（EMG → AAC 先例）|Lee 2019、Bailey（扩展方向）|Related Work、Discussion|
|05 实验方法|Judge 2025（误触、最短激活时间）|Judge、Wilson（对照设计的必要性）|Method、Evaluation|
|06 核心参考|上表中的必引项|同左|全文|
|AI-assisted AAC|—|Bailey、Al-Tamimi 仅作局限 / 未来工作|Limitations|

## 5. 对照中发现的遗漏（请 Codex 核对，见指令文档 §1）

1. **Ramos-Murguialday et al. (2015)** *Decoding upper limb residual muscle activity in severe chronic stroke*：本地 `EMG/` 有 PDF，R1 的进展反思把它列为 [1]，但 Zotero 和综述都没有。
2. **Upper Limb Motor Impairment After Stroke (2015)**：R1 进展反思的 [6]，Zotero 和综述都没有，已定位 Preeti Raghavan，10.1016/j.pmr.2015.06.008。
3. **Wobbrock et al. (2011)**：v0.2.0 必引，Zotero 没有（选文演化 §4 已记）。
4. Project Update #1 文件夹里的 `s12984-025-01687-9.pdf` 就是 López-Larraz 2025，`Impact of EMG-triggered…` 就是 Meilink 2008，均已在 Zotero，不算遗漏。
5. AI-AAC 分类的空条目 `YDP59ECH`；EMG 分类的重复条目（Dietz、Judge）。

补核见 [Codex 回执](../rmms/codex-lit-check-and-emg-data-sync.md) 与 [论文仓来源索引](https://github.com/TZ-StreamPower/EMG-MCI-AAC-RMMS-Individual-Project/blob/91d5810b608121ef7a7988f750166bd1ef3904f8/report/01-sources.md)。表内字母后缀是回溯索引，非历史版本号。早于文献入库的 RQ 所对应的后续论文仅作回顾性解释。§3 的“没有一篇”仅限本次核查范围，不能外推到所有文献。
