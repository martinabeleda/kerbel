from kerbel.math3d.vector import Vector3
from kerbel.sim.clock import SimulationClock
from kerbel.sim.objects import CelestialBody, Spacecraft
from kerbel.sim.state import SimulationState
from kerbel.sim.trajectory import mission_phase_for_progress, sample_demo_trajectory


def create_demo_scenario() -> SimulationState:
    trajectory = sample_demo_trajectory()
    initial_position = trajectory[0]
    initial_phase = mission_phase_for_progress(0.0)
    earth = CelestialBody(name="Earth", position=Vector3.zero(), radius=6.0, glyph="O")
    moon = CelestialBody(name="Moon", position=Vector3(60.0, 12.0, 0.0), radius=2.0, glyph="o")
    spacecraft = Spacecraft(
        name="Kerbel I",
        position=initial_position,
        velocity=Vector3.zero(),
        glyph="*",
        mission_phase=initial_phase,
        trail=[initial_position],
    )
    return SimulationState(
        clock=SimulationClock(),
        earth=earth,
        moon=moon,
        spacecraft=spacecraft,
        phase=initial_phase,
    )
