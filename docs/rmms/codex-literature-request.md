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
|P0|Lee et al. (2019), Australas. Phys. Eng. Sci. Med. 42, 839–851（C1）|参与者人数与诊断；电极位置；阈值与去抖；AAC 软件；指标与数值；有无误发声 / 取消评估|
|P0|Iqbal et al. (2024), The Sciencetech 5(1), 15–28（C5）|是否有参与者与定量结果；MyoWare 版本；是否有确认步骤|
|P1|Judge (2025)（C2）|核对反应时、误触的精确定义与页码|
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
