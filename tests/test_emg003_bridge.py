"""EMG-003 serial bridge: SYNTHETIC data and loopback only, no device or BLE."""
import json

import pytest

from software.aac_bridge import serial_bridge as sb
from software.aac_bridge.live import Calibration, LiveFramer, calibrate, cue_plan, separability, trial_feature
from software.classification.threshold import State


@pytest.fixture(autouse=True)
def tmp_logs(tmp_path, monkeypatch):
    monkeypatch.setattr(sb, "LOG_DIR", tmp_path)
    return tmp_path


CAL = calibrate([2.0] * 5, [30.0] * 5)  # SYNTHETIC levels; theta = 16


# --- wire format and replay ---------------------------------------------------------

def test_wire_line_formats():
    assert sb.wire_line({"seq": 2, "signal": "SWITCH", "c": 0.9}) == "2,SWITCH,0.90"
    assert sb.wire_line({"seq": 5, "signal": "SWITCH", "c": None}) == "5,SWITCH"
    assert sb.wire_line({"seq": None, "signal": "LINK_DOWN", "c": None}) is None
    assert sb.wire_line({"seq": None, "signal": "SWITCH", "c": 0.9, "raw": "SWITCH,0.90"}) == "SWITCH,0.90"


@pytest.mark.parametrize("case", ["SYNTHETIC-MT-001", "SYNTHETIC-MT-002", "SYNTHETIC-MT-003", "SYNTHETIC-MT-004"])
def test_replay_order_and_link_markers_skipped(case):
    events = sb.load_case(case)
    port, log, waits = sb.LoopbackPort(), sb.BridgeLog(None, echo=False), []
    sent = sb.replay(events, port, log, sleep=waits.append)
    expected = [sb.wire_line(e) for e in sorted(events, key=lambda e: e["t"]) if sb.wire_line(e) is not None]
    assert sent == port.written == expected
    skips = [r for r in log.records if r["kind"] == "skip"]
    assert len(skips) == sum(e["signal"] in sb.LINK_MARKERS for e in events)
    assert all(w > 0 for w in waits)
    assert sum(waits) == pytest.approx((max(e["t"] for e in events) - min(e["t"] for e in events)) / 1000)


def test_log_timestamps_monotonic():
    log = sb.BridgeLog(None, echo=False)
    sb.replay(sb.load_case("SYNTHETIC-MT-001"), sb.LoopbackPort(), log, sleep=lambda s: None)
    ts = [r["t_host_ms"] for r in log.records]
    assert ts == sorted(ts)


def test_summary_counts_rejections_and_speak():
    recs = [{"kind": "rx", "line": "[ARBITER] REJECTED reason=3"}, {"kind": "rx", "line": "[ARBITER] REJECTED reason=3"},
            {"kind": "rx", "line": '[SPEAK] id=x text="y"'}, {"kind": "skip", "line": "LINK_DOWN"}]
    assert sb.summary(recs, ["1,REST,0.95"]) == "sent=1 skipped=1 rx=3 SPEAK=1 rejected={'3': 2}"


# --- live framing ------------------------------------------------------------------------------

def run_frames(framer, segments, fs=100, step=50):
    """segments: [(value or None, seconds)]. Returns frame records."""
    t, out, next_tick = 0.0, [], step
    for v, sec in segments:
        for _ in range(int(sec * fs)):
            framer.add(t, v)
            t += 1000 / fs
            if t >= next_tick:
                out.append(framer.tick(next_tick))
                next_tick += step
    return out


def events(recs):
    return [(r.event.seq, r.event.signal) for r in recs if r.event]


def test_live_rest_then_single_switch_per_hold():
    recs = run_frames(LiveFramer(CAL), [(2.0, 1), (30.0, 2), (2.0, 1), (30.0, 2), (2.0, 1)])
    assert events(recs) == [(1, "REST"), (2, "SWITCH"), (3, "REST"), (4, "SWITCH"), (5, "REST")]
    assert all(r.event.c >= 0.7 for r in recs if r.event)


def test_live_short_blip_does_not_switch():
    recs = run_frames(LiveFramer(CAL, win_ms=100), [(2.0, 1), (30.0, 0.1), (2.0, 1)])
    # the blip ends the IDLE run, so a fresh REST follows; it never becomes a SWITCH
    assert "SWITCH" not in [s for _, s in events(recs)]


def test_live_gap_is_reject_and_sends_nothing():
    recs = run_frames(LiveFramer(CAL), [(2.0, 1), (None, 1), (30.0, 1)])
    gap = [r for r in recs if 1250 <= r.t <= 1950]
    assert gap and all(r.state is State.REJECT and r.event is None for r in gap)
    assert [s for _, s in events(recs)] == ["REST", "SWITCH"]


def test_live_no_samples_is_gap():
    f = LiveFramer(CAL)
    r = f.tick(1000)
    assert r.gap and r.state is State.REJECT and r.event is None


def test_live_saturation_rejected():
    recs = run_frames(LiveFramer(CAL, saturation=25.0), [(2.0, 1), (30.0, 1)])
    assert [s for _, s in events(recs)] == ["REST"]


# --- calibration, cue plan, features, separability --------------------------------------------

def test_calibrate_threshold_and_errors():
    cal = calibrate([1, 2, 3], [20, 30, 40], frac=0.25)
    assert (cal.mu_rest, cal.mu_act, cal.theta) == (2, 30, 9.0)
    with pytest.raises(ValueError):
        calibrate([5, 5], [4, 4])
    with pytest.raises(ValueError):
        calibrate([], [1])


def test_cue_plan_balanced_no_triples():
    plan = cue_plan(["REST", "CLENCH", "LEFT", "RIGHT"], 10, seed=1)
    assert sorted(plan) == sorted(["REST", "CLENCH", "LEFT", "RIGHT"] * 10)
    assert all(not (plan[i] == plan[i + 1] == plan[i + 2]) for i in range(len(plan) - 2))
    assert plan == cue_plan(["REST", "CLENCH", "LEFT", "RIGHT"], 10, seed=1)


def test_trial_feature_window_and_min_bins():
    samples = [(t, 5.0 if 1000 <= t < 2800 else 99.0) for t in range(0, 3000, 10)]
    assert trial_feature(samples) == (5.0, 18)
    assert trial_feature([(t, 5.0) for t in range(1000, 1500, 10)])[0] is None


def test_separability_separable_and_not():
    sep = separability([("REST", 2 + i * 0.1) for i in range(5)] + [("CLENCH", 30 + i) for i in range(5)])
    assert sep.balanced_accuracy == 1.0
    same = separability([("LEFT", 10 + (i % 2)) for i in range(6)] + [("RIGHT", 10 + (i % 2)) for i in range(6)])
    assert same.balanced_accuracy < 0.75
    inv = separability([("REST", 2.0), ("REST", None), ("CLENCH", 30.0), ("CLENCH", 31.0)])
    assert inv.invalid == {"CLENCH": 0, "REST": 1} and inv.n["REST"] == 2


# --- CLI end-to-end dry runs ------------------------------------------------------------------------

def test_cli_replay_dry_run(tmp_logs, capsys):
    assert sb.main(["replay", "--dry-run", "--case", "SYNTHETIC-MT-003", "--speed", "50", "--settle", "0.1"]) == 0
    logs = list(tmp_logs.glob("*SYNTHETIC.jsonl"))
    assert len(logs) == 1
    rx = [json.loads(l) for l in logs[0].read_text().splitlines() if '"rx"' in l]
    assert rx and all(r["line"].startswith("[DRYRUN] rx") for r in rx)


def test_cli_live_dry_run(tmp_logs, capsys):
    assert sb.main(["live", "--dry-run", "--speed", "4"]) == 0
    log = next(tmp_logs.glob("*-live-SYNTHETIC.jsonl"))
    tx = [json.loads(l)["signal"] for l in log.read_text().splitlines() if '"kind": "tx"' in l]
    assert tx[:2] == ["REST", "SWITCH"] and tx.count("SWITCH") == 2
    assert all(a != b for a, b in zip(tx, tx[1:]))  # edge-triggered, alternating


def test_cli_calibrate_and_record_dry_run(tmp_logs, capsys):
    assert sb.main(["calibrate", "--dry-run", "--rest-s", "4", "--reps", "2", "--speed", "8"]) == 0
    cal = json.loads(next(tmp_logs.glob("calibration-*-SYNTHETIC.json")).read_text())
    assert cal["mu_rest"] < cal["theta"] < cal["mu_act"]
    assert sb.main(["record", "--dry-run", "--labels", "REST,CLENCH", "--reps", "2", "--speed", "8"]) == 0
    sep = json.loads(next(tmp_logs.glob("*-separability.json")).read_text())
    assert sep["source"] == "SYNTHETIC" and sep["n"] == {"CLENCH": 2, "REST": 2}


def test_resolve_ble_prefers_explicit_address_without_scanning():
    import asyncio

    assert asyncio.run(sb.resolve_ble("AA:BB", sb.BLE_NAME)) == "AA:BB"
    assert sb.build_parser().parse_args(["live", "--dry-run"]).ble_name == "MyoWareSensor1"
