import shutil

from kerbel.render.buffer import FrameBuffer
from kerbel.render.camera import Camera
from kerbel.render.projection import project_point
from kerbel.sim.state import SimulationState


class AsciiRenderer:
    def render(
        self,
        state: SimulationState,
        camera: Camera,
        *,
        hud_lines: list[str] | None = None,
    ) -> str:
        terminal_size = shutil.get_terminal_size((100, 30))
        buffer = FrameBuffer(width=terminal_size.columns, height=terminal_size.lines)

        for point in state.spacecraft.trail:
            projected = project_point(point, camera, buffer.width, buffer.height)
            if projected is None:
                continue
            x, y = projected
            buffer.draw_glyph(x, y, ".")

        for body in (state.earth, state.moon):
            projected = project_point(body.position, camera, buffer.width, buffer.height)
            if projected is None:
                continue
            x, y = projected
            buffer.draw_glyph(x, y, body.glyph)
            buffer.draw_text(x + 2, y, body.name)

        craft_projected = project_point(
            state.spacecraft.position,
            camera,
            buffer.width,
            buffer.height,
        )
        if craft_projected is not None:
            craft_x, craft_y = craft_projected
            buffer.draw_glyph(craft_x, craft_y, state.spacecraft.glyph)
            buffer.draw_text(craft_x + 2, craft_y, state.spacecraft.name)

        for row, line in enumerate(hud_lines or []):
            buffer.draw_text(0, row, line)

        return buffer.render()
