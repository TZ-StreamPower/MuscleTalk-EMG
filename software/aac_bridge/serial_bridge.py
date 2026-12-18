"""EMG-003 · PC -> CoreS3 USB-serial bridge (contract v0.3, V2 path).

Modes
  replay     send a SYNTHETIC case from the EMG-002 fixture on its own timing
  live       Wireless Shield BLE envelope -> frames -> SWITCH/REST -> CoreS3
  calibrate  rest + cued activations -> mu_rest, mu_act, theta (json, local only)
  record     cued trials per label (e.g. REST,CLENCH,LEFT,RIGHT) -> features and
             a leave-one-out separability summary (optional check, not a result)

--dry-run replaces the serial port with an in-memory loopback, and in live /
calibrate / record also replaces BLE with a SYNTHETIC envelope generator, so
every mode runs in CI and in the cloud without hardware.

Every line sent and every line read back gets a host monotonic timestamp and is
written to data/raw/bridge/ (git-ignored). Dry-run file names carry SYNTHETIC.
Link markers (LINK_DOWN / LINK_UP) are never sent over serial (contract §6);
replay logs them as skipped. On a BLE drop the bridge sends nothing (gap frames
are REJECT) and keeps its seq: a serial-side seq restart would be rejected by
the AAC as STALE_SEQ, because serial has no reconnect event.

Dependencies: pyserial (owner-approved for EMG-003) and bleak (already used by
the reference acquisition scripts). Both are imported lazily, so dry-run and
tests need neither. The device address is passed with --address or the
MT_EMG_ADDRESS environment variable and is never written to the log.
"""
from __future__ import annotations

import argparse
import asyncio
import csv
import json
import math
import os
import platform
import queue
import sys
import threading
import time
from dataclasses import asdict
from datetime import datetime
from pathlib import Path
from typing import Callable

from software.aac_bridge.live import Calibration, LiveFramer, calibrate, cue_plan, separability, trial_feature

ROOT = Path(__file__).resolve().parents[2]
FIXTURE = ROOT / "tests" / "fixtures" / "SYNTHETIC-MT-v0.3-emg-events.json"
LOG_DIR = ROOT / "data" / "raw" / "bridge"
BLE_UUID = "f3a56edf-8f1e-4533-93bf-5601b2e91308"  # Wireless Shield notify characteristic (experiment_02)
BLE_NAME = "MyoWareSensor1"  # advertised name seen in the 2026-12-04 pre-pilot (handoff v1.0.0 §5.1)
LINK_MARKERS = ("LINK_DOWN", "LINK_UP")


def now_ms() -> float:
    return time.monotonic() * 1000.0


# --- wire format ----------------------------------------------------------------

def wire_line(ev: dict) -> str | None:
    """Fixture event -> ASCII line, or None for link markers (not sent on serial)."""
    if ev.get("signal") in LINK_MARKERS:
        return None
    if ev.get("raw") is not None:
        return ev["raw"]  # injected packet: sent verbatim
    seq, sig, c = ev.get("seq"), ev["signal"], ev.get("c")
    parts = ([] if seq is None else [str(seq)]) + [sig] + ([] if c is None else [f"{c:.2f}"])
    return ",".join(parts)


# --- ports and log --------------------------------------------------------------------

class LoopbackPort:
    """In-memory stand-in for the CoreS3: records writes, echoes a marker line."""

    name = "LOOPBACK"

    def __init__(self):
        self.written: list[str] = []
        self._rx: queue.Queue[str] = queue.Queue()

    def write_line(self, line: str) -> None:
        self.written.append(line)
        self._rx.put(f"[DRYRUN] rx {line}")

    def read_line(self, timeout: float = 0.05) -> str | None:
        try:
            return self._rx.get(timeout=timeout)
        except queue.Empty:
            return None

    def close(self) -> None:
        pass


class SerialPort:
    def __init__(self, port: str, baud: int = 115200):
        import serial  # pyserial, lazy

        self.name = port
        self._s = serial.Serial(port, baud, timeout=0.05)
        self._lock = threading.Lock()

    def write_line(self, line: str) -> None:
        with self._lock:
            self._s.write((line + "\n").encode("ascii"))
            self._s.flush()

    def read_line(self, timeout: float = 0.05) -> str | None:
        raw = self._s.readline()
        return raw.decode("utf-8", "replace").rstrip("\r\n") if raw else None

    def close(self) -> None:
        self._s.close()


class BridgeLog:
    """JSONL log; every record has t_host_ms (monotonic) and kind."""

    def __init__(self, path: Path | None, echo: bool = True):
        self.path, self.echo = path, echo
        self.records: list[dict] = []
        self._f = None
        if path is not None:
            path.parent.mkdir(parents=True, exist_ok=True)
            self._f = path.open("w", encoding="utf-8")
        self._lock = threading.Lock()

    def write(self, kind: str, **kw) -> dict:
        rec = {"t_host_ms": round(now_ms(), 3), "kind": kind, **kw}
        with self._lock:
            self.records.append(rec)
            if self._f:
                self._f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                self._f.flush()
        if self.echo and kind in ("tx", "rx", "skip", "info"):
            print(f"{rec['t_host_ms']:>12.1f}  {kind:<4} {kw.get('line', kw.get('msg', ''))}")
        return rec

    def close(self) -> None:
        if self._f:
            self._f.close()


def start_reader(port, log: BridgeLog, stop: threading.Event) -> threading.Thread:
    def run():
        while not stop.is_set():
            line = port.read_line()
            if line:
                log.write("rx", line=line)

    th = threading.Thread(target=run, daemon=True)
    th.start()
    return th


def log_path(mode: str, dry_run: bool, tag: str = "") -> Path:
    stamp = datetime.now().strftime("%Y%m%dT%H%M%S")
    suffix = "-SYNTHETIC" if dry_run else ""
    return LOG_DIR / f"{stamp}-{mode}{('-' + tag) if tag else ''}{suffix}.jsonl"


def env_info(port_name: str) -> dict:
    info = {"python": platform.python_version(), "os": platform.system(), "port": port_name}
    try:
        import serial

        info["pyserial"] = serial.VERSION
    except Exception:
        info["pyserial"] = None
    try:
        import bleak  # noqa: F401
        from importlib.metadata import version

        info["bleak"] = version("bleak")
    except Exception:
        info["bleak"] = None
    return info


# --- replay ---------------------------------------------------------------------------

def load_case(case: str, fixture: Path = FIXTURE) -> list[dict]:
    data = json.loads(fixture.read_text(encoding="utf-8"))
    if case not in data["cases"]:
        raise SystemExit(f"unknown case {case}; have {', '.join(data['cases'])}")
    return data["cases"][case]


def replay(events: list[dict], port, log: BridgeLog, speed: float = 1.0,
           sleep: Callable[[float], None] = time.sleep) -> list[str]:
    """Send events on their relative timing. Returns the lines actually sent."""
    sent, t0, last = [], None, 0
    for ev in sorted(events, key=lambda e: e["t"]):
        if t0 is None:
            t0 = ev["t"]
        dt = (ev["t"] - t0 - last) / 1000.0 / speed
        if dt > 0:
            sleep(dt)
        last = ev["t"] - t0
        line = wire_line(ev)
        if line is None:
            log.write("skip", line=ev["signal"], origin=ev.get("origin"), reason="link marker not sent on serial")
            continue
        port.write_line(line)
        log.write("tx", line=line, seq=ev.get("seq"), origin=ev.get("origin"))
        sent.append(line)
    return sent


# --- SYNTHETIC envelope (dry-run stand-in for BLE) ----------------------------------------

def synthetic_envelope(pattern: list[tuple[str, float]], fs_hz: float = 100.0,
                       rest: float = 2.0, act: float = 30.0, noise: float = 0.6, seed: int = 7):
    """Yield (ms offset, value) for a pattern like [("REST", 2), ("CLENCH", 3), ...]."""
    import random

    rng = random.Random(seed)
    levels = {"REST": rest, "CLENCH": act, "SWITCH": act, "OPEN": act * 0.6, "LEFT": act * 0.45, "RIGHT": act * 0.5}
    t = 0.0
    for label, seconds in pattern:
        for _ in range(int(seconds * fs_hz)):
            yield t, max(0.0, levels.get(label, rest) + rng.gauss(0, noise))
            t += 1000.0 / fs_hz


DEMO_PATTERN = [("REST", 2), ("CLENCH", 2), ("REST", 2), ("CLENCH", 2), ("REST", 2)]


# --- BLE ------------------------------------------------------------------------------------

def parse_value(data: bytes) -> float | None:
    try:
        v = float(bytes(data).decode("ascii").strip())
        return v if math.isfinite(v) else None
    except (UnicodeError, ValueError):
        return None


async def resolve_ble(address: str | None, name: str, timeout: float = 15.0):
    """Return a connectable target: the given address, or the device found by name."""
    if address:
        return address
    from bleak import BleakScanner  # lazy

    dev = await BleakScanner.find_device_by_name(name, timeout=timeout)
    if dev is None:
        raise SystemExit(f"no BLE device named {name!r}; is the Wireless Shield on (VBAT + ON)?")
    return dev


async def ble_stream(address, on_value: Callable[[float, float | None], None],
                     stop: asyncio.Event, log: BridgeLog, uuid: str = BLE_UUID) -> None:
    """Notify loop with reconnect. Gaps while disconnected become REJECT frames."""
    from bleak import BleakClient  # lazy

    while not stop.is_set():
        dropped = asyncio.Event()
        loop = asyncio.get_running_loop()
        try:
            async with BleakClient(address, disconnected_callback=lambda _: loop.call_soon_threadsafe(dropped.set)) as cl:
                log.write("info", msg="BLE connected")
                await cl.start_notify(uuid, lambda _, d: on_value(now_ms(), parse_value(d)))
                done, _ = await asyncio.wait(
                    [asyncio.create_task(stop.wait()), asyncio.create_task(dropped.wait())],
                    return_when=asyncio.FIRST_COMPLETED)
                if stop.is_set():
                    await cl.stop_notify(uuid)
                    return
        except Exception as e:  # noqa: BLE001 - report and retry
            log.write("info", msg=f"BLE error: {type(e).__name__}")
        log.write("info", msg="BLE disconnected; sending nothing until it is back")
        await asyncio.sleep(1.0)


async def feed_synthetic(pattern, on_value, stop: asyncio.Event, speed: float = 1.0) -> None:
    t0 = now_ms()
    for off, v in synthetic_envelope(pattern):
        target = t0 + off / speed
        delay = (target - now_ms()) / 1000.0
        if delay > 0:
            await asyncio.sleep(delay)
        if stop.is_set():
            return
        on_value(now_ms(), v)
    stop.set()


# --- live -------------------------------------------------------------------------------------

async def run_live(framer: LiveFramer, port, log: BridgeLog, source, step_ms: int = 50,
                   duration_s: float | None = None) -> list[str]:
    stop = asyncio.Event()
    sent: list[str] = []
    src = asyncio.create_task(source(framer.add, stop))
    t_end = None if duration_s is None else now_ms() + duration_s * 1000
    try:
        while not stop.is_set():
            await asyncio.sleep(step_ms / 1000.0)
            t = now_ms()
            rec = framer.tick(t)
            ev = rec.event
            log.write("frame", t=rec.t, n=rec.n, x=None if rec.x is None else round(rec.x, 4),
                      state=rec.state.value, gap=rec.gap, sat=rec.saturated)
            if ev is not None:
                line = ev.csv()
                port.write_line(line)
                log.write("tx", line=line, seq=ev.seq, signal=ev.signal, c=ev.c)
                sent.append(line)
            if t_end is not None and t >= t_end:
                stop.set()
    except (KeyboardInterrupt, asyncio.CancelledError):
        stop.set()
    finally:
        stop.set()
        await asyncio.gather(src, return_exceptions=True)
    return sent


# --- cued collection (calibrate / record) ------------------------------------------------------

async def collect_cued(labels: list[str], source, log: BridgeLog, hold_s: float = 3.0,
                       recover_s: float = 3.0, speed: float = 1.0, cue: Callable[[str], None] = print,
                       holds: dict[str, float] | None = None):
    """Run cues in order; return [(label, [(ms since cue onset, value), ...]), ...]."""
    current: dict = {"label": None, "t0": 0.0, "buf": None}
    trials: list[tuple[str, list]] = []

    def on_value(t, v):
        if current["buf"] is not None:
            current["buf"].append((t - current["t0"], v))

    stop = asyncio.Event()
    src = asyncio.create_task(source(on_value, stop))
    try:
        for i, lab in enumerate(labels, 1):
            cue(f"[{i}/{len(labels)}] REST ... next: {lab}")
            await asyncio.sleep(recover_s / speed)
            buf: list = []
            current.update(label=lab, t0=now_ms(), buf=buf)
            hold = (holds or {}).get(lab, hold_s)
            cue(f"[{i}/{len(labels)}] >>> {lab} (hold {hold:.0f} s)")
            log.write("cue", label=lab, trial=i)
            await asyncio.sleep(hold / speed)
            current["buf"] = None
            trials.append((lab, [(t * speed, v) for t, v in buf]))
    finally:
        stop.set()
        await asyncio.gather(src, return_exceptions=True)
    return trials


# --- CLI ------------------------------------------------------------------------------------------

def make_port(args):
    return LoopbackPort() if args.dry_run else SerialPort(args.port, args.baud)


def ble_source(args, log):
    address = args.address or os.environ.get("MT_EMG_ADDRESS")

    async def run(on_value, stop):
        target = await resolve_ble(address, args.ble_name)
        log.write("info", msg="BLE target " + ("from address" if address else f"found by name {args.ble_name}"))
        await ble_stream(target, on_value, stop, log)

    return run


def cmd_replay(args) -> int:
    port, log = make_port(args), BridgeLog(log_path(f"replay-{args.case}", True))
    stop = threading.Event()
    log.write("info", msg=f"replay {args.case} (SYNTHETIC)", env=env_info(port.name))
    reader = start_reader(port, log, stop)
    try:
        sent = replay(load_case(args.case), port, log, speed=args.speed)
        time.sleep(args.settle)
    finally:
        stop.set(); reader.join(1); port.close(); log.close()
    print(summary(log.records, sent))
    return 0


def load_cal(path: str | None, dry_run: bool) -> Calibration:
    if path:
        d = json.loads(Path(path).read_text(encoding="utf-8"))
        return Calibration(**{k: d[k] for k in ("mu_rest", "mu_act", "theta", "frac", "n_rest", "n_act")})
    if dry_run:
        return calibrate([2.0] * 10, [30.0] * 10)  # SYNTHETIC levels of synthetic_envelope
    raise SystemExit("live mode needs --cal <calibration.json> (run the calibrate mode first)")


def cmd_live(args) -> int:
    port = make_port(args)
    log = BridgeLog(log_path("live", args.dry_run), echo=True)
    cal = load_cal(args.cal, args.dry_run)
    framer = LiveFramer(cal, win_ms=args.win_ms, t_on_ms=args.t_on_ms, t_rest_ms=args.t_rest_ms,
                        saturation=args.saturation)
    source = ((lambda on_value, stop: feed_synthetic(DEMO_PATTERN, on_value, stop, args.speed))
              if args.dry_run else ble_source(args, log))
    log.write("info", msg="live start", source="SYNTHETIC" if args.dry_run else "LIVE-EMG",
              calibration=cal.as_dict(), win_ms=args.win_ms, t_on_ms=args.t_on_ms,
              t_rest_ms=args.t_rest_ms, env=env_info(port.name))
    stop = threading.Event()
    reader = start_reader(port, log, stop)
    try:
        sent = asyncio.run(run_live(framer, port, log, source, step_ms=args.step_ms, duration_s=args.duration))
        time.sleep(0.5)
    finally:
        stop.set(); reader.join(1); port.close(); log.close()
    print(summary(log.records, sent))
    print(f"log: {log.path}")
    return 0


def cmd_calibrate(args) -> int:
    log = BridgeLog(log_path("calibrate", args.dry_run), echo=False)
    labels = ["BASELINE"] + ["CLENCH"] * args.reps
    holds = {"BASELINE": args.rest_s}
    if args.dry_run:
        pattern = [p for lab in labels for p in (("REST", 3), (lab, holds.get(lab, 3.0)))]
        source = lambda on_value, stop: feed_synthetic(pattern, on_value, stop, args.speed)  # noqa: E731
    else:
        source = ble_source(args, log)
    print(f"Relax for {args.rest_s:.0f} s (BASELINE), then follow the CLENCH cues.")
    trials = asyncio.run(collect_cued(labels, source, log, holds=holds, speed=args.speed))
    rest_vals = [v for t, v in trials[0][1] if t >= 1000]
    act_vals = [trial_feature(s)[0] for _, s in trials[1:]]
    cal = calibrate(rest_vals, [a for a in act_vals if a is not None], frac=args.frac)
    out = LOG_DIR / f"calibration-{datetime.now():%Y%m%dT%H%M%S}{'-SYNTHETIC' if args.dry_run else ''}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({**cal.as_dict(), "invalid_activation_trials": act_vals.count(None),
                               "note": "frac and timings are placeholders until the pilot freezes them"}, indent=1))
    log.close()
    print(json.dumps(cal.as_dict(), indent=1))
    print(f"saved: {out}")
    return 0


def cmd_record(args) -> int:
    labels = [s.strip().upper() for s in args.labels.split(",") if s.strip()]
    plan = cue_plan(labels, args.reps, args.seed)
    log = BridgeLog(log_path("record", args.dry_run, "-".join(labels)), echo=False)
    if args.dry_run:
        pattern = [p for lab in plan for p in (("REST", 3), (lab, 3))]
        source = lambda on_value, stop: feed_synthetic(pattern, on_value, stop, args.speed)  # noqa: E731
    else:
        source = ble_source(args, log)
    trials = asyncio.run(collect_cued(plan, source, log, speed=args.speed))
    feats = [(lab, *trial_feature(s)) for lab, s in trials]
    base = log.path.with_suffix("")
    with open(f"{base}-trials.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["trial", "label", "feature", "bins", "valid"])
        for i, (lab, x, nb) in enumerate(feats, 1):
            w.writerow([i, lab, "" if x is None else f"{x:.4f}", nb, int(x is not None)])
    sep = separability([(lab, x) for lab, x, _ in feats])
    Path(f"{base}-separability.json").write_text(json.dumps(
        {**asdict(sep), "source": "SYNTHETIC" if args.dry_run else "LIVE-EMG",
         "note": "single-channel amplitude is the only feature; exploratory check, not a main result"},
        indent=1), encoding="utf-8")
    log.close()
    print(f"balanced accuracy (LOO nearest median): {sep.balanced_accuracy}")
    for a in sep.labels:
        print(a, sep.n[a], "invalid", sep.invalid[a], "median", sep.median[a], sep.confusion[a])
    print(f"saved: {base}-trials.csv, {base}-separability.json")
    return 0


def summary(records: list[dict], sent: list[str]) -> str:
    rx = [r["line"] for r in records if r["kind"] == "rx"]
    rej: dict[str, int] = {}
    for line in rx:
        if line.startswith("[ARBITER] REJECTED"):
            reason = line.split("reason=")[-1].strip()
            rej[reason] = rej.get(reason, 0) + 1
    skipped = sum(1 for r in records if r["kind"] == "skip")
    speak = sum(1 for line in rx if line.startswith("[SPEAK]"))
    return f"sent={len(sent)} skipped={skipped} rx={len(rx)} SPEAK={speak} rejected={rej}"


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = p.add_subparsers(dest="mode", required=True)

    def common(sp, serial=True):
        sp.add_argument("--dry-run", action="store_true", help="no device: loopback port (+ SYNTHETIC envelope)")
        sp.add_argument("--speed", type=float, default=1.0, help="time scale for dry-run (tests use >1)")
        if serial:
            sp.add_argument("--port", default="COM3")
            sp.add_argument("--baud", type=int, default=115200)

    def ble(sp):
        sp.add_argument("--address", help="Wireless Shield BLE address (or MT_EMG_ADDRESS); never committed")
        sp.add_argument("--ble-name", default=BLE_NAME, help="find the Shield by advertised name when no address is set")

    r = sub.add_parser("replay"); common(r)
    r.add_argument("--case", default="SYNTHETIC-MT-001")
    r.add_argument("--settle", type=float, default=1.0, help="seconds to keep reading after the last line")
    r.set_defaults(func=cmd_replay)

    lv = sub.add_parser("live"); common(lv); ble(lv)
    lv.add_argument("--cal", help="calibration json from the calibrate mode")
    lv.add_argument("--step-ms", type=int, default=50)
    lv.add_argument("--win-ms", type=int, default=200)
    lv.add_argument("--t-on-ms", type=int, default=150)
    lv.add_argument("--t-rest-ms", type=int, default=300)
    lv.add_argument("--saturation", type=float, default=None)
    lv.add_argument("--duration", type=float, default=None, help="seconds; default until Ctrl+C")
    lv.set_defaults(func=cmd_live)

    c = sub.add_parser("calibrate"); common(c, serial=False); ble(c)
    c.add_argument("--rest-s", type=float, default=30.0)
    c.add_argument("--reps", type=int, default=5)
    c.add_argument("--frac", type=float, default=0.5)
    c.set_defaults(func=cmd_calibrate)

    rc = sub.add_parser("record"); common(rc, serial=False); ble(rc)
    rc.add_argument("--labels", default="REST,CLENCH,LEFT,RIGHT")
    rc.add_argument("--reps", type=int, default=10)
    rc.add_argument("--seed", type=int, default=2026)
    rc.set_defaults(func=cmd_record)
    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
