# Research Question and Hypotheses

v0.2.0 | 2 December 2026 | Pre-pilot research reference

Source: [Experimental Design v0.2.0](experimental-design.md), Sections 2–3, 5 and 7–9. See [Research Question Development](research-question-development.md) for the rationale.

## Research question

How reliably can a single-channel surface electromyography (sEMG)-based muscle-computer interface translate voluntary muscle activity into binary commands for augmentative and alternative communication?

## Experimental question

Can attempted hand opening and closing be distinguished at one fixed electrode placement? If not, can one reliable voluntary activation support Yes/No selection through automatic scanning?

## Hypotheses

| Hypothesis | Testable expectation | Null hypothesis (as stated in the protocol) |
| --- | --- | --- |
| H1 — Detectability | Voluntary activity produces envelope amplitudes distinguishable from rest. | No systematic amplitude difference. |
| H2 — Calibration | Session-specific calibration improves activation balanced accuracy over a fixed threshold on the same test data. | Calibration does not improve balanced accuracy. |
| H3 — Communication | A viable recognition pathway enables successful predefined binary AAC tasks; direct two-command mapping is conditional on separability. | Task success does not reach the predefined engineering target. |

Single-switch scanning is a fallback design, not a separate hypothesis.

## Protocol guardrails

- Single-channel ENV signal; thresholding first. SVM only if the pilot supports two-gesture separability at one fixed placement.
- Opening and closing are candidates, not established mappings. Rest, uncertain signals and link loss must not produce a communication answer.
- Proposed pilot: about 10 trials per state. Proposed formal test: three sessions × 20 trials per retained state per session. Freeze parameters and engineering targets after the pilot, before formal testing.
- Compare fixed and session-calibrated thresholds on identical held-out trials; separate pilot, calibration and test records. Report descriptive session-level results.
- Proposed engineering targets: ≥90% activation balanced accuracy and ≥90% AAC task success; not clinical standards.
- Researcher self-testing (n = 1), using low-effort or incomplete voluntary movements to approximate selected motor-access constraints, not stroke or aphasia. No clinical effectiveness, target-user usability or generalisability claims.
- Confirm ethics and lab safety before human testing. Keep the body-side assembly battery-powered and wireless while worn; detach Wireless Shield for wired charging/programming. Keep raw physiological data, identifiers and credentials off the public repository.

## Implementation target

MyoWare 2 + ESP32 Wireless Shield → BLE → M5Stack CoreS3 → preset binary AAC. Python remains the development and analysis reference. V2 (Python-assisted terminal) is the functional fallback if V3 (standalone embedded MCI) is not verified. No Arduino UNO R4 or additional manual input modules required.
