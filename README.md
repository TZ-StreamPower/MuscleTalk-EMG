> **RMMS · 2026-12-14** · [Handover](docs/rmms/README.md) · [Current task](.handoff/task.json) · [Agent workflow](.handoff/OPERATIONS.md) · [Live draft](https://github.com/TZ-StreamPower/MuscleTalk-EMG/pulls?q=is%3Apr+is%3Aopen+head%3Aautomation%2Fclaude-handoff)
>
> The active pipeline remains a skeleton. Legacy EXP00–02 scripts are historical references. EXP03 is proposed. Coursework evaluation is plan-only for participant data.

# MuscleTalk-EMG

**MuscleTalk-EMG** is the active EMG development repository for single-channel sEMG acquisition, processing and binary classification, with a gateway to [MuscleTalk-AAC](https://github.com/TZ-StreamPower/MuscleTalk-AAC). It was initialised from the research repository [EMG-MCI-AAC-RMMS-Individual-Project](https://github.com/TZ-StreamPower/EMG-MCI-AAC-RMMS-Individual-Project) with full Git history; the research documents, templates and data governance are retained unchanged.

**Development status:** initial framework only (interfaces and placeholders in `software/`). No algorithms are validated; BLE, gesture separability and AAC integration remain untested.

This project investigates how reliably a single-channel surface electromyography (sEMG)-based muscle-computer interface can translate voluntary muscle activity into binary commands for augmentative and alternative communication (AAC), in the context of post-stroke aphasia with upper-limb motor impairment.

**Current research reference:** [v0.2.0 pre-pilot design](docs/research/v0.2.0/README.md), dated 2 December 2026. This is a proposed design and protocol, not validated hardware or experimental findings. Earlier records are retained as historical versions.

**Status:** Research design updated; firmware and hardware integration are not verified. No experimental data or results are reported.

## Research design at a glance

- One MyoWare 2.0 sEMG channel; attempted hand opening and closing are candidate inputs, not assumed separable gestures.
- Thresholding is the primary recognition method. Consider SVM only if pilot evidence justifies it.
- The target system is a dual-ESP32 architecture: the battery-powered MyoWare Wireless Shield acquires and sends data over proposed BLE to an independently powered M5Stack CoreS3 terminal. BLE interoperability remains to be tested.
- The CoreS3 target is a minimal embedded binary Yes/No AAC interface, not Grid 3, Cboard, or a full AAC application. Python remains the development and analysis reference.
- If opening and closing are not sufficiently separable, the planned fallback is one reliable voluntary activation selecting Yes/No through automatic scanning.
- The primary self-test participant is the researcher (n = 1), using low-effort or incomplete voluntary movements to approximate selected access constraints. This is not a clinical simulation and cannot establish target-user usability, clinical effectiveness, or generalisability.

## Development roadmap

| Stage | Aim | Gate / fallback |
|---|---|---|
| V1 — Desktop MCI | Bench-test BLE, packet sequencing/timestamps and logging with synthetic commands before body-connected work. Run the proposed pilot (about 10 trials per state) to assess H1 and the gesture decision gate; then compare fixed and session-calibrated thresholds for H2 on held-out trials across the proposed three sessions × 20 trials per retained state. | Freeze protocol parameters and proposed engineering targets after the pilot and before formal testing. Retain the single-activation scanning path if two-gesture separation is not supported. |
| V2 — Functional AAC | Check CoreS3 binary AAC task and state behaviour first with synthetic, then Python-generated test commands over USB serial; test H3 task outcomes, no-output states, rearming, disconnection and recovery. | Keep this Python-assisted demonstrator as the functional fallback if embedded deployment is not verified. |
| V3 — Standalone AAC | Port validated lightweight recognition to the CoreS3 and test direct Wireless Shield-to-CoreS3 BLE; compare embedded output with Python replay and evaluate H3 task behaviour. | Target state, not an achieved result; verify BLE, replay equivalence, latency, no-output states and recovery. |

The proposed protocol is about 10 pilot trials per state, followed—if justified—by three formal sessions with 20 trials per retained state per session. Compare fixed and session-calibrated thresholds on identical held-out trials; freeze parameters and engineering targets after the pilot and before formal testing. Proposed targets are ≥90% activation balanced accuracy and ≥90% AAC task success; they are engineering targets, not clinical standards.

## Layout
| Path | Purpose |
|---|---|
| `docs/` | Governance, environment notes, current `docs/research/v0.2.0/` reference, and `docs/templates/` (MD + CSV templates) |
| `literature/` | Reading notes and review table (PDFs are git-ignored) |
| `hardware/` | Inventory, datasheets, wiring, photos |
| `firmware/` | ESP32 firmware (not started; do not implement until the owner opens that phase) |
| `software/` | `acquisition/` (+ `reference/` legacy BLE scripts), `processing/`, `classification/`, `aac_gateway/` (skeleton), `aac_bridge/` (reserved) |
| `notebooks/` | Exploratory analysis |
| `experiments/` | Protocols; `pilot/` holds local-only records |
| `data/` | `raw/`, `processed/`, `metadata/` — not tracked, except `raw/self-test/` (owner's own self-test recordings, D007) |
| `prototype/` | Integrated prototype builds |
| `iterations/` | Iteration and decision logs |
| `results/` | Figures and tables derived from real data only |
| `report/` | ACM-style report |
| `tests/` | Automated tests |

## Key files
- [RESEARCH_SCOPE.md](RESEARCH_SCOPE.md) — what is in and out of scope
- [AGENTS.md](AGENTS.md) — shared instructions for Claude Code and Codex
- [docs/research/v0.2.0/README.md](docs/research/v0.2.0/README.md) — current pre-pilot research reference and reading order
- [docs/DATA_GOVERNANCE.md](docs/DATA_GOVERNANCE.md) — data handling rules
- [docs/ENVIRONMENT.md](docs/ENVIRONMENT.md) — inspected toolchain
- [CHANGELOG.md](CHANGELOG.md)

Raw physiological recordings, participant information and credentials remain private and must not be committed or shared with external services.
