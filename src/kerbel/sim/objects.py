from __future__ import annotations

from dataclasses import dataclass, field

from kerbel.math3d.vector import Vector3


@dataclass(slots=True)
class CelestialBody:
    name: str
    position: Vector3
    radius: float
    glyph: str


@dataclass(slots=True)
class Spacecraft:
    name: str
    position: Vector3
    velocity: Vector3
    glyph: str
    mission_phase: str
    trail: list[Vector3] = field(default_factory=list)
