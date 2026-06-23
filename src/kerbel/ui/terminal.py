from __future__ import annotations

import select
import sys
import termios
import tty
from collections.abc import Iterator
from contextlib import contextmanager


def is_interactive_terminal() -> bool:
    return sys.stdin.isatty() and sys.stdout.isatty()


@contextmanager
def terminal_session() -> Iterator[None]:
    if not is_interactive_terminal():
        yield
        return

    stream = sys.stdin
    original_attrs = termios.tcgetattr(stream.fileno())
    try:
        tty.setcbreak(stream.fileno())
        sys.stdout.write("\x1b[?1049h\x1b[?25l")
        sys.stdout.flush()
        yield
    finally:
        termios.tcsetattr(stream.fileno(), termios.TCSADRAIN, original_attrs)
        sys.stdout.write("\x1b[?25h\x1b[?1049l")
        sys.stdout.flush()


def read_key() -> str | None:
    if not is_interactive_terminal():
        return None

    readable, _, _ = select.select([sys.stdin], [], [], 0.0)
    if not readable:
        return None
    return sys.stdin.read(1)


def draw_frame(frame: str) -> None:
    if is_interactive_terminal():
        sys.stdout.write("\x1b[H\x1b[2J")
    sys.stdout.write(frame)
    if is_interactive_terminal():
        sys.stdout.flush()
