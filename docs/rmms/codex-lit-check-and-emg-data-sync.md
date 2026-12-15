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

## 3. 同步：原始数据与图都进仓库（负责人决策 D007）

负责人 2026-12-14 19:48 UTC 在项目线程中决定“原始数据也进仓库”，已记为 `iterations/decision_log.csv` D007，并在 [DATA_GOVERNANCE.md](../DATA_GOVERNANCE.md)、AGENTS.md、RESEARCH_SCOPE.md 写入例外；`.gitignore` 已放开 `data/raw/self-test/`。例外**只覆盖负责人本人（P001）的自测记录**。

|类别|示例|放到哪里|
|---|---|---|
|原始记录|`*_packets.csv`、`*_<status>.csv`、`*_events.csv`、`*_trials.csv`、`*_metrics.csv`、`*_summary.json`|`data/raw/self-test/<YYYY-MM-DD>_experiment_0X_<run>/`，保留原文件名|
|清单|原始本地路径、新路径、大小、修改日期、原文件 SHA-256、行数、协议、试次数、是否有效（D4）|`results/tables/self-test-inventory.csv`|
|聚合结果|balanced accuracy、混淆矩阵计数、阈值|`results/tables/self-test-summary.csv`|
|图|`_waveform`、`_features`、`_confusion` 的 PNG，以及 D3 的分析图|`results/figures/self-test/<日期>_<实验>_<图类型>.png`，`README.md` 每张一句说明（实验、日期、是否有效、对应 H1/H2）。PDF 版不提交（`*.pdf` 被忽略）|

操作顺序：

1. 用 shell 复制文件（不要把记录内容打印或贴进任何 AI 会话，AGENTS.md 第 3 条仍然有效）。
2. 提交前检查并去掉：设备 MAC 地址（只允许占位符 `XX:XX:XX:XX:XX:XX`）、真实姓名、自由文本备注里的个人信息、绝对路径里的用户名。被修改过的文件在清单里注明“已清理”，SHA-256 仍记原文件的。
3. 文件名若命中 `.gitignore` 的其他规则（如 `**/participant*`、`**/raw_*.csv`），先改名；不要用 `git add -f` 绕过 MAC / 密钥类规则。
4. `iterations/iteration_log.csv` 为每次有效运行补一行（版本、目标、改动、证据指向清单行号）；失败或中断的运行也入库并在清单标“无效”，论文保留负面结果。
5. 提交前运行 `git status`、`git diff --cached --stat`，确认没有别人的数据、密钥或 `.env`。
6. 在 PR 描述里写明：这些是 pilot 前的探索记录，不是 v0.2.0 / v0.3.0 的正式实验结果。

不要做的事：不运行旧采集脚本；不提交负责人以外任何人的数据。

## 4. 回执（Codex 填写）

|#|结果|提交 / 路径|
|---|---|---|
|L1| | |
|L2| | |
|L3| | |
|L4| | |
|L5| | |
|D1–D4| | |
|原始数据已提交（路径 / 提交）| | |
|清单与图已提交| | |
