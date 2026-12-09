import argparse
import asyncio
import csv
import json
import math
import random
import statistics as st
import time
from datetime import datetime
from pathlib import Path


# ==========================================
# 01. EXPERIMENT CONFIGURATION
# ==========================================

ADDRESS = "XX:XX:XX:XX:XX:XX"  # TODO: set local device address (do not commit)
UUID = "f3a56edf-8f1e-4533-93bf-5601b2e91308"

LABELS = ("REST", "OPEN", "CLOSE")

CUES = {
    "REST": "Relax naturally",
    "OPEN": "Gently open your hand",
    "CLOSE": "Gently close your hand"
}

RECOVERY = 3.0
HOLD = 3.0
WINDOW = (1.0, 2.8)
MAX_GAP = 1.0

OUTPUT = Path(
    r"data/raw/experiment_02"
)


# ==========================================
# 02. RANDOMISED EXPERIMENT PROTOCOL
# ==========================================

def protocol(seed):

    rng = random.Random(seed)
    result = []

    for block in ("CALIBRATION", "EVALUATION"):

        order = list(LABELS) * 3

        while True:

            rng.shuffle(order)

            if all(
                not (
                    order[i] == order[i+1] == order[i+2]
                )
                for i in range(len(order)-2)
            ):
                break

        result.extend(
            (block, label) for label in order
        )

    return result


# ==========================================
# 03. DATA INTEGRITY CHECK
# ==========================================

def gap(times, begin, end):

    if not times:
        return end - begin

    t = [begin] + sorted(times) + [end]

    return max(
        b-a for a, b in zip(t, t[1:])
    )


def phase_quality(rows, duration):

    times = [
        r["phase_elapsed_s"]
        for r in rows
        if r["signal_value"] is not None
        and 0 <= r["phase_elapsed_s"] < duration
    ]

    return len(times), gap(times, 0, duration)


# ==========================================
# 04. TRIAL FEATURE EXTRACTION
# ==========================================

def feature(rows):

    # Use equal-duration bins to reduce
    # weighting bias from bursty BLE delivery.

    bins = [[] for _ in range(18)]

    for r in rows:

        t = r["phase_elapsed_s"]
        v = r["signal_value"]

        if v is not None and WINDOW[0] <= t < WINDOW[1]:

            k = min(
                17,
                int((t-WINDOW[0])*10)
            )

            bins[k].append(v)

    medians = [
        st.median(b)
        for b in bins if b
    ]

    if len(medians) < 15:
        return None, len(medians)

    return st.median(medians), len(medians)


# ==========================================
# 05. CLASSIFICATION AND EVALUATION
# ==========================================

def evaluate(trials):

    train = [
        r for r in trials
        if r["block"] == "CALIBRATION"
    ]

    test = [
        r for r in trials
        if r["block"] == "EVALUATION"
    ]

    if any(
        sum(r["condition"] == c for r in block) != 3
        for block in (train, test)
        for c in LABELS
    ):
        raise ValueError(
            "Need three valid trials per class in each block"
        )

    centers = {
        c: st.median(
            r["feature"]
            for r in train
            if r["condition"] == c
        )
        for c in LABELS
    }

    if len(set(centers.values())) != 3:
        return centers, None, None

    matrix = [[0]*3 for _ in LABELS]

    for r in test:

        distances = {
            c: abs(r["feature"] - centers[c])
            for c in LABELS
        }

        best = min(distances.values())

        winners = [
            c for c, d in distances.items()
            if d == best
        ]

        # Deterministic tie rule.

        pred = winners[0]

        r["prediction"] = pred
        r["tie"] = len(winners) > 1

        matrix[
            LABELS.index(r["condition"])
        ][
            LABELS.index(pred)
        ] += 1

    recalls = [
        matrix[i][i] / sum(matrix[i])
        for i in range(3)
    ]

    balanced_accuracy = sum(recalls) / 3

    return centers, matrix, balanced_accuracy


# ==========================================
# 06. CSV EXPORT
# ==========================================

def save_csv(path, fields, rows):

    with path.open(
        "w", newline="", encoding="utf-8"
    ) as f:

        writer = csv.DictWriter(
            f,
            fieldnames=fields
        )

        writer.writeheader()
        writer.writerows(rows)


# ==========================================
# 07. BLE DATA ACQUISITION
# ==========================================

async def acquire(plan, rows, events, trials):

    from bleak import BleakClient

    disconnected = asyncio.Event()

    state = None
    start = None
    warmup = 0

    loop = asyncio.get_running_loop()

    def on_disconnect(_):

        loop.call_soon_threadsafe(
            disconnected.set
        )

    def callback(_, data):

        nonlocal warmup

        now = time.monotonic()

        if state is None:

            warmup += 1
            return

        trial, block, label, stage, begin = state

        raw = bytes(data)

        try:

            value = float(
                raw.decode("ascii").strip()
            )

            if not math.isfinite(value):
                value = None

        except (UnicodeError, ValueError):

            value = None

        rows.append({
            "packet_index": len(rows) + 1,
            "host_elapsed_s": now - start,
            "trial": trial,
            "block": block,
            "condition": label,
            "stage": stage,
            "phase_elapsed_s": now - begin,
            "raw_hex": raw.hex(),
            "signal_value": value
        })


    async def phase(
        trial, block, label, stage, seconds
    ):

        nonlocal state

        begin = time.monotonic()

        state = (
            trial, block, label, stage, begin
        )

        offset = len(rows)

        events.append({
            "trial": trial,
            "block": block,
            "condition": label,
            "stage": stage,
            "event": "START",
            "host_elapsed_s": begin-start
        })

        print(
            "\n" + "="*45,
            flush=True
        )

        instruction = (
            "RECOVERY - relax"
            if stage == "RECOVERY"
            else label + " - " + CUES[label]
        )

        print(
            f"{trial:02d}/18 {block} | "
            f"{instruction} ({seconds:.0f}s)",
            flush=True
        )

        try:

            try:

                await asyncio.wait_for(
                    disconnected.wait(),
                    timeout=seconds
                )

                raise ConnectionError(
                    "BLE disconnected"
                )

            except asyncio.TimeoutError:

                if (
                    disconnected.is_set()
                    or not client.is_connected
                ):
                    raise ConnectionError(
                        "BLE disconnected"
                    )

            part = rows[offset:]

            count, maxgap = phase_quality(
                part, seconds
            )

            print(
                f"Valid: {count} | "
                f"Max gap: {maxgap:.3f}s",
                flush=True
            )

            if count == 0 or maxgap > MAX_GAP:

                raise RuntimeError(
                    f"Data interruption in trial "
                    f"{trial}, {stage}"
                )

            if stage == "HOLD":

                f, bins = feature(part)

                if f is None:

                    raise RuntimeError(
                        f"Insufficient time-bin "
                        f"coverage: {bins}/18"
                    )

                trials.append({
                    "trial": trial,
                    "block": block,
                    "condition": label,
                    "feature": f,
                    "valid_packets": count,
                    "occupied_bins": bins,
                    "max_gap_s": maxgap,
                    "prediction": "",
                    "tie": ""
                })

            events.append({
                "trial": trial,
                "block": block,
                "condition": label,
                "stage": stage,
                "event": "END",
                "host_elapsed_s": (
                    time.monotonic()-start
                )
            })

        finally:

            state = None


    async with BleakClient(
        ADDRESS,
        timeout=20,
        disconnected_callback=on_disconnect
    ) as client:

        await client.start_notify(
            UUID, callback
        )

        try:

            print(
                "Connected. Relax. "
                "Warm-up 5 seconds.",
                flush=True
            )

            await asyncio.sleep(5)

            if not warmup or disconnected.is_set():

                raise RuntimeError(
                    "No warm-up data"
                )

            start = time.monotonic()

            for i, (block, label) in enumerate(
                plan, 1
            ):

                if i == 10:

                    print(
                        "\nBLOCK BREAK - "
                        "relax for 15 seconds",
                        flush=True
                    )

                    events.append({
                        "trial": 0,
                        "block": "BREAK",
                        "condition": "REST",
                        "stage": "BREAK",
                        "event": "START",
                        "host_elapsed_s": (
                            time.monotonic()-start
                        )
                    })

                    try:

                        await asyncio.wait_for(
                            disconnected.wait(),
                            timeout=15
                        )

                        raise ConnectionError(
                            "BLE disconnected during break"
                        )

                    except asyncio.TimeoutError:
                        pass

                    events.append({
                        "trial": 0,
                        "block": "BREAK",
                        "condition": "REST",
                        "stage": "BREAK",
                        "event": "END",
                        "host_elapsed_s": (
                            time.monotonic()-start
                        )
                    })

                await phase(
                    i, block, label,
                    "RECOVERY", RECOVERY
                )

                await phase(
                    i, block, label,
                    "HOLD", HOLD
                )

        finally:

            state = None

            if client.is_connected:

                await client.stop_notify(UUID)


# ==========================================
# 08. DATA VISUALISATION
# ==========================================

def plots(
    base, rows, trials, events, matrix, status
):

    import matplotlib.pyplot as plt
    import numpy as np

    # Figure 1: Raw received waveform

    if rows:

        fig, ax = plt.subplots(figsize=(15, 5))

        x, y = [], []
        prev = None

        for r in rows:

            t = r["host_elapsed_s"]

            key = (
                r["trial"], r["stage"]
            )

            if prev and (
                key != prev[1]
                or t-prev[0] > MAX_GAP
            ):

                x.append(t)
                y.append(float("nan"))

            x.append(t)

            y.append(
                r["signal_value"]
                if r["signal_value"] is not None
                else float("nan")
            )

            prev = (t, key)

        ax.plot(x, y, lw=0.7)

        for a, b in zip(events, events[1:]):

            if (
                a["event"] == "START"
                and a["stage"] == "HOLD"
                and b["event"] == "END"
                and a["trial"] == b["trial"]
            ):

                ax.axvspan(
                    a["host_elapsed_s"],
                    b["host_elapsed_s"],
                    alpha=0.12
                )

                ax.text(
                    (
                        a["host_elapsed_s"]
                        + b["host_elapsed_s"]
                    ) / 2,
                    0.99,
                    a["condition"],
                    transform=ax.get_xaxis_transform(),
                    ha="center",
                    va="top",
                    fontsize=7,
                    rotation=90
                )

        ax.set(
            xlabel="Host elapsed time (s)",
            ylabel="Received signal value",
            title=(
                "EXP02 - Gesture separability "
                f"({status})"
            )
        )

        fig.tight_layout()

        fig.savefig(
            str(base)+"_waveform.png",
            dpi=200
        )

        fig.savefig(
            str(base)+"_waveform.pdf"
        )

        plt.close(fig)


    # Figure 2: Gesture feature distribution

    if trials:

        fig, ax = plt.subplots(figsize=(8, 4))

        for j, block in enumerate(
            ("CALIBRATION", "EVALUATION")
        ):

            sel = [
                r for r in trials
                if r["block"] == block
            ]

            ax.scatter(
                [
                    LABELS.index(r["condition"])
                    + (j-0.5)*0.18
                    for r in sel
                ],
                [r["feature"] for r in sel],
                label=block,
                alpha=0.8
            )

        ax.set_xticks(range(3), LABELS)

        ax.set(
            ylabel="Trial median (received units)",
            title="One point per valid HOLD trial"
        )

        ax.legend()
        fig.tight_layout()

        fig.savefig(
            str(base)+"_features.png",
            dpi=200
        )

        fig.savefig(
            str(base)+"_features.pdf"
        )

        plt.close(fig)


    # Figure 3: Confusion matrix

    if matrix is not None:

        fig, ax = plt.subplots(figsize=(5, 4))

        im = ax.imshow(
            np.array(matrix),
            vmin=0,
            vmax=3
        )

        for i in range(3):

            for j in range(3):

                ax.text(
                    j, i,
                    str(matrix[i][j]),
                    ha="center",
                    va="center",
                    color=(
                        "white"
                        if matrix[i][j] < 2
                        else "black"
                    )
                )

        ax.set_xticks(range(3), LABELS)
        ax.set_yticks(range(3), LABELS)

        ax.set(
            xlabel="Predicted",
            ylabel="Cued condition",
            title="Held-out trials (n=9)"
        )

        fig.colorbar(im, ax=ax)
        fig.tight_layout()

        fig.savefig(
            str(base)+"_confusion.png",
            dpi=200
        )

        fig.savefig(
            str(base)+"_confusion.pdf"
        )

        plt.close(fig)


# ==========================================
# 09. SYNTHETIC LOGIC SELF-TEST
# ==========================================

def self_test():

    plan = protocol(42)

    assert len(plan) == 18

    assert phase_quality(
        [{
            "phase_elapsed_s": 0.1,
            "signal_value": 1
        }],
        3
    )[1] > 1

    rows = [
        {
            "phase_elapsed_s": 1.05+i*0.1,
            "signal_value": i
        }
        for i in range(18)
    ]

    assert feature(rows) == (8.5, 18)

    assert feature(rows[:3])[0] is None

    trials = [
        {
            "block": b,
            "condition": c,
            "feature": {
                "REST": 100,
                "OPEN": 500,
                "CLOSE": 1000
            }[c] + i
        }
        for i, (b, c) in enumerate(plan)
    ]

    _, matrix, score = evaluate(trials)

    assert score == 1
    assert sum(map(sum, matrix)) == 9

    print(
        "Synthetic logic self-test passed; "
        "no hardware or human data used."
    )


# ==========================================
# 10. MAIN EXPERIMENT
# ==========================================

def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--session", default="P01"
    )

    parser.add_argument(
        "--seed", type=int, default=42
    )

    parser.add_argument(
        "--self-test", action="store_true"
    )

    args = parser.parse_args()

    if args.self_test:

        self_test()
        return

    print("="*50)
    print("EXPERIMENT 02 - GESTURE SEPARABILITY")
    print("="*50)

    confirmation = input(
        "Confirm approved self-test, "
        "battery-only, no USB, "
        "comfortable posture [yes]: "
    )

    if confirmation.strip().lower() != "yes":

        print("Cancelled")
        return

    OUTPUT.mkdir(
        parents=True,
        exist_ok=True
    )

    name = (
        f"EXP02_SELF01_{args.session}_"
        f"{datetime.now():%Y%m%d_%H%M%S_%f}"
    )

    plan = protocol(args.seed)

    rows, events, trials = [], [], []

    status = "partial"
    error = None
    centers = None
    matrix = None
    balanced = None

    try:

        asyncio.run(
            acquire(
                plan, rows, events, trials
            )
        )

        if len(trials) != 18:

            raise RuntimeError(
                "Incomplete trials"
            )

        centers, matrix, balanced = evaluate(
            trials
        )

        status = "complete"

    except KeyboardInterrupt:

        error = "User stopped"

    except Exception as exc:

        error = str(exc)

    print(
        "\nRelax your hand.",
        "Status:", status,
        "Error:", error,
        flush=True
    )

    base = OUTPUT / f"{name}_{status}"


    # Save original BLE packets

    save_csv(
        Path(str(base)+"_packets.csv"),
        [
            "packet_index",
            "host_elapsed_s",
            "trial",
            "block",
            "condition",
            "stage",
            "phase_elapsed_s",
            "raw_hex",
            "signal_value"
        ],
        rows
    )


    # Save experiment events

    save_csv(
        Path(str(base)+"_events.csv"),
        [
            "trial",
            "block",
            "condition",
            "stage",
            "event",
            "host_elapsed_s"
        ],
        events
    )


    # Save individual trial features

    save_csv(
        Path(str(base)+"_trials.csv"),
        [
            "trial",
            "block",
            "condition",
            "feature",
            "valid_packets",
            "occupied_bins",
            "max_gap_s",
            "prediction",
            "tie"
        ],
        trials
    )


    # Save research metadata

    meta = {
        "status": status,
        "error": error,
        "session": args.session,
        "participant": "SELF01",
        "seed": args.seed,
        "protocol": plan,
        "recovery_s": RECOVERY,
        "hold_s": HOLD,
        "feature_window_s": WINDOW,
        "max_gap_s": MAX_GAP,
        "minimum_occupied_bins": 15,
        "feature": (
            "median of occupied 100ms bin medians"
        ),
        "centers": centers,
        "labels": LABELS,
        "confusion_matrix": matrix,
        "balanced_accuracy": balanced,
        "packet_count": len(rows),
        "valid_trial_count": len(trials),
        "signal_units": (
            "received values; not calibrated voltage"
        ),
        "timebase": (
            "host arrival time, not device sample time"
        ),
        "classification": (
            "offline nearest class median, "
            "fixed after calibration; "
            "ties in label order"
        )
    }

    Path(
        str(base)+"_summary.json"
    ).write_text(
        json.dumps(meta, indent=2),
        encoding="utf-8"
    )


    # Display experimental results

    print("\n" + "="*50)
    print("EXPERIMENT RESULTS")
    print("="*50)

    print(
        "Valid trials:",
        len(trials),
        "/18"
    )

    print("Calibration medians:", centers)

    print("\nConfusion matrix (REST, OPEN, CLOSE):")
    print(matrix)

    print(
        "Balanced accuracy:",
        f"{balanced:.2%}"
        if balanced is not None
        else "not available"
    )

    print("Saved:", base, flush=True)

    plots(
        base,
        rows,
        trials,
        events,
        matrix,
        status
    )


if __name__ == "__main__":
    main()


