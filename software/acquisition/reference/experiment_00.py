import asyncio
import time
import csv
import math
from pathlib import Path
from datetime import datetime

import matplotlib.pyplot as plt
from bleak import BleakClient


# ==========================================
# 01. Experiment configuration
# ==========================================

ADDRESS = "XX:XX:XX:XX:XX:XX"  # TODO: set local device address (do not commit)
UUID = "f3a56edf-8f1e-4533-93bf-5601b2e91308"

EXPERIMENT = "Experiment_00"
PARTICIPANT = "SELF01"
SESSION = "P01"
TRIAL = "T004"

PHASE_DURATION = 5

PROTOCOL = [
    "REST",
    "ACTIVATION",
    "REST",
    "ACTIVATION",
    "REST",
    "ACTIVATION"
]

OUTPUT = Path(r"data/raw/experiment_00")
OUTPUT.mkdir(parents=True, exist_ok=True)

stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
filename = f"EXP00_{PARTICIPANT}_{SESSION}_{TRIAL}_{stamp}"

rows = []
events = []

start_time = None
current_phase = None
current_phase_id = 0
warmup_packets = 0
completed = False


# ==========================================
# 02. BLE data acquisition
# ==========================================

def callback(sender, data):
    global warmup_packets

    received_at = time.monotonic()

    if current_phase is None:
        warmup_packets += 1
        return

    elapsed = received_at - start_time
    raw = bytes(data)

    try:
        value = float(raw.decode("ascii").strip())

        if not math.isfinite(value):
            value = None

    except (ValueError, UnicodeError):
        value = None

    rows.append([
        len(rows) + 1,
        elapsed,
        PARTICIPANT,
        SESSION,
        TRIAL,
        current_phase_id,
        current_phase,
        raw.hex(),
        value
    ])


# ==========================================
# 03. Automated experimental protocol
# ==========================================

async def main():
    global start_time
    global current_phase
    global current_phase_id
    global completed

    disconnected = asyncio.Event()

    def on_disconnect(client):
        disconnected.set()

    print("=" * 50)
    print("EXPERIMENT 00 - sEMG SIGNAL VALIDATION")
    print("=" * 50)

    print("Connecting to MyoWare...")

    async with BleakClient(
        ADDRESS,
        timeout=20,
        disconnected_callback=on_disconnect
    ) as client:

        print("Connected:", client.is_connected)

        await client.start_notify(UUID, callback)

        try:
            print("\nPrepare your arm.")
            print("Keep your forearm supported.")
            print("Starting in 3 seconds...", flush=True)

            await asyncio.sleep(3)

            if disconnected.is_set():
                raise ConnectionError("BLE disconnected.")

            if warmup_packets == 0:
                raise RuntimeError("No BLE notifications received.")

            start_time = time.monotonic()

            for i, phase in enumerate(PROTOCOL):

                current_phase_id = i + 1
                current_phase = phase

                cue_time = time.monotonic() - start_time

                events.append([
                    current_phase_id,
                    cue_time,
                    phase
                ])

                print("\n" + "-" * 40)

                if phase == "REST":
                    print("REST - Relax your hand")
                else:
                    print("ACTIVATION - Gently close your hand")

                print(
                    f"Phase {i + 1}/6 | Hold for 5 seconds",
                    flush=True
                )

                try:
                    await asyncio.wait_for(
                        disconnected.wait(),
                        timeout=PHASE_DURATION
                    )

                    raise ConnectionError("BLE disconnected.")

                except asyncio.TimeoutError:
                    pass

            completed = True

        finally:
            current_phase = None

            if start_time is not None:
                events.append([
                    0,
                    time.monotonic() - start_time,
                    "END" if completed else "ABORT"
                ])

            if client.is_connected:
                await client.stop_notify(UUID)

    print("\nExperiment completed.")
    print("Relax your hand.")


# ==========================================
# 04. Run acquisition
# ==========================================

try:
    asyncio.run(main())

except KeyboardInterrupt:
    print("\nExperiment stopped by user.")

except Exception as error:
    print("\nAcquisition error:", error)


# ==========================================
# 05. Export original received data
# ==========================================

status = "complete" if completed else "partial"

csv_path = OUTPUT / f"{filename}_{status}.csv"

with csv_path.open("w", newline="", encoding="utf-8") as f:

    writer = csv.writer(f)

    writer.writerow([
        "packet_index",
        "host_elapsed_s",
        "participant",
        "session",
        "trial",
        "phase_id",
        "condition",
        "raw_hex",
        "signal_value"
    ])

    writer.writerows(rows)

events_path = OUTPUT / f"{filename}_events.csv"

with events_path.open("w", newline="", encoding="utf-8") as f:

    writer = csv.writer(f)

    writer.writerow([
        "phase_id",
        "host_elapsed_s",
        "event"
    ])

    writer.writerows(events)


# ==========================================
# 06. Basic signal quality report
# ==========================================

valid = [r for r in rows if r[8] is not None]

print("\n" + "=" * 50)
print("ACQUISITION REPORT")
print("=" * 50)

print("Trial status:", status)
print("Total packets:", len(rows))
print("Valid packets:", len(valid))
print("Invalid packets:", len(rows) - len(valid))

if len(rows) > 1:

    elapsed = rows[-1][1] - rows[0][1]

    if elapsed > 0:
        rate = (len(rows) - 1) / elapsed
        print(f"Notification rate: {rate:.2f} Hz")

for condition in ["REST", "ACTIVATION"]:

    values = [
        r[8] for r in valid
        if r[6] == condition
    ]

    if values:
        print(f"\n{condition}")
        print("Samples:", len(values))
        print(f"Mean: {sum(values) / len(values):.2f}")
        print(f"Minimum: {min(values):.2f}")
        print(f"Maximum: {max(values):.2f}")

print("\nCSV saved:", csv_path)
print("Event log:", events_path)


# ==========================================
# 07. Generate experimental waveform
# ==========================================

if valid:

    fig, ax = plt.subplots(figsize=(13, 5))

    # Preserve invalid readings as gaps.
    times = [r[1] for r in rows]

    values = [
        r[8] if r[8] is not None else float("nan")
        for r in rows
    ]

    # Experimental condition backgrounds
    for i in range(len(events) - 1):

        phase_id, phase_start, condition = events[i]
        phase_end = events[i + 1][1]

        if condition == "REST":
            color = "#E5E5E5"
        elif condition == "ACTIVATION":
            color = "#A8D5BA"
        else:
            continue

        ax.axvspan(
            phase_start,
            phase_end,
            color=color,
            alpha=0.4
        )

        ax.axvline(
            phase_start,
            color="gray",
            linestyle="--",
            linewidth=0.7
        )

        ax.text(
            (phase_start + phase_end) / 2,
            0.96,
            condition,
            transform=ax.get_xaxis_transform(),
            ha="center",
            va="top",
            fontsize=9
        )

    # Original signal values
    ax.plot(
        times,
        values,
        color="#245C78",
        linewidth=0.8,
        label="Received signal"
    )

    ax.set_xlabel("Host elapsed time (seconds)")
    ax.set_ylabel("Received signal value")

    ax.set_title(
        "Experiment 00 - Rest vs Activation "
        f"({status})"
    )

    ax.grid(alpha=0.15)
    ax.legend(loc="upper right")
    ax.margins(y=0.15)

    fig.tight_layout()

    png_path = OUTPUT / f"{filename}_{status}.png"
    pdf_path = OUTPUT / f"{filename}_{status}.pdf"

    fig.savefig(png_path, dpi=300)
    fig.savefig(pdf_path)

    print("PNG saved:", png_path)
    print("PDF saved:", pdf_path)

    plt.show()

else:
    print("No valid signal data available for plotting.")






