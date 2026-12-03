# Research Scope

## Current authority and status

The current research design is [docs/research/v0.2.0/README.md](docs/research/v0.2.0/README.md). Its documents and diagrams are a pre-pilot reference: they describe the proposed design and protocol, not validated hardware, experimental findings, or a completed ethics review. Preserve prior versions as historical records. Where older repository text conflicts with v0.2.0, use this scope and the v0.2.0 reference for current work; do not silently broaden or reinterpret the research.

## Context and research question

The intended context is adults with chronic post-stroke aphasia and co-occurring upper-limb motor impairment. This is a technical feasibility study of access to a minimal binary AAC output, not rehabilitation treatment, clinical validation, or language generation.

**Research question:** How reliably can a single-channel surface electromyography (sEMG)-based muscle-computer interface translate voluntary muscle activity into binary commands for augmentative and alternative communication?

**Experimental question:** Can attempted hand opening and closing be distinguished at one fixed electrode placement? If not, can one reliable voluntary activation support Yes/No selection through automatic scanning?

## Hypotheses

| Hypothesis | Testable expectation | Null hypothesis |
|---|---|---|
| H1 — Detectability | Voluntary activity produces envelope amplitudes distinguishable from rest. | No systematic amplitude difference. |
| H2 — Calibration | Session-specific calibration improves activation balanced accuracy over a fixed threshold on the same held-out data. | Calibration does not improve balanced accuracy. |
| H3 — Communication | A viable recognition pathway enables successful predefined binary AAC tasks; direct two-command mapping is conditional on separability. | Task success does not reach the predefined engineering target. |

Single-switch automatic scanning is a fallback design, not a separate hypothesis.

## In scope

- One MyoWare 2.0 channel and the Wireless Shield as the body-side ESP32 acquisition node; ENV is the planned default signal.
- A proposed dual-ESP32 architecture: the body-side unit is independently battery-powered while worn; the independently powered M5Stack CoreS3 (ESP32-S3) is the binary AAC terminal. BLE is proposed and must be verified on actual hardware.
- Attempted hand opening and closing as candidate gestures at one fixed electrode placement; their separability and command mapping are not assumed.
- A minimal embedded Yes/No AAC interface on CoreS3. No conventional manual input is required during the communication task. Python remains the development, logging, calibration, replay and analysis reference.
- Thresholding first. SVM is optional only if pilot evidence supports two-gesture separability; record the justification in `iterations/decision_log.csv`.
- Distinct TRUE, FALSE, IDLE, REJECT and DISCONNECTED behaviours. Rest, uncertainty, stale data and link loss must not produce an answer; accepted activations require release before rearming.
- If two gestures are not sufficiently separable, one reliable voluntary activation with automatic Yes/No scanning.
- Proposed pilot and formal procedure, engineering evaluation, safety checks and limitations as stated in the v0.2.0 experimental design.
- ACM-style HCI reporting with descriptive session-level evidence.

## Protocol and evidence guardrails

- The proposed pilot is about 10 trials each for rest, attempted opening and attempted closing. Explore electrode sites separately, then select and document one placement.
- Proposed formal sampling is three sessions × 20 trials per retained state per session. Keep pilot, calibration and formal test records separate; compare fixed and session-calibrated thresholds on identical held-out trials, with splits by whole trials or sessions.
- Freeze trial counts, parameters and proposed engineering targets after the pilot and before formal testing. The proposed targets—at least 90% activation balanced accuracy and 90% AAC task success—are not clinical standards.
- The researcher is the primary self-test participant (n = 1), using low-effort or deliberately incomplete voluntary movements to approximate selected motor-access constraints. This is a functional approximation, not a simulation of stroke or aphasia.
- Report only what testing establishes. Self-testing cannot establish actual intent decoding, target-user usability, clinical effectiveness, patient outcomes or population generalisability.
- Confirm ethics and laboratory safety requirements before human testing. Keep the body-side assembly wireless and independently battery-powered while worn; detach the Wireless Shield before wired charging or programming.
- Follow [docs/DATA_GOVERNANCE.md](docs/DATA_GOVERNANCE.md): raw physiological data, participant information and credentials stay in approved private storage and out of the public repository and external AI services.

## Out of scope — do not add

- Functional electrical stimulation (FES), brain–computer interfaces (BCI), deep learning or multi-channel EMG.
- A full AAC application, external Grid 3/Cboard integration as the research output, or additional manual controls as required inputs.
- Clinical rehabilitation, clinical validation, target-user claims from researcher self-testing, or claims that EMG alone decodes intention.
- Firmware implementation before the project owner opens that phase.

## Open items

- Ethics and lab-safety requirements before testing.
- Actual electrode placement, posture and signal quality to be established in the pilot; one placement is used for the formal comparison.
- BLE GATT details, packet format, cadence, loss handling and reconnection on the selected hardware.
- Pilot evidence for gesture separability and whether the direct two-command pathway or scanning fallback is viable.
- Final protocol parameters and engineering targets, to be frozen after the pilot and before formal testing.
- CoreS3 embedded replay equivalence, latency and standalone operation; V2 Python-assisted integration remains the fallback if V3 is not verified.

## Change control

Record scope and research-design decisions in `iterations/decision_log.csv` and obtain project-owner approval before changing scope. Keep previous versions; update the current scope and changelog when a later approved reference supersedes v0.2.0.
