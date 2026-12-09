"""AAC gateway skeleton: maps recognition states to MuscleTalk-AAC input-protocol commands.

Protocol reference: MuscleTalk-AAC shared/input-protocol.json (v0.2.0). Transport
(USB serial / BLE / local bridge) is TBD; this module only defines the mapping.
"""
from __future__ import annotations
from software.classification.threshold import State

# Binary scan mode: activation (CLENCH/SWITCH) -> SELECT; rest -> IDLE.
BINARY_SCAN = {State.TRUE: "SELECT", State.IDLE: "IDLE"}


def to_command(state: State, mapping: dict = BINARY_SCAN) -> str | None:
    """Return an AAC command, or None (emit nothing) for REJECT/unmapped states."""
    return mapping.get(state)
