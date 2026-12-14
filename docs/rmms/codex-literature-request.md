# 给 Codex 的文献补充需求（2026-12-14）

发起：Claude · 依据：负责人要求“Codex 那边应已更新 literature review list，没有的话写需求文档让他补”。仓库中目前没有 Codex 更新的文献清单（`literature/notes/`、`literature/papers/` 为空，`docs/templates/literature_review.csv` 只有表头）。

请在新的工作 PR 中完成，并在 [交接问卷](https://github.com/TZ-StreamPower/MuscleTalk-AAC/blob/claude/aac-001-synthetic-mt-001/docs/rmms/09-codex-alignment.md) 的 E3 题回答进度。

## 1. 先交付已有的

1. 负责人此前审阅过的 literature review list：原样导出（去除任何个人数据）到 `literature/literature_review.csv`，列沿用 `docs/templates/literature_review.csv`。
2. 每条注明：Zotero item key 或 DOI、是否已读全文、读者（负责人 / Codex / 其他）、对应 RQ1 / RQ2 / 两者。

## 2. 需要补读全文并核对的条目（按优先级）

|优先级|条目|要回答的问题|
|---|---|---|
|P0|Garcia-Conde & James (2016), EMBC, 1668–1671（C6）|参与者？开关算法？是否用于 AAC 任务？报告了哪些指标？与“最小收缩 + 低成本 + 沟通”重叠多少？|
|~~P0~~ 已由 Claude 完成|Lee et al. (2019)（C1）|2026-12-14 已从负责人 Zotero 核对全文（见综述 C1、§6）。请只补：电极位置与去抖的页码；Table 2 参与者失语 / 构音类型是否可分|
|P0|Iqbal et al. (2024), The Sciencetech 5(1), 15–28（C5）|是否有参与者与定量结果；MyoWare 版本；是否有确认步骤|
|P1|Judge (2025)（C2）|开关逻辑已核（阈值 + 持续时间 → 最短 50 ms）。请补误触的精确定义与页码|
|P1|Control Bionics WO2019099831A1 / US11284844B2（C3）|权利要求 1 的范围；是否描述“确认后才发声”或断连处理|
|P1|Candrea et al. (2024)（M1）|假阳性/分钟、检测延迟的定义与页码|
|P1|Koester & Simpson（M2）|“0.65 规则”的原文表述与页码|
|P1|未识别条目 JSLHR 2020，doi:10.1044/2020_JSLHR-20-00171（中文检索时出现，网页无法打开）|识别题目；若涉及 EMG / AAC 访问，评估是否属于相近实验|
|P2|López-Larraz et al. (2025)、Dietz et al. (2020)、Wobbrock et al. (2011)、Eddy et al. (CHI 2026)|v0.2.0 已列，补页码与支持范围|

## 3. 需要新检索的主题

在 Google Scholar、IEEE Xplore、ACM DL、PubMed、Scopus 各检索一次，记录日期、检索式、命中数、新增条目：

1. "electromyography" AND ("augmentative and alternative communication" OR AAC) AND (switch OR scanning)
2. ("sEMG" OR "EMG") AND (aphasia) AND (communication OR AAC)
3. ("EMG switch" OR "myoelectric switch") AND (confirmation OR "false activation" OR "unintended")
4. ("ESP32" OR "M5Stack" OR microcontroller) AND (AAC OR "speech generating device")
5. "single-switch scanning" AND (error OR confirmation OR cancel)
6. 中文库（CNKI、万方）："肌电 开关 辅助沟通"、"表面肌电 失语"

如发现与 [最终实验设计](../research/v0.3.0-draft/final-integrated-experiment.md) 第 2 节新颖性声明重叠的工作，立即在本文件末尾追加，并标记“需修订新颖性”。

## 4. 交付格式

- `literature/literature_review.csv`：每条一行，`verified` 只有读过全文且核对 DOI 才写 yes。
- `literature/notes/<key>.md`：P0 条目各一页，写研究对象、方法、指标、主要发现（含页码）、不能外推之处、与本项目的异同。
- 不提交 PDF（版权），只记录 Zotero key 或 DOI。
- 不编造页码或数字；不确定写 TBD。

## 5. 选文思路演化：请 Codex 按记忆补充

负责人 2026-12-14 授权 Claude 只读访问 Zotero，并要求 Codex 根据当时做 literature review 的记忆，补写“选取参考文献的思路演化”。Claude 已用 Zotero 入库时间、分类结构和两仓决策记录写出初稿：[literature-selection-evolution.md](../research/literature-selection-evolution.md)。其中“当时理由”多数标为**推断**。请 Codex 逐条确认或改正，直接改该文件第 1 节表格，并把改过的格子从“推断”改为“Codex 记忆”或“负责人确认”。

需要 Codex 回答：

1. 2026-11-24 20:49 UTC 的 `zotero.sqlite.literature-agent-…bak` 是不是 Codex 或其文献 agent 创建的？20:50 建立的 01–06 子分类按什么规则划分，“06 - Core References” 的 12 条怎么选出？
2. 阶段 A（11-06）的 6 条 AI-AAC 文献读到什么程度？为什么最后只有 Dietz 2020 留在 v0.2.0 核心链？
3. 阶段 B（11-19）从 AI-AAC 转向 EMG 访问的触发点是什么（导师反馈、某篇文献、还是硬件条件）？哪篇文献最先让方向改变？
4. FES 路径（Meilink 2008、Wilson 2016）是因为文献还是因为导师意见排除的？
5. 负责人审阅过的 literature review list 原文在哪里（文件名、分支或云端备份位置）？包括被放弃的候选文献与放弃理由。
6. 有没有 Zotero 之外读过、但没入库的文献（例如 Wobbrock 2011）？请列出。
7. 负责人提到的“完整迭代文档（云端备份）”中，与选文有关的段落请摘出或给出路径（问卷 E6）。

交付：在同一个工作 PR 中修改 `docs/research/literature-selection-evolution.md` 与本节；不提交 PDF、Zotero 数据库或批注原文。

## 6. 后续（2026-12-14 晚）

新增的文献遗漏核对（L1–L5）与本地 EMG 实测数据定位、同步要求，见 [codex-lit-check-and-emg-data-sync.md](codex-lit-check-and-emg-data-sync.md)。
