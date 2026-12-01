# Notice — what the license covers, and what it doesn't

Everything **created for this project** — the Python and shell tooling in `scripts/`, the web viewer
in `web/`, the agent and skill definitions in `.claude/`, the game design documents in `gdd/` and
`docs/`, and the project's own art, audio and prompts in `output/` — is released under the
[MIT License](LICENSE).

## Not part of this repository

| What | Why it isn't here |
|------|-------------------|
| **The Unity project** (`ARG2026`) | It lives in Unity Version Control. This repo is the design studio and tooling; `scripts/dialogos.py` reads the Unity scenes as text when they are present on disk, and skips that step when they aren't. |
| **Adventure Creator** (by Chris Burton / ICE Box Studios) | A paid Unity Asset Store package. It is never redistributed. `docs/ADVENTURE_CREATOR.md` is an original summary written for this project, not a copy of the manual. |
| **Third-party reference images** | Moodboards collected from Pinterest, screenshots of other games and other people's artwork were used only as private visual reference. They are listed in `.gitignore` and are not versioned. |

## Names and trademarks

- *Monkey Island*, *Day of the Tentacle*, *Full Throttle*, *Sam & Max*, *Loom*, *Thimbleweed Park*,
  *Jengo* and other games named in `gdd/referencias/` belong to their respective owners. They appear
  only as design analysis and comparison.
- Songs and bands mentioned in the design (for example *Por una cabeza*) belong to their authors.
  Real bands that will play inside the game require a signed license, which the viewer enforces
  before a band can be approved (see `gdd/bandas_en_el_juego.md`).
- The fuel distributor in the game (*PampaPetrol*) is fictional. Places are real public locations in
  Bahía Blanca and its region, Argentina.

## AI-assisted content

Concept art, sprites and some voices were produced with AI image, video and voice tools
(Midjourney, Google Flow, Higgsfield, ElevenLabs, Seed-VC) directed by the author. Every image keeps
the prompt, tool, model and date that produced it — embedded in the file and recorded in
`gdd/prompts.json` — so its origin is always traceable.

## No personal data

The repository contains no personal or customer data. Some fictional characters are written as a
tribute to the author's own friends and family; no private information about them is stored here.
