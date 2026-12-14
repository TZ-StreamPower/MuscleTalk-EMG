# MuscleTalk-EMG · Claude 首次接手

> 启动短句　读取 CLAUDE.md，接手当前任务，按验收条件完成第一轮并用中文汇报。

MuscleTalk 探索怎样让表达困难且上肢操作受限的卒中后失语成人，用一次有意激活控制便携双语 AAC。先验证能否在 Yes / No 扫描中选择、取消和明确确认。信号检测不能直接推断语言意图。当前课程只做工程验证与评估计划。

## 从哪里开始

1. 以本仓 [AGENTS.md](../../AGENTS.md) 为约束，按 [协作规则](../../.handoff/OPERATIONS.md) 读取 [当前任务](../../.handoff/task.json)。历史工作单只作背景。若任务 ID 已更新，直接跟进新任务，跳过下方旧用例。
2. 记录当前分支、HEAD 与已跟踪改动。安装 PR #1 未合入时，从 `docs/agent-handoff-v1` 读取交接文件。合入后使用 `main` 或其后续工作分支。不要覆盖已有修改、自动切换分支或假定本地与远端一致。
3. 运行 `python .handoff/sync.py --check`。如 gh 已登录，用 `python .handoff/sync.py --live` 只读核对两仓开发基线。该命令不显示未合入的 PR 内容。无法联网时记录已知 SHA 和未核实项，继续静态检查。
4. 先读 [研究范围](../../RESEARCH_SCOPE.md)、[数据治理](../DATA_GOVERNANCE.md)、[v0.2.0](../research/v0.2.0/README.md)，再比对 [分类状态](../../software/classification/threshold.py)、[网关](../../software/aac_gateway/gateway.py) 与 [AAC 输入协议](https://github.com/TZ-StreamPower/MuscleTalk-AAC/blob/10e104c4863eae47c15130e4c23bd06475071f7b/shared/input-protocol.json)。

## EMG-001 · 第一轮交付

负责 RQ1。基于现有源码写出 SYNTHETIC-MT-001 的状态映射表，检查 Python 命令输出与 AAC 信号输入的差异。下表是需要核查的候选规则。

|识别状态|检查项|
|---|---|
|TRUE|激活事件可否编码为 SWITCH，在哪层转换成 SELECT|
|FALSE|明确当前未映射语义，禁止把它直接当作用户回答 No|
|IDLE|确认静息来源可靠后才考虑 REST。缺包不等于静息|
|REJECT / 断连|无选择，不解锁，重连后先验证静息|

列出重复包、持续保持、过早重触、重连及有效静息的预期输出，逐项标明序号、置信度、不应期和重置由哪层处理。若 AAC-001 轨迹未发布，先完成静态映射，明确列出待对齐项。不要运行旧采集脚本、实现算法或修改固件。

## 跨仓交接

顺序为 AAC-001 定义轨迹 → EMG-001 对齐信号 → AAC 回放并定位首个差异。两仓共享用例 ID，分别维护状态。查阅 [AAC 配套 PR](https://github.com/TZ-StreamPower/MuscleTalk-AAC/pull/1) 和 [对方接手说明](https://github.com/TZ-StreamPower/MuscleTalk-AAC/blob/docs/agent-handoff-v1/docs/rmms/START-HERE.md)。分支清理后从配套 PR 的 Files changed 查阅，避免依赖固定本地路径。

首次回复直接给出任务 ID、核对的 SHA、验收表、未实测部分、待交接事项与下一步。遇到缺失证据明确标记。未经授权不提交、不推送、不访问私人实验目录。获得工作 PR 授权后，按协作规则更新任务和日志，附可复核的提交或测试链接。不要把安装 PR 或机器人草稿当作实验记录。

[研究目录](README.md) · [本仓安装 PR](https://github.com/TZ-StreamPower/MuscleTalk-EMG/pull/1)

## 论文协作

[论文迭代档案](https://github.com/TZ-StreamPower/EMG-MCI-AAC-RMMS-Individual-Project/tree/91d5810b608121ef7a7988f750166bd1ef3904f8/report) · [PAPER-001](https://github.com/TZ-StreamPower/EMG-MCI-AAC-RMMS-Individual-Project/blob/91d5810b608121ef7a7988f750166bd1ef3904f8/report/06-handoff.md) · [最新论文 PR](https://github.com/TZ-StreamPower/EMG-MCI-AAC-RMMS-Individual-Project/pull/1)

论文工作以原研究仓 report/ 为入口。每轮提交注明实际版本、预期与实测差异、可公开证据、局限和对应图号。关注图 3 和表 1 的校准、拒绝与事件单位。 两端都以 SYNTHETIC-MT-001 标识同一用例。--live 会额外查询论文 PR 的当前 head 和状态，查询失败时按上述链接人工复核。独立的论文改动不会触发本仓 push 工作流。
