# La Babosa: save the music

Aventura gráfica point & click estilo LucasArts. Unity + Adventure Creator.

> El devlog de YouTube (canal Alkimer) vive en `docs/devlog/` y tiene sus propias directivas en
> `docs/devlog/CLAUDE.md`. Las reglas de este archivo son para el juego.

## Al invocar a cualquier experto: declarar el alcance primero

**Toda llamada a un subagente, a un crítico o a `scripts/askai.sh` empieza con este bloque.** Sin él, el
experto lee el proyecto entero y trabaja sobre lo que no le pedí.

```markdown
## ALCANCE DE ESTE ENCARGO
- **En alcance:** <ids concretos: esc_*, npc_*, pz_*, item_*>
- **Fuera de alcance:** todo lo demás del juego.
- **Ya descartado, NO lo propongas:** <lista, con el motivo de cada uno>
- **Constitución que siempre aplica:** la Guía de arte y el Sistema de interacción de `historia_macro.md`, y las leyes de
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

## Cómo se cita un documento

**No uses `§`.** Es jerga tipográfica y además es frágil: un número de sección se rompe si alguna vez se
reordenan las secciones, y el nombre no. Se cita **por nombre**:

| Mal | Bien |
|-----|------|
| `§9` | **La Guía de arte** de `historia_macro.md` |
| `§10` | **el Sistema de interacción** de `historia_macro.md` |
| `npc_tocho.md §3` | `npc_tocho.md` sección 3 |

📌 Ojo con el caso que más confunde: **la sección 10 de `historia_macro.md` se llama "Alcance del
proyecto"**, y los verbos viven en una subsección adentro. `§10` obligaba a buscar dos veces.

## Antes de tocar `gdd/` o `output/`

`python3 scripts/validar.py` — 12 validaciones, y regenera `gdd/RELACIONES.md`, `gdd/ESTADO.md` y
`gdd/DIALOGOS.md`, que **nunca se editan a mano**. Corre solo en un hook PostToolUse y en el pre-commit.

## Diálogos: precondiciones y saberes (autor, 2026-11-27)

Para que Cristian no pregunte por algo que todavía no sabe (pasó con el tango del caballo):

- **`gdd/DIALOGOS.md`** se genera leyendo las escenas de Unity (`scripts/dialogos.py`, lo llama
  `validar.py`). Por cada conversación: cuándo aparece cada opción y qué activa al elegirla, más el
  registro de variables (quién las activa, quién las consulta). **Después de tocar diálogos en Unity,
  correr `validar.py`** y leer los avisos `Diálogos:` / `Saberes:`.
- **`gdd/saberes.json`** registra lo que Cristian sabe: variable global + palabras que lo delatan.
  Toda opción o línea de Cristian que mencione esas palabras tiene que estar condicionada a la
  variable, o el validador avisa.
- **Al agregar algo que Cristian se entera en una charla:** crear la global `Sabe<Algo>`, activarla en
  la charla donde se entera, registrarla en `saberes.json`, y prender las opciones que lo usan con
  `Dialogue: Toggle option` detrás de un `Variable: Check` (opción apagada de arranque). Es el patrón
  de "Papá: Hablar".

## Lecciones aprendidas, Manual de Adventure Creator y Unity CLI

- **`docs/ADVENTURE_CREATOR.md` es lectura obligatoria** antes de diseñar puzzles, preparar assets de sprites/escenarios para Unity, tocar interfaces o proponer scripts en C#. Resume el manual oficial de Adventure Creator (v1.82.0) aplicado a La Babosa para que ninguna IA reinvente sistemas que ya vienen hechos en el paquete (Managers, barra de 9 verbos, `Sorting Map`, `NavMesh 2D`, `Sprites Unity`, `ActionLists`, componentes `Remember`, etc.).
- **Al interactuar con Unity Editor usar `unity-cli` (NO el servidor MCP viejo de `com.unity.ai.assistant`)** — directiva oficial de Unity (`https://docs.unity.com/en-us/unity-cli/replace-mcp-server-unity-cli`, adoptada por el autor el 2026-11-30):
  - Unity deprecó el servidor MCP embebido en `com.unity.ai.assistant` y lo reemplazó por **Unity CLI** (`unity-cli`) apoyado en el paquete **`com.unity.pipeline`**.
  - **Como agente con acceso a terminal**, preferir siempre comandos directos de consola (`unity command ...` y `unity command script eval --code "..."`) en lugar de pasar por una capa MCP: son más rápidos, deterministas y gastan menos tokens.
  - Dejar `unity mcp` (`unity mcp configure <cliente>`) únicamente para clientes sin ejecución directa de shell.
  - **Guía práctica para cualquier IA:** `docs/UNITY_CLI_PARA_IAS.md` (cómo se escribe el código del eval, recetas de AC, textos bilingües, pruebas en Play y trampas conocidas).
  - Instalación / estado actual en esta Mac (`ARG2026`): el binario ya está disponible en `"/Applications/Unity Hub.app/Contents/Resources/unity"` (`v1.0.0-beta.13`, actualizable con `unity self-update`) y `com.unity.pipeline` (`1.0.1`) ya quedó agregado en `ARG2026/Packages/manifest.json` mediante `unity pipeline install` (requiere reiniciar una vez el Unity Editor abierto para levantar el servidor Pipeline). Después de tocar diálogos o escenas de Unity, correr siempre `python3 scripts/validar.py` en este repo.
- `gdd/lecciones.json` guarda lo que ya salió mal una vez y qué hacer la próxima vez. El autor las carga
  desde el visor (pestaña **Lecciones**). **Antes de empezar una tarea, filtrá las de su `area`** (sprites,
  blender, video, herramientas de IA…) y seguí su campo `leccion`. Si en una tarea algo sale mal y cuesta
  rehacerlo, proponé la lección al autor; se cita por id (`L-003`).

## Varias IAs en el mismo proyecto: una sola verdad (autor, 2026-12-01)

Una auditoría encontró la misma decisión escrita de dos formas en el mismo archivo (la prueba de Wipi
con y sin Charly García) y docs que describían una morgue que no es la de Unity. Para que no vuelva:

- **Orden de autoridad** cuando dos fuentes chocan: **Unity** (leído en `gdd/DIALOGOS.md`) →
  **`gdd/historia_macro.md`** → el paso a paso vigente del tramo → fichas y `gdd/entidades.json` → el
  resto (`ideas/`, `debates/`, `opiniones/`, walkthroughs viejos), que es historial o propuesta.
- **Al cerrar una decisión, en la misma sesión:** Unity si corresponde; una línea en la sección 12
  de `historia_macro.md`; si cambia un nombre o una palabra, agregarla a `gdd/terminos_vetados.json`;
  si es un hecho que las IA suelen pisar, actualizar `.claude/gemini_biblia.md`; y correr `validar.py`.
- **Lo viejo no se borra ni se deja suelto:** se tacha (`~~…~~`) o se marca con ⚫. Un documento
  entero superado lleva `⚫ **SUPERADO**` en las primeras líneas. El validador ignora lo marcado y avisa
  de lo que no.
- **Una IA por vez sobre los mismos archivos.** Al terminar cada sesión: commit en git y checkin en
  Unity Version Control (el 2026-11-30 a las 18:42 se perdió una tarde de escenas sin checkin).
- **Las otras IA opinan, no escriben canon:** su salida va a `gdd/opiniones/` como 🟡.

## Intros: una carpeta y un .blend vigente por intro (autor, 2026-12-14)

El autor trabaja varias intros en paralelo (la **V2**, una de redes…) para después elegir una.
**Antes de tocar cualquier intro, leé `output/intros/README.md`.** Lo mínimo:

- **El registro es `output/intros/intros.json`.** Cuando el autor nombra una intro ("exportá la intro
  social media"), se busca ahí por id, nombre o alias (`python3 scripts/intro.py info "<nombre>"`), y
  de ahí salen su .blend vigente, su escena, sus docs y su carpeta de exports. No se adivina por fecha.
- Cada intro tiene lo suyo: docs y scripts en `output/intros/<id>/`, Blender en
  `BlenderProjects/intros/<id>/`, exports en `BlenderProjects/exports/<id>/`. La V2 es la excepción:
  sus .blend siguen sueltos en `BlenderProjects/` porque moverlos rompe sus rutas.
- **Revisiones externas (FFmpeg, etc.):** registrar todas las entregas de cada pieza en Intros, con el motor, origen, EN/ES, fecha, pasos, dependencias y hashes. Ver el apartado Revisiones con otros motores de `output/intros/README.md`. No confundir .blend vigente con el último montaje.
- **Export:** `python3 scripts/intro.py export <id>` o la pestaña **Intros** del visor. **Intro nueva:**
  `intro.py nueva`. **Variante nueva:** `intro.py variante`, nunca sobrescribir el .blend de otra.

## Reglas del repo que no son obvias

- **Todo puzzle necesita una motivación lógica y deducible** (autor, 2026-11-18). Antes de proponer
  una acción, explicar qué quiere conseguir Cristian, qué sabe el jugador en ese momento y qué
  pista observable permite pensar que esa acción servirá. Las reacciones de los NPCs deben seguir
  sus conocimientos y motivaciones. El absurdo y el humor tienen que respetar la lógica interna
  de la situación. Una combinación de inventario debe permitir anticipar su propósito antes del
  clic. Si necesita una explicación posterior para justificar una actuación sorpresa, revisar el
  planteo y las pistas. Aplicar este criterio a todos los puzzles futuros.
- **El juego salva LA MÚSICA, no solo el rock.** Está centrado en el rock, pero lo perdido es la
  música real de todos los géneros: la IA (música de plástico, sin alma) monopolizó radios, redes y
  plataformas y, con la antena que emite las ondas, la hizo desaparecer. En diálogos y textos sobre
  lo perdido se dice "la música". **#SAVETHEMUSIC** y **#SAVETHEROCKANDROLL** son parte de la
  narrativa. Ver el tema central en la sección 8 de `historia_macro.md`.
- **Nada entra al canon sin aprobación explícita del autor.** Las propuestas viven en `gdd/debates/` y
  `gdd/walkthroughs/` con 🟡; el canon es 📗. Los estados del registro son `aprobado | propuesto | banco
  | archivado | descartado`.
- **Los prompts de Midjourney se versionan, no se sobrescriben** — `## Prompt vigente — vN` arriba y
  `## Versiones anteriores` abajo, **con el motivo de cada caída**. Lo chequea la validación 11.
- **Todo prompt de imagen o video se registra en el historial del visor** con
  `scripts/prompts_registro.py` (→ `gdd/prompts.json`), con fecha, herramienta y modelo:
  - **generado por MCP** (Higgsfield, etc.): `imagen <id> <ruta> --herramienta … --modelo … --job …`
    en cuanto la imagen está en disco — sube la imagen y su prompt juntos.
  - **para generar a mano** (Midjourney web): `nuevo <id> --herramienta midjourney …` queda
    ◐ pendiente; el autor sube la imagen desde el visor y elige de qué prompt salió.
- **Voces de personajes** (autor, 2026-12-16). Consultar `output/audio/voces.json` antes de generar o editar diálogos en Unity, intros y tráilers. Reutilizar por personaje el mismo proveedor, identificador de voz, modelo y tratamiento. Si falta la voz, proponer una prueba y registrarla. No sustituir una voz ya asignada sin acordarlo con el autor. Conservar las referencias de audio.
- **Antes de generar imagen, video o sonido, comparar proveedores y modelos.** Si el mismo modelo
  está disponible por AI/ML API, Google AI u otro proveedor conectado, consultar el precio vigente
  y las promociones en cada uno antes de elegir. Evaluar también qué modelo conviene para la tarea
  concreta, la consistencia con el arte del juego, la posibilidad de corregir el resultado y el
  historial de intentos. El precio más bajo no decide por sí solo: evitar un modelo que reiteradamente
  produce material inutilizable, aunque sea barato. Registrar proveedor, modelo y costo conocido junto
  con la generación para poder comparar resultados posteriores.
- **Al descartar algo, escribí el motivo en su campo `nota`.** Es lo que evita que se vuelva a proponer,
  y es de donde sale la línea "ya descartado" de los encargos.
- **Cuando el autor pide un walkthrough**, es la narración paso a paso de cada acción del protagonista
  —verbo y objeto—, no un resumen de diseño. Van a `gdd/walkthroughs/`.
- **"MP3" y "MP4" son el mismo aparato**: el reproductor de Cristian, `item_mp3` (`item_mp4` está descartado).
  El autor usa los dos nombres indistintamente; no los trates como dos objetos. Las menciones al "MP4" en
  `gdd/ideas/`, `gdd/debates/` y `gdd/opiniones/` son históricas y hablan de este mismo aparato.
- **Las locaciones son lugares reales** de Bahía Blanca y su zona. Ver `gdd/locaciones.md`.
