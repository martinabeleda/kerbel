# Kerbel

A terminal ASCII space visualizer written in Python.

## Goals
- render a simplified 3D Earth-Moon scene in the terminal
- play back a hard-coded Earth-to-Moon mission
- support time warp, pause, and camera follow/focus modes
- stay lightweight and ready for future physics upgrades

## Tooling
- package management: `uv`
- linting: `ruff check`
- formatting: `ruff format`

## Development status
Project scaffold and implementation plan are in place.

See:
- `PROJECT_PLAN.md`

## Run
```bash
uv run kerbel
```

## Lint and format
```bash
uv run ruff check .
uv run ruff format .
```
