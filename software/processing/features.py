"""Processing skeleton: windowing and envelope features. Algorithms TBD after pilot."""
from __future__ import annotations
from typing import Sequence


def windows(x: Sequence[float], size: int, step: int):
    for i in range(0, len(x) - size + 1, step):
        yield x[i:i + size]


def rms(w: Sequence[float]) -> float:
    if not w:
        raise ValueError("empty window")
    m = sum(w) / len(w)  # remove DC offset
    return (sum((v - m) ** 2 for v in w) / len(w)) ** 0.5
