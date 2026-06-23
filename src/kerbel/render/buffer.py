class FrameBuffer:
    def __init__(self, width: int, height: int) -> None:
        self.width = width
        self.height = height
        self._rows = [[" " for _ in range(width)] for _ in range(height)]

    def draw_glyph(self, x: int, y: int, glyph: str) -> None:
        if 0 <= x < self.width and 0 <= y < self.height:
            self._rows[y][x] = glyph[:1]

    def draw_text(self, x: int, y: int, text: str) -> None:
        if not 0 <= y < self.height:
            return
        for index, char in enumerate(text):
            draw_x = x + index
            if 0 <= draw_x < self.width:
                self._rows[y][draw_x] = char

    def render(self) -> str:
        return "\n".join("".join(row) for row in self._rows)
