import asyncio
import time
import csv
import math
from pathlib import Path
from datetime import datetime

import numpy as np
import matplotlib.pyplot as plt
from bleak import BleakClient


# EXPERIMENT CONFIGURATION

ADDRESS = "XX:XX:XX:XX:XX:XX"  # TODO: set local device address (do not commit)
UUID = "f3a56edf-8f1e-4533-93bf-5601b2e91308"

PARTICIPANT = "SELF01"
SESSION = "P01"
TRIAL = "T001"

FIXED_THRESHOLD = 3400
PHASE_DURATION = 5
MAX_GAP = 1.0

PROTOCOL = ["REST", "ACTIVATION"] * 6

OUTPUT = Path(r"data/raw/experiment_01")
OUTPUT.mkdir(parents=True, exist_ok=True)

stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
name = f"EXP01_{PARTICIPANT}_{SESSION}_{TRIAL}_{stamp}"

rows = []
events = []
phase = None
phase_start = 0
start = 0
warmup = 0
completed = False
adaptive_threshold = None


# BLE ACQUISITION

def callback(sender, data):
    global warmup

    now = time.monotonic()

    if phase is None:
        warmup += 1
        return

    raw = bytes(data)

    try:
        value = float(raw.decode("ascii").strip())
        if not math.isfinite(value):
            value = None
    except (ValueError, UnicodeError):
        value = None

    rows.append({
        "packet_index": len(rows) + 1,
        "host_elapsed_s": now - start,
        "participant": PARTICIPANT,
        "session": SESSION,
        "trial": TRIAL,
        "phase_id": phase + 1,
        "block": "CALIBRATION" if phase < 6 else "EVALUATION",
        "condition": PROTOCOL[phase],
        "phase_elapsed_s": now - phase_start,
        "raw_hex": raw.hex(),
        "signal_value": value
    })


# CALIBRATION

def calibrate():
    global adaptive_threshold

    rest = [
        r["signal_value"] for r in rows
        if r["block"] == "CALIBRATION"
        and r["condition"] == "REST"
        and r["signal_value"] is not None
        and 1 <= r["phase_elapsed_s"] <= 4
    ]

    active = [
        r["signal_value"] for r in rows
        if r["block"] == "CALIBRATION"
        and r["condition"] == "ACTIVATION"
        and r["signal_value"] is not None
        and 1 <= r["phase_elapsed_s"] <= 4
    ]

    if not rest or not active:
        raise RuntimeError("Insufficient calibration data.")

    rest_median = float(np.median(rest))
    active_median = float(np.median(active))

    print("\nCALIBRATION RESULTS")
    print("Rest median:", rest_median)
    print("Activation median:", active_median)

    if active_median <= rest_median:
        raise RuntimeError("Calibration failed: poor separation.")

    adaptive_threshold = (rest_median + active_median) / 2

    print("Fixed threshold:", FIXED_THRESHOLD)
    print("Adaptive threshold:", adaptive_threshold)


# DATA INTEGRITY

def check_phase(index, begin, end):

    valid_times = [
        r["host_elapsed_s"] for r in rows
        if r["phase_id"] == index + 1
        and r["signal_value"] is not None
    ]

    if not valid_times:
        raise RuntimeError("No valid packets in phase.")

    times = [begin] + valid_times + [end]
    max_gap = max(np.diff(times))

    print(
        f"Valid packets: {len(valid_times)} "
        f"| Max gap: {max_gap:.3f}s",
        flush=True
    )

    if max_gap > MAX_GAP:
        raise RuntimeError("Data integrity check failed.")


# EXPERIMENT PROTOCOL

async def main():

    global start, phase, phase_start, completed

    disconnected = asyncio.Event()

    def on_disconnect(client):
        disconnected.set()

    async with BleakClient(
        ADDRESS,
        timeout=20,
        disconnected_callback=on_disconnect
    ) as client:

        print("Connected:", client.is_connected)

        await client.start_notify(UUID, callback)

        try:
            print("Relax your hand. Preparing for 5 seconds.")
            await asyncio.sleep(5)

            if warmup == 0 or disconnected.is_set():
                raise RuntimeError("BLE acquisition unavailable.")

            start = time.monotonic()

            for i, condition in enumerate(PROTOCOL):

                phase_start = time.monotonic()
                phase = i

                cue = phase_start - start
                block = "CALIBRATION" if i < 6 else "EVALUATION"

                events.append([i + 1, cue, block, condition])

                print("\n" + "=" * 40)
                print(block, "| Phase", i + 1, "/ 12")

                if condition == "REST":
                    print("REST - Relax your hand", flush=True)
                else:
                    print("ACTIVE - Gently close your hand", flush=True)

                try:
                    await asyncio.wait_for(
                        disconnected.wait(),
                        timeout=PHASE_DURATION
                    )
                    raise ConnectionError("BLE disconnected.")

                except asyncio.TimeoutError:
                    pass

                phase = None

                end = time.monotonic() - start
                check_phase(i, cue, end)

                if i == 5:
                    calibrate()

            completed = True

        finally:
            phase = None

            if start:
                events.append([
                    0,
                    time.monotonic() - start,
                    "",
                    "END" if completed else "ABORT"
                ])

            if client.is_connected:
                await client.stop_notify(UUID)


try:
    asyncio.run(main())

except KeyboardInterrupt:
    print("Experiment stopped.")

except Exception as e:
    print("ERROR:", e)

print("Relax your hand.")

status = "complete" if completed else "partial"


# CLASSIFICATION AND EXPORT

for r in rows:

    value = r["signal_value"]

    r["fixed_threshold"] = FIXED_THRESHOLD
    r["adaptive_threshold"] = adaptive_threshold

    r["fixed_prediction"] = (
        int(value >= FIXED_THRESHOLD)
        if value is not None else None
    )

    r["adaptive_prediction"] = (
        int(value >= adaptive_threshold)
        if value is not None
        and adaptive_threshold is not None
        and r["block"] == "EVALUATION"
        else None
    )

csv_path = OUTPUT / f"{name}_{status}.csv"

if rows:
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    print("CSV saved:", csv_path)

with (OUTPUT / f"{name}_events.csv").open(
    "w", newline="", encoding="utf-8"
) as f:

    writer = csv.writer(f)
    writer.writerow([
        "phase_id", "host_elapsed_s", "block", "event"
    ])
    writer.writerows(events)


# EVALUATION

test = [
    r for r in rows
    if r["block"] == "EVALUATION"
    and r["signal_value"] is not None
    and 1 <= r["phase_elapsed_s"] <= 4
]

print("\nACQUISITION REPORT")
print("Status:", status)
print("Total packets:", len(rows))
print("Evaluation packets:", len(test))

metrics = []

if completed and test and adaptive_threshold is not None:

    for method in ["fixed", "adaptive"]:

        pred = [r[f"{method}_prediction"] for r in test]
        true = [int(r["condition"] == "ACTIVATION") for r in test]

        tp = sum(p == 1 and t == 1 for p, t in zip(pred, true))
        tn = sum(p == 0 and t == 0 for p, t in zip(pred, true))
        fp = sum(p == 1 and t == 0 for p, t in zip(pred, true))
        fn = sum(p == 0 and t == 1 for p, t in zip(pred, true))

        accuracy = (tp + tn) / len(true)
        sensitivity = tp / (tp + fn)
        specificity = tn / (tn + fp)

        balanced = (sensitivity + specificity) / 2

        metrics.append([
            method, tp, tn, fp, fn,
            accuracy, sensitivity, specificity, balanced
        ])

        print("\nMETHOD:", method.upper())
        print(f"Accuracy: {accuracy:.2%}")
        print(f"Sensitivity: {sensitivity:.2%}")
        print(f"Specificity: {specificity:.2%}")
        print(f"Balanced accuracy: {balanced:.2%}")

    with (OUTPUT / f"{name}_metrics.csv").open(
        "w", newline="", encoding="utf-8"
    ) as f:

        writer = csv.writer(f)
        writer.writerow([
            "method", "TP", "TN", "FP", "FN",
            "accuracy", "sensitivity",
            "specificity", "balanced_accuracy"
        ])
        writer.writerows(metrics)

else:
    print("No complete evaluation metrics generated.")


# PLOT

if rows:

    times = [r["host_elapsed_s"] for r in rows]
    values = [
        r["signal_value"]
        if r["signal_value"] is not None
        else float("nan")
        for r in rows
    ]

    fig, ax = plt.subplots(figsize=(15, 5))

    for i in range(len(events) - 1):

        _, begin, block, condition = events[i]
        end = events[i + 1][1]

        color = (
            "#A8D5BA"
            if condition == "ACTIVATION"
            else "#E5E5E5"
        )

        ax.axvspan(begin, end, color=color, alpha=0.4)

    ax.plot(
        times, values,
        color="#245C78",
        linewidth=0.8,
        label="Received signal"
    )

    ax.axhline(
        FIXED_THRESHOLD,
        color="#C18C44",
        linestyle="--",
        label="Fixed threshold"
    )

    evaluation_start = next(
        (e[1] for e in events if e[0] == 7),
        None
    )

    if evaluation_start is not None:

        ax.axvline(
            evaluation_start,
            color="black",
            linestyle=":",
            label="Evaluation begins"
        )

        if adaptive_threshold is not None:

            ax.hlines(
                adaptive_threshold,
                evaluation_start,
                events[-1][1],
                color="#398C65",
                linestyle="--",
                label="Adaptive threshold"
            )

    ax.set_xlabel("Host elapsed time (seconds)")
    ax.set_ylabel("Received signal value")
    ax.set_title(f"Experiment 01 - Threshold Calibration ({status})")
    ax.grid(alpha=0.15)
    ax.legend()
    fig.tight_layout()

    fig.savefig(OUTPUT / f"{name}_{status}.png", dpi=300)
    fig.savefig(OUTPUT / f"{name}_{status}.pdf")

    plt.show()

print("Output folder:", OUTPUT)

