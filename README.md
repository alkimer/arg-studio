<p align="center">
  <img src="docs/showcase/banner.jpg" alt="ARG — A Rock Game: the Isaura gas station in Felipe Solá at golden hour" width="100%">
</p>

<h1 align="center">arg-studio</h1>

<p align="center">
  <b>The design studio behind <i>ARG — A Rock Game</i>, a LucasArts-style point & click comedy adventure.</b><br>
  An AI writers' room, a consistency engine and an art pipeline — with a human author holding the pen.
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-yellow.svg" alt="MIT License"></a>
  <a href="https://github.com/alkimer/arg-studio/actions/workflows/validate.yml"><img src="https://github.com/alkimer/arg-studio/actions/workflows/validate.yml/badge.svg" alt="Validate GDD"></a>
  <img src="https://img.shields.io/badge/python-3.10%2B-blue.svg" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/engine-Unity%20%2B%20Adventure%20Creator-black.svg" alt="Unity + Adventure Creator">
  <img src="https://img.shields.io/badge/%23-SAVETHEMUSIC-ff7850.svg" alt="#SAVETHEMUSIC">
</p>

<p align="center">
  <a href="#the-game">The game</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#what-the-project-does">What it does</a> ·
  <a href="#a-multi-ai-crew-with-one-human-in-charge">Multi-AI crew</a> ·
  <a href="#how-we-make-the-images-and-the-voices">Images & voices</a> ·
  <a href="#the-agents">Agents</a> ·
  <a href="#the-scripts">Scripts</a> ·
  <a href="ROADMAP.md">Roadmap</a> ·
  <a href="README_ES.md">🇦🇷 Español</a>
</p>

---

## The game

> **Cristian "Tocho" Gutiérrez**, 44, the frontman of a neighborhood rock band that never dared to
> play live, dies crushed by a piano confiscated by the art police. In the **BAR 27**, five dead
> rock stars who died at 27 — and haven't been paid royalties in six months — offer him a way back
> to life: reunite his band, record a song worth hearing, and put it on the air through the radio of
> **Kelin Duma**, the only artist left on Earth, so the world can hear **music** again.
>
> What he doesn't know is that behind Kelin there is an AI model… and behind the model, the bass
> player of his own band.

A world where plastic, AI-generated music has monopolized every radio, network and platform, and real
music — of every genre — has vanished. Set in the real towns of **Bahía Blanca, Argentina**, and the
pampas around it. Acid, rock 'n' roll humor in the tradition of *Monkey Island*. **Zero timers, zero
deaths, zero dead ends.**

| | |
|:-:|:-:|
| ![The gates of the Heaven of Premature Deaths](docs/showcase/heaven_gate.jpg) | ![Cristian wakes up next to his music player](docs/showcase/intro_wakeup.jpg) |
| *Intro — the gates of the Heaven of Premature Deaths* | *Intro — 7:30, Cristian's last morning* |
| ![The Hospital Penna morgue](docs/showcase/morgue.jpg) | ![The parents' living room with Papá by the fireplace](docs/showcase/living_room.jpg) |
| *The Hospital Penna morgue — where Cristian wakes up* | *Felipe Solá — Papá, who only wakes up to a tango* |
| ![Jim's workshop](docs/showcase/jims_workshop.jpg) | ![The Isaura gas station](docs/showcase/gas_station.jpg) |
| *Jim's workshop — the band's drummer* | *The Isaura gas station — without a drop of gas oil* |

<sub>Concept art and backgrounds directed by the author with AI image tools; each image keeps its prompt, tool and model (see [NOTICE.md](NOTICE.md)).</sub>

---

## About this repository

This is not the game build: it is the **workshop where the game is designed**. A repo of documents,
plus a team of Claude Code agents, plus scripts that check everything fits together, plus a web
viewer to read and comment on it all. The playable Unity project lives in Unity Version Control and
is read from here as text.

**Who it's for**

- **The author** (and future collaborators) designing *ARG*: one place where the story, puzzles,
  characters, art and prompts stay consistent with each other.
- **Indie developers making narrative or adventure games** who want a working example of an
  AI-assisted design pipeline where the human stays in charge of canon.
- **Adventure Creator users** looking for tooling around Unity: dialogue maps read from scenes,
  sprite-sheet cutting, placeholder SFX, puzzle dependency graphs.

**Built with**

| Area | Stack |
|------|-------|
| Game | Unity 6, [Adventure Creator](https://adventurecreator.org/) (not included), Sprites + NavMesh 2D |
| Studio tooling | Python 3 (stdlib-first), PyYAML, NumPy, Pillow, SciPy, OpenCV, scikit-image |
| Web viewer | Python `http.server` + vanilla JavaScript, no build step, localhost only |
| Multi-AI crew | Claude Code (agents, skills, hooks), OpenAI Codex, Google Antigravity / Gemini, DeepSeek — each with a fixed role |
| Art & audio | Midjourney, Google Flow, Higgsfield, Blender, ElevenLabs, Seed-VC, ffmpeg |
| Engine automation (MCP) | Unity MCP + Unity CLI, Blender MCP, DaVinci Resolve MCP, ElevenLabs and Higgsfield MCP; git hooks, GitHub Actions |

---

## Quick start

**Requirements:** Python 3.10+ and git. macOS or Linux (Windows works through WSL).

```bash
git clone https://github.com/alkimer/arg-studio.git
cd arg-studio

pip install -r requirements.txt         # PyYAML is enough for the validator and the viewer
git config core.hooksPath .githooks     # pre-commit hook: blocks commits that break the design

python3 scripts/validar.py              # 11 integrity checks + regenerates ESTADO / RELACIONES / DIALOGOS
./web.sh                                # opens the design viewer at http://localhost:8777
```

Optional pieces:

- **Outside AIs for `/debatir` and `/opinion`:** copy `.claude/ai_providers.example.json` to
  `.claude/ai_providers.json` (git-ignored) and add your own keys. `scripts/askai.sh --list` shows
  which providers are configured.
- **Unity dialogue map:** point `ARG_UNITY` at a local copy of the Unity project
  (default `~/UnityProjects/ARG2026`). Without it, the validator simply skips that step.
- **Claude Code:** open the folder with Claude Code to use the agents in `.claude/agents/` and the
  `/paso0`, `/debatir`, `/opinion` and `/idea` commands.

---

## What the project does

**An AI writers' room and production pipeline for point & click adventures: the author decides,
the agents do the rest.**

A team of agents writes and guards the story, puzzles and characters; adversarial critics and
outside AIs attack every idea; and automation drives Blender and Unity to build the game. A local
web app keeps every image, sprite and prompt organized and traceable.

| Pillar | What it does | Built from |
|--------|--------------|-----------|
| AI writers' room | Five author agents: creative director (story, chapters, tone), puzzle designer, background artist, character artist and a reference researcher | Claude Code agents |
| Adversarial critics | Four read-only critics hunt moon logic, dead ends, canon breaks, characters that sound alike and unreadable hotspots. A finding without a concrete failure case is thrown out | Claude Code agents |
| Multi-AI debate | `/debatir` runs attack → defense → synthesis; the default critic is Gemini or OpenAI, so Claude never grades its own work. `/opinion` asks an outside AI for a second view | `askai.sh` |
| Story and puzzle consistency engine | One registry (`entidades.json`) is the single source of truth. 11 validations catch missing ids, orphans, cycles and open inventory chains, on every edit and every commit | `validar.py`, git hooks |
| Engine automation | Drives Blender and Unity through MCP: scene setup, positions, cameras, captures, Adventure Creator configuration | Blender and Unity MCP |
| Visual studio and prompt lab | Local web app to sort images, sprite sheets and videos per entity, with the prompt, tool, model and date behind each one. Agents write ready-to-paste prompts for Midjourney, Google Flow, Higgsfield and others | `gdd_web.py`, `prompts_registro.py` |

It also ships with: a canon approval workflow (discarded ideas keep their reason and don't come
back), scoped briefs for every agent call, a Mermaid puzzle dependency graph, step-by-step
walkthroughs, benchmarks against the genre classics, lessons learned that agents read before each
task, the prompt embedded inside each PNG/JPEG, a sprite pipeline (sheets cut and aligned by the
feet, walk cycles extracted from green-screen video), placeholder sound effects synthesized from
code, procedural UI icons and art, reference intake (Pinterest, URLs, YouTube), a trash with undo,
a condensed Adventure Creator manual, Blender cinematics with voices (ElevenLabs, Seed-VC) and a
YouTube devlog module.

**By the numbers, as of 2026-12-01:** 9 agents, 28 scripts, ~700 art, sprite, video and audio
files, 61 recorded debates and outside-AI opinions, 7 playable Unity scenes and 9 approved demo
puzzles, in three months of work.

> Most of the project's documents, agent prompts and code comments are written in Spanish
> (Argentina). Ids and file names keep their Spanish names: `escenario` = scene, `personaje` =
> character, `debates`, `walkthroughs`, `opiniones` = opinions, `lecciones` = lessons.

---

## A multi-AI crew, with one human in charge

ARG is built by **several AIs working on the same repository**, each in a defined role, and none of
them can write canon. They share one rulebook (`CLAUDE.md` / `AGENTS.md`), one source of truth
(`gdd/entidades.json` + the Unity scenes) and one gatekeeper (`validar.py`). The author approves.

```mermaid
flowchart LR
    A([👤 Author<br/>approves canon]) --> C
    subgraph Creatives
      C[Claude Code agents<br/>story · puzzles · art prompts]
    end
    subgraph Validators
      G[Gemini · OpenAI · DeepSeek<br/>adversarial critics]
      V[validar.py<br/>11 integrity checks]
    end
    subgraph Judges
      J[AI judges<br/>Gemini API · AI/ML API<br/>discuss ideas, weigh both sides]
    end
    subgraph Executors
      U[Unity MCP + Unity CLI]
      B[Blender MCP]
      R[DaVinci Resolve MCP]
      M[ElevenLabs · Higgsfield MCP]
      X[AI/ML API<br/>image + video models]
    end
    subgraph Testers
      T[Antigravity · Codex<br/>audits + playtest simulation]
    end
    C -->|proposal 🟡| G -->|both sides| J -->|recommendation 🟡| A
    C --> V
    A -->|approved 📗| U & B & R & M & X
    U -->|scenes read back as text| V
    U --> T -->|findings 🟡| A
```

| Role | Who | What they do | Where it lands |
|------|-----|--------------|----------------|
| 🎨 **Creatives** | Claude Code agents (`.claude/agents/`), Gemini *fast* mode | Write story, puzzles, dialogue, jokes and Midjourney / Flow / Higgsfield prompts | `gdd/`, `output/` as 🟡 proposals |
| ⚖️ **Validators** | Gemini, OpenAI and DeepSeek through `scripts/askai.sh`; four read-only Claude critics; `validar.py` | Attack every idea (moon logic, dead ends, canon breaks), so **no AI grades its own work**; then check referential integrity on every edit and commit | `gdd/debates/`, `gdd/opiniones/` |
| 👩‍⚖️ **Judges** | Models called through the **Gemini API** or **[AI/ML API](https://aimlapi.com)** | Discuss ideas and help settle disagreements: they weigh the proposal against the criticism and recommend a way out. **The author has the final say** | 🟡 recommendations to the author |
| 🛠️ **Executors** | Claude Code and OpenAI Codex driving **Unity MCP / Unity CLI**, **Blender MCP**, **DaVinci Resolve MCP**, **ElevenLabs**, **Higgsfield MCP** and **AI/ML API** (MCP + `scripts/aimlapi_video.py`) | Build Unity scenes and Adventure Creator ActionLists, position hotspots and cameras, render Blender cinematics, cut the trailer, generate voices, images and video | The Unity project, `output/cinematicas/` |
| 🧪 **Testers** | Google Antigravity (Gemini) and OpenAI Codex | Full audits of the playable demo against the design, playtest simulation of every route, edge cases ("what if the player goes to the station before combining the pump?") | `gdd/opiniones/` — e.g. `2026-12-01_auditoria_integral_demo_arg.md` |

**The rules that keep several AIs from stepping on each other** (written after real incidents):

- **One authority order** when two sources disagree: Unity → `historia_macro.md` → the current
  walkthrough → entity files → everything else is history.
- **One AI at a time** on the same files; every session ends with a git commit and a Unity Version
  Control check-in.
- **Outside AIs give opinions, never canon.** Their output is filed as 🟡 and the author decides.
- **Vetted terms** (`gdd/terminos_vetados.json`): names and ideas the author removed are blocked by
  the validator, so no AI can bring them back.
- **Scoped briefs:** every call to an agent or outside AI starts with what's in scope, what's out,
  and what was already rejected — *with the reason*.

---

## How we make the images and the voices

Every visual and every voice in ARG is **directed by the author and produced by AI tools**, through
pipelines that keep the style consistent and the origin of each file traceable.

### Images: from the art bible to a sprite in Unity

```mermaid
flowchart LR
    G[Art guide<br/>historia_macro.md] --> P[Agents write the prompt<br/>versioned, never overwritten]
    P --> MJ[Midjourney v8.2<br/>backgrounds · characters]
    P --> HF[Higgsfield MCP · ImageGen<br/>Nano Banana Pro, GPT Image]
    P --> FL[Google Flow · Veo 3.1<br/>video clips]
    MJ & HF --> E[Prompt embedded<br/>in the PNG + registry]
    FL --> SV[sprites_video.py<br/>green screen → walk cycle]
    E --> CUT[cortar_spritesheet.py<br/>frames aligned by the feet]
    SV --> CUT --> U[Unity + Adventure Creator]
    E --> U
```

1. **One art bible.** The *Art guide* in `gdd/historia_macro.md` fixes technique, shape language,
   saturated palette, one dominant light source, a 10–15° camera and character scale. Agents may not
   step outside it.
2. **Agents write the prompts, the critic attacks them.** `agente-escenarios` and `agente-personajes`
   write ready-to-paste prompts; `critico-escenarios` checks that hotspots will be readable and that
   the light matches the next room. Prompts are **versioned** (`Prompt vigente — vN`), and every
   dropped version keeps the reason it failed.
3. **The right tool for each job.** Midjourney v8.2 for backgrounds and characters (by hand, from the
   web), **Higgsfield MCP** and ImageGen for variants generated straight from Claude Code, and
   **Google Flow (Veo 3.1)** for cinematic clips and for characters filmed on green screen.
4. **Nothing loses its origin.** `embed_prompt_metadata.py` writes the prompt *inside* each PNG/JPEG,
   and `prompts_registro.py` logs prompt, tool, model and date in `gdd/prompts.json` — today
   **188 prompts across 8 tools**, browsable per character or scene in the web viewer.
5. **From video to sprites.** A character walking on green screen becomes a walk cycle:
   `sprites_video.py` reads only the frames each cycle needs with ffmpeg, keys the background and
   resamples the stride; `cortar_spritesheet.py` cuts sheets and **aligns every frame by the feet**,
   so the walk doesn't jitter. Cristian has 8 walk directions plus idle; floor shadows, fire,
   speakers and UI icons are generated procedurally in Python.

### Voices: the author's performance, the character's timbre

```mermaid
flowchart LR
    A[🎙️ Author records the line<br/>or Gemini TTS with acting notes] --> S[Seed-VC<br/>voice conversion]
    R[Timbre reference<br/>14 s sample] --> S
    S --> T[Gemini transcribes each take<br/>wrong text is discarded]
    T --> AU{Author picks the take}
    AU --> B[Blender VSE · DaVinci Resolve MCP<br/>mix with picture]
    EL[ElevenLabs MCP<br/>NPC voice casting] --> AU
    FL[Google Flow · Veo 3.1<br/>on-camera dialogue] --> B
```

- **Acting first, timbre second.** Cristian's lines are performed — by the author or by Gemini TTS
  directed with acting notes (*"Ask, baffled…"*) — and then **Seed-VC** changes only the timbre,
  keeping the intonation, timing and accent of the performance. Short phrases get padding silence so
  the model doesn't garble them.
- **Automatic first pass, human final call.** Gemini transcribes every converted take to catch wrong
  words; the author listens and picks. Takes are kept in English and Spanish (`EN_01_take1`,
  `ES_05_take1`…) in `output/cinematicas/cin_intro/audio/`.
- **Casting NPCs.** Secondary characters are auditioned with **ElevenLabs** voices: Wipi, the rasta
  plant, has three candidate readings of the same line in `output/personajes/npc_wip/voz_pruebas/`.
- **Characters who speak on camera.** In the BAR 27 clips, Google Flow generates the musicians
  speaking the exact English line written into the prompt, looking into the lens; Cristian's
  voice-over is added afterwards in Blender.
- **Editing.** Picture, voices and subtitles are assembled in **Blender's video editor** (the `.blend`
  is the source of truth for every title card and subtitle, and Blender is driven through MCP);
  **DaVinci Resolve** is also connected through MCP for the final cut.
- **Sound effects** that aren't recorded yet are **synthesized from code** (`sfx_*.py`): locked door,
  intercom, inventory pickup, footsteps on a platform.

---

## How it works, in one sentence

The design is written in `gdd/`, `gdd/entidades.json` is the **single source of truth for ids,
statuses and relations**, and `scripts/validar.py` checks that everything fits together and
regenerates the indexes.

```
docs/original/   →   gdd/ideas/idea_vNN.md   →   gdd/historia_macro.md   →   gdd/capitulos/   →   output/
 (author's raw       (dialogue rounds; the        (CANON: only what the     (active chapter)     (puzzle JSON,
  material,           highest number is the        author approved)                               art prompts)
  immutable)          current one)
```

**The rule that runs through everything:** nothing is canon until the human author approves it.
Agents propose (🟡), the author approves (🟢).

---

## The agents

They live in `.claude/agents/`. Four **authors** (they write) and four **critics** (read-only), in
pairs.

### Authors

| Agent | What it does | Writes to |
|-------|--------------|-----------|
| `agente-orquestador` | Creative director. Macro story, tone, universe, chapter split, active chapter. Coordinates the rest. | `gdd/historia_macro.md`, `gdd/lista_capitulos.md`, `gdd/capitulos/` |
| `agente-puzzles` | Puzzles, inventory chains, hotspots and Adventure Creator logic (variables, ActionLists). | `output/capitulo_XX/puzzles/*.json` |
| `agente-escenarios` | Midjourney prompts for backgrounds: wide shots, 2.5D composition, lighting. | `output/escenarios/` |
| `agente-personajes` | Midjourney prompts for sprites, NPCs, expression sheets and inventory items (`--cref` for consistency). | `output/personajes/`, `output/items/` |
| `agente-referencias` | Turns genre classics into **comparable data** (number of puzzles, scenes, chain depth) to calibrate scope. | `gdd/referencias/` |

Both art agents must load the `midjourney-prompting` skill before writing a prompt. Their
deliverable is not images: it is ready-to-paste prompts, plus the metadata that makes them
reproducible.

### Critics

Adversarial by design. **Read-only** (`Read, Glob, Grep, Bash`) — they cannot touch the project.
Each one looks for concrete failures, not general opinions: moon logic and dead ends
(`critico-puzzles`), canon inconsistencies and protagonists without agency (`critico-historia`),
scenes that don't let you solve their own puzzles (`critico-escenarios`), characters that sound
alike or have no puzzle function (`critico-personajes`).

A finding without a concrete failure case is discarded.

> `agente-referencias` has no critic on purpose: its discipline is built in (confidence marks and a
> ban on inventing figures). To audit it, run it again.

---

## Commands and skills

| Invocation | What it does |
|------------|--------------|
| `/paso0` | Interactive refinement of the idea (Level 0). Run by **the main thread, not a subagent** — it needs a real conversation with you; an isolated subagent would fill the gaps by inventing. |
| `/debatir <topic>` | Puts an author against its critic. Three steps: **attack → defense → synthesis**. A single round; there is no step 4. |
| `/opinion <topic>` | Second opinion from an outside AI. Claude chooses which context files to send. |
| `/idea <the idea>` | Inbox. Writes the idea down in your words in `gdd/ideas/inbox.md` and carries on with what it was doing. It doesn't discuss or improve it. |
| `midjourney-prompting` | MJ V7 prompting framework (7 elements, `--ar/--stylize/--sref/--cref`, junk words to avoid). |

### About `/debatir`

Subagents **cannot talk to each other**: each invocation runs in isolation. The debate is
orchestrated by the main thread in three bounded steps.

1. **The critic attacks first** — up to 8 findings, each with a concrete failure case.
2. **The author defends** — accepts, rejects citing the round that closed the topic, or counter-proposes.
3. **The main thread synthesizes** and writes `gdd/debates/<date>_<topic>.md`.

By default the critic is **Gemini**, not a Claude subagent: Claude criticizing Claude shares the
same blind spots. With `--critico local` the subagent is used. The same `critico-*.md` file serves
both ways — as a subagent, or as the system prompt of the outside AI via `askai.sh -r`.

**No debate modifies the project**, not even the points the author accepted. They are applied when
the user approves. Each point ends up as ✅ apply · ❌ rejected · ⚖️ the human author decides.

---

## The scripts

| Script | Purpose |
|--------|---------|
| `validar.py` | **The important one.** Validates the GDD's referential integrity (missing ids, orphans, cycles, open inventory chains) and **generates** `gdd/RELACIONES.md` and `gdd/ESTADO.md`. `--check` only validates. |
| `gdd_web.py` | Web viewer and editor for the GDD. Stdlib only, localhost only. What you edit there **is written to the repo files**. Characters and items also get an **Animations and sprite sheets** section (see below). |
| `grafo_puzzles.py` | Reads the puzzle JSON and draws the dependency graph in Mermaid + a validation report (cycles, items with no source, dead variables). |
| `cortar_spritesheet.py` | Cuts a sprite sheet into individual frames, by grid or by auto-detection (numpy + Pillow + scipy). Makes them all the same size and **aligned by the feet**. Used from the viewer or the terminal. |
| `embed_prompt_metadata.py` | Embeds the Midjourney prompt **inside** the PNG/JPEG (plus a `.prompt.json` sidecar). Without this, three months later nobody knows which prompt made that image. |
| `prompts_registro.py` | Prompt history per entity, and which prompt generated each image (→ `gdd/prompts.json`). |
| `askai.sh` | Asks another AI for its opinion. `-m rapido|profundo` picks the model (Flash to iterate dialogue and jokes, Argon to audit). Always sends `.claude/gemini_biblia.md` (the game and its tone). `-r` reuses a critic as the system prompt. Answers go to `gdd/opiniones/`, marked as external and **not approved**. |
| `refimg.sh` | Downloads reference images (URL, YouTube by scene cut, or search) and logs where each one came from in `_fuentes.tsv`. |
| `pinterest_dl.py` | Downloads every image of a Pinterest board at the highest resolution available. |
| `sprites_video.py` | Builds character sprites from green-screen videos, reading only the frames each cycle uses with ffmpeg. |
| `sfx_*.py` | Placeholder sound effects synthesized from code (locked door, intercom, inventory pickup, footsteps), until recorded ones exist. |
| `icono_arrastrar.py`, `ui_cajonera.py`, `sombras_objetos.py` | Procedural art: verb cursor icons in Adventure Creator style, themed menu art, and floor shadows for objects cut from painted backgrounds. |

```bash
./web.sh                      # regenerates indexes, starts the viewer and opens the browser
python3 scripts/validar.py    # validates and regenerates RELACIONES.md + ESTADO.md
scripts/askai.sh --list       # which outside AIs are configured
```

---

## Files that are never edited by hand

| File | Generated by |
|------|--------------|
| `gdd/ESTADO.md` | `validar.py` — what is approved, what is under discussion, and the **blockers** |
| `gdd/RELACIONES.md` | `validar.py` — which puzzles, items and NPCs each scene touches |
| `gdd/ideas/00_material_base.md` | the intake of `docs/original/` |
| `gdd/capitulos/grafo_capitulo_XX.md` | `grafo_puzzles.py` |

And `docs/original/` is **immutable**: it is the author's material. Nothing is ever written there.

### Uploading many files at once

Both the image gallery and the animations section accept **several files in one batch**: drag them
onto the dotted area, or pick them all together in the dialog.

- They upload **one at a time, in sequence**, with a progress counter (`uploading 3 of 12…`). One
  that fails doesn't take the batch down: at the end, the ones that didn't make it are listed
  **with the reason**.
- **The form data applies to the whole batch** — the prompt for images; the animation name, state,
  direction, fps and loop for animations. If they come from different prompts, upload them
  separately or set the prompt later in each one's panel.
- Repeated names are resolved automatically (`lote_a.png`, `lote_a_2.png`), so dragging the same
  thing twice overwrites nothing.

### Everything the viewer uploads goes into git on its own

An image uploaded from the web used to be added by nobody: it wasn't ignored, it simply never got
a `git add`, and stayed out of the repo until someone remembered. **An art asset that never made it
into git can't be recovered from anywhere.**

Now the viewer runs `git add` on what it writes: the uploaded image or animation, its
`.prompt.json` sidecar, the frames of a cut, the registry it touched, and the removal when
something goes to the trash. Undo puts it back in the index.

⚠️ **`add`, never `commit`.** You commit when you want, always by exact path — never `git add -A`
over the whole repo — so you don't overwrite what you had staged.

### Deleting images and animations from the viewer

Each image, sheet, video or atlas panel has a **delete** button — and in this repo **delete doesn't
delete**: it moves the file to `.papelera/` (git-ignored) and leaves a manifest of where it came
from. After deleting, **undo** appears, and it can also be restored later: a lost art asset can't
be recovered from anywhere, so the way back always exists.

**Everything that goes with the file** goes to the trash, not just the file:

- its `.prompt.json` sidecar,
- if it is a sprite sheet, its `<sheet>_frames/` folder — deleting the sheet and leaving orphan
  frames would be worse than deleting nothing,
- its registry entry (prompt and comments), which comes back whole on undo,
- and if it was **the entity's chosen image**, that field is cleared in `entidades.json` so the card
  doesn't point to a missing file. On undo, it becomes the chosen image again.

🔒 **Only files in `output/` and `docs/referencias/` can be deleted.** The registry, the entity
sheets and the scripts can't be touched from the web, and paths with `..` are rejected.

### Creating entities from the viewer

Each grid has **+ new scene / character / item / puzzle / map**. Creation writes to
`gdd/entidades.json` and follows the same rules as `validar.py`, so the registry can't be left
broken from the web:

- **The id comes from the name and is shown before creating.** `La Morgue del Ñandú` →
  `esc_la_morgue_del_nandu`: lowercase, no accents, snake_case, with the type's prefix. It can be
  overridden by hand, and if it collides with an existing one it turns red. Renaming later touches
  the registry, the sheets and the prose — that's why it's shown before, not after.
- **Rejected:** a repeated id (even of another type, or an alias), a status not in the list, an
  entity without a readable name, and **a reference to an id that doesn't exist** — `escenario`,
  `escenarios`, `npcs` and the rest are checked against the registry on creation.
- **It is born `propuesto` (proposed).** The author moves it to canon, not the form.
- The `.md` sheet isn't created on creation: it is written later from the entity's detail view.

### Animations and sprite sheets

`npc_*` and `item_*` have their own section in the viewer, separate from the image gallery. Files
go to `output/<type>/<id>/animaciones/` and **don't show up among the images**: a sprite sheet is a
`.png`, and mixed with concept art it can't be told apart from a loose drawing.

Four kinds of file are accepted, and the first three are the same asset seen three ways:

| Kind | Formats | Purpose |
|------|---------|---------|
| **sprite sheet** | `.png` `.webp` | The frame grid Adventure Creator consumes |
| **animated preview** | `.gif` `.apng` | See the cycle moving without opening Unity |
| **video** | `.mp4` `.webm` | Capture of the animation already set up |
| **data atlas** | `.json` | Aseprite or TexturePacker. Frames are counted automatically |

**Files that share an animation name are grouped.** If the sheet, the preview and the atlas are all
called `walk_e`, the viewer shows them as one animation with three files — which is how they should
be looked at. Each one's record (character state, direction, frames, columns, rows, fps, loop,
notes) is stored in `gdd/animaciones.json`.

**And there's no need to cut by hand.** Any sheet's panel has a **cut into sprites** button, which
puts the frames in `<sheet>_frames/` along with a `frames.json`:

- **Grid mode** — uses the record's columns × rows. Discards empty cells: an 8 × 2 strip with 13
  frames leaves 3 empty cells, and those aren't frames.
- **Auto mode** — when there's no grid. Detects each sprite by the alpha channel (or by the
  background color, if the sheet came without transparency), discards noise specks and sorts them
  in reading order: row by row, left to right.
- **All frames come out the same size and resting on the bottom.** A crop fitted to each sprite
  looks fine one by one and **jitters** when animated; aligning the feet is what makes a walk cycle
  walk.
- Cutting again **overwrites** the previous cut, so no old frames get mixed with new ones.
- Cut frames aren't listed as separate animations: they hang from their sheet.

📌 **Frame size isn't entered by hand: it's calculated** by dividing the sheet by columns × rows,
and the viewer warns if it doesn't divide evenly — which is the error that later shows up as a
shifted crop in Unity, where nobody knows where it came from anymore.

### Author comments

`gdd/ESTADO.md` has an **Author comments** section, written from the web viewer and stored in
`gdd/comentarios.json`. For the agents they are **instructions, not suggestions**. Every agent reads
`ESTADO.md` before touching an entity.

### Bands in the game

The **Bands** tab registers the real bands that play on the in-game speakers instead of Kelin Duma
(design in `gdd/bandas_en_el_juego.md`). Each band has country, city, genre, song, use (side
mission or making an NPC remember), its **mp3** and a **QR** to its website or playlist. Stored in
`gdd/bandas.json`, files in `output/bandas/<id>/`.

🔒 **A band can't be *approved* without a signed license, human-made music and the mp3**, and a
*rejected* one carries the reason. The server enforces it, not the form.

---

## Safety net

- **`PostToolUse` hook** (`.claude/settings.json`): every `Write`/`Edit` in `gdd/` or `output/`
  triggers `validar.py --check`. If integrity breaks, the agent finds out right away.
- **`pre-commit` git hook**: blocks the commit if the GDD has errors.
  Install once: `git config core.hooksPath .githooks`
- **`.claude/ai_providers.json`** holds the API keys and is in `.gitignore`. Copy
  `ai_providers.example.json` and add your own.

---

## Conventions

- **Ids:** `snake_case`, no accents, with a prefix — `esc_`, `npc_`, `item_`, `puz_`. **One id, one asset.**
- **Statuses:** 🟢 approved · 🟡 proposed · 🔵 bank (created, unused) · ⚫ discarded or archived.
  Discarded items are kept with their reason.
- **Idea versions:** `idea_vNN.md`; the highest number is the current one. Earlier ones are
  immutable: they are the history of why the game is the way it is.
- **Rounds:** decisions are cited by round (`R9`) so they aren't re-argued three months later.

---

## Roadmap

The next milestone is a **playable fundraising demo** that ends on a musical cliffhanger: Cristian
plays the last notes of *Por una cabeza* on a church organ and a secret door opens. The full plan —
the demo, the studio tooling backlog and the full game — is in **[ROADMAP.md](ROADMAP.md)**.

## Contributing

Bug reports, tooling improvements and puzzle feedback are welcome. Read
**[CONTRIBUTING.md](CONTRIBUTING.md)** first: the story is author-driven, and nothing enters canon
without the author's approval.

## License

The code, tools and the project's own content are released under the **[MIT License](LICENSE)**.
Adventure Creator, third-party games and reference material are not part of this repository; see
**[NOTICE.md](NOTICE.md)**.

<p align="center"><b>#SAVETHEMUSIC · #SAVETHEROCKANDROLL</b></p>
