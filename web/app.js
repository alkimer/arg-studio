// app.js — visor/editor del GDD de ARG.
// Todo lo que se edita acá se escribe en los archivos del repo vía la API.

const $ = (s, r = document) => r.querySelector(s);
const el = (t, a = {}, ...kids) => {
  const n = document.createElement(t);
  for (const [k, v] of Object.entries(a)) {
    if (k === "class") n.className = v;
    else if (k === "html") n.innerHTML = v;
    else if (k.startsWith("on")) n.addEventListener(k.slice(2), v);
    else if (v !== null && v !== undefined) n.setAttribute(k, v);
  }
  for (const c of kids.flat()) if (c != null) n.append(c.nodeType ? c : String(c));
  return n;
};
// ── Idioma de la INTERFAZ (menús, botones, avisos). Lo interno —fichas, guiones,
// nombres de entidades, prompts, rutas— no se traduce: es el contenido del repo.
// Las claves son el texto en castellano; si una no está en EN, se ve en castellano.
let IDIOMA = (() => { try { return localStorage.getItem("idioma") || "es"; } catch (_) { return "es"; } })();
const t = (s, v) => {
  let r = (IDIOMA === "en" && EN[s]) || s;
  if (v) r = r.replace(/\{(\w+)\}/g, (m, k) => (k in v ? v[k] : m));
  return r;
};
const t_ = t;
// Diccionarios de etiquetas (TITULOS, SINGULAR…): se leen traducidos sin tocar
// cada lugar donde se usan.
const traducible = (o) => new Proxy(o, {
  get: (obj, k) => (typeof obj[k] === "string" ? t(obj[k]) : obj[k]) });

function ponerIdioma(lang, repintar = true) {
  IDIOMA = lang === "en" ? "en" : "es";
  try { localStorage.setItem("idioma", IDIOMA); } catch (_) { /* sin storage: dura la sesión */ }
  document.documentElement.lang = IDIOMA;
  document.title = t("La Babosa: Save the music · GDD");
  for (const n of document.querySelectorAll("[data-t]")) n.textContent = t(n.dataset.t);
  for (const n of document.querySelectorAll("[data-t-title]")) n.title = t(n.dataset.tTitle);
  for (const b of document.querySelectorAll("button[data-idioma]"))
    b.setAttribute("aria-pressed", String(b.dataset.idioma === IDIOMA));
  if (repintar && D) { pintarSub(); ruta(); }
}

const EN = {
  // encabezado y navegación
  "La Babosa: Save the music · GDD": "La Babosa: Save the music · GDD",
  "cargando…": "loading…",
  "Panel": "Dashboard", "Mapas": "Maps", "Escenarios": "Scenes", "Personajes": "Characters",
  "Items": "Items", "Puzzles": "Puzzles", "Cinemáticas": "Cutscenes", "Pendientes": "To do",
  "Lecciones": "Lessons", "Bandas": "Bands", "Canciones": "Songs", "Intros": "Intros", "Reproductor": "Player",
  "MP3 del reproductor del juego": "In-game player MP3s",
  "Lo que hay en el MP3 de Cristian. Cada carpeta es un artista en la pantalla del aparato y los temas salen en orden alfabético por nombre de archivo. Los cambios se ven la próxima vez que se abre el reproductor en el juego.":
    "What's on Cristian's MP3 player. Each folder is an artist on the device screen, and songs are listed alphabetically by file name. Changes show up the next time the player is opened in the game.",
  "{c} carpetas · {n} temas · {p}": "{c} folders · {n} songs · {p}", "Guardar en": "Save to", "+ carpeta nueva…": "+ new folder…",
  "Nombre de la carpeta nueva": "New folder name", "Dirección de YouTube": "YouTube URL",
  "Nombre del tema (opcional)": "Song name (optional)", "el título del video": "the video's title",
  "📻 Es una radio: bajar hasta": "📻 It's a radio: download up to", "canciones (esta y las próximas)": "songs (this one and the next ones)",
  "bajar la lista entera": "download the whole playlist", "bajar mp3": "download mp3",
  "Arrastrá acá los mp3 o un .zip (también convierte wav, flac, m4a y ogg), o hacé clic para elegirlos": "Drop mp3s or a .zip here (wav, flac, m4a and ogg get converted), or click to choose",
  "elegí archivos primero": "choose files first", "pegá una dirección de YouTube": "paste a YouTube URL",
  "falta el nombre de la carpeta": "the folder name is missing",
  "✓ {n} agregados": "✓ {n} added", "{n} ya estaban": "{n} already there", "{n} no entraron": "{n} failed",
  "Descargas de YouTube": "YouTube downloads", "bajando": "downloading", "lista": "done", "falló": "failed", "cancelada": "cancelled",
  "🔒 la usa un puzzle": "🔒 used by a puzzle",
  "Está atada a la variable «MP3 {x}» del juego: no se puede renombrar, borrar ni dejar vacía.": "Tied to the game variable “MP3 {x}”: it can't be renamed, deleted or left empty.",
  "Carpeta vacía: no aparece en el reproductor hasta que tenga un tema.": "Empty folder: it won't show in the player until it has a song.",
  "renombrar": "rename", "escuchar": "play", "Mover a": "Move to", "{n} elegidos": "{n} selected", "mover": "move", "quitar selección": "clear selection",
  "¿Mandar {n} tema(s) a la papelera?": "Move {n} song(s) to the trash?", "¿Mandar la carpeta {x} y sus {n} temas a la papelera?": "Move folder {x} and its {n} songs to the trash?",
  "Papelera ({n})": "Trash ({n})", "restaurar": "restore", "carpeta": "folder",
  "El juego corre también en Windows: los signos : ? * / se cambian o se sacan del nombre.": "The game also runs on Windows: the characters : ? * / are replaced or removed from names.",
  "Tema claro/oscuro": "Light/dark theme",
  "{n} entidades": "{n} entities", "{n} aviso(s)": "{n} warning(s)", "todo cierra": "all consistent",
  "{n} error(es)": "{n} error(s)",
  // errores
  "Se rompió algo: ": "Something broke: ", "cerrar": "close", "cerrar ✕": "close ✕",
  "no pude hablar con el servidor ({r})": "couldn't reach the server ({r})",
  "sin conexión con el servidor": "no connection to the server",
  "no pude abrir {x}: ": "couldn't open {x}: ",
  // lightbox
  "copiar ruta": "copy path", "copiar ruta completa": "copy full path",
  "copiar path": "copy path", "copiado": "copied",
  "clic: ruta completa · Shift+clic: ruta del repo": "click: full path · Shift+click: repo path",
  "ruta del repo copiada": "repo path copied", "ruta completa copiada": "full path copied",
  "clic para ver a pantalla completa": "click to view full screen", "sin imagen": "no image",
  // estados
  "aprobado": "approved", "propuesto": "proposed", "en banco": "on hold",
  "archivado": "archived", "descartado": "discarded",
  "◐ pendiente": "◐ pending", "✓ generado": "✓ generated", "✕ descartado": "✕ discarded",
  // panel
  "aprobados de {n} · {p} en discusión": "approved of {n} · {p} under discussion",
  "Mapa general": "World map", "ver / cambiar imagen": "view / change image",
  "los {n} mapas": "all {n} maps", "Integridad referencial": "Referential integrity",
  "✓ Todo cierra.": "✓ Everything is consistent.",
  "✕ {n} error(es) — el commit está bloqueado": "✕ {n} error(s) — commits are blocked",
  "Bloqueantes ({n})": "Blockers ({n})", "Con comentarios tuyos": "With your comments",
  "Versión vigente": "Current version", "registro actualizado {f}": "registry updated {f}",
  // subida
  "ningún archivo elegido": "no file chosen", "{n} archivos elegidos": "{n} files chosen",
  "subiendo {i} de {n}… ({f})": "uploading {i} of {n}… ({f})",
  "{n} de {m} subidas. ": "{n} of {m} uploaded. ",
  "archivo subido": "file uploaded", "archivos subidos": "files uploaded",
  "No entraron:": "Not uploaded:",
  "elegí al menos un archivo": "choose at least one file",
  // alta de entidades
  "escenario": "scene", "personaje": "character", "item": "item", "puzzle": "puzzle",
  "mapa": "map", "cinemática": "cutscene",
  "Nuevo {x}": "New {x}", "crear {x}": "create {x}", "+ nuevo {x}": "+ new {x}",
  "Por qué existe, qué hay que decidir, de dónde salió…": "Why it exists, what needs deciding, where it came from…",
  "⚠ ya existe {x}": "⚠ {x} already exists",
  "Nombre legible": "Display name", "Id (si lo dejás vacío sale del nombre)": "Id (leave empty to derive it from the name)",
  "Estado": "Status", "Ronda": "Round", "se va a llamar": "it will be called",
  "Locación real": "Real location", "Capítulo": "Chapter", "Entra en el demo": "In the demo",
  "Escenarios donde aparece (ids, con coma)": "Scenes where they appear (ids, comma-separated)",
  "Alias": "Alias", "otro id con el que se lo nombra": "another id it goes by",
  "Lo tiene desde el arranque": "Owned from the start", "Es terminal (no se consume)": "Terminal (not consumed)",
  "Escenario donde pasa": "Scene where it happens", "Dificultad": "Difficulty", "Cadena": "Chain",
  "Escenarios que marca (ids, con coma)": "Scenes it marks (ids, comma-separated)",
  "Nota": "Note", "creando…": "creating…", "✓ {x} creado en gdd/entidades.json": "✓ {x} created in gdd/entidades.json",
  "cancelar": "cancel",
  "Nace como propuesto: al canon lo pasás vos. La ficha .md se crea después, escribiéndola en el detalle.":
    "It starts as proposed: only you move it into canon. The .md sheet is created later, by writing it in the detail view.",
  // grilla
  "Todos ({n})": "All ({n})", "animaciones y hojas de sprites": "animations and sprite sheets",
  "◐ {n} pendiente(s)": "◐ {n} open item(s)", "Nada con ese filtro.": "Nothing matches that filter.",
  // pendientes
  "Qué falta definir": "What's left to define",
  "Sale de los 🔴 y de las secciones «Abierto» de cada ficha. Entrá a la entidad para editarla.":
    "Taken from the 🔴 marks and the “Abierto” sections of each sheet. Open the entity to edit it.",
  "abrir": "open", "{n} punto(s)": "{n} item(s)", "No hay pendientes marcados en las fichas.": "No open items marked in the sheets.",
  // borrar
  "¿Mandar {x} a la papelera?": "Move {x} to the trash?", "Se puede deshacer.": "This can be undone.",
  "✓ {x} en la papelera": "✓ {x} moved to the trash", " ({n} archivos)": " ({n} files)",
  " · era la imagen de {x}": " · it was the image of {x}", "deshacer": "undo", "borrar": "delete",
  "imagen": "image",
  // imagen
  "Imagen": "Image", "guardar": "save", "renombrar": "rename", "Generada con: ": "Generated with: ",
  "Prompt (leído de {x})": "Prompt (read from {x})",
  "Prompt — esta imagen no trae ninguno, escribilo vos": "Prompt — this image has none, write it yourself",
  "Prompt que generó esta imagen…": "Prompt that generated this image…",
  "✓ guardado y embebido en el archivo": "✓ saved and embedded in the file",
  "guardar prompt": "save prompt", "copiar": "copy",
  "Comentarios de esta imagen": "Comments on this image", "Qué te parece esta imagen…": "What do you think of this image…",
  "comentar imagen": "comment on image",
  "abrir en Midjourney ↗": "open in Midjourney ↗", "id del job en la herramienta": "job id in the tool",
  // historial de prompts
  "clic para ver el prompt completo": "click to see the full prompt", "copiar prompt": "copy prompt",
  "Historial de prompts": "Prompt history",
  "Todavía no hay prompts registrados. Se cargan con scripts/prompts_registro.py.":
    "No prompts registered yet. They are added with scripts/prompts_registro.py.",
  " · {n} pendientes de generar": " · {n} waiting to be generated", "◐ {n} pendientes": "◐ {n} pending",
  // comentarios
  "· editado {f}": "· edited {f}", "editar": "edit", "¿Borrar?": "Delete?", "Sin comentarios.": "No comments.",
  // animaciones
  "hoja de sprites": "sprite sheet", "preview animado": "animated preview", "video": "video",
  "atlas de datos": "data atlas", "archivo": "file",
  " · cada frame {x}": " · each frame {x}",
  "  ⚠ no divide exacto: revisá columnas y filas": "  ⚠ doesn't divide evenly: check columns and rows",
  "  ⚠ declaraste {n} frames y la grilla tiene {m}": "  ⚠ you declared {n} frames and the grid has {m}",
  "Cortar en sprites sueltos": "Slice into individual sprites",
  "auto — detecta los sprites solo": "auto — detects the sprites by itself",
  "grilla — celdas de columnas × filas": "grid — columns × rows cells",
  "Columnas": "Columns", "Filas": "Rows", "Modo": "Mode", "Margen (px)": "Margin (px)",
  "tamaño variable": "variable size", "{n} frames de {x}": "{n} frames of {x}",
  "cortando…": "slicing…", "cortar en sprites": "slice into sprites",
  "vuelve a cortar cuantas veces quieras: pisa el corte anterior": "re-slice as often as you like: it replaces the previous slice",
  "oficinista, rockero…": "office worker, rocker…",
  "Qué hace esta animación, qué falta, con qué se generó…": "What this animation does, what's missing, what made it…",
  "Animación": "Animation", "Estado del personaje": "Character state", "Dirección": "Direction",
  "Frames": "Frames", "Notas": "Notes", "✓ guardado en gdd/animaciones.json": "✓ saved in gdd/animaciones.json",
  "guardar datos": "save data", "el nombre del archivo no cambia, sólo la ficha": "the file name doesn't change, only the record",
  "Comentarios de esta animación": "Comments on this animation",
  "Qué te parece esta animación…": "What do you think of this animation…", "comentar animación": "comment on animation",
  "Animaciones y sprite sheets": "Animations and sprite sheets",
  "✂ {n} recortados": "✂ {n} sliced", "{n} archivo": "{n} file", "{n} archivos": "{n} files",
  "clic para ver la ficha": "click to see its record", " en ": " in ",
  "{n} animación": "{n} animation", "{n} animaciones": "{n} animations", "viven en {x}/": "stored in {x}/",
  "Todavía no hay ninguna. Se suben acá o se dejan a mano en {x}/ — hoja de sprites (png, webp), preview (gif, apng), video (mp4, webm) o atlas (json de Aseprite).":
    "None yet. Upload them here or drop them by hand in {x}/ — sprite sheet (png, webp), preview (gif, apng), video (mp4, webm) or atlas (Aseprite json).",
  "walk_e, idle, hablar…": "walk_e, idle, talk…",
  "Subir animaciones, hojas de sprites, videos o atlas": "Upload animations, sprite sheets, videos or atlases",
  "Arrastrá los archivos acá, o hacé clic para elegirlos": "Drag files here, or click to choose them",
  "En la animación: ": "In the animation: ", "En {n} animaciones: ": "In {n} animations: ", "subir": "upload",
  "los datos de arriba se aplican a toda la tanda; con el mismo nombre de animación, la hoja, el preview y el atlas quedan juntos":
    "the data above applies to the whole batch; with the same animation name, the sheet, preview and atlas stay together",
  // detalle
  "vuelve a donde estabas": "go back to where you were", "← volver": "← back",
  "Imagen tentativa": "Working image", " · ES la imagen de la entidad": " · IS the entity's image",
  " · tiene prompt": " · has a prompt", " · sin prompt": " · no prompt", "clic para previsualizarla": "click to preview it",
  "EN USO": "IN USE", "elegí una imagen de la tira primero": "pick an image from the strip first",
  "✓ ya era la imagen de esta entidad, no cambió nada": "✓ it already was this entity's image, nothing changed",
  "✓ guardado en entidades.json": "✓ saved in entidades.json",
  "usar esta como imagen de la entidad": "use this as the entity's image",
  "{n} en el histórico · la marcada EN USO es la de la entidad": "{n} in the history · the one marked IN USE is the entity's",
  "Prompt que las generó (opcional). Si una imagen ya lo trae en los metadatos, se lee de ahí.":
    "Prompt that generated them (optional). If an image already carries it in its metadata, it's read from there.",
  "— no sale de un prompt del historial —": "— not from a prompt in the history —",
  "Se usa el prompt del historial elegido arriba.": "The history prompt chosen above is used.",
  "Subir imágenes y animaciones": "Upload images and animations", "Arrastrá imágenes o animaciones acá, o hacé clic para elegirlas": "Drag images or animations here, or click to choose them",
  "{n} en Animaciones y sprite sheets, más abajo. ": "{n} in Animations and sprite sheets, below. ",
  "¿De qué prompt salen?": "Which prompt are they from?",
  "El prompt se aplica a TODAS las de esta tanda. Si son de prompts distintos, subilas por separado o cargalo después en el panel de cada una.":
    "The prompt applies to ALL images in this batch. If they come from different prompts, upload them separately or add it later in each one's panel.",
  "{n} traían el prompt en sus metadatos. ": "{n} carried the prompt in their metadata. ",
  "◐ {n} sin prompt: cargalo en el panel de cada una. ": "◐ {n} without a prompt: add it in each one's panel. ",
  "Todavía no hay ninguna. También podés dejar archivos a mano en ": "None yet. You can also drop files by hand in ",
  "Prompt base de la ficha": "Base prompt from the sheet", "Relaciones": "Relations",
  "escenarios": "scenes", "puzzles": "puzzles", "items": "items", "npcs": "characters",
  "Sin relaciones registradas.": "No relations registered.",
  "Pendiente en esta ficha ({n})": "Open in this sheet ({n})", "Tus comentarios ({n})": "Your comments ({n})",
  "¿Borrar este comentario?": "Delete this comment?", "Todavía no comentaste nada acá.": "You haven't commented here yet.",
  "Escribí un comentario… se guarda en gdd/comentarios.json y el agente lo lee.":
    "Write a comment… it's saved in gdd/comentarios.json and the agent reads it.",
  "agregar comentario": "add comment", "Ficha": "Sheet", " (sin archivo)": " (no file)",
  "Renderizado": "Rendered", "Texto": "Text", "Editar": "Edit", "*(vacía)*": "*(empty)*", "(vacía)": "(empty)",
  "✓ guardado en {x}": "✓ saved in {x}",
  // lecciones aprendidas
  "Lecciones aprendidas": "Lessons learned",
  "Lo que ya salió mal una vez, para que no se repita. Se guarda en gdd/lecciones.json y el agente lo lee antes de trabajar en esa área.":
    "What already went wrong once, so it doesn't happen again. Saved in gdd/lecciones.json; the agent reads it before working in that area.",
  "Nueva lección": "New lesson", "Título — la lección en una línea": "Title — the lesson in one line",
  "Área": "Area", "Qué pasó": "What happened", "Qué hacer la próxima vez": "What to do next time",
  "El error, el contexto, cuánto costó…": "The mistake, the context, what it cost…",
  "La regla concreta: «antes de X, hacé Y»": "The concrete rule: “before X, do Y”",
  "agregar lección": "add lesson", "✓ lección {x} guardada": "✓ lesson {x} saved",
  "falta el título o qué hacer la próxima vez": "the title or what to do next time is missing",
  "La próxima vez": "Next time", "Todas ({n})": "All ({n})", "buscar…": "search…",
  "sin área": "no area", "¿Borrar la lección {x}?": "Delete lesson {x}?",
  // bandas en el juego
  "Bandas en el juego": "Bands in the game",
  "Bandas reales que suenan en los parlantes en lugar de Kelin Duma: como misión secundaria, o para hacer recordar a un NPC y destrabar un diálogo. Cada una sube su mp3 y un QR a su web o playlist, que aparece en las paredes o en el reproductor. Se guarda en gdd/bandas.json y los archivos en output/bandas/.":
    "Real bands that play on the in-game speakers instead of Kelin Duma: as a side mission, or to make an NPC remember and unlock a dialogue. Each one uploads its mp3 and a QR to its website or playlist, shown on walls or on the player. Saved in gdd/bandas.json, files in output/bandas/.",
  "No pasa a «aprobada» sin licencia firmada, música hecha por humanos y el mp3.":
    "It can't be «approved» without a signed license, human-made music and the mp3.",
  "Nueva banda": "New band", "agregar banda": "add band", "✓ banda {x} guardada": "✓ band {x} saved",
  "Todavía no hay bandas. La primera que mande su tema, cargala acá.": "No bands yet. Add the first one that sends its song here.",
  "buscar banda, país, ciudad, género…": "search band, country, city, genre…",
  "Banda": "Band", "Tema": "Song", "Género": "Genre", "País": "Country", "Ciudad": "City",
  "Web o playlist (el QR lleva acá)": "Website or playlist (the QR points here)",
  "Uso en el juego": "Use in the game", "Escenario": "Scene", "NPC que recuerda": "NPC who remembers",
  "Estado": "Status", "Licencia firmada": "Signed license", "Música hecha por humanos": "Human-made music",
  "Notas": "Notes", "Contacto, condiciones, y si se rechaza: el motivo": "Contact, terms, and if rejected: the reason",
  "nombre del tema": "song title", "falta el nombre de la banda": "the band name is missing",
  "recibida": "received", "aprobada": "approved", "en el juego": "in the game", "rechazada": "rejected",
  "sin definir": "undefined", "misión secundaria": "side mission", "hacer recordar": "make remember", "las dos": "both",
  "licencia firmada": "signed license", "música hecha por humanos": "human-made music",
  "sin datos del tema": "no song details", "Falta el mp3.": "The mp3 is missing.",
  "subir mp3": "upload mp3", "reemplazar mp3": "replace mp3", "subir QR": "upload QR", "reemplazar QR": "replace QR",
  "sin QR": "no QR", "subiendo…": "uploading…",
  "¿Borrar la banda {x}? Su mp3 y su QR van a la papelera.": "Delete band {x}? Its mp3 and QR go to the trash.",
  "Plan de implementación": "Implementation plan", "{h} de {n} hechas": "{h} of {n} done",
  "rebanada vertical": "vertical slice", "después": "later", "Nueva tarea": "New task", "agregar tarea": "add task",
  "Tarea": "Task", "Fase": "Phase", "Detalle": "Details", "falta el título": "the title is missing",
  "Qué hay que hacer, en una línea": "What needs doing, in one line", "Detalle: qué incluye, de qué depende": "Details: what it includes, what it depends on",
  "marcar como hecha": "mark as done", "comentar": "comment", "💬 {n}": "💬 {n}", "hecha el {f}": "done on {f}",
  "¿Borrar la tarea {x}?": "Delete task {x}?", "descartar": "discard", "volver a propuesto": "back to proposed",
  "¿Por qué se descarta? Queda en su nota.": "Why is it discarded? It goes into its note.",
  "Descartar {x}": "Discard {x}", "falta el motivo": "the reason is missing", "borrar comentario": "delete comment", "Comentario…": "Comment…",
  "Todavía no hay lecciones. La primera vez que algo salga mal, anotalo acá.":
    "No lessons yet. The first time something goes wrong, write it down here.",
  // intros
  "Lo último que se trabajó": "Latest work", "Todas las intros": "All intros", "Último cambio": "Last change",
  "hoy": "today", "ayer": "yesterday", "hace {n} días": "{n} days ago", "Último montaje": "Latest cut",
  "Sin video todavía": "No video yet", "Archivo no disponible": "File not available", "Fragmento": "Clip",
  "Mostrar en Finder": "Show in Finder", "Reconstruir": "Rebuild", "Planos": "Shots", "Script": "Script",
  "Próximo paso": "Next step", "Archivos relacionados": "Related files", "abrir {x} →": "open {x} →",
  "Última versión de cada pieza": "Latest version of each piece", "Última versión": "Latest version",
  "Sin montar todavía": "Not edited yet", "Para retomar": "Where to pick up",
  "Entradas anteriores ({n})": "Earlier entries ({n})", "Abrir el tablero completo": "Open the full board",
  "Datos y carpetas": "Details and folders", "Principales": "Main", "Ficha de la intro": "Intro sheet", "raíz": "root",
  "Otras revisiones": "Other revisions", "Exports de Blender": "Blender exports", "{n} video(s)": "{n} video(s)",
  "Versiones anteriores ({n})": "Earlier versions ({n})", "Otras variantes ({n})": "Other variants ({n})", "Buscar por nombre o carpeta…": "Search by name or folder…",
  "{n} archivo(s)": "{n} file(s)", "se muestran los primeros {n}": "showing the first {n}",
  "Resumen": "Overview", "Videos": "Videos", "Archivos": "Files",
  "activa": "active", "descartada": "discarded", "en pausa": "on hold", "elegida": "chosen", "En revisión": "In review", "En curso": "In progress",
  "Aprobado": "Approved", "Hecho": "Done", "Bloqueado": "Blocked", "Reabierto": "Reopened", "Pendiente": "Pending",
};

// ── Errores visibles. Una promesa rechazada sin catch falla en silencio y la UI
// "no hace nada": eso es indepurable. Todo error se muestra y se manda al server,
// que lo escribe en gdd/.errores_web.log.
function mostrarError(msg, detalle) {
  let b = document.getElementById("errbanner");
  if (!b) {
    b = el("div", { id: "errbanner", class: "msg err",
      style: "position:fixed;left:12px;right:12px;bottom:12px;z-index:99;box-shadow:0 4px 18px #0004;background:var(--surface)" });
    document.body.append(b);
  }
  b.textContent = "";
  b.append(el("div", { style: "flex:1" },
    el("strong", {}, t("Se rompió algo: ")), String(msg),
    detalle ? el("pre", { class: "md", style: "margin-top:6px;max-height:160px" }, String(detalle)) : null));
  b.append(el("button", { onclick: () => b.remove() }, t("cerrar")));
  try {
    fetch("/api/log", { method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ mensaje: String(msg), detalle: String(detalle || ""),
                             url: location.hash, fecha: new Date().toISOString() }) });
  } catch (_) { /* si no se puede loguear, al menos ya se ve en pantalla */ }
}
window.addEventListener("error", (e) => mostrarError(e.message, e.error && e.error.stack));
window.addEventListener("unhandledrejection", (e) => {
  // Las extensiones del navegador (MetaMask…) también caen acá: no son errores del visor.
  if (/(chrome|moz|safari-web)-extension:/.test(e.reason && e.reason.stack || "")) return;
  mostrarError("promesa rechazada: " + (e.reason && e.reason.message || e.reason),
               e.reason && e.reason.stack);
});

const api = async (m, ruta, body) => {
  let r;
  try {
    r = await fetch(ruta, {
      method: m,
      headers: body ? { "Content-Type": "application/json" } : undefined,
      body: body ? JSON.stringify(body) : undefined,
    });
  } catch (e) {
    mostrarError(t("no pude hablar con el servidor ({r})", { r: `${m} ${ruta}` }), e.message);
    return { error: t("sin conexión con el servidor") };
  }
  const txt = await r.text();
  let j;
  try {
    j = JSON.parse(txt);
  } catch (_) {
    // El servidor devolvió algo que no es JSON — típicamente un traceback.
    mostrarError(`${m} ${ruta} → HTTP ${r.status}, respuesta no-JSON`, txt.slice(0, 1200));
    return { error: `respuesta inválida del servidor (HTTP ${r.status})` };
  }
  // Todo {error: …} se muestra acá y no en cada llamador: si no, un error de la
  // API se traga en silencio y la UI parece que "no hace nada".
  if (j && j.error) mostrarError(`${m} ${ruta}: ${j.error}`, j.traceback || "");
  return j;
};

// ── Visor a pantalla completa. Clic en cualquier imagen para agrandarla.
function lightbox(path, titulo) {
  const cerrar = () => { ov.remove(); document.removeEventListener("keydown", alTeclado); };
  const alTeclado = (e) => { if (e.key === "Escape") cerrar(); };
  // La ruta ABSOLUTA es la que sirve para abrir el archivo en el Finder o pegarla
  // en otra herramienta; la relativa es la que se cita en las fichas. Van las dos.
  const abs = ((D && D.repo) ? D.repo + "/" : "") + path;
  const copiado = el("span", { class: "saved" });
  const copiar = (txt, dice) => {
    navigator.clipboard.writeText(txt);
    copiado.textContent = `✓ ${t(dice)}`;
    setTimeout(() => { copiado.textContent = ""; }, 1800);
  };
  const ov = el("div", { class: "lightbox", onclick: (e) => { if (e.target === ov) cerrar(); } },
    el("div", { class: "lb-barra" },
      el("span", { class: "lb-ruta" },
        titulo ? el("strong", {}, titulo) : null,
        el("code", { title: abs }, path)),
      el("span", { class: "row" }, copiado,
        el("button", { onclick: () => copiar(path, "ruta del repo copiada") }, t("copiar ruta")),
        el("button", { onclick: () => copiar(abs, "ruta completa copiada") }, t("copiar ruta completa")),
        el("button", { onclick: cerrar }, t("cerrar ✕")))),
    el("img", { src: `/file?path=${encodeURIComponent(path)}`, alt: titulo || "" }));
  document.addEventListener("keydown", alTeclado);
  document.body.append(ov);
}

// ── "Copiar path" en TODAS las imágenes y videos del visor: un único botón flotante
// que aparece arriba a la derecha de la imagen bajo el mouse. Va en <body>, fuera
// de la imagen, para no tocar el layout de ninguna tarjeta ni robarle el clic a
// los botones que contienen miniaturas (la tira de candidatas).
// Clic → ruta completa (para pegar en el Finder, la terminal o Claude);
// Shift+clic → ruta del repo (la que se cita en las fichas).
(() => {
  let actual = null, ocultarT = null;
  const boton = el("button", { class: "copiar-path", type: "button" }, "📋 " + t("copiar path"));
  const rutaDe = (n) => {
    const src = n.getAttribute("src") || "";
    if (!src.startsWith("/file?")) return null;
    return new URLSearchParams(src.slice(src.indexOf("?") + 1)).get("path");
  };
  const ocultar = () => { boton.classList.remove("visible"); actual = null; };
  boton.title = t("clic: ruta completa · Shift+clic: ruta del repo");
  boton.addEventListener("mouseenter", () => clearTimeout(ocultarT));
  boton.addEventListener("mouseleave", () => { ocultarT = setTimeout(ocultar, 150); });
  boton.addEventListener("click", (e) => {
    e.preventDefault(); e.stopPropagation();
    if (!actual) return;
    const rel = rutaDe(actual);
    const txt = e.shiftKey ? rel : ((D && D.repo) ? D.repo + "/" : "") + rel;
    navigator.clipboard.writeText(txt).then(() => {
      boton.textContent = "✓ " + t("copiado");
      setTimeout(() => { boton.textContent = "📋 " + t("copiar path"); }, 1400);
    });
  });
  document.addEventListener("mouseover", (e) => {
    const n = e.target.closest && e.target.closest("img, video");
    if (!n || n.closest(".lightbox") || !rutaDe(n)) return;
    clearTimeout(ocultarT);
    actual = n;
    const r = n.getBoundingClientRect();
    if (r.width < 40 || r.height < 30) return;
    if (!boton.isConnected) document.body.append(boton);
    boton.style.top = `${Math.max(r.top, 0) + 6}px`;
    boton.style.left = `${r.right - 6}px`;
    if (!boton.textContent.startsWith("✓")) boton.textContent = "📋 " + t("copiar path");
    boton.title = t("clic: ruta completa · Shift+clic: ruta del repo");
    boton.classList.add("visible");
  });
  document.addEventListener("mouseout", (e) => {
    if (e.target === actual && e.relatedTarget !== boton) ocultarT = setTimeout(ocultar, 150);
  });
  window.addEventListener("scroll", ocultar, { passive: true, capture: true });
  window.addEventListener("hashchange", ocultar);
})();

const ESTADOS = {
  aprobado:   { icono: "●", txt: "aprobado" },
  propuesto:  { icono: "◐", txt: "propuesto" },
  banco:      { icono: "○", txt: "en banco" },
  archivado:  { icono: "✕", txt: "archivado" },
  descartado: { icono: "✕", txt: "descartado" },
};
const TITULOS = traducible({
  mapas: "Mapas", escenarios: "Escenarios", personajes: "Personajes",
  items: "Items", puzzles: "Puzzles", cinematicas: "Cinemáticas",
});

let D = null;              // /api/todo
let filtroEstado = null;

// estado + icono + etiqueta: nunca color solo
const badge = (e) => {
  const s = ESTADOS[e] || { icono: "?", txt: e || "?" };
  return el("span", { class: `est e-${e}` }, el("i", {}), `${s.icono} ${t(s.txt)}`);
};

// `zoom: false` para las imágenes que viven dentro de un control clickeable (la tira
// de candidatas): ahí el clic es "seleccionar", y si además abriera el lightbox se
// comería el clic del botón con stopPropagation y no seleccionaría nunca.
const img = (path, alt, cls, zoom = true) =>
  path ? el("img", { src: `/file?path=${encodeURIComponent(path)}`, alt: alt || "",
                     class: cls || "", loading: "lazy",
                     ...(zoom ? { title: t("clic para ver a pantalla completa"),
                                  onclick: (e) => { e.stopPropagation(); lightbox(path, alt); } }
                              : {}) })
       : el("span", { class: "none" }, t("sin imagen"));

// ───────────────────────────────────────────── panel
function panel() {
  const m = $("#main");
  m.textContent = "";
  const ents = Object.values(D.entidades);
  const v = D.validacion;

  // tiles por dominio: aprobado vs en discusión
  const tiles = el("div", { class: "tiles" });
  for (const tipo of Object.keys(TITULOS)) {
    const g = ents.filter((e) => e.tipo === tipo);
    const c = (s) => g.filter((e) => e.estado === s).length;
    const ap = c("aprobado"), pr = c("propuesto"), ba = c("banco"), ar = c("archivado") + c("descartado");
    const total = ap + pr + ba + ar || 1;
    tiles.append(el("div", { class: "tile" },
      el("div", { class: "k" }, TITULOS[tipo]),
      el("div", { class: "v" }, `${ap}`),
      el("div", { class: "n" }, t("aprobados de {n} · {p} en discusión", { n: g.length, p: pr })),
      el("div", { class: "bar" },
        ap ? el("i", { style: `flex:${ap};background:var(--good)` }) : null,
        pr ? el("i", { style: `flex:${pr};background:var(--warning)` }) : null,
        ba ? el("i", { style: `flex:${ba};background:var(--accent)` }) : null,
        ar ? el("i", { style: `flex:${ar};background:var(--ink-3)` }) : null),
    ));
  }
  m.append(tiles);

  // El mapa general va primero: es la vista de conjunto del juego.
  const mapas = ents.filter((e) => e.tipo === "mapas");
  const principal = mapas.find((e) => e.id === "mapa_general") || mapas[0];
  if (principal) {
    const c = el("div", { class: "card" }, el("h2", {}, t("Mapa general")));
    c.append(el("div", { style: "cursor:pointer", onclick: () => irA(`#/e/${principal.id}`) },
      img(principal.imagen, principal.nombre, "hero")));
    c.append(el("div", { class: "row", style: "margin-top:8px" },
      el("strong", {}, principal.nombre), badge(principal.estado),
      el("button", { onclick: () => irA(`#/e/${principal.id}`) }, t("ver / cambiar imagen")),
      el("button", { onclick: () => irA("#/tipo/mapas") }, t("los {n} mapas", { n: mapas.length }))));
    m.append(c);
  }

  // integridad
  const integ = el("div", { class: "card" }, el("h2", {}, t("Integridad referencial")));
  if (v.ok && !v.avisos.length) integ.append(el("div", { class: "msg ok" }, t("✓ Todo cierra.")));
  if (!v.ok) integ.append(el("div", { class: "msg err" }, t("✕ {n} error(es) — el commit está bloqueado", { n: v.errores.length })));
  for (const e of v.errores) integ.append(el("div", { class: "msg err" }, e));
  for (const a of v.avisos) integ.append(el("div", { class: "msg warn" }, `◐ ${a}`));
  m.append(integ);

  // bloqueantes del registro
  const bl = D.meta.bloqueantes || [];
  if (bl.length) {
    const c = el("div", { class: "card" }, el("h2", {}, t("Bloqueantes ({n})", { n: bl.length })));
    const ul = el("ul", { class: "plain" });
    for (const b of bl) ul.append(el("li", { html: mdInline(b) }));
    c.append(ul);
    m.append(c);
  }

  // lo que tiene comentarios míos
  const conCom = ents.filter((e) => e.n_comentarios).sort((a, b) => b.n_comentarios - a.n_comentarios);
  if (conCom.length) {
    const c = el("div", { class: "card" }, el("h2", {}, t("Con comentarios tuyos")));
    const ch = el("div", { class: "chips" });
    for (const e of conCom) ch.append(el("button", { class: "chip", onclick: () => irA(`#/e/${e.id}`) },
      `${e.id} · ${e.n_comentarios}`));
    c.append(ch);
    m.append(c);
  }

  m.append(el("div", { class: "card" }, el("h2", {}, t("Versión vigente")),
    el("div", { class: "row" },
      el("code", {}, `gdd/ideas/${D.meta.version_idea_vigente || "?"}`),
      el("span", { class: "sub" }, t("registro actualizado {f}", { f: D.meta.actualizado || "?" })))));
}

// ───────────────────────────────────────────── grilla
// ───────────────────────────────────────── subir de a muchos archivos
// Se suben de a uno contra la API, en serie: así cada archivo dice si salió bien
// y uno que falla no se lleva puesta la tanda entera.
const leerArchivo = (f) => new Promise((res, rej) => {
  const fr = new FileReader();
  fr.onload = () => res(fr.result);
  fr.onerror = () => rej(new Error(`no pude leer ${f.name}`));
  fr.readAsDataURL(f);
});

// Zona para arrastrar archivos encima. Con muchas imágenes, elegirlas de a una en
// el diálogo del sistema es el cuello de botella real.
function zonaSoltar(input, texto) {
  const z = el("div", { class: "soltar", onclick: () => input.click() },
    el("span", {}, texto),
    el("span", { class: "sub", id: "cuenta" }, t("ningún archivo elegido")));
  const cuenta = () => {
    const n = input.files ? input.files.length : 0;
    z.querySelector("#cuenta").textContent = n
      ? (n === 1 ? input.files[0].name : t("{n} archivos elegidos", { n }))
      : t("ningún archivo elegido");
  };
  input.addEventListener("change", cuenta);
  ["dragenter", "dragover"].forEach((e) => z.addEventListener(e, (ev) => {
    ev.preventDefault(); z.classList.add("encima");
  }));
  ["dragleave", "drop"].forEach((e) => z.addEventListener(e, (ev) => {
    ev.preventDefault(); z.classList.remove("encima");
  }));
  z.addEventListener("drop", (ev) => {
    if (ev.dataTransfer && ev.dataTransfer.files.length) {
      input.files = ev.dataTransfer.files;   // el input queda como única fuente
      cuenta();
    }
  });
  return z;
}

// Sube la tanda entera y devuelve {ok, fallados}. `arma` construye el body de cada
// archivo; `progreso` recibe el texto para mostrar.
async function subirTanda(archivos, ruta, arma, progreso) {
  const ok = [];
  const fallados = [];
  for (let i = 0; i < archivos.length; i++) {
    const f = archivos[i];
    progreso(t("subiendo {i} de {n}… ({f})", { i: i + 1, n: archivos.length, f: f.name }));
    try {
      const data = await leerArchivo(f);
      const r = await api("POST", ruta, arma(f, data));
      if (r.error) fallados.push({ nombre: f.name, error: r.error });
      else ok.push(r);
    } catch (e) {
      fallados.push({ nombre: f.name, error: e.message });
    }
  }
  return { ok, fallados };
}

// Resumen de la tanda: cuántas entraron, cuáles no y por qué.
function resumenTanda(caja, ok, fallados, extra) {
  caja.style.display = "flex";
  caja.textContent = "";
  caja.className = "msg " + (fallados.length ? (ok.length ? "warn" : "err") : "ok");
  const linea = el("div", {});
  linea.append(el("strong", {}, fallados.length
    ? t("{n} de {m} subidas. ", { n: ok.length, m: ok.length + fallados.length })
    : `✓ ${ok.length} ${ok.length === 1 ? t("archivo subido") : t("archivos subidos")}. `));
  if (extra) linea.append(extra);
  caja.append(linea);
  if (fallados.length) {
    const ul = el("ul", { class: "plain" });
    fallados.forEach((f) => ul.append(el("li", {}, `${f.nombre} — ${f.error}`)));
    caja.append(el("div", {}, el("div", { class: "sub" }, t("No entraron:")), ul));
  }
}

// ───────────────────────────────────────────── alta de entidades
// El id se deriva del nombre y se muestra ANTES de crear: un id mal puesto
// después hay que renombrarlo en el registro, en las fichas y en la prosa.
const PREFIJOS = { escenarios: "esc_", personajes: "npc_", items: "item_",
                   puzzles: "pz_", mapas: "mapa_", cinematicas: "cin_" };
const DIFICULTADES = ["tutorial", "facil", "media", "media_alta", "dificil"];
const SINGULAR = traducible({ escenarios: "escenario", personajes: "personaje", items: "item",
                   puzzles: "puzzle", mapas: "mapa", cinematicas: "cinemática" });

const idNormalizado = (tipo, crudo) => {
  let t = (crudo || "").trim().toLowerCase()
    .normalize("NFKD").replace(/[̀-ͯ]/g, "")
    .replace(/[^a-z0-9]+/g, "_").replace(/^_+|_+$/g, "");
  if (!t) return "";
  for (const p of Object.values(PREFIJOS))
    if (t.startsWith(p)) { t = t.slice(p.length); break; }
  return PREFIJOS[tipo] + t;
};

const idsDe = (tipo) => Object.values(D.entidades)
  .filter((e) => e.tipo === tipo).map((e) => e.id).sort();

function formNuevaEntidad(tipo, alCrear) {
  const card = el("div", { class: "card" },
    el("h2", {}, t("Nuevo {x}", { x: SINGULAR[tipo] })));

  const iNombre = el("input", { type: "text", placeholder: "Morgue del Penna" });
  const iId = el("input", { type: "text", placeholder: `${PREFIJOS[tipo]}…` });
  const iEstado = el("select", {},
    ["propuesto", "banco", "aprobado", "archivado", "descartado"]
      .map((e) => el("option", { value: e, ...(e === "propuesto" ? { selected: "" } : {}) },
        `${ESTADOS[e].icono} ${t(ESTADOS[e].txt)}`)));
  const iRonda = el("input", { type: "text", placeholder: "R26" });
  const iNota = el("textarea", { class: "chico",
    placeholder: t("Por qué existe, qué hay que decidir, de dónde salió…") });

  // El id se ve mientras escribís, y se puede pisar a mano.
  const vistaId = el("code", { class: "id-previo" }, PREFIJOS[tipo] + "…");
  const aviso = el("span", { class: "sub", style: "color:var(--serious)" });
  const refrescarId = () => {
    const propio = iId.value.trim();
    const calc = idNormalizado(tipo, propio || iNombre.value);
    vistaId.textContent = calc || PREFIJOS[tipo] + "…";
    vistaId.className = "id-previo" + (calc && idsDe(tipo).includes(calc) ? " chocado" : "");
    aviso.textContent = calc && D.entidades[calc] ? t("⚠ ya existe {x}", { x: calc }) : "";
  };
  iNombre.addEventListener("input", refrescarId);
  iId.addEventListener("input", refrescarId);

  const campos = el("div", { class: "campos" },
    campo(t("Nombre legible"), iNombre),
    campo(t("Id (si lo dejás vacío sale del nombre)"), iId),
    campo(t("Estado"), iEstado),
    campo(t("Ronda"), iRonda));
  card.append(campos,
    el("div", { class: "row", style: "margin:6px 0 10px" },
      el("span", { class: "sub" }, t("se va a llamar")), vistaId, aviso));

  // ── campos propios del tipo
  const extra = {};
  const selIds = (t, ph) => {
    const i = el("input", { type: "text", placeholder: ph, list: `dl-${t}` });
    return i;
  };
  const propios = el("div", { class: "campos" });
  if (tipo === "escenarios") {
    extra.locacion_real = el("input", { type: "text", placeholder: "Hospital Penna, Bahía Blanca" });
    extra.capitulo = el("input", { type: "text", placeholder: "demo" });
    extra.en_demo = el("input", { type: "checkbox" });
    propios.append(campo(t("Locación real"), extra.locacion_real),
      campo(t("Capítulo"), extra.capitulo), campo(t("Entra en el demo"), extra.en_demo));
  } else if (tipo === "personajes") {
    extra.escenarios = selIds("escenarios", "esc_morgue_penna, esc_bar_27");
    extra.alias = el("input", { type: "text", placeholder: t("otro id con el que se lo nombra") });
    propios.append(campo(t("Escenarios donde aparece (ids, con coma)"), extra.escenarios),
      campo(t("Alias"), extra.alias));
  } else if (tipo === "items") {
    extra.inicial = el("input", { type: "checkbox" });
    extra.terminal = el("input", { type: "checkbox" });
    propios.append(campo(t("Lo tiene desde el arranque"), extra.inicial),
      campo(t("Es terminal (no se consume)"), extra.terminal));
  } else if (tipo === "puzzles") {
    extra.escenario = selIds("escenarios", "esc_morgue_penna");
    extra.dificultad = el("input", { type: "text", placeholder: "media", list: "dl-dificultad" });
    extra.cadena = el("input", { type: "number", min: "1", placeholder: "2" });
    propios.append(campo(t("Escenario donde pasa"), extra.escenario),
      campo(t("Dificultad"), extra.dificultad), campo(t("Cadena"), extra.cadena));
  } else if (tipo === "mapas") {
    extra.escenarios = selIds("escenarios", "esc_bar_27, esc_la_sede");
    propios.append(campo(t("Escenarios que marca (ids, con coma)"), extra.escenarios));
  }
  if (propios.childNodes.length) card.append(propios);

  // datalists con los ids que ya existen: así no se escriben de memoria
  card.append(el("datalist", { id: "dl-escenarios" },
      idsDe("escenarios").map((x) => el("option", { value: x }))),
    el("datalist", { id: "dl-dificultad" },
      DIFICULTADES.map((x) => el("option", { value: x }))));

  card.append(el("div", { class: "sub", style: "margin:10px 0 4px" }, t("Nota")), iNota);

  const estadoTxt = el("span", { class: "saved" });
  card.append(el("div", { class: "row", style: "margin-top:10px" },
    el("button", { class: "primary", onclick: async () => {
      const datos = { nombre: iNombre.value, estado: iEstado.value,
                      ronda: iRonda.value, nota: iNota.value };
      for (const [k, input] of Object.entries(extra))
        datos[k] = input.type === "checkbox" ? input.checked : input.value;
      estadoTxt.textContent = t("creando…");
      const r = await api("POST", "/api/entidad",
        { tipo, id: iId.value.trim() || iNombre.value, datos });
      if (r.error) { estadoTxt.textContent = ""; return; }
      estadoTxt.textContent = t("✓ {x} creado en gdd/entidades.json", { x: r.id });
      await cargar();
      irA(`#/e/${r.id}`);
      if (alCrear) alCrear(r);
    } }, t("crear {x}", { x: SINGULAR[tipo] })),
    el("button", { onclick: () => card.remove() }, t("cancelar")), estadoTxt));
  card.append(el("div", { class: "sub", style: "margin-top:8px" },
    t("Nace como propuesto: al canon lo pasás vos. La ficha .md se crea después, escribiéndola en el detalle.")));
  return card;
}

// Lo descartado y lo archivado no se listan por defecto: la vista limpia es lo vivo.
// Siguen a un clic, en su filtro, y desde ahí se pueden traer de vuelta.
const OCULTOS = ["descartado", "archivado"];

// La cruz de cada tarjeta. Descartar pide el motivo ahí mismo: sin motivo la idea
// vuelve a proponerse, así que el servidor lo exige igual.
function cruzDescartar(e, wrap) {
  const oculto = OCULTOS.includes(e.estado);
  return el("button", {
    class: "quitar", title: oculto ? t("volver a propuesto") : t("descartar"),
    "aria-label": oculto ? t("volver a propuesto") : t("descartar"),
    onclick: async (ev) => {
      ev.stopPropagation();
      if (oculto) {
        const r = await api("PUT", "/api/estado", { id: e.id, estado: "propuesto" });
        if (!r.error) cargar();
        return;
      }
      if (wrap.querySelector(".descartar-form")) return;
      const motivo = el("textarea", { class: "chico", placeholder: t("¿Por qué se descarta? Queda en su nota.") });
      const aviso = el("span", { class: "saved" });
      const form = el("div", { class: "descartar-form", onclick: (x) => x.stopPropagation() },
        el("strong", {}, t("Descartar {x}", { x: e.nombre || e.id })), motivo,
        el("div", { class: "row" },
          el("button", { class: "danger", onclick: async () => {
            if (!motivo.value.trim()) { aviso.style.color = "var(--critical)"; aviso.textContent = t("falta el motivo"); return; }
            const r = await api("PUT", "/api/estado", { id: e.id, estado: "descartado", motivo: motivo.value });
            if (r.error) { aviso.style.color = "var(--critical)"; aviso.textContent = r.error; return; }
            cargar();
          } }, t("descartar")),
          el("button", { onclick: () => form.remove() }, t("cancelar")), aviso));
      wrap.append(form);
      motivo.focus();
    },
  }, oculto ? "↺" : "✕");
}

function grilla(tipo) {
  const m = $("#main");
  m.textContent = "";
  let ents = Object.values(D.entidades).filter((e) => e.tipo === tipo);
  const vivos = ents.filter((e) => !OCULTOS.includes(e.estado));

  const f = el("div", { class: "filtros" });
  const mk = (lbl, val) => el("button", {
    "aria-current": String(filtroEstado === val),
    onclick: () => irA(`#/tipo/${tipo}` + (val ? `/${val}` : "")),
  }, lbl);
  f.append(mk(t("Todos ({n})", { n: vivos.length }), null));
  for (const s of ["aprobado", "propuesto", "banco", "archivado", "descartado"]) {
    const n = ents.filter((e) => e.estado === s).length;
    if (n) f.append(mk(`${ESTADOS[s].icono} ${t(ESTADOS[s].txt)} (${n})`, s));
  }
  const zonaAlta = el("div");
  f.append(el("span", { style: "margin-left:auto" },
    el("button", { class: "primary", onclick: () => {
      if (zonaAlta.childNodes.length) return;   // ya está abierto
      zonaAlta.append(formNuevaEntidad(tipo));
      zonaAlta.scrollIntoView({ behavior: "smooth", block: "nearest" });
    } }, t("+ nuevo {x}", { x: SINGULAR[tipo] }))));
  m.append(f, zonaAlta);

  ents = filtroEstado ? ents.filter((e) => e.estado === filtroEstado) : vivos;
  ents.sort((a, b) => a.id.localeCompare(b.id));

  const g = el("div", { class: "grid" });
  for (const e of ents) {
    const meta = el("div", { class: "meta" }, badge(e.estado));
    if (e.n_imagenes) meta.append(el("span", {}, `🖼 ${e.n_imagenes}`));
    if (e.n_animaciones) meta.append(el("span", { title: t("animaciones y hojas de sprites") },
      `🎞 ${e.n_animaciones}`));
    if (e.n_comentarios) meta.append(el("span", {}, `💬 ${e.n_comentarios}`));
    if (e.n_pendientes) meta.append(el("span", { style: "color:var(--serious)" }, t("◐ {n} pendiente(s)", { n: e.n_pendientes })));
    if (e.ronda) meta.append(el("span", {}, e.ronda));
    const wrap = el("div", { class: "item-wrap" },
      el("button", { class: "item", onclick: () => irA(`#/e/${e.id}`) },
        el("div", { class: "thumb" }, img(e.imagen, e.nombre)),
        el("div", { class: "body" },
          el("div", { class: "t" }, e.nombre || e.id),
          el("div", { class: "id" }, e.id),
          meta)));
    wrap.append(cruzDescartar(e, wrap));
    g.append(wrap);
  }
  m.append(ents.length ? g : el("div", { class: "card" }, t("Nada con ese filtro.")));
}

// ───────────────────────────────────────────── pendientes
function pendientes() {
  const m = $("#main");
  m.textContent = "";
  const ents = Object.values(D.entidades).filter((e) => e.n_pendientes).sort((a, b) => b.n_pendientes - a.n_pendientes);
  m.append(el("div", { class: "card" },
    el("h2", {}, t("Qué falta definir")),
    el("div", { class: "sub" },
      t("Sale de los 🔴 y de las secciones «Abierto» de cada ficha. Entrá a la entidad para editarla."))));
  for (const e of ents) {
    const c = el("div", { class: "card" });
    c.append(el("div", { class: "row" },
      el("strong", {}, e.nombre || e.id),
      el("code", {}, e.id), badge(e.estado),
      el("button", { onclick: () => irA(`#/e/${e.id}`) }, t("abrir"))));
    c.append(el("div", { class: "sub", style: "margin:6px 0 2px" }, t("{n} punto(s)", { n: e.n_pendientes })));
    m.append(c);
  }
  if (!ents.length) m.append(el("div", { class: "card" }, t("No hay pendientes marcados en las fichas.")));
}

// ───────────────────────────────────────────── lecciones aprendidas
// Lo que ya salió mal una vez. Cada lección dice qué pasó y, sobre todo, qué hacer
// la próxima vez: eso es lo que el agente busca antes de trabajar en un área.
const AREAS_BASE = ["sprites y animación", "arte e imágenes", "video", "blender", "unity y adventure creator",
                    "puzzles", "narrativa", "herramientas de IA", "flujo de trabajo"];
let filtroArea = null, busquedaLec = "";

function formLeccion(l, alGuardar, alCancelar) {
  const areas = [...new Set([...AREAS_BASE, ...(window.LECCIONES || []).map((x) => x.area).filter(Boolean)])];
  const lista = el("datalist", { id: `areas-${l ? l.id : "nueva"}` }, areas.map((a) => el("option", { value: a })));
  const titulo = el("input", { type: "text", placeholder: t("Título — la lección en una línea") });
  const area = el("input", { type: "text", list: lista.id });
  const quePaso = el("textarea", { class: "chico", placeholder: t("El error, el contexto, cuánto costó…") });
  const leccion = el("textarea", { class: "chico", placeholder: t("La regla concreta: «antes de X, hacé Y»") });
  if (l) { titulo.value = l.titulo || ""; area.value = l.area || ""; quePaso.value = l.que_paso || ""; leccion.value = l.leccion || ""; }
  const aviso = el("span", { class: "saved" });
  const guardar = async () => {
    const datos = { titulo: titulo.value, area: area.value, que_paso: quePaso.value, leccion: leccion.value };
    if (!datos.titulo.trim() || !datos.leccion.trim()) {
      aviso.style.color = "var(--critical)"; aviso.textContent = t("falta el título o qué hacer la próxima vez"); return;
    }
    const r = l ? await api("PUT", "/api/leccion", { id: l.id, datos })
                : await api("POST", "/api/leccion", { datos });
    if (r.error) return;
    window.LECCIONES = r.lecciones;
    alGuardar(l ? l.id : r.lecciones[r.lecciones.length - 1].id);
  };
  return el("div", { class: "lec-form" }, lista,
    el("div", { class: "ancho" }, campo(t("Título — la lección en una línea"), titulo)),
    campo(t("Área"), area), el("div"),
    campo(t("Qué pasó"), quePaso), campo(t("Qué hacer la próxima vez"), leccion),
    el("div", { class: "row ancho" },
      el("button", { class: "primary", onclick: guardar }, l ? t("guardar") : t("agregar lección")),
      alCancelar ? el("button", { onclick: alCancelar }, t("cancelar")) : null, aviso));
}

async function vistaLecciones(recienGuardada) {
  const m = $("#main");
  m.textContent = "";
  const r = await api("GET", "/api/lecciones");
  if (r.error) return;
  window.LECCIONES = r.lecciones;
  m.append(el("div", { class: "card" },
    el("h2", {}, t("Lecciones aprendidas")),
    el("div", { class: "sub", style: "margin-bottom:10px" },
      t("Lo que ya salió mal una vez, para que no se repita. Se guarda en gdd/lecciones.json y el agente lo lee antes de trabajar en esa área.")),
    el("details", recienGuardada === undefined && !r.lecciones.length ? { open: "" } : {},
      el("summary", { style: "cursor:pointer;font-weight:600;margin-bottom:8px" }, `+ ${t("Nueva lección")}`),
      formLeccion(null, (id) => vistaLecciones(id))),
    recienGuardada ? el("div", { class: "saved", style: "margin-top:8px" }, t("✓ lección {x} guardada", { x: recienGuardada })) : null));

  const todas = [...r.lecciones].reverse();     // la más nueva arriba
  if (!todas.length) {
    m.append(el("div", { class: "card sub" }, t("Todavía no hay lecciones. La primera vez que algo salga mal, anotalo acá.")));
    return;
  }
  const lista = el("div");
  const chips = el("div", { class: "chips" });
  const buscar = el("input", { type: "search", placeholder: t("buscar…"), value: busquedaLec });
  const pintar = () => {
    const q = busquedaLec.trim().toLowerCase();
    const vis = todas.filter((l) => (!filtroArea || (l.area || "") === filtroArea) &&
      (!q || [l.id, l.titulo, l.area, l.que_paso, l.leccion].join(" ").toLowerCase().includes(q)));
    chips.textContent = "";
    const cuenta = {};
    for (const l of todas) cuenta[l.area || ""] = (cuenta[l.area || ""] || 0) + 1;
    chips.append(el("button", { class: "chip", "aria-pressed": String(!filtroArea),
      onclick: () => { filtroArea = null; pintar(); } }, t("Todas ({n})", { n: todas.length })));
    for (const [a, n] of Object.entries(cuenta).sort((x, y) => y[1] - x[1]))
      chips.append(el("button", { class: "chip", "aria-pressed": String(filtroArea === a),
        onclick: () => { filtroArea = filtroArea === a ? null : a; pintar(); } }, `${a || t("sin área")} · ${n}`));
    lista.textContent = "";
    for (const l of vis) lista.append(tarjetaLeccion(l));
    if (!vis.length) lista.append(el("div", { class: "card sub" }, t("Nada con ese filtro.")));
  };
  buscar.addEventListener("input", () => { busquedaLec = buscar.value; pintar(); });
  m.append(el("div", { class: "card" }, el("div", { class: "row" },
    el("div", { style: "flex:1;min-width:220px" }, chips),
    el("label", { class: "campo", style: "min-width:200px" }, buscar))), lista);
  pintar();
}

function tarjetaLeccion(l) {
  const c = el("div", { class: "card lec" });
  const pintar = () => {
    c.textContent = "";
    c.append(el("div", { class: "lec-cab" },
      el("span", { class: "lec-id" }, l.id),
      el("span", { class: "lec-titulo" }, l.titulo),
      l.area ? el("span", { class: "chip" }, l.area) : null,
      el("span", { class: "sp" },
        el("button", { onclick: () => {
          c.textContent = "";
          c.append(formLeccion(l, () => vistaLecciones(l.id), pintar));
        } }, t("editar")),
        el("button", { class: "danger", onclick: async () => {
          if (!confirm(t("¿Borrar la lección {x}?", { x: l.id }))) return;
          const r = await api("DELETE", `/api/leccion?id=${encodeURIComponent(l.id)}`);
          if (!r.error) vistaLecciones();
        } }, t("borrar")))));
    if (l.que_paso) c.append(el("div", { class: "k" }, t("Qué pasó")), el("p", {}, l.que_paso));
    c.append(el("div", { class: "k" }, t("La próxima vez")), el("p", { class: "regla" }, l.leccion));
    c.append(el("div", { class: "meta" }, l.fecha, l.editado ? " " + t("· editado {f}", { f: l.editado }) : ""));
  };
  pintar();
  return c;
}

// ───────────────────────────────────────────── suscripciones
// Qué servicios se pagan, si están activos y cuánto queda. El registro vive en
// .claude/suscripciones.json (fuera de git). Los que tienen «chequeo» se consultan en
// vivo con la clave de .env; el resto se actualiza a mano.
const ESTADOS_SUS = ["activa", "a confirmar", "gratis", "pausada", "cancelada"];
const TIPOS_SUS = ["suscripción", "prepago", "por uso", "gratis"];
const CHEQUEOS_SUS = { "": "a mano", aimlapi: "AI/ML API", elevenlabs: "ElevenLabs", gemini: "Gemini API" };
const COLOR_SUS = { "activa": "var(--good)", "a confirmar": "var(--warning)", "gratis": "var(--ink-3)",
                    "pausada": "var(--warning)", "cancelada": "var(--critical)" };

function formSuscripcion(s, alGuardar, alCancelar) {
  const inp = (v, ph = "") => { const i = el("input", { type: "text", placeholder: ph }); i.value = v || ""; return i; };
  const sel = (ops, v) => {
    const x = el("select", {}, Object.entries(ops).map(([k, n]) => el("option", { value: k }, n)));
    x.value = v || Object.keys(ops)[0]; return x;
  };
  const f = {
    nombre: inp(s && s.nombre, "Servicio"), uso: inp(s && s.uso, t("para qué lo usás")),
    tipo: sel(Object.fromEntries(TIPOS_SUS.map((x) => [x, x])), s && s.tipo),
    plan: inp(s && s.plan), costo: inp(s && s.costo, "20"), moneda: inp((s && s.moneda) || "USD"),
    periodo: inp((s && s.periodo) || "mensual"), renueva: el("input", { type: "date" }),
    estado: sel(Object.fromEntries(ESTADOS_SUS.map((x) => [x, x])), s && s.estado),
    saldo: inp(s && s.saldo, t("créditos o dinero que queda")),
    chequeo: sel(CHEQUEOS_SUS, s && s.chequeo), panel: inp(s && s.panel, "https://…"),
    notas: el("textarea", { class: "chico" }),
  };
  f.renueva.value = (s && s.renueva) || ""; f.notas.value = (s && s.notas) || "";
  const aviso = el("span", { class: "saved" });
  const guardar = async () => {
    const datos = Object.fromEntries(Object.entries(f).map(([k, i]) => [k, i.value]));
    datos.chequeado = s && datos.saldo === s.saldo ? s.chequeado : new Date().toISOString().slice(0, 10);
    if (!datos.nombre.trim()) { aviso.style.color = "var(--critical)"; aviso.textContent = t("falta el nombre"); return; }
    const r = s ? await api("PUT", "/api/suscripcion", { id: s.id, datos })
                : await api("POST", "/api/suscripcion", { datos });
    if (!r.error) alGuardar();
  };
  return el("div", { class: "lec-form" },
    campo(t("Servicio"), f.nombre), campo(t("Para qué"), f.uso),
    campo(t("Tipo"), f.tipo), campo(t("Plan"), f.plan),
    campo(t("Costo"), f.costo), campo(t("Moneda"), f.moneda),
    campo(t("Período"), f.periodo), campo(t("Próxima renovación"), f.renueva),
    campo(t("Estado"), f.estado), campo(t("Saldo / créditos"), f.saldo),
    campo(t("Chequeo en vivo"), f.chequeo), campo(t("Panel de facturación"), f.panel),
    el("div", { class: "ancho" }, campo(t("Notas"), f.notas)),
    el("div", { class: "row ancho" },
      el("button", { class: "primary", onclick: guardar }, s ? t("guardar") : t("agregar servicio")),
      alCancelar ? el("button", { onclick: alCancelar }, t("cancelar")) : null, aviso));
}

async function vistaSuscripciones() {
  const m = $("#main");
  m.textContent = "";
  const r = await api("GET", "/api/suscripciones");
  if (r.error) return;
  const lst = r.servicios;
  const hoy = new Date();
  const dias = (f) => f ? Math.round((new Date(f + "T00:00") - hoy) / 864e5) : null;
  // total mensual por moneda, solo lo activo con costo cargado
  const tot = {};
  for (const s of lst) {
    const c = parseFloat(String(s.costo || "").replace(",", "."));
    if (s.estado === "activa" && c > 0 && /mens/i.test(s.periodo || ""))
      tot[s.moneda || "USD"] = (tot[s.moneda || "USD"] || 0) + c;
  }
  const totTxt = Object.entries(tot).map(([mo, v]) => `${mo} ${v.toFixed(2)}`).join(" + ") || t("sin costos cargados");
  const nConf = lst.filter((s) => s.estado === "a confirmar").length;
  const btnTodo = el("button", { onclick: async () => {
    btnTodo.disabled = true; btnTodo.textContent = t("consultando…");
    for (const s of lst.filter((x) => x.chequeo)) await api("GET", `/api/suscripcion_vivo?id=${encodeURIComponent(s.id)}`);
    vistaSuscripciones();
  } }, t("↻ consultar todos en vivo"));
  m.append(el("div", { class: "card" },
    el("h2", {}, t("Suscripciones")),
    el("div", { class: "sub", style: "margin-bottom:10px" },
      t("Qué servicios pagás, si están activos y cuánto queda. Se guarda en .claude/suscripciones.json (fuera de git); las claves siguen en .env.")),
    el("div", { class: "row" },
      el("strong", {}, t("Fijo mensual activo: {x}", { x: totTxt })),
      nConf ? el("span", { class: "chip", style: "color:var(--warning)" }, t("{n} a confirmar", { n: nConf })) : null,
      el("span", { class: "sp" }, btnTodo)),
    el("details", { style: "margin-top:10px" },
      el("summary", { style: "cursor:pointer;font-weight:600;margin-bottom:8px" }, `+ ${t("Agregar servicio")}`),
      formSuscripcion(null, vistaSuscripciones))));
  const orden = { "activa": 0, "a confirmar": 1, "pausada": 2, "gratis": 3, "cancelada": 4 };
  for (const s of [...lst].sort((a, b) => (orden[a.estado] ?? 9) - (orden[b.estado] ?? 9))) m.append(tarjetaSuscripcion(s, dias));
}

function tarjetaSuscripcion(s, dias) {
  const c = el("div", { class: "card lec" });
  const pintar = () => {
    c.textContent = "";
    const d = dias(s.renueva);
    const vivo = el("span", { class: "sub" });
    const btnVivo = s.chequeo ? el("button", { onclick: async () => {
      btnVivo.disabled = true; vivo.textContent = t("consultando…");
      const r = await api("GET", `/api/suscripcion_vivo?id=${encodeURIComponent(s.id)}`);
      btnVivo.disabled = false;
      if (r.ok) { Object.assign(s, r.servicios.find((x) => x.id === s.id)); pintar(); }
      else { vivo.style.color = "var(--critical)"; vivo.textContent = r.error; }
    } }, t("↻ en vivo")) : null;
    c.append(el("div", { class: "lec-cab" },
      el("span", { class: "lec-titulo" }, s.nombre),
      el("span", { class: "chip", style: `color:${COLOR_SUS[s.estado] || "inherit"};border-color:currentColor` }, s.estado || "?"),
      s.plan ? el("span", { class: "chip" }, s.plan) : null,
      el("span", { class: "sp" }, btnVivo,
        s.panel ? el("a", { href: s.panel, target: "_blank", rel: "noreferrer", style: "margin:0 6px" }, t("panel ↗")) : null,
        el("button", { onclick: () => { c.textContent = ""; c.append(formSuscripcion(s, vistaSuscripciones, pintar)); } }, t("editar")),
        el("button", { class: "danger", onclick: async () => {
          if (!confirm(t("¿Borrar {x} de la lista?", { x: s.nombre }))) return;
          const r = await api("DELETE", `/api/suscripcion?id=${encodeURIComponent(s.id)}`);
          if (!r.error) vistaSuscripciones();
        } }, t("borrar")))));
    if (s.uso) c.append(el("div", { class: "sub" }, s.uso));
    const fila = (k, v) => v ? el("div", {}, el("span", { class: "k" }, k + ": "), v) : null;
    const costo = s.costo ? `${s.moneda || ""} ${s.costo}${s.periodo ? " · " + s.periodo : ""}` : (s.tipo === "gratis" ? "" : t("— sin cargar"));
    c.append(el("div", { style: "display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:4px 16px;margin-top:6px" },
      fila(t("Tipo"), s.tipo), fila(t("Costo"), costo),
      fila(t("Saldo"), s.saldo ? el("strong", { style: /bajo/i.test(s.saldo) ? "color:var(--critical)" : "" }, s.saldo) : null),
      fila(t("Renueva"), s.renueva ? `${s.renueva}${d !== null ? ` (${d >= 0 ? t("en {n} días", { n: d }) : t("vencida")})` : ""}` : null),
      fila(t("Consultado"), s.chequeado ? `${s.chequeado} · ${CHEQUEOS_SUS[s.chequeo || ""]}` : null)));
    if (s.notas) c.append(el("p", { class: "sub", style: "margin-top:6px" }, s.notas));
    c.append(vivo);
  };
  pintar();
  return c;
}

// ───────────────────────────────────────────── markdown
const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
const mdInline = (s) => esc(s)
  .replace(/`([^`]+)`/g, "<code>$1</code>")
  .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
  .replace(/(^|[^*])\*([^*]+)\*/g, "$1<em>$2</em>")
  .replace(/\[([^\]]+)\]\(([^)]+)\)/g, '<a href="$2" target="_blank" rel="noreferrer">$1</a>');

// Renderizador mínimo, sin dependencias. Cubre lo que usan las fichas:
// encabezados, tablas, listas, citas, bloques de código, hr y énfasis.
function mdRender(texto) {
  const L = String(texto).replace(/\r/g, "").split("\n");
  const out = [];
  let i = 0, enLista = null;
  const cerrarLista = () => { if (enLista) { out.push(`</${enLista}>`); enLista = null; } };

  while (i < L.length) {
    const l = L[i];

    if (/^```/.test(l)) {                                  // bloque de código
      cerrarLista();
      const buf = [];
      i++;
      while (i < L.length && !/^```/.test(L[i])) buf.push(L[i++]);
      i++;
      out.push(`<pre><code>${esc(buf.join("\n"))}</code></pre>`);
      continue;
    }
    if (/^\s*\|.*\|\s*$/.test(l) && i + 1 < L.length && /^\s*\|[\s:|-]+\|\s*$/.test(L[i + 1])) {
      cerrarLista();                                        // tabla
      const celdas = (fila) => fila.trim().replace(/^\||\|$/g, "").split("|").map((c) => c.trim());
      const cab = celdas(l);
      i += 2;
      const filas = [];
      while (i < L.length && /^\s*\|.*\|\s*$/.test(L[i])) filas.push(celdas(L[i++]));
      out.push("<table><thead><tr>" + cab.map((c) => `<th>${mdInline(c)}</th>`).join("") +
        "</tr></thead><tbody>" +
        filas.map((f) => "<tr>" + f.map((c) => `<td>${mdInline(c)}</td>`).join("") + "</tr>").join("") +
        "</tbody></table>");
      continue;
    }
    let m;
    if ((m = l.match(/^(#{1,6})\s+(.*)$/))) {
      cerrarLista();
      out.push(`<h${m[1].length}>${mdInline(m[2])}</h${m[1].length}>`);
    } else if (/^\s*(---+|\*\*\*+)\s*$/.test(l)) {
      cerrarLista(); out.push("<hr>");
    } else if ((m = l.match(/^>\s?(.*)$/))) {
      cerrarLista();
      const buf = [m[1]];
      while (i + 1 < L.length && /^>\s?/.test(L[i + 1])) buf.push(L[++i].replace(/^>\s?/, ""));
      out.push(`<blockquote>${mdInline(buf.join(" "))}</blockquote>`);
    } else if ((m = l.match(/^\s*[-*]\s+(?:\[( |x)\]\s+)?(.*)$/))) {
      if (enLista !== "ul") { cerrarLista(); out.push("<ul>"); enLista = "ul"; }
      const caja = m[1] === undefined ? "" : (m[1] === "x" ? "☑ " : "☐ ");
      out.push(`<li>${caja}${mdInline(m[2])}</li>`);
    } else if ((m = l.match(/^\s*\d+\.\s+(.*)$/))) {
      if (enLista !== "ol") { cerrarLista(); out.push("<ol>"); enLista = "ol"; }
      out.push(`<li>${mdInline(m[1])}</li>`);
    } else if (l.trim() === "") {
      cerrarLista();
    } else {
      cerrarLista();
      out.push(`<p>${mdInline(l)}</p>`);
    }
    i++;
  }
  cerrarLista();
  return out.join("\n");
}

async function abrir(id) {
  try { await abrirInterno(id); }
  catch (e) { mostrarError(`al abrir ${id}: ${e.message}`, e.stack); }
}

// Botón de borrar. No borra: manda a `.papelera/` y ofrece deshacer, porque un
// archivo de arte perdido no se recupera de ningún lado.
function botonBorrar(d, archivo, queEs) {
  const estado = el("span", { class: "saved" });
  const fila = el("span", { class: "row" });
  const boton = el("button", { class: "danger", onclick: async () => {
    if (!confirm(t("¿Mandar {x} a la papelera?", { x: archivo.nombre }) +
                 `\n\n${archivo.path}\n\n` + t("Se puede deshacer."))) return;
    const r = await api("DELETE", `/api/archivo?path=${encodeURIComponent(archivo.path)}`);
    if (r.error) return;
    boton.remove();
    estado.textContent = t("✓ {x} en la papelera", { x: t(queEs) }) +
      (r.archivos > 1 ? t(" ({n} archivos)", { n: r.archivos }) : "") +
      (r.era_imagen_de ? t(" · era la imagen de {x}", { x: r.era_imagen_de }) : "");
    fila.append(el("button", { class: "primary", onclick: async () => {
      const v = await api("POST", "/api/restaurar", { id: r.papelera });
      if (v.error) return;
      abrir(d.id);
    } }, t("deshacer")));
    setTimeout(() => abrir(d.id), 2600);
  } }, t("borrar"));
  fila.append(boton, estado);
  return fila;
}

// Panel de una imagen: prompt (del archivo o tuyo) + comentarios.
function panelImagen(d, i) {
  const cont = el("div", { class: "card" });
  const titulo = el("h2", { style: "word-break:break-all" }, `${t("Imagen")} · ${i.nombre}`);
  const ext = (i.nombre.match(/\.[a-z0-9]+$/i) || [""])[0];
  const btnRen = el("button", { onclick: () => {
    const inp = el("input", { type: "text", style: "flex:1;min-width:0" });
    inp.value = i.nombre.slice(0, i.nombre.length - ext.length);
    const guardar = async () => {
      const r = await api("PUT", "/api/renombrar", { path: i.path, nombre: inp.value });
      if (r.error) return;
      abrir(d.id);
    };
    inp.addEventListener("keydown", (e) => { if (e.key === "Enter") guardar();
                                             if (e.key === "Escape") abrir(d.id); });
    fila.replaceChildren(inp, el("span", { class: "sub" }, ext),
      el("button", { class: "primary", onclick: guardar }, t("guardar")),
      el("button", { onclick: () => abrir(d.id) }, t("cancelar")));
    inp.focus(); inp.select();
  } }, t("renombrar"));
  const fila = el("div", { class: "row", style: "margin-bottom:6px" }, titulo,
                  el("span", { style: "margin-left:auto" }, btnRen));
  cont.append(fila);
  cont.append(el("div", { class: "sub", style: "margin-bottom:8px" },
    `${i.grupo}/` + (i.origen ? ` · ${i.origen}` : "") + (i.fecha ? ` · ${i.fecha}` : "")));
  const gen = datosGeneracion(i);
  if (gen) cont.append(el("div", { class: "sub", style: "margin-bottom:8px" }, t("Generada con: "), gen));
  const mj = i.mj_url || urlMJ(i.path);
  if (mj) cont.append(el("div", { style: "margin-bottom:8px" }, linkMJ(mj)));

  // ── prompt
  const etiqueta = i.origen_prompt
    ? t("Prompt (leído de {x})", { x: i.origen_prompt })
    : t("Prompt — esta imagen no trae ninguno, escribilo vos");
  cont.append(el("div", { class: "sub", style: "margin-bottom:4px" }, etiqueta));
  const tp = el("textarea", { class: "chico", placeholder: t("Prompt que generó esta imagen…") });
  tp.value = i.prompt || "";
  const okp = el("span", { class: "saved" });
  cont.append(tp, el("div", { class: "row", style: "margin:6px 0 12px" },
    el("button", { class: "primary", onclick: async () => {
      const r = await api("PUT", "/api/imagen_prompt", { path: i.path, prompt: tp.value });
      if (r.error) return;
      okp.textContent = t("✓ guardado y embebido en el archivo");
      i.prompt = r.meta.prompt; i.origen_prompt = r.meta.origen_prompt;
    } }, t("guardar prompt")),
    i.prompt ? el("button", { onclick: () => navigator.clipboard.writeText(i.prompt) }, t("copiar")) : null,
    okp, el("span", { style: "margin-left:auto" }, botonBorrar(d, i, "imagen"))));

  cont.append(bloqueComentarios("/api/imagen_comentario", i.path, i.comentarios || [],
    t("Comentarios de esta imagen"), t("Qué te parece esta imagen…"), t("comentar imagen")));
  return cont;
}

// Link a la imagen en midjourney.com, derivado del job id que Midjourney pone al final
// del nombre del archivo: `…_<job id>_<índice>.png`.
const RE_MJ = /_([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})_(\d+)\.[a-z0-9]+$/i;
const urlMJ = (path) => {
  const m = (path || "").match(RE_MJ);
  return m ? `https://www.midjourney.com/jobs/${m[1]}?index=${m[2]}` : "";
};
const linkMJ = (url, txt = t("abrir en Midjourney ↗")) =>
  url ? el("a", { href: url, target: "_blank", rel: "noopener", class: "mj-link",
                  title: url }, txt) : null;

// Herramienta · modelo · parámetros · job · costo, lo que haya. Sirve para imágenes
// y para entradas del historial de prompts, que comparten esos campos.
function datosGeneracion(x) {
  const partes = [];
  if (x.herramienta) partes.push(el("strong", {}, x.herramienta));
  if (x.modelo) partes.push(el("code", {}, x.modelo));
  if (x.parametros) partes.push(el("code", {}, x.parametros));
  if (x.costo) partes.push(`${x.costo}`);
  if (x.job) partes.push(el("span", { title: t("id del job en la herramienta") }, `job ${x.job}`));
  if (!partes.length) return null;
  const s = el("span", {});
  partes.forEach((p, k) => { if (k) s.append(" · "); s.append(p); });
  return s;
}

const ESTADO_PROMPT = traducible({
  pendiente: "◐ pendiente",
  generado: "✓ generado",
  descartado: "✕ descartado",
});
const CLASE_HERR = (h) => {
  const k = (h || "").toLowerCase();
  return ["midjourney", "higgsfield", "hitpaw"].includes(k) ? `h-${k}` : "h-otra";
};

// "storyboard v10 · panel 6 · Oh oh" → grupo "storyboard v10", nombre "panel 6 · Oh oh".
// Así las tandas de una misma versión se leen juntas.
const partirEtiqueta = (et, id) => {
  const e = et || id;
  const k = e.indexOf(" · ");
  return k < 0 ? [e, ""] : [e.slice(0, k), e.slice(k + 3)];
};

// El texto del prompt y sus --parámetros se muestran por separado: mezclados en un
// solo bloque monoespaciado no se distingue qué se describe y qué se configura.
const partirPrompt = (txt) => {
  const k = txt.search(/\s--[a-z]/);
  if (k < 0) return [txt, []];
  const params = txt.slice(k).trim().split(/\s(?=--[a-z])/).map((s) => s.trim());
  return [txt.slice(0, k).trim(), params];
};

function itemPrompt(p) {
  const [, nombre] = partirEtiqueta(p.etiqueta, p.id);
  const [texto, flags] = partirPrompt(p.prompt || "");
  const box = el("div", { class: `hp-item e-${p.estado}` });
  box.append(el("div", { class: "hp-cab" },
    el("span", { class: "hp-nombre" }, nombre || p.etiqueta || p.id),
    el("span", { class: `pill e-${p.estado}` }, ESTADO_PROMPT[p.estado] || p.estado),
    p.herramienta ? el("span", { class: `pill ${CLASE_HERR(p.herramienta)}` },
      p.herramienta + (p.modelo ? ` · ${p.modelo}` : "")) : null));

  const caja = el("div", { class: "hp-texto", title: t("clic para ver el prompt completo") }, texto);
  caja.addEventListener("click", () => caja.classList.toggle("abierto"));
  box.append(caja);
  const params = [...flags];
  if (p.parametros && !flags.length) params.push(p.parametros);
  if (params.length) box.append(el("div", { class: "hp-params" }, params.map((f) => el("code", {}, f))));

  const meta = [];
  if (p.costo) meta.push(el("span", {}, `💳 ${p.costo}`));
  if (p.job) meta.push(el("span", { title: t("id del job en la herramienta") }, `job ${p.job.slice(0, 8)}…`));
  if (meta.length) box.append(el("div", { class: "hp-meta" }, meta));
  if (p.nota) box.append(el("div", { class: "hp-nota" }, "📌 ", p.nota));

  if (p.imagenes && p.imagenes.length) {
    const tira = el("div", { class: "strip" });
    p.imagenes.forEach((r) => tira.append(el("button", {}, img(r, r))));
    box.append(tira);
    const links = p.imagenes.map((r) => urlMJ(r)).filter(Boolean);
    if (links.length) box.append(el("div", { class: "hp-meta" },
      links.map((u, k) => linkMJ(u, links.length > 1 ? `Midjourney #${k + 1} ↗` : t("abrir en Midjourney ↗")))));
  }
  box.append(el("div", { class: "hp-pie" },
    el("button", { onclick: () => navigator.clipboard.writeText(p.prompt) }, t("copiar prompt")),
    el("span", { class: "hp-id" }, p.id)));
  return box;
}

// Historial de prompts de la entidad, agrupado por versión. Los pendientes son
// prompts que el agente escribió para generar a mano (Midjourney web): se completan
// al subir la imagen eligiéndolos en "¿De qué prompt salen?".
function tarjetaPrompts(d) {
  const c = el("div", { class: "card" }, el("h2", {}, t("Historial de prompts")));
  if (!d.prompts || !d.prompts.length) {
    c.append(el("div", { class: "sub" },
      t("Todavía no hay prompts registrados. Se cargan con scripts/prompts_registro.py.")));
    return c;
  }
  const pend = d.prompts.filter((p) => p.estado === "pendiente").length;
  c.append(el("div", { class: "sub" },
    `${d.prompts.length} prompts` + (pend ? t(" · {n} pendientes de generar", { n: pend }) : "")));

  const grupos = new Map();   // conserva el orden: el más nuevo primero
  for (const p of d.prompts) {
    const [g] = partirEtiqueta(p.etiqueta, p.id);
    if (!grupos.has(g)) grupos.set(g, []);
    grupos.get(g).push(p);
  }
  let primero = true;
  for (const [g, lst] of grupos) {
    const nPend = lst.filter((p) => p.estado === "pendiente").length;
    const herr = [...new Set(lst.map((p) => p.herramienta).filter(Boolean))];
    const det = el("details", { class: "hp-grupo", ...((primero || nPend) ? { open: "" } : {}) },
      el("summary", {},
        el("span", { class: "hp-titulo" }, g),
        el("span", { class: "sub" }, `${lst.length} ${lst.length === 1 ? "prompt" : "prompts"}`),
        nPend ? el("span", { class: "pill e-pendiente" }, t("◐ {n} pendientes", { n: nPend }))
              : el("span", { class: "pill e-generado" }, t("✓ generado")),
        ...herr.map((h) => el("span", { class: `pill ${CLASE_HERR(h)}` }, h)),
        el("span", { class: "hp-fecha" }, lst[0].fecha)),
      // dentro de una versión, en el orden en que se hicieron (panel 1, 2, 3…)
      el("div", { class: "hp-lista" }, [...lst].reverse().map(itemPrompt)));
    c.append(det);
    primero = false;
  }
  return c;
}

// Comentarios de un archivo. Mismo comportamiento para imágenes y animaciones:
// cambia sólo la ruta de la API, así que el bloque se comparte.
function bloqueComentarios(base, path, comentarios, titulo, placeholder, etiquetaBoton) {
  const cont = el("div");
  const cab = el("div", { class: "sub", style: "margin-bottom:4px" });
  const lst = el("div");
  const pintar = (arr) => {
    cab.textContent = `${titulo} (${arr.length})`;
    lst.textContent = "";
    arr.forEach((c, k) => {
      const box = el("div", { class: "com" });
      const p = el("p", {}, c.texto);
      box.append(el("div", { class: "h" }, c.fecha, c.editado ? t("· editado {f}", { f: c.editado }) : "",
        el("span", { class: "sp" },
          el("button", { onclick: () => {
            const ta = el("textarea", { class: "chico" }); ta.value = c.texto;
            p.replaceWith(ta);
            box.querySelector(".sp").replaceWith(el("span", { class: "sp" },
              el("button", { class: "primary", onclick: async () => {
                const r = await api("PUT", base, { path, i: k, texto: ta.value });
                if (!r.error) pintar(r.comentarios);
              } }, t("guardar"))));
          } }, t("editar")),
          el("button", { class: "danger", onclick: async () => {
            if (!confirm(t("¿Borrar?"))) return;
            const r = await api("DELETE", `${base}?path=${encodeURIComponent(path)}&i=${k}`);
            if (!r.error) pintar(r.comentarios);
          } }, t("borrar")))));
      box.append(p);
      lst.append(box);
    });
    if (!arr.length) lst.append(el("div", { class: "sub" }, t("Sin comentarios.")));
  };
  pintar(comentarios);
  const tc = el("textarea", { class: "chico", placeholder });
  cont.append(cab, lst, tc, el("div", { class: "row", style: "margin-top:6px" },
    el("button", { onclick: async () => {
      if (!tc.value.trim()) return;
      const r = await api("POST", base, { path, texto: tc.value });
      if (r.error) return;
      tc.value = ""; pintar(r.comentarios);
    } }, etiquetaBoton)));
  return cont;
}

// ───────────────────────────────────────── animaciones y hojas de sprites
// Una animación son varios archivos —la hoja, su preview y su atlas— que sólo
// se entienden juntos: la tarjeta los agrupa por nombre de animación.
const CLASES_TXT = traducible({ hoja: "hoja de sprites", preview: "preview animado",
                     video: "video", atlas: "atlas de datos", otro: "archivo" });
const DIRECCIONES = ["S", "SO", "O", "NO", "N", "NE", "E", "SE"];

// `vivo: false` para las miniaturas que van DENTRO del botón de selección: ahí el
// clic es "elegir este archivo". Un lightbox o unos controles de video se comerían
// ese clic con stopPropagation y el botón no seleccionaría nunca.
const previewAnim = (a, cls, vivo = true) => {
  const src = `/file?path=${encodeURIComponent(a.path)}`;
  if (a.clase === "video")
    return el("video", { src, class: cls || "", loop: "", muted: "", playsinline: "",
                         preload: "metadata", ...(vivo ? { controls: "" } : {}) });
  if (a.clase === "atlas")
    return el("div", { class: `atlas ${cls || ""}` }, el("span", { class: "llaves" }, "{ }"),
      el("span", { class: "sub" }, a.frames ? `${a.frames} frames` : "atlas"));
  // Las hojas y los gifs son imágenes: fondo damero para ver la transparencia.
  return el("img", { src, class: cls || "", alt: a.nombre, loading: "lazy",
                     ...(vivo ? { title: t("clic para ver a pantalla completa"),
                                  onclick: (e) => { e.stopPropagation(); lightbox(a.path, a.nombre); } }
                              : {}) });
};

const campo = (etiqueta, input) => el("label", { class: "campo" },
  el("span", {}, etiqueta), input);

// El tamaño de frame no se pide: se calcula. Y si columnas × filas no divide
// exacto la hoja, el recorte en Adventure Creator va a salir corrido.
function medirHoja(a, destino) {
  if (a.clase !== "hoja") return;
  const im = new Image();
  im.onload = () => {
    const c = parseInt(a.columnas, 10), f = parseInt(a.filas, 10);
    let t = `${im.naturalWidth}×${im.naturalHeight} px`;
    if (c > 0 && f > 0) {
      const w = im.naturalWidth / c, h = im.naturalHeight / f;
      t += t_(" · cada frame {x}", { x: `${w}×${h} px` });
      if (!Number.isInteger(w) || !Number.isInteger(h))
        t += t_("  ⚠ no divide exacto: revisá columnas y filas");
      const n = parseInt(a.frames, 10);
      if (n > 0 && n > c * f) t += t_("  ⚠ declaraste {n} frames y la grilla tiene {m}", { n, m: c * f });
    }
    destino.textContent = t;
  };
  im.onerror = () => { destino.textContent = ""; };
  im.src = `/file?path=${encodeURIComponent(a.path)}`;
}

// Cortar una hoja de sprites en frames sueltos. Lo hace el servidor con
// scripts/cortar_spritesheet.py; acá sólo se eligen el modo y los números.
function bloqueCorte(d, a) {
  const cont = el("div", { style: "margin:12px 0;border-top:1px solid var(--line);padding-top:10px" });
  cont.append(el("div", { class: "sub", style: "margin-bottom:6px" }, t("Cortar en sprites sueltos")));

  const iModo = el("select", {},
    el("option", { value: "auto" }, t("auto — detecta los sprites solo")),
    el("option", { value: "grilla" }, t("grilla — celdas de columnas × filas")));
  const iCols = el("input", { type: "number", min: "1", value: a.columnas || "" });
  const iFilas = el("input", { type: "number", min: "1", value: a.filas || "" });
  const iMargen = el("input", { type: "number", min: "0", value: "2" });
  const camposGrilla = el("div", { class: "campos" },
    campo(t("Columnas"), iCols), campo(t("Filas"), iFilas));
  // Si la ficha ya declara la grilla, arranca en ese modo: es el dato que cargaste.
  if (a.columnas && a.filas) { iModo.value = "grilla"; }
  const verGrilla = () => { camposGrilla.hidden = iModo.value !== "grilla"; };
  iModo.addEventListener("change", verGrilla);

  cont.append(el("div", { class: "campos" }, campo(t("Modo"), iModo), campo(t("Margen (px)"), iMargen)),
    camposGrilla);
  verGrilla();

  const estado = el("span", { class: "saved" });
  const salida = el("div");
  const pintarRecortes = (rec, aviso) => {
    salida.textContent = "";
    if (!rec) return;
    const tam = rec.tam_frame ? `${rec.tam_frame[0]}×${rec.tam_frame[1]} px` : t("tamaño variable");
    salida.append(el("div", { class: "sub", style: "margin:8px 0 4px" },
      t("{n} frames de {x}", { n: rec.n_frames, x: tam }) + ` · ${rec.carpeta}/`));
    if (aviso) salida.append(el("div", { class: "msg warn" }, aviso));
    const tira = el("div", { class: "strip" });
    rec.archivos.forEach((f, i) => tira.append(
      el("div", { class: "frame" }, img(f, `frame ${i}`), el("span", { class: "n" }, i))));
    salida.append(tira);
  };
  pintarRecortes(a.recortes, "");

  cont.append(el("div", { class: "row", style: "margin-top:8px" },
    el("button", { class: "primary", onclick: async () => {
      estado.textContent = t("cortando…");
      const r = await api("POST", "/api/cortar", { path: a.path, opciones: {
        modo: iModo.value, columnas: iCols.value, filas: iFilas.value,
        margen: iMargen.value } });
      if (r.error) { estado.textContent = ""; return; }
      estado.textContent = `✓ ${r.n_frames} frames`;
      a.recortes = r.recortes;
      if (r.frames && r.frames.length) a.frames = r.n_frames;
      pintarRecortes(r.recortes, r.aviso);
    } }, t("cortar en sprites")), estado,
    el("span", { class: "sub" }, t("vuelve a cortar cuantas veces quieras: pisa el corte anterior"))),
    salida);
  return cont;
}

// Panel de un archivo de animación: cómo se reproduce + comentarios.
function panelAnimacion(d, a) {
  const cont = el("div", { class: "card" });
  cont.append(el("h2", {}, `${CLASES_TXT[a.clase] || t("archivo")} · ${a.nombre}`));
  const medida = el("div", { class: "sub" });
  cont.append(el("div", { class: "sub", style: "margin-bottom:8px" },
    a.path + (a.origen ? ` · ${a.origen}` : "") + (a.fecha ? ` · ${a.fecha}` : "")));
  cont.append(el("div", { class: "anim-grande" }, previewAnim(a, "anim-vista")));
  cont.append(medida);
  medirHoja(a, medida);

  const iAnim = el("input", { type: "text", value: a.animacion || "",
    placeholder: a.grupo, list: "dl-anims" });
  const iEstado = el("input", { type: "text", value: a.estado || "",
    placeholder: t("oficinista, rockero…"), list: "dl-estados" });
  const iDir = el("input", { type: "text", value: a.direccion || "",
    placeholder: "S, SO, O…", list: "dl-dirs" });
  const num = (v) => el("input", { type: "number", min: "0", value: v === "" ? "" : v });
  const iFrames = num(a.frames), iCols = num(a.columnas), iFilas = num(a.filas), iFps = num(a.fps);
  const iLoop = el("input", { type: "checkbox", ...(a.loop ? { checked: "" } : {}) });
  const iNotas = el("textarea", { class: "chico",
    placeholder: t("Qué hace esta animación, qué falta, con qué se generó…") });
  iNotas.value = a.notas || "";
  if (a.frames_origen) iFrames.title = a.frames_origen;

  cont.append(el("div", { class: "campos" },
    campo(t("Animación"), iAnim), campo(t("Estado del personaje"), iEstado),
    campo(t("Dirección"), iDir), campo(t("Frames"), iFrames),
    campo(t("Columnas"), iCols), campo(t("Filas"), iFilas),
    campo("FPS", iFps), campo("Loop", iLoop)));
  cont.append(el("div", { class: "sub", style: "margin:8px 0 4px" }, t("Notas")), iNotas);

  const ok = el("span", { class: "saved" });
  cont.append(el("div", { class: "row", style: "margin:8px 0 14px" },
    el("button", { class: "primary", onclick: async () => {
      const datos = { animacion: iAnim.value, estado: iEstado.value, direccion: iDir.value,
        frames: iFrames.value, columnas: iCols.value, filas: iFilas.value,
        fps: iFps.value, loop: iLoop.checked, notas: iNotas.value };
      const r = await api("PUT", "/api/animacion_datos", { path: a.path, datos });
      if (r.error) return;
      ok.textContent = t("✓ guardado en gdd/animaciones.json");
      Object.assign(a, r.meta);
      medirHoja(a, medida);
      // El nombre de la animación es la clave de agrupación: si cambió, la
      // tarjeta tiene que reagrupar, y eso se ve recién al recargar.
      if ((r.meta.animacion || "") !== (a.grupo || "")) setTimeout(() => abrir(d.id), 600);
    } }, t("guardar datos")), ok,
    el("span", { class: "sub" }, t("el nombre del archivo no cambia, sólo la ficha")),
    el("span", { style: "margin-left:auto" },
      botonBorrar(d, a, CLASES_TXT[a.clase] || t("archivo")))));

  if (a.clase === "hoja") cont.append(bloqueCorte(d, a));

  cont.append(bloqueComentarios("/api/animacion_comentario", a.path, a.comentarios || [],
    t("Comentarios de esta animación"), t("Qué te parece esta animación…"), t("comentar animación")));
  return cont;
}

function tarjetaAnimaciones(d) {
  const card = el("div", { class: "card" }, el("h2", {}, t("Animaciones y sprite sheets")));
  const anims = d.animaciones || [];
  const estados = [...new Set(anims.map((a) => a.estado).filter(Boolean))];
  const grupos = [...new Set(anims.map((a) => a.grupo))];

  // datalists compartidos: sugieren lo que ya usaste, sin inventar convenciones
  card.append(el("datalist", { id: "dl-anims" }, grupos.map((g) => el("option", { value: g }))),
    el("datalist", { id: "dl-estados" }, estados.map((e) => el("option", { value: e }))),
    el("datalist", { id: "dl-dirs" }, DIRECCIONES.map((x) => el("option", { value: x }))));

  let sel = anims[0] || null;
  const detalle = el("div");
  const repintarDetalle = () => {
    detalle.textContent = "";
    if (sel) detalle.append(panelAnimacion(d, sel));
  };

  const botones = new Map();   // path → botón, para marcar el seleccionado
  const pintarLista = () => {
    for (const [path, b] of botones)
      b.setAttribute("aria-current", String(path === (sel && sel.path)));
  };

  if (anims.length) {
    const lista = el("div", { class: "anims" });
    grupos.forEach((g) => {
      const delGrupo = anims.filter((a) => a.grupo === g);
      const cab = delGrupo.find((a) => a.estado || a.direccion || a.fps) || delGrupo[0];
      const cortada = delGrupo.find((x) => x.recortes);
      const meta = [cab.estado, cab.direccion,
        cab.frames ? `${cab.frames} frames` : "", cab.fps ? `${cab.fps} fps` : "",
        cab.loop ? "loop" : "",
        cortada ? t("✂ {n} recortados", { n: cortada.recortes.n_frames }) : ""].filter(Boolean).join(" · ");
      const bloque = el("div", { class: "anim-grupo" },
        el("div", { class: "anim-cab" }, el("strong", {}, g),
          meta ? el("span", { class: "sub" }, meta) : null,
          el("span", { class: "sub" }, t(delGrupo.length > 1 ? "{n} archivos" : "{n} archivo", { n: delGrupo.length }))));
      const tira = el("div", { class: "anim-tira" });
      delGrupo.forEach((a) => {
        const b = el("button", {
          "aria-current": String(a.path === (sel && sel.path)),
          title: `${a.nombre} · ${CLASES_TXT[a.clase] || ""} · ${t("clic para ver la ficha")}`,
          onclick: () => { sel = a; pintarLista(); repintarDetalle(); },
        }, previewAnim(a, "mini", false), el("span", { class: "et" }, CLASES_TXT[a.clase] || t("archivo")));
        botones.set(a.path, b);
        tira.append(b);
      });
      bloque.append(tira);
      lista.append(bloque);
    });
    card.append(lista);
    card.append(el("div", { class: "sub", style: "margin-top:6px" },
      t(anims.length > 1 ? "{n} archivos" : "{n} archivo", { n: anims.length }) + t(" en ") +
      t(grupos.length > 1 ? "{n} animaciones" : "{n} animación", { n: grupos.length }) + " · " +
      t("viven en {x}/", { x: d.dir_animaciones })));
  } else {
    card.append(el("div", { class: "sub" },
      t("Todavía no hay ninguna. Se suben acá o se dejan a mano en {x}/ — hoja de sprites (png, webp), preview (gif, apng), video (mp4, webm) o atlas (json de Aseprite).", { x: d.dir_animaciones })));
  }

  // ── subida
  const file = el("input", { type: "file", multiple: "", style: "display:none",
    accept: ".png,.webp,.gif,.apng,.mp4,.webm,.json,image/*,video/*,application/json" });
  const sAnim = el("input", { type: "text", placeholder: t("walk_e, idle, hablar…"), list: "dl-anims" });
  const sEstado = el("input", { type: "text", placeholder: t("oficinista, rockero…"), list: "dl-estados" });
  const sDir = el("input", { type: "text", placeholder: "S, SO, O…", list: "dl-dirs" });
  const sNum = () => el("input", { type: "number", min: "0" });
  const sFrames = sNum(), sCols = sNum(), sFilas = sNum(), sFps = sNum();
  const sLoop = el("input", { type: "checkbox", checked: "" });
  const estado = el("span", { class: "saved" });
  const infoTanda = el("div", { class: "msg", style: "display:none;margin-top:8px" });
  card.append(el("div", { style: "margin-top:12px;border-top:1px solid var(--line);padding-top:10px" },
    el("div", { class: "sub", style: "margin-bottom:6px" },
      t("Subir animaciones, hojas de sprites, videos o atlas")),
    zonaSoltar(file, t("Arrastrá los archivos acá, o hacé clic para elegirlos")),
    file,
    el("div", { class: "campos", style: "margin-top:8px" },
      campo(t("Animación"), sAnim), campo(t("Estado del personaje"), sEstado),
      campo(t("Dirección"), sDir), campo(t("Frames"), sFrames),
      campo(t("Columnas"), sCols), campo(t("Filas"), sFilas),
      campo("FPS", sFps), campo("Loop", sLoop)),
    el("div", { class: "row", style: "margin-top:8px" },
      el("button", { class: "primary", onclick: async () => {
        const archivos = Array.from(file.files || []);
        if (!archivos.length) return mostrarError(t("elegí al menos un archivo"));
        const datos = { animacion: sAnim.value, estado: sEstado.value, direccion: sDir.value,
          frames: sFrames.value, columnas: sCols.value, filas: sFilas.value,
          fps: sFps.value, loop: sLoop.checked };
        const { ok, fallados } = await subirTanda(archivos, "/api/subir_animacion",
          (f, data) => ({ id: d.id, nombre: f.name, data, datos }),
          (txt) => { estado.textContent = txt; });
        estado.textContent = "";
        const grupos = new Set(ok.map((r) => r.grupo));
        resumenTanda(infoTanda, ok, fallados, grupos.size
          ? el("span", {}, grupos.size === 1 ? t("En la animación: ") : t("En {n} animaciones: ", { n: grupos.size }),
              el("code", {}, [...grupos].join(", ")))
          : null);
        if (ok.length) setTimeout(() => abrir(d.id), 2200);
      } }, t("subir")), estado,
      el("span", { class: "sub" },
        t("los datos de arriba se aplican a toda la tanda; con el mismo nombre de animación, la hoja, el preview y el atlas quedan juntos"))),
    infoTanda));

  repintarDetalle();
  return el("div", {}, card, detalle);
}

async function abrirInterno(id) {
  const d = await api("GET", `/api/entidad?id=${encodeURIComponent(id)}`);
  if (d.error) return mostrarError(t("no pude abrir {x}: ", { x: id }) + d.error);
  const m = $("#main");
  m.textContent = "";

  m.append(el("div", { class: "row", style: "margin-bottom:12px" },
    el("button", { onclick: () => volver(d.tipo), title: t("vuelve a donde estabas") }, t("← volver")),
    el("button", { onclick: () => irA(`#/tipo/${d.tipo}`) }, TITULOS[d.tipo]),
    el("strong", { style: "font-size:17px" }, d.entidad.nombre || d.id),
    el("code", {}, d.id), badge(d.entidad.estado),
    d.entidad.ronda ? el("span", { class: "sub" }, d.entidad.ronda) : null));

  const izq = el("div"), der = el("div");

  // ── imágenes: elegida, tira de candidatas, subida
  const cImg = el("div", { class: "card" }, el("h2", {}, t("Imagen tentativa")));

  let sel = d.imagenes.find((x) => x.path === d.imagen) || d.imagenes[0] || null;

  // La previsualización muestra la imagen SELECCIONADA en la tira, no la de la entidad:
  // así se comparan candidatas antes de decidir cuál se usa. Ampliar es clic acá.
  const preview = el("div", { class: "previo" });
  const pintarPreview = () => {
    preview.textContent = "";
    preview.append(sel ? img(sel.path, sel.nombre, "hero") : img(d.imagen, d.id, "hero"));
  };
  pintarPreview();
  cImg.append(preview);

  const detalleImg = el("div");
  const repintarDetalle = () => {
    detalleImg.textContent = "";
    if (sel) detalleImg.append(panelImagen(d, sel));
  };

  if (d.imagenes.length) {
    const strip = el("div", { class: "strip" });
    const pintarStrip = () => {
      strip.textContent = "";
      d.imagenes.forEach((i) => {
        const esLaDeLaEntidad = i.path === d.imagen;
        const b = el("button", {
          "aria-current": String(i.path === (sel && sel.path)),
          title: `${i.nombre}${esLaDeLaEntidad ? t(" · ES la imagen de la entidad") : ""}` +
                 `${i.prompt ? t(" · tiene prompt") : t(" · sin prompt")} · ${t("clic para previsualizarla")}`,
          onclick: () => { sel = i; pintarStrip(); pintarPreview(); repintarDetalle(); },
        }, img(i.path, i.nombre, "", false));
        if (esLaDeLaEntidad) b.append(el("span", { class: "marca" }, t("EN USO")));
        strip.append(b);
      });
    };
    pintarStrip();
    cImg.append(strip);

    // El botón tiene que decir qué pasó. Si la seleccionada ya es la de la entidad,
    // guardarla no cambia nada en pantalla — y sin este aviso parece que no funciona.
    const avisoSel = el("span", { class: "saved" });
    const btnUsar = el("button", { class: "primary", onclick: async () => {
      if (!sel) return mostrarError(t("elegí una imagen de la tira primero"));
      if (sel.path === d.imagen) {
        avisoSel.textContent = t("✓ ya era la imagen de esta entidad, no cambió nada");
        return;
      }
      const r = await api("PUT", "/api/imagen", { id: d.id, path: sel.path });
      if (r.error) return;
      avisoSel.textContent = t("✓ guardado en entidades.json");
      setTimeout(() => abrir(d.id), 500);
    } }, t("usar esta como imagen de la entidad"));
    cImg.append(el("div", { class: "row", style: "margin-top:8px" }, btnUsar,
      el("span", { class: "sub" }, t("{n} en el histórico · la marcada EN USO es la de la entidad", { n: d.imagenes.length })),
      avisoSel));
  }

  // subida
  const file = el("input", { type: "file", multiple: "", style: "display:none",
                             accept: "image/*,video/*,.gif,.apng,.mp4,.webm,.mov,.json,application/json" });
  const tprompt = el("textarea", { class: "chico",
    placeholder: t("Prompt que las generó (opcional). Si una imagen ya lo trae en los metadatos, se lee de ahí.") });
  // Si el prompt ya está en el historial (lo escribió el agente), se elige de acá:
  // la imagen hereda texto, herramienta y modelo, y el prompt pasa a generado.
  const selPrompt = el("select", {},
    el("option", { value: "" }, t("— no sale de un prompt del historial —")),
    ...(d.prompts || []).filter((p) => p.estado !== "descartado").map((p) =>
      el("option", { value: p.id },
        `${p.estado === "pendiente" ? "◐ " : ""}${p.etiqueta || p.id} · ${p.fecha}` +
        (p.herramienta ? ` · ${p.herramienta}` : ""))));
  selPrompt.addEventListener("change", () => {
    tprompt.disabled = !!selPrompt.value;
    tprompt.placeholder = selPrompt.value
      ? t("Se usa el prompt del historial elegido arriba.")
      : t("Prompt que las generó (opcional). Si una imagen ya lo trae en los metadatos, se lee de ahí.");
  });
  const estado = el("span", { class: "saved" });
  const infoSubida = el("div", { class: "msg", style: "display:none;margin-top:8px" });
  const cSubir = el("div", { class: "card" }, el("h2", {}, t("Subir imágenes y animaciones")),
    el("div", {},
    zonaSoltar(file, t("Arrastrá imágenes o animaciones acá, o hacé clic para elegirlas")),
    file,
    (d.prompts && d.prompts.length)
      ? el("div", { class: "row", style: "margin:6px 0" },
          el("span", { class: "sub" }, t("¿De qué prompt salen?")), selPrompt)
      : null,
    tprompt,
    el("div", { class: "sub", style: "margin:4px 0 0" },
      t("El prompt se aplica a TODAS las de esta tanda. Si son de prompts distintos, subilas por separado o cargalo después en el panel de cada una.")),
    el("div", { class: "row", style: "margin-top:6px" },
      el("button", { class: "primary", onclick: async () => {
        const archivos = Array.from(file.files || []);
        if (!archivos.length) return mostrarError(t("elegí al menos un archivo"));
        // Lo que se mueve va a la sección de animaciones; el resto, a la galería.
        const esAnimacion = (f) => f.type.startsWith("video/") || /\.(gif|apng|mp4|webm|mov|json)$/i.test(f.name);
        const imgs = await subirTanda(archivos.filter((f) => !esAnimacion(f)), "/api/subir",
          (f, data) => ({ id: d.id, nombre: f.name, data,
                          prompt: selPrompt.value ? "" : tprompt.value,
                          prompt_id: selPrompt.value }),
          (txt) => { estado.textContent = txt; });
        const anims = await subirTanda(archivos.filter(esAnimacion), "/api/subir_animacion",
          (f, data) => ({ id: d.id, nombre: f.name, data, datos: {} }),
          (txt) => { estado.textContent = txt; });
        estado.textContent = "";
        // De dónde salió el prompt de cada una: es lo que evita que a los tres
        // meses nadie sepa con qué se generó una imagen.
        const conMeta = imgs.ok.filter((r) => r.meta.origen_prompt === "los metadatos de la imagen").length;
        const sinPrompt = imgs.ok.filter((r) => !r.meta.prompt).length;
        const detalle = el("span", {},
          conMeta ? t("{n} traían el prompt en sus metadatos. ", { n: conMeta }) : "",
          sinPrompt ? t("◐ {n} sin prompt: cargalo en el panel de cada una. ", { n: sinPrompt }) : "",
          anims.ok.length ? t("{n} en Animaciones y sprite sheets, más abajo. ", { n: anims.ok.length }) : "");
        const ok = [...imgs.ok, ...anims.ok];
        resumenTanda(infoSubida, ok, [...imgs.fallados, ...anims.fallados], detalle);
        if (ok.length) setTimeout(() => abrir(d.id), 2200);
      } }, t("subir")), estado),
    infoSubida));

  if (!d.imagenes.length) {
    cImg.append(el("div", { class: "sub", style: "margin-top:8px" },
      t("Todavía no hay ninguna. También podés dejar archivos a mano en ") +
      (d.tipo === "escenarios"
        ? `output/escenarios/${d.id}/ o docs/referencias/locaciones/${d.id}/`
        : `output/${d.tipo}/${d.id}/`) + "."));
  }
  izq.append(cImg);
  repintarDetalle();
  izq.append(detalleImg);
  izq.append(tarjetaPrompts(d));

  // ── animaciones y hojas de sprites
  if (d.soporta_animaciones) izq.append(tarjetaAnimaciones(d));

  // ── prompt de la ficha (el del .md, distinto del de cada imagen)
  if (d.prompt) {
    izq.append(el("div", { class: "card" }, el("h2", {}, t("Prompt base de la ficha")),
      el("pre", { class: "md" }, d.prompt),
      el("button", { onclick: () => navigator.clipboard.writeText(d.prompt) }, t("copiar"))));
  }

  // ---- relaciones
  const rel = el("div", { class: "card" }, el("h2", {}, t("Relaciones")));
  let algo = false;
  for (const [k, lst] of Object.entries(d.relaciones)) {
    if (!lst.length) continue;
    algo = true;
    const ch = el("div", { class: "chips" });
    for (const r of lst) ch.append(el("button", { class: "chip", onclick: () => irA(`#/e/${r}`) }, r));
    rel.append(el("div", { style: "margin-bottom:8px" },
      el("div", { class: "sub", style: "margin-bottom:4px" }, t(k)), ch));
  }
  rel.append(algo ? "" : el("div", { class: "sub" }, t("Sin relaciones registradas.")));
  izq.append(rel);

  // ---- pendientes
  if (d.pendientes.length) {
    const c = el("div", { class: "card" }, el("h2", {}, t("Pendiente en esta ficha ({n})", { n: d.pendientes.length })));
    const ul = el("ul", { class: "plain" });
    for (const p of d.pendientes) ul.append(el("li", { html: mdInline(p) }));
    c.append(ul);
    izq.append(c);
  }

  // ---- comentarios
  const cCom = el("div", { class: "card" }, el("h2", {}, t("Tus comentarios ({n})", { n: d.comentarios.length })));
  const lista = el("div");
  const pintarCom = (arr) => {
    lista.textContent = "";
    arr.forEach((c, i) => {
      const box = el("div", { class: "com" });
      const p = el("p", {}, c.texto);
      box.append(el("div", { class: "h" }, c.fecha, c.editado ? t("· editado {f}", { f: c.editado }) : "",
        el("span", { class: "sp" },
          el("button", { onclick: () => {
            const ta = el("textarea", { class: "chico" }); ta.value = c.texto;
            p.replaceWith(ta);
            box.querySelector(".sp").replaceWith(el("span", { class: "sp" },
              el("button", { class: "primary", onclick: async () => {
                const r = await api("PUT", "/api/comentario", { id: d.id, i, texto: ta.value });
                pintarCom(r.comentarios);
              } }, t("guardar"))));
          } }, t("editar")),
          el("button", { class: "danger", onclick: async () => {
            if (!confirm(t("¿Borrar este comentario?"))) return;
            const r = await api("DELETE", `/api/comentario?id=${encodeURIComponent(d.id)}&i=${i}`);
            pintarCom(r.comentarios);
          } }, t("borrar")))));
      box.append(p);
      lista.append(box);
    });
    if (!arr.length) lista.append(el("div", { class: "sub" }, t("Todavía no comentaste nada acá.")));
  };
  pintarCom(d.comentarios);
  const ta = el("textarea", { class: "chico", placeholder: t("Escribí un comentario… se guarda en gdd/comentarios.json y el agente lo lee.") });
  cCom.append(lista, ta, el("div", { class: "row", style: "margin-top:8px" },
    el("button", { class: "primary", onclick: async () => {
      if (!ta.value.trim()) return;
      const r = await api("POST", "/api/comentario", { id: d.id, texto: ta.value });
      ta.value = ""; pintarCom(r.comentarios);
    } }, t("agregar comentario"))));
  der.append(cCom);

  // ── ficha: renderizada / texto / editar
  const cF = el("div", { class: "card" },
    el("h2", {}, t("Ficha") + (d.ficha_path ? ` · ${d.ficha_path}` : t(" (sin archivo)"))));
  const cuerpo = el("div");
  const aviso = el("span", { class: "saved" });
  const barra = el("div", { class: "row", style: "margin-bottom:9px" });
  let modo = "render";                       // render | texto | editar

  const pintarFicha = () => {
    cuerpo.textContent = "";
    barra.textContent = "";
    const tab = (id, lbl) => el("button", {
      "aria-current": String(modo === id),
      onclick: () => { modo = id; pintarFicha(); },
    }, lbl);
    barra.append(tab("render", t("Renderizado")), tab("texto", t("Texto")), tab("editar", t("Editar")));

    if (modo === "render") {
      cuerpo.append(el("div", { class: "md-render", html: mdRender(d.ficha_md || t("*(vacía)*")) }));
    } else if (modo === "texto") {
      cuerpo.append(el("pre", { class: "md" }, d.ficha_md || t("(vacía)")));
      barra.append(el("button", { onclick: () => navigator.clipboard.writeText(d.ficha_md) }, t("copiar")));
    } else {
      const t = el("textarea");
      t.value = d.ficha_md;
      cuerpo.append(t);
      barra.append(
        el("button", { class: "primary", onclick: async () => {
          const r = await api("PUT", "/api/ficha", { id: d.id, markdown: t.value });
          if (r.error) return;
          d.ficha_md = t.value;
          aviso.textContent = t("✓ guardado en {x}", { x: r.path });
          modo = "render"; pintarFicha();
        } }, t("guardar")),
        el("button", { onclick: () => { modo = "render"; pintarFicha(); } }, t("cancelar")));
    }
    barra.append(aviso);
  };
  pintarFicha();
  cF.append(barra, cuerpo);
  der.append(cF);

  // La subida va arriba de la columna derecha: al lado de la galería, sin empujarla.
  der.prepend(cSubir);
  m.append(el("div", { class: "det" }, izq, der));
}

// ───────────────────────────────────────────── bandas en el juego
// Bandas reales que mandan su música para sonar en los parlantes del juego en lugar
// de Kelin Duma, con un QR a su web o playlist. Diseño: gdd/bandas_en_el_juego.md.
// El servidor no deja aprobar una banda sin licencia firmada, música hecha por
// humanos y el mp3: el formulario lo avisa, pero la regla vive allá.
const ESTADOS_BANDA = ["recibida", "aprobada", "en el juego", "rechazada"];
const USOS_BANDA = ["", "mision secundaria", "hacer recordar", "las dos"];
const ETQ_USO = { "": "sin definir", "mision secundaria": "misión secundaria",
                  "hacer recordar": "hacer recordar", "las dos": "las dos" };
let filtroBanda = null, busquedaBanda = "";

function formBanda(b, alGuardar, alCancelar) {
  const txt = (ph) => el("input", { type: "text", placeholder: ph || "" });
  const sel = (opts, etq) => el("select", {}, opts.map((o) => el("option", { value: o }, etq ? t(etq(o)) : (o ? o : "—"))));
  const i = {
    nombre: txt("La Babosa"), pais: txt("Argentina"), ciudad: txt("Bahía Blanca"),
    genero: txt("rock barrial"), tema: txt(t("nombre del tema")), link: txt("https://…"),
    uso: sel(USOS_BANDA, (o) => ETQ_USO[o]),
    escenario: sel(["", ...idsDe("escenarios")]), npc: sel(["", ...idsDe("personajes")]),
    estado: sel(ESTADOS_BANDA, (o) => o),
  };
  const licencia = el("input", { type: "checkbox" });
  const humana = el("input", { type: "checkbox" });
  const notas = el("textarea", { class: "chico", placeholder: t("Contacto, condiciones, y si se rechaza: el motivo") });
  if (b) {
    for (const k of Object.keys(i)) i[k].value = b[k] || "";
    if (!i.estado.value) i.estado.value = "recibida";
    licencia.checked = !!b.licencia; humana.checked = !!b.humana; notas.value = b.notas || "";
  }
  const aviso = el("span", { class: "saved" });
  const guardar = async () => {
    const datos = { ...Object.fromEntries(Object.entries(i).map(([k, n]) => [k, n.value])),
                    licencia: licencia.checked, humana: humana.checked, notas: notas.value };
    if (!datos.nombre.trim()) {
      aviso.style.color = "var(--critical)"; aviso.textContent = t("falta el nombre de la banda"); return;
    }
    const r = b ? await api("PUT", "/api/banda", { id: b.id, datos })
                : await api("POST", "/api/banda", { datos });
    if (r.error) { aviso.style.color = "var(--critical)"; aviso.textContent = r.error; return; }
    alGuardar(b ? b.id : r.bandas[r.bandas.length - 1].id);
  };
  return el("div", { class: "banda-form" },
    el("div", { class: "campos" },
      campo(t("Banda"), i.nombre), campo(t("Tema"), i.tema), campo(t("Género"), i.genero),
      campo(t("País"), i.pais), campo(t("Ciudad"), i.ciudad),
      el("div", { class: "ancho2" }, campo(t("Web o playlist (el QR lleva acá)"), i.link)),
      campo(t("Uso en el juego"), i.uso), campo(t("Escenario"), i.escenario),
      campo(t("NPC que recuerda"), i.npc), campo(t("Estado"), i.estado),
      campo(t("Licencia firmada"), licencia), campo(t("Música hecha por humanos"), humana)),
    campo(t("Notas"), notas),
    el("div", { class: "row" },
      el("button", { class: "primary", onclick: guardar }, b ? t("guardar") : t("agregar banda")),
      alCancelar ? el("button", { onclick: alCancelar }, t("cancelar")) : null, aviso));
}

async function vistaBandas(recienGuardada) {
  const m = $("#main");
  m.textContent = "";
  const r = await api("GET", "/api/bandas");
  if (r.error) return;
  m.append(el("div", { class: "card" },
    el("h2", {}, t("Bandas en el juego")),
    el("div", { class: "sub", style: "margin-bottom:10px" },
      t("Bandas reales que suenan en los parlantes en lugar de Kelin Duma: como misión secundaria, o para hacer recordar a un NPC y destrabar un diálogo. Cada una sube su mp3 y un QR a su web o playlist, que aparece en las paredes o en el reproductor. Se guarda en gdd/bandas.json y los archivos en output/bandas/.")),
    el("div", { class: "sub", style: "margin-bottom:10px" },
      t("No pasa a «aprobada» sin licencia firmada, música hecha por humanos y el mp3.")),
    el("details", recienGuardada === undefined && !r.bandas.length ? { open: "" } : {},
      el("summary", { style: "cursor:pointer;font-weight:600;margin-bottom:8px" }, `+ ${t("Nueva banda")}`),
      formBanda(null, (id) => vistaBandas(id))),
    recienGuardada ? el("div", { class: "saved", style: "margin-top:8px" }, t("✓ banda {x} guardada", { x: recienGuardada })) : null));
  m.append(planTareas(r.tareas || []));

  const todas = [...r.bandas].reverse();     // la más nueva arriba
  if (!todas.length) {
    m.append(el("div", { class: "card sub" }, t("Todavía no hay bandas. La primera que mande su tema, cargala acá.")));
    return;
  }
  const lista = el("div");
  const chips = el("div", { class: "chips" });
  const buscar = el("input", { type: "search", placeholder: t("buscar banda, país, ciudad, género…"), value: busquedaBanda });
  const pintar = () => {
    const q = busquedaBanda.trim().toLowerCase();
    const vis = todas.filter((b) => (!filtroBanda || b.estado === filtroBanda) &&
      (!q || [b.id, b.nombre, b.tema, b.genero, b.pais, b.ciudad, b.notas].join(" ").toLowerCase().includes(q)));
    chips.textContent = "";
    chips.append(el("button", { class: "chip", "aria-pressed": String(!filtroBanda),
      onclick: () => { filtroBanda = null; pintar(); } }, t("Todas ({n})", { n: todas.length })));
    for (const e of ESTADOS_BANDA) {
      const n = todas.filter((b) => b.estado === e).length;
      if (n) chips.append(el("button", { class: "chip", "aria-pressed": String(filtroBanda === e),
        onclick: () => { filtroBanda = filtroBanda === e ? null : e; pintar(); } }, `${t(e)} · ${n}`));
    }
    lista.textContent = "";
    for (const b of vis) lista.append(tarjetaBanda(b));
    if (!vis.length) lista.append(el("div", { class: "card sub" }, t("Nada con ese filtro.")));
  };
  buscar.addEventListener("input", () => { busquedaBanda = buscar.value; pintar(); });
  m.append(el("div", { class: "card" }, el("div", { class: "row" },
    el("div", { style: "flex:1;min-width:220px" }, chips),
    el("label", { class: "campo", style: "min-width:200px" }, buscar))), lista);
  pintar();
}

// ── plan de implementación: tareas que se tildan, se editan y se comentan.
// Se guardan en gdd/bandas_tareas.json; el orden es el de la lista (rebanada vertical primero).
const FASES_TAREA = ["rebanada vertical", "después"];
const AREAS_TAREA = ["juego", "arte", "sonido", "qr", "visor a unity", "fuera del juego"];
let tareaAbierta = null;

function formTarea(tr, alGuardar, alCancelar) {
  const lista = el("datalist", { id: `areas-tarea-${tr ? tr.id : "nueva"}` }, AREAS_TAREA.map((a) => el("option", { value: a })));
  const titulo = el("input", { type: "text", placeholder: t("Qué hay que hacer, en una línea") });
  const area = el("input", { type: "text", list: lista.id });
  const fase = el("select", {}, FASES_TAREA.map((f) => el("option", { value: f }, t(f))));
  const detalle = el("textarea", { class: "chico", placeholder: t("Detalle: qué incluye, de qué depende") });
  if (tr) { titulo.value = tr.titulo || ""; area.value = tr.area || ""; fase.value = tr.fase || FASES_TAREA[0]; detalle.value = tr.detalle || ""; }
  const aviso = el("span", { class: "saved" });
  const guardar = async () => {
    const datos = { titulo: titulo.value, area: area.value, fase: fase.value, detalle: detalle.value };
    if (!datos.titulo.trim()) { aviso.style.color = "var(--critical)"; aviso.textContent = t("falta el título"); return; }
    const r = tr ? await api("PUT", "/api/banda_tarea", { id: tr.id, datos })
                 : await api("POST", "/api/banda_tarea", { datos });
    if (r.error) { aviso.style.color = "var(--critical)"; aviso.textContent = r.error; return; }
    alGuardar(r.tareas);
  };
  return el("div", { class: "lec-form" }, lista,
    el("div", { class: "ancho" }, campo(t("Tarea"), titulo)),
    campo(t("Área"), area), campo(t("Fase"), fase),
    el("div", { class: "ancho" }, campo(t("Detalle"), detalle)),
    el("div", { class: "row ancho" },
      el("button", { class: "primary", onclick: guardar }, tr ? t("guardar") : t("agregar tarea")),
      alCancelar ? el("button", { onclick: alCancelar }, t("cancelar")) : null, aviso));
}

function planTareas(tareasIni) {
  let tareas = tareasIni;
  const c = el("div", { class: "card" });
  const pintar = () => {
    c.textContent = "";
    const hechas = tareas.filter((x) => x.hecha).length;
    c.append(el("h2", {}, t("Plan de implementación")),
      el("div", { class: "row", style: "margin-bottom:8px" },
        el("span", { class: "sub" }, t("{h} de {n} hechas", { h: hechas, n: tareas.length })),
        el("progress", { class: "plan-barra", max: String(tareas.length || 1), value: String(hechas) })));
    for (const f of FASES_TAREA) {
      const deFase = tareas.filter((x) => (x.fase || FASES_TAREA[0]) === f);
      if (!deFase.length) continue;
      c.append(el("div", { class: "plan-fase" }, t(f), el("span", {}, ` · ${deFase.filter((x) => x.hecha).length}/${deFase.length}`)));
      for (const tr of deFase) c.append(filaTarea(tr));
    }
    c.append(el("details", {},
      el("summary", { style: "cursor:pointer;font-weight:600;margin-top:10px" }, `+ ${t("Nueva tarea")}`),
      formTarea(null, (lst) => { tareas = lst; pintar(); })));
  };
  const filaTarea = (tr) => {
    const fila = el("div", { class: `tarea${tr.hecha ? " hecha" : ""}` });
    const actualizar = (lst) => { tareas = lst; pintar(); };
    const check = el("input", { type: "checkbox", title: t("marcar como hecha") });
    check.checked = !!tr.hecha;
    check.addEventListener("change", async () => {
      const r = await api("PUT", "/api/banda_tarea", { id: tr.id, datos: { hecha: check.checked } });
      if (r.error) { check.checked = !check.checked; return; }
      actualizar(r.tareas);
    });
    const abierta = tareaAbierta === tr.id;
    const ncom = (tr.comentarios || []).length;
    fila.append(el("div", { class: "tarea-cab" },
      check,
      el("span", { class: "lec-id" }, tr.id),
      el("span", { class: "tarea-titulo", onclick: () => { tareaAbierta = abierta ? null : tr.id; pintar(); } }, tr.titulo),
      tr.area ? el("span", { class: "chip" }, tr.area) : null,
      el("span", { class: "sp" },
        el("button", { onclick: () => { tareaAbierta = abierta ? null : tr.id; pintar(); } },
          ncom ? t("💬 {n}", { n: ncom }) : t("comentar")),
        el("button", { onclick: () => {
          fila.textContent = "";
          fila.append(formTarea(tr, actualizar, pintar));
        } }, t("editar")),
        el("button", { class: "danger", onclick: async () => {
          if (!confirm(t("¿Borrar la tarea {x}?", { x: `${tr.id} ${tr.titulo}` }))) return;
          const r = await api("DELETE", `/api/banda_tarea?id=${encodeURIComponent(tr.id)}`);
          if (!r.error) actualizar(r.tareas);
        } }, t("borrar")))));
    if (tr.hecha && tr.hecha_el) fila.append(el("div", { class: "tarea-meta" }, t("hecha el {f}", { f: tr.hecha_el })));
    if (abierta) {
      if (tr.detalle) fila.append(el("p", { class: "tarea-detalle" }, tr.detalle));
      const lista = el("div", { class: "tarea-coms" });
      (tr.comentarios || []).forEach((cm, i) => lista.append(el("div", { class: "tarea-com" },
        el("span", { class: "tarea-meta" }, cm.fecha), " ", cm.texto,
        el("button", { class: "danger mini", title: t("borrar comentario"), onclick: async () => {
          const r = await api("DELETE", `/api/banda_tarea_comentario?id=${encodeURIComponent(tr.id)}&i=${i}`);
          if (!r.error) actualizar(r.tareas);
        } }, "✕"))));
      const caja = el("textarea", { class: "chico", placeholder: t("Comentario…") });
      fila.append(lista, el("div", { class: "row", style: "margin-top:6px" },
        el("label", { class: "campo", style: "flex:1" }, caja),
        el("button", { class: "primary", onclick: async () => {
          if (!caja.value.trim()) return;
          const r = await api("POST", "/api/banda_tarea_comentario", { id: tr.id, texto: caja.value });
          if (!r.error) actualizar(r.tareas);
        } }, t("comentar"))));
    } else if (tr.detalle) {
      fila.append(el("p", { class: "tarea-detalle corto" }, tr.detalle));
    }
    return fila;
  };
  pintar();
  return c;
}

function botonSubirBanda(b, campoArch, etiqueta, accept) {
  const input = el("input", { type: "file", accept, hidden: "" });
  const estado = el("span", { class: "saved" });
  input.addEventListener("change", async () => {
    const f = input.files[0];
    if (!f) return;
    estado.textContent = t("subiendo…");
    const r = await api("POST", "/api/banda_archivo",
      { id: b.id, campo: campoArch, nombre: f.name, data: await leerArchivo(f) });
    if (r.error) { estado.style.color = "var(--critical)"; estado.textContent = r.error; return; }
    vistaBandas(b.id);
  });
  return el("span", {}, input, el("button", { onclick: () => input.click() }, etiqueta), estado);
}

function tarjetaBanda(b) {
  const c = el("div", { class: `card banda est-${(b.estado || "").replace(/\s+/g, "-")}` });
  const pintar = () => {
    c.textContent = "";
    const lugar = [b.ciudad, b.pais].filter(Boolean).join(", ");
    c.append(el("div", { class: "lec-cab" },
      el("span", { class: "lec-id" }, b.id),
      el("span", { class: "lec-titulo" }, b.nombre),
      el("span", { class: "chip" }, t(b.estado)),
      b.uso ? el("span", { class: "chip" }, t(ETQ_USO[b.uso] || b.uso)) : null,
      el("span", { class: "sp" },
        el("button", { onclick: () => { c.textContent = ""; c.append(formBanda(b, () => vistaBandas(b.id), pintar)); } }, t("editar")),
        el("button", { class: "danger", onclick: async () => {
          if (!confirm(t("¿Borrar la banda {x}? Su mp3 y su QR van a la papelera.", { x: `${b.id} ${b.nombre}` }))) return;
          const r = await api("DELETE", `/api/banda?id=${encodeURIComponent(b.id)}`);
          if (!r.error) vistaBandas();
        } }, t("borrar")))));
    c.append(el("div", { class: "banda-cuerpo" },
      el("div", { class: "banda-datos" },
        el("p", {}, [b.tema ? `«${b.tema}»` : null, b.genero, lugar].filter(Boolean).join(" · ") || t("sin datos del tema")),
        b.link ? el("p", {}, el("a", { href: b.link, target: "_blank", rel: "noopener" }, b.link)) : null,
        el("p", { class: "banda-checks" },
          el("span", { class: b.licencia ? "ok" : "falta" }, `${b.licencia ? "✓" : "✗"} ${t("licencia firmada")}`),
          el("span", { class: b.humana ? "ok" : "falta" }, `${b.humana ? "✓" : "✗"} ${t("música hecha por humanos")}`)),
        (b.escenario || b.npc) ? el("p", {},
          b.escenario ? el("a", { href: `#/e/${b.escenario}` }, b.escenario) : null,
          b.escenario && b.npc ? " · " : null,
          b.npc ? el("a", { href: `#/e/${b.npc}` }, b.npc) : null) : null,
        b.mp3 ? el("audio", { controls: "", preload: "none", src: `/file?path=${encodeURIComponent(b.mp3)}` })
              : el("p", { class: "sub" }, t("Falta el mp3.")),
        b.notas ? el("p", { class: "banda-notas" }, b.notas) : null,
        el("div", { class: "row", style: "margin-top:8px" },
          botonSubirBanda(b, "mp3", b.mp3 ? t("reemplazar mp3") : t("subir mp3"), ".mp3,audio/mpeg"),
          botonSubirBanda(b, "qr", b.qr ? t("reemplazar QR") : t("subir QR"), "image/*"))),
      b.qr ? el("img", { class: "banda-qr", src: `/file?path=${encodeURIComponent(b.qr)}`, alt: `QR ${b.nombre}` })
           : el("div", { class: "banda-qr vacio" }, t("sin QR"))));
    c.append(el("div", { class: "meta" }, b.fecha, b.editado ? " " + t("· editado {f}", { f: b.editado }) : ""));
  };
  pintar();
  return c;
}


// ───────────────────────────────────────────── canciones
// Todas las canciones del juego: las de Kelin Duma (Suno), las de La Babosa y las de las
// bandas reales, con su letra, el prompt con que se generó y el audio. gdd/canciones.json.
const ESTADOS_CANCION = ["idea", "letra escrita", "generada", "en el juego", "descartada"];
let filtroCancion = null;

function formCancion(c, alGuardar, alCancelar) {
  const txt = (ph) => el("input", { type: "text", placeholder: ph || "" });
  const area = (ph) => el("textarea", { placeholder: ph || "" });
  const i = {
    titulo: txt("Intro"), artista: txt("Kelin Duma"), estilo: txt("reggaetón-pop"), bpm: txt("96"),
    suena_en: txt(t("intro, TV, radio, parlante de la morgue…")),
    escenario: el("select", {}, ["", ...idsDe("escenarios")].map((o) => el("option", { value: o }, o || "—"))),
    estado: el("select", {}, ESTADOS_CANCION.map((o) => el("option", { value: o }, t(o)))),
    letra: area(t("Letra completa")), prompt: area(t("Prompt de Suno (estilo y exclusiones)")),
    notas: area(t("Notas; si se descarta, el motivo")),
  };
  if (c) for (const k of Object.keys(i)) i[k].value = c[k] || "";
  if (!i.estado.value) i.estado.value = "idea";
  const aviso = el("span", { class: "saved" });
  const guardar = async () => {
    const datos = Object.fromEntries(Object.entries(i).map(([k, n]) => [k, n.value]));
    if (!datos.titulo.trim()) {
      aviso.style.color = "var(--critical)"; aviso.textContent = t("falta el título"); return;
    }
    const r = c ? await api("PUT", "/api/cancion", { id: c.id, datos })
                : await api("POST", "/api/cancion", { datos });
    if (r.error) { aviso.style.color = "var(--critical)"; aviso.textContent = r.error; return; }
    alGuardar(c ? c.id : r.canciones[r.canciones.length - 1].id);
  };
  return el("div", { class: "banda-form" },
    el("div", { class: "campos" },
      campo(t("Título"), i.titulo), campo(t("Artista"), i.artista), campo(t("Estilo"), i.estilo),
      campo("BPM", i.bpm), el("div", { class: "ancho2" }, campo(t("Dónde suena"), i.suena_en)),
      campo(t("Escenario"), i.escenario), campo(t("Estado"), i.estado)),
    campo(t("Letra"), i.letra), campo(t("Prompt"), i.prompt), campo(t("Notas"), i.notas),
    el("div", { class: "row" },
      el("button", { class: "primary", onclick: guardar }, c ? t("guardar") : t("agregar canción")),
      alCancelar ? el("button", { onclick: alCancelar }, t("cancelar")) : null, aviso));
}

async function vistaCanciones(recienGuardada) {
  const m = $("#main");
  m.textContent = "";
  const r = await api("GET", "/api/canciones");
  if (r.error) return;
  m.append(el("div", { class: "card" },
    el("h2", {}, t("Canciones")),
    el("div", { class: "sub", style: "margin-bottom:10px" },
      t("Todas las canciones del juego: las de Kelin Duma, las de La Babosa y las de las bandas reales, con su letra, el prompt con que se generaron y el audio. Se guarda en gdd/canciones.json y el audio en output/canciones/.")),
    el("details", {},
      el("summary", { style: "cursor:pointer;font-weight:600;margin-bottom:8px" }, `+ ${t("Nueva canción")}`),
      formCancion(null, (id) => vistaCanciones(id))),
    recienGuardada ? el("div", { class: "saved", style: "margin-top:8px" }, t("✓ canción {x} guardada", { x: recienGuardada })) : null));

  const todas = r.canciones;
  if (!todas.length) {
    m.append(el("div", { class: "card sub" }, t("Todavía no hay canciones.")));
    return;
  }
  const lista = el("div");
  const chips = el("div", { class: "chips" });
  const pintar = () => {
    const vis = todas.filter((c) => !filtroCancion || c.estado === filtroCancion);
    chips.textContent = "";
    chips.append(el("button", { class: "chip", "aria-pressed": String(!filtroCancion),
      onclick: () => { filtroCancion = null; pintar(); } }, t("Todas ({n})", { n: todas.length })));
    for (const e of ESTADOS_CANCION) {
      const n = todas.filter((c) => c.estado === e).length;
      if (n) chips.append(el("button", { class: "chip", "aria-pressed": String(filtroCancion === e),
        onclick: () => { filtroCancion = filtroCancion === e ? null : e; pintar(); } }, `${t(e)} · ${n}`));
    }
    lista.textContent = "";
    for (const c of vis) lista.append(tarjetaCancion(c));
    if (!vis.length) lista.append(el("div", { class: "card sub" }, t("Nada con ese filtro.")));
  };
  m.append(el("div", { class: "card" }, chips), lista);
  pintar();
}

function tarjetaCancion(c) {
  const card = el("div", { class: `card banda est-${(c.estado || "").replace(/\s+/g, "-")}` });
  const subir = () => {
    const input = el("input", { type: "file", accept: ".mp3,.wav,.ogg,audio/*", hidden: "" });
    const estado = el("span", { class: "saved" });
    input.addEventListener("change", async () => {
      const f = input.files[0];
      if (!f) return;
      estado.textContent = t("subiendo…");
      const r = await api("POST", "/api/cancion_audio", { id: c.id, nombre: f.name, data: await leerArchivo(f) });
      if (r.error) { estado.style.color = "var(--critical)"; estado.textContent = r.error; return; }
      vistaCanciones(c.id);
    });
    return el("span", {}, input,
      el("button", { onclick: () => input.click() }, c.audio ? t("reemplazar audio") : t("subir audio")), estado);
  };
  const pintar = () => {
    card.textContent = "";
    card.append(el("div", { class: "lec-cab" },
      el("span", { class: "lec-id" }, c.id),
      el("span", { class: "lec-titulo" }, `«${c.titulo}»`),
      c.artista ? el("span", { class: "chip" }, c.artista) : null,
      el("span", { class: "chip" }, t(c.estado)),
      el("span", { class: "sp" },
        el("button", { onclick: () => { card.textContent = ""; card.append(formCancion(c, () => vistaCanciones(c.id), pintar)); } }, t("editar")),
        el("button", { class: "danger", onclick: async () => {
          if (!confirm(t("¿Borrar la canción {x}? Su audio va a la papelera.", { x: `${c.id} ${c.titulo}` }))) return;
          const r = await api("DELETE", `/api/cancion?id=${encodeURIComponent(c.id)}`);
          if (!r.error) vistaCanciones();
        } }, t("borrar")))));
    const datos = [c.estilo, c.bpm ? `${c.bpm} bpm` : ""].filter(Boolean).join(" · ");
    card.append(el("div", { class: "banda-datos" },
      datos ? el("p", {}, datos) : null,
      c.suena_en ? el("p", {}, `${t("Suena en")}: ${c.suena_en}`) : null,
      c.escenario ? el("p", {}, el("a", { href: `#/e/${c.escenario}` }, c.escenario)) : null,
      c.audio ? el("audio", { controls: "", preload: "none", src: `/file?path=${encodeURIComponent(c.audio)}` })
              : el("p", { class: "sub" }, t("Falta el audio.")),
      c.letra ? el("details", {}, el("summary", {}, t("Letra")), el("pre", { class: "md", style: "white-space:pre-wrap" }, c.letra)) : null,
      c.prompt ? el("details", {}, el("summary", {}, t("Prompt")), el("pre", { style: "white-space:pre-wrap" }, c.prompt)) : null,
      c.notas ? el("p", { class: "banda-notas" }, c.notas) : null,
      el("div", { class: "row", style: "margin-top:8px" }, subir())));
    card.append(el("div", { class: "meta" }, c.fecha, c.editado ? " " + t("· editado {f}", { f: c.editado }) : ""));
  };
  pintar();
  return card;
}


// ───────────────────────────────────────────── intros
// Las intros del juego (V2, social media…), cada una separada: su .blend vigente y sus
// variantes, su carpeta en el repo (docs y scripts) y sus exports. Registro:
// output/intros/intros.json; la lógica vive en scripts/intro.py.
let pollIntro = null;
const pararPoll = () => { if (pollIntro) { clearTimeout(pollIntro); pollIntro = null; } };
const fechaCorta = (iso) => (iso || "").replace("T", " ");
const abrirEnMac = (id, que, path) => api("POST", "/api/intro_abrir", { id, que, path });

function formNuevaIntro(intros) {
  const txt = (ph) => el("input", { type: "text", placeholder: ph || "" });
  const i = {
    id: txt("social_media"), nombre: txt("Intro social media"),
    alias: txt(t("intro social media, intro redes")),
    desde: el("select", {}, el("option", { value: "" }, t("— vacía, sin .blend —")),
      ...intros.map((x) => el("option", { value: x.id }, t("copia de la vigente de {x}", { x: x.nombre })))),
    descripcion: el("textarea", { class: "chico", placeholder: t("Para qué es esta intro: público, duración, dónde se publica…") }),
  };
  const aviso = el("span", { class: "saved" });
  const crear = async () => {
    if (!i.id.value.trim() || !i.nombre.value.trim()) {
      aviso.style.color = "var(--critical)"; aviso.textContent = t("faltan el id o el nombre"); return;
    }
    aviso.style.color = ""; aviso.textContent = i.desde.value ? t("copiando el .blend en Blender…") : t("creando…");
    const r = await api("POST", "/api/intro", Object.fromEntries(Object.entries(i).map(([k, n]) => [k, n.value])));
    if (r.error) { aviso.style.color = "var(--critical)"; aviso.textContent = r.error; return; }
    irA(`#/intros/${r.intro.id}`);
  };
  return el("div", { class: "banda-form" },
    el("div", { class: "campos" },
      campo(t("Id (carpetas y comandos)"), i.id), campo(t("Nombre"), i.nombre),
      el("div", { class: "ancho2" }, campo(t("Cómo la vas a nombrar (separado por comas)"), i.alias)),
      el("div", { class: "ancho2" }, campo(t("Arranca de"), i.desde))),
    campo(t("Descripción"), i.descripcion),
    el("div", { class: "row" }, el("button", { class: "primary", onclick: crear }, t("crear intro")), aviso));
}

function barraExport(e) {
  if (!e) return el("div", { class: "sub" }, t("Todavía no se exportó desde acá."));
  const pct = e.progreso || 0;
  const cab = e.estado === "renderizando" ? t("Exportando {v}… {p} %", { v: e.variante, p: pct })
            : e.estado === "listo" ? t("✓ Último render de Blender: {v}", { v: e.variante })
            : t("✗ El último export falló ({v})", { v: e.variante });
  return el("div", { class: `intro-export est-${e.estado}` },
    el("div", {}, el("strong", {}, cab), " ", el("span", { class: "sub" }, fechaCorta(e.inicio))),
    e.estado === "renderizando" ? el("div", { class: "progreso" }, el("div", { style: `width:${pct}%` })) : null,
    e.estado === "listo" ? el("div", { class: "sub" },
      `${e.salida} · ${e.duracion} s · ${e.ancho}×${e.alto}` + (e.audio ? "" : " · ⚠ SIN AUDIO")) : null,
    e.error ? el("pre", { class: "md", style: "white-space:pre-wrap;max-height:140px" }, e.error) : null,
    (e.rutas_rotas || []).length ? el("div", { class: "msg err" },
      t("⚠ {n} clip(s) con la ruta rota en el .blend: salen en negro.", { n: e.rutas_rotas.length })) : null);
}

// ── piezas visuales de Intros
// Cada intro tiene un color propio (por su orden en el registro), que se repite en la portada
// y en su ficha. El estado va aparte: punto de color + palabra.
const COLORES_INTRO = ["#3b82f6", "#0d9488", "#a855f7", "#db2777", "#c2700c", "#64748b"];
const colorIntro = (intros, it) => COLORES_INTRO[Math.max(0, intros.indexOf(it)) % COLORES_INTRO.length];
const TONO_ESTADO = { "activa": "good", "en pausa": "warning", "elegida": "accent", "descartada": "ink-3",
  "En revisión": "warning", "En curso": "accent", "Aprobado": "good", "Hecho": "good",
  "Bloqueado": "critical", "Reabierto": "serious", "Pendiente": "ink-3" };
const pastilla = (estado) => el("span", { class: "in-estado", style: `--tono:var(--${TONO_ESTADO[estado] || "ink-3"})` }, t(estado));
const archivoDe = (ruta) => ruta.split("/").pop();
const verArchivo = (ruta) => `/file?path=${encodeURIComponent(ruta)}`;

function haceCuanto(iso) {
  if (!iso) return "—";
  const dia = (d) => new Date(d.getFullYear(), d.getMonth(), d.getDate());
  const f = new Date(iso.length === 10 ? iso + "T12:00" : iso);
  const n = Math.round((dia(new Date()) - dia(f)) / 864e5);
  const hora = iso.length > 10 ? " " + iso.slice(11, 16) : "";
  if (n <= 0) return t("hoy") + hora;
  if (n === 1) return t("ayer") + hora;
  return n < 30 ? t("hace {n} días", { n }) : iso.slice(0, 10);
}

const exportDe = (it, ruta) => it.exports.find((e) => e.ruta === ruta || e.ruta.endsWith("/" + ruta));
const fichaExport = (it, x) => (it.historial_exports || []).find((h) => x.ruta === h.patron || x.ruta.endsWith("/" + h.patron));
const motorExport = (it, x) => fichaExport(it, x)?.motor
  || (x.ruta.startsWith(it.export_dir_abs + "/") ? "Blender" : t("Motor por verificar"));

// Lo último de una intro, siempre con la misma forma: sus piezas registradas (la más reciente
// primero) o, si no tiene, su último export.
function piezasDe(it) {
  const fecha = (p) => Object.values(p.videos || {}).map((r) => exportDe(it, r)?.fecha || "").sort().pop() || p.fecha || "";
  if ((it.piezas || []).length)
    return it.piezas.map((p) => ({ ...p, cuando: fecha(p) })).sort((a, b) => b.cuando.localeCompare(a.cuando));
  const x = it.exports.find((e) => !e.en_curso);
  if (!x) return [];
  const f = fichaExport(it, x) || {};
  return [{ id: it.id, nombre: t("Último montaje"), revision: archivoDe(x.ruta).replace(/\.mp4$/, ""), cuando: x.fecha,
            motor: motorExport(it, x), videos: { [it.audio || "EN"]: x.ruta }, doc: f.doc, scripts: f.script ? [f.script] : [] }];
}
const ultimoMovimiento = (it) => [it.exports.find((e) => !e.en_curso)?.fecha, it.variantes[0]?.modificado]
  .filter(Boolean).sort().pop() || it.creada || "";

// Los montajes arrancan en negro: la miniatura muestra un cuadro de más adelante y, al darle
// play, el video empieza desde el principio.
function videoIntro(it, x, attrs = {}) {
  const v = el("video", { preload: "metadata", playsinline: "", ...attrs,
    src: `/api/intro_video?id=${encodeURIComponent(it.id)}&path=${encodeURIComponent(x.ruta)}` });
  if (attrs.autoplay == null) {
    let muestra = null;
    v.addEventListener("loadedmetadata", () => { if (v.paused) v.currentTime = muestra = v.duration * .3; }, { once: true });
    v.addEventListener("play", () => {
      if (muestra != null && Math.abs(v.currentTime - muestra) < .5) v.currentTime = 0;
    }, { once: true });
  }
  return v;
}
function miniatura(it, p) {
  const x = p && Object.values(p.videos || {}).map((r) => exportDe(it, r)).find(Boolean);
  return el("div", { class: "in-mini" }, x ? videoIntro(it, x, { muted: "", tabindex: "-1" })
    : el("span", {}, t("Sin video todavía")));
}

// Los enlaces relativos de un .md apuntan a archivos del repo: los .md se abren en la pestaña
// Documentos; el resto, en otra pestaña del navegador.
function enlazarMd(nodo, rutaDoc, abrirDoc) {
  for (const a of nodo.querySelectorAll("a[href]")) {
    const h = a.getAttribute("href");
    if (/^([a-z]+:|#|\/)/i.test(h)) continue;
    let rel;
    try { rel = decodeURIComponent(new URL(h, "http://x/" + encodeURI(rutaDoc)).pathname.slice(1)); } catch { continue; }
    if (rel.endsWith(".md") && rel.startsWith("output/intros/")) {
      a.removeAttribute("target");
      a.addEventListener("click", (e) => { e.preventDefault(); abrirDoc(rel); });
    }
    a.setAttribute("href", verArchivo(rel));
  }
  return nodo;
}

async function vistaIntros() {
  pararPoll();
  const m = $("#main");
  const r = await api("GET", "/api/intros");
  if (r.error || location.hash !== "#/intros") return;
  m.textContent = "";
  const nueva = el("div", { class: "card", hidden: "" }, el("h2", {}, t("Nueva intro")), formNuevaIntro(r.intros));
  m.append(el("div", { class: "in-titulo" },
    el("h2", {}, t("Intros")),
    el("button", { onclick: () => { nueva.hidden = !nueva.hidden; } }, `+ ${t("Nueva intro")}`)), nueva);

  // Lo más reciente de todas las intros, arriba de todo.
  const orden = [...r.intros].sort((a, b) =>
    (a.estado === "descartada") - (b.estado === "descartada") || ultimoMovimiento(b).localeCompare(ultimoMovimiento(a)));
  const candidatas = orden.filter((i) => i.estado !== "descartada")
    .flatMap((it) => piezasDe(it).filter((p) => p.cuando && p.videos).map((p) => ({ it, p })))
    .sort((a, b) => b.p.cuando.localeCompare(a.p.cuando));
  if (candidatas.length) {
    const { it, p } = candidatas[0];
    m.append(el("section", { class: "in-ultimo", style: `--c:${colorIntro(r.intros, it)}` },
      panelPieza(it, p, { abrirDoc: (ruta) => { docPedido = ruta; irA(`#/intros/${it.id}/docs`); },
        antes: el("div", { class: "in-antetitulo" }, t("Lo último que se trabajó"), " · ", el("strong", {}, it.nombre)),
        despues: el("button", { class: "primary", onclick: () => irA(`#/intros/${it.id}`) }, t("abrir {x} →", { x: it.nombre })) })));
  }

  m.append(el("h3", { class: "in-sub" }, t("Todas las intros")));
  const grilla = el("div", { class: "in-grilla" });
  for (const it of orden) {
    const ps = piezasDe(it);
    grilla.append(el("a", { class: `in-tarjeta${it.estado === "descartada" ? " apagada" : ""}`, href: `#/intros/${it.id}`,
                            style: `--c:${colorIntro(r.intros, it)}` },
      miniatura(it, ps.find((p) => p.videos)),
      el("div", { class: "in-cuerpo" },
        el("div", { class: "in-cab" }, el("strong", {}, it.nombre), pastilla(it.estado)),
        el("div", { class: "in-fecha" }, `${t("Último cambio")}: ${haceCuanto(ultimoMovimiento(it))}`),
        it.descripcion ? el("p", { class: "in-desc" }, it.descripcion) : null,
        (it.piezas || []).length ? el("ul", { class: "in-piezas" }, ps.map((p) =>
          el("li", {}, el("span", {}, p.nombre, " ", el("small", {}, p.revision)), pastilla(p.estado)))) : null,
        it.export_estado && it.export_estado.estado === "renderizando" ? barraExport(it.export_estado) : null)));
  }
  m.append(grilla);
  if (r.intros.some((x) => x.export_estado && x.export_estado.estado === "renderizando")) {
    // Solo se repinta si no hay un video en marcha ni un formulario abierto.
    const seguir = () => {
      if (location.hash !== "#/intros") return;
      if (!nueva.hidden || [...m.querySelectorAll("video")].some((v) => !v.paused)) pollIntro = setTimeout(seguir, 4000);
      else vistaIntros();
    };
    pollIntro = setTimeout(seguir, 4000);
  }
}

// Una pieza con todo lo suyo: video EN/ES, estado, próximo paso y archivos relacionados.
function panelPieza(it, p, { abrirDoc, antes, despues }) {
  const opciones = [...Object.entries(p.videos || {}).map(([k, ruta]) => ({ k, ruta })),
    ...Object.entries(p.fragmentos || {}).map(([k, ruta]) => ({ k: `${t("Fragmento")} ${k}`, ruta }))];
  const marco = el("div", { class: "in-video" });
  const selector = el("div", { class: "in-selector", role: "group" });
  const elegir = (o, tocar) => {
    const x = exportDe(it, o.ruta);
    marco.textContent = "";
    marco.append(x ? videoIntro(it, x, tocar ? { controls: "", autoplay: "" } : { controls: "" })
      : el("span", {}, t("Archivo no disponible")));
    selector.textContent = "";
    selector.append(...opciones.map((q) => el("button", { "aria-pressed": String(q === o), title: archivoDe(q.ruta),
      onclick: () => elegir(q, true) }, q.k)));
    if (x) selector.append(el("button", { class: "in-finder", title: x.ruta,
      onclick: () => abrirEnMac(it.id, "export", x.ruta) }, t("Mostrar en Finder")));
  };
  if (opciones.length) elegir(opciones[0], false);
  else marco.append(el("span", {}, t("Sin video todavía")));

  const rel = [
    p.doc && [t("Notas"), "doc", p.doc], p.reproduccion && [t("Reconstruir"), "doc", p.reproduccion],
    p.planos && [t("Planos"), "datos", p.planos], ...(p.scripts || []).map((s) => [t("Script"), "script", s]),
  ].filter(Boolean);
  const meta = [p.duracion != null ? minSeg(p.duracion) : null, p.motor, haceCuanto(p.cuando || p.fecha)];
  return el("div", { class: "in-panel" },
    el("div", {}, marco, selector),
    el("div", { class: "in-info" }, antes || null,
      el("div", { class: "in-cab" }, el("h3", {}, p.nombre), p.estado ? pastilla(p.estado) : null),
      el("div", { class: "in-version" }, p.revision),
      el("div", { class: "in-fecha" }, meta.filter(Boolean).join(" · ")),
      p.proximo ? el("div", { class: "in-proximo" }, el("b", {}, t("Próximo paso")), p.proximo) : null,
      rel.length ? el("div", { class: "in-rel" }, el("b", {}, t("Archivos relacionados")),
        rel.map(([lbl, tipo, ruta]) => el("a", { href: verArchivo(ruta), target: "_blank", title: ruta,
          onclick: (e) => { if (ruta.endsWith(".md")) { e.preventDefault(); abrirDoc(ruta); } } },
          el("span", { class: `in-tipo t-${tipo}` }, lbl), el("span", {}, archivoDe(ruta))))) : null,
      p.verificacion ? el("div", { class: "in-fecha" }, `✓ ${p.verificacion}`) : null,
      despues ? el("div", {}, despues) : null));
}

// Documentos: índice a la izquierda (los del registro arriba, el resto por carpeta), lectura a la derecha.
function visorDoc(it, rutas) {
  const indice = el("nav", { class: "in-indice" });
  const barra = el("div", { class: "row", style: "margin-bottom:9px" });
  const cuerpo = el("div");
  const aviso = el("span", { class: "saved" });
  const nodo = el("div", { class: "card in-docs" }, indice, el("div", { class: "in-lectura" }, barra, cuerpo));
  let actual = null, md = "", modo = "render";
  // Hay decenas de README.md: el nombre útil es el de su carpeta.
  const nombre = (p) => {
    const partes = p.replace(it.carpeta + "/", "").split("/");
    const f = partes.pop();
    return f === "README.md" ? (partes.length ? partes.pop() : t("Ficha de la intro")) : f.replace(/\.md$/, "");
  };
  const enlace = (p) => el("button", { "data-doc": p, title: p, onclick: () => cargarDoc(p) }, nombre(p));
  const principales = rutas.filter((p) => (it.docs || []).includes(p));
  const grupos = new Map();
  for (const p of rutas.filter((x) => !principales.includes(x))) {
    const partes = p.replace(it.carpeta + "/", "").split("/");
    const g = partes.length > 1 ? partes[0] : t("raíz");
    grupos.set(g, [...(grupos.get(g) || []), p]);
  }
  if (principales.length) indice.append(el("b", {}, t("Principales")), ...principales.map(enlace));
  for (const [g, ps] of grupos)
    indice.append(el("details", {}, el("summary", {}, `${g} (${ps.length})`), ...ps.map(enlace)));

  const pintar = () => {
    barra.textContent = ""; cuerpo.textContent = "";
    for (const b of indice.querySelectorAll("button")) {
      const es = b.dataset.doc === actual;
      b.setAttribute("aria-current", String(es));
      if (es && b.closest("details")) b.closest("details").open = true;
    }
    const tab = (id, lbl) => el("button", { "aria-current": String(modo === id), onclick: () => { modo = id; pintar(); } }, lbl);
    barra.append(tab("render", t("Renderizado")), tab("texto", t("Texto")), tab("editar", t("Editar")),
      el("code", { class: "in-ruta" }, actual));
    if (modo === "render")
      cuerpo.append(enlazarMd(el("div", { class: "md-render", html: mdRender(md || t("*(vacía)*")) }), actual, cargarDoc));
    else if (modo === "texto") cuerpo.append(el("pre", { class: "md" }, md));
    else {
      const ta = el("textarea", { style: "min-height:420px" });
      ta.value = md;
      cuerpo.append(ta);
      barra.append(el("button", { class: "primary", onclick: async () => {
        const r = await api("PUT", "/api/intro_doc", { path: actual, markdown: ta.value });
        if (r.error) return;
        md = ta.value; aviso.textContent = t("✓ guardado en {x}", { x: r.path }); modo = "render"; pintar();
      } }, t("guardar")), el("button", { onclick: () => { modo = "render"; pintar(); } }, t("cancelar")));
    }
    barra.append(aviso);
  };
  const cargarDoc = async (p) => {
    const r = await api("GET", `/api/intro_doc?path=${encodeURIComponent(p)}`);
    if (r.error) return;
    actual = p; md = r.markdown; modo = "render"; aviso.textContent = ""; pintar();
  };
  if (!rutas.length) cuerpo.append(el("div", { class: "sub" }, t("Sin documentos.")));
  return { nodo, cargarDoc, abierto: () => actual };
}

let docPedido = null;      // documento que otra vista pidió abrir al entrar a la ficha
const PESTANAS_INTRO = ["resumen", "videos", "blender", "docs", "archivos"];

async function vistaIntro(id, pestana) {
  pararPoll();
  const m = $("#main");
  const r = await api("GET", "/api/intros");
  if (r.error || location.hash.split("/")[2] !== id) return;
  const it = r.intros.find((x) => x.id === id);
  m.textContent = "";
  if (!it) { m.append(el("div", { class: "card" }, t("No existe la intro {x}.", { x: id }))); return; }
  let activa = PESTANAS_INTRO.includes(pestana) ? pestana : "resumen";
  const recargar = () => vistaIntro(id, activa);
  const piezas = piezasDe(it);

  // ── cabecera y datos editables
  const cab = el("div", { class: "in-encabezado" });
  const pintarCab = () => {
    cab.textContent = "";
    cab.append(
      el("button", { onclick: () => irA("#/intros") }, `← ${t("Intros")}`),
      el("h2", {}, it.nombre), pastilla(it.estado),
      el("span", { class: "in-fecha" }, `${t("Último cambio")}: ${haceCuanto(ultimoMovimiento(it))}`),
      el("button", { class: "sp", onclick: editar }, t("editar")));
  };
  const editar = () => {
    const i = {
      nombre: el("input", { type: "text" }), alias: el("input", { type: "text" }),
      estado: el("select", {}, r.estados.map((e) => el("option", { value: e }, t(e)))),
      escena: el("input", { type: "text" }), audio: el("input", { type: "text" }),
      descripcion: el("textarea", { class: "chico" }),
      nota: el("textarea", { class: "chico", placeholder: t("Si se descarta, el motivo") }),
    };
    for (const k of Object.keys(i)) i[k].value = k === "alias" ? (it.alias || []).join(", ") : (it[k] || "");
    const aviso = el("span", { class: "saved" });
    cab.textContent = "";
    cab.append(el("div", { class: "banda-form", style: "flex:1" },
      el("div", { class: "campos" }, campo(t("Nombre"), i.nombre), campo(t("Estado"), i.estado),
        campo(t("Escena del montaje"), i.escena), campo(t("Idioma del audio"), i.audio),
        el("div", { class: "ancho2" }, campo(t("Alias (separados por comas)"), i.alias))),
      campo(t("Descripción"), i.descripcion), campo(t("Notas"), i.nota),
      el("div", { class: "row", style: "margin-top:8px" },
        el("button", { class: "primary", onclick: async () => {
          const datos = Object.fromEntries(Object.entries(i).map(([k, n]) => [k, n.value]));
          const x = await api("PUT", "/api/intro", { id: it.id, datos });
          if (x.error) { aviso.style.color = "var(--critical)"; aviso.textContent = x.error; return; }
          recargar();
        } }, t("guardar")),
        el("button", { onclick: pintarCab }, t("cancelar")), aviso)));
  };
  pintarCab();

  // ── documentos
  const mds = [...new Set([...(it.docs || []), ...it.archivos.map((a) => a.path).filter((p) => p.endsWith(".md"))])];
  const docs = visorDoc(it, mds);
  const abrirDoc = (ruta) => { docs.cargarDoc(ruta); mostrar("docs"); window.scrollTo({ top: 0 }); };

  // ── resumen: qué es lo último, qué sigue y qué archivos lo componen
  const resumen = el("div");
  if (it.descripcion) resumen.append(el("p", { class: "in-bajada" }, it.descripcion));
  const conVideo = piezas.filter((p) => p.videos), sinVideo = piezas.filter((p) => !p.videos);
  if (conVideo.length > 1) resumen.append(el("h3", { class: "in-sub" }, t("Última versión de cada pieza")));
  for (const p of conVideo) resumen.append(el("section", { class: "in-ultimo" }, panelPieza(it, p, { abrirDoc })));
  if (!piezas.length) resumen.append(el("div", { class: "card" }, t("Todavía no hay exports.")));
  if (sinVideo.length) resumen.append(el("h3", { class: "in-sub" }, t("Sin montar todavía")),
    el("div", { class: "card in-pendientes" }, sinVideo.map((p) => el("div", {},
      el("strong", {}, p.nombre), pastilla(p.estado), el("span", { class: "in-fecha" }, p.proximo || ""),
      p.doc ? el("button", { onclick: () => abrirDoc(p.doc) }, t("Notas")) : null))));
  if (it.tablero) {
    const ruta = `${it.carpeta}/${it.tablero}`;
    const caja = el("div", { class: "card" }, el("h2", {}, t("Para retomar")));
    resumen.append(caja);
    api("GET", `/api/intro_doc?path=${encodeURIComponent(ruta)}`).then((d) => {
      const seccion = ((d.markdown || "").split(/^## Para retomar\s*$/m)[1] || "").split(/^## /m)[0].trim();
      const bloques = seccion.split(/\n\s*\n/).filter(Boolean);
      const parte = (bs) => enlazarMd(el("div", { class: "in-md", html: mdRender(bs.join("\n\n")) }), ruta, abrirDoc);
      if (bloques.length) caja.append(parte(bloques.slice(0, 1)));
      if (bloques.length > 1) caja.append(el("details", {},
        el("summary", {}, t("Entradas anteriores ({n})", { n: bloques.length - 1 })), parte(bloques.slice(1))));
      caja.append(el("button", { style: "margin-top:8px", onclick: () => abrirDoc(ruta) }, t("Abrir el tablero completo")));
    });
  }
  resumen.append(el("details", { class: "card" }, el("summary", {}, t("Datos y carpetas")),
    it.nota ? el("p", { class: "banda-notas" }, it.nota) : null,
    el("p", { class: "in-fecha" }, `${t("Se la nombra como")}: ${(it.alias || []).map((a) => `«${a}»`).join(", ")}`),
    el("p", { class: "in-fecha" }, `${t("Scripts de montaje")}: `, el("code", {}, it.scripts_dir)),
    el("div", { class: "row" },
      el("button", { onclick: () => abrirEnMac(it.id, "repo") }, t("📁 carpeta del repo")),
      el("button", { onclick: () => abrirEnMac(it.id, "carpeta_blender") }, t("📁 carpeta de Blender")),
      el("button", { onclick: () => abrirEnMac(it.id, "exports") }, t("📁 carpeta de exports")))));

  // ── videos: agrupados por entrega, la más nueva primero
  const videos = el("div");
  const reproductor = el("div", { class: "card in-repro", hidden: "" });
  videos.append(reproductor);
  const verExport = (x) => {
    reproductor.hidden = false;
    reproductor.textContent = "";
    reproductor.append(el("div", { class: "in-cab" }, el("strong", {}, x.archivo),
      el("button", { onclick: () => { reproductor.textContent = ""; reproductor.hidden = true; } }, t("cerrar"))),
      videoIntro(it, x, { controls: "", autoplay: "" }));
    reproductor.scrollIntoView({ behavior: "smooth", block: "center" });
  };
  const actuales = new Set(piezas.flatMap((p) => [...Object.values(p.videos || {}), ...Object.values(p.fragmentos || {})])
    .map((ruta) => exportDe(it, ruta)).filter(Boolean));
  const entregas = new Map();
  for (const x of it.exports) {
    const g = x.ruta.match(/\/revisiones\/([^/]+)\//)?.[1] || (x.anterior ? t("Otras revisiones") : t("Exports de Blender"));
    entregas.set(g, [...(entregas.get(g) || []), x]);
  }
  const filaVideo = (x) => {
    const f = fichaExport(it, x);
    return el("div", { class: `intro-fila${actuales.has(x) ? " vigente" : ""}` },
      el("div", {}, el("span", { class: "nombre" }, x.archivo),
        actuales.has(x) ? el("span", { class: "in-ahora" }, t("Última versión")) : null,
        f ? el("details", { class: "in-fecha" }, el("summary", {}, t("Origen del montaje")),
          el("div", { style: "overflow-wrap:anywhere" }, f.origen),
          f.verificacion ? el("div", {}, f.verificacion) : null,
          f.script ? el("a", { target: "_blank", href: verArchivo(f.script) }, t("Ver script")) : null,
          f.receta ? el("div", {}, el("code", {}, `/opt/anaconda3/bin/python3 scripts/reproducir_intro.py ${f.receta} --destino /tmp/${f.receta}-reconstruido`)) : null) : null),
      el("span", { class: "in-fecha" }, `${motorExport(it, x)} · ${fechaCorta(x.fecha)} · ${x.mb} MB${x.en_curso ? " · " + t("renderizando") : ""}`),
      el("span", { class: "sp" },
        x.en_curso ? null : el("button", { onclick: () => verExport(x) }, t("▶ ver")),
        el("button", { onclick: () => abrirEnMac(it.id, "export", x.ruta) }, "Finder")));
  };
  for (const [g, xs] of entregas) {
    const pieza = (it.piezas || []).find((p) => p.id === g);
    const vigente = xs.some((x) => actuales.has(x));
    videos.append(el("details", { class: `card in-entrega${vigente ? " actual" : ""}`, ...(vigente ? { open: "" } : {}) },
      el("summary", {}, el("strong", {}, pieza ? pieza.nombre : g), pieza ? el("code", {}, g) : null,
        el("span", { class: "in-fecha" }, `${t("{n} video(s)", { n: xs.length })} · ${haceCuanto(xs[0].fecha)}`)),
      ...(() => {
        const nuevas = xs.filter((x) => actuales.has(x)), viejas = xs.filter((x) => !actuales.has(x));
        if (!nuevas.length || !viejas.length) return xs.map(filaVideo);
        return [...nuevas.map(filaVideo), el("details", { class: "in-mas" },
          el("summary", {}, t("Versiones anteriores ({n})", { n: viejas.length })), viejas.map(filaVideo))];
      })()));
  }
  if (!it.exports.length) videos.append(el("div", { class: "card" }, t("Todavía no hay exports.")));

  // ── Blender: export y variantes
  const blender = el("div");
  const cExp = el("div", { class: "card" }, el("h2", {}, t((it.piezas || []).length ? "Exportar base de Blender" : "Exportar")));
  const selVar = el("select", {}, it.variantes.map((v) =>
    el("option", { value: v.archivo }, `${v.vigente ? "★ " : ""}${v.variante} · ${fechaCorta(v.modificado)}`)));
  const estadoBox = el("div");
  const renderando = it.export_estado && it.export_estado.estado === "renderizando";
  if ((it.piezas || []).length) cExp.append(el("div", { class: "msg warn" },
    t("El montaje y la aprobación de cada pieza se siguen por separado. El .blend de base no contiene las revisiones de FFmpeg.")));
  cExp.append(
    el("div", { class: "in-fecha", style: "margin-bottom:8px" },
      t("Renderiza la escena del montaje sin abrir la interfaz de Blender y verifica duración, resolución y audio. El nombre lleva variante, idioma (según los subtítulos activos en el .blend) y fecha; nunca pisa un export anterior.")),
    el("div", { class: "row" }, selVar,
      el("button", { class: "primary", disabled: renderando || !it.variantes.length ? "" : null, onclick: async () => {
        const x = await api("POST", "/api/intro_export", { id: it.id, archivo: selVar.value });
        if (!x.error) recargar();
      } }, t("▶ exportar")),
      renderando ? el("button", { class: "danger", onclick: async () => {
        if (!confirm(t("¿Cancelar el export en curso?"))) return;
        await api("POST", "/api/intro_cancelar", { id: it.id }); recargar();
      } }, t("cancelar export")) : null),
    estadoBox);
  estadoBox.append(barraExport(it.export_estado));

  const cVar = el("div", { class: "card" }, el("h2", {}, t("Variantes en Blender ({n})", { n: it.variantes.length })),
    el("div", { class: "in-fecha", style: "margin-bottom:8px" }, it.blend_dir_abs));
  const nomVar = el("input", { type: "text", placeholder: t("nombre de la variante nueva") });
  const avisoVar = el("span", { class: "saved" });
  cVar.append(el("div", { class: "row", style: "margin-bottom:8px" }, nomVar,
    el("button", { onclick: async () => {
      if (!nomVar.value.trim()) return;
      const x = await api("POST", "/api/intro_variante", { id: it.id, nombre: nomVar.value });
      if (x.error) { avisoVar.style.color = "var(--critical)"; avisoVar.textContent = x.error; return; }
      recargar();
    } }, t("+ nueva variante desde la vigente")), avisoVar));
  const filaVar = (v) => el("div", { class: `intro-fila${v.vigente ? " vigente" : ""}` },
    el("div", {}, el("span", { class: "nombre" }, v.variante),
      v.vigente ? el("span", { class: "in-ahora" }, t("vigente")) : null),
    el("span", { class: "in-fecha" }, `${fechaCorta(v.modificado)} · ${v.archivo}`),
    el("span", { class: "sp" },
      v.vigente ? null : el("button", { onclick: async () => {
        const x = await api("PUT", "/api/intro_vigente", { id: it.id, archivo: v.archivo });
        if (!x.error) recargar();
      } }, t("marcar vigente")),
      el("button", { onclick: () => abrirEnMac(it.id, "blend", v.archivo) }, t("abrir en Blender"))));
  const viejas = it.variantes.filter((v) => !v.vigente);
  cVar.append(...it.variantes.filter((v) => v.vigente).map(filaVar));
  if (viejas.length) cVar.append(el("details", { class: "in-mas" },
    el("summary", {}, t("Otras variantes ({n})", { n: viejas.length })), viejas.map(filaVar)));
  if (!it.variantes.length) cVar.append(el("div", { class: "sub" },
    t("Sin .blend todavía. Guardá el primero en la carpeta de Blender y marcalo vigente.")));
  blender.append(cExp, cVar);

  // ── archivos: por carpeta. Una intro puede tener miles, así que cada carpeta se llena al abrirla.
  const archivos = el("div", { class: "card" });
  const buscar = el("input", { type: "search", class: "in-buscar", placeholder: t("Buscar por nombre o carpeta…") });
  const lista = el("div");
  const filaArch = (a, base) => el("div", { class: "in-arch" },
    el("a", { href: verArchivo(a.path), target: "_blank", title: a.path,
      onclick: (e) => { if (a.path.endsWith(".md")) { e.preventDefault(); abrirDoc(a.path); } } }, a.path.slice(base.length + 1)),
    el("span", { class: "in-fecha" }, a.kb > 1024 ? `${(a.kb / 1024).toFixed(1)} MB` : `${a.kb} KB`));
  const TOPE = 200;
  const carpeta = (nombre, ruta, xs) => {
    const d = el("details", { class: "in-carpeta" },
      el("summary", {}, `📁 ${nombre}`, el("span", { class: "in-fecha" }, t("{n} archivo(s)", { n: xs.length }))));
    d.addEventListener("toggle", () => { if (d.open && d.children.length === 1) d.append(arbol(xs, ruta)); });
    return d;
  };
  const arbol = (xs, base) => {
    const caja = el("div", { class: "in-rama" }), subs = new Map(), sueltos = [];
    for (const a of xs) {
      const resto = a.path.slice(base.length + 1).split("/");
      if (resto.length > 1) subs.set(resto[0], [...(subs.get(resto[0]) || []), a]);
      else sueltos.push(a);
    }
    for (const [n, ys] of subs) caja.append(carpeta(n, `${base}/${n}`, ys));
    caja.append(...sueltos.map((a) => filaArch(a, base)));
    return caja;
  };
  const pintarArch = () => {
    const q = buscar.value.trim().toLowerCase();
    lista.textContent = "";
    if (!q) { lista.append(arbol(it.archivos, it.carpeta)); return; }
    const xs = it.archivos.filter((a) => a.path.slice(it.carpeta.length).toLowerCase().includes(q));
    lista.append(el("div", { class: "in-fecha" }, t("{n} archivo(s)", { n: xs.length }) +
      (xs.length > TOPE ? " · " + t("se muestran los primeros {n}", { n: TOPE }) : "")),
      ...xs.slice(0, TOPE).map((a) => filaArch(a, it.carpeta)));
  };
  buscar.addEventListener("input", pintarArch);
  archivos.append(el("div", { class: "row", style: "margin-bottom:8px" }, buscar, el("code", { class: "in-ruta" }, it.carpeta)), lista);
  pintarArch();

  // ── pestañas
  const paneles = { resumen, videos, blender, docs: docs.nodo, archivos };
  const rotulos = { resumen: t("Resumen"), videos: `${t("Videos")} · ${it.exports.length}`, blender: `Blender · ${it.variantes.length}`,
    docs: `${t("Documentos")} · ${mds.length}`, archivos: `${t("Archivos")} · ${it.archivos.length}` };
  const tira = el("div", { class: "in-pestanas" }, PESTANAS_INTRO.map((k) =>
    el("button", { "data-p": k, onclick: () => mostrar(k) }, rotulos[k])));
  function mostrar(k) {
    activa = k;
    for (const [n, nodo] of Object.entries(paneles)) {
      nodo.hidden = n !== k;
      if (n !== k) for (const v of nodo.querySelectorAll("video")) v.pause();
    }
    for (const b of tira.children) b.setAttribute("aria-current", String(b.dataset.p === k));
    if (k === "docs" && !docs.abierto() && mds.length && !docPedido) docs.cargarDoc(mds[0]);
    // Sin sumar historial: «atrás» vuelve a la portada, no a la pestaña anterior.
    history.replaceState(null, "", `#/intros/${id}${k === "resumen" ? "" : "/" + k}`);
  }
  m.append(el("div", { class: "in-ficha", style: `--c:${colorIntro(r.intros, it)}` }, cab, tira, ...Object.values(paneles)));
  mostrar(activa);
  if (docPedido) { const d = docPedido; docPedido = null; abrirDoc(d); }

  if (renderando) {
    const aca = () => location.hash.split("/")[2] === id;
    const seguir = async () => {
      if (!aca()) return;
      const x = await api("GET", "/api/intros");
      const y = x.intros && x.intros.find((z) => z.id === id);
      if (!y || !aca()) return;
      if (!y.export_estado || y.export_estado.estado !== "renderizando") return recargar();
      estadoBox.textContent = ""; estadoBox.append(barraExport(y.export_estado));
      pollIntro = setTimeout(seguir, 3000);
    };
    pollIntro = setTimeout(seguir, 3000);
  }
}


// ───────────────────────────────────────────── reproductor
// Los MP3 que Cristian lleva en el aparato. No hay registro: la carpeta de Unity
// StreamingAssets/Musica es la fuente, y scripts/musica_juego.py la lee y la modifica.
let pollMusica = null, destinoMusica = "";
const pesoMB = (b) => `${(b / 1048576).toFixed(1)} MB`;
const minSeg = (s) => s ? `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, "0")}` : "–";
const musica = (op, datos = {}) => api("POST", "/api/musica", { op, ...datos });

// Elegir la carpeta de destino, con la opción de crear una ahí mismo.
function selectorCarpeta(carpetas) {
  const sel = el("select", {}, ...carpetas.map((c) => el("option", { value: c.nombre }, c.nombre)),
    el("option", { value: "/nueva" }, t("+ carpeta nueva…")));
  const nueva = el("input", { type: "text", placeholder: t("Nombre de la carpeta nueva"), "aria-label": t("Nombre de la carpeta nueva") });
  const esNueva = () => sel.value === "/nueva";
  const ver = () => nueva.classList.toggle("hidden", !esNueva());
  if (carpetas.some((c) => c.nombre === destinoMusica)) sel.value = destinoMusica;
  sel.addEventListener("change", () => { ver(); if (esNueva()) nueva.focus(); else destinoMusica = sel.value; });
  ver();
  // Devuelve la carpeta elegida; si es nueva la crea primero. null = no se pudo.
  const resolver = async (avisar) => {
    if (!esNueva()) return sel.value;
    if (!nueva.value.trim()) { avisar(t("falta el nombre de la carpeta")); nueva.focus(); return null; }
    const r = await musica("crear_carpeta", { nombre: nueva.value });
    if (r.error) { avisar(r.error); return null; }
    sel.prepend(el("option", { value: r.carpeta }, r.carpeta));
    sel.value = destinoMusica = r.carpeta; nueva.value = ""; ver();
    return r.carpeta;
  };
  return { nodo: el("div", { class: "row" }, sel, nueva), resolver };
}

const resumenMusica = (r) => [
  r.agregados.length || !(r.repetidos.length || r.fallados.length) ? t("✓ {n} agregados", { n: r.agregados.length }) : null,
  r.repetidos.length ? t("{n} ya estaban", { n: r.repetidos.length }) : null,
  r.fallados.length ? t("{n} no entraron", { n: r.fallados.length }) : null].filter(Boolean).join(" · ");

const fallasMusica = (fallados) => fallados.length
  ? el("ul", { class: "plain" }, ...fallados.map((f) => el("li", {}, `${f.nombre} — ${f.error}`))) : null;

async function subirMusica(archivos, carpeta, avisar) {
  const total = { agregados: [], repetidos: [], fallados: [] };
  for (let i = 0; i < archivos.length; i++) {
    const f = archivos[i];
    avisar(t("subiendo {i} de {n}… ({f})", { i: i + 1, n: archivos.length, f: f.name }));
    let r;
    try {
      const x = await fetch(`/api/musica_subir?carpeta=${encodeURIComponent(carpeta)}&nombre=${encodeURIComponent(f.name)}`,
        { method: "POST", headers: { "Content-Type": "application/octet-stream" }, body: f });
      r = await x.json();
    } catch (e) { r = { error: e.message }; }
    if (r.error) total.fallados.push({ nombre: f.name, error: r.error });
    else for (const k of Object.keys(total)) total[k].push(...r[k]);
  }
  return total;
}

async function vistaReproductor(aviso) {
  pararPoll();
  clearTimeout(pollMusica);
  const r = await api("GET", "/api/musica");
  if (location.hash !== "#/reproductor") return;
  const m = $("#main");
  m.textContent = "";
  if (r.error) { m.append(el("div", { class: "msg err" }, r.error)); return; }
  const elegidos = new Map();   // "carpeta/archivo" → {carpeta, archivo}
  const temas = r.carpetas.flatMap((c) => c.temas);

  // ── agregar
  const destino = selectorCarpeta(r.carpetas);
  const input = el("input", { type: "file", multiple: "", hidden: "", accept: ".mp3,.zip,.wav,.flac,.m4a,.aac,.ogg,.opus,.aif,.aiff" });
  const zona = zonaSoltar(input, t("Arrastrá acá los mp3 o un .zip (también convierte wav, flac, m4a y ogg), o hacé clic para elegirlos"));
  const url = el("input", { type: "text", placeholder: "https://www.youtube.com/watch?v=…" });
  const titulo = el("input", { type: "text", placeholder: t("el título del video") });
  const lista = el("input", { type: "checkbox" });
  // Link de radio (start_radio o lista RD…): sigue con las próximas, hasta el máximo elegido.
  const cuantas = el("input", { type: "number", min: "1", max: "100", style: "width:70px" });
  try { cuantas.value = localStorage.getItem("radio_max") || 10; } catch (_) { cuantas.value = 10; }
  const esRadio = () => /[?&]list=RD/.test(url.value) || (/[?&]list=/.test(url.value) && /[?&]start_radio/.test(url.value));
  const opLista = el("label", {}, lista, " ", t("bajar la lista entera"));
  const opRadio = el("label", {}, t("📻 Es una radio: bajar hasta"), " ", cuantas, " ", t("canciones (esta y las próximas)"));
  const verOpciones = () => {
    opRadio.classList.toggle("hidden", !esRadio());
    opLista.classList.toggle("hidden", esRadio());
    titulo.disabled = esRadio() ? +cuantas.value !== 1 : lista.checked;   // con varias, cada una lleva su título de YouTube
  };
  for (const n of [url, lista, cuantas]) n.addEventListener("input", verOpciones);
  cuantas.addEventListener("change", () => { try { localStorage.setItem("radio_max", cuantas.value); } catch (_) { /* da igual */ } });
  verOpciones();
  const estado = el("span", { class: "saved" });
  const avisar = (x) => { estado.textContent = x; };
  const subir = el("button", { class: "primary", onclick: async () => {
    const archivos = [...input.files];
    if (!archivos.length) return avisar(t("elegí archivos primero"));
    subir.disabled = true;
    const carpeta = await destino.resolver(avisar);
    if (carpeta === null) { subir.disabled = false; return; }
    vistaReproductor(await subirMusica(archivos, carpeta, avisar));
  } }, t("subir"));
  const bajar = el("button", { class: "primary", onclick: async () => {
    if (!url.value.trim()) return avisar(t("pegá una dirección de YouTube"));
    bajar.disabled = true;
    const carpeta = await destino.resolver(avisar);
    const x = carpeta === null ? { error: 1 } : await musica("youtube",
      { url: url.value, carpeta, titulo: titulo.disabled ? "" : titulo.value, lista: !esRadio() && lista.checked, maximo: cuantas.value });
    if (x.error) { bajar.disabled = false; return; }
    vistaReproductor();
  } }, t("bajar mp3"));

  m.append(el("div", { class: "card" },
    el("h2", {}, t("MP3 del reproductor del juego")),
    el("div", { class: "sub" }, t("Lo que hay en el MP3 de Cristian. Cada carpeta es un artista en la pantalla del aparato y los temas salen en orden alfabético por nombre de archivo. Los cambios se ven la próxima vez que se abre el reproductor en el juego.")),
    el("div", { class: "row", style: "margin:8px 0" },
      el("strong", {}, t("{c} carpetas · {n} temas · {p}", { c: r.carpetas.length, n: temas.length,
        p: pesoMB(temas.reduce((a, x) => a + x.bytes, 0)) })),
      el("button", { onclick: () => musica("abrir"), title: r.raiz }, "Finder")),
    el("div", { class: "campo" }, t("Guardar en"), destino.nodo),
    el("div", { style: "margin-top:10px" }, zona, input, el("div", { class: "row", style: "margin-top:6px" }, subir)),
    el("div", { class: "campos", style: "margin-top:14px" },
      campo(t("Dirección de YouTube"), url), campo(t("Nombre del tema (opcional)"), titulo)),
    el("div", { class: "row", style: "margin-top:6px" }, bajar, opLista, opRadio, estado),
    el("div", { class: "sub", style: "margin-top:8px" }, t("El juego corre también en Windows: los signos : ? * / se cambian o se sacan del nombre.")),
    aviso ? el("div", { class: "msg " + (aviso.fallados.length ? "warn" : "ok") },
      el("div", {}, resumenMusica(aviso), fallasMusica(aviso.fallados))) : null));

  // ── descargas: se refresca solo esta tarjeta, para no borrar lo que se está escribiendo
  const jobs = el("div", { class: "card" });
  m.append(jobs);
  const pintarJobs = (ds) => {
    jobs.classList.toggle("hidden", !ds.length);
    jobs.textContent = "";
    jobs.append(el("h2", {}, t("Descargas de YouTube")), ...ds.map((d) => el("div", { class: "mus-job" },
      el("div", { class: "row" }, el("strong", {}, t(d.estado) + (d.estado === "bajando" && d.item ? ` ${d.item}` : "")), el("span", {}, `${d.detalle || d.url} → ${d.carpeta}`),
        d.estado === "bajando" ? el("button", { onclick: () => musica("cancelar", { id: d.id }) }, t("cancelar")) : null),
      d.estado === "bajando" ? el("div", { class: "progreso" }, el("div", { style: `width:${d.progreso}%` }))
        : d.estado === "cancelada" ? null : el("div", { class: "sub" }, resumenMusica(d)),
      fallasMusica(d.fallados))));
  };
  const seguir = (ds) => {
    pintarJobs(ds);
    const activas = ds.filter((d) => d.estado === "bajando").map((d) => d.id);
    if (!activas.length) return;
    pollMusica = setTimeout(async () => {
      const x = await api("GET", "/api/musica");
      if (location.hash !== "#/reproductor" || !jobs.isConnected || x.error) return;
      if (x.descargas.some((d) => activas.includes(d.id) && d.estado === "lista")) pintarCarpetas(x);
      seguir(x.descargas);
    }, 1500);
  };

  // ── carpetas
  const zonaCarpetas = el("div");
  const barra = el("div", { class: "card mus-barra hidden" });
  m.append(zonaCarpetas, barra);
  const hacer = async (op, datos) => { const x = await musica(op, datos); if (!x.error) vistaReproductor(); return x; };

  const filaTema = (c, x, carpetas) => {
    const clave = `${c.nombre}/${x.archivo}`, ref = { carpeta: c.nombre, archivo: x.archivo };
    const tilde = el("input", { type: "checkbox", "aria-label": x.titulo, onchange: () => {
      if (tilde.checked) elegidos.set(clave, ref); else elegidos.delete(clave);
      pintarBarra(carpetas);
    } });
    tilde.checked = elegidos.has(clave);
    const fila = el("div", { class: "mus-tema", draggable: "true" });
    fila.addEventListener("dragstart", (ev) => {
      // arrastrar un tema tildado se lleva todos los tildados
      const van = elegidos.has(clave) ? [...elegidos.values()] : [ref];
      ev.dataTransfer.setData("application/x-arg-temas", JSON.stringify(van));
      ev.dataTransfer.effectAllowed = "move";
    });
    const escuchar = el("button", { title: t("escuchar"), "aria-label": t("escuchar"), onclick: () => {
      const ya = fila.querySelector("audio");
      for (const a of document.querySelectorAll(".mus-tema audio")) { a.pause(); a.remove(); }
      if (!ya) fila.append(el("audio", { controls: "", autoplay: "",
        src: `/api/musica_audio?carpeta=${encodeURIComponent(c.nombre)}&archivo=${encodeURIComponent(x.archivo)}` }));
    } }, "▶");
    const renombrar = () => {
      if (fila.querySelector(".editor")) return;
      fila.draggable = false;   // si no, seleccionar texto con el mouse arrastra la fila
      const n = el("input", { type: "text", "aria-label": t("Nombre") }); n.value = x.titulo;
      const cerrar = () => { ed.remove(); fila.draggable = true; };
      const guardar = () => n.value.trim() && n.value !== x.titulo ? hacer("editar", { temas: [ref], titulo: n.value }) : cerrar();
      n.addEventListener("keydown", (e) => { if (e.key === "Enter") guardar(); if (e.key === "Escape") cerrar(); });
      const ed = el("div", { class: "editor campo" }, n, el("div", { class: "row" },
        el("button", { class: "primary", onclick: guardar }, t("guardar")), el("button", { onclick: cerrar }, t("cancelar"))));
      fila.append(ed); n.focus(); n.select();
    };
    fila.append(tilde, el("span", { class: "nombre" }, x.titulo),
      el("span", { class: "sub" }, `${minSeg(x.segundos)} · ${pesoMB(x.bytes)}`),
      el("span", { class: "sp" }, escuchar, el("button", { onclick: renombrar }, t("renombrar")),
        el("button", { class: "danger", onclick: () => {
          if (confirm(t("¿Mandar {x} a la papelera?", { x: x.titulo }))) hacer("borrar", { temas: [ref] });
        } }, t("borrar"))));
    return fila;
  };

  const tarjetaCarpeta = (c, carpetas) => {
    const card = el("div", { class: "card mus-carpeta" });
    const nombre = el("span", { class: "lec-titulo" }, c.nombre);
    const renombrar = () => {
      const n = el("input", { type: "text", "aria-label": t("Nombre") }); n.value = c.nombre;
      let listo = false;
      const fin = (guardar) => {
        if (listo) return; listo = true;
        if (guardar && n.value.trim() && n.value !== c.nombre) hacer("renombrar_carpeta", { carpeta: c.nombre, nombre: n.value });
        n.replaceWith(nombre);
      };
      n.addEventListener("keydown", (e) => { if (e.key === "Enter") fin(true); if (e.key === "Escape") fin(false); });
      n.addEventListener("blur", () => fin(false));
      nombre.replaceWith(n); n.focus(); n.select();
    };
    card.append(el("div", { class: "lec-cab" }, nombre, el("span", { class: "sub" }, String(c.temas.length)),
      c.atada ? el("span", { class: "chip", title: t("Está atada a la variable «MP3 {x}» del juego: no se puede renombrar, borrar ni dejar vacía.", { x: c.nombre }) }, t("🔒 la usa un puzzle")) : null,
      el("span", { class: "sp" }, el("button", { onclick: () => musica("abrir", { carpeta: c.nombre }) }, "Finder"),
        c.atada ? null : el("button", { onclick: renombrar }, t("renombrar")),
        c.atada ? null : el("button", { class: "danger", onclick: () => {
          if (confirm(t("¿Mandar la carpeta {x} y sus {n} temas a la papelera?", { x: c.nombre, n: c.temas.length })))
            hacer("borrar_carpeta", { carpeta: c.nombre });
        } }, t("borrar")))),
      ...c.temas.map((x) => filaTema(c, x, carpetas)));
    if (!c.temas.length) card.append(el("div", { class: "sub" }, t("Carpeta vacía: no aparece en el reproductor hasta que tenga un tema.")));
    // Soltar acá: temas de otra carpeta (los mueve) o archivos del Finder (los sube).
    const sirve = (ev) => ["application/x-arg-temas", "Files"].some((x) => ev.dataTransfer.types.includes(x));
    card.addEventListener("dragover", (ev) => { if (sirve(ev)) { ev.preventDefault(); card.classList.add("encima"); } });
    card.addEventListener("dragleave", (ev) => { if (!card.contains(ev.relatedTarget)) card.classList.remove("encima"); });
    card.addEventListener("drop", async (ev) => {
      if (!sirve(ev)) return;
      ev.preventDefault(); card.classList.remove("encima");
      const van = ev.dataTransfer.getData("application/x-arg-temas");
      if (van) return hacer("editar", { temas: JSON.parse(van), carpeta: c.nombre });
      const archivos = [...ev.dataTransfer.files];
      if (archivos.length) vistaReproductor(await subirMusica(archivos, c.nombre, avisar));
    });
    return card;
  };

  function pintarBarra(carpetas) {
    barra.classList.toggle("hidden", !elegidos.size);
    barra.textContent = "";
    if (!elegidos.size) return;
    const d = selectorCarpeta(carpetas), err = el("span", { class: "saved" });
    barra.append(el("div", { class: "row" },
      el("strong", {}, t("{n} elegidos", { n: elegidos.size })), t("Mover a"), d.nodo,
      el("button", { class: "primary", onclick: async () => {
        const carpeta = await d.resolver((x) => { err.textContent = x; });
        if (carpeta !== null) hacer("editar", { temas: [...elegidos.values()], carpeta });
      } }, t("mover")),
      el("button", { class: "danger", onclick: () => {
        if (confirm(t("¿Mandar {n} tema(s) a la papelera?", { n: elegidos.size }))) hacer("borrar", { temas: [...elegidos.values()] });
      } }, t("borrar")),
      el("button", { onclick: () => { elegidos.clear(); vistaReproductor(); } }, t("quitar selección")), err));
  }

  function pintarCarpetas(x) {
    zonaCarpetas.textContent = "";
    zonaCarpetas.append(...x.carpetas.map((c) => tarjetaCarpeta(c, x.carpetas)));
    if (x.papelera.length) zonaCarpetas.append(el("div", { class: "card" }, el("details", {},
      el("summary", { style: "cursor:pointer" }, t("Papelera ({n})", { n: x.papelera.length })),
      ...x.papelera.map((p) => el("div", { class: "row", style: "margin-top:6px" },
        el("span", {}, p.que === "carpeta" ? `${p.nombre} (${t("carpeta")})` : `${p.carpeta} / ${p.nombre}`),
        el("span", { class: "sub" }, fechaCorta(p.fecha)),
        el("button", { onclick: () => hacer("restaurar", { id: p.id }) }, t("restaurar")))))));
  }
  pintarCarpetas(r);
  seguir(r.descargas);
}


// ───────────────────────────────────────────── router por hash
// La navegación va por el hash de la URL en vez de un stack propio: así el botón
// atrás DEL NAVEGADOR funciona, recargar te deja donde estabas, y volver desde un
// item te devuelve al escenario del que viniste, no a la grilla de items.
//
//   #/panel                        el panel
//   #/tipo/escenarios              una grilla
//   #/tipo/escenarios/propuesto    una grilla con filtro (el filtro también vuelve)
//   #/e/esc_morgue_penna           el detalle de una entidad
//   #/pendientes
//   #/lecciones
//   #/bandas
//   #/canciones
//   #/intros  ·  #/intros/v2  ·  #/intros/v2/videos (blender, docs, archivos)
//   #/reproductor

const irA = (hash) => {
  if (location.hash === hash) ruta();       // mismo destino: repintar sin duplicar historial
  else location.hash = hash;
};

function ruta() {
  // Mientras /api/todo no llegó (o falló), no hay nada que pintar: cargar()
  // vuelve a llamar a ruta() cuando D está listo.
  if (!D || D.error) return;
  const h = (location.hash || "#/panel").replace(/^#/, "");
  const p = h.split("/").filter(Boolean);
  const marcar = (v) => {
    for (const b of document.querySelectorAll("nav button[data-v]"))
      b.setAttribute("aria-current", String(b.dataset.v === v));
  };
  if (p[0] === "e" && p[1]) {
    const t = (D && D.entidades[p[1]] && D.entidades[p[1]].tipo) || "";
    marcar(t);
    return abrir(p[1]);
  }
  if (p[0] === "tipo" && TITULOS[p[1]]) {
    marcar(p[1]);
    filtroEstado = p[2] || null;
    return grilla(p[1]);
  }
  if (p[0] === "pendientes") { marcar("pendientes"); return pendientes(); }
  if (p[0] === "lecciones") { marcar("lecciones"); return vistaLecciones(); }
  if (p[0] === "suscripciones") { marcar("suscripciones"); return vistaSuscripciones(); }
  if (p[0] === "bandas") { marcar("bandas"); return vistaBandas(); }
  if (p[0] === "canciones") { marcar("canciones"); return vistaCanciones(); }
  if (p[0] === "reproductor") { marcar("reproductor"); return vistaReproductor(); }
  if (p[0] === "intros") { marcar("intros"); return p[1] ? vistaIntro(p[1], p[2]) : vistaIntros(); }
  pararPoll();
  marcar("panel");
  return panel();
}

// "volver" = atrás del navegador. Si se entró directo por URL y no hay historial,
// cae a la grilla del tipo.
function volver(tipoFallback) {
  if (history.length > 1) history.back();
  else irA(`#/tipo/${tipoFallback}`);
}

async function cargar() {
  D = await api("GET", "/api/todo");
  if (D.error) return;
  pintarSub();
  ruta();
}

function pintarSub() {
  if (!D || D.error) return;
  const n = Object.keys(D.entidades).length;
  const v = D.validacion;
  $("#sub").textContent = t("{n} entidades", { n }) + " · " +
    (v.ok ? (v.avisos.length ? t("{n} aviso(s)", { n: v.avisos.length }) : t("todo cierra"))
          : t("{n} error(es)", { n: v.errores.length }));
}

for (const b of document.querySelectorAll("nav button[data-v]"))
  b.addEventListener("click", () => irA(b.dataset.v === "panel" ? "#/panel"
                                     : b.dataset.v === "pendientes" ? "#/pendientes"
                                     : b.dataset.v === "lecciones" ? "#/lecciones"
                                     : b.dataset.v === "suscripciones" ? "#/suscripciones"
                                     : b.dataset.v === "bandas" ? "#/bandas"
                                     : b.dataset.v === "canciones" ? "#/canciones"
                                     : b.dataset.v === "intros" ? "#/intros"
                                     : b.dataset.v === "reproductor" ? "#/reproductor"
                                     : `#/tipo/${b.dataset.v}`));
$("#tema").addEventListener("click", () => {
  const r = document.documentElement;
  r.dataset.theme = r.dataset.theme === "dark" ? "light" : "dark";
});
for (const b of document.querySelectorAll("button[data-idioma]"))
  b.addEventListener("click", () => ponerIdioma(b.dataset.idioma));
window.addEventListener("hashchange", ruta);
ponerIdioma(IDIOMA, false);
cargar();
