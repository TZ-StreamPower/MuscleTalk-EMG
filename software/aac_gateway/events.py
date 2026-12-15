"""Contract v0.3 event encoder: recognition states -> MuscleTalk-AAC input signals.

Contract: MuscleTalk-AAC docs/rmms/11-contract-v0.3.md (approved by the project
owner on 2026-12-15). This module only encodes events; it does not acquire or
classify signals, and it is exercised with SYNTHETIC inputs only.

Rules implemented here (section numbers refer to the contract):
  1  Only signals go on the wire (SWITCH / REST), never commands (SELECT / IDLE).
     REJECT, data gaps, saturation, non-finite values and disconnection emit
     nothing and reset the run timer.
  2  SWITCH is edge-triggered: once, after TRUE has held for >= t_on_ms.
  3  REST is sent once, only after IDLE has held for >= t_rest_ms with no gap.
  4  Confidence follows the bounded distance-to-threshold formula.
  5  seq is 16-bit, +1 per new event, wraps 65535 -> 0, restarts at 1 when the
     sender restarts (modelled here by `restart()`).

T_on, T_rest and the threshold are placeholders until the pilot freezes them.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Iterable

from software.classification.threshold import State

SEQ_MOD = 65536
WIRE_SIGNALS = ("SWITCH", "REST")


def to_signal(state: State) -> str | None:
    """Map a recognition state to a contract v0.3 wire signal name (no timing)."""
    return {State.TRUE: "SWITCH", State.IDLE: "REST"}.get(state)


def _clip01(v: float) -> float:
    return max(0.0, min(1.0, v))


def confidence(signal: str, x: float, theta: float, mu_rest: float, mu_act: float) -> float:
    """Contract section 4. x is the window median envelope; 0.5 at the threshold."""
    if signal == "SWITCH":
        return _clip01(0.5 + 0.5 * (x - theta) / (mu_act - theta))
    if signal == "REST":
        return _clip01(0.5 + 0.5 * (theta - x) / (theta - mu_rest))
    raise ValueError(f"not a wire signal: {signal}")


@dataclass(frozen=True)
class Frame:
    """One recognition window. gap/saturated mark invalid samples in the window."""

    t: int  # ms, sender clock
    state: State
    x: float | None = None
    gap: bool = False
    saturated: bool = False


@dataclass(frozen=True)
class Event:
    t: int
    seq: int
    signal: str
    c: float

    def csv(self) -> str:
        """ASCII line format shared with MuscleTalk-AAC (SEQ,SIGNAL,CONFIDENCE)."""
        return f"{self.seq},{self.signal},{self.c:.2f}"


class EventEncoder:
    def __init__(
        self,
        theta: float,
        mu_rest: float,
        mu_act: float,
        t_on_ms: int = 150,
        t_rest_ms: int = 300,
    ):
        if not mu_rest < theta < mu_act:
            raise ValueError("need mu_rest < theta < mu_act")
        self.theta, self.mu_rest, self.mu_act = theta, mu_rest, mu_act
        self.t_on_ms, self.t_rest_ms = t_on_ms, t_rest_ms
        self.restart()

    def restart(self) -> None:
        """Sender restart / reconnect: seq restarts at 1, run state cleared."""
        self._next_seq = 1
        self._run_state: State | None = None
        self._run_start = 0
        self._run_xs: list[float] = []
        self._run_emitted = False

    def _take_seq(self) -> int:
        seq = self._next_seq
        self._next_seq = (self._next_seq + 1) % SEQ_MOD
        return seq

    def _reset_run(self, state: State | None, t: int) -> None:
        self._run_state, self._run_start = state, t
        self._run_xs, self._run_emitted = [], False

    def feed(self, frame: Frame) -> Event | None:
        """Consume one frame; return at most one event."""
        invalid = frame.gap or frame.saturated or frame.x is None or not math.isfinite(frame.x)
        if frame.state not in (State.TRUE, State.IDLE) or invalid:
            # REJECT, FALSE (unmapped), gaps and saturation emit nothing and
            # break any run, so a gap can never complete a REST.
            self._reset_run(None, frame.t)
            return None
        if frame.state != self._run_state:
            self._reset_run(frame.state, frame.t)
        self._run_xs.append(frame.x)
        if self._run_emitted:
            return None  # edge-triggered: never repeat within one run
        need = self.t_on_ms if frame.state is State.TRUE else self.t_rest_ms
        if frame.t - self._run_start < need:
            return None
        signal = to_signal(frame.state)
        xs = sorted(self._run_xs)
        median = xs[len(xs) // 2]
        c = round(confidence(signal, median, self.theta, self.mu_rest, self.mu_act), 2)
        self._run_emitted = True
        return Event(t=frame.t, seq=self._take_seq(), signal=signal, c=c)

    def encode(self, frames: Iterable[Frame]) -> list[Event]:
        return [e for f in frames if (e := self.feed(f)) is not None]
