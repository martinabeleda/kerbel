from dataclasses import dataclass

from kerbel.sim.clock import SimulationClock
from kerbel.sim.objects import CelestialBody, Spacecraft


@dataclass(slots=True)
class SimulationState:
    clock: SimulationClock
    earth: CelestialBody
    moon: CelestialBody
    spacecraft: Spacecraft
    phase: str
