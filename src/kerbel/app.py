from __future__ import annotations

import math
import time

from kerbel.math3d.vector import Vector3
from kerbel.render.ascii_renderer import AsciiRenderer
from kerbel.render.camera import (
    EARTH_OFFSET,
    FOLLOW_OFFSET,
    MOON_OFFSET,
    OVERVIEW_OFFSET,
    OVERVIEW_TARGET,
    Camera,
)
from kerbel.sim.scenario import create_demo_scenario
from kerbel.sim.trajectory import (
    DEMO_TRAJECTORY_DURATION,
    interpolate_trajectory,
    mission_phase_for_progress,
    sample_demo_trajectory,
)
from kerbel.ui.controls import normalize_key
from kerbel.ui.hud import build_hud_lines
from kerbel.ui.terminal import (
    draw_frame,
    is_interactive_terminal,
    read_key,
    terminal_session,
)

FRAME_RATE = 20.0
MAX_TRAIL_POINTS = 240
MOON_ORBIT_RADIUS = 62.0
MOON_ORBIT_PERIOD = 240.0


class KerbelApp:
    def __init__(self) -> None:
        self.trajectory = sample_demo_trajectory()
        self.reset()
        self.renderer = AsciiRenderer()

    def reset(self) -> None:
        self.state = create_demo_scenario()
        self.camera = Camera.default_overview()

    def update(self, delta_time: float) -> None:
        if self.state.clock.paused:
            return

        self.state.clock.sim_time += delta_time * self.state.clock.time_scale
        progress = min(self.state.clock.sim_time / DEMO_TRAJECTORY_DURATION, 1.0)

        self.state.phase = mission_phase_for_progress(progress)
        self.state.spacecraft.mission_phase = self.state.phase
        self.state.spacecraft.position = interpolate_trajectory(self.trajectory, progress)
        self.state.spacecraft.trail.append(self.state.spacecraft.position)
        self.state.spacecraft.trail = self.state.spacecraft.trail[-MAX_TRAIL_POINTS:]
        self.state.moon.position = self._moon_position(self.state.clock.sim_time)

        self._update_camera()

    def _moon_position(self, sim_time: float) -> Vector3:
        angle = (sim_time / MOON_ORBIT_PERIOD) * (2.0 * math.pi)
        return Vector3(
            MOON_ORBIT_RADIUS * math.cos(angle),
            12.0 + (MOON_ORBIT_RADIUS * 0.2 * math.sin(angle)),
            MOON_ORBIT_RADIUS * 0.15 * math.sin(angle * 0.5),
        )

    def _update_camera(self) -> None:
        if self.camera.mode == "follow":
            self.camera.target = self.state.spacecraft.position
            self.camera.position = self.camera.target + FOLLOW_OFFSET
            self.camera.distance = FOLLOW_OFFSET.length()
        elif self.camera.mode == "earth":
            self.camera.target = self.state.earth.position
            self.camera.position = self.camera.target + EARTH_OFFSET
            self.camera.distance = EARTH_OFFSET.length()
        elif self.camera.mode == "moon":
            self.camera.target = self.state.moon.position
            self.camera.position = self.camera.target + MOON_OFFSET
            self.camera.distance = MOON_OFFSET.length()
        else:
            self.camera.target = OVERVIEW_TARGET
            self.camera.position = self.camera.target + OVERVIEW_OFFSET
            self.camera.distance = OVERVIEW_OFFSET.length()

    def handle_key(self, key: str) -> bool:
        normalized = normalize_key(key)
        if normalized == "q":
            return False
        if normalized == "space":
            self.state.clock.paused = not self.state.clock.paused
        elif normalized == "+":
            self.state.clock.time_scale = min(self.state.clock.time_scale * 2.0, 64.0)
        elif normalized == "-":
            self.state.clock.time_scale = max(self.state.clock.time_scale / 2.0, 0.25)
        elif normalized == "r":
            self.reset()
        elif normalized == "f":
            self.camera.mode = "follow"
        elif normalized == "e":
            self.camera.mode = "earth"
        elif normalized == "m":
            self.camera.mode = "moon"
        elif normalized == "o":
            self.camera.mode = "overview"

        self._update_camera()
        return True

    def render_frame(self) -> str:
        hud_lines = build_hud_lines(self.state, self.camera)
        return self.renderer.render(self.state, self.camera, hud_lines=hud_lines)

    def run(self) -> None:
        if not is_interactive_terminal():
            print(self.render_frame())
            return

        frame_duration = 1.0 / FRAME_RATE
        previous_time = time.monotonic()

        with terminal_session():
            running = True
            while running:
                current_time = time.monotonic()
                delta_time = current_time - previous_time
                previous_time = current_time

                key = read_key()
                if key is not None:
                    running = self.handle_key(key)

                self.update(delta_time)
                draw_frame(self.render_frame())
                elapsed = time.monotonic() - current_time
                time.sleep(max(0.0, frame_duration - elapsed))


def run_app() -> None:
    KerbelApp().run()
