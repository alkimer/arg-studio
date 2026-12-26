# Roadmap

> Where **La Babosa: save the music** and its design studio are going next. Updated 2026-12-01.
>
> ✅ done · 🚧 in progress · 📋 planned

> 📌 **Every next step is a GitHub issue**, grouped in three milestones:
> [Demo: playable vertical slice](https://github.com/alkimer/arg-studio/milestone/1) ·
> [Demo: launch](https://github.com/alkimer/arg-studio/milestone/2) ·
> [Studio tooling](https://github.com/alkimer/arg-studio/milestone/3).
> Blockers carry the [`P0: blocker`](https://github.com/alkimer/arg-studio/labels/P0%3A%20blocker) label.

## Next steps

| Priority | Next step | Issue |
|:-:|-----------|:-:|
| 🔥 P0 | Build the López Lecube church scene | [#21](https://github.com/alkimer/arg-studio/issues/21) |
| 🔥 P0 | Organ finale and the demo end screen | [#22](https://github.com/alkimer/arg-studio/issues/22) |
| 🔥 P0 | Names and faces of the five BAR 27 rock stars (legal) | [#23](https://github.com/alkimer/arg-studio/issues/23) |
| 🔥 P0 | Redo Cristian's diagonal walk animations | [#24](https://github.com/alkimer/arg-studio/issues/24) |
| 🔥 P0 | Windows and macOS demo builds | [#37](https://github.com/alkimer/arg-studio/issues/37) |
| ⚡ P1 | Missing character art and animations | [#25](https://github.com/alkimer/arg-studio/issues/25) |
| ⚡ P1 | Missing inventory items | [#26](https://github.com/alkimer/arg-studio/issues/26) |
| ⚡ P1 | Remake the pending demo videos | [#27](https://github.com/alkimer/arg-studio/issues/27) |
| ⚡ P1 | Speaker mechanic and MP3 player | [#28](https://github.com/alkimer/arg-studio/issues/28) |
| ⚡ P1 | Wipi's two-level hints | [#29](https://github.com/alkimer/arg-studio/issues/29) |
| ⚡ P1 | Bilingual demo (ES + EN) | [#30](https://github.com/alkimer/arg-studio/issues/30) |
| ⚡ P1 | Final voices and sound effects | [#31](https://github.com/alkimer/arg-studio/issues/31) |
| ⚡ P1 | Blind playtest with 5 people | [#32](https://github.com/alkimer/arg-studio/issues/32) |
| ⚡ P1 | Freeze the GDD for the demo | [#33](https://github.com/alkimer/arg-studio/issues/33) |
| 🚀 Launch | Steam store page | [#34](https://github.com/alkimer/arg-studio/issues/34) |
| 🚀 Launch | Public statement on the use of AI | [#35](https://github.com/alkimer/arg-studio/issues/35) |
| 🚀 Launch | Demo trailer | [#36](https://github.com/alkimer/arg-studio/issues/36) |
| 🚀 Launch | Call for bands: flyers and submission form | [#38](https://github.com/alkimer/arg-studio/issues/38) |
| 🚀 Launch | Kickstarter campaign | [#39](https://github.com/alkimer/arg-studio/issues/39) |
| 🛠️ Tooling | Unit tests (CI job already waiting for them) | [#40](https://github.com/alkimer/arg-studio/issues/40) |
| 🛠️ Tooling | Import approved bands into Unity | [#41](https://github.com/alkimer/arg-studio/issues/41) |
| 🛠️ Tooling | Split the web viewer into modules | [#42](https://github.com/alkimer/arg-studio/issues/42) |
| 🛠️ Tooling | English interface for the tools | [#43](https://github.com/alkimer/arg-studio/issues/43) |

---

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
| ✅ | Continuous integration: validator + unit-test jobs on every push (`.github/workflows/validate.yml`) |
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
