"""EMG-002: contract v0.3 encoder and SYNTHETIC-MT-001..004 parity with AAC inputs.

SYNTHETIC only. The AAC fixture is a verbatim copy of MuscleTalk-AAC
web/tests/SYNTHETIC-MT-v0.3-events.json at 83fd0f8 (AAC-003).
"""
import json
from pathlib import Path

import pytest

from software.aac_gateway.events import WIRE_SIGNALS, EventEncoder, Frame, confidence, to_signal
from software.aac_gateway.gateway import to_command
from software.aac_gateway.synthetic_cases import FIXTURE, build
from software.classification.threshold import State

FIX = Path(__file__).parent / "fixtures"


def enc(**kw):
    return EventEncoder(theta=10, mu_rest=2, mu_act=30, t_on_ms=150, t_rest_ms=300, **kw)


def frames(state, t0, t1, x, step=50, **kw):
    return [Frame(t, state, x, **kw) for t in range(t0, t1 + 1, step)]


# --- encoder rules (contract sections 1-5) ---------------------------------

def test_signals_not_commands():
    assert to_signal(State.TRUE) == "SWITCH"
    assert to_signal(State.IDLE) == "REST"
    assert to_signal(State.REJECT) is None and to_signal(State.FALSE) is None
    # legacy command mapping is unchanged and is not used on the wire
    assert to_command(State.TRUE) == "SELECT"


def test_switch_is_edge_triggered_once_per_hold():
    ev = enc().encode(frames(State.TRUE, 0, 2000, 26))
    assert [(e.t, e.signal) for e in ev] == [(150, "SWITCH")]


def test_short_activation_emits_nothing():
    assert enc().encode(frames(State.TRUE, 0, 100, 26)) == []


def test_rest_needs_full_gap_free_run():
    e = enc()
    f = frames(State.IDLE, 0, 250, 3) + [Frame(300, State.IDLE, 3, gap=True)] + frames(State.IDLE, 350, 700, 3)
    ev = e.encode(f)
    assert [(x.t, x.signal) for x in ev] == [(650, "REST")]  # 350 + 300


def test_saturation_and_reject_emit_nothing_and_do_not_unlock():
    e = enc()
    f = frames(State.IDLE, 0, 400, 3, saturated=True) + frames(State.REJECT, 450, 900, None) + frames(State.FALSE, 950, 1500, 3)
    assert e.encode(f) == []


def test_confidence_formula_bounds_and_not_constant():
    assert confidence("SWITCH", 10, 10, 2, 30) == pytest.approx(0.5)
    assert confidence("SWITCH", 26, 10, 2, 30) == pytest.approx(0.9)
    assert confidence("REST", 2.8, 10, 2, 30) == pytest.approx(0.95)
    assert confidence("SWITCH", 100, 10, 2, 30) == 1.0
    a = enc().encode(frames(State.TRUE, 0, 200, 14))[0].c
    b = enc().encode(frames(State.TRUE, 0, 200, 26))[0].c
    assert a != b


def test_encoded_rest_never_below_half():
    for x in (0, 2, 5, 9.99):
        ev = enc().encode(frames(State.IDLE, 0, 400, x))
        assert ev and ev[0].c >= 0.5


def test_seq_increments_wraps_and_restarts():
    e = enc()
    e._next_seq = 65535
    out = e.encode(frames(State.IDLE, 0, 300, 3) + [Frame(350, State.REJECT)] + frames(State.TRUE, 400, 600, 26))
    assert [x.seq for x in out] == [65535, 0]
    e.restart()
    assert e.encode(frames(State.IDLE, 1000, 1300, 3))[0].seq == 1


def test_only_wire_signals_and_csv_format():
    out = enc().encode(frames(State.IDLE, 0, 300, 2.8) + frames(State.TRUE, 350, 600, 26))
    assert all(x.signal in WIRE_SIGNALS for x in out)
    assert out[0].csv() == "1,REST,0.95"


# --- SYNTHETIC-MT-001..004 parity with the AAC input column ---------------

AAC_ONLY = {"SCAN_TICK", "SCAN_UNTIL_SPEAK"}


def _aac_inputs():
    d = json.loads((FIX / "SYNTHETIC-MT-v0.3-aac-input.json").read_text(encoding="utf-8"))
    assert d["protocol_rev"] == "0.3.0" and d["label"].startswith("SYNTHETIC")
    return d["cases"]


@pytest.mark.parametrize("case_id", ["SYNTHETIC-MT-001", "SYNTHETIC-MT-002", "SYNTHETIC-MT-003", "SYNTHETIC-MT-004"])
def test_case_matches_aac_inputs(case_id):
    aac = [e for e in _aac_inputs()[case_id]["events"] if e["signal"] not in AAC_ONLY]
    emg = build()["cases"][case_id]
    assert len(emg) == len(aac)
    for i, (a, m) in enumerate(zip(aac, emg)):
        where = f"{case_id} step {i} ({a.get('note') or a['signal']})"
        assert m["signal"] == a["signal"], where
        assert m["seq"] == a["seq"], where
        assert m["c"] == a["c"], where
        assert m.get("raw") == a.get("raw"), where
        if isinstance(a["t"], int):
            assert m["t"] == a["t"], where


def test_conforming_packets_come_from_encoder_only():
    for case in build()["cases"].values():
        for p in case:
            if p["origin"] == "encoder":
                assert p["signal"] in WIRE_SIGNALS and p["seq"] is not None and p["c"] is not None


def test_fixture_is_up_to_date():
    assert json.loads(FIXTURE.read_text(encoding="utf-8")) == json.loads(json.dumps(build()))


def test_non_finite_window_is_reject_and_resets_rest_timer():
    from software.classification.threshold import ThresholdClassifier
    clf = ThresholdClassifier(threshold=10)
    for v in (float("nan"), float("inf"), float("-inf")):
        assert clf.classify(v) is State.REJECT
    e = enc()
    f = frames(State.IDLE, 0, 250, 2.8) + [Frame(300, State.IDLE, float("nan"))] + frames(State.IDLE, 350, 700, 2.8)
    assert [(x.t, x.signal) for x in e.encode(f)] == [(650, "REST")]
