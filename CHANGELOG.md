# Changelog


## [Unreleased] — MuscleTalk-EMG initialisation
### Added
- Initialised from the research repository with history; README/AGENTS updated for EMG development and AAC integration.
- Skeleton acquisition, processing, classification and AAC gateway modules, synthetic tests, and legacy acquisition scripts under `software/acquisition/reference/`.
- EMG-003 (2026-12-18): `software/aac_bridge/` PC → CoreS3 USB-serial bridge with `replay`, `live`, `calibrate` and `record` modes and `--dry-run`; tests use SYNTHETIC data and a loopback port only. Not yet run on the device.

## [v0.2.0] — Current pre-pilot research reference (2 December 2026)
### Changed
- Adopted `docs/research/v0.2.0/` as the current authoritative pre-pilot research reference while retaining previous versions.
- Updated the research question and H1–H3, experimental protocol guardrails, and development roadmap.
- Replaced the external AAC integration direction with a proposed dual-ESP32 architecture and a minimal embedded binary AAC terminal on M5Stack CoreS3; Python remains the development and analysis reference.
- Documented the one-activation automatic-scanning fallback and the limits of researcher self-testing (n = 1).
- Clarified that BLE interoperability, gesture separability, embedded deployment and all performance targets remain unverified/proposed.

### Not included
- Implementation or firmware, experimental data, validated performance results, or clinical claims.

## [v0.0.1] — Research Workspace Initialization (local only, not pushed)
### Added
- Directory structure, root documents, `.gitignore` data-governance rules.
- Templates for research questions, hardware inventory, protocols, electrode placement, data acquisition, pilot studies, classification evaluation, AAC integration, iteration/decision logs, literature review.
- `docs/DATA_GOVERNANCE.md`, `docs/ENVIRONMENT.md`.

### Not included
- Firmware, data, results.
