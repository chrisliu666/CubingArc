<div align="center">

[![Simplified Chinese](https://img.shields.io/badge/Simplified_Chinese-Read_in_Chinese-blue?style=for-the-badge)](README_zh-CN.md)

</div>

# CubingArc — 3D Rubik's Cube Simulator

Browser-based 3D Rubik's Cube, built on Three.js. No build step, no backend.

## Features

- Full 3×3×3 cube, standard sticker colors, black plastic gaps
- Mouse drag to orbit, wheel to zoom
- Drag a sticker to turn that face (a half-circle drag is a 180° move)
- Face buttons and keyboard for R / L / U / D / F / B
- Scramble a random N moves (5–100)
- Auto solve: built-in layer-by-layer solver, works from any legal state (~190 moves, animated)
- Whole-cube rotation around x / y / z, like regripping a real cube
- Layer-by-layer tutorial: 7 stages, 15 lessons with step guides, focus masks, demos, undo, saved progress
- UI in Simplified Chinese / Traditional Chinese / English

## Live Demo

https://chrisliu666.github.io/CubingArc/

## Run Locally

Install [Node.js](https://nodejs.org/) or [Python 3](https://www.python.org/), clone or download this repo, then serve the folder over HTTP:

```bash
# Python
python -m http.server 8000

# Node.js
npx serve .

# VS Code: right-click index.html → Open with Live Server
```

Open `http://localhost:8000`.

> The project uses ES Modules. Double-clicking `index.html` (opening it as `file://`) usually fails because browsers block module loading over CORS — serve it over HTTP instead.

## Controls

### Drag a face

Click and drag on a sticker to turn that face. The turn snaps to the nearest quarter turn; drag further for a 180°. A drag under about 30° cancels. Cursor is `grab` over a face, `grabbing` while dragging.

### View

| Action | How |
|---|---|
| Rotate view | Left-drag |
| Zoom | Mouse wheel |

### Keyboard

| Key | Action |
|---|---|
| `R` / `r` | Right face, clockwise / counter-clockwise |
| `L` / `l` | Left face |
| `U` / `u` | Upper face |
| `D` / `d` | Down face |
| `F` / `f` | Front face |
| `B` / `b` | Back face |
| `x` / `X` | Whole-cube turn around the x axis (same direction as R / R'); `y` and `z` likewise |
| `s` | Scramble (free mode only) |
| `Enter` | Solve (free mode only) |
| `0` | Reset view — back to the current lesson's standard orientation and framing |
| `Esc` | Finish pending animations right away |

Uppercase = clockwise, lowercase = counter-clockwise (looking at that face from outside). Same meaning as the matching buttons.

### Whole-cube rotation

When working through LBL people keep turning the whole cube to get a better angle. Same here:

- Buttons `x` / `x'` / `y` / `y'` / `z` / `z'` on the second row of the control panel
- Keys `x` / `y` / `z` (same direction as R / U / F); hold Shift for the opposite direction

This only changes the viewing angle. Face turns still follow the cube's own faces: after a flip, `R` is still the physical right face, same as real cube notation.

### Control panel

- Face buttons (R / R' …) — turn one face
- Whole-cube rotation (x / x' …) — change the angle, not the state
- Scramble count (5–100)
- **Scramble** — random scramble
- **Solve** — run the layer-by-layer solver and play the solution
- **Reset** — back to the initial state

## Languages

The dropdown on the top mode bar switches Simplified Chinese / Traditional Chinese / English. The whole UI follows immediately — lesson text, key hints, error messages — and the choice is stored in the browser. Lesson wording is authored in Simplified Chinese; the other two languages are translations.

## Layer-by-Layer Tutorial

Switch to **LBL Tutorial** on the top mode bar. Tutorial mode uses the standard **white on D, yellow on U** scheme and walks through LBL in 7 stages / 15 lessons. The right sidebar is a dark HUD console (amber / steel-blue).

**Stages 1–2 teach the "flip it over" habit.** On entering a lesson the cube is turned so white faces up, you build the white layer on top where you can see it, then flip back and that layer becomes the bottom. Algorithms in these two stages are written from that top-face view.

| Stage | Content | Lessons |
|---|---|---|
| 1 | White cross (white face up) | 1A Basic cross (any moves), 1B Lift bottom white edges, 1C Flip a twisted edge upright |
| 2 | White corners (white face up) | 2A White on the right (1×), 2B White on the bottom (3×), 2C White in front (5×) |
| 3 | Middle-layer edges | 3A Insert right (UF → FR), 3B Insert left (UF → FL) |
| 4 | Yellow cross | 4A Straight bar, 4B Nine-o'clock bend |
| 5 | Whole yellow top | 5A Righty fish, 5B Lefty fish |
| 6 | Permute top corners | 6A Matching "eyes" to the back |
| 7 | Permute top edges | 7A/7B Counter-/clockwise 3-edge cycle (solved face at B) |

- **Focus mask** — only the stickers you're working on stay colored; switch to **Full color** to see everything
- **Algorithm bar** — green check = done, highlight = current step (including a half-done 180°); action text and keys sit underneath
- **Show step / Auto play** — 450 ms per quarter turn; face turns are locked while playing (view still works)
- **Wrong moves** — red message plus **Undo**, or undo it yourself; solving early with another method also counts
- **Progress** — finished sub-lessons get a green dot, saved in localStorage
- **Reset view** — floats at the bottom-right of the cube area (key `0`)

Scramble / Solve / Reset and the `s` / `Enter` keys are hidden in tutorial mode so they can't wreck a lesson.

### Algorithm self-check

Run in the browser console after the page loads:

```js
import('./src/tutorial/verify.js').then(m => m.run())
```

Checks that every guided lesson's `setupMoves + guideMoves` returns the cube to solved (pose error < 1e-4).

### Solver self-check

```js
import('./src/solver/selftest.js').then(m => m.run())
```

Scrambles a few random states on the pure-logic model, then takes the live cube through a "solve → apply → is it solved?" loop.

## Project Structure

```
cubingarc/
├── index.html          # page shell (mode bar + tutorial sidebar)
├── style.css
├── AGENTS.md           # notes for AI agents working on this repo
├── README.md
├── README_zh-CN.md
├── src/
│   ├── cube.js         # cube model (move queue, color schemes, masks, setup, whole-cube turns)
│   ├── main.js         # scene, mode switch, UI bindings
│   ├── i18n.js         # zh-CN / zh-TW / en strings
│   ├── solver/
│   │   ├── lbl.js      # layer-by-layer solver (no Three.js dependency)
│   │   ├── selftest.js
│   │   └── test.node.mjs
│   └── tutorial/
│       ├── lessons.js  # 7 stages / 15 lessons (zh-CN wording lives here)
│       ├── engine.js   # step check / undo / demo
│       ├── ui.js
│       ├── verify.js
│       ├── test.engine.mjs
│       └── test.drag.mjs
└── tools/
    ├── make_lesson_video.py  # lesson video pipeline (TTS + Playwright + ffmpeg)
    ├── lesson_scripts.py     # per-lesson narration and action cues
    └── batch_videos.sh       # batch render helper
```

## Tech Stack

- [Three.js](https://threejs.org/) r170 + [OrbitControls](https://threejs.org/docs/#examples/en/controls/OrbitControls), loaded from CDN via `importmap`
- Native ES Modules — no bundler

## Support

If this project helps you out, a coffee is welcome:

[Support on Afdian](https://afdian.com/a/chrisliu666)
