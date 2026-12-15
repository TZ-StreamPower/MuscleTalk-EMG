"""Classification skeleton. Thresholding is primary; SVM only if pilot evidence justifies it.

IDLE (no activation) and REJECT (invalid/low-confidence/disconnected) are distinct states.
"""
from __future__ import annotations
import math
from enum import Enum


class State(str, Enum):
    TRUE = "TRUE"
    FALSE = "FALSE"
    IDLE = "IDLE"
    REJECT = "REJECT"


class ThresholdClassifier:
    def __init__(self, threshold: float | None = None):
        self.threshold = threshold  # None = uncalibrated -> REJECT (no fabricated default)

    def classify(self, feature: float | None) -> State:
        # Non-finite windows (NaN / inf) are invalid, not rest: REJECT (EMG-001 review).
        if self.threshold is None or feature is None or not math.isfinite(feature):
            return State.REJECT
        return State.TRUE if feature >= self.threshold else State.IDLE
