# Contributing

Thanks for your interest in **ARG — A Rock Game**. This is an author-driven project: the story and
the game design are decided by one person, so the way to help depends on what you want to touch.

## Welcome contributions

- **Tooling** — bugs, tests and improvements to `scripts/` and the web viewer. These are the easiest
  to accept. See [ROADMAP.md](ROADMAP.md), Milestone 2.
- **Puzzle feedback** — if you spot moon logic, a dead end or a puzzle without a fair clue, open an
  issue. The design laws are: **zero timers, zero deaths, zero dead ends**, and every action needs a
  logical motivation and an observable hint.
- **Bands** — independent musicians who want their human-made music on the in-game speakers can open
  an issue. Each band needs a signed license before it can be approved.

## Before opening a pull request

```bash
pip install -r requirements.txt
git config core.hooksPath .githooks   # the pre-commit hook runs the validator
python3 scripts/validar.py            # must finish without errors
```

- **Never edit generated files by hand:** `gdd/ESTADO.md`, `gdd/RELACIONES.md`, `gdd/DIALOGOS.md`.
- **Ids are `snake_case` with a prefix** (`esc_`, `npc_`, `item_`, `pz_`), one id per asset.
- **Design proposals don't go straight into canon.** They go to `gdd/debates/` or `gdd/opiniones/`
  marked 🟡 until the author approves them.
- **Never commit secrets.** API keys live in `.claude/ai_providers.json`, which is git-ignored; copy
  `.claude/ai_providers.example.json`.
- **No third-party images.** Reference material you didn't create stays out of the repo.

## Language

Most game documents are written in Spanish (Argentina), and ids keep their Spanish names. Issues and
pull requests are welcome in English or Spanish.

By contributing, you agree that your contribution is released under the [MIT License](LICENSE).
