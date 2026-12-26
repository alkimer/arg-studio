# arg-studio

> 🇬🇧 [English version](README.md)

Estudio de diseño para **La Babosa: save the music**, una aventura gráfica Point & Click estilo LucasArts
(Unity + plugin *Adventure Creator*).

Esto no es el juego: es el **taller donde se diseña**. Un repo de documentos, más un equipo de
agentes de Claude Code, más scripts que verifican que todo cierre y un visor web para leerlo y
comentarlo.

---

## Qué hace el proyecto

**Una sala de guionistas con IA y una línea de producción para aventuras gráficas point & click:
el autor decide, los agentes hacen el resto.**

Un equipo de agentes escribe y cuida la historia, los puzzles y los personajes; críticos
adversariales y otras IA atacan cada idea; y la automatización maneja Blender y Unity para armar el
juego. Una web local mantiene ordenadas y trazables cada imagen, sprite y prompt.

| Pilar | Qué hace | Con qué |
|-------|----------|---------|
| Sala de guionistas con IA | Cinco agentes autores: director creativo (historia, capítulos, tono), diseñador de puzzles, artista de escenarios, artista de personajes e investigador de referencias | Agentes de Claude Code |
| Críticos adversariales | Cuatro críticos de solo lectura buscan moon logic, dead ends, roturas de canon, personajes que suenan igual y hotspots ilegibles. Un hallazgo sin caso concreto de fallo se descarta | Agentes de Claude Code |
| Debate entre IA | `/debatir` corre ataque → defensa → síntesis; el crítico por defecto es Gemini u OpenAI, así Claude nunca corrige su propio trabajo. `/opinion` pide una segunda mirada externa | `askai.sh` |
| Motor de consistencia de historia y puzzles | Un registro (`entidades.json`) es la única fuente de verdad. 11 validaciones atrapan ids inexistentes, huérfanos, ciclos y cadenas de inventario abiertas, en cada edición y cada commit | `validar.py`, hooks de git |
| Automatización del motor | Maneja Blender y Unity por MCP: armado de escenas, posiciones, cámaras, capturas, configuración de Adventure Creator | MCP de Blender y Unity |
| Estudio visual y laboratorio de prompts | Web local para ordenar imágenes, hojas de sprites y videos por entidad, con el prompt, herramienta, modelo y fecha de cada uno. Los agentes escriben prompts listos para Midjourney, Google Flow, Higgsfield y otros | `gdd_web.py`, `prompts_registro.py` |

Además ya trae: flujo de aprobación del canon (lo descartado guarda su motivo y no vuelve),
encargos con alcance declarado, grafo de dependencias de puzzles en Mermaid, walkthroughs paso a
paso, benchmark contra los clásicos del género, lecciones aprendidas que los agentes leen antes de
cada tarea, prompt embebido dentro del PNG/JPEG, pipeline de sprites (corte de hojas alineado por
los pies y ciclos sacados de video sobre verde), efectos de sonido provisorios sintetizados por
código, íconos y arte de UI procedurales, ingesta de referencias (Pinterest, URLs, YouTube),
papelera con deshacer, manual condensado de Adventure Creator, cinemáticas en Blender con voces
(ElevenLabs, Seed-VC) y un módulo de devlog para YouTube.

**En números, a 2026-10-29:** 9 agentes, 22 scripts, ~890 archivos de arte, sprites y video, 15
debates y opiniones externas registrados, en dos meses de trabajo.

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
| `validar.py` | **El importante.** Valida la integridad referencial del GDD (ids inexistentes, huérfanos, ciclos, cadenas de inventario abiertas) y **genera** `gdd/RELACIONES.md` y `gdd/ESTADO.md`. `--check` solo valida. |
| `gdd_web.py` | Visor y editor web del GDD. Solo stdlib, solo localhost. Lo que edites ahí **se escribe en los archivos del repo**. Personajes e items llevan además una sección **Animaciones y sprite sheets** (ver abajo). |
| `grafo_puzzles.py` | Lee los JSON de puzzles y dibuja el grafo de dependencias en Mermaid + informe de validación (ciclos, items sin origen, variables muertas). |
| `cortar_spritesheet.py` | Corta una hoja de sprites en frames sueltos, por grilla o detectándolos solo (numpy + Pillow + scipy). Los deja del mismo tamaño y **alineados por los pies**. Se usa desde el visor o desde la terminal. |
| `embed_prompt_metadata.py` | Embebe el prompt de Midjourney **dentro** del PNG/JPEG (más un sidecar `.prompt.json`). Sin esto, a los tres meses nadie sabe con qué prompt salió esa imagen. |
| `prompts_registro.py` | Historial de prompts por entidad, y de qué prompt salió cada imagen (→ `gdd/prompts.json`). |
| `askai.sh` | Pide opinión a otra IA. `-m rapido|profundo` elige el modelo (Flash para iterar diálogos y chistes, Argon para auditar). Siempre manda `.claude/gemini_biblia.md` (el juego y el tono). `-r` reutiliza un crítico como system prompt. Las respuestas van a `gdd/opiniones/` marcadas como externas y **no aprobadas**. |
| `refimg.sh` | Descarga imágenes de referencia (URL, YouTube por corte de escena, o búsqueda) y registra de dónde salió cada una en `_fuentes.tsv`. |
| `pinterest_dl.py` | Baja todas las imágenes de un board de Pinterest en la máxima resolución disponible. |
| `sprites_video.py` | Arma los sprites de un personaje a partir de videos sobre verde, leyendo con ffmpeg solo los cuadros que usa cada ciclo. |
| `sfx_*.py` | Efectos de sonido provisorios sintetizados por código (puerta con llave, intercomunicador, inventario, pisadas), hasta que haya grabados. |
| `icono_arrastrar.py`, `ui_cajonera.py`, `sombras_objetos.py` | Arte procedural: íconos de verbo al estilo de Adventure Creator, arte de menús y sombras de piso para objetos separados del fondo pintado. |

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

### Subir muchos archivos de una vez

Tanto la galería de imágenes como la sección de animaciones aceptan **varios archivos en una
tanda**: se arrastran sobre la zona punteada, o se eligen todos juntos en el diálogo.

- Se suben **de a uno, en serie**, con un contador de progreso (`subiendo 3 de 12…`). Uno que falla
  no se lleva puesta la tanda: al final se listan los que no entraron **y por qué**.
- **Los datos del formulario se aplican a toda la tanda** — el prompt en imágenes; el nombre de
  animación, estado, dirección, fps y loop en animaciones. Si son de prompts distintos, conviene
  subirlas por separado o cargar el prompt después en el panel de cada una.
- Los nombres repetidos se resuelven solos (`lote_a.png`, `lote_a_2.png`), así que arrastrar dos
  veces lo mismo no pisa nada.

### Todo lo que sube el visor entra a git solo

Una imagen subida desde la web no la agregaba nadie: no estaba ignorada, simplemente nunca se le
hacía `git add`, y se quedaba fuera del repo hasta que alguien se acordaba. **Un asset de arte que
nunca entró a git no se recupera de ningún lado.**

Ahora el visor hace `git add` de lo que escribe: la imagen o animación subida, su sidecar
`.prompt.json`, los frames de un corte, el registro que tocó, y la baja cuando algo va a la
papelera. Al deshacer, vuelve al índice.

⚠️ **`add`, nunca `commit`.** El commit lo hacés vos cuando querés, y siempre por ruta exacta —
nunca `git add -A` sobre todo el repo — para no pisar lo que tuvieras preparado.

### Borrar imágenes y animaciones desde el visor

El panel de cada imagen, hoja, video o atlas tiene un botón **borrar** — y en este repo
**borrar no borra**: mueve el archivo a `.papelera/` (ignorada por git) y deja un manifiesto con
de dónde salió. Después del borrado aparece **deshacer**, y también se puede restaurar más tarde:
un asset de arte perdido no se recupera de ningún lado, así que el camino de vuelta existe siempre.

Se va a la papelera **todo lo que acompaña al archivo**, no sólo el archivo:

- su sidecar `.prompt.json`,
- si es una hoja de sprites, su carpeta `<hoja>_frames/` — borrar la hoja y dejar los frames
  huérfanos sería peor que no borrar nada,
- su ficha del registro (prompt y comentarios), que vuelve entera al deshacer,
- y si era **la imagen elegida de la entidad**, ese campo se limpia en `entidades.json` para que la
  tarjeta no quede apuntando a un archivo que no está. Al deshacer, vuelve a ser la imagen.

🔒 **Sólo se pueden borrar archivos de `output/` y `docs/referencias/`.** El registro, las fichas y
los scripts no se tocan desde la web, y las rutas con `..` se rechazan.

### Crear entidades desde el visor

Cada grilla tiene **+ nuevo escenario / personaje / item / puzzle / mapa**. El alta escribe en
`gdd/entidades.json` y respeta las mismas reglas que `validar.py`, así que no se puede dejar el
registro roto desde la web:

- **El id sale del nombre y se ve antes de crear.** `La Morgue del Ñandú` → `esc_la_morgue_del_nandu`:
  minúsculas, sin acentos, snake_case, con el prefijo que le toca al tipo. Se puede pisar a mano, y
  si choca con uno que ya existe se marca en rojo. Renombrar después toca el registro, las fichas y
  la prosa — por eso se muestra antes y no después.
- **Se rechaza** un id repetido (aunque sea de otro tipo, o un alias), un estado que no esté en la
  lista, una entidad sin nombre legible, y **una referencia a un id que no existe** — `escenario`,
  `escenarios`, `npcs` y las demás se verifican contra el registro al crear.
- **Nace `propuesto`.** Al canon lo pasa el autor, no el formulario.
- La ficha `.md` no se crea en el alta: se escribe después desde el detalle de la entidad.

### Animaciones y sprite sheets

`npc_*` e `item_*` tienen una sección propia en el visor, separada de la galería de imágenes.
Los archivos van a `output/<tipo>/<id>/animaciones/` y **no aparecen entre las imágenes**: una
hoja de sprites es un `.png`, y mezclada con el concept art no se distingue de un dibujo suelto.

Se aceptan cuatro clases de archivo, y las tres primeras son el mismo asset visto de tres formas:

| Clase | Formatos | Para qué |
|-------|----------|----------|
| **hoja de sprites** | `.png` `.webp` | La grilla de frames que consume Adventure Creator |
| **preview animado** | `.gif` `.apng` | Ver el ciclo moviéndose sin abrir Unity |
| **video** | `.mp4` `.webm` | Captura de la animación ya montada |
| **atlas de datos** | `.json` | Aseprite o TexturePacker. Los frames se cuentan solos |

**Los archivos que comparten nombre de animación se agrupan.** Si la hoja, el preview y el atlas
se llaman todos `walk_e`, el visor los muestra como una sola animación con tres archivos — que es
como hay que mirarlos. La ficha de cada uno (estado del personaje, dirección, frames, columnas,
filas, fps, loop, notas) se guarda en `gdd/animaciones.json`.

**Y no hace falta recortar a mano.** En el panel de cualquier hoja hay un botón **cortar en
sprites**, que deja los frames en `<hoja>_frames/` junto con un `frames.json`:

- **Modo grilla** — usa las columnas × filas de la ficha. Descarta las celdas vacías: una tira de
  8 × 2 con 13 frames deja 3 celdas sin nada, y esas no son frames.
- **Modo auto** — cuando no hay grilla. Detecta cada sprite por el canal alfa (o por el color de
  fondo, si la hoja vino sin transparencia), descarta las manchas de ruido y los ordena en orden de
  lectura: fila por fila, de izquierda a derecha.
- **Todos los frames salen del mismo tamaño y apoyados abajo.** Un recorte ajustado a cada sprite
  se ve bien de a uno y **tiembla** al animarlo; alinear los pies es lo que hace que un ciclo de
  caminata camine.
- Volver a cortar **pisa** el corte anterior, así que no quedan frames viejos mezclados con nuevos.
- Los frames recortados no se listan como animaciones sueltas: cuelgan de su hoja.

📌 **El tamaño de frame no se carga a mano: se calcula** dividiendo la hoja por columnas × filas,
y el visor avisa si no divide exacto — que es el error que después sale como un recorte corrido
en Unity, y ahí ya no se sabe de dónde vino.

### Comentarios del autor

En `gdd/ESTADO.md` hay una sección **Comentarios del autor**, escritos desde el visor web y
guardados en `gdd/comentarios.json`. Para los agentes son **instrucciones, no sugerencias**. Todos
leen `ESTADO.md` antes de tocar una entidad.

### Bandas en el juego

La pestaña **Bandas** registra las bandas reales que suenan en los parlantes del juego en lugar de
Kelin Duma (diseño en `gdd/bandas_en_el_juego.md`). Cada banda tiene país, ciudad, género, tema,
uso (misión secundaria o hacer recordar a un NPC), su **mp3** y un **QR** a su web o playlist. Se
guarda en `gdd/bandas.json` y los archivos en `output/bandas/<id>/`.

🔒 **Una banda no pasa a *aprobada* sin licencia firmada, música hecha por humanos y el mp3**, y una
*rechazada* lleva el motivo. Lo controla el servidor, no el formulario.

### Los MP3 del reproductor del juego

La pestaña **Reproductor** administra lo que Cristian lleva en el MP3: sube mp3 y zips, baja el audio de
YouTube, y crea, renombra, mueve y borra temas y carpetas. Trabaja directo sobre
`Assets/StreamingAssets/Musica` del proyecto de Unity (`scripts/musica_juego.py`); lo borrado va a
`.papelera/musica/`. Necesita `ffmpeg` y `yt-dlp`: si YouTube da error 403, `brew upgrade yt-dlp`.

---

## Red de seguridad

- **Hook `PostToolUse`** (`.claude/settings.json`): cada `Write`/`Edit` en `gdd/` o `output/` dispara
  `validar.py --check`. Si la integridad se rompe, el agente se entera en el momento.
- **Hook de git `pre-commit`**: bloquea el commit si el GDD tiene errores.
  Instalar una vez: `git config core.hooksPath .githooks`
- **`.env`** lleva todas las claves de API y está en `.gitignore`. Copiá `.env.example` y poné las
  tuyas. `.claude/ai_providers.json` solo tiene proveedores y modelos.

---

## Convenciones

- **Ids:** `snake_case`, sin acentos, con prefijo — `esc_`, `npc_`, `item_`, `puz_`. **Un id, un asset.**
- **Estados:** 🟢 aprobado · 🟡 propuesto · 🔵 banco (creado sin usar) · ⚫ descartado o archivado.
  Lo descartado se conserva con el motivo.
- **Versiones de la idea:** `idea_vNN.md`, la de número más alto es la vigente. Las anteriores son
  inmutables: son el historial de por qué el juego es como es.
- **Rondas:** las decisiones se citan por ronda (`R9`) para no rediscutirlas en tres meses.
