# ARG — A Rock Game

Aventura gráfica point & click estilo LucasArts. Unity + Adventure Creator.

## Al invocar a cualquier experto: declarar el alcance primero

**Toda llamada a un subagente, a un crítico o a `scripts/askai.sh` empieza con este bloque.** Sin él, el
experto lee el proyecto entero y trabaja sobre lo que no le pedí.

```markdown
## ALCANCE DE ESTE ENCARGO
- **En alcance:** <ids concretos: esc_*, npc_*, pz_*, item_*>
- **Fuera de alcance:** todo lo demás del juego.
- **Ya descartado, NO lo propongas:** <lista, con el motivo de cada uno>
- **Constitución que siempre aplica:** historia_macro §9 (arte), §10 (verbos), y las leyes de
  diseño — cero cronómetro, cero muertes, cero dead ends.
```

De dónde sale, sin inventar: **en alcance** de los campos `hotspots` / `personajes` / `puzzles` del
escenario en `gdd/entidades.json`; **ya descartado** de las entidades con `estado: descartado` que toquen
ese alcance, **leyendo su campo `nota`, que dice el motivo**, y de las `## Versiones anteriores` de las
fichas de `output/` si el encargo es de arte.

**La línea de "ya descartado" es la que más ahorra y la más fácil de saltear.** Dos hechos registrados:

- **Doce diseños de puzzle de la morgue se cayeron**, varios por el mismo motivo. La segunda ronda a la
  IA externa solo mejoró cuando el encargo llevó la tabla de rechazados **con los motivos**.
- Un crítico **gastó dos de sus tres defensas en puzzles de otro escenario**, y el beat que sostenía la
  habitación quedó sin defensor.

**Y no le mandes el proyecto entero.** `gdd/ESTADO.md` y `gdd/RELACIONES.md` son índices globales: sacá
de ahí lo que toca el alcance y mandá eso, no el archivo. Los nueve agentes de `.claude/agents/` tienen
la contraparte de esta regla: **si el encargo llega sin el bloque, lo piden antes de trabajar.**

## Antes de tocar `gdd/` o `output/`

`python3 scripts/validar.py` — 11 validaciones, y regenera `gdd/RELACIONES.md` y `gdd/ESTADO.md`, que
**nunca se editan a mano**. Corre solo en un hook PostToolUse y en el pre-commit.

## Reglas del repo que no son obvias

- **Nada entra al canon sin aprobación explícita del autor.** Las propuestas viven en `gdd/debates/` y
  `gdd/walkthroughs/` con 🟡; el canon es 📗. Los estados del registro son `aprobado | propuesto | banco
  | archivado | descartado`.
- **Los prompts de Midjourney se versionan, no se sobrescriben** — `## Prompt vigente — vN` arriba y
  `## Versiones anteriores` abajo, **con el motivo de cada caída**. Lo chequea la validación 11.
- **Al descartar algo, escribí el motivo en su campo `nota`.** Es lo que evita que se vuelva a proponer,
  y es de donde sale la línea "ya descartado" de los encargos.
- **Cuando el autor pide un walkthrough**, es la narración paso a paso de cada acción del protagonista
  —verbo y objeto—, no un resumen de diseño. Van a `gdd/walkthroughs/`.
- **Las locaciones son lugares reales** de Bahía Blanca y su zona. Ver `gdd/locaciones.md`.
