"""Recompute the EXP02 numbers reported in results/tables from the trial table.

The trial table is P001's own trial-level data (D007), transcribed from
EXP02_SELF01_P01_20261204_015841_715330_complete_trials.csv via handoff v1.0.0.
"""
import csv
import statistics as st
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "results" / "tables"
LABELS = ("REST", "OPEN", "CLOSE")


def load():
    return list(csv.DictReader((ROOT / "EXP02_P001_trials.csv").open(encoding="utf-8")))


def summary(method):
    rows = csv.DictReader((ROOT / "pre-pilot-summary.csv").open(encoding="utf-8"))
    return next(r for r in rows if r["method"].startswith(method))


def test_design_balanced_and_complete():
    rows = load()
    assert len(rows) == 18
    for block in ("CALIBRATION", "EVALUATION"):
        assert sorted(r["cued_condition"] for r in rows if r["block"] == block) == sorted(LABELS * 3)
    assert sum(int(r["valid_hold_packets"]) for r in rows) == 41966


def test_three_class_predictions_and_ba_reproduce():
    rows = load()
    cal = [r for r in rows if r["block"] == "CALIBRATION"]
    ev = [r for r in rows if r["block"] == "EVALUATION"]
    centre = {lab: st.median(float(r["feature"]) for r in cal if r["cued_condition"] == lab) for lab in LABELS}
    pred = [min(LABELS, key=lambda lab: (abs(float(r["feature"]) - centre[lab]), LABELS.index(lab))) for r in ev]
    assert pred == [r["prediction"] for r in ev]
    recall = [sum(p == lab for p, r in zip(pred, ev) if r["cued_condition"] == lab) / 3 for lab in LABELS]
    assert recall == [2 / 3, 0.0, 1.0]
    assert round(sum(recall) / 3, 4) == float(summary("3-class")["balanced_accuracy"])


def test_post_hoc_binary_reproduces():
    ev = [r for r in load() if r["block"] == "EVALUATION"]

    def active(lab):
        return lab != "REST"

    tp = sum(active(r["prediction"]) and active(r["cued_condition"]) for r in ev)
    tn = sum(not active(r["prediction"]) and not active(r["cued_condition"]) for r in ev)
    s = summary("post hoc")
    assert (round(tp / 6, 4), round(tn / 3, 4)) == (float(s["sensitivity"]), float(s["specificity"]))
    assert round((tp / 6 + tn / 3) / 2, 4) == float(s["balanced_accuracy"])
