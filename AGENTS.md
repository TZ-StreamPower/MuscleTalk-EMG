# AGENTS.md — Shared instructions for Claude Code, Codex and other coding agents

This is the single source of truth. `CLAUDE.md` only references this file.

## Project
UCL RMMS individual project. The current pre-pilot design is in `docs/research/v0.2.0/`; read `RESEARCH_SCOPE.md` first. The target is a single-channel MyoWare 2.0 + ESP32 Wireless Shield acquisition node communicating over proposed BLE to an independently powered CoreS3 ESP32-S3 binary AAC terminal. Python is retained for development and analysis. Attempted hand opening/closing are candidates; thresholding comes first and SVM is conditional on pilot evidence. A one-activation automatic-scanning fallback is in scope. This is a researcher self-test technical feasibility study, not clinical validation.

## Hard rules
1. **Scope:** follow `RESEARCH_SCOPE.md` and the current v0.2.0 reference. No FES, BCI, deep learning, multi-channel hardware, full AAC application, or clinical-validation claims. Do not widen the research question.
2. **No fabrication:** never invent data, results, citations, participant details, or performance numbers. Use `TBD` placeholders. Synthetic data must be labelled `SYNTHETIC` in filename and content and never reported as results.
3. **Data governance:** follow `docs/DATA_GOVERNANCE.md`. Never read, print, upload, or paste raw recordings, participant information, consent forms or keys into any external service (including AI tools). Work on code and synthetic/sanitised samples only.
4. **Git:** do not push without explicit owner approval. Commit only when asked. Never commit anything matched by `.gitignore`; never use `git add -f` on data paths.
5. **Firmware:** not started. Do not write firmware until the owner opens that phase.
6. **Dependencies:** don't install packages without asking; keep to `requirements.txt`.
7. **Location:** keep all project files on the E: drive.
8. **Recognition states:** TRUE, FALSE, IDLE and REJECT are distinct; idle is not rejection.
9. **Architecture status:** BLE, gesture separability, CoreS3 deployment and system performance are unverified until tested. Do not describe the proposed dual-ESP32 design or roadmap as achieved.
10. **Self-testing limitation:** researcher self-testing (n = 1) with low-effort or incomplete movements is not a clinical simulation and cannot support target-user, patient-effectiveness or generalisability claims.

## Conventions
- Templates live in `docs/templates/`; copy, don't edit them in place.
- Log significant choices in `iterations/decision_log.csv`; update `CHANGELOG.md` per version.
- Report outcomes honestly, including failures and skipped steps.
- Writing: ACM-style, British English, cite only sources actually verified.

## Active development (MuscleTalk-EMG)
This repository is now the active EMG codebase, initialised from the research repo (history preserved). Research rules above still apply.
- Pipeline: `software/acquisition` → `processing` → `classification` → `aac_gateway` → MuscleTalk-AAC. Currently skeletons only; do not start full algorithm development until the owner opens that phase.
- AAC integration: map recognition states to the MuscleTalk-AAC input protocol (`shared/input-protocol.json`, v0.2.0, in MuscleTalk-AAC-Docs). REST/IDLE, REJECT and disconnection emit no selection; require rest before re-arming.
- `software/acquisition/reference/` holds legacy PhysioKit BLE scripts (reference, unverified). Keep device addresses local; write recordings only to git-ignored `data/raw/`. Exception D007: the owner's own self-test recordings may be committed under `data/raw/self-test/` (see `docs/DATA_GOVERNANCE.md`).
- Original recordings remain in `E:\PhysioKit`; never copy them into this repo or send them to external services.
- Tests use SYNTHETIC data only. The "do not push without approval" rule was waived for the initial push by the owner's instruction; it applies again afterwards.

## RMMS collaboration
Read [.handoff/OPERATIONS.md](.handoff/OPERATIONS.md) and [.handoff/task.json](.handoff/task.json) at session start. Preserve the limits above. Update the task and evidence log in each authorised work PR. The historical roadmap is background only.
