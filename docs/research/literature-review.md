# Research literature review · MuscleTalk（活文档）

[最终实验设计草案](v0.3.0-draft/final-integrated-experiment.md) · [迭代记录](../rmms/log/EXP-FINAL-2026-12-14.md) · [v0.2.0 文献表](v0.2.0/research-question-development.md#6-core-references-and-zotero-entry-points)

本文件记录为最终 EMG × AAC 联动实验做的文献检索：每条文献怎么找到的、读到什么程度、能支持什么、不能支持什么，以及它如何改变实验设计。它服务于 RQ1 + RQ2（D003）。

## 0. 读法与核验等级

|等级|含义|
|---|---|
|**W**|Claude 通过网页读取了出版方页面、开放全文或预印本的相关部分（2026-12-14）。未在 Zotero 中核对 PDF，页码未核|
|**A**|只读到题录或摘要|
|**Z**|已在负责人的 Zotero 中对照全文核对（目前**无**；需要负责人或 Codex 补，见 [Codex 需求](../rmms/codex-literature-request.md)）|

论文最终引用前，每条都要升级到 Z，并补 DOI、页码与“原文支持范围”。下表中的数字是从网页读取的，引用前必须对照原文。

分类：**相近实验**（与本项目最接近、决定新颖性边界）；**可用参考**（可直接支撑论证或方法）；**备选参考**（视篇幅取舍）；**背景**。

## 1. 相近实验（新颖性边界）

|ID|文献|等级|做了什么|与本项目的重叠|本项目的区别|对设计的影响|
|---|---|---|---|---|---|---|
|C1|Lee, D. et al. (2019). Biological surface electromyographic switch and necklace-type button switch control as an AAC input device: a feasibility study. *Australas. Phys. Eng. Sci. Med.* 42, 839–851. doi:10.1007/s13246-019-00766-1|W（摘要页）|sEMG 经放大、整流、平滑，微处理器判 ON/OFF，经蓝牙以键盘信号发给智能设备上的 AAC；与项链按钮开关对比，三次测试，结论为“可行性高”；主要问题是 AAC 设置复杂|**最接近**：sEMG 开关 + 蓝牙 + AAC 可行性|它把开关接到通用智能设备 AAC；没有公开的事件级误发声、取消、断连指标；本项目是独立嵌入式终端 + 显式确认 + 故障状态语义|评估必须超出“可行”二字，报告事件级与沟通级指标；记录设置负担|
|C2|Judge, S. (2025). Exploring electromyography for assistive technology: feasibility, usability and performance of a dry sensor EMG switch. *Disabil. Rehabil. Assist. Technol.* 20(7), 2315–2326. doi:10.1080/17483107.2025.2501746|W（开放全文）|16 人招募（MND、CP、DMD、脑干卒中等），emego 干电极开关，Scanning Wizard 反应时测试；EMG 对 5/8 人更快（最快均值 483 ms）；误触在所有情况下不优于传统开关；设置复杂、需反复调阈值|EMG 开关用于扫描式访问，报告反应时与误触|它用通用扫描软件做开关测试，不评估完整沟通任务；不涉及确认/取消与断连|采用其指标（反应时、误触、每次按压次数）；把“阈值漂移/重复校准”作为显式测量项；反应时规划区间 500–1500 ms 用于设定扫描周期|
|C3|Control Bionics (Schorey, Ford, Wong). WO2019099831A1 / US11284844B2. *EMG assistive communications device with context-sensitive user interface.* 优先权 2017-11-16|W（专利页）|NeuroNode：可穿戴 EMG，蓝牙/Wi-Fi；静息阈值与开关阈值随趋势调整；信号须先低于静息水平再升至开关阈值才触发；“ignore repeat”；自动/单开关扫描；情境感知沟通面板|**静息后再触发（rest re-arm）已有专利先例**；无线 EMG + AAC 扫描已商业化|本项目不能把 rest re-arm 或 EMG→AAC 扫描当作新贡献|**v1 → v2 的关键修订**：新颖性改为“沟通完整性评估 + 开放低成本嵌入式终端 + 分层首差定位”，见迭代记录|
|C4|Andreasen, D. (2005). EMG single switch activation algorithms and methods. RESNA 28th Annual Conference.|W|陷波、整流、积分、阈值；Minimum On Time、Tailbite（释放后锁定）、报警延时；3 名 ALS 用户 4–8 个月 beta 使用，其中 2 人用于语音生成设备；无定量指标|去抖与释放后锁定是 EMG 开关的经典做法|无定量评估|不应期与最短激活时间沿用该先例，引用为设计依据而非创新|
|C5|Iqbal, A. et al. (2024). MyoWare-based muscle switch for control, therapy, and communication in individuals with physical disabilities. *The Sciencetech* 5(1), 15–28.|A（摘要页）|MyoWare + Arduino + 蓝牙，接 Grid 3 做沟通、环境控制、游戏化治疗；页面未见参与者与指标|同为 MyoWare 低成本开关 + AAC|依赖电脑上的 Grid 3；无可见评估数据|说明“MyoWare + 蓝牙 + AAC”本身不新；需读全文确认是否有评估|
|C6|Garcia-Conde, B. & James, C. J. (2016). On the development of a low-cost EMG switch for communication using minimal muscle contractions. *EMBC 2016*, 1668–1671.|A（题录）|低成本 EMG 开关，最小肌肉收缩用于沟通|“最小收缩 + 低成本 + 沟通”与本项目动机重合|摘要未取到|**必须读全文**（Zotero/IEEE），确认其评估方式；放入 Codex 需求|
|C7|Stepp Lab, Boston University & Madonna Rehabilitation Hospital (2017). sEMG-based switch design（开源项目页）|W|Arduino UNO + sEMG，患者特定阈值，输出等效机械开关的二值信号，开源 BOM 与校准说明|开源 sEMG AAC 开关|无评估数据；无终端|作为开源先例引用|

**结论（截至 v2）**：单通道 sEMG 开关接入 AAC、蓝牙传输、患者特定阈值、去抖、释放后锁定、静息后再触发、单开关扫描都**已有先例**（C1–C7）。在已检索范围内，**没有找到**同时满足以下条件的已发表工作：(a) 独立嵌入式 AAC 终端（无电脑/平板）；(b) 以“未确认发声、取消后发声、断连后旧答案、重复发声”为主要结局的沟通完整性评估；(c) 用故障注入的合成回放在 Python / Web / 嵌入式三处逐事件比对并定位首个差异；(d) 双语离线输出。这是“未检索到”，不是“没有人做过”的证明，见第 5 节。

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
|M9|López-Larraz, E. et al. (2025). Uncovering attempted movements of the paralyzed upper limb after stroke through EEG and EMG. *J. NeuroEng. Rehabil.* 22, 221.|v0.2.0 已列，待核|35 名慢性卒中；残余 EMG 可区分静息与尝试运动|同上|
|M10|Wobbrock, J. O. et al. (2011). Ability-based design. *ACM TACCESS* 3(3), 9.|v0.2.0 已列|能力导向设计|设计框架|
|M11|Dietz, A., Wallace, S. E. & Weissling, K. (2020). Revisiting the role of AAC in aphasia rehabilitation. *Am. J. Speech-Lang. Pathol.*|v0.2.0 已列|AAC 在失语中的作用|人群背景|

## 3. 备选参考

|ID|文献|等级|备注|
|---|---|---|---|
|B1|Vojtech, J. M., Cler, G. J. & Stepp, C. E. (2018). Prediction of optimal facial electromyographic sensor configurations for human-machine interface control. *IEEE TNSRE*. doi:10.1109/TNSRE.2018.2849202|W|18 名健康成人，面部 sEMG 光标控制，ITR 17.0 bits/min；顺序效应大于配置效应 → 本设计需平衡条件顺序|
|B2|Pinheiro, C. G. Jr. et al. (2011). Alternative communication systems for people with severe motor disabilities: a survey. *Biomed. Eng. Online* 10, 31. doi:10.1186/1475-925X-10-31|W（部分）|EMG/EOG/EEG 替代沟通综述，可用于 2.2 节概述|
|B3|Saponas, T. S. et al. (2008/2009). Demonstrating the feasibility of using forearm electromyography for muscle-computer interfaces (CHI 2008); Enabling always-available input with muscle-computer interfaces (UIST 2009).|A|MCI 术语来源；只在定义 MCI 时引用|
|B4|Eddy, E., Campbell, E., Scheme, E. & Bateman, S. (2026). Open, accurate, and calibration-free muscle-computer interfaces. *CHI 2026*. doi:10.1145/3772318.3790689|v0.2.0 已列，待核|免校准 MCI；与本项目会话校准（H2）形成对照|
|B5|Kho, C. V. L. (2026). Pareto-optimal model selection for low-cost, single-lead EMG control in embedded systems. arXiv:2601.06516|W|AD8232 + ESP32 单导联，18 种模型；随机森林 74.25%、0.01 ms；作者本人 n = 1；非 AAC。**同为 ESP32 单通道 + n = 1 自测**，可作为“嵌入式单通道”与“自测”方法先例，也说明简单模型在 ESP32 上可行|
|B6|Koester & Simpson; Simpson & Koester (1999). Adaptive one-switch row-column scanning. *IEEE Trans. Rehabil. Eng.*|A|自适应扫描速率；本设计固定扫描率，作为未来工作|
|B7|Clarkson, K. et al. (2019, 稿件). 失语与认知障碍者的图示问卷可靠性|W|失语组 test-retest 多数题达中等以上一致性；只作“需要评估方式适配失语”的背景，**不能**用来说明 Yes/No 回答可靠性|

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

## 5. 关于“确保没有人做过”

文献检索只能证明“在这些数据库与检索式中没有找到”，不能证明全世界没有人做过或发表过。论文中的写法应为：“To our knowledge, based on searches of … on 14 December 2026, no published study has …”，并在附录列出检索式与日期。为把风险降到最低，计划在提交前：

1. 由负责人在 Zotero、Google Scholar、IEEE Xplore、ACM DL、PubMed、Scopus 上用第 4 节检索式各复查一次，记录命中数。
2. 通读 C1、C5、C6 全文（最可能重叠）。
3. 把贡献写成**组合 + 评估方式**（见设计 v2 的新颖性声明），而不是单个技术点；单个技术点均已有先例。
