from dataclasses import dataclass


@dataclass(slots=True)
class SimulationClock:
    sim_time: float = 0.0
    time_scale: float = 1.0
    paused: bool = False
