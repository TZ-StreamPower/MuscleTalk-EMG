# Classification Evaluation Plan

Companion to `classification_evaluation.csv`.

## States
TRUE, FALSE, IDLE, REJECT (independent; idle is not rejection).

## Primary method: thresholding
- Signal conditioning (rectify / envelope / window): TBD
- Threshold derivation (baseline + k*SD, % MVC, ...): TBD
- Hold time / debounce: TBD
- Rejection rule: TBD

## SVM (only if justified)
Justification evidence required before use: TBD

## Metrics
Per-state confusion matrix, false activation rate during idle, rejection rate, latency, per-participant and pooled.

## Validation
Separation of calibration and test sessions: TBD. No tuning on test data.
