"""Sample application service module for thin-skills E2E verification."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class MissionTarget:
    """Simple orbital mission target parameters."""

    name: str
    r1_km: float
    r2_km: float


def compute_summary(target: MissionTarget) -> str:
    """Return a concise summary string for a mission target."""
    return f"{target.name}: {target.r1_km:.0f} km -> {target.r2_km:.0f} km"
