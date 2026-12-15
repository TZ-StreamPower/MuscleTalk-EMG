"""SYNTHETIC-MT-001..004 (contract v0.3) packet streams built from the EMG side.

SYNTHETIC: no recordings, devices or participants are involved. Each case mixes
  * packets produced by EventEncoder from synthetic recognition frames
    (origin "encoder"), and
  * deliberately injected non-conforming packets that a correct encoder must
    never send (origin "injected:<why>"), used as fault injection for the AAC
    input arbiter.
The resulting order of (seq, signal, c, link markers) must equal the input
column of MuscleTalk-AAC web/tests/SYNTHETIC-MT-v0.3-events.json, which is
checked in tests/test_emg002_synthetic_events.py.

Run `python -m software.aac_gateway.synthetic_cases` to regenerate
tests/fixtures/SYNTHETIC-MT-v0.3-emg-events.json.
"""
from __future__ import annotations

import json
from pathlib import Path

from software.aac_gateway.events import EventEncoder, Frame
from software.classification.threshold import State

# Synthetic calibration (arbitrary units, not measurements).
THETA, MU_REST, MU_ACT = 10.0, 2.0, 30.0
X_SWITCH_090 = 26.0  # -> c = 0.90
X_REST_095 = 2.8  # -> c = 0.95
# Synthetic timing chosen so the encoder reproduces the AAC trace timing.
# The contract candidates (150 / 300 ms) are pilot placeholders; see the log.
T_ON_MS, T_REST_MS = 100, 100
STEP_MS = 50
RELATIVE_BASE_MS = 7200  # stands in for "after scanning to Speak" in MT-001

FIXTURE = Path(__file__).resolve().parents[2] / "tests" / "fixtures" / "SYNTHETIC-MT-v0.3-emg-events.json"


class CaseBuilder:
    def __init__(self, first_seq: int = 1):
        self.enc = EventEncoder(THETA, MU_REST, MU_ACT, T_ON_MS, T_REST_MS)
        self.enc._next_seq = first_seq
        self.packets: list[dict] = []
        self._last_seq: int | None = None

    def _add(self, t, seq, signal, c, origin, raw=None):
        p = {"t": t, "seq": seq, "signal": signal, "c": c, "origin": origin}
        if raw is not None:
            p["raw"] = raw
        self.packets.append(p)
        if seq is not None:
            self._last_seq = seq

    def activate(self, t: int, x: float = X_SWITCH_090):
        self._run(State.TRUE, x, t, T_ON_MS)

    def rest(self, t: int, x: float = X_REST_095):
        self._run(State.IDLE, x, t, T_REST_MS)

    def _run(self, state: State, x: float, end_t: int, need: int):
        start = end_t - need
        events = self.enc.encode(
            [Frame(start - STEP_MS, State.REJECT)]  # separates consecutive runs
            + [Frame(t, state, x) for t in range(start, end_t + 1, STEP_MS)]
        )
        assert len(events) == 1 and events[0].t == end_t, events
        e = events[0]
        self._add(e.t, e.seq, e.signal, e.c, "encoder")

    def inject(self, t, signal, c, why, seq="next", raw=None):
        if seq == "next":
            seq = self.enc._take_seq()
        elif seq == "repeat":
            seq = self._last_seq
        self._add(t, seq, signal, c, f"injected:{why}", raw)

    def link(self, t: int, up: bool):
        self._add(t, None, "LINK_UP" if up else "LINK_DOWN", None, "link")
        if up:
            self.enc.restart()  # contract 5: sender restart / reconnect -> seq 1


def mt001() -> list[dict]:
    b = CaseBuilder()
    b.rest(0)                                            # A1
    b.activate(2000)                                     # A2
    b.inject(2100, "SWITCH", 0.90, "level_mode_repeat")  # B1
    b.inject(2150, "SWITCH", 0.90, "duplicate_seq", seq="repeat")  # B2
    b.inject(2200, "SWITCH", 0.55, "weak_reactivation_without_rest")  # B3
    b.inject(2250, "SWITCH", None, "missing_confidence")  # B4
    b.rest(2400)                                         # C1
    b.inject(2450, "SWITCH", 0.90, "shorter_than_t_on")  # C2
    b.activate(2600)                                     # C3
    b.rest(2800)                                         # D1
    b.activate(3400)                                     # D2
    b.rest(3600)                                         # D3
    r = RELATIVE_BASE_MS
    b.activate(r + 200)                                  # D4
    b.inject(r + 300, "SWITCH", 0.90, "level_mode_repeat")  # D5
    b.link(r + 700, up=False)                            # E1
    b.inject(r + 900, "SWITCH", 0.90, "sent_while_disconnected")  # E2
    b.link(r + 1700, up=True)                            # E3
    b.activate(r + 1800)                                 # E4
    b.inject(r + 2000, "REST", 0.20, "rest_below_formula_minimum")  # E5
    b.activate(r + 2300)                                 # E6
    b.rest(r + 2500)                                     # E7
    b.activate(r + 3100)                                 # E8
    return b.packets


def mt002() -> list[dict]:
    b = CaseBuilder()
    b.rest(0)
    b.activate(2000)
    b.link(2500, up=False)
    b.link(3500, up=True)
    b.rest(3600)
    b.activate(4200)
    return b.packets


def mt003() -> list[dict]:
    b = CaseBuilder(first_seq=10)
    b.rest(0)
    b.inject(100, "SWITCH", 0.90, "duplicate_seq", seq="repeat")
    b.inject(200, "REST", 0.95, "stale_seq", seq=9)
    b.enc._next_seq = 65535  # long session: encoder reaches the wrap point
    b.rest(300)
    b.activate(900)  # encoder wraps 65535 -> 0
    b.inject(1000, "SWITCH", 0.90, "missing_seq", seq=None, raw="SWITCH,0.90")
    return b.packets


def mt004() -> list[dict]:
    b = CaseBuilder()
    b.rest(0)
    b.inject(600, "SELECT", 0.90, "command_name_on_wire", raw="2,SELECT,0.90")
    b.inject(700, "IDLE", 0.95, "command_name_on_wire", raw="3,IDLE,0.95")
    return b.packets


CASES = {
    "SYNTHETIC-MT-001": mt001,
    "SYNTHETIC-MT-002": mt002,
    "SYNTHETIC-MT-003": mt003,
    "SYNTHETIC-MT-004": mt004,
}


def build() -> dict:
    return {
        "label": "SYNTHETIC — EMG-side packet streams for contract v0.3; not device or participant data",
        "protocol_rev": "0.3.0",
        "contract": "MuscleTalk-AAC docs/rmms/11-contract-v0.3.md",
        "encoder": {
            "theta": THETA, "mu_rest": MU_REST, "mu_act": MU_ACT,
            "t_on_ms": T_ON_MS, "t_rest_ms": T_REST_MS, "frame_step_ms": STEP_MS,
            "note": "synthetic values chosen to reproduce the AAC trace timing; not pilot results",
        },
        "relative_base_ms": RELATIVE_BASE_MS,
        "cases": {k: f() for k, f in CASES.items()},
    }


if __name__ == "__main__":
    FIXTURE.write_text(json.dumps(build(), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {FIXTURE}")
