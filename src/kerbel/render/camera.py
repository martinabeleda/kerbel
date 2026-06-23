from __future__ import annotations

from dataclasses import dataclass

from kerbel.math3d.vector import Vector3

OVERVIEW_TARGET = Vector3(20.0, 0.0, 0.0)
OVERVIEW_OFFSET = Vector3(-140.0, 70.0, 90.0)
EARTH_OFFSET = Vector3(-55.0, 20.0, 38.0)
MOON_OFFSET = Vector3(-28.0, 12.0, 20.0)
FOLLOW_OFFSET = Vector3(-24.0, 10.0, 16.0)


@dataclass(slots=True)
class Camera:
    position: Vector3
    target: Vector3
    up: Vector3
    mode: str
    distance: float

    @classmethod
    def default_overview(cls) -> Camera:
        target = OVERVIEW_TARGET
        position = target + OVERVIEW_OFFSET
        return cls(
            position=position,
            target=target,
            up=Vector3(0.0, 1.0, 0.0),
            mode="overview",
            distance=OVERVIEW_OFFSET.length(),
        )
