from kerbel.render.camera import Camera
from kerbel.sim.state import SimulationState
from kerbel.ui.controls import CONTROL_HELP


def build_hud_lines(state: SimulationState, camera: Camera) -> list[str]:
    status = "paused" if state.clock.paused else "running"
    status_line = (
        f"phase={state.phase}  sim_time={state.clock.sim_time:6.1f}s  "
        f"warp={state.clock.time_scale:4.1f}x  status={status}"
    )
    controls_line = "controls: " + ", ".join(
        f"{key}={action}" for key, action in CONTROL_HELP.items()
    )
    return [
        "Kerbel :: terminal mission visualizer",
        status_line,
        f"camera={camera.mode}  craft={state.spacecraft.name}",
        controls_line,
    ]
