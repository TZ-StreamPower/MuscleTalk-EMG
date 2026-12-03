# An sEMG-based Muscle-Computer Interface for Embedded Binary AAC

Research design and experimental protocol | v0.2.0 | 2 December 2026 | Pre-pilot update

## 1. Research context and scope

The project addresses chronic post-stroke aphasia with upper-limb motor impairment. Following mentor consultation, an existing AAC application is replaced by a purpose-built CoreS3 communication terminal. The research remains an HCI technical feasibility study: whether voluntary muscle activity can become a reliable communication input without requiring a completed gesture or conventional manual control. It is not rehabilitation treatment or clinical validation.

Keywords: post-stroke aphasia; upper-limb motor impairment; surface electromyography (sEMG); muscle-computer interface (MCI); augmentative and alternative communication (AAC); human-computer interaction; disability design.

## 2. Scope principles and research question

Restrict the study to one sensor channel, two candidate gestures, one primary recognition method and a minimal embedded Yes/No interface. Use thresholding first; consider SVM only if pilot evidence justifies it. Exclude FES, BCI, deep learning, multi-channel EMG and full AAC software development. Ability-based design informs the rationale.

**Research question:** How reliably can a single-channel surface electromyography (sEMG)-based muscle-computer interface translate voluntary muscle activity into binary commands for augmentative and alternative communication?

Experimental question: Can attempted hand opening and closing be distinguished at one fixed electrode placement? If not, can one reliable voluntary activation support Yes/No selection through automatic scanning?

![Research context, technical route and evidence](figures/experimental-context.png)

*Figure 1. Research context, technical route and evidence.*

## 3. Hypotheses

| Hypothesis | Testable expectation |
| --- | --- |
| H1 | Voluntary activity produces envelope amplitudes distinguishable from rest. |
| H2 | Session-specific calibration improves activation balanced accuracy over a fixed threshold on the same test data. |
| H3 | A viable recognition pathway enables successful predefined binary AAC tasks; direct two-command mapping is conditional on separability. |

Null hypotheses: H1 no systematic amplitude difference; H2 calibration does not improve balanced accuracy; H3 task success does not reach the predefined engineering target. Single-switch scanning is a fallback design, not a separate hypothesis.

## 4. System and gesture design

![Dual-ESP32 system and alternative desktop development path](figures/dual-esp32-architecture.png)

*Figure 2. Proposed dual-ESP32 system and alternative desktop development path.*

Hand opening and closing involve different muscle groups; sEMG measures electrical activity, not intention. The pilot must establish separability at one fixed site. Rest or uncertainty must never mean No. Require release before rearming; distinguish a fresh answer from an old one.

| State | Candidate command | AAC behaviour |
| --- | --- | --- |
| Hand opening | True / 1 | YES (candidate; validate) |
| Hand closing | False / 0 | NO (candidate; validate) |
| Rest | Idle | No answer / no speech |
| Uncertain | Reject | No answer / no speech |
| Link lost / stale packet | Disabled | Invalidate old answer |

## 5. Experimental procedure and decision gate

| Stage | Procedure and expected output |
| --- | --- |
| Setup | Bench test BLE, packet sequence/timestamps and CSV logging; verify screen/audio using synthetic commands before body-connected work. |
| Pilot | About 10 trials each of rest, attempted opening and closing. Explore sites separately; select one placement; standardise posture. |
| Formal test | Select viable inputs; compare fixed and session-calibrated thresholds on held-out trials. |
| Optional classification | Use SVM only if the two gestures show separability; split training and testing by whole trials or sessions. |
| AAC integration | Test prompted Yes/No, no-output states, rearming, disconnection and recovery; compare actual output with intended answer. |

Decision gate: retain two-command recognition only if the pilot supports reliable separation. Otherwise use one reliable voluntary activation with automatic Yes/No scanning. The user does not need to touch, press or rotate a control.

Proposed formal sampling: three sessions × 20 trials per retained state per session. Separate pilot, calibration and test data; alternate or randomise trials and include breaks. Freeze trial counts, parameters and targets after the pilot, before formal testing. The researcher will be the primary self-test participant (n = 1).

## 6. Bill of materials and development tools

| EMG acquisition component | Model / quantity | Purpose |
| --- | --- | --- |
| MyoWare 2 Muscle Sensor | DEV-27924 × 1 | Acquisition, amplification, filtering |
| Wireless Shield | 23387 × 1 | ESP32 sampling and wireless transmission |
| Rechargeable battery | Integrated × 1 | Independent body-side power |
| Cable Shield | 18386 × 1 | External electrode connection |
| Surface electrode pads | 12969 × 30 | Detection and reference electrodes |
| Three-lead electrode cable | 12970 × 1 | Electrode connection |
| USB-C data cable | 1 | Charging/programming off-body |
| Medical tape; skin prep wipes | As needed | Cable fixation; skin preparation |

| Embedded AAC terminal | Model / quantity | Purpose |
| --- | --- | --- |
| M5Stack CoreS3 | K128 × 1 (selected) | ESP32-S3, BLE, screen, speaker, battery |
| USB-C data cable | 1 (reuse if available) | Receiver setup and development |

| System integration | Tools | Purpose |
| --- | --- | --- |
| Firmware and communication | Arduino IDE / PlatformIO; BLE; Bleak | ESP32 sampling and wireless reception |
| MCI | Python, NumPy, Pandas; CoreS3 C++ | Calibration, recognition, mapping |
| Analysis and visualisation | Jupyter, Matplotlib | Analysis and figures |
| Optional classifier | scikit-learn | SVM, if pilot justifies |
| AAC | M5Unified / M5GFX | Screen, state machine, optional speech |

The CoreS3 is selected for procurement; no additional manual controls or Arduino UNO R4 are required. Prioritise ENV data; verify raw-signal access separately. Confirm BLE GATT UUIDs, packet format, cadence, loss and reconnection on actual hardware. Use Python and CoreS3 as alternative BLE receivers unless concurrent connections are verified.

## 7. Data collection and evaluation

Record date, session/trial ID, prompted activity, posture, electrode site, gain, timestamps, signal type/value, threshold, prediction and anomalies. For AAC tasks record intended selection, actual display/audio event, unintended output, packet sequence/loss and timing. Store pilot, calibration and formal records separately.

Reuse RMMS data inspection, windowing, descriptive statistics and confusion matrices. If raw EMG is acquired, consider rectification, MAV and RMS; do not re-rectify ENV. Compare fixed and calibrated thresholds on identical held-out trials. Evaluate activation and two-gesture recognition separately.

| Metric | Interpretation |
| --- | --- |
| Balanced accuracy; recall | Recognition performance across states |
| False and missed activation rates | Unintended and absent inputs |
| Task success; completion time | AAC interaction feasibility |
| Response latency | Detected event to display feedback; report task completion time separately |
| Link robustness | Dropped/stale packets, reconnect and no-output behaviour |

Proposed targets: ≥90% activation balanced accuracy and ≥90% AAC task success, not clinical standards. Freeze before formal testing. For one healthy self-test participant, report descriptive session-level results, not population inference or patient effectiveness.

## 8. Iteration and tracking

![Prototype iterations; V3 target and V2 fallback](figures/experimental-roadmap.png)

*Figure 3. Prototype iterations; V3 is the target, V2 the functional fallback.*

Record version, rationale, test conditions, findings, limitations and next decision. Port validated lightweight recognition logic to CoreS3; verify replay equivalence and latency against Python. Retain negative findings; publish only approved code, protocols, aggregate results and synthetic examples.

## 9. Safety and research boundaries

Confirm ethics and lab safety requirements before human testing. While electrodes are worn, use independent battery power and wireless transmission; remove the Wireless Shield from the sensor before wired charging or programming. Keep raw recordings, identifiers and credentials in approved storage. Healthy self-testing establishes engineering feasibility only, not stroke simulation, clinical efficacy or actual intent decoding.

**Limitation — researcher self-testing and simulated access constraints.** Due to the limited project timeframe, I will act as the primary experimental participant. I will use low-effort or deliberately incomplete voluntary movements to approximate selected motor-access constraints relevant to post-stroke aphasia with upper-limb impairment. This is a functional simulation, not a clinical simulation of stroke or aphasia. Healthy muscle activity cannot reproduce paresis, spasticity, fatigue or atypical recruitment. Findings therefore demonstrate only technical feasibility under the tested conditions; clinical applicability, usability and generalisability require future evaluation with the intended users.

Technical references: [CoreS3](https://docs.m5stack.com/en/core/CoreS3); [MyoWare Wireless Shield](https://learn.sparkfun.com/tutorials/getting-started-with-the-myoware-20-muscle-sensor-ecosystem/myoware-20-wireless-shield); [MyoWare BLE examples](https://learn.sparkfun.com/tutorials/getting-started-with-the-myoware-20-muscle-sensor-ecosystem/all). Companion: Project Update Report #2 and Research Question Development v0.2.0.
