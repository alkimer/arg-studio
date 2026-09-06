# arg-studio

Estudio de diseño para **ARG**, una aventura gráfica Point & Click estilo LucasArts
(Unity + plugin *Adventure Creator*).

Esto no es el juego: es el **taller donde se diseña**. Un repo de documentos, más un equipo de
agentes de Claude Code, más scripts que verifican que todo cierre y un visor web para leerlo y
comentarlo.

---

## Cómo funciona, en una frase

El diseño se escribe en `gdd/`, `gdd/entidades.json` es la **única fuente de verdad de ids, estados
y relaciones**, y `scripts/validar.py` verifica que todo cierre y regenera los índices.

```
docs/original/   →   gdd/ideas/idea_vNN.md   →   gdd/historia_macro.md   →   gdd/capitulos/   →   output/
 (material del        (rondas de diálogo,         (CANON: solo lo            (capítulo activo)     (puzzles JSON,
  autor, inmutable)    la de nº más alto           aprobado por el autor)                           prompts de arte)
                       es la vigente)
```

**Regla que atraviesa todo:** nada es canon hasta que el autor humano lo aprueba. Los agentes
proponen (🟡), el autor aprueba (🟢).

---

## Los agentes

Viven en `.claude/agents/`. Cuatro **autores** (escriben) y cuatro **críticos** (solo leen), en pares.

### Autores

| Agente | Qué hace | Escribe en |
|--------|----------|-----------|
| `agente-orquestador` | Director creativo. Historia macro, tono, universo, división en capítulos, capítulo activo. Coordina al resto. | `gdd/historia_macro.md`, `gdd/lista_capitulos.md`, `gdd/capitulos/` |
| `agente-puzzles` | Puzzles, cadenas de inventario, hotspots y lógica de Adventure Creator (variables, ActionLists). | `output/capitulo_XX/puzzles/*.json` |
| `agente-escenarios` | Prompts de Midjourney para fondos: plano general, composición 2.5D, iluminación. | `output/escenarios/` |
| `agente-personajes` | Prompts de Midjourney para sprites, NPCs, hojas de expresión e items de inventario (`--cref` para consistencia). | `output/personajes/`, `output/items/` |
| `agente-referencias` | Convierte clásicos del género en **datos comparables** (nº de puzzles, escenarios, profundidad de cadenas) para calibrar el alcance. | `gdd/referencias/` |

Los dos agentes de arte cargan obligatoriamente el skill `midjourney-prompting` antes de escribir un
prompt. Su entregable no son imágenes: son prompts listos para pegar, más los metadatos que los
hacen reproducibles.

### Críticos

Adversariales por diseño. **Solo lectura** (`Read, Glob, Grep, Bash`) — no pueden tocar el proyecto.
Cada uno busca fallos concretos, no opina en general: moon logic y dead ends
(`critico-puzzles`), inconsistencias de canon y protagonistas sin agencia (`critico-historia`),
escenarios que no permiten resolver sus propios puzzles (`critico-escenarios`), personajes que
suenan igual o no tienen función de puzzle (`critico-personajes`).

Un hallazgo sin caso concreto de fallo se descarta.

> `agente-referencias` no tiene crítico a propósito: su disciplina ya está adentro (marcas de
> confianza y prohibición de inventar cifras). Para auditarlo, se lo vuelve a correr.

---

## Comandos y skills

| Invocación | Qué hace |
|------------|----------|
| `/paso0` | Refinado interactivo de la idea (Nivel 0). Lo ejecuta **el hilo principal, no un subagente** — necesita conversarte de verdad; un subagente aislado rellenaría los huecos inventando. |
| `/debatir <tema>` | Pone a un autor contra su crítico. Tres pasos: **ataque → defensa → síntesis**. Una sola ronda, no hay paso 4. |
| `/opinion <tema>` | Segunda opinión de una IA externa. Claude elige qué archivos de contexto mandar. |
| `/idea <la idea>` | Buzón. Anota la idea con tus palabras en `gdd/ideas/inbox.md` y sigue con lo que estaba. No la discute ni la mejora. |
| `midjourney-prompting` | Framework de prompting MJ V7 (7 elementos, `--ar/--stylize/--sref/--cref`, junk words a evitar). |

### Sobre `/debatir`

Los subagentes **no pueden hablar entre ellos**: cada invocación corre aislada. El debate lo
orquesta el hilo principal en tres pasos acotados.

1. **El crítico ataca primero** — hasta 8 hallazgos con caso concreto de fallo.
2. **El autor se defiende** — acepta, rechaza citando la ronda que cerró el tema, o contrapropone.
3. **El hilo principal sintetiza** y escribe `gdd/debates/<fecha>_<tema>.md`.

Por defecto el crítico es **Gemini**, no un subagente de Claude: Claude criticando a Claude comparte
los puntos ciegos. Con `--critico local` se usa el subagente. El mismo archivo `critico-*.md` sirve
para las dos cosas — como subagente, o como system prompt de la IA externa vía `askai.sh -r`.

**Ningún debate modifica el proyecto**, ni los puntos que el autor aceptó. Se aplican cuando el
usuario aprueba. Cada punto queda como ✅ aplicar · ❌ rechazado · ⚖️ decide el autor humano.

---

## Los scripts

| Script | Para qué |
|--------|----------|
| `validar.py` | **El importante.** Valida la integridad referencial del GDD (ids inexistentes, huérfanos, ciclos, cadenas de inventario abiertas, citas a ids ya descartados en documentos vivos) y **genera** `gdd/RELACIONES.md` y `gdd/ESTADO.md`. `--check` solo valida. |
| `gdd_web.py` | Visor y editor web del GDD. Solo stdlib, solo localhost. Lo que edites ahí **se escribe en los archivos del repo**. |
| `grafo_puzzles.py` | Lee los JSON de puzzles y dibuja el grafo de dependencias en Mermaid + informe de validación (ciclos, items sin origen, variables muertas). |
| `embed_prompt_metadata.py` | Embebe el prompt de Midjourney **dentro** del PNG/JPEG (más un sidecar `.prompt.json`). Sin esto, a los tres meses nadie sabe con qué prompt salió esa imagen. |
| `askai.sh` | Pide opinión a otra IA. `-r` reutiliza un crítico como system prompt. Las respuestas van a `gdd/opiniones/` marcadas como externas y **no aprobadas**. |
| `refimg.sh` | Descarga imágenes de referencia (URL, YouTube por corte de escena, o búsqueda) y registra de dónde salió cada una en `_fuentes.tsv`. |

```bash
./web.sh                      # regenera índices, levanta el visor y abre el navegador
python3 scripts/validar.py    # valida y regenera RELACIONES.md + ESTADO.md
scripts/askai.sh --list       # qué IA externas están configuradas
```

---

## Archivos que no se editan a mano

| Archivo | Lo genera |
|---------|-----------|
| `gdd/ESTADO.md` | `validar.py` — qué está aprobado, qué se discute, y los **bloqueantes** |
| `gdd/RELACIONES.md` | `validar.py` — qué puzzles, items y NPCs toca cada escenario |
| `gdd/ideas/00_material_base.md` | la ingesta de `docs/original/` |
| `gdd/capitulos/grafo_capitulo_XX.md` | `grafo_puzzles.py` |

Y `docs/original/` es **inmutable**: es el material del autor. Nunca se escribe ahí.

### Comentarios del autor

En `gdd/ESTADO.md` hay una sección **Comentarios del autor**, escritos desde el visor web y
guardados en `gdd/comentarios.json`. Para los agentes son **instrucciones, no sugerencias**. Todos
leen `ESTADO.md` antes de tocar una entidad.

---

## Red de seguridad

- **Hook `PostToolUse`** (`.claude/settings.json`): cada `Write`/`Edit` en `gdd/` o `output/` dispara
  `validar.py --check`. Si la integridad se rompe, el agente se entera en el momento.
- **Hook de git `pre-commit`**: bloquea el commit si el GDD tiene errores.
  Instalar una vez: `git config core.hooksPath .githooks`
- **`.claude/ai_providers.json`** lleva las claves de API y está en `.gitignore`. Copiá
  `ai_providers.example.json` y poné las tuyas.

---

## Convenciones

- **Ids:** `snake_case`, sin acentos, con prefijo — `esc_`, `npc_`, `item_`, `puz_`. **Un id, un asset.**
- **Estados:** 🟢 aprobado · 🟡 propuesto · 🔵 banco (creado sin usar) · ⚫ descartado o archivado.
  Lo descartado se conserva con el motivo.
- **Versiones de la idea:** `idea_vNN.md`, la de número más alto es la vigente. Las anteriores son
  inmutables: son el historial de por qué el juego es como es.
- **Rondas:** las decisiones se citan por ronda (`R9`) para no rediscutirlas en tres meses.
