# Roadmap

> Where **ARG — A Rock Game** and its design studio are going next. Updated 2026-12-01.
>
> ✅ done · 🚧 in progress · 📋 planned

The near-term goal is a **playable fundraising demo**: a vertical slice that proves the world, the
puzzles, the art and the humor, and ends on a musical cliffhanger with a Wishlist / Kickstarter call
to action.

---

## Milestone 1 — The demo (current)

**Scope:** Intro + BAR 27 → Hospital Penna morgue → Felipe Solá (the parents' house, the Isaura gas
station and Jim's workshop) → López Lecube church. It ends the moment Cristian plays the right notes
of *Por una cabeza* on the organ and the secret door opens.

| Status | Work |
|:-:|------|
| ✅ | Story bible, tone, universe and three-act arc approved (`gdd/historia_macro.md`) |
| ✅ | 9 demo puzzles approved, from *La ropa* (the opening blocker) to *El órgano* (the finale) |
| ✅ | Morgue, Felipe Solá and gas-station scenes built in Unity + Adventure Creator |
| ✅ | Animated intro (Blender cinematics, panels, English subtitles, voice conversion) |
| 🚧 | The gas-oil chain in Felipe Solá: the fake phone call, Wipi holding the line, the pump borrowed from Jim |
| 🚧 | The organ finale: missing notes found by ear, with three-step hints from Wipi |
| 🚧 | Remaining dialogue trees, wired to the "what Cristian knows" registry (`gdd/saberes.json`) |
| 📋 | Lock the canonical style seed so all ten scenes read as the same game |
| 📋 | Final sprites and walk cycles for the secondary NPCs |
| 📋 | Replace synthesized placeholder sound effects with recorded ones |
| 📋 | Full playtest pass: zero timers, zero deaths, zero dead ends |
| 📋 | Demo build for Windows and macOS, store page and trailer |

## Milestone 2 — Design studio tooling

The studio is the part of the project that is software, and it has its own backlog:

| Status | Work |
|:-:|------|
| ✅ | `validar.py`: 11 referential-integrity checks + generated indexes, on every edit and commit |
| ✅ | Web viewer: entities, images, sprite sheets, prompt history, lessons, bands, comments |
| ✅ | Dialogue map read directly from Unity scenes (`dialogos.py`) with a "knowledge leak" detector |
| ✅ | Sprite pipeline: sheet cutting aligned by the feet, walk cycles from green-screen video |
| 🚧 | Continuous integration: run the validator on every push (`.github/workflows/validate.yml`) |
| 📋 | Unit tests for `validar.py`, `dialogos.py` and `cortar_spritesheet.py` (the `tests/` folder is ready) |
| 📋 | Split `gdd_web.py` (~1,700 lines) and `web/app.js` (~2,200 lines) into modules |
| 📋 | Puzzle dependency graph rendered inside the viewer (today it's Mermaid in Markdown) |
| 📋 | Export the GDD registry to Adventure Creator variables and inventory, not only read from it |
| 📋 | English interface for the viewer and the validator messages |
| 📋 | Packaging: one-command setup for new collaborators |

## Milestone 3 — The full game

| Status | Work |
|:-:|------|
| 📋 | La Tapera, La Sede and the Felipe Solá cemetery |
| 📋 | Reuniting La Babosa: one "wake up an amnesiac with real music" puzzle per band member |
| 📋 | Rhythm and melody interfaces (the verb bar becomes the instrument, *Loom*-style) |
| 📋 | IMPACTO FM: the antenna, the model and the final concert in Sierra de la Ventana |
| 📋 | Real independent bands playing on the in-game speakers, licensed one by one |
| 📋 | Spanish and English localization |

---

Ideas that are still being argued live in `gdd/debates/` and `gdd/ideas/`. Nothing enters the game
until the author approves it.
