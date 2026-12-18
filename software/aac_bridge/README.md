# aac_bridge · EMG-003 PC → CoreS3 串口桥（V2 路径）

把握拳 / 放松变成合同 v0.3 的线上事件，经 USB 串口送进 CoreS3（固件 `pollSerialSim`，115200）。

```
Wireless Shield ──BLE──▶ PC: 窗口中位包络 → 阈值 → T_on / T_rest 去抖 → 置信度 → seq
                 ──USB 串口 `SEQ,SIGNAL,CONFIDENCE`──▶ CoreS3 binary-autoscan
```

## 四个模式

|模式|作用|输出（都在 git 忽略的 `data/raw/bridge/`）|
|---|---|---|
|`calibrate`|放松 30 s + 握拳 5 次 → μ_rest、μ_act、θ|`calibration-<时间>.json`|
|`live`|实时 EMG → SWITCH / REST → CoreS3，同时记录 CoreS3 回显|`<时间>-live.jsonl`：`frame`（每 50 ms 的 x、状态）、`tx`、`rx`|
|`replay`|把 EMG-002 的 SYNTHETIC-MT-001…004 按原时序发到真机|`<时间>-replay-<case>-SYNTHETIC.jsonl`|
|`record`|可选左右检查：REST、CLENCH、LEFT、RIGHT 各 10 次随机提示|`-trials.csv`、`-separability.json`（留一法，单通道只有幅值一个特征）|

所有模式加 `--dry-run` 就不需要设备：串口换成内存回环，BLE 换成 SYNTHETIC 包络，文件名带 SYNTHETIC。

## 在负责人电脑上（Windows，PowerShell，仓库根目录）

```powershell
# 预实验环境 E:\PhysioKit\phys 已有 bleak 3.1.0 和 pyserial，可直接用它的 python.exe
pip install pyserial bleak          # 只在新环境里需要
# 默认按设备名 MyoWareSensor1 扫描连接；地址有变化或有多台同名设备时再设：
# $env:MT_EMG_ADDRESS = "<Shield 的 BLE 地址>"   # 只放环境变量，不写进文件
python -m software.aac_bridge.serial_bridge calibrate
python -m software.aac_bridge.serial_bridge live --port COM5 --cal data/raw/bridge/calibration-<时间>.json
python -m software.aac_bridge.serial_bridge replay --port COM5 --case SYNTHETIC-MT-001
python -m software.aac_bridge.serial_bridge record --labels REST,CLENCH,LEFT,RIGHT --reps 10
```

`live` 按 Ctrl+C 结束，结束时打印：发送行数、CoreS3 回显行数、`[SPEAK]` 次数、各拒绝原因计数。

**注意**：串口被 bridge 占用时，PlatformIO 串口监视器和 Arduino IDE 不能同时打开同一个 COM 口；CoreS3 的串口输出已经由 bridge 记进日志。

## 与终测步骤的对应（计划 13 §2.1）

|步骤|命令|看日志里的什么|
|---|---|---|
|T0 校准|`calibrate`|θ 在 μ_rest 与 μ_act 之间；无效握拳次数|
|T1 去抖|`live`，握拳保持 3 s 再放松|一次握拳只有 1 行 `SWITCH`，放松后 1 行 `REST`|
|T2 选择 / T3 取消 / T4 保护|`live`|`rx` 中的 `[SPEAK]` 次数、`[ARBITER] REJECTED reason=…`|
|断连|不在串口上做（合同 §6）|`replay` 时 LINK 标记记为 `skip`|

## 边界

- θ 的 `frac=0.5`、`T_on=150 ms`、`T_rest=300 ms`、窗口 200 ms 都是占位值，pilot 后由负责人冻结。
- BLE 断开时 bridge 什么都不发（窗口无样本 → REJECT），也不重置 seq：串口没有重连事件，seq 从 1 重来会被 AAC 当成 `STALE_SEQ`。
- 测试只用 SYNTHETIC 数据；本模块不读 `E:\PhysioKit`，不把设备地址写进任何文件。
- 编译、测试通过不等于实机跑通；实机结果以负责人电脑上的日志为准。
