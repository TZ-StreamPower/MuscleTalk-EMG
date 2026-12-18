"""Live framing, calibration and separability analysis for the EMG-003 bridge.

Pure functions and small classes only, so everything here is testable with
SYNTHETIC samples and no device. The BLE source and the serial port live in
serial_bridge.py.

Feature: the MyoWare 2.0 Wireless Shield notifies ASCII envelope values
(experiment_02 reference). Each frame's x is the median of the samples received
in the last `win_ms`; this mirrors experiment_02's bin-median feature and is
robust to bursty BLE delivery. Thresholds and timings are placeholders until the
owner freezes them after the pilot (contract v0.3 sections 2-4).
"""
from __future__ import annotations

import math
import random
import statistics as st
from collections import deque
from dataclasses import dataclass, field

from software.aac_gateway.events import Event, EventEncoder, Frame
from software.classification.threshold import State, ThresholdClassifier


# --- calibration -------------------------------------------------------------

@dataclass(frozen=True)
class Calibration:
    mu_rest: float
    mu_act: float
    theta: float
    frac: float
    n_rest: int
    n_act: int

    def as_dict(self) -> dict:
        return {k: getattr(self, k) for k in ("mu_rest", "mu_act", "theta", "frac", "n_rest", "n_act")}


def calibrate(rest_xs: list[float], act_xs: list[float], frac: float = 0.5) -> Calibration:
    """theta = mu_rest + frac * (mu_act - mu_rest). frac is a placeholder, not frozen."""
    rest = [v for v in rest_xs if v is not None and math.isfinite(v)]
    act = [v for v in act_xs if v is not None and math.isfinite(v)]
    if not rest or not act:
        raise ValueError("calibration needs finite rest and activation values")
    if not 0 < frac < 1:
        raise ValueError("frac must be in (0, 1)")
    mu_rest, mu_act = st.median(rest), st.median(act)
    if not mu_act > mu_rest:
        raise ValueError(f"activation median {mu_act:.3f} is not above rest median {mu_rest:.3f}")
    theta = mu_rest + frac * (mu_act - mu_rest)
    return Calibration(mu_rest, mu_act, theta, frac, len(rest), len(act))


# --- live framing --------------------------------------------------------------

@dataclass(frozen=True)
class FrameRecord:
    """One live frame, for the bridge log and later figures."""

    t: int
    n: int  # samples in window
    x: float | None
    state: State
    gap: bool
    saturated: bool
    event: Event | None


class LiveFramer:
    """samples (host ms, value) -> frames every step_ms -> contract v0.3 events."""

    def __init__(
        self,
        cal: Calibration,
        win_ms: int = 200,
        min_samples: int = 3,
        saturation: float | None = None,
        t_on_ms: int = 150,
        t_rest_ms: int = 300,
    ):
        self.win_ms, self.min_samples, self.saturation = win_ms, min_samples, saturation
        self.classifier = ThresholdClassifier(cal.theta)
        self.encoder = EventEncoder(cal.theta, cal.mu_rest, cal.mu_act, t_on_ms=t_on_ms, t_rest_ms=t_rest_ms)
        self._buf: deque[tuple[float, float | None]] = deque()

    def add(self, t_ms: float, value: float | None) -> None:
        if value is not None and not math.isfinite(value):
            value = None
        self._buf.append((t_ms, value))

    def tick(self, t_ms: float) -> FrameRecord:
        while self._buf and self._buf[0][0] <= t_ms - self.win_ms:
            self._buf.popleft()
        vals = [v for _, v in self._buf if v is not None]
        bad = any(v is None for _, v in self._buf)
        gap = len(vals) < self.min_samples or bad
        sat = self.saturation is not None and any(v >= self.saturation for v in vals)
        x = st.median(vals) if vals else None
        state = State.REJECT if gap or sat else self.classifier.classify(x)
        t = int(t_ms)
        ev = self.encoder.feed(Frame(t, state, x, gap=gap, saturated=sat))
        return FrameRecord(t, len(vals), x, state, gap, sat, ev)


# --- separability check (optional, not a main result) -----------------------------

def cue_plan(labels: list[str], reps: int, seed: int) -> list[str]:
    """Randomised order, never three of the same label in a row (as experiment_02)."""
    order = [lab for lab in labels for _ in range(reps)]
    rng = random.Random(seed)
    for _ in range(10_000):
        rng.shuffle(order)
        if all(not (order[i] == order[i + 1] == order[i + 2]) for i in range(len(order) - 2)):
            return order
    return order


def trial_feature(samples: list[tuple[float, float | None]], window=(1000.0, 2800.0), bin_ms=100.0, min_bins=15):
    """Median of 100 ms bin medians inside the hold window (experiment_02 feature).

    samples: (ms since cue onset, value). Returns (feature or None, bins used).
    """
    nb = int((window[1] - window[0]) // bin_ms)
    bins: list[list[float]] = [[] for _ in range(nb)]
    for t, v in samples:
        if v is None or not math.isfinite(v) or not window[0] <= t < window[1]:
            continue
        bins[min(nb - 1, int((t - window[0]) // bin_ms))].append(v)
    meds = [st.median(b) for b in bins if b]
    if len(meds) < min_bins:
        return None, len(meds)
    return st.median(meds), len(meds)


@dataclass
class Separability:
    labels: list[str]
    n: dict[str, int]
    invalid: dict[str, int]
    median: dict[str, float | None]
    iqr: dict[str, tuple[float, float] | None]
    confusion: dict[str, dict[str, int]] = field(default_factory=dict)
    balanced_accuracy: float | None = None


def separability(trials: list[tuple[str, float | None]]) -> Separability:
    """Leave-one-out nearest-centroid (median) on the single amplitude feature.

    With one channel the only feature is envelope amplitude, so two movements
    are separable only if their amplitudes differ; this is stated in the output
    rather than hidden. Invalid trials (feature None) stay in the denominator
    report but cannot be classified.
    """
    labels = sorted({lab for lab, _ in trials})
    valid = [(lab, f) for lab, f in trials if f is not None]
    by = {lab: [f for l2, f in valid if l2 == lab] for lab in labels}
    n = {lab: sum(1 for l2, _ in trials if l2 == lab) for lab in labels}
    invalid = {lab: n[lab] - len(by[lab]) for lab in labels}

    def q(xs):
        if len(xs) < 2:
            return None
        qs = st.quantiles(xs, n=4)
        return (qs[0], qs[2])

    res = Separability(labels, n, invalid, {lab: (st.median(by[lab]) if by[lab] else None) for lab in labels},
                       {lab: q(by[lab]) for lab in labels})
    conf = {a: {b: 0 for b in labels} for a in labels}
    for i, (lab, f) in enumerate(valid):
        rest = valid[:i] + valid[i + 1:]
        cents = {}
        for l2 in labels:
            xs = [g for l3, g in rest if l3 == l2]
            if xs:
                cents[l2] = st.median(xs)
        if not cents:
            continue
        pred = min(cents, key=lambda l2: (abs(f - cents[l2]), l2))
        conf[lab][pred] += 1
    res.confusion = conf
    recalls = [conf[lab][lab] / sum(conf[lab].values()) for lab in labels if sum(conf[lab].values())]
    res.balanced_accuracy = sum(recalls) / len(recalls) if recalls else None
    return res
