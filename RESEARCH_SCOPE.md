# Research Scope

## Context
Post-stroke aphasia combined with upper-limb motor impairment limits access to conventional AAC input (touch, switches, mouse). This project investigates whether a single-channel sEMG signal can serve as a reliable binary command input to an existing AAC system.

## In scope
- Single-channel surface EMG with MyoWare 2.0 Muscle Sensor and ESP32 wireless shield.
- Candidate gestures: hand opening and hand closing.
- Binary True/False commands, plus **independent** idle and rejection states (rejection is not idle).
- **Thresholding** as the primary recognition method.
- **SVM** only if pilot results justify it (document the justification in `iterations/decision_log.csv`).
- Integration with an existing AAC system, preferably **Grid 3** (e.g. via keyboard/mouse emulation).
- ACM-style HCI research and reporting.

## Out of scope (do not add)
- Functional electrical stimulation (FES)
- Brain–computer interfaces (BCI)
- Deep learning
- Multi-channel EMG hardware
- Developing a new AAC application

## Open items (to be defined, not assumed)
- Exact research questions and hypotheses → `docs/templates/research_questions_hypotheses.md`
- Participant population, ethics approval route, and recruitment
- Electrode site and gesture-to-command mapping
- Success criteria for thresholds

## Change control
Any change to this scope must be recorded in `iterations/decision_log.csv` and approved by the project owner.
