# Data Governance

## Classification
| Class | Examples | Git | External AI services |
|---|---|---|---|
| Restricted | Raw EMG recordings, participant info, consent forms, files linking IDs to people | Never | Never |
| Confidential | Unpublished ethics docs, supervisor/clinical material, API keys | Never | Never |
| Internal | Code, templates, synthetic data, aggregated anonymised results (after owner review) | Yes | Code only |
| Public | Published report, open-source code | Yes | Yes |

## Owner exception D007 (2026-12-14)
The project owner decided that **their own researcher self-test recordings** (n = 1, pseudonym `P001`) are published in this public repository under `data/raw/self-test/`, together with derived figures and summaries. Conditions:
- Only the owner's own recordings; no other person's data, ever.
- Strip device addresses (MAC), names and free-text notes that identify anyone before committing; keep a SHA-256 of the original local file in the inventory.
- Copy files with shell tools; do not print or paste recording contents into AI sessions.
- Everything else in this document still applies. Publishing is effectively irreversible.

## Rules
- Participants are identified only by pseudonymous IDs (e.g. `P001`); the ID-to-identity key is stored off-repo, encrypted.
- Raw data lives in `data/raw/` (local, ignored); back up outside Git to approved storage only.
- Ethics approval and consent must precede any human-participant recording. Status: **TBD**.
- Do not paste recordings, participant details or secrets into AI tools. Share code or synthetic examples instead.
- Secrets go in `.env` (ignored); never in code or notebooks.
- Clear notebook outputs before committing if they display data.
- The GitHub repository is **public** — treat every tracked file as published.
- Before any commit: run `git status` and `git diff --cached --stat` and check for leaks.
