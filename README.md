<div align="center">

[![简体中文](https://img.shields.io/badge/简体中文-切换到中文版-blue?style=for-the-badge)](README_zh-CN.md)

</div>

# CubingArc (魔方轨迹) — 3D Rubik's Cube Simulator

CubingArc (魔方轨迹) is a Three.js-based 3D Rubik's Cube simulator that runs entirely in the frontend — no build tools or backend services required.

## Features

- **3D Rubik's Cube** — A complete 3×3×3 cube with black borders and authentic colors
- **Drag to rotate the view** — Left-click and drag to orbit, scroll to zoom
- **Drag faces directly** — Click and drag on any face to turn it
- **Manual face turns** — Click buttons or use the keyboard to turn any face
- **Auto scramble** — Randomly scramble N moves (adjustable)
- **Auto solve** — Built-in layer-by-layer solver that solves any legal state (~190 moves, animated)
- **Whole-cube rotation** — Like a real person regripping, rotate the whole cube 90° around x / y / z to see any side
- **Keyboard shortcuts** — Full control without leaving the keyboard
- **Layer-by-layer tutorial mode** — 7 stages, 15 interactive LBL lessons: step guidance, focus masks, single-step/auto demos, undo on mistakes, progress saving; the sidebar uses a HUD tactical-console style
- **Trilingual UI** — Simplified Chinese / Traditional Chinese / English, switchable from the dropdown on the right of the top mode bar (your choice is remembered)

## Live Demo

Open your browser and visit https://chrisliu666.github.io/CubingArc/

## Local Quick Start

Make sure [Node.js](https://nodejs.org/) or [Python 3](https://www.python.org/) is installed, then clone or download this project:

```bash
# Option 1: Python
python -m http.server 8000

# Option 2: Node.js
npx serve .

# Option 3: VS Code Live Server extension
# Right-click index.html → Open with Live Server
```

Open your browser and visit `http://localhost:8000`.


> **Note:** Because the project uses JavaScript ES Modules, you cannot simply double-click `index.html` to open it. Some browsers block module loading under CORS rules when opened via `file://`, so always serve it over HTTP.

## Controls

### Drag faces directly

Click and drag directly on a cube face to turn it — more intuitive than anything else. Once the drag passes a threshold, the direction (clockwise / counter-clockwise) is recognized automatically and the turn is executed; dragging a half circle (180°) in one gesture equals F2 / U2 / R2.

The cursor becomes a **hand** when hovering over the cube and a **grabbing** cursor while dragging.

### View control

| Action | How |
|---|---|
| Rotate view | Left-click and drag |
| Zoom | Mouse wheel |

### Keyboard shortcuts

| Key | Action |
|---|---|
| `R` / `r` | Right face clockwise / counter-clockwise |
| `L` / `l` | Left face clockwise / counter-clockwise |
| `U` / `u` | Upper face clockwise / counter-clockwise |
| `D` / `d` | Down face clockwise / counter-clockwise |
| `F` / `f` | Front face clockwise / counter-clockwise |
| `B` / `b` | Back face clockwise / counter-clockwise |
| `x` / `X` | Whole-cube rotation around the x axis (same as R / R'); `y` and `z` likewise |
| `s` | Scramble (free mode only) |
| `Enter` | Solve (free mode only) — `z` is reserved for whole-cube rotation |
| `0` | Reset view (restore the standard orientation and framing of the current lesson) |
| `Esc` | Skip remaining animations |

Uppercase letters mean clockwise (standard cube notation, matching the like-named buttons); lowercase letters mean counter-clockwise (viewed from outside that face toward the center).

### Whole-cube rotation (regrip)

When a real person works through the layer-by-layer method, they keep regripping the cube to bring the layer they're working on into view. The cube can do the same:

- The `x` / `x'` / `y` / `y'` / `z` / `z'` buttons on the second row of the control panel
- Keyboard `x` / `y` / `z` (same direction as R / U / F); hold Shift for the opposite direction

Whole-cube rotation only changes the viewing angle — it never touches the cube state, so lesson checks and focus masks are unaffected.
Note that the face buttons always refer to "the cube's own faces": after flipping the cube over, `R` still turns the physical right face —
just like real cube notation (the R in an algorithm is that face).

### Buttons

The control panel at the bottom of the screen:

- **Face buttons (R / R' / L / L' etc.)** — turn individual faces
- **Whole-cube rotation buttons (x / x' / y / y' / z / z')** — regrip for a better view; does not change the cube state
- **Scramble steps input** — set the number of scramble moves (5–100)
- **Scramble** — randomly scramble the cube
- **Solve** — restore the cube in reverse order
- **Reset** — instantly reset to the initial state

## Multi-language

The language dropdown on the right of the top mode bar switches between **Simplified Chinese / Traditional Chinese / English**. The entire UI
(including lesson mnemonics, key hints and error messages in the tutorial sidebar) updates instantly, and your choice is stored in the browser.
The lesson text takes the Simplified Chinese version as the source of truth; Traditional Chinese and English are parallel translations.

## Layer-by-Layer Tutorial Mode

Switch to 【层先法教学】(Layer-by-Layer Tutorial) from the top mode bar. Tutorial mode uses the international-standard **white on the bottom (D), yellow on top (U)** color scheme and teaches the layer-by-layer (LBL) method across 7 stages and 15 lessons.
The tutorial sidebar on the right uses a **HUD tactical-console style**: amber / steel-blue palette, chamfered panels, diamond LEDs.
The layout is a **single-page design** (no scrolling): the 7 stage buttons sit in an equal-width 4-column grid, and every capsule is exactly two lines —
one line for the number (Stage 1 / 阶段1) and one for the stage name. Sub-lesson labels share the same margin spec as stage labels, so text wraps in full and is never clipped in any language.

**Stages 1–2 teach the "flip it over" approach** (closer to a beginner's habits): on entering a lesson the cube is automatically rotated to **white face up**,
so the white layer is built on top (visible and easy to reach). When it's done, flip the cube back and the white layer becomes the bottom layer. That's why the
algorithms in these two stages are written from the "top-face view" (U is the top face you see): face names follow the view, and the keys change accordingly after the flip.

| Stage | Content | Sub-lessons |
|---|---|---|
| 1 | Top-layer white cross (white face up) | 1A Basic cross (free solve), 1B Lift bottom white edges to the top, 1C Flip the twisted white edge upright |
| 2 | Solve the white corners (white face up) | 2A/2B/2C White on the right / facing down / in front |
| 3 | Middle-layer edges | 3A Insert to the right, 3B Insert to the left |
| 4 | Top cross | 4A The line, 4B The hook |
| 5 | Solve the whole yellow top | 5A Right fish, 5B Left fish |
| 6 | Permute the top corners | 6A Matching "eyes" |
| 7 | Permute the top edges | 7A/7B Counter-/clockwise 3-edge swap |

- **Focus mask**: each lesson highlights only the current target stickers (the rest are grayed out); toggle 【显示全色】(show full colors) as you like
- **Algorithm step bar**: green check = done, highlight = current step (including the 180° half-done state), with action descriptions and keys below (following the UI language)
- **Single-step hints / auto demo**: 450ms slow-motion demo; turning is locked during the demo (the view can still rotate)
- **Mistake tolerance**: a wrong turn shows a red message plus 【撤销上一步】(undo last step) — or turn it back yourself; solving early with a different method also counts as passing
- **Progress saving**: completion marks are stored in browser localStorage; finished sub-lessons show a green dot
- **Reset view**: floats at the bottom-right of the cube area (shortcut `0`); one click restores the standard orientation of the current lesson with automatic framing
- Scramble / Solve / Reset buttons and the `s` / `Enter` shortcuts are hidden in tutorial mode to prevent accidental state changes

### Algorithm self-check

Run in the browser console (after the page loads):

```js
import('./src/tutorial/verify.js').then(m => m.run())
```

Verifies for every guided lesson that `setupMoves + guideMoves` returns the cube to the solved state (pose error < 1e-4).

### Solver self-check

```js
import('./src/solver/selftest.js').then(m => m.run())
```

Scrambles several random states and verifies the solver's output on the pure logic model; it also takes the real current cube state through a full
"solve → apply → is it solved?" loop.

## Project Structure

```
cubingarc/
├── index.html       # Entry page (mode bar + tutorial sidebar container)
├── style.css        # Styles
├── AGENTS.md        # Project development guide for AI agents
├── README.md        # This file (English)
├── README_zh-CN.md  # Simplified Chinese documentation
└── src/
    ├── cube.js      # Core cube model (queue / color schemes / masks / setup / whole-cube rotation)
    ├── main.js      # App entry / scene / mode switching / UI bindings
    ├── i18n.js      # Trilingual dictionary (Simplified / Traditional / English), lookup and language switching
    ├── solver/
    │   ├── lbl.js       # Pure-logic layer-by-layer solver (no Three.js dependency)
    │   └── selftest.js  # Solver self-check
    └── tutorial/
        ├── lessons.js   # 7-stage / 15-lesson curriculum and algorithm config (zh-CN is the single source of truth)
        ├── engine.js    # Tutorial state machine (step verification / undo / demo)
        ├── ui.js        # Tutorial sidebar UI
        └── verify.js    # Algorithm self-check script
```

## Tech Stack

- [Three.js](https://threejs.org/) — 3D rendering engine
- [OrbitControls](https://threejs.org/docs/#examples/en/controls/OrbitControls) — view control
- Native ES Modules — no build tools required

## ☕ Support Independent Development

If you find this project helpful,
consider buying me a coffee to support continued development.

[❤️ Support my work https://afdian.com/a/chrisliu666](https://afdian.com/a/chrisliu666)
