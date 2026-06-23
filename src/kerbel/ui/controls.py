CONTROL_HELP: dict[str, str] = {
    "q": "quit",
    "space": "pause/resume",
    "+": "increase warp",
    "-": "decrease warp",
    "f": "follow spacecraft",
    "e": "focus Earth",
    "m": "focus Moon",
    "o": "overview camera",
    "r": "reset scenario",
}


def normalize_key(raw: str) -> str:
    if raw == " ":
        return "space"
    return raw.lower()
