# Researcher self-test recordings (P001) · D007

Owner decision D007 (2026-12-14): the researcher's own pilot recordings from the earlier PhysioKit / GPT-VSCode sessions are published here for the paper. Only P001 (the researcher). No other person's data.

Layout (filled by Codex, see `docs/rmms/codex-lit-check-and-emg-data-sync.md` §3):

```
data/raw/self-test/
  <YYYY-MM-DD>_experiment_0X_<run>/
    *_packets.csv / *_<status>.csv / *_events.csv / *_trials.csv / *_metrics.csv / *_summary.json
```

Each run is listed in `results/tables/self-test-inventory.csv` (original local path, SHA-256 of the original file, valid or not). These are exploratory pre-pilot recordings, not v0.2.0 / v0.3.0 formal results.
