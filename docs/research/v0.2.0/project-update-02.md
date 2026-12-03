# Project Update Report #2

An sEMG-based MCI for Embedded Binary AAC

Research Methods and Making Skills | v0.2.0 | 2 December 2026 | Pre-pilot update

## 1. Project development and design decision

Following mentor consultation, the project will replace the previously proposed connection to an existing AAC application (Grid 3 / Cboard) with a small, purpose-built communication terminal on M5Stack CoreS3. The research remains focused on adults with chronic post-stroke aphasia and co-occurring upper-limb motor impairment. Its manifesto is unchanged: translate available voluntary muscle activity into user-controlled communication without requiring conventional manual operation or a fully executed movement.

The updated output is a minimal aided AAC device, not a full language-generation platform. This brings acquisition, MCI translation and meaningful communication into one demonstrable physical-computing system, while keeping the experiment focused on recognition reliability.

| Baseline v0.1.0 | Updated v0.2.0 |
| --- | --- |
| AI-assisted AAC concept → alternative input mechanism | Retain the alternative-access rationale and ability-based design. |
| MyoWare / ESP32 → Python → existing AAC | MyoWare / ESP32 → MCI → CoreS3 binary AAC; Python retained for research. |
| External AAC software; optional manual controls | Own minimal embedded AAC; remove UNO R4 and external buttons / encoder from required hardware. |
| Two candidate gestures; one-switch fallback | Unchanged. Pilot determines whether opening and closing are separable. |

## 2. Updated research question and scope

Research question. How reliably can a single-channel surface electromyography (sEMG)-based muscle-computer interface translate voluntary muscle activity into binary commands for augmentative and alternative communication?

Experimental question. Can attempted hand opening and closing be distinguished at one fixed electrode placement? If not, can one reliable voluntary activation support Yes/No selection through automatic scanning?

One channel, thresholding first, SVM only if supported by pilot evidence. Exclude FES, BCI, deep learning, multi-channel EMG, clinical rehabilitation and full AAC software development. The change concerns the output and implementation, not the intended user group or the underlying research aim.

## 3. Retained hypotheses

| Hypothesis | Testable expectation |
| --- | --- |
| H1 — Detectability | Voluntary activity produces envelope amplitudes distinguishable from rest. |
| H2 — Calibration | Session-specific calibration improves activation balanced accuracy over a fixed threshold on the same held-out data. |
| H3 — Communication | A viable recognition pathway enables successful predefined binary AAC tasks; direct two-command mapping is conditional on separability. |

## 4. Updated system architecture and toolkit

The selected architecture uses two independently powered devices: the existing MyoWare muscle sensor with its ESP32 Wireless Shield as the acquisition node, and M5Stack CoreS3 (K128) as the communication terminal. BLE is the proposed wireless transport. The final target is a direct sensor-to-terminal link with lightweight MCI processing on CoreS3; the desktop Python implementation remains the reference for development and analysis.

![Proposed dual-ESP32 architecture](figures/update-architecture.png)

*Figure 1. Proposed architecture. Dashed paths indicate development and analysis, not simultaneous BLE connections.*

| Component / tool | Role and status |
| --- | --- |
| MyoWare 2 (DEV-27924); Wireless Shield (23387) | Existing acquisition hardware: ENV signal, ESP32 sampling, battery-powered BLE peripheral. |
| Cable Shield (18386); pads (12969); lead (12970) | Existing electrode interface; retain tape, skin-preparation materials and off-body USB-C cable. |
| M5Stack CoreS3 (K128) | Selected for procurement; ESP32-S3, display, speaker and 500 mAh battery [3]. BLE reception, recognition and communication output. |
| Python / Bleak / NumPy / Pandas | BLE capture, CSV logging, calibration, replay and evaluation; Matplotlib / Jupyter for figures; optional scikit-learn. |
| Arduino IDE or PlatformIO; M5Unified / M5GFX | ESP32 firmware and screen/audio development. Arduino UNO R4, encoder and dual button are not required. |

## 5. Embedded binary communication design

Example task: a communication partner asks “Would you like some water?” The user produces a detectable voluntary activation to select a preset answer. The terminal displays a large word and symbol; prerecorded speech may reinforce the output. The partner or developer may access a separate setup screen; the communication task must not require touch, button pressing or a rotary control.

| Input / system state | Output and behaviour |
| --- | --- |
| Opening / closing (candidate) | YES / NO only after validated classification; emit a single event per accepted activation. |
| Rest / ambiguous input | IDLE / REJECT; no answer, no speech. Require release before rearming. |
| Link lost / stale packet | DISCONNECTED; disable output, invalidate old answers; explicit new task or automatic reset. |

Fallback: automatic Yes/No scanning with one reliable activation to select the highlighted choice. A displayed answer must be distinguished from the next ready state; silence never means No.

## 6. Experimental procedure and evaluation

| Stage | Procedure and decision |
| --- | --- |
| Setup / bench | Confirm firmware, BLE service, packet sequence/timestamps and logging; test interface with synthetic commands before body-connected work. |
| Pilot | About 10 trials each of rest, attempted opening and closing. Explore electrode sites separately; choose one placement and document posture and signal quality. |
| Decision gate | Retain two gestures only if pilot supports separation at that placement. Otherwise use one activation plus scanning. Threshold first; SVM only if justified. |
| Formal test | Proposed three sessions × 20 trials per retained state per session. Randomise or alternate trials, include breaks, separate pilot/calibration/test data. Compare fixed vs calibrated thresholds on identical held-out trials. |
| AAC integration | Test prompted Yes/No tasks, correct display and optional audio, no-output states, rearming, disconnection and recovery. Log actual output against intended selection. |

Record session/trial ID, electrode site, posture, gain, signal type, timestamp, value, threshold, predicted state, intended answer, actual output and anomalies. Use the default envelope without re-rectifying; apply windowing as appropriate. If raw EMG is acquired separately, consider MAV/RMS. Split by whole trials or sessions, not overlapping windows.

| Evaluation | Evidence |
| --- | --- |
| Signal recognition | Balanced accuracy, recall, confusion matrix, false / missed activations; report activation and gesture tasks separately. |
| Communication | Correct task completion, unintended messages, completion time and event-to-display latency; document packet loss and stale-output handling. |
| Engineering targets | Proposed ≥90% activation balanced accuracy and ≥90% task success; freeze after pilot before formal tests. Not clinical standards. For a single healthy self-test, report descriptive session-level results, not population inference. |

## 7. Prototype iterations and next steps

| Version | Deliverable / acceptance gate |
| --- | --- |
| V1 — Desktop | Wireless envelope capture and reproducible Python logging; establish signal detectability and calibration. |
| V2 — Functional | CoreS3 interface using synthetic then live Python-generated commands via USB serial to the separate receiver; verify state transitions and communication task. |
| V3 — Embedded | Port validated recognition logic; direct BLE from Wireless Shield to CoreS3; compare event outputs against Python replay; log receiver-side data to PC if needed. If porting fails, retain V2 as functional demonstrator and report the dependency. |

Expected final evidence: working prototype, architecture and firmware, experimental logs, plots and descriptive results, recorded iteration decisions, and an ACM-style report. Hardware selection is confirmed as a design decision; no BLE integration, recognition performance or task results are yet demonstrated.

## 8. Evidence, risks and research boundaries

The literature rationale is retained from Research Question Development v0.1.0. Dietz et al. (2020) support the role of AAC in aphasia; Wobbrock et al. (2011) inform ability-based design; López-Larraz et al. (2025) support the plausibility of residual EMG during attempted movement, not single-channel gesture separability. The STEPP Lab sEMG switch and Judge (2025) provide relevant precedents and motivate false-activation and setup evaluation. The embedded interface is a design adaptation, not a claim of a novel EMG switch.

| Open issue | Mitigation / next check |
| --- | --- |
| Signal separability | Validate at one fixed site. If not separable, retain single-switch scanning rather than expanding hardware. |
| BLE interoperability | Confirm GATT UUIDs, payload format, sampling cadence, loss handling and reconnection using actual hardware. Do not assume two central connections are supported. |
| Embedded implementation | Verify replay equivalence and latency after porting. Keep Python-assisted V2 available as fallback. |
| Communication accessibility | Check legibility, answer persistence and audio clarity with bench/self-testing; target-user usability remains unvalidated. |

Safety and ethics: confirm course ethics and lab safety requirements before human testing. Keep the body-side sensor independently battery powered and wireless while worn. Follow SparkFun guidance to remove the Wireless Shield from the sensor for charging or programming [4]. Do not attach a wired power or data path to the worn assembly. Healthy self-testing supports engineering feasibility only; it does not simulate stroke impairment or establish clinical effectiveness. Do not infer actual communicative intent from electrical activity alone.

Data governance: retain raw physiological recordings, participant identifiers and credentials in approved storage. Publish only permitted code, protocols, synthetic examples and approved aggregate results. Record negative findings and preserve previous versions in the research repository.

## 9. Source documents and technical references

[1] Experimental Design EN v0.1.0 (1 December 2026), pp. 1–4. Baseline scope, hypotheses, procedure, sampling and evaluation.

[2] Research Question Development v0.1.0 (1 December 2026), pp. 1–3. Manifesto, evidence chain, milestones and core bibliography.

[3] M5Stack. CoreS3 (K128) hardware and development documentation. [Source](https://docs.m5stack.com/en/core/CoreS3)

[4] SparkFun. MyoWare 2.0 Wireless Shield: hardware, ENV output and safety guidance. [Source](https://learn.sparkfun.com/tutorials/getting-started-with-the-myoware-20-muscle-sensor-ecosystem/myoware-20-wireless-shield)

[5] SparkFun. MyoWare ecosystem guide: BLE transmission examples. [Source](https://learn.sparkfun.com/tutorials/getting-started-with-the-myoware-20-muscle-sensor-ecosystem/all)

[6] M5Stack. CoreS3 speaker development example (M5Unified). [Source](https://docs.m5stack.com/en/arduino/m5cores3/speaker)

Version note: v0.2.0 supersedes only the conflicting output architecture and associated integration plan in the two v0.1.0 documents. The revised wording of the RQ and conditional H3 are proposed operational formulations of the mentor-agreed change; final protocol parameters are to be frozen after pilot testing.
