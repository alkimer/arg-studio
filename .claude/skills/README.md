# Skills de prompting de Midjourney — registro

**Este archivo es la fuente de verdad sobre qué skill usar y qué versión de Midjourney existe.**
Los tres skills de abajo son de terceros y **no se editan**: si hay que corregirlos, la corrección
va acá o en el agente que los consume. Así se pueden re-sincronizar con su origen.

Los consumen `.claude/agents/agente-escenarios.md` y `.claude/agents/agente-personajes.md`.

---

## 1. Estado real de Midjourney — verificado el 2026-08-31

⚠️ **Ningún skill instalado está completamente al día.** Esta tabla manda sobre los tres.

| Hecho | Fecha | Fuente |
|---|---|---|
| **V8.1 es el modelo por defecto** de la cuenta | 2026-06-11 | `updates.midjourney.com` (oficial) |
| **V8.2 es el último modelo** — apunta a estética, calidad y personalización | 2026-07-24 | `updates.midjourney.com/version-8-2/` (oficial) |
| **Edit model de V8.2**: edición por instrucciones, inpainting, outpainting, y **hasta 4 imágenes de referencia a la vez, que *reemplazan* omni-reference**. Soporta personalización, moodboards y `--sref`. Se invoca con `--edit <url>` en Discord o arrastrando a *attach to prompt* | 2026-08-27 | `updates.midjourney.com/edit-model-for-v8/` (oficial) |
| Draft mode para V8.1 | 2026-06-16 | oficial |
| **niji 7** | 2026-01-09 | Wikipedia |
| V8.0 alpha · V8.1 | 2026-03-17 · 2026-04-14 | Wikipedia |
| V7 | 2025-04-04 | Wikipedia |

### Consistencia de personaje — la única decisión que importa antes de generar sprites

| Versión | Mecanismo | Estado |
|---|---|---|
| V6 / V6.1 | `--cref <url>` + `--cw 0-100` | ❌ muerto |
| **V7** | `--oref <url>` + `--ow 0-1000` (Omni Reference) | ✅ existe, **solo en V7** |
| **V8.1 / V8.2** | edit model con hasta 4 imágenes de referencia | ✅ existe, **no es un flag** |

🟢 **DECIDIDO — el proyecto va en V8.2** (decisión del autor, 2026-08-31: quiere la versión más
nueva). Ya está escrito en la Guía de arte de `historia_macro.md`.

**Lo que eso implica, y hay que asumirlo:**

- **Todo prompt escribe `--v 8.2`.** El default de la cuenta es V8.1: sin pinearlo, sale la anterior.
- **La consistencia de personaje no es un parámetro.** Se hace con el edit model, adjuntando hasta 4
  imágenes de referencia en la interfaz — **y eso no queda escrito en el prompt.**
- 🔴 **Por eso todo `.md` de personaje lleva un bloque `⚠️ ADVERTENCIA`** con la imagen madre, el
  orden de pasos y las referencias adjuntas. La plantilla está en `agente-personajes.md`, sección B.
  **Sin ese bloque el prompt miente**: alguien lo pega, le sale otro personaje y no sabe por qué.
- Las referencias adjuntas van además en `metadata.json` → `ui_no_versionable.referencias_adjuntas`.
  **Si esa lista está vacía y el asset existe, el asset no es reproducible.**

⚠️ **Dos cosas sin confirmar, porque `docs.midjourney.com` está detrás de Cloudflare:** el token
exacto `--v 8.2`, y si `--chaos` sigue vivo como flag en V8 o quedó solo como slider *Variety*. Las
dos se verifican en el primer pegado. Si algo falla, **decilo, no lo cambies en silencio.**

### Qué mecanismo existe en cada versión, para no volver a equivocarse

| Versión | Mecanismo | Estado |
|---|---|---|
| V6 / V6.1 | `--cref <url>` + `--cw 0-100` | ❌ muerto |
| V7 | `--oref <url>` + `--ow 0-1000` (Omni Reference) | ❌ no aplica: el proyecto va en V8.2 |
| **V8.1 / V8.2** | **edit model, hasta 4 imágenes de referencia** | ✅ **el que se usa** |

### Cosas que NO existen y no hay que inventar

- `--cref` / `--cw` en V7 ni V8. Son de V6.
- `--oref` en V8. Es de V7.
- **Multi-prompt `::` en V8.** V8 no lo soporta (`midjourney-v8-directing/references/midjourney-v8-2.md`).
  El `SKILL.md` de `midjourney-prompting` lo documenta en detalle: **esa sección no aplica**.
- Códigos de `--sref`, Profile IDs o URLs de referencia inventados. La Guía de arte lo dice
  explícito: *"no inventar `--sref` ni `--seed`"*.

### Controles de V8 que no tienen flag

**Standard/HD** y **Variety** son de interfaz web. No se pueden escribir en el prompt, así que van
anotados en `## Notas de producción` del entregable o el asset no es reproducible.

---

## 2. Los tres skills

### 📗 `midjourney-v8-directing` — **el autorizado para hechos de versión y parámetros**

- **Origen:** `github.com/CeaserHan/midjourney-v8-2-visual-brainstormer`,
  carpeta `skills/directing-midjourney-v8-2-visuals/`
- **Instalado:** 2026-08-31, completo (SKILL.md + 12 referencias + evals)
- **Base de verificación que declara el propio skill:** 2026-08-10, V8.2
- **Idioma:** chino. Los hechos y las tablas se leen igual; su vocabulario de prompt es inglés.

Es el único de los tres al día con V8.x. Qué leer:

| Archivo | Para qué |
|---|---|
| `references/midjourney-v8-2.md` | parámetros y referencias reales de V8.2, rangos de *Stylization* por medio |
| `references/conflict-checking.md` | detectar que el prompt se contradice consigo mismo |
| `references/multi-subject-identity.md` | separar dos personajes sin que salgan clonados |
| `references/camera-and-composition.md` | vocabulario de encuadre |
| `references/reference-translation.md` | convertir *"estilo tipo Jengo"* en rasgos visibles |

**Dos adaptaciones obligatorias — está escrito para otro modo de trabajo:**

1. **No sigas su flujo de dos rondas de tarjetas de selección.** Asume un usuario que todavía no
   decidió época, lugar ni medio. Acá **eso ya está aprobado**: lo fija la Guía de arte de
   `historia_macro.md` y no se renegocia con una tarjeta. Es una **referencia**, no un guion.
2. **Su regla de separar los parámetros del prompt no aplica.** El skill exige que el prompt no
   contenga ningún `--parametro` y que todo vaya en los sliders de la web. Acá los prompts
   **se versionan en archivos y tienen que ser reproducibles solos**: un prompt sin sus parámetros
   no es reproducible. **En arg-studio los parámetros van escritos en el prompt.**

⚠️ **`references/visual-domains.md` no existe.** La línea 28 de su `SKILL.md` lo linkea y el repo
de origen nunca lo publicó — no es un error de la instalación. Para concept art e ilustración usá
`visual-direction-design.md` y `camera-and-composition.md`.

### 📙 `midjourney-iterative-refinement` — metodología de iteración

- **Origen:** `github.com/JustinPerea/midjourney-cc-skill`
- **Instalado:** 2026-08-31, **solo el núcleo manual**
- **Última actualización del origen:** 2026-02 → **documenta V7**

**Instalado:** `knowledge/{v7-parameters,translation-tables,official-docs,failure-modes}.md` y
`rules/core-*.md`.

**NO instalado — los enlaces a estos archivos no van a resolver:**
`knowledge/learned-patterns.md`, `knowledge/keyword-effectiveness.md`,
`knowledge/prompt-templates/`, `rules/learn-*`, `rules/auto-*`, `schema.sql`, `AGENTS.md`.
El bucle de aprendizaje pide MCPs de sqlite y playwright, y la automatización maneja el navegador
sola. **En este repo la memoria son los archivos de `output/` con su sección
`## Versiones anteriores`, no una base sqlite.**

Se instaló por dos cosas concretas:

- **`knowledge/failure-modes.md`** — diagnóstico de por qué un prompt falló.
- **`rules/core-assessment-scoring.md`** y **`rules/core-iteration-framework.md`** — la
  contraparte metodológica de la regla del repo de escribir **por qué** se cayó cada versión.

⚠️ **Su `knowledge/v7-parameters.md` es exhaustivo pero es de V7, y el proyecto va en V8.2: no copies
parámetros de ahí.** Lo que sí sirve y no depende de la versión es el diagnóstico de fallos y el
scoring.

### 📕 `midjourney-prompting` — el original, y está desactualizado

- **Origen:** `awesomeskill.ai/skill/claude-vibes-midjourney-prompting`
- Framework de 7 elementos, tabla de parámetros, vocabulario de cámara y luz.

**Tres cosas suyas son falsas o inaplicables hoy:**

1. *"V7 is Midjourney's latest and most capable model"* → **falso.** Van V8, V8.1 y V8.2.
2. La sección **Multi-Prompts & Weights (`::`)** → **V8 no soporta `::`.**
3. `--niji 6` como versión anime actual → **niji 7** salió en enero de 2026.

Y linkea `reference/parameters.md` y `reference/photography.md`, que **nunca se instalaron**: el
skill es solo su `SKILL.md`. De ahí salía el error de `--cref` en `agente-personajes`.

**Sigue instalado porque su framework de 7 elementos y su vocabulario sirven, y porque es el
tercer punto de vista del modo comparación.** Pero **no es fuente de hechos de versión.**

---

## 3. Modo comparación — "un prompt con cada skill"

Los tres skills escriben prompts distintos para el mismo pedido, y esa diferencia es información:

| Skill | Cómo escribe |
|---|---|
| `midjourney-v8-directing` | descripción visible densa, orden fijo, autochequeo de contradicciones |
| `midjourney-prompting` | 7 elementos, prosa corta y específica, < ~40 palabras |
| `midjourney-iterative-refinement` | stack de keywords, primer intento pensado para puntuarse y iterar |

El contrato está en la sección **Skills de prompting** de cada agente. Reglas que no se negocian:

1. **Mismo escenario, misma Guía de arte, mismos elementos obligatorios** en los tres. Si cambia
   el pedido entre prompts, no estás comparando skills.
2. **Los parámetros van escritos en los tres**, incluido `--v`. Sin eso no son comparables.
3. **El agente no elige por el autor.** Entrega la tabla de diferencias y dice qué esperar de cada
   uno. Elige el autor mirando los renders.
4. **Los tres van al mismo archivo de `output/`**, bajo el único `## Prompt vigente`, como
   candidatos. Cuando el autor elige, los otros dos bajan a `## Versiones anteriores` con el
   motivo — **son versiones caídas, no basura: dicen qué enfoque se probó.**
