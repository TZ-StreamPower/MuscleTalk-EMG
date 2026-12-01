# AGENTS.md — Shared instructions for Claude Code, Codex and other coding agents

This is the single source of truth. `CLAUDE.md` only references this file.

## Project
UCL RMMS individual project: single-channel sEMG (MyoWare 2.0 + ESP32) hand open/close → binary True/False AAC input, thresholding first, SVM only if justified. Read `RESEARCH_SCOPE.md` first.

## Hard rules
1. **Scope:** no FES, BCI, deep learning, multi-channel hardware, or new AAC application. Do not widen the research question.
2. **No fabrication:** never invent data, results, citations, participant details, or performance numbers. Use `TBD` placeholders. Synthetic data must be labelled `SYNTHETIC` in filename and content and never reported as results.
3. **Data governance:** follow `docs/DATA_GOVERNANCE.md`. Never read, print, upload, or paste raw recordings, participant information, consent forms or keys into any external service (including AI tools). Work on code and synthetic/sanitised samples only.
4. **Git:** do not push without explicit owner approval. Commit only when asked. Never commit anything matched by `.gitignore`; never use `git add -f` on data paths.
5. **Firmware:** not started. Do not write firmware until the owner opens that phase.
6. **Dependencies:** don't install packages without asking; keep to `requirements.txt`.
7. **Location:** keep all project files on the E: drive.
8. **Recognition states:** TRUE, FALSE, IDLE and REJECT are distinct; idle is not rejection.

## Conventions
- Templates live in `docs/templates/`; copy, don't edit them in place.
- Log significant choices in `iterations/decision_log.csv`; update `CHANGELOG.md` per version.
- Report outcomes honestly, including failures and skipped steps.
- Writing: ACM-style, British English, cite only sources actually verified.
