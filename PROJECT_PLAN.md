# Kerbel Project Plan

## Goal
Build a terminal ASCII space visualizer in Python, managed with `uv`, with `ruff` for linting and formatting.

Initial scope:
- visualize a simplified 3D Earth-Moon system in the terminal
- animate a hard-coded mission from Earth launch / parking orbit to lunar transfer and Moon orbit
- support time acceleration and camera follow modes
- keep the architecture ready for future real orbital mechanics

---

## First milestone
Create a convincing interactive playback, not a physically accurate simulator.

This first version should:
- run in the terminal
- render Earth, Moon, and a spacecraft
- project 3D positions into a 2D ASCII display
- animate a predefined Earth-to-Moon mission
- allow pause/resume, speed changes, and camera focus/follow

---

## Architecture

### 1. Simulation state
Responsible for the world model.

Includes:
- simulation clock
- current time scale / warp factor
- celestial bodies
- spacecraft state
- mission phase
- trail/history points

Key idea:
This layer stores data, but does not render it.

### 2. Trajectory provider
Responsible for spacecraft motion.

For v1, this should be a scripted mission profile rather than full orbital physics.

Mission phases:
- Earth ascent or immediate parking orbit start
- parking orbit
- translunar injection
- transfer coast
- lunar capture
- Moon orbit

Implementation options:
- piecewise position functions
- pre-sampled 3D path points

Recommended for v1:
- sampled or piecewise hard-coded path

### 3. World motion model
Responsible for non-spacecraft object movement.

For v1:
- Earth fixed at origin
- Moon either:
  - fixed in a useful display position, or
  - moving on a simple circular orbit in one plane

Recommended for v1:
- simple circular Moon orbit

### 4. Camera and projection
Responsible for viewing a 3D scene in a 2D terminal.

Includes:
- camera position
- camera target
- follow/focus modes
- zoom or distance
- perspective projection
- mapping projected coordinates to terminal columns/rows

### 5. ASCII renderer
Responsible for drawing the frame.

Includes:
- off-screen character buffer
- clearing and redrawing frames
- drawing bodies, spacecraft, trails, labels, and HUD
- simple depth ordering

Suggested glyphs:
- Earth: `O`
- Moon: `o`
- spacecraft: `*`
- trail: `.`
- stars/background: optional

### 6. App loop and controls
Responsible for orchestration.

Includes:
- main update/render loop
- terminal setup/teardown
- non-blocking keyboard input
- pause/resume
- time warp changes
- camera switching
- reset scenario

---

## Recommended project structure

```text
kerbel/
  pyproject.toml
  README.md
  PROJECT_PLAN.md
  src/kerbel/
    __init__.py
    main.py
    app.py
    math3d/
      __init__.py
      vector.py
    sim/
      __init__.py
      state.py
      objects.py
      clock.py
      trajectory.py
      scenario.py
    render/
      __init__.py
      camera.py
      projection.py
      buffer.py
      ascii_renderer.py
    ui/
      __init__.py
      controls.py
      hud.py
```

---

## Core data types

### `Vector3`
Used for:
- positions
- velocities
- camera transforms
- projection math

Operations needed:
- add/subtract
- scale
- dot product
- cross product
- length/normalize

### `CelestialBody`
Fields:
- `name`
- `position`
- `radius`
- `glyph`

Optional later:
- mass
- color
- orbit parameters

### `Spacecraft`
Fields:
- `name`
- `position`
- `velocity`
- `glyph`
- `trail`
- `mission_phase`

### `SimulationClock`
Fields:
- `sim_time`
- `time_scale`
- `paused`

### `SimulationState`
Fields:
- `clock`
- `earth`
- `moon`
- `spacecraft`
- `phase`

### `Camera`
Fields:
- `position`
- `target`
- `up`
- `mode`
- `distance`

Modes:
- fixed overview
- follow spacecraft
- focus Earth
- focus Moon

---

## Rendering approach

### Initial rendering strategy
Keep rendering simple and readable.

First pass:
- draw each object as a single glyph
- draw trail from previous spacecraft positions
- optionally draw sampled orbit/trajectory points
- show HUD text at top or bottom

### Projection
Use a simple perspective projection:
1. transform world coordinates into camera space
2. reject points behind the camera
3. divide by depth for perspective
4. map to terminal coordinates

### Depth handling
For v1:
- simple painter's algorithm or z-buffer-like comparison per character cell
- optional depth-based glyph changes later

---

## Controls

Initial controls:
- `q`: quit
- `space`: pause/resume
- `+`: increase warp
- `-`: decrease warp
- `f`: follow spacecraft
- `e`: focus Earth
- `m`: focus Moon
- `r`: reset scenario

Possible later controls:
- arrow keys: rotate camera
- `w` / `s`: zoom in/out
- `t`: toggle trail
- `o`: toggle orbit guides

---

## Development phases

### Phase 1: Project scaffold
Set up:
- `uv` project
- `src` layout
- `ruff` configuration
- executable entrypoint

Deliverables:
- `pyproject.toml`
- package skeleton
- basic `python -m kerbel` or script entrypoint

### Phase 2: Static terminal renderer
Build:
- frame buffer
- terminal clear/redraw support
- static scene rendering

Deliverables:
- Earth, Moon, spacecraft drawn without animation

### Phase 3: 3D math and camera
Build:
- `Vector3`
- camera transform
- perspective projection

Deliverables:
- 3D world points correctly mapped to terminal positions

### Phase 4: Scripted mission playback
Build:
- hard-coded Earth-to-Moon trajectory
- mission phase switching
- time stepping
- trail history

Deliverables:
- animated transfer from Earth to Moon orbit

### Phase 5: Interaction
Build:
- keyboard input
- pause/resume
- time warp controls
- focus/follow camera modes

Deliverables:
- interactive playback in terminal

### Phase 6: Polish
Build:
- HUD with sim time, warp, phase
- orbit guides
- better camera defaults
- stars/background texture
- improved glyph choices

Deliverables:
- pleasant usable demo

---

## Implementation notes

### Physics scope for v1
Do not start with full n-body simulation.

Avoid initially:
- gravity integration
- realistic burns
- atmospheric ascent modeling
- collision/landing mechanics

Instead:
- script a mission path that looks believable
- structure interfaces so the path generator can later be replaced with real orbital mechanics

### Recommended mission simplification
A good v1 scenario:
- spacecraft starts near Earth
- climbs or is already in parking orbit
- performs translunar transfer
- coasts toward Moon
- enters a simple Moon orbit

If launch visualization is desired, fake it with a short ascent segment before parking orbit.

### Terminal technology
Prefer minimal dependencies first.

Use:
- ANSI escape sequences for screen control
- Python standard library for timing and input

Optional alternative:
- `curses`

Recommendation:
- start with ANSI + manual frame buffer

---

## Tooling plan

### Package management
Use `uv`.

### Linting and formatting
Use `ruff` for:
- `ruff check`
- `ruff format`

Suggested later additions:
- `pytest`
- `mypy`

But not required for the first implementation pass.

---

## File-by-file responsibilities

### `src/kerbel/main.py`
CLI entrypoint that launches the app.

### `src/kerbel/app.py`
Top-level application loop coordinating input, simulation updates, and rendering.

### `src/kerbel/math3d/vector.py`
3D vector type and operations.

### `src/kerbel/sim/objects.py`
Dataclasses for celestial bodies and spacecraft.

### `src/kerbel/sim/clock.py`
Simulation clock and time-scale logic.

### `src/kerbel/sim/state.py`
Aggregate simulation state.

### `src/kerbel/sim/trajectory.py`
Hard-coded mission path generation and phase lookups.

### `src/kerbel/sim/scenario.py`
Initial Earth-Moon scenario construction.

### `src/kerbel/render/camera.py`
Camera state and follow/focus behavior.

### `src/kerbel/render/projection.py`
3D to 2D projection functions.

### `src/kerbel/render/buffer.py`
Character buffer and optional depth buffer.

### `src/kerbel/render/ascii_renderer.py`
Scene drawing logic.

### `src/kerbel/ui/controls.py`
Keyboard input mapping.

### `src/kerbel/ui/hud.py`
HUD string construction.

---

## Definition of done for v1

The first approved implementation should be considered done when:
- the project is set up with `uv`
- `ruff` is configured and passes
- the app runs in the terminal
- Earth, Moon, and spacecraft are rendered in a 3D-projected ASCII scene
- the spacecraft follows a hard-coded Earth-to-Moon mission path
- the user can pause, speed up, slow down, and switch camera focus/follow
- a HUD shows sim time, warp, and mission phase

---

## Recommended next step
After approving this plan:
1. initialize the `uv` project in `kerbel/`
2. configure `ruff`
3. create the source tree and placeholder modules
4. implement the static renderer and camera before mission playback
