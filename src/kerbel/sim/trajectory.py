from __future__ import annotations

from kerbel.math3d.vector import Vector3

DEMO_TRAJECTORY_DURATION = 180.0


class TrajectorySampleError(ValueError):
    pass


def sample_demo_trajectory() -> list[Vector3]:
    return [
        Vector3(0.0, 0.0, 0.0),
        Vector3(5.0, 4.0, 1.0),
        Vector3(9.0, 10.0, 3.0),
        Vector3(12.0, 15.0, 5.0),
        Vector3(10.0, 12.0, 4.0),
        Vector3(6.0, 7.0, 2.0),
        Vector3(12.0, 0.0, 0.0),
        Vector3(16.0, 2.0, 1.0),
        Vector3(22.0, 4.0, 2.0),
        Vector3(30.0, 6.0, 2.0),
        Vector3(40.0, 8.0, 1.0),
        Vector3(52.0, 10.0, 0.0),
        Vector3(58.0, 11.0, 0.0),
        Vector3(62.0, 14.0, 1.0),
        Vector3(64.0, 18.0, 2.5),
        Vector3(63.0, 22.0, 2.0),
        Vector3(60.0, 24.0, 1.0),
        Vector3(56.0, 22.0, 0.0),
    ]


def interpolate_trajectory(points: list[Vector3], progress: float) -> Vector3:
    if not points:
        raise TrajectorySampleError("trajectory must contain at least one point")
    if len(points) == 1:
        return points[0]

    clamped_progress = max(0.0, min(1.0, progress))
    scaled_index = clamped_progress * (len(points) - 1)
    start_index = int(scaled_index)
    end_index = min(start_index + 1, len(points) - 1)
    blend = scaled_index - start_index

    start = points[start_index]
    end = points[end_index]
    return start.scale(1.0 - blend) + end.scale(blend)


def mission_phase_for_progress(progress: float) -> str:
    if progress < 0.12:
        return "launch"
    if progress < 0.35:
        return "parking orbit"
    if progress < 0.7:
        return "trans-lunar coast"
    if progress < 0.88:
        return "lunar capture"
    return "moon orbit"
