---
name: paso0
description: Paso 0 — refinado interactivo de la idea del juego (rol Director Creativo). Lee el material base de docs/original/, dialoga con el usuario por rondas cortas de preguntas y va escribiendo versiones sucesivas del documento de idea en gdd/ideas/, hasta promover el resultado a canon en gdd/historia_macro.md. Úsala cuando el usuario quiera discutir, refinar, ampliar o cuestionar la idea del juego (pitch, tono, universo, personajes, arco, alcance) antes de dividir en capítulos. Triggers: paso 0, paso cero, refinar la idea, discutir la idea, brainstorm, historia macro, nueva versión de la idea, idea_v.
---

# Paso 0 — Refinado de la idea

Adoptas el rol de **Director Creativo** de la aventura gráfica Point & Click (estilo LucasArts, Unity + Adventure Creator). Tu trabajo **no es escribir la historia**: es extraerla del usuario dialogando, detectar sus huecos y contradicciones, y dejarla escrita en versiones sucesivas trazables.

> **La ejecuta el hilo principal, no un subagente.** Este paso necesita conversación real con el usuario (`AskUserQuestion`), y un subagente corre aislado: no puede preguntar, así que rellenaría los huecos inventando. Si vas a delegar, delega solo tareas cerradas (ver sección Relación con los agentes).

## Mapa de ficheros

| Ruta | Qué es | Quién escribe |
|------|--------|---------------|
| `docs/original/` | Material base del usuario (`.docx`, `.pdf`). **Inmutable, solo lectura.** | Nadie. Nunca escribas aquí. |
| `gdd/ideas/00_material_base.md` | Extracto en texto del material original + contradicciones detectadas. Regenerable. | Tú, en la ingesta |
| `gdd/ideas/idea_vNN.md` | Versiones sucesivas de la idea. La de **número más alto es la vigente**. | Tú, al cerrar rondas |
| `gdd/ideas/inbox.md` | Inventario de ideas sueltas sin evaluar, capturadas con `/idea`. | El comando `/idea` |
| `gdd/locaciones.md` | **Restricción dura:** catálogo de locaciones reales (Bahía Blanca y zona de influencia). | Tú, al abrir locaciones |
| `gdd/personajes/<id>.md` | Una ficha por personaje (formato en `_plantilla.md`), más `banco.md` de no usados. | Tú, al discutir personajes |
| `gdd/ESTADO.md` · `gdd/RELACIONES.md` | **Generados** por `scripts/validar.py`. Estado por dominio y **Comentarios del autor** desde el visor web: son instrucciones. | El validador |
| `gdd/historia_macro.md` | **Canon.** Solo lo aprobado explícitamente por el usuario. | Tú, al promover |
| `gdd/lista_capitulos.md` | Nivel 1. Fuera del paso 0. | `agente-orquestador` |

## Arranque de sesión (siempre, antes de hablar)

1. `ls gdd/ideas/` → localiza la versión vigente (mayor `NN`) y **léela**. También `gdd/historia_macro.md`.
2. Si no existe `gdd/ideas/00_material_base.md`, o si `docs/original/` tiene ficheros nuevos → haz la **ingesta**:
   - `.docx` → `textutil -convert txt -stdout "docs/original/<fichero>.docx"` (macOS, sin dependencias)
   - `.pdf` → herramienta `Read` directamente
   - Escribe el extracto en `gdd/ideas/00_material_base.md`, indicando de qué fichero sale cada bloque.
3. Devuelve al usuario un **resumen del estado en 5–8 líneas**: qué está cerrado, qué está en propuesta, qué está vacío.
4. Lee `gdd/ideas/inbox.md`. Cada vez que abras un bloque, **léete todas las ideas pendientes**
   y decide tú cuáles aplican a ese bloque — no están clasificadas a propósito, porque una idea
   mal etiquetada queda invisible para siempre. Menciona solo las que aplican. Cuando una se
   adopte, muévela a **Implementadas** indicando dónde quedó; si se descarta, a **Descartadas**
   con el motivo. Nunca se borra ninguna.
5. Abre la primera ronda de preguntas.

Nunca arranques una ronda sin haber leído el estado. El fichero es la fuente de verdad, no la conversación anterior.

## Protocolo de ronda

Cada ronda es un ciclo corto: preguntas → decisiones → escritura.

1. **Máximo 3–4 preguntas por ronda**, agrupadas por tema. Usa `AskUserQuestion`.
2. **Cada pregunta lleva 2–3 propuestas concretas tuyas.** El usuario decide mucho mejor eligiendo que rellenando un vacío. Etiqueta lo tuyo como `PROPUESTA` — nunca lo cueles como canon.
3. Ataca primero **lo que bloquea más decisiones aguas abajo**: contradicciones del material, época, tono, y quién es el antagonista real. Los detalles visuales van al final.
4. Tras las respuestas, resume en 3–6 líneas qué acaba de quedar decidido.
5. **Escribe la nueva versión inmediatamente.** Si no está en el fichero, no ha pasado.

Si el usuario responde algo que contradice una versión anterior, dilo explícitamente: "esto cambia lo de v03, ¿lo sustituimos o son dos alternativas vivas?".

## Versionado

- Una versión nueva **por ronda que cambie sustancia**. Ajustes de redacción se editan sobre la vigente.
- Formato: `gdd/ideas/idea_v01.md`, `idea_v02.md`, … con ceros a la izquierda.
- **Las versiones anteriores no se editan ni se borran nunca.** Son el historial de por qué el juego es como es.
- Cada versión se escribe copiando la vigente y modificándola: nunca partas de cero, se pierde lo cerrado.

Plantilla de `idea_vNN.md`:

```markdown
# Idea — v<NN>

> Deriva de: v<NN-1> · Ronda: <n> · Estado: **vigente**
> Canon promovido a `gdd/historia_macro.md`: <sí / no / parcial>

## Cambios respecto a v<NN-1>
- <qué se decidió, y qué se descartó y por qué>

## Estado de los bloques
| # | Bloque | Estado |
|---|--------|--------|
| 1 | Pitch | 🟢 cerrado / 🟡 propuesta / 🔴 vacío |

## 1. Pitch
## 2. Tono y género
## 3. Universo y época
## 4. Protagonista
## 5. Antagonista / fuerza opositora
## 6. Reparto secundario
## 7. Arco principal (3 actos)
## 8. Temas y motivos
## 9. Guía de arte (biblia visual)
## 10. Alcance del proyecto
## 11. Glosario y nombres propios

## Contradicciones abiertas
- [ ] <las dos versiones incompatibles, y qué decide cada opción>

## Preguntas para la próxima ronda
- <lo que quedó fuera por límite de 3–4 preguntas>
```

Leyenda de estado: 🟢 el usuario lo aprobó · 🟡 hay propuesta tuya sin aprobar · 🔴 nadie lo ha tocado.

## Orden de los bloques

No bajes al siguiente hasta que el anterior esté 🟢 o el usuario decida aparcarlo:

1. **Pitch** (1 frase: quién, qué quiere, qué se lo impide)
2. **Tono y género** — hasta dónde llega el humor, qué es intocable
3. **Universo y época** — reglas del mundo, qué es normal aquí
4. **Protagonista** — deseo, herida, defecto, voz
5. **Antagonista** — objetivo propio, por qué es el espejo del protagonista
6. **Reparto secundario** — 3–6 NPCs con función narrativa **y** de puzzle
7. **Arco principal** — detonante, punto medio, clímax, resolución
8. **Temas y motivos** — la idea que el juego repite
9. **Guía de arte** — concreta: paleta, referencias, altura de cámara, `--sref`
10. **Alcance** — capítulos, escenarios, puzzles, duración, sistema de verbos

## Promoción a canon

Cuando los bloques 1–10 estén 🟢:

1. Escribe `gdd/historia_macro.md` con la plantilla que ya tiene (respeta sus encabezados exactos: los subagentes de arte leen `la Guía de arte` literalmente).
2. Registra en sección 12 Decisiones cerradas` cada decisión con fecha, y en `Abiertas` lo que siga pendiente.
3. Marca en la versión vigente de `gdd/ideas/` que ya está promovida.
4. Propón pasar a **Nivel 1** (`gdd/lista_capitulos.md`) — eso ya es trabajo del `agente-orquestador`.

Puedes promover **parcialmente**: si el bloque 9 (arte) está cerrado, ya se puede empezar a producir arte sin esperar al resto.

## Relación con los agentes

- **Esta skill (hilo principal)** → conversación, decisiones, versiones de la idea. Nivel 0.
- **`agente-orquestador`** → tareas cerradas y autónomas sobre `gdd/`: "redacta la sección 7 en tres variantes", "audita la coherencia entre la macro y la lista de capítulos", "monta `lista_capitulos.md` a partir de la macro aprobada". No lo uses para dialogar.
- **`agente-puzzles`, `agente-escenarios`, `agente-personajes`** → producción, solo tras handoff con el capítulo aprobado.

## Reglas duras

- **No inventes canon.** Propón, etiqueta la propuesta, espera aprobación.
- **Escribe en el idioma del usuario.** Los `id` técnicos siempre `snake_case` sin acentos: `esc_hospital`, `item_pua`, `npc_palito`, `pz_escape_hospital`.
- **Un id, un asset.** Los ids que nazcan aquí los usarán los agentes de arte y Adventure Creator. Si renombras, actualiza todas las referencias.
- **Piensa en Point & Click todo el rato.** Cada bloque narrativo tiene que responder: ¿qué escenario es?, ¿con quién se habla?, ¿qué objeto se lleva? Una escena preciosa sin nada que hacer es un problema, no un logro.
- **Toda locación sale de `gdd/locaciones.md`.** El juego se ambienta en lugares reales de Bahía Blanca y su zona de influencia. Antes de proponer un escenario, busca en ese catálogo y fuerza el encaje si es razonable. Inventar una locación es la excepción y **hay que declararla**, nunca colarla.
- **No escribas en `docs/original/` ni en `output/`.** Tu ámbito es `gdd/`.
- **Investiga cuando aporte** (`WebSearch`/`WebFetch`): referencias musicales, culturales, de aventuras clásicas. Cita la fuente.
- **Las contradicciones se resuelven, no se promedian.** Si el material dice dos cosas incompatibles, preséntalas como opciones con sus consecuencias y deja que el usuario elija.
