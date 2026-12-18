# EMG–MCI–AAC | 实验研究、数据资产与开发交接

**Research Methods and Making Skills (RMMS) · Individual Project**  
**Handoff v1.0.0 · 2026-12-18**  
**历史实验记录覆盖：2026-12-03 至 2026-12-04（英国本地时间）**  
**接收者：Codex / Claude Code / 项目维护者**

> **仓库副本说明（2026-12-18）：** 负责人 Tony 于 2026-12-18 上传本文，要求补充进仓库。除 BLE 设备地址替换为占位符外，正文未作改动。本文中的 `E:\` 路径是负责人本机路径，云端与 GitHub 中并不存在。索引与入库说明见 [README](README.md)。

> **交接目的：** 恢复已有研究上下文、定位 Windows 本地实验数据与代码、复核预实验结果，并在不破坏既有成果的前提下，将真实肌电证据与后续 MCI / AAC 开发衔接起来。本文是历史实验基线和任务交接，不是最新 GitHub 状态报告，也不是正式临床研究结论。

## 0. Executive summary / 接手时先读

| 事项 | 截至历史实验记录的状态 | 开发决策 |
|---|---|---|
| MyoWare 2 + Wireless Shield | 电池独立供电初步通过；BLE 实机广播、GATT 连接、ASCII 通知已验证 | 优先保留已工作的固件；不要默认重新烧录 |
| Python / PhysioKit | PhysioKit 2.1.0 GUI 成功启动；官方 EDA 示例 CSV 绘图成功；自定义 Bleak 采集已运行 | 复用 E 盘 Python 3.12 环境；PhysioKit 作为方法参考，而非原生 EMG 驱动 |
| Bench Test | 完成 15 秒接收和绘图 | 仅通信证据，不作为人体肌电 |
| EXP00 | T001–T005 五次尝试；存在低质量、部分采集和误标 complete；T005 波形覆盖约 30 秒 | 保留所有试次；基础激活可行性初步成立，须复核原始 CSV |
| EXP01 | 一次 60 秒校准/评价；固定阈值 BA 50.00%，当次校准 BA 99.96% | 有价值的单次、数据包级预实验；不是正式性能或临床结论 |
| EXP02 | 18/18 试次通过脚本检查；9 个 held-out 试次中 5 个三分类正确，BA 55.56% | 当前单通道、单特征方案不支持可靠双手势控制；保留负结果 |
| EXP02 事后二元重编码 | 8/9 正确，BA 83.33% | 仅探索性重编码，不是独立训练的二分类器 |
| EXP03 | 实时二元触发可靠性已提出，当前交接证据中未确认执行 | 先盘点本地及 repo 是否已有实现；若未完成，按第 10 节推进 |
| AAC | 研究目标为 CoreS3 嵌入式 Yes/No；当前历史数据没有证明实时 AAC 任务成功率 | 优先验证 ACTIVE→SELECT、REST→IDLE 的单开关路径，之后再验证实际终端 |

**证据分级：** `SOURCE` = 已重新阅读研究设计源文件或代码；`CSV` = 本次直接复核上传的试次级 CSV；`SCREENSHOT` = 当时终端或波形截图；`HISTORICAL` = 对话中已执行的操作、路径或代码记录；`PROPOSED` = 未执行或待验证的设计。`complete` 是采集脚本的状态，不等于人体信号质量、样本完整性或假设已得到验证。

## 1. 项目定位、研究问题与假设（v0.2.0 基准）

基准文档为 2026-12-02 的 `Research_Question_Development_v0.2.0.pdf`（3 页）及 `Experimental_Design_EN_v0.2.0_Monochrome.pdf`（4 页）。本次重新读取了两份文档，保留原研究措辞。课程最终提交要求及最新文档版本需要项目维护者另行核对。

### 1.1 Research context

- 目标应用情境：慢性中风后失语（chronic post-stroke aphasia）并伴有上肢运动受限（upper-limb motor impairment）。
- 原始方向从 AI-assisted AAC / communication repair，收敛至 **communication access**：通过可利用的自主肌肉活动实现用户自主选择，而非自动推断语言、替用户表达或恢复运动。
- 导师反馈后，保留单通道 sEMG，先验证轻量阈值识别；输出从外部 AAC 应用收敛至 M5Stack CoreS3 内置 Yes/No 界面。
- 采用 Ability-Based Design 作为设计依据，不要求用户必须完成标准手势或按压传统机械按钮。
- 排除 FES、BCI、深度学习、多通道 EMG 和作为研究任务的完整 AAC 软件开发。较丰富的 AAC 产品功能如已存在于工程仓库，应与本研究最小验证范围分开，不应被删除或冒充已验证结果。

### 1.2 Research question（原文）

> How reliably can a single-channel surface electromyography (sEMG)-based muscle-computer interface translate voluntary muscle activity into binary commands for augmentative and alternative communication?

**Experimental question：** Can attempted hand opening and closing be distinguished at one fixed electrode placement? If not, can one reliable voluntary activation support Yes/No selection through automatic scanning?

### 1.3 Hypotheses（原文与当前证据）

| ID | 原始 testable expectation | 当前证据与边界 |
|---|---|---|
| H1 | Voluntary activity produces envelope amplitudes distinguishable from rest. | EXP00 多次可见激活响应；EXP01 当次阈值区分表现较高；支持继续验证，但未完成正式测试。EXP02 也显示弱激活、漂移与误触发风险。 |
| H2 | Session-specific calibration improves activation balanced accuracy over a fixed threshold on the same test data. | EXP01 在同一 held-out block 上显示单次差异；固定阈值仅为候选且未经充分优化；须跨 session 比较并按试次或窗口预定义评价。 |
| H3 | A viable recognition pathway enables successful predefined binary AAC tasks; direct two-command mapping is conditional on separability. | EXP02 促使优先验证单开关路径；尚无该历史记录中的 AAC task success、真实终端延迟或误选证据。 |

原设计提出的 null hypotheses：H1 无系统性幅值差异；H2 校准不提高 balanced accuracy；H3 任务成功率未达到预定义工程目标。Single-switch scanning 是 fallback 设计，不是新增的独立假设。

### 1.4 原正式实验计划与实际预实验的区别

| 项目 | v0.2.0 原计划 | 目前实际 |
|---|---|---|
| Pilot | Rest / attempted opening / closing 各约 10 次；不同位置分别探索，选定固定位置 | EXP00–02 为分阶段探索性实验；EXP02 每类 6 次（校准 3 + 评价 3） |
| Formal test | 3 sessions × 每个保留状态 20 trials / session | 未在本次证据中确认完成 |
| 工程目标 | 激活 balanced accuracy ≥90%；AAC task success ≥90% | 原提议目标；须在正式测试前冻结，不是临床标准 |
| 参与者 | 研究者自测，n=1 | SELF01；同一人、同一历史 session 标识 P01，不应当作多个参与者 |
| 范围 | 技术可行性 | 不宣称患者疗效、临床适用性、群体泛化或意图解码 |

**重要限制：** 健康研究者的轻微/不完整自主动作只能近似某些功能性访问限制，不是中风或失语症临床模拟，不能复现偏瘫、痉挛、疲劳或异常肌肉募集。未读取到正式伦理批准文件；任何新人体实验须先核对学校伦理与安全要求。

## 2. 本地数据及代码资产地图（最高优先级）

以下路径均来自历史实验代码、终端输出及截图。**本次无法直接读取用户 Windows E 盘；请 Codex / Claude 在本地实际执行只读盘点，确认文件仍在、完整且未迁移。** 不要把本文路径误认为云工作区或 GitHub 内已有文件。

### 2.1 数据根目录

```text
E:\PhysioKit\
├── bench_data\                           # 非人体 BLE bench test
│   ├── bench_<YYYYMMDD_HHMMSS>.csv
│   └── bench_<YYYYMMDD_HHMMSS>.png
├── pilot_data\                           # 人体自测原始数据及派生结果（私有）
│   ├── experiment_00\                    # T001–T005；含 partial 和低质量记录
│   ├── experiment_01\                    # 阈值校准、评价、指标
│   └── experiment_02\                    # 随机化三分类、试次特征、混淆矩阵
├── experiment_00.py                      # 初版采集脚本
├── experiment_00_checked.py              # T005 完整性检查版（历史生成路径）
├── experiment_01.py                      # 阈值校准脚本
├── experiment_02.py                      # 动作可分性脚本
├── ble_off.txt                           # 开关电源 BLE 对照扫描
├── ble_on.txt
├── phys\                                 # Python venv
│   └── Scripts\python.exe
├── Python312\                            # 基础 Python 安装
├── reference\                            # PhysioKit 官方参考仓库
│   ├── configs\
│   ├── sample_data\
│   └── src\PhysioKit2\analysis_helper\
│       ├── phys_analysis_eda.ipynb
│       ├── phys_analysis_ppg.ipynb
│       └── phys_analysis_resp.ipynb
├── pip-cache\
└── temp\
```

`<...>` 为文件名占位符，并非字面文件名。没有确认 EXP03 已有目录或脚本，不要将计划路径当成已存在。历史运行中 E 盘的研究工程与 PhysioKit 是不同目录；研究文档指定 research repo 为 `EMG-MCI-AAC-RMMS-Individual-Project`，VS Code Recent 曾显示该工程在 E 盘，候选工作区 `E:\EMG-MCI-AAC-RMMS-Individual-Project` 须本地核实。后续 MuscleTalk-AAC 应用仓库属于相关但不同的开发上下文；不要未经检查就合并目录或替换其现有固件。

### 2.2 各实验文件名和数据模式

**Bench Test**：`E:\PhysioKit\bench_data\bench_*.csv`、`bench_*.png`。列：

```text
packet_index,host_elapsed_s,raw_hex,signal_value
```

**EXP00**：`E:\PhysioKit\pilot_data\experiment_00\`

```text
EXP00_SELF01_P01_T001_<timestamp>_<complete|partial>.csv
EXP00_SELF01_P01_T002_<timestamp>_<complete|partial>.csv
EXP00_SELF01_P01_T003_<timestamp>_<complete|partial>.csv
EXP00_SELF01_P01_T004_<timestamp>_<complete|partial>.csv
EXP00_SELF01_P01_T005_<timestamp>_<complete|partial>.csv
EXP00_SELF01_P01_Txxx_<timestamp>_events.csv
EXP00_SELF01_P01_Txxx_<timestamp>_<complete|partial>.png
EXP00_SELF01_P01_Txxx_<timestamp>_<complete|partial>.pdf
```

匹配实际时间戳；可能存在重跑或同一 trial ID 的多个文件，不要只选择最后一份，也不要假设每个预期文件都存在。原始数据列：

```text
packet_index,host_elapsed_s,participant,session,trial,phase_id,condition,raw_hex,signal_value
```

事件列：`phase_id,host_elapsed_s,event`。

**EXP01**：`E:\PhysioKit\pilot_data\experiment_01\`

历史终端明确显示数据文件：

```text
E:\PhysioKit\pilot_data\experiment_01\EXP01_SELF01_P01_T001_20261204_014027_649669_complete.csv
```

同一 stem `EXP01_SELF01_P01_T001_20261204_014027_649669` 的 `_events.csv`、`_metrics.csv`、`_complete.png`、`_complete.pdf` 是脚本预期输出，仍需核实存在性。

```text
packet_index,host_elapsed_s,participant,session,trial,phase_id,block,condition,phase_elapsed_s,raw_hex,signal_value,fixed_threshold,adaptive_threshold,fixed_prediction,adaptive_prediction
```

事件列：`phase_id,host_elapsed_s,block,event`。
指标列：`method,TP,TN,FP,FN,accuracy,sensitivity,specificity,balanced_accuracy`。

**EXP02**：`E:\PhysioKit\pilot_data\experiment_02\`

历史终端明确显示输出 base：

```text
E:\PhysioKit\pilot_data\experiment_02\EXP02_SELF01_P01_20261204_015841_715330_complete
```

| 后缀 | 内容 | 本次可复核状态 |
|---|---|---|
| `_packets.csv` | BLE 原始通知、主机时间、试次/阶段标签、HEX 和数值 | 本次未获得完整文件；需本地读取 |
| `_events.csv` | 提示、恢复、组间休息开始与结束时间 | 本次未获得完整文件 |
| `_trials.csv` | 18 个 HOLD 试次特征、接收数、窗口覆盖、预测 | **已读取并重新计算** |
| `_summary.json` | 状态、seed、协议、阈值/中心、分类指标及方法元数据 | 本次未取得；代码确认该输出格式 |
| `_waveform.png` / `.pdf` | 原始接收值时间序列 | 已看到 PNG；PDF 待本地核对 |
| `_features.png` / `.pdf` | 每试次幅值特征散点 | 已看到上传图表；实际本地扩展名待核对 |
| `_confusion.png` / `.pdf` | held-out 三分类混淆矩阵 | 已看到上传图表；实际本地扩展名待核对 |

Packets columns：

```text
packet_index,host_elapsed_s,trial,block,condition,stage,phase_elapsed_s,raw_hex,signal_value
```

Events columns：

```text
trial,block,condition,stage,event,host_elapsed_s
```

Trials columns：

```text
trial,block,condition,feature,valid_packets,occupied_bins,max_gap_s,prediction,tie
```

**重要语义**：EXP02 RECOVERY 行的 `condition` 是该 trial 即将执行的目标动作，并不表示恢复阶段正在执行该动作。重分析必须筛选 `stage == HOLD` 才能将 `condition` 作为目标标签；事件提示不是独立验证过的真实动作起止时间。

### 2.3 Windows 只读盘点命令（Agent 可直接执行）

```powershell
$root = 'E:\PhysioKit'
Test-Path $root
Get-ChildItem -LiteralPath $root -File -Filter 'experiment_*.py' |
    Select-Object Name, FullName, Length, LastWriteTime
foreach ($folder in @('bench_data','pilot_data')) {
    $p = Join-Path $root $folder
    if (Test-Path $p) {
        Get-ChildItem -LiteralPath $p -Recurse -File |
            Select-Object FullName, Length, LastWriteTime
    }
}
Get-ChildItem -LiteralPath $root -File -Filter 'experiment_*.py' |
    Get-FileHash -Algorithm SHA256
& 'E:\PhysioKit\phys\Scripts\python.exe' --version
& 'E:\PhysioKit\phys\Scripts\python.exe' -m pip show PhysioKit2 bleak numpy matplotlib pyserial
```

另行在授权项目工作区执行 `git status --short --branch`、`git remote -v`、`git log -5 --oneline`，阅读已有 README、AGENTS.md、研究文档和 handoff/PR 后再决定开发路径。不得假定当前主分支、PR、CI 状态与 12 月 4 日相同。

## 3. 硬件系统及实验安全

### 3.1 Bill of Materials

| 分类 | 元件 / 型号 | 数量 | 作用及状态 |
|---|---|---:|---|
| sEMG | MyoWare 2 Muscle Sensor DEV-27924 | 1 | 红色三角形核心传感器；采集、放大及处理单通道肌电 |
| sEMG | MyoWare 2 Cable Shield 18386 | 1 | 红色三角形，黑色 3.5 mm 插孔；连接外部三导联 |
| sEMG | Biomedical Pads 12969 | 30 | 三包 × 10 片；每次布置三电极 |
| sEMG | Three-lead Cable 12970 | 1 | 红 MID、蓝 END、黑 REF；按官方标识核对 |
| ESP32 | MyoWare Wireless Shield 23387 | 1 | 红色长方形；ESP32-WROOM-32E、无线通信、独立电源；实物已确认 |
| Power | Wireless Shield 集成单节 LiPo | 1 | 历史官方规格 3.7 V / 40 mAh；照片可见已接入，独立供电成功；实际容量/续航未测 |
| AAC | M5Stack CoreS3 K128 | 1 | ESP32-S3，目标终端屏幕、声音、BLE 接收；本阶段未验证人体信号直接控制 |
| Accessories | USB-C 数据线、医用胶带 3M 778、皮肤清洁用品 | 若干 | 数据线仅用于离体开发/充电；胶带固定导线 |

另有 DigiKey 2026-12-01 订单中的 Keystone 2463 双 AA 电池盒、Panasonic LR6XWA/BXU 1.5 V AA ×4。两节 AA 约 3 V，与 Wireless Shield 原厂 LiPo/充电接口不直接适配，**不能接入其锂电池充电电路**。无需为主链路另接独立 ESP32 或 Arduino UNO R4。硬件指南中的实物图来自订单照片；连线及针脚以实物和官方说明为准。

### 3.2 物理架构

```text
前臂皮肤上的三枚电极
  │ 红 MID / 蓝 END / 黑 REF
  ▼
三导联线 → Cable Shield（传感器下方）
  ▼
MyoWare 2 Muscle Sensor（拟使用 ENV）
  ▼
Wireless Shield（传感器上方，内置 ESP32 + 电池）
  ))))) BLE 无线链路 (((((
  ├── Windows Python / Bleak → CSV / analysis / MCI  [已验证采集]
  └── M5Stack CoreS3 → MCI state machine → AAC      [目标集成路径]
```

Python 和 CoreS3 暂按替代 BLE central 设计，不假定传感器允许两者同时连接。暂时不改变既有肌群或引入额外手势传感器。历史测试使用前臂肌群，曾建议前臂屈肌、手掌朝上、前臂支撑、轻微握拳；**没有完整电极定位照片、肌群名称/测量距离、增益记录可供本次确认**，不得将建议的解剖位置写成已实测事实。

### 3.3 安全与操作边界（强制）

- 人体佩戴电极期间：身体侧完全独立电池供电，USB-C、充电器、外部有线设备一律断开，仅通过 BLE 通讯。
- 充电、USB 调试、烧录：先与人体断开，且将 Wireless Shield 从 Muscle Sensor 拆离；断电后装配，禁止带人体接线调试。
- 传感器为研究原型，不用于诊断、治疗或临床监护；皮肤不适、疼痛、疲劳、异常发热时停止。
- 先核对课程实验伦理、安全与数据管理要求；不要要求他人或患者参与未经批准的测试。
- 固定肌群、体位、动作强度和电极配置。若为减少削顶或干扰必须调整增益/电极，则离体断电调整并记录为新的 setup/session，不能混同旧数据。

## 4. 软件环境、启动与参考平台

| 环境项 | 历史验证 |
|---|---|
| OS / IDE | Windows，VS Code，PowerShell，Microsoft Jupyter 扩展 |
| Python | 3.12.10；`E:\PhysioKit\phys\Scripts\python.exe` |
| PhysioKit2 | 2.1.0，pip package 已安装 |
| BLE | Bleak 3.1.0 已安装并成功连接设备 |
| Serial | pyserial；CH340 驱动成功识别 COM12（历史编号，非固定值） |
| Analysis | NumPy、Matplotlib 已实际运行；Pandas 等依赖存在于 PhysioKit 环境列表，版本待盘点 |
| Notebook | 官方 EDA 示例约 120 秒曲线绘制成功；案例的采样率设置为 250 Hz，仅适用于该示例 |

### 4.1 PhysioKit 启动故障与解决方法

虚拟环境名是 `phys`，不是 `.venv`。`physiokit --help` 曾报 `ImportError: cannot import name 'main' from 'PhysioKit2.main'`。历史绕过入口的方法如下（无需重装）：

```powershell
& 'E:\PhysioKit\phys\Scripts\python.exe' -m PhysioKit2.main --config 'E:\PhysioKit\phys\Lib\site-packages\PhysioKit2\configs\avr_default\sw_config.json'
```

GUI 已成功加载 `E:\PhysioKit\phys\Lib\site-packages\PhysioKit2\configs\exp_config_phys.json`，Study Name 为 `PhysioKit_Validation`，含 baseline / mathEasy / mathDifficult / movement，通道为 EDA、Resp、PPG Finger、PPG Ear。这些并非当前 EMG 实验条件。

```powershell
code 'E:\PhysioKit\reference\src\PhysioKit2\analysis_helper\phys_analysis_eda.ipynb'
```

Kernel 选 `phys (Python 3.12.10)`，不要误选历史截图中的 Python 3.14.7。官方 reference repo 已 clone 到 `E:\PhysioKit\reference`，无需重复下载。若路径问题，可检查 Notebook 当前工作目录及 `E:\PhysioKit\reference\sample_data`。

**平台决策：** PhysioKit 现有 GUI 是串口设备工作流，历史未验证原生支持 MyoWare BLE/EMG。已验证的真实肌电采集使用自定义轻量 Bleak 脚本，而不是 PhysioKit GUI。不要将 EDA / PPG 专用滤波直接套用 ENV，也不要把研究精力放在重建完整采集 GUI，除非另有明确开发需求。

## 5. BLE 实机连接与硬件调试记录

### 5.1 已确认的设备接口

```text
Device name     MyoWareSensor1
Address         XX:XX:XX:XX:XX:XX  (historical local device address; redacted for the public repository)
Service UUID    ec3af789-2154-49f4-a9fc-bc6c88e9e930
Data UUID       f3a56edf-8f1e-4533-93bf-5601b2e91308
Properties      notify, read
Payload         ASCII numeric string, e.g. b'247.00'
Receiver        BleakClient.start_notify(...)
```

历史截图另有 Generic Access (`1800`) 与 Generic Attribute (`1801`) 标准服务。以上设备地址仅为当地调试配置，可能变化；应支持按名称/服务发现后验证真实设备身份，不要把地址作为唯一可移植标识，也不建议公开提交该地址。原厂示例被历史对话核对为默认 ENV；本次实机验证的是 ASCII 数值通知，而不是当前固件构建哈希、ADC 校准、单位或设备时钟。暂称 `received signal value` / `ENV candidate`，核对固件后才可明确物理量。

第一组可见通知为 `0.00, 247.00, 242.00, 241.00, 241.00, 242.00, 240.00, 238.00, 230.00, 226.00, 19.00, 0.00, 0.00, 0.00, 0.00`。这些是非人体通信测试，不是生理数据。

### 5.2 排障时间线与经验

| 阶段 | 现象 | 处理及结果 |
|---|---|---|
| 初始 BLE 扫描 | 大量 Unknown / None，未见 MyoWare | 检查 VBAT、POWER、电池；用开/关机对照扫描，不按 RSSI 猜身份 |
| 电源 | 黄色 CHG 灯亮，初期红/蓝灯未正常显示 | 切换 VBAT + ON 后红、蓝灯亮；拔 USB 后独立供电成功 |
| USB 识别 | 最初只有 COM3、COM4（蓝牙虚拟串口） | 更换数据线后出现 USB Serial 黄色感叹号；安装 CH340 驱动 |
| USB 串口 | CH340 / COM12，VID:PID 1A86:7523 | miniterm 曾成功打开；接触不良导致 PermissionError、FileNotFoundError；未取得可靠启动日志 |
| BOOT 误按 | 曾误按 BOOT | 松开后复位；没有执行烧录或擦除 |
| BLE 成功 | 扫描出现 `MyoWareSensor1`，对应开机新增地址 | `Connected: True`，GATT 可读，notify 接收成功 |
| PowerShell 转义 | Python `-c` 命令出现 `SyntaxError: unterminated string literal` | 使用 PowerShell 单引号 here-string 或独立 `.py` 文件，解决 |

USB 接触不良的根因仍未确定是线材还是板载接口。BLE 已可用，历史实验没有必要因此重刷原厂固件；若后续确需更换固件，须另行授权、确认稳定串口及保存恢复信息，且不能把 CoreS3 和 Wireless Shield 两个不同 ESP32 的固件混为一谈。

### 5.3 只读式发现命令（会执行 BLE 扫描，不会烧录）

```powershell
& 'E:\PhysioKit\phys\Scripts\python.exe' -c "import asyncio; from bleak import BleakScanner; d=asyncio.run(BleakScanner.discover(timeout=15,return_adv=True)); [print(x.address,a.local_name or x.name,a.rssi,a.service_uuids) for x,a in d.values()]"
```

实际代码通过 `BleakClient` 连接上述历史地址、订阅 notify characteristic。解码以 `float(bytes(data).decode('ascii').strip())` 为主；无效或非有限数值不能转换成 0 或有效生理信号。

## 6. Bench Test — 非人体数据采集验证

**目的：** 首次验证完整 acquisition chain：MyoWare → Wireless Shield → BLE → Python → CSV → Matplotlib。

- 先接收约 10 秒通知，打印前 15 个 payload / HEX；后续 15 秒脚本保存原始通知和主机时间。
- 时间轴：`time.monotonic()` 的相对主机接收时间。`packet_index` 是本地主机递增计数，不是设备序列号。
- 输出路径：`E:\PhysioKit\bench_data\bench_*.csv` / `.png`。
- 实际图表：15 秒有持续可见数据，数值经常在 0 与约 300–350 间跳变，早期峰值约 475（截图目测）。未佩戴电极时可能有输入浮动、环境干扰或其他因素；不作病理/生理解释。
- 验收：证明接收和绘图链路可运行；CSV 内容及设备采样精度仍须核查。不能从该曲线推导阈值。

## 7. Experiment 00 — Human sEMG Signal Validation

### 7.1 设计与代码

目的：检测现有单通道、固定前臂配置下，主动肌肉收缩是否产生与静息不同的接收幅值，提供 H1 的初步证据。

```text
准备约 3 s（初版；不计入正式试次）
0–5 REST | 5–10 ACTIVATION | 10–15 REST |
15–20 ACTIVATION | 20–25 REST | 25–30 ACTIVATION
```

每个阶段 5 秒，重复 3 轮；REST 放松，ACTIVATION 轻微握拳。Terminal 自动提示，记录事件时间。各轮建议休息约 60 秒，实际间隔未核实。试次编号 SELF01 / P01 / T001–T005。

- 初版 `experiment_00.py`：记录全部有效/无效通知、时间戳、原始 HEX、条件和事件；输出 CSV、PNG、PDF；计算均值和极值。
- T002–T004 通过修改 `TRIAL` 字段重跑，文件名含时间戳，原则上不覆盖历史记录。
- `experiment_00_checked.py`：为 T005 创建独立副本，在每阶段检查有效数据存在和边界/连续时间间隔；最大允许间隔 1 秒，超出则终止并标 `partial`。该门槛是探索性 QC，而非采样精度认证。

### 7.2 五次历史结果（SCREENSHOT）

| Trial | 观察到的信号 / 图形完整性 | 判定及用途 |
|---|---|---|
| T001 | 初始静息约 3200，后续约 2600–2800；异常尖峰，静息/激活高度重叠，图形覆盖 30 s | 信号质量不足；保留作为失败/迭代证据，不用作可靠阈值基准 |
| T002 | 静息约 750–1050，三次激活可见上升，放松后回落，覆盖 30 s；幅值和反应强度变化 | 基础激活可行性初步支持，仍有漂移和动作转变滞后 |
| T003（上传顺序推定） | `partial`，曲线至约 18.6 s；静息约 2100–2250，峰值约 3850；第二次激活未结束 | 可观察响应但不完整；约 62% 时间覆盖 |
| T004（上传顺序推定） | 标为 `complete`，但仅到约 21.7 s；静息约 400–500，激活平台约 3200–3400，第三次激活缺失 | 发现完整性判断缺陷；约 72% 时间覆盖；不得作为完整试次 |
| T005 | 三次激活均可见，覆盖约 30 s；静息约 2900–3100，激活平台约 3830–3850，有向下尖峰 | 可作为阶段性 proof of concept；疑似削顶/饱和，须核查 CSV 和硬件 |

T003/T004 归属需通过原始文件名确认；以上所有幅值、时间覆盖是图像目测，非 CSV 统计。试次间基线差异很大，可能涉及电极接触、增益、动作/姿势、采集状态等；没有实验证据单独确定原因。高平台不自动等于 ADC 饱和，需确认 ADC 配置及实际值分布。

### 7.3 发现的问题及软件修正

初版只要计时循环结束就赋值 `completed = True`，没有验证各阶段是否真正接收到数据。由此产生 T004 的 `complete` 假阳性。可能存在 BLE 连接维持但停止发送、丢失通知、低电量或解析失败；具体原因未知。T005 使用逐阶段 gap 检查，解决了此类明显状态误标，但仍不能测量设备级丢包。

后续盘点 EXP00 时要逐文件检查首末有效时间、每阶段有效/无效计数、最大间隔（包括阶段边界）、事件结束标记、是否疑似削顶。保存原始命名状态，在派生 QC 表中另加 `observed_coverage` 与 `quality_status`，禁止覆盖原始 CSV 或直接删除失败试次。

## 8. Experiment 01 — Threshold Calibration

### 8.1 设计及算法（历史执行的探索性参数）

目标：比较固定绝对幅值阈值与本次实验内校准阈值在同一 held-out 数据上的表现，为 H2 提供探索性证据。保持同一类前臂肌群、现有硬件及独立电池供电。

```text
5 s warm-up（不计入实验）
Block A — 0–30 s: REST 5 s / ACTIVATION 5 s ×3  →  calibration only
Block B — 30–60 s: REST 5 s / ACTIVATION 5 s ×3 →  evaluation only
```

- Fixed threshold = **3400**，根据 EXP00 T005 图表目测选出的历史候选值，并非优化后的公平基准。
- Session-specific threshold = `(median(REST_cal) + median(ACTIVATION_cal)) / 2`。只取 calibration 每个 phase 的 1–4 秒；如 activation median ≤ rest median，校准失败。阈值于评价前固定，不根据 test data 调整。
- 两种方法均在评价 block 每阶段的 1–4 秒计算数据包级预测。`signal_value >= threshold` 为 1（ACTIVE），否则 0（IDLE）；无效数据单独保留。0 不等于 AAC 的 NO。
- 每阶段检查最大有效通知间隔 ≤1 秒。代码保存原始数值、事件、两种阈值和预测，以及 metrics CSV 和图表。

### 8.2 实机结果（SCREENSHOT，待原始 CSV 重算）

`SELF01 / P01 / T001`；状态 complete；总通知记录 **55,538**；评价窗口记录 **16,053**；末阶段显示有效 4,158 个，max gap 0.063 s。图表覆盖约 60 秒。静息基线约 450–530，激活响应变化明显；图上当次阈值约 720（目测）。固定阈值 3400 高于本轮所有可见信号。

| Metric | Fixed | Session-specific |
|---|---:|---:|
| Accuracy | 56.63% | 99.96% |
| Sensitivity | 0.00% | 99.91% |
| Specificity | 100.00% | 100.00% |
| Balanced Accuracy | 50.00% | 99.96% |

Balanced accuracy 绝对变化 **+49.96 percentage points**（不是相对百分比）。BA = (sensitivity + specificity)/2；评价条件标签来自程序提示，并非独立动作捕捉。

### 8.3 研究解释与限制

- 这次试验说明绝对阈值可能受基线/增益/实验条件变化影响，当次校准值得进一步研究。固定阈值在本轮完全漏掉激活，因此不能将差异解释为对所有 fixed-threshold 方法的普遍优越性。
- 55,538 / 60 ≈ 925.6 条主机通知记录每秒，不等同于已测设备 ADC 采样率；主机可能批量收到回调，原始数据没有设备时钟或序列号证据。
- 16,053 个相邻通知不是 16,053 个独立统计样本。实际仅有 3 个 REST 和 3 个 ACTIVATION 评价阶段，来自 1 名参与者的一次记录。
- 评价排除了每阶段前后部分，所以不反映真实切换延迟、全程误触发或 AAC 操作成功率。
- 必须保留既定 3400 作为历史 baseline；未来若比较更合理的固定阈值，应使用独立历史校准数据提前冻结，并与当次校准使用相同 held-out trial / session 评价，另行报告新结果。

## 9. Experiment 02 — Gesture Separability

### 9.1 实验设计（SOURCE + CSV）

目的：不更换现有肌群和电极配置，评估单通道幅值能否支持 REST / OPEN / CLOSE 三状态区分，决定是否保留 OPEN→YES、CLOSE→NO 的直接映射。

| 参数 | 实际代码 |
|---|---|
| Session / participant | P01 / SELF01 |
| Random seed | 42（脚本默认；本次 CSV 排序吻合历史运行；summary 尚待核实） |
| Calibration | 9 trials，三种状态各 3 次 |
| Evaluation | 9 held-out trials，三种状态各 3 次 |
| Single trial | 3 s RECOVERY + 3 s HOLD |
| Block break | 15 s，不保存该段波形（计划内间隔） |
| Warm-up | 5 s，不计入采集时间 |
| 总时长 | 18×6 +15 +5 =128 s，另计连接与少量软件开销；图表 host time 约 123 s |
| 特征 | HOLD 的 `[1.0, 2.8)` 秒分成 18 个 100 ms 时间分箱，各箱中位数再取中位数 |
| Feature QC | 至少 15/18 个分箱有有效值；RECOVERY/HOLD 最大间隔 ≤1 s |
| 分类器 | calibration 每类 trial feature 中位数作为类别中心；held-out trial 取绝对距离最近者；ties 按 REST/OPEN/CLOSE 顺序 |
| 评价 | 以完整 HOLD trial 为单位，不以通知包为独立样本 |

排序来自实际 CSV：

```text
Calibration: REST, OPEN, CLOSE, CLOSE, REST, OPEN, CLOSE, REST, OPEN
Evaluation : CLOSE, CLOSE, OPEN, CLOSE, REST, OPEN, OPEN, REST, REST
```

原始 `experiment_02.py` 下载版已重新运行 `--self-test`，合成数据逻辑测试通过。用户电脑实际运行的是同等逻辑的 PowerShell 展开版本；本次还检查了历史粘贴文本，不能假设两份字节完全一致。真实 Windows 脚本应单独哈希。历史输入 `y` 会取消，必须输入完整 `yes`，不是程序或 BLE 故障。

### 9.2 实机数据完整性（CSV 重新计算）

- 18/18 个有效 HOLD 试次；calibration/evaluation 各 9；每类各 3。
- 每一试次均为 18/18 occupied bins；最大 HOLD gap = **0.063 s**（四舍五入）。这不证明所有 RECOVERY 或全连接期间的丢包率为 0。
- `_trials.csv` 中 HOLD 有效通知计数总计 **41,966**（不包括 RECOVERY、休息、warm-up 等，不是整场通知总数）。
- 约 54–69 秒波形空白是脚本明确安排的 15 秒休息；代码期间不记录行，不能误判为故障。
- `_trials.csv` 已直接获得，全部原始 `_packets.csv` / `_events.csv` 尚未获取，因此无法独立重算每试次 100 ms 分箱特征或核验实际物理采样时刻。

### 9.3 试次级真实数据（CSV）

`feature` 是接收数值的 trial median 特征，不是 mV；校准试次没有测试预测。

| Trial | Block | Cued condition | Feature | Valid HOLD packets | Prediction |
|---:|---|---|---:|---:|---|
| 1 | CAL | REST | 1013.50 | 2422 | — |
| 2 | CAL | OPEN | 1115.50 | 2352 | — |
| 3 | CAL | CLOSE | 1138.50 | 2354 | — |
| 4 | CAL | CLOSE | 1134.75 | 2326 | — |
| 5 | CAL | REST | 1111.50 | 2326 | — |
| 6 | CAL | OPEN | 1092.50 | 2280 | — |
| 7 | CAL | CLOSE | 1151.00 | 2089 | — |
| 8 | CAL | REST | 1114.75 | 2242 | — |
| 9 | CAL | OPEN | 1081.75 | 2409 | — |
| 10 | EVAL | CLOSE | 1280.00 | 2544 | CLOSE |
| 11 | EVAL | CLOSE | 1242.75 | 2363 | CLOSE |
| 12 | EVAL | OPEN | 1237.50 | 2369 | CLOSE |
| 13 | EVAL | CLOSE | 1259.25 | 2326 | CLOSE |
| 14 | EVAL | REST | 1201.75 | 2317 | CLOSE |
| 15 | EVAL | OPEN | 1299.00 | 2337 | CLOSE |
| 16 | EVAL | OPEN | 1270.50 | 2360 | CLOSE |
| 17 | EVAL | REST | 1104.00 | 2332 | REST |
| 18 | EVAL | REST | 1110.00 | 2218 | REST |

### 9.4 Calibration vs evaluation 特征分布

| Class | CAL median | CAL min–max | EVAL median | EVAL min–max | Median change |
|---|---:|---|---:|---|---:|
| REST | 1111.50 | 1013.50–1114.75 | 1110.00 | 1104.00–1201.75 | −1.50 |
| OPEN | 1092.50 | 1081.75–1115.50 | 1270.50 | 1237.50–1299.00 | +178.00 |
| CLOSE | 1138.50 | 1134.75–1151.00 | 1259.25 | 1242.75–1280.00 | +120.75 |

CAL 中 OPEN−REST = −19；CLOSE−REST = +27；CLOSE−OPEN = 46。EVAL 中 OPEN / CLOSE 的范围明显重叠，而且两类中心顺序反转。校准后特征分布变化超出了初始类别间距，导致固定的三类中心泛化不足。波形也显示短时尖峰、较弱的持续激活及校准/评价差异。

上述变化可能来自不同肌肉募集、动作力度、疲劳、电极接触、特征窗口、非平稳性等；数据不支持单独锁定因果。不要宣称所有单通道 EMG 多动作识别均不可行；结论仅针对当前固定位置、当前幅值特征与分类器。

### 9.5 三分类结果（held-out，n=9）

混淆矩阵行 = cued condition，列 = predicted class，顺序 REST / OPEN / CLOSE：

| Actual \\ Predicted | REST | OPEN | CLOSE |
|---|---:|---:|---:|
| REST | 2 | 0 | 1 |
| OPEN | 0 | 0 | 3 |
| CLOSE | 0 | 0 | 3 |

- Accuracy = 5/9 = **55.56%**；Balanced Accuracy = (2/3 + 0/3 + 3/3)/3 = **55.56%**（评价集平衡）。
- REST recall = 66.67%；OPEN recall = 0%；CLOSE recall = 100%。但预测为 CLOSE 的 7 次中只有 3 次是真 CLOSE，precision = 42.86%。
- 分类器未输出任何 OPEN；不能将 CLOSE 的 100% recall 当作可用双指令系统的证据。

### 9.6 事后二元重编码（exploratory, post hoc）

将 OPEN/CLOSE 同时合并为 ACTIVE，REST 保持 IDLE；对已有三分类预测做合并，不重新训练模型、不重新采集，也不将 test data 用于阈值训练。

| Actual \\ Predicted | IDLE | ACTIVE |
|---|---:|---:|
| IDLE | 2 | 1 |
| ACTIVE | 0 | 6 |

Accuracy 8/9 = **88.89%**；Sensitivity 6/6 = 100%；Specificity 2/3 = 66.67%；Balanced Accuracy = **83.33%**。这表明单开关路径值得进一步独立验证，但仍存在误触发风险，且不能与 EXP01 数据包级 99.96% 直接等同。

### 9.7 Decision Gate

暂不选择 OPEN/CLOSE 双手势直接映射，保留负结果并优先验证 REST vs ACTIVE 的轻量校准与实时状态机。不因追求漂亮准确率而删除或重测直至得到预期结果；若未来另行研究多特征或 SVM，必须作为新探索、预先定义特征及 held-out 数据划分，不改写现有 EXP02。

## 10. Experiment 03 — 实时二元识别与触发可靠性（PROPOSED）

> 本节是已讨论的下一阶段设计，不是已执行实验。先盘点现有 repo 和 E 盘，防止重复实现或与后来开发冲突。

### 10.1 研究目的与候选协议

从离线幅值识别转向 **一个自主肌肉激活 = 一个有效 SELECT event**；放松时不输出，持续收缩不得反复触发。保持当前肌群，除非有记录的信号质量原因需要调整。候选时长如下，参数需在 pilot 结束后冻结。

| Block | 任务 | 候选时长 | 验证重点 |
|---|---|---:|---|
| A | 静息 / 轻微握拳校准 | 30 s | 当次阈值、静息噪声、稳态差异 |
| B | 持续静息 | 30 s | false activation、噪声耐受 |
| C | 10 次短时激活（含恢复） | 60 s | 成功触发、漏触发、提示至 event 时间 |
| D | 3 次持续激活（含释放） | 30 s | 重复触发与 rearming |

总约 150 s，不含连接、必要休息。长时间测试先验证电池续航和流稳定性；有疲劳或不适必须停止。每次动作持续时间、间隔、刺激强度、阈值与延迟判定边界均尚未冻结。

### 10.2 推荐实时状态机（待验证，不代表现有代码）

```text
DISABLED (no link / stale / invalid / calibration failed)
   └── fresh data + valid calibration + verified release ──> ARMED_IDLE
ARMED_IDLE
   └── above T_on for confirmed duration ──> ACTIVE_LATCHED + emit SELECT once
ACTIVE_LATCHED
   ├── held contraction ──> remain latched, no duplicate SELECT
   └── below T_off for confirmed release duration ──> ARMED_IDLE
Any state
   └── disconnect / data silence / invalid stream ──> DISABLED, invalidate old event
```

候选控制机制：以时间窗口而非包数为基础的稳健平滑、双阈值 hysteresis（`T_on > T_off`）、持续时间确认 / debounce、release-to-rearm / latch、断连及 stale-data fail-closed。具体阈值、窗口长度、确认时长和 stale timeout 不应直接使用 EXP00 的 1 s QC 门槛；须由候选 pilot/回放确定并冻结。仅用 ENV 时不要再次整流或将其当作原始双极 EMG。

### 10.3 记录与评价（新实现建议）

- **成功触发率** = 预定义响应窗口内恰有一次有效事件的目标试次 / 所有目标试次（同时报告漏触发和重复触发）。
- **误触发率** = 非目标时期的 SELECT 次数 / 有效观察时间（次/分钟），另报告有误触发的 REST trials。
- **Cue-to-event latency** = SELECT 主机事件时刻 − 动作提示时刻；包含人的反应时间、传输和软件判决，不是纯算法/生理延迟。
- **Rearming**：释放后恢复待触发状态的比例与时长；持续收缩期间 extra events 数量。
- **Fault behaviour**：断连、静默、无效 payload、重连后的释放要求、拒绝旧事件；故障注入优先使用合成/回放数据，不在人体佩戴时接 USB 或故意制造电气问题。
- 数据输出拟设 `E:\PhysioKit\pilot_data\experiment_03\`；新脚本可为 `experiment_03.py` 或现有仓库规范路径，须先检查是否已有实现。保存 packets、events、commands、trials、metrics、summary/config 及图表，不覆盖之前实验。

### 10.4 AAC 集成计划

```text
Verified activation event → Input adapter / arbiter → scanning selection
REST / uncertainty → no output
Link loss / stale input → disable, invalidate old selection
```

YES/NO 自动扫描轮流高亮，用户以 SELECT 接受当时的选项；**ACTIVE 不直接等于 YES，REST 不等于 NO。** 接受后应有可感知反馈，须先释放才可产生下一次选择；避免旧语音重复和无意选择。

按原研究计划：V1 Desktop MCI（采集/绘图/识别）→ V2 Python-assisted AAC（可作为 fallback）→ V3 CoreS3 standalone AAC（目标：直接 BLE 与嵌入式识别）。集成前先用 synthetic commands 验证状态机，再回放相同历史数据比较 Python/C++ 输出一致性，最后实机验证显示、音频、端到端任务及异常处理。后续应用仓库的已有 input arbiter、BLE adapter、AAC 状态机须优先复用，并与其他 Agent 协调文件所有权，不能另建一套互相冲突的输入系统。

## 11. 跨实验方法学、数据完整性与正式测试准备

### 11.1 不可混淆的指标

| 实验 | 评价单位 | 当前结果 | 能支持什么 |
|---|---|---|---|
| EXP00 | 视觉观察的重复激活阶段 | 质量差异、若干清晰激活 | 基础采集及信号可行性 |
| EXP01 | 数据包级描述性分类 | 50.00% vs 99.96% BA | 单次当次校准的探索性优势 |
| EXP02 | held-out 完整动作试次 | 5/9, 55.56% BA | 当前三分类路径表现不足 |
| EXP02 binary re-code | 同一批 held-out trial 的事后合并 | 8/9, 83.33% BA | 值得进行独立二元验证 |
| EXP03 / AAC | 实时触发事件与实际交互任务 | 尚未由本次证据验证 | 下一步真正的控制性能 |

这些分母和任务不同，不得画成直接可比较的统一模型准确率排行榜。单人、小样本、相关时间序列只作描述性分析；不因拥有大量连续通知而进行伪重复统计推断。

### 11.2 Acquisition contract / 审计要求

1. `host_elapsed_s` 是主机回调时间，`packet_index` 为主机计数，不能还原设备实际采样间隔或丢失设备样本。优先检查当前固件协议；若缺设备时间戳/序列号，应明确为限制，不伪造字段。任何未来协议变更需版本化并单独验证。
2. 保留每个通知原始 HEX、接收时间和原值；缺失不填 0，无效不视作静息。绘图跨断流、无效数据或计划休息段应断线；滤波、归一化只生成派生数据，保留原始值。
3. 核对潜在重复包、批量回调、长 gap、接收节奏变化、分箱覆盖和边界；未收到通知不等于设备采样为零。主机接收频率不能作为 ADC 采样率。
4. 运行状态与质量状态分开。`complete` 应检查预期阶段/事件、全程覆盖、有效数据与类别计数；算法校准失败、分类不可用与连接中断也要分别记录。
5. 记录 session、trial、采集脚本版本、固件版本（未知则写 unknown）、传感器/增益、贴片位置、姿势、动作提示、异常及电池状态。历史字段缺失不得事后凭想象补齐。
6. Ground truth 应表述为 `cued condition`，保留预测、接受/拒绝与实际交互事件单独字段；跨 session / 完整 trial 划分训练与测试，冻结规则后再评价。
7. 现有脚本主要在结束后写盘，程序崩溃或断电可能损失内存记录。新版本建议增量 append/checkpoint、唯一 run ID、配置快照、异常日志与原子化元数据写入；先用 synthetic/replay 验证恢复及无输出逻辑。
8. EXP02 代码在 warm-up 和 break 不保存通知；仅统计实际保存阶段，不应宣称整场无遗漏。EXP02 无区分中心时返回 `matrix=None`，仍可能写 `complete`；后续应增加 `classification_available` / `calibration_status` 独立状态。
9. 若要引入 SVM，必须有独立的假设、预定义特征、足够的完整试次和按 session/trial 的数据划分。当前无理由先上深度学习。

### 11.3 数据管理与 Git 边界

真实生理信号、个人/参与者标识、设备地址、原始截图和路径清单仅在获批准的本地或机构存储保留；不默认上传 GitHub（包括私有 repo 亦需数据治理授权）。可以进入版本库的是经审查的代码、实验协议、匿名化/授权的汇总指标及合成 fixtures。本文含本地地址与历史路径，转交受信任的本地 Agent 时使用；若拟公开，先脱敏并复核摘要数据披露权限。

建议仓库规则（按现有 repo 规范调整并先审阅，不直接覆盖 `.gitignore`）：

```gitignore
# Local physiological acquisition data and machine-specific config
/pilot_data/
/bench_data/
/data/raw/
/data/private/
/ble_on.txt
/ble_off.txt
.env
*.local.json
```

以上只覆盖对应目录层级，若实际数据在其他路径，应追加精确规则；不能仅依赖 `.gitignore` 保护已跟踪文件。不要用全局 `*.csv` 排除合成 fixtures；检查 `git status`、`git check-ignore` 和 staged diff，若发现已跟踪生理数据或凭据，停止推送并报告维护者，不擅自改写历史。

## 12. Codex / Claude 执行任务与交接合同（建议）

以下分工为本次 handoff 建议，并非已有协作协议。接手前核查仓库内最新 AGENTS.md、PR 合同、任务编号及写权限；如果已有负责者，以现有分工为准。

| Priority | Owner（建议） | 工作包 | 验收证据 |
|---|---|---|---|
| P0 | Codex | 只读盘点 `E:\PhysioKit` 和相关 repo；建立文件索引、哈希、运行状态、原始/派生区分 | 路径实际存在性、文件数、缺失列表、SHA256、当前分支/提交；无数据移动或推送 |
| P0 | Codex | 从 EXP00/01/02 本地 CSV 复算；识别所有 partial、重复 run 与假 complete | 可复现脚本、QC summary、EXP01 confusion/指标、EXP02 trial 特征与预测复核 |
| P0 | Claude | 阅读最新 MCI/AAC 架构与交互合约；审查单开关路径和现有输入仲裁 | 现有代码引用、状态机差距、禁止重复输出/旧输入/REST→NO 的具体测试用例 |
| P1 | Codex | 若未实现，设计 EXP03 模块化采集与实时事件检测；先离线回放 | 数据完整性、边界、持续激活、重连/静默、无效数据、自检/单元测试；不刷机 |
| P1 | Claude | 将已验证的 SELECT/IDLE 合同接入现有 AAC 扫描交互（先模拟） | 选项高亮、选择与确认、声音反馈、释放后重置、断连禁用；不声称实机验证 |
| P2 | 双方交叉复核 | Python → CoreS3 replay parity / 实机集成方案，冻结正式实验前协议 | golden replay、C++/Python 一致性、构建日志、明确 synthetic vs hardware test |
| P2 | 项目维护者 | 批准新人体试验、实际烧录、数据上传与正式实验参数 | 伦理/安全确认、授权与测试记录 |

### 12.1 Ready-to-use handoff prompt

```text
请先完整阅读本 Markdown 及最新项目研究文档、AGENTS.md、开发合同和现有 PR。
这是一份历史预实验与数据定位基线，不是当前仓库的最新状态。

第一阶段只读：定位 E:\PhysioKit 中 Bench、EXP00、EXP01、EXP02 的全部脚本和输出；
建立不包含原始生理数据内容的 inventory 与 QC 报告。核对文件哈希、重复试次、
实际时间覆盖、原始与派生结果、partial/false-complete，并复算可取得的指标。
保持 EXP02 的三分类负结果；不要把 EXP01 数据包级 99.96% 写成 trial-level 或 AAC 成功率。
区分 Python 主机回调时间与设备采样率；不得假定通知无丢包或物理单位为 mV。
检查当前研究 repo / AAC repo 是否已有 EXP03、BLE adapter、input arbiter、扫描状态机。

第二阶段仅在已有工作区分工允许时实现缺失项：优先单开关校准、实时 SELECT、
release-to-rearm、断连/静默安全禁用、离线回放和确定性测试。不要增加不必要的复杂分类器。
不擅自刷机、删除旧数据、改写历史、推送生理数据或修改另一 Agent 正在负责的文件。
所有新工作以明确版本、文件清单、测试结果（synthetic / offline / hardware 分开）、
限制与下一步为交接输出；若缺少原始数据或权限，明确阻碍而不是虚构结果。
```

## 13. ACM manuscript / 研究写作对接

已有历史写作及图解文件：

- `ACM_Manuscript_PrePilot_v0.1.0.docx`：预实验前 ACM 风格英文稿；未经过官方 TAPS 或课程最终字数核验。
- `EMG_MCI_AAC_Illustrated_Lab_Guide_CN_v0.1.0.pdf`：中文技术指南与示意图。
- `EMG_Actual_Components_Reference.png`：基于订单原照的硬件识别图。
- `Research_Question_Development_v0.2.0.pdf` 与 `Experimental_Design_EN_v0.2.0_Monochrome.pdf`：本交接采用的研究基准，详见第 1 节。
- `Project Update Report #2`：原研究文档列出的 companion；本次未重新读取其原件，具体版本及路径待查。

| 论文段落 | 可用证据 | 不可过度表述 |
|---|---|---|
| Introduction / Related Work | communication access、post-stroke aphasia、ability-based design、sEMG switch 先例 | 不将 switch-access 原理本身称为首次发明 |
| System Design | 两个 ESP32 角色、BLE 实际连接、设备截图、脚本架构 | 未验证直接 CoreS3 通讯前不宣称 standalone 完成 |
| Preliminary Evaluation | Bench Test、EXP00 失败→优化、T005、EXP01 及 EXP02 | 不将预实验等同 formal evaluation |
| Design Iteration | 基线漂移、完整性 bug、阈值校准、三分类负结果、单开关收敛 | 不把 post hoc 重编码写为新模型测试 |
| Formal Results | 预留真实 trial/session metrics、false activations、AAC task success、latency | 未得到的数据保持占位，不生成假结果 |
| Limitations | n=1、单通道、幅值特征、缺设备时钟、校准变化、饱和疑虑 | 不推断患者可用性/临床疗效 |

推荐图表证据链：系统架构 → 非人体 bench waveform → EXP00 典型失败/优化对照（同时提供完整 QC 总表）→ EXP01 同一 held-out block 阈值与指标 → EXP02 特征散点/混淆矩阵 → EXP03 事件时序与触发统计（待验证）→ CoreS3 AAC task 流程（待实机验证）。重新绘制时使用真实数据、统一单位/轴标、明确评价分母和 partial 状态。

可用于后续写作的英文阶段性概述（非正式结论）：

> Exploratory self-testing established a functioning battery-powered sEMG acquisition and BLE data-logging pipeline. Repeated activation responses were observed after initial signal-quality optimisation, although substantial baseline variation and acquisition interruptions occurred. In a single threshold-calibration run, session-specific calibration improved descriptive packet-level balanced accuracy relative to a provisional fixed threshold. A subsequent held-out trial-level assessment of rest, hand opening and hand closing yielded limited three-class recognition performance, motivating further evaluation of a simpler single-switch control pathway. These results demonstrate preliminary technical feasibility under the tested conditions, not clinical effectiveness or reliable performance in the intended user population.

## 14. 来源、复核状态与未解决事项

### 14.1 本次直接复核的证据

| Source | 本文用途 |
|---|---|
| `Research_Question_Development_v0.2.0.pdf` pp. 1–3 | 原始 RQ、研究发展、文献证据与里程碑 |
| `Experimental_Design_EN_v0.2.0_Monochrome.pdf` pp. 1–4 | H1–H3、协议、BOM、安全、拟正式试验指标 |
| `experiment_02.py` 及历史粘贴的 PowerShell 版本 | 实际方法、文件 schema、自检、状态判断局限 |
| `EXP02_SELF01_P01_20261204_015841_715330_complete_trials.csv` | 18 试次数据、分布统计、准确率、最大 HOLD gap、事后二元矩阵 |
| `EXP02_SELF01_P01_20261204_015841_715330_complete_waveform.png`、`..._features.webp`、`..._confusion.webp` | 对照实际波形、特征及混淆矩阵 |
| `Figure_1.webp`、`Figure_1_1.webp`、`Figure_1_2.webp`、`Figure_1_3.webp`、`Figure_1_4(1).webp` | EXP00 历史图像（T003/T004 对应文件名须本地确认） |
| `Figure_2_0.webp`、`image(20261204-014239).webp` | EXP01 曲线与实际终端指标 |
| `image(20261204-005200).webp` | Bench Test 波形 |
| `image(20261204-004230).webp`、`...004454...`、`...004638...`、`...020119...` | BLE 发现、GATT、ASCII payload、EXP02 终端结果 |
| 2026-12-03/04 历史对话及代码块 | EXP00/01 脚本逻辑、路径、操作记录、EXP03 提议 |

可复核的会话副本 SHA256（不表示 E 盘原件已验证）：

```text
experiment_02.py
  d156e6e836fe0b0fb50d802b6f47a8f2da483a76453abba86d3917c7e35286c3
EXP02_SELF01_P01_20261204_015841_715330_complete_trials.csv
  b9b519b9c313a9790dec8f569273cc347bc5cafd2ee4ce79874b924c9f812f75
```

### 14.2 技术参考入口（历史采用；交接时未重新进行在线版本核对）

- PhysioKit reference: https://github.com/PhysiologicAILab/PhysioKit
- MyoWare hardware: https://learn.sparkfun.com/tutorials/getting-started-with-the-myoware-20-muscle-sensor-ecosystem/myoware-20-wireless-shield
- Cable Shield: https://learn.sparkfun.com/tutorials/getting-started-with-the-myoware-20-muscle-sensor-ecosystem/myoware-20-cable-shield
- Hardware hookup: https://learn.sparkfun.com/tutorials/getting-started-with-the-myoware-20-muscle-sensor-ecosystem/hardware-hookup
- MyoWare BLE example: https://github.com/AdvancerTechnologies/MyoWare-Arduino-Library/tree/main/examples/MyoWareBLEPeripheral
- SparkFun examples: https://github.com/sparkfun/SparkFun_MyoWare_Code_Examples
- Bleak: https://github.com/hbldh/bleak
- CH340 driver documentation: https://learn.sparkfun.com/tutorials/how-to-install-ch340-drivers
- CoreS3: https://docs.m5stack.com/en/core/CoreS3

原 RQ 文档的文献基准还包含 Dietz et al. (2020)、Wobbrock et al. (2011)、López-Larraz et al. (2025)、Boston University STEPP Lab (2017) 的 sEMG switch 文档、Judge (2025)、Eddy et al. (2026)。这些是研究文档列出的引用入口，不是本交接新增文献审核；正式引用前需核对 Zotero 条目、DOI、全文和实际支持的论点。

### 14.3 Blockers / open items

- [ ] 本地 E 盘完整 inventory 与原始文件备份尚未在当前环境验证。
- [ ] EXP00/01 原始 CSV、Events、Metrics 需从本地读取并精确重算；T003/T004 试次归属需要确认。
- [ ] EXP02 全量 packets/events/summary 未在本次重新获得；trial-level 结果已复核，但无法重新从原始流提取特征。
- [ ] 设备实际固件版本、采样率、ADC 单位/上限、设备时间戳/序列号、丢包及续航仍待核查。
- [ ] 精确电极位置、增益、皮肤接触条件、肌群及各次调整记录不完整；不能凭结果倒推参数。
- [ ] 正式伦理/安全批准及新实验参数冻结需要维护者确认。
- [ ] EXP03 与后续 AAC 开发状态需查本地/仓库；本次未访问最新 GitHub 或刷机，不能断言其未被其他 Agent 完成。
- [ ] 早期部分附件可能已过期或当前不可取得；如需再次复核缺失文件，应从 E 盘或原研究文档重新提供。

**最终交接原则：先保护真实数据与负结果，再复核，最后开发。任何后续迭代必须能说明它建立在哪一组证据上，以及哪些仍是模拟、计划或未经验证的结论。**
