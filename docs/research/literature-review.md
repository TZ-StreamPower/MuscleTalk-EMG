# Research literature review · MuscleTalk（活文档）

[最终实验设计草案](v0.3.0-draft/final-integrated-experiment.md) · [迭代记录](../rmms/log/EXP-FINAL-2026-12-14.md) · [v0.2.0 文献表](v0.2.0/research-question-development.md#6-core-references-and-zotero-entry-points) · [选文思路演化](literature-selection-evolution.md)

本文件记录为最终 EMG × AAC 联动实验做的文献检索：每条文献怎么找到的、读到什么程度、能支持什么、不能支持什么，以及它如何改变实验设计。它服务于 RQ1 + RQ2（D003）。

## 0. 读法与核验等级

|等级|含义|
|---|---|
|**W**|Claude 通过网页读取了出版方页面、开放全文或预印本的相关部分（2026-12-14）。未在 Zotero 中核对 PDF，页码未核|
|**A**|只读到题录或摘要|
|**Z**|已在负责人的 Zotero 中对照 PDF 全文核对（2026-12-14 起，负责人授权只读访问；见第 6 节）。页码以 PDF 为准

论文最终引用前，每条都要升级到 Z，并补 DOI、页码与“原文支持范围”。下表中的数字是从网页读取的，引用前必须对照原文。

分类：**相近实验**（与本项目最接近、决定新颖性边界）；**可用参考**（可直接支撑论证或方法）；**备选参考**（视篇幅取舍）；**背景**。

## 1. 相近实验（新颖性边界）

|ID|文献|等级|做了什么|与本项目的重叠|本项目的区别|对设计的影响|
|---|---|---|---|---|---|---|
|C1|Lee, D., Lee, S., Lee, K. J. & Lee, G. (2019). Biological surface electromyographic switch and necklace-type button switch control as an AAC input device: a feasibility study. *Australas. Phys. Eng. Sci. Med.* 42, 839–851. doi:10.1007/s13246-019-00766-1|**Z**（Zotero 全文，2026-12-14）|sEMG 经放大、滤波、整流、平滑，单片机把“包络 − 阈值”判为 ON/OFF，经 BLE HID 以键盘键值发给智能设备上的 AAC 应用（“My AAC”）；阈值由配套 App 调整并存入 EEPROM；单开关时可用自动扫描。**15 名参与者：7 名成人偏瘫卒中幸存者 + 8 名四肢瘫脑瘫儿童 / 青少年**，纳入条件含“有言语或语言障碍但无构音结构问题”、MMSE ≥ 24；三轮迭代可行性测试（5 / 5 / 5 人），12 题 5 级 Likert + 访谈；主要问题是 AAC 设置复杂|**最接近，且人群重叠**：sEMG 开关 + 蓝牙 + AAC 扫描，**参与者包含有言语或语言障碍的卒中偏瘫者**|结局只有满意度 Likert 与访谈；无事件级误触、误发声、取消、断连指标；无确认步骤描述；AAC 跑在通用智能设备上。本项目是独立嵌入式终端 + 显式确认 + 故障状态语义，且只做研究者自测（D005）|评估必须超出“可行 / 满意”；论文须正面承认 Lee 2019 已在卒中言语语言障碍者中试过 EMG 开关 AAC，本项目的区别在沟通完整性指标与故障语义，不在人群或输入方式；记录设置负担（与其主要发现对应）|
|C2|Judge, S. (2025). Exploring electromyography for assistive technology: feasibility, usability and performance of a dry sensor EMG switch. *Disabil. Rehabil. Assist. Technol.* 20(7), 2315–2326. doi:10.1080/17483107.2025.2501746|**Z**（Zotero 全文，2026-12-14）|16 人招募（MND、CP、DMD、脑干卒中等），emego 干电极开关，Scanning Wizard 反应时测试；EMG 对 5/8 人更快（最快均值 483 ms）；误触在所有情况下不优于传统开关；设置复杂、需反复调阈值；**开关逻辑**：信号高于阈值并持续“阈值时间”才算一次激活，输出最短 50 ms 的开关信号（HID 手柄键 → 空格键 → Scanning Wizard）；作者明确写“无法判断误触来自开关还是用户动作”|EMG 开关用于扫描式访问，报告反应时与误触|它用通用扫描软件做开关测试，不评估完整沟通任务；不涉及确认/取消与断连|采用其指标（反应时、误触、每次按压次数）；把“阈值漂移/重复校准”作为显式测量项；反应时规划区间 500–1500 ms 用于设定扫描周期|
|C3|Control Bionics (Schorey, Ford, Wong). WO2019099831A1 / US11284844B2. *EMG assistive communications device with context-sensitive user interface.* 优先权 2017-11-16|W（专利页）|NeuroNode：可穿戴 EMG，蓝牙/Wi-Fi；静息阈值与开关阈值随趋势调整；信号须先低于静息水平再升至开关阈值才触发；“ignore repeat”；自动/单开关扫描；情境感知沟通面板|**静息后再触发（rest re-arm）已有专利先例**；无线 EMG + AAC 扫描已商业化|本项目不能把 rest re-arm 或 EMG→AAC 扫描当作新贡献|**v1 → v2 的关键修订**：新颖性改为“沟通完整性评估 + 开放低成本嵌入式终端 + 分层首差定位”，见迭代记录|
|C4|Andreasen, D. (2005). EMG single switch activation algorithms and methods. RESNA 28th Annual Conference.|W|陷波、整流、积分、阈值；Minimum On Time、Tailbite（释放后锁定）、报警延时；3 名 ALS 用户 4–8 个月 beta 使用，其中 2 人用于语音生成设备；无定量指标|去抖与释放后锁定是 EMG 开关的经典做法|无定量评估|不应期与最短激活时间沿用该先例，引用为设计依据而非创新|
|C5|Iqbal, A. et al. (2024). MyoWare-based muscle switch for control, therapy, and communication in individuals with physical disabilities. *The Sciencetech* 5(1), 15–28；前身预印本 Iqbal, A. (2021). A wearable low-cost muscle activated switch for wireless control for the physically challenged patients. Research Square. doi:10.21203/rs.3.rs-1146360/v1|W（全文页面 + 预印本）|MyoWare + Arduino Pro Mini + BlueSMiRF（HID 鼠标），接笔记本上的 Grid 3：第 1 次收缩开始纵向扫描、第 2 次横向、第 3 次执行；另有环境控制与游戏化治疗。**无参与者、无定量结果、无独立确认步骤**|MyoWare 低成本开关 + 蓝牙 + AAC 扫描|依赖电脑上的 Grid 3；无评估；无确认/取消；本项目有事件级与沟通级评估|“MyoWare + 蓝牙 + AAC”本身不新，论文须明确引用；其列出的局限（电极位置、疲劳、干扰、连接）作为本项目威胁清单|
|C6|Garcia-Conde, B. & James, C. J. (2016). On the development of a low-cost EMG switch for communication using minimal muscle contractions. *EMBC 2016*, 1668–1671. doi:10.1109/EMBC.2016.7591035|W（摘要）|低成本、便携 EMG 开关，检测眉部微小残余收缩，转成二值 Yes/No 信号，面向重度残障 / 闭锁综合征；19 名健康志愿者初步测试，约 87% 准确率；摘要未述算法|**“最小收缩 → 二值 Yes/No + 健康志愿者测试”与本项目高度重合**|只报告开关准确率；无 AAC 终端、无确认/取消、无断连与误发声评估；面部而非前臂|论文中必须引用并对比；它支持“健康志愿者可做技术可行性”的写法；本项目以沟通完整性区分|
|C8|Caligari, M., Giardini, M. & Guenzi, M. (2022). Writing blindly in incomplete locked-in syndrome with a custom-made switch-operated voice-scanning communicator: a case report. *Brain Sci.* 12(11), 1523. doi:10.3390/brainsci12111523|W|单名不完全闭锁患者；机械杠杆单开关 + 纯听觉两级扫描（组 → 字母），笔记本运行；扫描间隔 1200 → 800 ms；两年随访仍使用，约 2 词/分钟，QUEST 2.0 评分|定制单开关扫描沟通器 + 长期使用|机械开关、笔记本、听觉扫描、单病例；无 EMG|扫描间隔调整与长期使用评价（QUEST）可作未来工作参考；听觉扫描对失语者理解负担大，本项目保留视觉 + 提示音|
|C9|Control Bionics (Schorey, Ford, Wong). US 12,455,623 B2. *Multiple switching electromyography (EMG) assistive communications device.* 申请 2021-12-20（公开 2022-04-14）|W（USPTO 公报）|一个电极设备上设静息阈值与两级开关阈值；信号从静息升起再回落的一次事件，按幅度落入哪一区间输出第一或第二开关信号（或忽略超限）|“单通道多级幅度 → 多个开关”已有专利|本项目不使用幅度分级做两命令|**设计决定**：决策门 G1 只比较两种动作（张手 / 握拳）是否可分，不采用同一动作的幅度分级；并在论文中注明此先例|
|C10|Control Bionics. US 11,853,478 B2. *Multi-modal switching controller for communication and control.* 2023-12-26 授权，优先权 2020-07-23|W（Justia）|控制器连接 EMG 等多种传感器、AAC 界面与受控设备；可选访问模式（含扫描）；检测有意信号后按模式解释|EMG + 扫描 + AAC 的控制器架构|本项目是单通道、单任务、开放实现，研究重点是完整性评估|引用为商业 / 专利现状，说明“EMG 驱动 AAC 扫描”属已知架构|
|C7|Stepp Lab, Boston University & Madonna Rehabilitation Hospital (2017). sEMG-based switch design（开源项目页）|**Z**（Zotero 全文，§7）|Arduino UNO + sEMG，患者特定阈值，输出等效机械开关的二值信号，开源 BOM 与校准说明|开源 sEMG AAC 开关|无评估数据；无终端|作为开源先例引用|
|C11|Cler, G. J., Nieto-Castañón, A., Guenther, F. H., Fager, S. K. & Stepp, C. E. (2016). Surface electromyographic control of a novel phonemic interface for speech synthesis. *Augment. Altern. Commun.* 32(2), 120–130. doi:10.3109/07434618.2016.1170205|**Z**（Zotero 全文摘要与引言）|残存面部肌肉 sEMG 控制二维光标，在屏幕音素界面上选目标合成语音；实验 1 为无运动障碍者 8 次训练，实验 2 为 1 名 AAC 使用者（格林-巴利综合征）2 次|sEMG 作为 AAC 输入；健康者训练 + 单个真实用户的两段式设计|连续光标、非单开关扫描；面部；无确认 / 取消与故障语义；非卒中|方法先例：说明“先在无障碍者中验证、再小样本迁移”是 AAC 期刊接受的路线；本项目 D005 只到第一段，须在局限中写明|

**结论（截至 v2，v9 补 Zotero 全文核对）**：单通道 sEMG 开关接入 AAC（C1 已含有言语或语言障碍的卒中偏瘫参与者）、蓝牙传输、患者特定阈值、去抖、释放后锁定、静息后再触发、单开关扫描都**已有先例**（C1–C11）。截至检索 #25，在已检索范围内，**没有找到**同时满足以下条件的已发表工作：(a) 独立嵌入式 AAC 终端（无电脑/平板）；(b) 以“未确认发声、取消后发声、断连后旧答案、重复发声”为主要结局的沟通完整性评估；(c) 用故障注入的合成回放在 Python / Web / 嵌入式三处逐事件比对并定位首个差异；(d) 双语离线输出。这是“未检索到”，不是“没有人做过”的证明，见第 5 节。

## 2. 可用参考（方法与指标）

|ID|文献|等级|要点|用于|
|---|---|---|---|---|
|M1|Candrea, D. N. et al. (2024). A click-based electrocorticographic brain-computer interface enables long-term high-performance switch scan spelling. *Commun. Med.* 4, 207. doi:10.1038/s43856-024-00635-3|W|单名 ALS 参与者；尝试握拳产生“click”，100 ms 判一次，投票窗口触发；报告灵敏度、每分钟真/假阳性、中位检测延迟、正确字符/分钟；约 90 天无需重训|**指标模板**：灵敏度、假阳性/分钟、检测延迟、每分钟正确选择；“投票窗口”与本项目“最短激活时间”同构。注意是 ECoG，不是 EMG|
|M2|Koester, H. H. & Simpson, R. C. (2019). Effectiveness and usability of Scanning Wizard software: a tool for enhancing switch scanning. *Disabil. Rehabil. Assist. Technol.* 14(2).（2017 在线）|W|按用户按压时间设扫描时间（“0.65 规则”）；扫描时间 1.9→1.4 s；文本输入速度平均 +70.9%（p = .051），扫描错误率几乎不变|**扫描周期设定**：由 pilot 测得的激活时间推算扫描周期，而不是凭经验定 1800 ms|
|M3|Bonaker, N., Nel, E.-M., Vertanen, K. & Broderick, T. (2022). A performance evaluation of Nomon: a flexible interface for noisy single-switch users. *CHI '22*. doi:10.1145/3491102.3517738|W|13 名非开关用户 + 1 名 SMA 开关用户；用模拟慢反应的开关近似运动受限用户的点击时间分布；指标：速度、点击负荷、纠正率、错误率、NASA-TLX|**自测近似的先例与边界**：非目标用户 + 模拟输入可做工程比较，但不能代替目标用户；点击负荷（每次选择的激活次数）纳入指标|
|M4|Alves, N. & Chau, T. (2010). The design and testing of a novel mechanomyogram-driven switch controlled by small eyebrow movements. *J. NeuroEng. Rehabil.* 7, 22. doi:10.1186/1743-0003-7-22|W|10 名健康成人 + 1 名 SCI；提示刺激 100 次 × 4 轮，目标出现 25%；报告灵敏度 99.7%、特异度 99.9%；伪迹检测后禁用开关 500 ms；去抖 100–600 ms|**提示式试次设计**（目标比例、试次数）与“伪迹 → 拒绝而非触发”的处理|
|M5|Yuvaraj, R. et al. (2024). A systematic investigation of detectors for low signal-to-noise ratio EMG signals. *F1000Research*. doi:10.12688/f1000research.132382.4|W|13 种起始检测器在仿真低 SNR EMG 上比较；Modified Hodges（静息均值 + α·SD 阈值）最稳定；RMS 阈值表现差；需要时间滤波，增加约 200–300 ms 延迟|**阈值算法候选**：静息均值 + k·SD；验收准则（FPR、FNR ≤ 20%，延迟 ≤ 50 ms）可作参考格式|
|M6|Eddy, E., Campbell, E., Bateman, S. & Scheme, E. On-demand myoelectric control using wake gestures to eliminate false activations during activities of daily living. arXiv:2402.10050|W|20 名成人；“唤醒手势”切换睡眠/输入态；日常活动中 >99.9% 无意输入被忽略|**误触评估方法**：在非任务活动中测误触；本项目的“静息/干扰块”借鉴此思路|
|M7|Balasubramanian, S. et al. (2018). Is EMG a viable alternative to BCI for detecting movement intention in severe stroke? *IEEE Trans. Biomed. Eng.*|W（摘要页）|30 名重度慢性卒中，22 名（73%）在无法张手时仍有可检测的伸肌残余 EMG|**目标人群动机**：残余 EMG 存在于多数重度患者，但本研究不测患者|
|M8|Meyers, E. C. et al. (2024). Decoding hand and wrist movement intention from chronic stroke survivors with hemiparesis using a user-friendly, wearable EMG-based neural interface. *J. NeuroEng. Rehabil.* 21, 7. doi:10.1186/s12984-023-01301-w|W|7 名卒中幸存者 + 7 名对照；高密度袖套；重度组 Rest vs Move 86.7%|**动机与对比**：二元“动/静”在重度组仍可达较高准确率，支持选择单开关而非多手势|
|M9|López-Larraz, E. et al. (2025). Uncovering attempted movements of the paralyzed upper limb after stroke through EEG and EMG. *J. NeuroEng. Rehabil.* 22, 221.|**Z**（Zotero 全文，§7）|35 名慢性卒中；残余 EMG 可区分静息与尝试运动|同上|
|M10|Wobbrock, J. O. et al. (2011). Ability-based design. *ACM TACCESS* 3(3), 9.|v0.2.0 已列|能力导向设计|设计框架|
|M11|Dietz, A., Wallace, S. E. & Weissling, K. (2020). Revisiting the role of AAC in aphasia rehabilitation. *Am. J. Speech-Lang. Pathol.*|**Z**（Zotero 全文，§7）|AAC 在失语中的作用|人群背景|
|M12|Lobo, M. A., Moeyaert, M., Baraldi Cunha, A. & Babik, I. (2017). Single-case design, analysis, and quality assessment for intervention research. *J. Neurol. Phys. Ther.* 41(3), 187–197. doi:10.1097/NPT.0000000000000187|W|单被试设计：每阶段 ≥ 5 个数据点、反转设计 ≥ 4 阶段、≥ 3 次复制、阶段顺序 / 起点随机化；按 SCRIBE 2016 报告|**n = 1 自测的设计框架**：S3 改为 A-B-A-B × 3 会话|
|M13|Desjardins, A., Tomico, O., Lucero, A., Cecchinato, M. E. & Neustaedter, C. (2021). Introduction to the special issue on first-person methods in HCI. *ACM TOCHI* 28(6), 37. doi:10.1145/3492342；另见 Neustaedter & Sengers (2012)，Autobiographical design in HCI research: designing and learning through use-it-yourself, DIS '12, doi:10.1145/2317956.2318034（作者待核）|W / A|第一人称方法在 HCI 中的定位；严谨性来自记录、三角互证与透明写作|**为研究者自测提供 HCI 方法学定位**，同时要求写明立场与局限|

## 3. 备选参考

|ID|文献|等级|备注|
|---|---|---|---|
|B1|Vojtech, J. M., Cler, G. J. & Stepp, C. E. (2018). Prediction of optimal facial electromyographic sensor configurations for human-machine interface control. *IEEE TNSRE*. doi:10.1109/TNSRE.2018.2849202|W|18 名健康成人，面部 sEMG 光标控制，ITR 17.0 bits/min；顺序效应大于配置效应 → 本设计需平衡条件顺序|
|B2|Pinheiro, C. G. Jr. et al. (2011). Alternative communication systems for people with severe motor disabilities: a survey. *Biomed. Eng. Online* 10, 31. doi:10.1186/1475-925X-10-31|W（部分）|EMG/EOG/EEG 替代沟通综述，可用于 2.2 节概述|
|B3|Saponas, T. S. et al. (2008/2009). Demonstrating the feasibility of using forearm electromyography for muscle-computer interfaces (CHI 2008); Enabling always-available input with muscle-computer interfaces (UIST 2009).|**Z**（Zotero 全文，§7）|MCI 术语来源；只在定义 MCI 时引用|
|B4|Eddy, E., Campbell, E., Scheme, E. & Bateman, S. (2026). Open, accurate, and calibration-free muscle-computer interfaces. *CHI 2026*. doi:10.1145/3772318.3790689|**Z**（Zotero 全文，§7）|免校准 MCI；与本项目会话校准（H2）形成对照|
|B5|Kho, C. V. L. (2026). Pareto-optimal model selection for low-cost, single-lead EMG control in embedded systems. arXiv:2601.06516|W|AD8232 + ESP32 单导联，18 种模型；随机森林 74.25%、0.01 ms；作者本人 n = 1；非 AAC。**同为 ESP32 单通道 + n = 1 自测**，可作为“嵌入式单通道”与“自测”方法先例，也说明简单模型在 ESP32 上可行|
|B6|Koester & Simpson; Simpson & Koester (1999). Adaptive one-switch row-column scanning. *IEEE Trans. Rehabil. Eng.*|A|自适应扫描速率；本设计固定扫描率，作为未来工作|
|B7|Clarkson, K. et al. (2019, 稿件). 失语与认知障碍者的图示问卷可靠性|W|失语组 test-retest 多数题达中等以上一致性；只作“需要评估方式适配失语”的背景，**不能**用来说明 Yes/No 回答可靠性|
|B8|Russo, M. J., Prodan, V. et al. (2017). High-technology augmentative communication for adults with post-stroke aphasia: a systematic review. *Expert Rev. Med. Devices* 14(5), 355–370.|W（ASHA 证据图摘要）|30 项研究；未能确定改善功能沟通的最佳 AAC 干预模式；摘要未涉及运动/开关访问 → 需读全文确认“失语 AAC 研究很少讨论运动访问”这一缺口是否成立|
|B9|Kherella, E., Shaughnessy, J., Belleza, F. A. & Xie, J. (2026). Using artificial intelligence to balance agency and efficiency in AAC devices for speech-impaired users. *Proc. HFES Annual Meeting*. doi:10.1177/10711813261484496|W（摘要）|设计原型，无参与者；把 AI 建议的效率与用户能动性（审阅、编辑、拒绝）作为相互牵制的设计目标 → 支撑 H5 的“确认代价”框架与 D004 的 L4 局限讨论|
|B10|Nishida, D. et al. (2025). Noncontact gesture-based switch improves communication speed and social function in advanced Duchenne muscular dystrophy: a case report. *Healthcare* 13(22), 2989. doi:10.3390/healthcare13222989|W|深度相机非接触开关，单病例；文字输入 12 → 30 字符/分钟，SUS 82.5 → 90；作者指出单病例、无对照、日志丢失 → 支持“吞吐量 + 可用性 + 参与”组合评估，也提醒单病例报告要预先保护日志|

## 4. 检索过程记录（2026-12-14）

按时间顺序记录查询、发现与决定，供复现与论文 AI 使用声明。

|#|检索式 / 来源|主要命中|发现与决定|
|---|---|---|---|
|1|surface EMG switch AAC single switch scanning evaluation false activation|Andreasen 2005；Judge 2025；Nomon/噪声扫描|EMG 开关 + 扫描是成熟方向；Judge 2025 提供目标用户的误触与设置负担证据|
|2|EMG-controlled AAC device yes/no microcontroller ESP32|Lee 2019；Kho 2026|**Lee 2019 是最接近的 sEMG→蓝牙→AAC 可行性研究**，记为 C1|
|3|aphasia upper limb impairment AAC access switch scanning stroke|ASHA/AJSLP 综述类|未找到针对“失语 + 上肢受限 + EMG 访问”的实验|
|4|myoelectric switch locked-in ALS binary communication|Pinheiro 2011 综述；Garcia-Conde 2016|C6 题录，需全文|
|5|"EMG switch" speech generating device open-source low-cost|Garcia-Conde 2016；HRA 英国 EMG 开关评估登记；Control Bionics 专利|英国 HRA 有 EMG 开关评估登记（可能对应 Judge 2025）|
|6|MyoWare assistive communication AAC switch|Stepp Lab 开源开关；Iqbal 2024|**MyoWare + 蓝牙 + Grid 3 已有**（C5）|
|7|single-switch scanning confirmation undo cost Koester Simpson|Scanning Wizard 2017/2019|采用 0.65 规则设定扫描周期|
|8|Control Bionics NeuroNode EMG AAC ALS|Candrea 2024（ECoG click）|事件级指标模板（M1）|
|9|post-stroke aphasia EMG switch AAC hemiparesis|无新命中|**目标人群组合无直接先例**（仅检索范围内）|
|10|EMG switch unintended speech output integrity disconnect fault injection|Control Bionics US11284844B2 / WO2019099831A1|**发现 rest re-arm 与扫描已在专利中描述** → 修订新颖性主张（设计 v1 → v2）|
|11|M5Stack AAC communication device disability|无学术命中|未见 CoreS3 / M5Stack 作为 AAC 终端的已发表研究|
|12|EMG driven communication board microcontroller standalone|零散工程类文章|未见同时报告沟通完整性指标的研究|
|13|Midas touch unintended activation rest rearming|Eddy et al. wake gestures|采用“非任务时段误触”测量（M6）|
|14|Garcia-Conde James 2016（IEEE / Infona 摘要）|C6 摘要|**眉部 EMG → Yes/No，19 名健康志愿者，约 87%**：与“二值沟通 + 健康人测试”重合；新颖性仍成立于完整性评估与终端，但论文须正面对比|
|15|Lee 2019 necklace switch participants|Caligari 2022；Russo 2017|新增 C8（定制单开关扫描沟通器）与 B8（失语 AAC 系统综述）|
|16|Iqbal 2021 Research Square 预印本、2024 全文页|C5 细节|确认 C5 无参与者、无定量结果、无确认步骤|
|17|EMG switch muscle fatigue threshold drift session calibration|Control Bionics US 12,455,623|**单通道多级幅度 → 两个开关已有专利**（C9）→ G1 不采用幅度分级|
|18|US12455623 / Control Bionics claims|US 11,853,478（C10）|EMG + 扫描 + AAC 控制器架构已获专利；进一步确认新颖性只能落在评估方式与开放实现|
|19|AAC unintended message accidental selection autonomy confirmation|Kherella 2026（B9）等|未找到量化“确认步骤代价 vs 非意图发声”的 EMG-AAC 实验；H5 保留|
|20|trace replay differential testing reference implementation assistive device|仅通用软件专利|未见辅助技术领域用跨实现回放定位首差的研究；方法上属工程实践，论文中作为方法而非贡献核心|
|21|autobiographical design HCI first-person research|Neustaedter & Sengers 2012；Desjardins et al. 2021（M13）|自测有 HCI 方法学定位|
|22|single-case experimental design n-of-1 assistive technology|Lobo et al. 2017（M12）|S3 改为 A-B-A-B × 3 会话；按 SCRIBE 报告|
|23|表面肌电 开关 辅助沟通 失语 嵌入式（中文）|英文结果为主；一条 JSLHR 2020（doi:10.1044/2020_JSLHR-20-00171）无法打开|中文网页检索未命中相关中文研究；需在 CNKI / 万方复查（已列入 Codex 需求）；JSLHR 条目待识别|
|24|BCI yes/no communication confirmation verification trade-off|P300 拼写器相关、速度-准确率权衡框架（arXiv 2606.00106）|BCI 领域有显式控制速度-准确率权衡的方法，可在 Discussion 中类比 H5；未见 EMG-AAC 中的同类量化|
|25|single-channel EMG binary communication standalone speech output 2024–2026|主要为无声言语 EMG（多通道）与 MEG 是/否解码|与本项目不同问题（言语解码 vs 开关访问）；**未发现新的直接竞争工作**；另得 Nishida 2025（B10）|

## 5. 关于“确保没有人做过”

文献检索只能证明“在这些数据库与检索式中没有找到”，不能证明全世界没有人做过或发表过。论文中的写法应为：“To our knowledge, based on searches of … on 14 December 2026, no published study has …”，并在附录列出检索式与日期。为把风险降到最低，计划在提交前：

1. 由负责人在 Zotero、Google Scholar、IEEE Xplore、ACM DL、PubMed、Scopus 上用第 4 节检索式各复查一次，记录命中数。
2. 通读 C1、C5、C6 全文（最可能重叠）。
3. 把贡献写成**组合 + 评估方式**（见设计 v2 的新颖性声明），而不是单个技术点；单个技术点均已有先例。

## 6. Zotero 库对照（2026-12-14，负责人授权只读）

读法：从负责人本机 `Zotero` 目录复制数据库副本，只读条目、DOI、入库时间、分类与附件数；按需复制 4 篇 PDF 到云端会话临时目录核对（不入库、不提交）。选文时间线见 [选文思路演化](literature-selection-evolution.md)。“综述 ID”为空的条目本次新增分类。

|入库|条目|Zotero 分类（简写）|PDF|综述 ID / 新分类|本次核对与用途|
|---|---|---|---|---|---|
|11-06|Simmons-Mackie 2016 沟通伙伴训练系统综述 doi:10.1016/j.apmr.2016.03.023|AI-AAC；01|有|背景|伙伴角色；只在 Introduction 一句|
|11-06|Bailey 2026 Aphasia-GPT 先导 doi:10.1080/02687038.2024.2445663|AI-AAC；01；04；06|有|背景（局限 / 未来工作）|D004：LLM 扩展的文献依据|
|11-06|Al-Tamimi 2026 R-SPEAK doi:10.2196/93518|AI-AAC；01|有|背景（局限 / 未来工作）|同上|
|11-06|Dietz 2020（重复两条）doi:10.1044/2019_AJSLP-19-00041|01；04；05；06|有|M11|人群背景，v0.2.0 [1]|
|11-06|Anemaat 2024 失语者需求与优先事项 doi:10.1136/bmjopen-2023-081680|AI-AAC；01；06|有|可用参考（新增）|动机：失语者的需求优先级；Introduction|
|11-06|Guo 2025 便携卒中偏瘫康复系统 doi:10.1145/3706599.3721187|AI-AAC；01|有|备选|便携卒中设备的 HCI 先例，非 AAC|
|11-19|Judge 2025（重复两条）doi:10.1080/17483107.2025.2501746|02；05|有|C2 → **Z**|见 C2|
|11-19|Cler, Nieto-Castañón, Guenther, Fager & Stepp 2016 doi:10.3109/07434618.2016.1170205|02；03；04；05；06|有|**相近实验（新增 C11）**|**Z**：面部 sEMG 光标 + 音素界面；8 次训练的无运动障碍者 + 1 名 AAC 使用者（格林-巴利综合征）2 次。与本项目共享“健康者训练 + 单个 AAC 用户”的设计思路，但是连续光标、非开关扫描、非卒中|
|11-19|CTRL-labs 2024 通用神经运动接口 doi:10.1101/2024.02.23.581779（重复两条）|03；05|有|背景（对照）|高端多通道解码的上限；说明本项目为何不做|
|11-19|Li 2018 偏瘫步态 doi:10.3389/fphys.2018.01021|01|有|不引用|下肢，与本项目无关|
|11-20|Zhao 2026 DexEMG doi:10.48550/arXiv.2603.05861|EMG HCI|有|不引用 / 对照|同 CTRL-labs|
|11-21|López-Larraz 2025 doi:10.1186/s12984-025-01687-9|01；02；03；05|有|M9|v0.2.0 [3]；待 PDF 核对页码|
|11-21|Meilink 2008 EMG 触发神经肌肉电刺激 doi:10.1177/0269215507083368|01；05|有|备选|“考虑过 FES 后排除”的依据|
|11-21|Wilson 2016 EMG 触发 vs 循环 FES 的 RCT doi:10.1177/1545968316650278|01；05|有|备选|同上|
|11-21|Simão 2019 EMG 识别综述 doi:10.1109/ACCESS.2019.2906584|02；03；05；06|有|可用参考（新增）|sEMG 处理链与术语（整流、包络、阈值）|
|11-21|Eddy 2026 CHI 免校准 MCI doi:10.1145/3772318.3790689|03；06|有|B4|v0.2.0 [6]；待 PDF 核对|
|11-22|Saponas 2008 / 2009|02；03；05；06|有|B3|MCI 术语来源|
|11-22|Amma 2015 HD-sEMG MCI doi:10.1145/2702123.2702501|02；03；05；06|有|备选|多通道对照|
|11-22|Wei 2019 多流 CNN 手势识别 doi:10.1016/j.patrec.2017.12.005|02；03；05；06|有|备选（对照）|说明不采用深度学习|
|11-24|Lee 2019|02；03；04；06|有|C1 → **Z**|见 C1|
|11-24|Jochumsen 2020 doi:10.3390/s20236763|01；02；05|有|**可用参考（新增）**|**Z**：15 名卒中，3 通道前臂 sEMG，9 类（含静息）两天测试，自编码器约 79–80%，ICC 0.88，损伤程度与准确率无关联。支撑“卒中后前臂残余 EMG 可用且跨日稳定”；本项目只用最简单的静息 / 激活二分|
|11-26|Stepp Lab sEMG Handbook（4 份 PDF）|sEMG Handbook|有|C7|设备与电极放置操作依据|

**本节带来的设计修订（v9）**：

1. C1 从“EMG 开关 AAC 可行性”升级为“**已在有言语或语言障碍的卒中偏瘫者中试过**”。论文不能把“首次面向卒中失语者的 EMG 开关 AAC”作为贡献；贡献表述保持 v2 以来的“沟通完整性评估 + 开放嵌入式终端 + 分层首差定位”。
2. Judge 2025 的“阈值 + 持续时间 → 最短 50 ms 输出”与本设计的最短激活时间同构，作为设计依据引用。其“无法区分误触来自设备还是用户”支持本设计的干扰块和 A-B-A-B 结构：用结构化任务把两类来源分开。
3. 新增 C11 Cler 2016，作为“sEMG 控制 AAC 界面 + 健康者训练 + 单个 AAC 用户”的方法先例。

## 7. 核心文献全量核对（2026-12-14，第二轮）

负责人指明：Zotero 中 *EMG-based Accessible HCI* 下 01–06 子分类与 *sEMG Handbook*（以及 *AI-assisted AAC* 分类）中的全部条目才是完整核心文献。本轮把这些条目的 PDF 全部只读复制到云端会话临时目录，提取前 2–3 页（摘要、方法概要）逐篇核对；Lee 2019、Judge 2025、Cler 2016、Jochumsen 2020 已在 §6 读过方法与结果节。PDF 与文本不进仓库。

覆盖：25 个题录条目，去掉 3 组重复后 22 篇，加 Stepp Lab 手册 2 份（英文原版；中英对照版未读）。全部可读，无缺失附件。

|条目|核对到|原文要点（据 PDF）|本项目怎么用|
|---|---|---|---|
|Anemaat 2024 BMJ Open|摘要|经验共设计第一阶段：32 名失语者（轻 56%、中 31%、重 13%）与 30 名重要他人，23 个焦点组 + 13 次访谈；负面经历多与和医护的沟通有关；失语者优先“沟通可及的教育与信息”|Introduction 动机：沟通可及性是失语者自己排在前面的需求|
|Dietz 2020 AJSLP|摘要（Viewpoint）|观点文章：AAC 在失语康复中可同时作为参与工具与促进语言重组的手段|人群背景；注意是 Viewpoint，不是实证|
|Simmons-Mackie 2016 APMR|摘要|系统综述 25 篇，加上 2010 版共 56 项研究都报告伙伴训练有正面结果；建议对慢性失语进行伙伴训练|只在“沟通伙伴在场”的局限或未来工作中一句带过|
|Bailey 2026 Aphasiology|摘要|Aphasia-GPT：接收失语者口语输入，给出候选完整句；3 名中度失语者先导，定性；适合非流利型、音位错误少的人|D004：LLM 扩展的未来工作依据；本项目用户输入通道不是口语，说明二者互补|
|Al-Tamimi 2026 JMIR|摘要|R-SPEAK：Double Diamond 三阶段共设计；8 个 LLM 解读 AphasiaBank 语句，Mixtral 8x7B 最好；4 名失语者 + 1 名照护者评估原型并填 SUS；再评 12 个轻量 LLM|同上；其“共设计 + SUS”可作为未来有患者参与时的评估模板|
|Guo 2025 CHI EA|摘要|便携卒中偏瘫康复系统：动作捕捉 + EMG + 振动 / 电刺激反馈，比较患侧与健侧 EMG 量化康复进展，配手机 App|备选：便携 EMG + 卒中的 HCI 先例；目的为康复评估而非沟通|
|López-Larraz 2025 JNER|摘要|35 名重度上肢瘫痪的慢性卒中患者，区分静息与尝试运动；EEG 与残余 EMG 互补；**EMG 解码准确率与损伤程度相关**（EEG 不相关）|v0.2.0 [3]。须注意与 Jochumsen 2020“无关联”的结论并列表述：两者人群严重度与任务不同|
|Jochumsen 2020 Sensors|摘要 + 方法（§6）|见 §6|支撑“卒中前臂残余 EMG 可用且跨日稳定”|
|Meilink 2008 Clin Rehabil|摘要|系统综述 8 项 RCT、157 名患者，EMG 触发神经肌肉电刺激（伸腕伸指）对手功能的影响|“考虑过 FES 后排除”的依据（阶段 C）|
|Wilson 2016 Neurorehabil Neural Repair|摘要|122 名 6 个月内卒中者，循环 NMES / EMG 触发 NMES / 感觉刺激三组；三组都改善，组间无差异，改善可能来自自然恢复|同上；也提醒“改善”需有对照，本设计以 A-B-A-B 对照|
|Simão 2019 IEEE Access|摘要|EMG 模式识别综述：采集、滤波、特征提取、分类与应用；指出现有系统常被用户弃用|方法章引用 sEMG 处理链术语；“弃用”支持本项目关注可用性与误触|
|Eddy 2026 CHI|摘要|用 612 人 Myo 公开数据训练免校准模型，开源；1D 光标平均获取 1.1 s，5 类离散手势错误率 2%、响应 1.0 s|B4：对照“免校准”与本项目“每会话校准”（H2）；其 1.0 s 响应时间可作为 T_scan 设置的外部参照|
|Saponas 2008 CHI|摘要|10 个传感器绕前臂上部，区分手指按压位置与力度、五指敲击与抬起；提出 muCI|B3：MCI 术语来源|
|Saponas 2009 UIST|摘要|基于抓握分类学的手势集，实时分类，双手范式，手忙时也可输入|B3：同上|
|Amma 2015 CHI|摘要|192 电极高密度 EMG，5 人 25 次会话，27 种手势，朴素贝叶斯，会话内 90%；跨会话因电极移位从 59% 降，补偿后 75%|**电极移位导致跨会话下降**支撑本设计“每会话重新校准 + 记录电极位置照片编号”|
|Wei 2019 Pattern Recognit Lett|摘要|多流 CNN 识别 sEMG 手势|对照：说明不采用深度学习（EMG AGENTS 禁止）|
|CTRL-labs / Kaifosh et al.|首页|Zotero 记为 2024 bioRxiv 预印本，但**附件 PDF 是 Nature 2025 正式版**（Kaifosh, Reardon & CTRL-labs at Reality Labs, *Nature*, doi:10.1038/s41586-025-09255-w）；通用 sEMG 腕带，跨人泛化：连续导航 0.66 次/秒、离散手势 0.88 次/秒、手写 20.9 词/分钟|对照（高端上限）；**引用时用 Nature 2025 正式版**|
|Zhao 2026 DexEMG arXiv|摘要|sEMG + 动捕手套训练 EMG2Pose，连续预测手部姿态并遥操作灵巧手|对照，不引用或一句带过|
|Li 2018 Front Physiol|首页|偏瘫步态综述（下肢）|不引用。**该条目下另挂了一份 Lee 2019 的 PDF（附件 DGDFDCLJ）**，疑似挂错，建议负责人移回 Lee 2019 条目|
|Stepp Lab 校准手册 v1.0|全文|面向“无法按机械开关但保留残余肌肉控制”的患者；选肌群（前臂长平行纤维优先；痉挛性不自主运动者可能不适用）；皮肤清洁；红蓝电极沿肌纤维、黑色接骨性突起；**每次使用前重新校准**：从最高灵敏度 18 级起，最大收缩直到 6 灯全亮，**使用时达到前 3 灯即算一次点击**；故障表现：无 LED、痉挛式点击、节律性点击、持续全亮；电缆晃动与医院电噪声会引入噪声|C7：设计 §S3 校准步骤增加 MVC 参照（v10）；故障表现与本项目故障注入对应（节律性点击 ≈ 重复事件，持续全亮 ≈ 持续保持）|
|Stepp Lab 组装手册 v1.0|目录与部件|Arduino UNO + Backyard Brains Muscle SpikerShield，继电器经 3.5 mm 插孔接 AAC 设备；9 V 电池约 2 小时|C7：开源硬件先例；“继电器 → 3.5 mm 开关口”是传统 AAC 开关接口，本项目用串口 / BLE 事件替代，需说明原因（要传 REST、心跳与置信度）|

**第二轮结论**：

1. 全部核心文献中，与本项目“EMG 开关驱动 AAC”直接重叠的仍只有 Lee 2019、Judge 2025、Cler 2016 与 Stepp Lab 手册；没有一篇评估确认 / 取消、误发声或断连后的旧答案。新颖性边界（§1 结论）不变。
2. 两处要在论文中小心表述：López-Larraz（EMG 准确率与损伤相关）与 Jochumsen（无关联）结论不同；CTRL-labs 应引用 Nature 2025 正式版。
3. Zotero 整理建议（Claude 不改库，按 literature-management-agent 的规则须负责人批准）：合并 3 组重复；把 Li 2018 下的 Lee 2019 PDF 移回；补录 Wobbrock 2011、Garcia-Conde 2016、Iqbal 2024、Control Bionics 专利、Candrea 2024。

## 8. 与 RQ 迭代的对照（2026-12-14）

Zotero 两个分类的计数（AI-assisted AAC 有效 6 篇；EMG-based Accessible HCI 去重 22 篇 + 2 份手册，其中 6 篇与 AI-AAC 共用）、本地 RQ 迭代 R0–R4 与本综述文献的对应关系，以及对照中发现的 3 条遗漏（Ramos-Murguialday 2015、Upper Limb Motor Impairment After Stroke 2015、Wobbrock 2011），见 [literature-rq-iteration-map.md](literature-rq-iteration-map.md)。核对请求已写入 [Codex 指令](../rmms/codex-lit-check-and-emg-data-sync.md)。
