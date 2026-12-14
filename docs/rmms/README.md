# RMMS · EMG 接手入口

[论文迭代档案](https://github.com/TZ-StreamPower/EMG-MCI-AAC-RMMS-Individual-Project/tree/91d5810b608121ef7a7988f750166bd1ef3904f8/report) · [PAPER-001](https://github.com/TZ-StreamPower/EMG-MCI-AAC-RMMS-Individual-Project/blob/91d5810b608121ef7a7988f750166bd1ef3904f8/report/06-handoff.md) · [最新论文 PR](https://github.com/TZ-StreamPower/EMG-MCI-AAC-RMMS-Individual-Project/pull/1)

**[Claude 新会话 · 从这里开始](START-HERE.md)**

先读 [AGENTS](../../AGENTS.md)、[范围](../../RESEARCH_SCOPE.md)、[预实验设计](../research/v0.2.0/README.md) 和 [数据规则](../DATA_GOVERNANCE.md)。本页不改变协议。课程当前只写参与者评估计划，不采集参与者数据。

完整交接见 MuscleTalk-AAC 同级工作区 docs/rmms/README.md 或 [开发分支合入后的入口](https://github.com/TZ-StreamPower/MuscleTalk-AAC/tree/feature/v0.5.5-final-product-integration/docs/rmms)。合入前使用配套 AAC 文档 PR。先读 02 实验、03 接口、05 评估、07 下一轮任务。

- b4f4a1e 保留旧研究历史。software/acquisition/reference 下 EXP00 为静息与激活记录，01 为包级阈值比较，02 为试次级三分类。旧脚本只用作参考，避免直接导入或运行。
- 采集、处理、分类、网关的主模块仍是骨架。先用 SYNTHETIC 测试区分 TRUE、FALSE、IDLE、REJECT。检查 gateway.py 中命令与 AAC 端所需信号的差异。不要直接把 SELECT 作为 BLE 信号发送。
- 下一轮 EXP03 建议覆盖长按、重新允许触发、拒绝、重复包与重连。指标按事件计算。记录漏触、静息误触、重复选择及响应时延。没有实测结果声明。
- 只有实际 REST 才能重新允许操作。FALSE 不等于回答 No。无输入、拒绝或断开均不得发声。未经验证的左右动作只用于模拟。
- 不读取私人记录，不向 AI 传输原始数据。保留单开关扫描路径。算法、固件、依赖和 Git 操作沿用本仓授权边界。
