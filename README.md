# EMG-MCI-AAC — UCL RMMS Individual Project

Single-channel surface EMG (sEMG) as a low-cost binary True/False input for people with post-stroke aphasia and upper-limb motor impairment, integrated with an existing AAC system (preferably Grid 3).

**Version:** v0.0.1 — Research Workspace Initialization
**Status:** Workspace only. No firmware, no data, no results yet.

## Hardware (planned)
MyoWare 2.0 Muscle Sensor + ESP32 wireless shield; one channel; candidate gestures: hand open / hand close.

## Layout
| Path | Purpose |
|---|---|
| `docs/` | Governance, environment notes, and `docs/templates/` (MD + CSV templates) |
| `literature/` | Reading notes and review table (PDFs are git-ignored) |
| `hardware/` | Inventory, datasheets, wiring, photos |
| `firmware/` | ESP32 firmware (not started) |
| `software/` | Acquisition, processing, AAC bridge |
| `notebooks/` | Exploratory analysis |
| `experiments/` | Protocols; `pilot/` holds local-only records |
| `data/` | `raw/`, `processed/`, `metadata/` — **never tracked** |
| `prototype/` | Integrated prototype builds |
| `iterations/` | Iteration and decision logs |
| `results/` | Figures and tables derived from real data only |
| `report/` | ACM-style report |
| `tests/` | Automated tests |

## Key files
- [RESEARCH_SCOPE.md](RESEARCH_SCOPE.md) — what is in and out of scope
- [AGENTS.md](AGENTS.md) — shared instructions for Claude Code and Codex
- [docs/DATA_GOVERNANCE.md](docs/DATA_GOVERNANCE.md) — data handling rules
- [docs/ENVIRONMENT.md](docs/ENVIRONMENT.md) — inspected toolchain
- [CHANGELOG.md](CHANGELOG.md)
