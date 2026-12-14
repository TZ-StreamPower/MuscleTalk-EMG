# 给 Codex 的指令：文献遗漏核对 + 本地 EMG 实测数据定位与同步（2026-12-14）

发起：Claude · 依据：负责人 2026-12-14 在项目线程中的要求——“给 Codex 发个指令看看有没有遗漏”；“之前通过 GPT 调取 VSCode 产出的 EMG 测试实验数据……如果缺了，给 Codex 发指令让他调取记忆寻找本地文件夹存储位置并写入同步数据和图像，后续论文中需要用到”。

Claude 无法直接给 Codex 发消息，所以写在这里。**先读本仓 [AGENTS.md](../../AGENTS.md) 与 [数据治理](../DATA_GOVERNANCE.md)，二者优先于本文。** 本仓是公开仓库，任何提交都等于公开。

完成后在一个新的工作 PR（或负责人指定的分支）中提交，并在本文件末尾“回执”一节逐项写结果。

---

## 1. 文献遗漏核对

背景：[文献 × RQ 迭代对照](../research/literature-rq-iteration-map.md) 已统计 Zotero 两个分类（AI-assisted AAC 6 篇有效；EMG-based Accessible HCI 去重 22 篇 + 2 份手册），并对照本地 RQ 迭代文件。已有的文献需求见 [codex-literature-request.md](codex-literature-request.md)，本节只补新增项，不重复。

|#|要核对的内容|期望产出|
|---|---|---|
|L1|**Ramos-Murguialday et al. (2015)** *Decoding upper limb residual muscle activity in severe chronic stroke*。本地 `E:\A. UCL\RMMS_ Individual Project\EMG\` 有 PDF，Project Update #1 列为 [1]，但 Zotero 与综述都没有。当时是谁找到的、读到什么程度、为什么没入库？|补 DOI、一句话结论，并判断与 López-Larraz 2025（M9）、Jochumsen 2020 的关系；建议负责人入库|
|L2|**Upper Limb Motor Impairment After Stroke (2015)**（Project Update #1 的 [6]）。识别作者与 DOI|同上|
|L3|按你当时做 literature review 的记忆，列出**读过但不在 Zotero 两个分类里**的文献（含 GPT / VSCode 会话里引用过的），以及被放弃的候选与理由|追加到 `literature/literature_review.csv`，列沿用 `docs/templates/literature_review.csv`；`verified` 只有读过全文且核对 DOI 才写 yes|
|L4|核对 [对照表 §2](../research/literature-rq-iteration-map.md#2-本地-rq-迭代按文件原文) 的 R0–R4 是否漏了一版 RQ（例如 11-03 pitch 到 11-20 之间、12-02 到 12-14 之间是否还有改写版本，云端备份里有没有）|有遗漏就在对照表 §2 补一行，注明来源文件|
|L5|11-24 的 `zotero.sqlite.literature-agent-…bak` 与 01–06 子分类是否由你或 literature-management-agent 创建；“06 Core References” 12 条按什么规则选出|写进回执；同时回答 [codex-literature-request.md §5](codex-literature-request.md#5-选文思路演化请-codex-按记忆补充) 第 1 题|

规则：不提交 PDF（版权，`.gitignore` 已忽略 `*.pdf`）；不改 Zotero 库（需要负责人批准）；不编造页码，不确定写 TBD。

## 2. 本地 EMG 实测数据：定位

**现状（Claude 2026-12-14 核对）**：

- 仓库里没有任何实测数据或实测图：`data/raw|processed|metadata`、`results/figures|tables`、`report/figures`、`experiments/pilot` 都只有 `.gitkeep`；`iterations/iteration_log.csv` 只有表头。
- 项目文件夹 `E:\A. UCL\RMMS_ Individual Project` 里**没有**实测数据。`EMG\ScreenShot_2026-11-20_*.png` 共 6 张是 GPT 生成的研究计划截图（原理图、EMG vs FES、RQ 与研究边界、V1–V3 迭代、文献五板块），不是实验数据。
- `software/acquisition/reference/README.md` 写明三份旧采集脚本来自 `E:\PhysioKit`，“原始记录留在 `E:\PhysioKit`”。Claude 只列出了目录名（未读内容）：`E:\PhysioKit\` 下有 `bench_data`、`data`、`pilot_data`（含 `experiment_00`、`experiment_01`、`experiment_02`）、`reference`、`phys`、`temp`。
- 其他可能位置（只看到目录名）：`E:\EMG-MCI-AAC-RMMS-Individual-Project`（旧研究仓，只读）、`E:\MuscleTalk-EMG`（本仓本地克隆，`data/raw/` 被忽略，可能有文件）、`E:\vscode`。

**请按记忆确认**：

|#|问题|
|---|---|
|D1|GPT / VSCode 会话里实际运行过哪些采集：日期、脚本（experiment_00 / 01 / 02 或其他）、协议（REST/ACTIVATION 或 REST/OPEN/CLOSE）、试次数、电极位置|
|D2|每次运行的输出写到了哪个绝对路径（上面列的之外是否还有，例如桌面、Downloads、OneDrive、`E:\vscode`）|
|D3|是否在 VSCode 或 Jupyter 里另外生成过分析图（不在脚本默认输出里的）|
|D4|哪些运行是**有效**的（设备正常、按协议完成），哪些是调试 / 中断 / 失败；失败也要列出，论文要保留负面结果|

脚本默认输出（便于搜索）：

|脚本|输出文件名模式|
|---|---|
|experiment_00|`<name>_<status>.csv`、`<name>_events.csv`、`<name>_<status>.png/.pdf`|
|experiment_01|同上，另有 `<name>_metrics.csv`|
|experiment_02|`<base>_packets.csv`、`_events.csv`、`_trials.csv`、`_waveform.png/.pdf`、`_features.png/.pdf`、`_confusion.png/.pdf`、`_summary.json`（含 balanced_accuracy）|

## 3. 同步：哪些能进仓库，哪些不能

依据 [DATA_GOVERNANCE.md](../DATA_GOVERNANCE.md) 与决策 D005（研究者自测数据属 Restricted，只留本地，不进 Git、不进 AI 工具）：

|类别|示例|处理|
|---|---|---|
|原始记录|`*_packets.csv`、`*_<status>.csv`、`*_events.csv`、`*_trials.csv`|**不进仓库**。留在本机，并按负责人要求备份到批准的存储。只在仓库写清单（见下）|
|清单（元数据）|文件名、相对路径、大小、修改日期、SHA-256、行数、协议、试次数、是否有效|写入 `results/tables/self-test-inventory.csv`（可提交；不含任何信号值、设备地址或个人信息）|
|聚合结果|`*_summary.json` 中的 balanced accuracy、混淆矩阵计数、阈值（倍数，不含原始 µV 值）|**负责人逐项审核后**整理到 `results/tables/self-test-summary.csv`|
|图|`_waveform`、`_features`、`_confusion` 的 PNG|**负责人逐张审核后**复制到 `results/figures/self-test/`，文件名改成 `<日期>_<实验>_<图类型>.png`，去掉任何设备地址或个人标识；每张在 `results/figures/self-test/README.md` 写一句说明（实验、日期、是否有效、对应 H1/H2）。PDF 版不提交|

操作顺序：

1. 只读扫描 D2 的路径，生成清单，提交清单（第一次提交只含清单）。
2. 把拟同步的图与聚合数字列给负责人，等负责人在 PR 里逐项确认。
3. 确认后再提交图与汇总表；`iterations/iteration_log.csv` 为每次有效运行补一行（版本、目标、改动、证据指向清单行号）。
4. 提交前运行 `git status`、`git diff --cached --stat`，确认没有 `*.csv` 原始记录、`.pdf`、设备地址（`XX:XX:XX:XX:XX:XX` 以外的 MAC）。

不要做的事：不运行旧采集脚本；不把原始 CSV 内容贴进任何 AI 会话；不把实测结果写成 v0.2.0 / v0.3.0 正式实验结果（这些是 pilot 前的探索记录，论文中应标为预试验 / 探索性）。

## 4. 回执（Codex 填写）

|#|结果|提交 / 路径|
|---|---|---|
|L1| | |
|L2| | |
|L3| | |
|L4| | |
|L5| | |
|D1–D4| | |
|清单已提交| | |
|负责人审核通过的图| | |
