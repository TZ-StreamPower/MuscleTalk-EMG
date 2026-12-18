# 预实验记录（2026-12-03 至 12-04）· 入库索引

负责人 Tony 于 2026-12-18 上传了 [EMG_MCI_AAC_Experimental_Handoff_v1.0.0.md](EMG_MCI_AAC_Experimental_Handoff_v1.0.0.md)，内容包括实验数据所在目录、实验设计和推进记录。本目录把它收进仓库，并把其中的数字整理成可以复算的表。

## 入库了什么

|文件|内容|处理|
|---|---|---|
|[EMG_MCI_AAC_Experimental_Handoff_v1.0.0.md](EMG_MCI_AAC_Experimental_Handoff_v1.0.0.md)|交接原文：v0.2.0 RQ/H1–H3、本机数据与代码地图、硬件与安全、BLE 接口、Bench、EXP00–02、EXP03 设计、写作对接、未决事项|只把 BLE 设备地址换成占位符，正文没有其他改动|
|[results/tables/EXP02_P001_trials.csv](../../../results/tables/EXP02_P001_trials.csv)|EXP02 的 18 个 HOLD 试次：特征、有效包数、预测|按原文 §9.3 转录，属于负责人本人（P001）的试次级数据，按 D007 入库|
|[results/tables/pre-pilot-summary.csv](../../../results/tables/pre-pilot-summary.csv)|Bench、EXP00、EXP01、EXP02、事后二元、EXP03 各一行：评价单位、分母、指标、证据级别、状态|各实验的分母不同，不能互相比较（原文 §11.1）|
|[tests/test_pre_pilot_tables.py](../../../tests/test_pre_pilot_tables.py)|从试次表复算 EXP02 预测、三分类 BA 55.56%、事后二元 BA 83.33%、有效包数 41,966|全部与原文一致|
|`iterations/iteration_log.csv` PP-00…PP-04|Bench → EXP00 → T005 修正 → EXP01 → EXP02 的迭代记录|—|
|`iterations/decision_log.csv` D008|EXP02 之后放弃 OPEN/CLOSE 双指令，优先走单开关 + 自动扫描|由 Claude 依据原文 §9.7 记录，**需负责人确认**|

参与者编号：原文中的 SELF01 / P01 与 D007 中的 P001 是**同一人**（负责人本人），只有一次历史 session。

## 关键结论（原文的证据级别照搬）

- **H1**：EXP00 的 T002、T005 能看到明显激活（截图证据）；T001 质量差，T003 不完整，T004 被误标为 complete，修正后的脚本加入了逐阶段 gap 检查。
- **H2**：EXP01 一次运行，数据包级 BA：固定阈值 3400 为 50.00%，当次校准为 99.96%。固定阈值是从图上目测的，高于本轮所有信号，所以这个差异不能推广到所有固定阈值方法。
- **H3 / 设计决策**：EXP02 held-out 三分类 5/9（BA 55.56%），没有一次预测为 OPEN；把 OPEN 和 CLOSE 合并后（事后重编码）为 8/9（BA 83.33%）。结论是走单开关路径，这也是现在 `binary-autoscan` 研究档案和 EMG-003 串口桥采用的方案。

## 和当前工作的衔接

- **EXP03（原文 §10，PROPOSED）就是这次的终测。** [EMG-003 串口桥](https://github.com/TZ-StreamPower/MuscleTalk-EMG/pull/6) 的 `calibrate` 用的是 EXP01 同一个当次阈值公式（静息和激活中位数的中点）。`live` 实现了“一次激活只发一个事件、放松后才重新可用、断流时什么都不发”，日志可以算原文 §10.3 的成功触发率、误触发率和提示到事件的延迟。
- 原文建议的双阈值迟滞（T_on > T_off）现在没有实现：串口桥用单阈值加持续时间去抖（T_on 150 ms，T_rest 300 ms）。是否需要迟滞，等终测日志出来再决定。
- BLE 接口（数据 UUID `f3a56edf-…`、ASCII 数值）和串口桥一致。设备名是 `MyoWareSensor1`。

## 没有入库的东西（以及原因）

- **原始记录**（`E:\PhysioKit\bench_data`、`pilot_data\experiment_00/01/02` 下的 packets、events、metrics、PNG）：D007 允许入库，但必须在负责人电脑上用 shell 复制、去掉设备地址，不能经过 AI 会话读取内容。这是 Codex 的任务，见 [codex-lit-check-and-emg-data-sync.md](../../rmms/codex-lit-check-and-emg-data-sync.md) §3 和原文 §2.3 的只读盘点命令。
- 原文 §14.1 提到的截图（`Figure_1*.webp` 等）不在上传内容里。
- 原文 §14.3 的未决事项仍然未决：E 盘清单与哈希、EXP00/01 原始 CSV 复算、T003/T004 归属、固件版本和采样率、电极位置和增益记录、伦理与安全确认。
