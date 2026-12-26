"""Sample CLI entrypoint referencing mission helpers."""

from __future__ import annotations

from src.mission import MissionTarget, compute_summary


def main() -> str:
    """Build and format the default mission summary."""
    target = MissionTarget(name="LEO-Raise", r1_km=6778.0, r2_km=7000.0)
    return compute_summary(target)


if __name__ == "__main__":
    print(main())
