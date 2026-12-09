"""Acquisition interface (skeleton). Concrete BLE/serial/synthetic sources are TBD.

Recordings must be written under data/raw/ only (git-ignored, local-only).
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import Iterator, Protocol


@dataclass(frozen=True)
class Sample:
    seq: int          # packet sequence number
    t_ms: float       # host or device timestamp, milliseconds
    value: float      # single-channel sEMG raw ADC value


class EmgSource(Protocol):
    def samples(self) -> Iterator[Sample]: ...


class SyntheticSource:
    """Placeholder source for pipeline tests. Output is SYNTHETIC; never report as results."""

    def __init__(self, values: list[float], fs_hz: float = 500.0):
        self.values, self.fs_hz = values, fs_hz

    def samples(self) -> Iterator[Sample]:
        for i, v in enumerate(self.values):
            yield Sample(i, i * 1000.0 / self.fs_hz, v)
