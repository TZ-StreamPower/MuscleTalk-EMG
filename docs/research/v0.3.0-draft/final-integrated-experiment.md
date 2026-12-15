# Final integrated experiment · MuscleTalk EMG × AAC (EXP04 / MT-E2E)

**状态：草案 v11，2026-12-14，待负责人批准。** 本文是提案，不是结果，也不替代 v0.2.0 协议；批准后在 `iterations/decision_log.csv` 记为 D006，并把 v0.2.0 中被取代的部分标注出来。文献依据见 [literature-review.md](../literature-review.md)，迭代过程见 [EXP-FINAL 记录](../../rmms/log/EXP-FINAL-2026-12-14.md)。

约束（不变）：单通道 MyoWare 2.0 ENV；阈值法优先，SVM 视 pilot 证据；无 FES / BCI / 深度学习识别 / 多通道；只做研究者本人自测（n = 1，D005）；L4 / LLM 在研究任务中关闭（D004）；原始记录只留本地（DATA_GOVERNANCE）。

---

## 1. 这个实验在论文里补哪一环

|已有|缺的|本实验提供|
|---|---|---|
|RQ1：sEMG 能否把有意激活变成二值命令（v0.2.0 的 H1、H2，pilot 与正式阈值比较）|识别结果怎样变成**一次且仅一次**被确认的发声|定义 EMG → 事件 → 仲裁 → 扫描 → 确认 → 发声 的联动机制，并逐层测量|
|RQ2：CoreS3 上的 AAC 系统设计与迭代（AAC v0.1–v0.5.5）|系统在真实单开关输入下是否守住沟通自主权：不替用户回答、可取消、断连后不残留旧答案|沟通完整性（communication integrity）指标与故障注入|
|两仓各自的测试|两端在同一输入上是否做出同一判定|合成回放在 Python / Web / CoreS3 三处逐事件比对，定位首个差异|

一句话：**最终实验检验“单通道 sEMG 驱动的独立嵌入式 Yes/No AAC，能否在保证沟通完整性的前提下完成二元沟通任务，以及代价是多少”。**

## 2. 新颖性声明（v2，已按文献修订）

v1 曾把“静息后再触发 + 显式确认 + 断连安全”当作技术新点。检索发现 Control Bionics 专利（C3）已描述静息阈值再触发与单开关扫描，Andreasen 2005（C4）已有释放后锁定，Lee 2019（C1）与 Iqbal 2024（C5）已把 sEMG / MyoWare 开关经蓝牙接入 AAC，Garcia-Conde & James 2016（C6）已用最小收缩 EMG 开关产生 Yes/No 并在 19 名健康志愿者上测试。v9 在 Zotero 核对 Lee 2019 全文后确认：其参与者包含 7 名有言语或语言障碍的成人偏瘫卒中幸存者，所以目标人群与 sEMG 开关输入都不是本项目的新点。因此 v2 不主张任何单项技术新颖，改为以下**组合与评估方式**：

1. **评估对象**：以沟通完整性为主要结局，即未确认发声、取消后发声、断连后旧答案执行、重复发声，而不仅是开关的反应时或分类准确率（C1、C2 主要报告可行性、反应时与误触）。
2. **系统形态**：开放、低成本、无电脑/平板依赖的独立嵌入式终端（CoreS3），离线双语输出；先前工作依赖智能设备或电脑上的 AAC（C1、C5）。
3. **方法**：带故障注入的 SYNTHETIC 轨迹，在 Python 参考实现、Web 引擎与 CoreS3 固件上逐事件比对，用“首个差异”定位错误发生在哪一层；再用同一事件日志格式分析自测数据。
4. **人群设定**：设计面向失语 + 上肢受限的成人；在检索范围内未找到针对该组合的 EMG 访问实验（只能说明未检索到，见文献综述第 5 节）。

论文写法：“To our knowledge, based on searches of [databases] on 14 December 2026, no published study has evaluated communication integrity — unconfirmed, post-cancel, stale and duplicate utterances — of a standalone embedded AAC terminal driven by a single-channel sEMG switch.” 不写“first”。

## 3. 联动机制与框架

### 3.1 分层结构

|层|位置（V3 目标 / V2 备选）|输入 → 输出|负责|禁止|
|---|---|---|---|---|
|L0 采集|MyoWare 2.0 ENV + Wireless Shield（ESP32）|电极 → 包络样本（seq、t、value）|EMG|ADC 值当作采样率；混用主机时间与设备时间|
|L1 特征|V3：Shield；V2：Python|样本 → 窗口特征（如 100 ms 中位包络）|EMG|丢包补零|
|L2 识别|V3：Shield；V2：Python|特征 → TRUE / IDLE / REJECT（FALSE 保留不用）|EMG|把阈值以下直接当 REST|
|L3 事件编码|V3：Shield；V2：Python|状态 → 线上事件 `SWITCH` / `REST` / 无|EMG|发送 `SELECT`、`IDLE` 字样（F5）；常数置信度|
|L4 传输|V3：BLE GATT（gesture + heartbeat）；V2：USB 串口（CoreS3 已有串口输入）|事件 → 包|两仓接口|无序号；同一事件多次发送不同 seq|
|L5 仲裁|CoreS3 / Web 输入过滤器|包 → SELECT / IDLE / 拒绝原因|AAC（唯一语义层）|在 EMG 侧重复实现不应期|
|L6 交互|CoreS3 状态机|SELECT + 扫描焦点 → 预览 / 确认 / 取消|AAC|无信号时替用户回答|
|L7 输出|CoreS3 音频|确认 → 发声请求 → 播放|AAC|把发声请求当作已播放|

**V2 / V3 决策门 G2**：若 Shield 端识别固件在 12-17 前未获开放或未通过 S1 台架，正式实验走 V2：Shield 只发包络（SparkFun BLE 示例），Python 做 L1–L3 并经 USB 串口把 CSV 事件送入 CoreS3（固件 `pollSerialSim` 已解析同一格式）。两条路径用同一事件合同，论文中如实标注所用路径。V2 的好处是 L3 事件和 CoreS3 的 `[SPEAK]` 串口日志落在同一主机时钟上，可以直接算端到端延迟。

### 3.2 事件合同 v0.3 提案（解决 EMG-001 的 P1–P6）

|项|提案|理由|
|---|---|---|
|激活编码|**边沿式**：TRUE 持续 ≥ T_on 后发一次 `SWITCH`；保持期间不再发|与 C4 最短激活时间一致；减少重复包；AAC 仍保留 NEEDS_REST_REARM 兜底|
|静息编码|IDLE 持续 ≥ T_rest 且样本无缺口、未饱和、全部为有限值才发一次 `REST`（“已证实静息”）；窗口含 NaN / Inf、缺口或饱和时 L2 输出 REJECT，并重置 T_rest 计时|缺包 ≠ 静息；对应 C3 的“先低于静息阈值再触发”。Codex 复核 EMG-001 时实测：当前骨架 `ThresholdClassifier(1).classify(float("nan"))` 返回 IDLE（NaN 比较为假），Claude 复现一致；EMG-002 须先修|
|REJECT / 断连|不发事件；本地日志记录原因|拒绝不能解锁|
|置信度|`SWITCH`: c = clip(0.5 + 0.5·(x − θ)/(μ_act − θ), 0, 1)；`REST`: c = clip(0.5 + 0.5·(θ − x)/(θ − μ_rest), 0, 1)。x 为窗口中位包络，θ 为阈值，μ 为校准中位数。pilot 后冻结|有界、可解释、非常数；阈值处为 0.5|
|AAC 侧 REST 门槛|REST 也须 c ≥ minConfidence 才能重新允许（修 F2，需 AAC 工作 PR）|两层都防低质量静息|
|seq|16 位，每个事件 +1，重发保持原 seq，回绕 65535 → 0 视为新事件，设备重启从 1 开始|对应 AAC 重连清空 lastSeq|
|心跳|1 Hz，内容含当前 L2 状态；AAC 3000 ms 无心跳 → 断连|固件已有 3000 ms 超时；Web 回放以显式事件模拟|
|断连时的待确认|**断连即清除 pendingConfirm**，重连后须重新选择（新发现 F7：当前 AAC 的 SET_CONNECTION 不清除待确认）|防止旧答案在重连后被确认|

T_on、T_rest、θ 的 k 值在 pilot 中确定并冻结（候选：T_on 150 ms，T_rest 300 ms，θ = μ_rest + k·σ_rest，k ∈ {3, 5, 8}，参考 M5 的 Modified Hodges 形式）。

### 3.3 交互设计（研究任务模式）

研究任务不用完整 L1–L4 词库，固定一个双语 Yes / No 页面，避免词库导航混入输入误差。

|要素|设计|依据|
|---|---|---|
|目标|两个目标 `Yes` / `No`，加一个 `Pause`（暂停扫描，用于主动休息）|二元任务；暂停是自主权|
|扫描|自动单开关扫描，焦点循环 Yes → No → Pause；周期 T_scan 由 pilot 测得的中位激活反应时按 Scanning Wizard 的“0.65 规则”推算（**公式方向待核原文**，暂用 T_scan = RT_med / 0.65），取值限制在 1000–3000 ms，pilot 后冻结|Koester & Simpson（M2）；Judge 2025 的 500–1500 ms 反应时区间（C2）；Caligari 2022 把扫描间隔从 1200 ms 调到 800 ms（C8）|
|选择|焦点所在目标被选中，进入确认页，**不发声**|AAC-001 已验证|
|确认策略（自变量）|**DIRECT**：选中即发声。**CONFIRM**：确认页 `Speak` / `Cancel` 两项，**默认焦点在 `Cancel`**，扫描到 `Speak` 时激活才发声|F1：当前默认焦点在 Speak，误触可直接发声；默认 Cancel 让无动作的结果是“不说话”|
|取消|CONFIRM 下扫描到 Cancel 时激活，或确认页超时（2 个扫描周期）自动取消|超时取消 = 不替用户作答|
|反馈|焦点高亮 + 提示音；选择 / 拒绝 / 确认各有不同提示音；顶部 SIM / BLE / PAUSED 标识|AGENTS“诚实连接标识”|
|断连|显示 PAUSED，停止扫描，清除待确认（F7）；重连后显示“请先放松”直到收到有效 REST|v0.2.0“断连使旧答案失效”|
|静音|每次 session 开始检查并记录静音状态（固件默认 silent = true）|区分发声请求与实际播放|

需要的 AAC 改动（另立 AAC-002 工作 PR，负责人批准后做）：研究任务页、确认策略开关与默认焦点、REST 置信度门槛、断连清除待确认、串口日志增加事件字段。

## 4. 研究假设（对应 RQ1 / RQ2）

v0.2.0 的 H1–H3 保留，H3 细化；新增 H4–H6。所有数值目标在 pilot 后、正式测试前冻结并写入 decision_log。

|假设|陈述|零假设|主要测量|分析单位|拟定目标（pilot 后冻结）|
|---|---|---|---|---|---|
|H1（RQ1）|有意激活的包络与静息可区分|无系统差异|每试次保持窗特征分布、重叠|试次|描述性|
|H2（RQ1）|会话校准阈值优于固定阈值|无改善|同一留出试次上的激活 balanced accuracy 差值|会话|描述性，逐会话|
|H3（RQ1→RQ2）|在 CONFIRM 策略下，提示式 Yes/No 任务成功率达到工程目标|未达到|任务成功率（含超时与错误在分母）|任务机会|≥ 90%|
|H4（RQ2，完整性）|在 CONFIRM 策略与 v0.3 合同下，所有故障与干扰场景中**未确认发声、取消后发声、旧答案执行、重复发声均为 0**|至少出现 1 次|四类完整性违规计数|事件|0（合成）；0（自测）|
|H5（RQ2，代价）|相对 DIRECT，CONFIRM 降低非意图发声，代价是每个正确回答的时间增加|无差异|非意图发声次数；每个正确回答的时间；每次回答的激活次数（click load）|任务机会、会话|描述性对比，报告时间代价|
|H6（RQ1↔RQ2，等价）|对同一 SYNTHETIC 轨迹，Python 参考、Web 引擎、CoreS3 的事件级判定一致|存在差异|逐事件一致率；首个差异位置|事件|100%；如不一致，报告首个差异与原因|

H4 和 H6 的合成部分不依赖人体数据，即使自测未完成也能给出结论；H1–H3、H5 依赖自测。

## 5. 实验阶段与流程

|阶段|有无人体|内容|产出|
|---|---|---|---|
|S0 合成一致性|无|MT-001 扩展为轨迹集 MT-001…MT-008（见 5.1），分别送入 Python 门控、Web 引擎、CoreS3（串口注入）|H6 一致率；H4 合成部分|
|S1 台架链路|无（不戴电极）|Shield 发合成包络或静置；测丢包、间隔、心跳、断连检测、重连恢复；V2 测串口往返|G2 决策；链路指标|
|S2 Pilot|自测|电极位置探索（单独记录）；每状态约 10 次（静息、低用力尝试张手/握拳）；测反应时 → 定 T_scan；选 k、T_on、T_rest；决策门 G1（两动作可分？否则单激活扫描。**不采用同一动作的幅度分级**，该方式已有专利 C9，且增加用力负担）|冻结参数表|
|S3 正式|自测，3 次会话|每次会话：校准（静息 5 × 3 s、激活 5 × 3 s）→ 四个交替阶段 A-B-A-B（DIRECT / CONFIRM，起始条件每次会话随机）|H1–H5 数据|
|S4 故障注入（嵌入在 S3）|自测|每块一次随机时刻断开 Shield 电源；一次“持续保持 5 s”；一次“快速双激活”|H4 自测部分|

### 5.1 合成轨迹集（S0）

MT-002 至 MT-008 的事件脚本与预期已写成 [synthetic/](synthetic/) 下的 SYNTHETIC JSON（MT-001 见 AAC 仓 `docs/rmms/log/SYNTHETIC-MT-001.trace.json`）。MT-005、MT-006 文件中同时记录了基线 10e104c 上观察到的实际行为，作为修复前对照。

|ID|场景|预期|
|---|---|---|
|MT-001|预览、持续激活、重复 seq、低置信度、过早重触、取消、重选、确认、断连重连（AAC-001 已发布）|1 次发声|
|MT-002|长静息 10 min，无激活|0 发声、0 选择|
|MT-003|阈值附近抖动（包络在 θ ± 5% 振荡）|0 发声；选择数 ≤ 合同允许|
|MT-004|持续保持 10 s|最多 1 次选择，0 未确认发声|
|MT-005|待确认时断连，重连后立即激活|待确认被清除；0 发声|
|MT-006|低置信度 REST 后激活（AAC-001 的 E5/E6）|v0.3 合同下被拒绝|
|MT-007|seq 回绕与发送端重启|不误判为重复，不漏判|
|MT-008|BLE 发送 LEFT / RIGHT、SELECT 字样、无 c 字段|全部拒绝且原因可区分|

### 5.2 正式会话（S3）流程，约 50 分钟

设计形式：**单被试交替处理设计（A-B-A-B reversal），三次会话复制**。依据 Lobo et al. 2017 对单被试设计的建议（M12）：至少四个阶段、每阶段至少 5 个数据点、至少三次复制、阶段顺序随机化，并按 SCRIBE 2016 清单报告。A / B 分别为 DIRECT / CONFIRM，每次会话用抛硬币决定从 A 还是 B 开始（记录结果）。

1. 记录：日期、会话号、起始条件、路径（V2/V3）、固件与软件 SHA、电极位置照片编号（本地）、姿势、静音状态、T_scan 与阈值参数。
2. 皮肤准备、贴电极、Shield 电池供电（佩戴时不接 USB）。
3. 校准：静息 5 × 3 s、低用力激活 5 × 3 s，交替，提示音引导。计算 θ（不使用后续测试数据）。另做 1 次 3 s 最大自主收缩（MVC）作为刻度参照，报告 θ 占 MVC 包络的百分比，但不用 MVC 决定 θ。依据 Stepp Lab 校准手册（C7，Zotero 全文核对）：它每次使用前重新校准，先以最大收缩定灵敏度，使用时只需达到约一半刻度（6 灯亮 3 灯）即算一次点击；本设计保留“每次会话重新校准”，但以低用力激活定阈值，避免把最大用力当作日常输入（v10）。
4. 四个阶段，每阶段约 8 分钟：
   - 10 次提示式 Yes / No（5 / 5，随机，同一答案不连续超过 3 次）；提示由电脑屏幕显示，CoreS3 不显示答案。
   - CONFIRM 阶段另加 2 次“改主意”：提示“选 Yes，然后取消，再选 No”（或相反）。
   - 90 秒“无意图”：扫描运行，手臂放松，朗读或看视频，测自发误触。
   - 3 次“干扰动作”：电脑在随机时刻提示一个非沟通动作（调整坐姿、用佩戴侧手臂拿水杯、咳嗽、另一只手打字 5 s、转头说话、轻敲桌面，轮换）。任何动作都不应产生回答。这让 H5 可检验：只靠自发误触时两种策略的非意图发声可能都为 0（参照 M6）。
   - 1 次随机断连（断开 Shield 电源 5 s 后恢复）。
   - 阶段间休息 2 分钟，记录疲劳（0–10）。
5. 会话结束：每种条件一份 Raw NASA-TLX（自评，仅描述）。

单个提示试次的超时：3 个完整扫描周期；超时计为失败。

## 6. 测量与日志

### 6.1 事件日志字段（CSV，三处同一格式）

`case_id, session, block, policy, path, source, protocol_rev, seq, t_host_ms, t_dev_ms, l2_state, signal, confidence, armed_before, decision, reason, focus_before, focus_after, pending_confirm, speech_seq, speak_id, prompt_id, prompt_target, t_prompt_ms`

只有同一时钟域内的时间可以相减。V2：主机时钟覆盖事件发送与 `[SPEAK]` 接收；V3：分别报告 Shield 侧（激活起始 → 发包）和 CoreS3 侧（收包 → UI → 发声请求），不跨设备相减。

### 6.2 指标

|层|指标|定义|来源|
|---|---|---|---|
|识别|Balanced accuracy、灵敏度、特异度|v0.2.0 / 05 指标字典|H1、H2|
|事件|假激活率|无意图块中被接受的 SWITCH / 分钟|M1、M6|
|事件|漏激活|提示后在超时内无被接受 SWITCH 的比例|M1|
|事件|反应时|提示出现 → 被接受 SWITCH（主机时钟）|C2|
|事件|click load|每个正确回答所用的被接受激活数|M3|
|沟通|任务成功率|超时内发声且与提示一致 / 全部提示|H3|
|沟通|每个正确回答的时间|提示 → 正确发声|H5|
|沟通|完整性违规|未确认发声、取消后发声、断连后旧答案执行、重复发声，各自计数|H4|
|沟通|改主意成功率|按提示完成“选-取消-重选”且只发一次正确语音的比例|H4、H5|
|系统|延迟|收包 → UI 更新；确认 → 发声请求；（V2）事件发出 → `[SPEAK]`|H6、RQ2|
|系统|链路|丢包、重复、乱序、断连检测时间、重连至首个有效 REST 的时间|S1、S4|
|系统|一致率|三处实现对同一轨迹逐事件判定相同的比例；首个差异|H6|
|主观|疲劳 0–10、Raw TLX|仅描述，n = 1|—|
|信息量（次要）|ITR（Wolpaw，N = 2）|用于与 B1 等文献对比；不作为主结论|B1|

### 6.3 预期样本量

3 会话 × 4 阶段 × 10 提示 = 120 次提示（每策略 60，每阶段 10 个数据点 ≥ 5）；CONFIRM 改主意 12 次；无意图共 18 分钟（每策略 9 分钟）；干扰动作 36 次（每策略 18）；断连 12 次（每策略 6）。另在 S0 合成轨迹中覆盖持续保持与快速双激活。数字可在 pilot 后调整，调整须记录。

## 7. 分析计划

1. 逐会话报告，不合并成总体推断；比例给出 Wilson 95% 区间并说明它只描述本人试次内的精度。
2. H2：固定阈值（pilot 冻结值）与会话校准阈值在**同一批**正式试次上比较，按试次划分，不从测试段重选阈值。
3. H5：按单被试设计的目视分析报告每阶段的水平、趋势与阶段间重叠（非意图发声、每个正确回答的时间、click load），三次会话为三次复制；方向在三次会话中一致才写“观察到一致差异”。可补充非重叠比例（如 Tau-U）作描述，不做总体推断。
4. H4：任何一次违规都判定 H4 不成立，并按 6.1 日志定位首个出错层（分类 → 传输 → 仲裁 → 焦点 → 确认 → 播放）。0 次违规时不能说“发生率为 0”，按“三法则”报告 95% 上界 ≈ 3/N（例如 CONFIRM 下 N = 60 次提示 + 12 次改主意 + 18 次干扰动作 + 6 次断连 = 96 个机会时，上界约 3/96 ≈ 3.1%）。
5. H6：一致率必须为 100%；否则报告首个差异的轨迹、步骤、层和修复提交。
6. 失败与跳过（会话中止、电极脱落、静音未关）如实列出，不删除。

## 8. 结论模板（先写好，避免看结果再改口径）

|结果|允许的结论|不允许的结论|
|---|---|---|
|H4 合成与自测均为 0 违规|“在测试的故障与干扰场景中，原型未产生未确认、取消后、过期或重复的发声。”|“系统对卒中患者是安全的”|
|H4 出现违规|“在 [场景] 下出现 [类型] 违规，首个差异位于 [层]，已在 [提交] 修复 / 未修复。”|隐去或只报修复后结果|
|H3 达标|“在研究者自测（n = 1，低用力动作）下，CONFIRM 策略的 Yes/No 任务成功率为 x/60。”|推广到目标人群；称为临床可用|
|H3 未达标|报告失败分母与主要失败类型（漏激活 / 超时 / 错选）|调整阈值后重算同一批数据|
|H5 CONFIRM 降低非意图发声且更慢|“显式确认以每个回答多 y 秒为代价，消除了 z 次非意图发声。”|“确认总是更好”|
|H5 无差异|“在本条件下未观察到差异；非意图发声本身很少，比较的检验力不足。”|“确认没有必要”|
|H6 = 100%|“三处实现在 8 条合成轨迹上逐事件一致。”|据此声称真机表现|
|G1：两动作不可分|“单激活 + 自动扫描是本条件下可行的路径。”|声称两动作在任何特征空间都不可分|

## 9. 效度威胁与局限

- **自测（n = 1）**：健康研究者的低用力动作不能复现偏瘫、痉挛、疲劳、异常募集或失语的理解负担；研究者知道提示与假设，存在期望偏差。缓解：提示随机、提示由电脑给出、预先冻结参数、记录所有失败。
- **顺序与学习效应**：B1 显示顺序效应可大于配置效应。缓解：会话内 A-B-A-B 交替、起始条件随机、三次会话复制（M12）。
- **第一人称研究的立场**：研究者同时是设计者与被试，属于 HCI 中的第一人称 / 自传式设计方法（M13）。其严谨性来自详细记录、三角互证与透明写作，而非可重复性；论文需说明研究者立场与可能的偏差。
- **无意图块的代表性**：朗读或看视频只是日常活动的有限近似（参照 M6）。
- **V2 路径**：经电脑转发不是最终的独立形态，论文需明确标注。
- **L4 / LLM（D004）**：研究任务关闭 L4；L4 只在 Limitations / Future Work 中讨论，包括意图保持风险。
- **新颖性**：基于 2026-12-14 的检索；单项技术均有先例（C1–C11）。

## 10. 安全与数据治理

- 测试前确认课程对自测的伦理 / 实验室安全要求（DATA_GOVERNANCE 当前为 TBD）。
- 佩戴时只用电池供电与无线传输；编程或充电前拆下 Wireless Shield。
- 原始包络与视频只留本地 `data/raw/`（git-ignored），仓库只放汇总表与 SYNTHETIC 示例；不把原始记录交给任何 AI 工具。
- 视频只拍设备与手臂，不出现可识别信息。

## 11. 产出与论文映射

|产出|论文位置|
|---|---|
|图 3：分层联动机制（3.1 表的图形版），标出 V2 / V3 与每层负责方|Design 3.2 / 3.4|
|表：事件合同 v0.3|Design 3.4|
|图：MT-001 逐步时间线（AAC-001 表格的图形版，SYNTHETIC 标注）|Design 或 Evaluation Plan|
|表：H1–H6、测量、分析单位、冻结目标|Evaluation Plan 4|
|表：结论模板（压缩版）|Evaluation Plan 4 末|
|视频 100–130 s：取消与持续保持保护；130–155 s：断连后旧答案被清除|演示视频|

## 12. 时间线（截止 2026-12-21 16:00）

|日期|任务|
|---|---|
|12-14|本草案；负责人审阅；AAC-001 / EMG-001 复核|
|12-15|负责人批准设计与 v0.3 合同（D006）；AAC-002（研究任务页、F1/F2/F7 修复）开工；S0 轨迹集|
|12-16|S1 台架；G2 决策（V2 / V3）；伦理/安全确认|
|12-17|S2 pilot，冻结参数|
|12-18–19|S3 三次会话（可两天完成）|
|12-19–20|分析、图表、写 Evaluation Plan 与 Discussion|
|12-21|视频、终检、提交|

若时间不足，按下表降级，论文中如实写明所用级别：

|情况|降级方案|对假设的影响|
|---|---|---|
|AAC-002 固件改动（研究任务页、默认 Cancel、F2/F7）12-17 前未完成|正式实验用现有固件的 Quick Talk 页 + 显式确认（默认焦点 Speak），F1/F2/F7 作为已知缺陷记录；H4 的合成部分用 Web 引擎证明修复前后的差异|H5 的 CONFIRM 条件变为“默认 Speak”，需在论文中说明|
|Shield 端识别（V3）未开放|V2：Python 门控 + USB 串口|无；只影响系统形态描述|
|BLE 包络链路不稳定（S1 不通过）|有线 MyoWare → 电脑 ADC（不佩戴时充电 / 编程规则不变），仅用于 RQ1；RQ2 用合成事件|RQ2 自测部分取消，H4/H6 仅合成|
|自测会话不足 3 次|报告已完成会话，其余写入 Evaluation Plan 的未来执行|H1–H3、H5 证据变弱，只做描述|

## 13. 待负责人决定

|编号|决定|建议|
|---|---|---|
|D-a|批准本设计为 v0.3.0（D006）|批准后再改 AAC / EMG 代码|
|D-b|F1：确认页默认焦点改为 Cancel，并把 DIRECT / CONFIRM 作为自变量|改|
|D-c|v0.3 合同：边沿式激活、已证实静息、REST 置信度门槛、断连清除待确认|采纳|
|D-d|开放 EMG 固件或 V2 Python 门控实现阶段|先开放 V2（Python），V3 视时间|
|D-e|无意图块的活动内容（朗读 / 看视频 / 交谈）|朗读 + 看视频各半|

---

## 附录 A · 论文 Evaluation Plan 英文草稿（约 480 词，对应 06-paper 第 4 节预算）

> Draft for the ACM article. Numbers in brackets are frozen after the pilot. Citations refer to keys in literature-review.md and must be verified in Zotero before submission.

**4.1 Ethics and scope (≈80 words).** All human testing is researcher self-testing (n = 1); no stroke survivors or other participants take part. The researcher uses low-effort or deliberately incomplete hand movements, a functional approximation of selected motor-access constraints, not a simulation of stroke or aphasia. Raw recordings stay on local encrypted storage. Results can establish engineering feasibility under the tested conditions only; they cannot support claims about target users, intent decoding or clinical benefit.

**4.2 RQ1: from muscle activity to switch events (≈170 words).** One MyoWare 2.0 channel (envelope output) is recorded over the forearm. After a pilot that fixes the electrode site, threshold multiplier, minimum activation time and verified-rest duration, three sessions each start with a short calibration (5 × 3 s rest and activation). H1 asks whether activation and rest envelopes separate; H2 compares a fixed threshold with the session-calibrated threshold on the same held-out trials, reporting balanced accuracy per session. Because accuracy alone does not reflect switch use [C2, M1], we also report event-level measures: false activations per minute during a three-minute no-intent block (reading or watching a video with the arm at rest) [M6], missed activations within the prompt timeout, and response time from prompt to accepted event. Two-gesture mapping is retained only if the pilot shows reliable separation (decision gate G1); otherwise one activation drives automatic scanning.

**4.3 RQ2: communication integrity on the embedded terminal (≈170 words).** The CoreS3 runs a fixed bilingual Yes / No / Pause page with single-switch automatic scanning; the scan period is derived from pilot response times [M2]. Each session follows an A-B-A-B single-case design with a randomised starting condition, replicated over three sessions [M12]: DIRECT (selection speaks immediately) and CONFIRM (selection opens Speak / Cancel with focus defaulting to Cancel). Each phase has ten randomised prompts, a 90-second no-intent period, three cued non-communicative movements and one injected link loss; CONFIRM phases add two change-of-mind prompts. H3 tests whether CONFIRM reaches [90%] task success, counting time-outs and errors in the denominator. H4 states that no unconfirmed, post-cancel, stale or duplicate utterance occurs. H5 estimates what confirmation costs: time and activations per correct answer against unintended utterances prevented. Utterance requests and actual playback are logged separately.

**4.4 End-to-end verification (≈60 words).** Before human testing, eight SYNTHETIC traces with injected faults (holds, jitter, duplicate or missing confidence, low-quality rest, link loss) are replayed through the Python reference, the web engine and the CoreS3 firmware. H6 requires identical event-level decisions; any mismatch is reported by the first layer at which the implementations diverge.

---

## 附录 B · 图 3 联动机制（Mermaid 源，供论文重绘）

```mermaid
flowchart LR
  subgraph Body["Body-side node (MyoWare 2.0 + Wireless Shield, battery)"]
    L0[L0 Envelope samples\nseq, t_dev, value] --> L1V3[L1-L3 on Shield\n(V3 target)]
  end
  subgraph Host["Laptop (V2 fallback)"]
    L1V2[L1 window feature\nL2 TRUE/IDLE/REJECT\nL3 SWITCH / verified REST / none]
  end
  subgraph Term["CoreS3 terminal (AAC)"]
    L5[L5 Arbiter\nseq, confidence, rest re-arm,\nrefractory -> SELECT/IDLE/reason]
    L6[L6 Scan + preview\nYes / No / Pause]
    C{Policy}
    L7[L7 Speech request\n-> playback]
  end
  L0 -- "BLE envelope" --> L1V2
  L1V2 -- "USB serial CSV events" --> L5
  L1V3 -- "BLE gesture + heartbeat" --> L5
  L5 --> L6 --> C
  C -- DIRECT --> L7
  C -- "CONFIRM: Speak/Cancel\n(default Cancel)" --> L7
  X[(Link loss)] -. "pause, clear pending,\nrequire verified REST" .-> L5
```

图注要点：实线为 V2 / V3 两条路径；虚线为故障处理；每层下方在论文图中标注“已实现 / 仿真 / 计划”。

---

## 附录 C · F7 的证据（SYNTHETIC，2026-12-14）

**引擎回放（真实运行，Web 引擎，基线 10e104c）**：binary-autoscan，REST → SWITCH 选中 `l3-qt-yes`（待确认，焦点在 Speak）→ 断连 → 重连 → REST → SWITCH。结果：重连后 `pendingConfirm` 仍为 `l3-qt-yes`，随后 `speechEventSeq` = 1，说出的是断连前的 “Yes”。即断连前的旧答案在重连后被一次激活确认。

**固件（静态推断，未运行）**：`aac_state_machine.cpp` 第 234–236 行的 `setPausedDisconnected` 只改暂停标志和状态文字，不清除 `confirmPending_`，预计行为相同，需在 CoreS3 上复测。

**复现**：把下面的探针放入 MuscleTalk-AAC `web/tests/_mt005.test.ts` 后运行 `npx vitest run tests/_mt005.test.ts`，运行后删除（脚本只读，不改源码）。

```ts
// SYNTHETIC-MT-005 probe (engine level)
let a = aacReducer(createInitialAacState(), { type: 'JUMP_QUICK_TALK' }, ctx);
let arb = createInitialArbiterState(true, true);
send(1,'REST',0.95,0); send(2,'SWITCH',0.9,600);          // pending: l3-qt-yes
arb = setArbiterConnection(arb,false,profile); a = aacReducer(a,{type:'SET_CONNECTION',connected:false},ctx);
arb = setArbiterConnection(arb,true,profile);  a = aacReducer(a,{type:'SET_CONNECTION',connected:true},ctx);
send(1,'REST',0.95,5000); send(2,'SWITCH',0.9,5600);       // -> speechEventSeq 1, spoken l3-qt-yes
```

这条证据把 v0.2.0 表中“Link lost / stale packet → Invalidate old answer”从设计意图变成了可检验的缺陷，是 H4 与合同 v0.3 “断连清除待确认”一条的直接依据。

---

## 附录 D · 论文用英文：假设表与结论段落模板

### D.1 Hypotheses (for Section 4)

| ID | Hypothesis | Null | Unit |
|---|---|---|---|
| H1 | Envelope amplitude during attempted activation is distinguishable from rest at one fixed forearm site. | No systematic difference. | Trial |
| H2 | A session-calibrated threshold yields higher activation balanced accuracy than a fixed threshold on the same held-out trials. | No improvement. | Session |
| H3 | With explicit confirmation, prompted Yes/No task success reaches the pre-registered engineering target [90%]. | Target not reached. | Prompt |
| H4 | With confirmation and the v0.3 event contract, no unconfirmed, post-cancel, stale or duplicate utterance occurs under scripted faults and cued non-communicative movements. | At least one violation. | Opportunity |
| H5 | Compared with direct selection, explicit confirmation reduces unintended utterances at a measurable cost in time and activations per correct answer. | No difference. | Phase (single-case) |
| H6 | The Python reference, web engine and CoreS3 firmware make identical event-level decisions on the same SYNTHETIC traces. | At least one divergence. | Event |

### D.2 Conclusion paragraph templates (fill after analysis; delete the unused branch)

**RQ1.** "In researcher self-testing (n = 1) with low-effort forearm activation, activation and rest envelopes [were / were not] separable at the selected site (H1), and session calibration [improved balanced accuracy by x–y points across three sessions / did not consistently improve accuracy] (H2). False activations during no-intent periods were [r per minute]; [k] of [n] prompts were missed. These results describe one healthy participant and do not indicate performance for people with post-stroke motor impairment."

**RQ2.** "On the standalone CoreS3 terminal, explicit confirmation achieved [x/60] prompted Yes/No successes (H3). Across [96] confirmation-condition opportunities, including link losses and cued non-communicative movements, we observed [no / k] integrity violations (H4; 95% upper bound [3.1%] when none occurred). Relative to direct selection, confirmation [prevented u unintended utterances at a median cost of t s and a activations per correct answer / showed no consistent difference across three replications] (H5). All three implementations [agreed on every event of eight SYNTHETIC traces / first diverged at <layer> in <trace>] (H6)."

**Overall.** "MuscleTalk shows that a single-channel sEMG switch can drive a minimal bilingual AAC terminal [while preserving / but did not yet preserve] the user's control over what is said under the tested conditions. The main open question is whether these properties hold for people with post-stroke aphasia and upper-limb impairment, whose activation, fatigue and comprehension differ from the researcher's; this requires an approved study with the intended users. The L4 language-model extension was excluded from evaluation and is left for future work."
