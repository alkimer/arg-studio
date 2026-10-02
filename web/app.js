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
    el("strong", {}, "Se rompió algo: "), String(msg),
    detalle ? el("pre", { class: "md", style: "margin-top:6px;max-height:160px" }, String(detalle)) : null));
  b.append(el("button", { onclick: () => b.remove() }, "cerrar"));
  try {
    fetch("/api/log", { method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ mensaje: String(msg), detalle: String(detalle || ""),
                             url: location.hash, fecha: new Date().toISOString() }) });
  } catch (_) { /* si no se puede loguear, al menos ya se ve en pantalla */ }
}
window.addEventListener("error", (e) => mostrarError(e.message, e.error && e.error.stack));
window.addEventListener("unhandledrejection", (e) =>
  mostrarError("promesa rechazada: " + (e.reason && e.reason.message || e.reason),
               e.reason && e.reason.stack));

const api = async (m, ruta, body) => {
  let r;
  try {
    r = await fetch(ruta, {
      method: m,
      headers: body ? { "Content-Type": "application/json" } : undefined,
      body: body ? JSON.stringify(body) : undefined,
    });
  } catch (e) {
    mostrarError(`no pude hablar con el servidor (${m} ${ruta})`, e.message);
    return { error: "sin conexión con el servidor" };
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
    copiado.textContent = `✓ ${dice}`;
    setTimeout(() => { copiado.textContent = ""; }, 1800);
  };
  const ov = el("div", { class: "lightbox", onclick: (e) => { if (e.target === ov) cerrar(); } },
    el("div", { class: "lb-barra" },
      el("span", { class: "lb-ruta" },
        titulo ? el("strong", {}, titulo) : null,
        el("code", { title: abs }, path)),
      el("span", { class: "row" }, copiado,
        el("button", { onclick: () => copiar(path, "ruta del repo copiada") }, "copiar ruta"),
        el("button", { onclick: () => copiar(abs, "ruta completa copiada") }, "copiar ruta completa"),
        el("button", { onclick: cerrar }, "cerrar ✕"))),
    el("img", { src: `/file?path=${encodeURIComponent(path)}`, alt: titulo || "" }));
  document.addEventListener("keydown", alTeclado);
  document.body.append(ov);
}

const ESTADOS = {
  aprobado:   { icono: "●", txt: "aprobado" },
  propuesto:  { icono: "◐", txt: "propuesto" },
  banco:      { icono: "○", txt: "en banco" },
  archivado:  { icono: "✕", txt: "archivado" },
  descartado: { icono: "✕", txt: "descartado" },
};
const TITULOS = {
  mapas: "Mapas", escenarios: "Escenarios", personajes: "Personajes",
  items: "Items", puzzles: "Puzzles", cinematicas: "Cinemáticas",
};

let D = null;              // /api/todo
let filtroEstado = null;

// estado + icono + etiqueta: nunca color solo
const badge = (e) => {
  const s = ESTADOS[e] || { icono: "?", txt: e || "?" };
  return el("span", { class: `est e-${e}` }, el("i", {}), `${s.icono} ${s.txt}`);
};

// `zoom: false` para las imágenes que viven dentro de un control clickeable (la tira
// de candidatas): ahí el clic es "seleccionar", y si además abriera el lightbox se
// comería el clic del botón con stopPropagation y no seleccionaría nunca.
const img = (path, alt, cls, zoom = true) =>
  path ? el("img", { src: `/file?path=${encodeURIComponent(path)}`, alt: alt || "",
                     class: cls || "", loading: "lazy",
                     ...(zoom ? { title: "clic para ver a pantalla completa",
                                  onclick: (e) => { e.stopPropagation(); lightbox(path, alt); } }
                              : {}) })
       : el("span", { class: "none" }, "sin imagen");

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
      el("div", { class: "n" }, `aprobados de ${g.length} · ${pr} en discusión`),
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
    const c = el("div", { class: "card" }, el("h2", {}, "Mapa general"));
    c.append(el("div", { style: "cursor:pointer", onclick: () => irA(`#/e/${principal.id}`) },
      img(principal.imagen, principal.nombre, "hero")));
    c.append(el("div", { class: "row", style: "margin-top:8px" },
      el("strong", {}, principal.nombre), badge(principal.estado),
      el("button", { onclick: () => irA(`#/e/${principal.id}`) }, "ver / cambiar imagen"),
      el("button", { onclick: () => irA("#/tipo/mapas") }, `los ${mapas.length} mapas`)));
    m.append(c);
  }

  // integridad
  const integ = el("div", { class: "card" }, el("h2", {}, "Integridad referencial"));
  if (v.ok && !v.avisos.length) integ.append(el("div", { class: "msg ok" }, "✓ Todo cierra."));
  if (!v.ok) integ.append(el("div", { class: "msg err" }, `✕ ${v.errores.length} error(es) — el commit está bloqueado`));
  for (const e of v.errores) integ.append(el("div", { class: "msg err" }, e));
  for (const a of v.avisos) integ.append(el("div", { class: "msg warn" }, `◐ ${a}`));
  m.append(integ);

  // bloqueantes del registro
  const bl = D.meta.bloqueantes || [];
  if (bl.length) {
    const c = el("div", { class: "card" }, el("h2", {}, `Bloqueantes (${bl.length})`));
    const ul = el("ul", { class: "plain" });
    for (const b of bl) ul.append(el("li", { html: mdInline(b) }));
    c.append(ul);
    m.append(c);
  }

  // lo que tiene comentarios míos
  const conCom = ents.filter((e) => e.n_comentarios).sort((a, b) => b.n_comentarios - a.n_comentarios);
  if (conCom.length) {
    const c = el("div", { class: "card" }, el("h2", {}, "Con comentarios tuyos"));
    const ch = el("div", { class: "chips" });
    for (const e of conCom) ch.append(el("button", { class: "chip", onclick: () => irA(`#/e/${e.id}`) },
      `${e.id} · ${e.n_comentarios}`));
    c.append(ch);
    m.append(c);
  }

  m.append(el("div", { class: "card" }, el("h2", {}, "Versión vigente"),
    el("div", { class: "row" },
      el("code", {}, `gdd/ideas/${D.meta.version_idea_vigente || "?"}`),
      el("span", { class: "sub" }, `registro actualizado ${D.meta.actualizado || "?"}`))));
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
    el("span", { class: "sub", id: "cuenta" }, "ningún archivo elegido"));
  const cuenta = () => {
    const n = input.files ? input.files.length : 0;
    z.querySelector("#cuenta").textContent = n
      ? (n === 1 ? input.files[0].name : `${n} archivos elegidos`)
      : "ningún archivo elegido";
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
    progreso(`subiendo ${i + 1} de ${archivos.length}… (${f.name})`);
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
    ? `${ok.length} de ${ok.length + fallados.length} subidas. `
    : `✓ ${ok.length} ${ok.length === 1 ? "archivo subido" : "archivos subidos"}. `));
  if (extra) linea.append(extra);
  caja.append(linea);
  if (fallados.length) {
    const ul = el("ul", { class: "plain" });
    fallados.forEach((f) => ul.append(el("li", {}, `${f.nombre} — ${f.error}`)));
    caja.append(el("div", {}, el("div", { class: "sub" }, "No entraron:"), ul));
  }
}

// ───────────────────────────────────────────── alta de entidades
// El id se deriva del nombre y se muestra ANTES de crear: un id mal puesto
// después hay que renombrarlo en el registro, en las fichas y en la prosa.
const PREFIJOS = { escenarios: "esc_", personajes: "npc_", items: "item_",
                   puzzles: "pz_", mapas: "mapa_", cinematicas: "cin_" };
const DIFICULTADES = ["tutorial", "facil", "media", "media_alta", "dificil"];
const SINGULAR = { escenarios: "escenario", personajes: "personaje", items: "item",
                   puzzles: "puzzle", mapas: "mapa", cinematicas: "cinemática" };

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
    el("h2", {}, `Nuevo ${SINGULAR[tipo]}`));

  const iNombre = el("input", { type: "text", placeholder: "Morgue del Penna" });
  const iId = el("input", { type: "text", placeholder: `${PREFIJOS[tipo]}…` });
  const iEstado = el("select", {},
    ["propuesto", "banco", "aprobado", "archivado", "descartado"]
      .map((e) => el("option", { value: e, ...(e === "propuesto" ? { selected: "" } : {}) },
        `${ESTADOS[e].icono} ${ESTADOS[e].txt}`)));
  const iRonda = el("input", { type: "text", placeholder: "R26" });
  const iNota = el("textarea", { class: "chico",
    placeholder: "Por qué existe, qué hay que decidir, de dónde salió…" });

  // El id se ve mientras escribís, y se puede pisar a mano.
  const vistaId = el("code", { class: "id-previo" }, PREFIJOS[tipo] + "…");
  const aviso = el("span", { class: "sub", style: "color:var(--serious)" });
  const refrescarId = () => {
    const propio = iId.value.trim();
    const calc = idNormalizado(tipo, propio || iNombre.value);
    vistaId.textContent = calc || PREFIJOS[tipo] + "…";
    vistaId.className = "id-previo" + (calc && idsDe(tipo).includes(calc) ? " chocado" : "");
    aviso.textContent = calc && D.entidades[calc] ? `⚠ ya existe ${calc}` : "";
  };
  iNombre.addEventListener("input", refrescarId);
  iId.addEventListener("input", refrescarId);

  const campos = el("div", { class: "campos" },
    campo("Nombre legible", iNombre),
    campo("Id (si lo dejás vacío sale del nombre)", iId),
    campo("Estado", iEstado),
    campo("Ronda", iRonda));
  card.append(campos,
    el("div", { class: "row", style: "margin:6px 0 10px" },
      el("span", { class: "sub" }, "se va a llamar"), vistaId, aviso));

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
    propios.append(campo("Locación real", extra.locacion_real),
      campo("Capítulo", extra.capitulo), campo("Entra en el demo", extra.en_demo));
  } else if (tipo === "personajes") {
    extra.escenarios = selIds("escenarios", "esc_morgue_penna, esc_bar_27");
    extra.alias = el("input", { type: "text", placeholder: "otro id con el que se lo nombra" });
    propios.append(campo("Escenarios donde aparece (ids, con coma)", extra.escenarios),
      campo("Alias", extra.alias));
  } else if (tipo === "items") {
    extra.inicial = el("input", { type: "checkbox" });
    extra.terminal = el("input", { type: "checkbox" });
    propios.append(campo("Lo tiene desde el arranque", extra.inicial),
      campo("Es terminal (no se consume)", extra.terminal));
  } else if (tipo === "puzzles") {
    extra.escenario = selIds("escenarios", "esc_morgue_penna");
    extra.dificultad = el("input", { type: "text", placeholder: "media", list: "dl-dificultad" });
    extra.cadena = el("input", { type: "number", min: "1", placeholder: "2" });
    propios.append(campo("Escenario donde pasa", extra.escenario),
      campo("Dificultad", extra.dificultad), campo("Cadena", extra.cadena));
  } else if (tipo === "mapas") {
    extra.escenarios = selIds("escenarios", "esc_bar_27, esc_la_sede");
    propios.append(campo("Escenarios que marca (ids, con coma)", extra.escenarios));
  }
  if (propios.childNodes.length) card.append(propios);

  // datalists con los ids que ya existen: así no se escriben de memoria
  card.append(el("datalist", { id: "dl-escenarios" },
      idsDe("escenarios").map((x) => el("option", { value: x }))),
    el("datalist", { id: "dl-dificultad" },
      DIFICULTADES.map((x) => el("option", { value: x }))));

  card.append(el("div", { class: "sub", style: "margin:10px 0 4px" }, "Nota"), iNota);

  const estadoTxt = el("span", { class: "saved" });
  card.append(el("div", { class: "row", style: "margin-top:10px" },
    el("button", { class: "primary", onclick: async () => {
      const datos = { nombre: iNombre.value, estado: iEstado.value,
                      ronda: iRonda.value, nota: iNota.value };
      for (const [k, input] of Object.entries(extra))
        datos[k] = input.type === "checkbox" ? input.checked : input.value;
      estadoTxt.textContent = "creando…";
      const r = await api("POST", "/api/entidad",
        { tipo, id: iId.value.trim() || iNombre.value, datos });
      if (r.error) { estadoTxt.textContent = ""; return; }
      estadoTxt.textContent = `✓ ${r.id} creado en gdd/entidades.json`;
      await cargar();
      irA(`#/e/${r.id}`);
      if (alCrear) alCrear(r);
    } }, `crear ${SINGULAR[tipo]}`),
    el("button", { onclick: () => card.remove() }, "cancelar"), estadoTxt));
  card.append(el("div", { class: "sub", style: "margin-top:8px" },
    "Nace como propuesto: al canon lo pasás vos. La ficha .md se crea después, " +
    "escribiéndola en el detalle."));
  return card;
}

function grilla(tipo) {
  const m = $("#main");
  m.textContent = "";
  let ents = Object.values(D.entidades).filter((e) => e.tipo === tipo);

  const f = el("div", { class: "filtros" });
  const mk = (lbl, val) => el("button", {
    "aria-current": String(filtroEstado === val),
    onclick: () => irA(`#/tipo/${tipo}` + (val ? `/${val}` : "")),
  }, lbl);
  f.append(mk(`Todos (${ents.length})`, null));
  for (const s of ["aprobado", "propuesto", "banco", "archivado", "descartado"]) {
    const n = ents.filter((e) => e.estado === s).length;
    if (n) f.append(mk(`${ESTADOS[s].icono} ${ESTADOS[s].txt} (${n})`, s));
  }
  const zonaAlta = el("div");
  f.append(el("span", { style: "margin-left:auto" },
    el("button", { class: "primary", onclick: () => {
      if (zonaAlta.childNodes.length) return;   // ya está abierto
      zonaAlta.append(formNuevaEntidad(tipo));
      zonaAlta.scrollIntoView({ behavior: "smooth", block: "nearest" });
    } }, `+ nuevo ${SINGULAR[tipo]}`)));
  m.append(f, zonaAlta);

  if (filtroEstado) ents = ents.filter((e) => e.estado === filtroEstado);
  ents.sort((a, b) => a.id.localeCompare(b.id));

  const g = el("div", { class: "grid" });
  for (const e of ents) {
    const meta = el("div", { class: "meta" }, badge(e.estado));
    if (e.n_imagenes) meta.append(el("span", {}, `🖼 ${e.n_imagenes}`));
    if (e.n_animaciones) meta.append(el("span", { title: "animaciones y hojas de sprites" },
      `🎞 ${e.n_animaciones}`));
    if (e.n_comentarios) meta.append(el("span", {}, `💬 ${e.n_comentarios}`));
    if (e.n_pendientes) meta.append(el("span", { style: "color:var(--serious)" }, `◐ ${e.n_pendientes} pendiente(s)`));
    if (e.ronda) meta.append(el("span", {}, e.ronda));
    g.append(el("button", { class: "item", onclick: () => irA(`#/e/${e.id}`) },
      el("div", { class: "thumb" }, img(e.imagen, e.nombre)),
      el("div", { class: "body" },
        el("div", { class: "t" }, e.nombre || e.id),
        el("div", { class: "id" }, e.id),
        meta)));
  }
  m.append(ents.length ? g : el("div", { class: "card" }, "Nada con ese filtro."));
}

// ───────────────────────────────────────────── pendientes
function pendientes() {
  const m = $("#main");
  m.textContent = "";
  const ents = Object.values(D.entidades).filter((e) => e.n_pendientes).sort((a, b) => b.n_pendientes - a.n_pendientes);
  m.append(el("div", { class: "card" },
    el("h2", {}, "Qué falta definir"),
    el("div", { class: "sub" },
      "Sale de los 🔴 y de las secciones «Abierto» de cada ficha. Entrá a la entidad para editarla.")));
  for (const e of ents) {
    const c = el("div", { class: "card" });
    c.append(el("div", { class: "row" },
      el("strong", {}, e.nombre || e.id),
      el("code", {}, e.id), badge(e.estado),
      el("button", { onclick: () => irA(`#/e/${e.id}`) }, "abrir")));
    c.append(el("div", { class: "sub", style: "margin:6px 0 2px" }, `${e.n_pendientes} punto(s)`));
    m.append(c);
  }
  if (!ents.length) m.append(el("div", { class: "card" }, "No hay pendientes marcados en las fichas."));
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
    if (!confirm(`¿Mandar ${archivo.nombre} a la papelera?\n\n` +
                 `${archivo.path}\n\nSe puede deshacer.`)) return;
    const r = await api("DELETE", `/api/archivo?path=${encodeURIComponent(archivo.path)}`);
    if (r.error) return;
    boton.remove();
    estado.textContent = `✓ ${queEs} en la papelera` +
      (r.archivos > 1 ? ` (${r.archivos} archivos)` : "") +
      (r.era_imagen_de ? ` · era la imagen de ${r.era_imagen_de}` : "");
    fila.append(el("button", { class: "primary", onclick: async () => {
      const v = await api("POST", "/api/restaurar", { id: r.papelera });
      if (v.error) return;
      abrir(d.id);
    } }, "deshacer"));
    setTimeout(() => abrir(d.id), 2600);
  } }, "borrar");
  fila.append(boton, estado);
  return fila;
}

// Panel de una imagen: prompt (del archivo o tuyo) + comentarios.
function panelImagen(d, i) {
  const cont = el("div", { class: "card" });
  const titulo = el("h2", { style: "word-break:break-all" }, `Imagen · ${i.nombre}`);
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
      el("button", { class: "primary", onclick: guardar }, "guardar"),
      el("button", { onclick: () => abrir(d.id) }, "cancelar"));
    inp.focus(); inp.select();
  } }, "renombrar");
  const fila = el("div", { class: "row", style: "margin-bottom:6px" }, titulo,
                  el("span", { style: "margin-left:auto" }, btnRen));
  cont.append(fila);
  cont.append(el("div", { class: "sub", style: "margin-bottom:8px" },
    `${i.grupo}/` + (i.origen ? ` · ${i.origen}` : "") + (i.fecha ? ` · ${i.fecha}` : "")));
  const gen = datosGeneracion(i);
  if (gen) cont.append(el("div", { class: "sub", style: "margin-bottom:8px" }, "Generada con: ", gen));
  const mj = i.mj_url || urlMJ(i.path);
  if (mj) cont.append(el("div", { style: "margin-bottom:8px" }, linkMJ(mj)));

  // ── prompt
  const etiqueta = i.origen_prompt
    ? `Prompt (leído de ${i.origen_prompt})`
    : "Prompt — esta imagen no trae ninguno, escribilo vos";
  cont.append(el("div", { class: "sub", style: "margin-bottom:4px" }, etiqueta));
  const tp = el("textarea", { class: "chico", placeholder: "Prompt que generó esta imagen…" });
  tp.value = i.prompt || "";
  const okp = el("span", { class: "saved" });
  cont.append(tp, el("div", { class: "row", style: "margin:6px 0 12px" },
    el("button", { class: "primary", onclick: async () => {
      const r = await api("PUT", "/api/imagen_prompt", { path: i.path, prompt: tp.value });
      if (r.error) return;
      okp.textContent = "✓ guardado y embebido en el archivo";
      i.prompt = r.meta.prompt; i.origen_prompt = r.meta.origen_prompt;
    } }, "guardar prompt"),
    i.prompt ? el("button", { onclick: () => navigator.clipboard.writeText(i.prompt) }, "copiar") : null,
    okp, el("span", { style: "margin-left:auto" }, botonBorrar(d, i, "imagen"))));

  cont.append(bloqueComentarios("/api/imagen_comentario", i.path, i.comentarios || [],
    "Comentarios de esta imagen", "Qué te parece esta imagen…", "comentar imagen"));
  return cont;
}

// Link a la imagen en midjourney.com, derivado del job id que Midjourney pone al final
// del nombre del archivo: `…_<job id>_<índice>.png`.
const RE_MJ = /_([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})_(\d+)\.[a-z0-9]+$/i;
const urlMJ = (path) => {
  const m = (path || "").match(RE_MJ);
  return m ? `https://www.midjourney.com/jobs/${m[1]}?index=${m[2]}` : "";
};
const linkMJ = (url, txt = "abrir en Midjourney ↗") =>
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
  if (x.job) partes.push(el("span", { title: "id del job en la herramienta" }, `job ${x.job}`));
  if (!partes.length) return null;
  const s = el("span", {});
  partes.forEach((p, k) => { if (k) s.append(" · "); s.append(p); });
  return s;
}

const ESTADO_PROMPT = {
  pendiente: "◐ pendiente",
  generado: "✓ generado",
  descartado: "✕ descartado",
};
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

  const t = el("div", { class: "hp-texto", title: "clic para ver el prompt completo" }, texto);
  t.addEventListener("click", () => t.classList.toggle("abierto"));
  box.append(t);
  const params = [...flags];
  if (p.parametros && !flags.length) params.push(p.parametros);
  if (params.length) box.append(el("div", { class: "hp-params" }, params.map((f) => el("code", {}, f))));

  const meta = [];
  if (p.costo) meta.push(el("span", {}, `💳 ${p.costo}`));
  if (p.job) meta.push(el("span", { title: "id del job en la herramienta" }, `job ${p.job.slice(0, 8)}…`));
  if (meta.length) box.append(el("div", { class: "hp-meta" }, meta));
  if (p.nota) box.append(el("div", { class: "hp-nota" }, "📌 ", p.nota));

  if (p.imagenes && p.imagenes.length) {
    const tira = el("div", { class: "strip" });
    p.imagenes.forEach((r) => tira.append(el("button", {}, img(r, r))));
    box.append(tira);
    const links = p.imagenes.map((r) => urlMJ(r)).filter(Boolean);
    if (links.length) box.append(el("div", { class: "hp-meta" },
      links.map((u, k) => linkMJ(u, links.length > 1 ? `Midjourney #${k + 1} ↗` : "abrir en Midjourney ↗"))));
  }
  box.append(el("div", { class: "hp-pie" },
    el("button", { onclick: () => navigator.clipboard.writeText(p.prompt) }, "copiar prompt"),
    el("span", { class: "hp-id" }, p.id)));
  return box;
}

// Historial de prompts de la entidad, agrupado por versión. Los pendientes son
// prompts que el agente escribió para generar a mano (Midjourney web): se completan
// al subir la imagen eligiéndolos en "¿De qué prompt salen?".
function tarjetaPrompts(d) {
  const c = el("div", { class: "card" }, el("h2", {}, "Historial de prompts"));
  if (!d.prompts || !d.prompts.length) {
    c.append(el("div", { class: "sub" },
      "Todavía no hay prompts registrados. Se cargan con scripts/prompts_registro.py."));
    return c;
  }
  const pend = d.prompts.filter((p) => p.estado === "pendiente").length;
  c.append(el("div", { class: "sub" },
    `${d.prompts.length} prompts` + (pend ? ` · ${pend} pendientes de generar` : "")));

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
        nPend ? el("span", { class: "pill e-pendiente" }, `◐ ${nPend} pendientes`)
              : el("span", { class: "pill e-generado" }, "✓ generado"),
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
      box.append(el("div", { class: "h" }, c.fecha, c.editado ? `· editado ${c.editado}` : "",
        el("span", { class: "sp" },
          el("button", { onclick: () => {
            const ta = el("textarea", { class: "chico" }); ta.value = c.texto;
            p.replaceWith(ta);
            box.querySelector(".sp").replaceWith(el("span", { class: "sp" },
              el("button", { class: "primary", onclick: async () => {
                const r = await api("PUT", base, { path, i: k, texto: ta.value });
                if (!r.error) pintar(r.comentarios);
              } }, "guardar")));
          } }, "editar"),
          el("button", { class: "danger", onclick: async () => {
            if (!confirm("¿Borrar?")) return;
            const r = await api("DELETE", `${base}?path=${encodeURIComponent(path)}&i=${k}`);
            if (!r.error) pintar(r.comentarios);
          } }, "borrar"))));
      box.append(p);
      lst.append(box);
    });
    if (!arr.length) lst.append(el("div", { class: "sub" }, "Sin comentarios."));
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
const CLASES_TXT = { hoja: "hoja de sprites", preview: "preview animado",
                     video: "video", atlas: "atlas de datos", otro: "archivo" };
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
                     ...(vivo ? { title: "clic para ver a pantalla completa",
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
      t += ` · cada frame ${w}×${h} px`;
      if (!Number.isInteger(w) || !Number.isInteger(h))
        t += "  ⚠ no divide exacto: revisá columnas y filas";
      const n = parseInt(a.frames, 10);
      if (n > 0 && n > c * f) t += `  ⚠ declaraste ${n} frames y la grilla tiene ${c * f}`;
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
  cont.append(el("div", { class: "sub", style: "margin-bottom:6px" }, "Cortar en sprites sueltos"));

  const iModo = el("select", {},
    el("option", { value: "auto" }, "auto — detecta los sprites solo"),
    el("option", { value: "grilla" }, "grilla — celdas de columnas × filas"));
  const iCols = el("input", { type: "number", min: "1", value: a.columnas || "" });
  const iFilas = el("input", { type: "number", min: "1", value: a.filas || "" });
  const iMargen = el("input", { type: "number", min: "0", value: "2" });
  const camposGrilla = el("div", { class: "campos" },
    campo("Columnas", iCols), campo("Filas", iFilas));
  // Si la ficha ya declara la grilla, arranca en ese modo: es el dato que cargaste.
  if (a.columnas && a.filas) { iModo.value = "grilla"; }
  const verGrilla = () => { camposGrilla.hidden = iModo.value !== "grilla"; };
  iModo.addEventListener("change", verGrilla);

  cont.append(el("div", { class: "campos" }, campo("Modo", iModo), campo("Margen (px)", iMargen)),
    camposGrilla);
  verGrilla();

  const estado = el("span", { class: "saved" });
  const salida = el("div");
  const pintarRecortes = (rec, aviso) => {
    salida.textContent = "";
    if (!rec) return;
    const tam = rec.tam_frame ? `${rec.tam_frame[0]}×${rec.tam_frame[1]} px` : "tamaño variable";
    salida.append(el("div", { class: "sub", style: "margin:8px 0 4px" },
      `${rec.n_frames} frames de ${tam} · ${rec.carpeta}/`));
    if (aviso) salida.append(el("div", { class: "msg warn" }, aviso));
    const tira = el("div", { class: "strip" });
    rec.archivos.forEach((f, i) => tira.append(
      el("div", { class: "frame" }, img(f, `frame ${i}`), el("span", { class: "n" }, i))));
    salida.append(tira);
  };
  pintarRecortes(a.recortes, "");

  cont.append(el("div", { class: "row", style: "margin-top:8px" },
    el("button", { class: "primary", onclick: async () => {
      estado.textContent = "cortando…";
      const r = await api("POST", "/api/cortar", { path: a.path, opciones: {
        modo: iModo.value, columnas: iCols.value, filas: iFilas.value,
        margen: iMargen.value } });
      if (r.error) { estado.textContent = ""; return; }
      estado.textContent = `✓ ${r.n_frames} frames`;
      a.recortes = r.recortes;
      if (r.frames && r.frames.length) a.frames = r.n_frames;
      pintarRecortes(r.recortes, r.aviso);
    } }, "cortar en sprites"), estado,
    el("span", { class: "sub" }, "vuelve a cortar cuantas veces quieras: pisa el corte anterior")),
    salida);
  return cont;
}

// Panel de un archivo de animación: cómo se reproduce + comentarios.
function panelAnimacion(d, a) {
  const cont = el("div", { class: "card" });
  cont.append(el("h2", {}, `${CLASES_TXT[a.clase] || "archivo"} · ${a.nombre}`));
  const medida = el("div", { class: "sub" });
  cont.append(el("div", { class: "sub", style: "margin-bottom:8px" },
    a.path + (a.origen ? ` · ${a.origen}` : "") + (a.fecha ? ` · ${a.fecha}` : "")));
  cont.append(el("div", { class: "anim-grande" }, previewAnim(a, "anim-vista")));
  cont.append(medida);
  medirHoja(a, medida);

  const iAnim = el("input", { type: "text", value: a.animacion || "",
    placeholder: a.grupo, list: "dl-anims" });
  const iEstado = el("input", { type: "text", value: a.estado || "",
    placeholder: "oficinista, rockero…", list: "dl-estados" });
  const iDir = el("input", { type: "text", value: a.direccion || "",
    placeholder: "S, SO, O…", list: "dl-dirs" });
  const num = (v) => el("input", { type: "number", min: "0", value: v === "" ? "" : v });
  const iFrames = num(a.frames), iCols = num(a.columnas), iFilas = num(a.filas), iFps = num(a.fps);
  const iLoop = el("input", { type: "checkbox", ...(a.loop ? { checked: "" } : {}) });
  const iNotas = el("textarea", { class: "chico",
    placeholder: "Qué hace esta animación, qué falta, con qué se generó…" });
  iNotas.value = a.notas || "";
  if (a.frames_origen) iFrames.title = a.frames_origen;

  cont.append(el("div", { class: "campos" },
    campo("Animación", iAnim), campo("Estado del personaje", iEstado),
    campo("Dirección", iDir), campo("Frames", iFrames),
    campo("Columnas", iCols), campo("Filas", iFilas),
    campo("FPS", iFps), campo("Loop", iLoop)));
  cont.append(el("div", { class: "sub", style: "margin:8px 0 4px" }, "Notas"), iNotas);

  const ok = el("span", { class: "saved" });
  cont.append(el("div", { class: "row", style: "margin:8px 0 14px" },
    el("button", { class: "primary", onclick: async () => {
      const datos = { animacion: iAnim.value, estado: iEstado.value, direccion: iDir.value,
        frames: iFrames.value, columnas: iCols.value, filas: iFilas.value,
        fps: iFps.value, loop: iLoop.checked, notas: iNotas.value };
      const r = await api("PUT", "/api/animacion_datos", { path: a.path, datos });
      if (r.error) return;
      ok.textContent = "✓ guardado en gdd/animaciones.json";
      Object.assign(a, r.meta);
      medirHoja(a, medida);
      // El nombre de la animación es la clave de agrupación: si cambió, la
      // tarjeta tiene que reagrupar, y eso se ve recién al recargar.
      if ((r.meta.animacion || "") !== (a.grupo || "")) setTimeout(() => abrir(d.id), 600);
    } }, "guardar datos"), ok,
    el("span", { class: "sub" }, "el nombre del archivo no cambia, sólo la ficha"),
    el("span", { style: "margin-left:auto" },
      botonBorrar(d, a, CLASES_TXT[a.clase] || "archivo"))));

  if (a.clase === "hoja") cont.append(bloqueCorte(d, a));

  cont.append(bloqueComentarios("/api/animacion_comentario", a.path, a.comentarios || [],
    "Comentarios de esta animación", "Qué te parece esta animación…", "comentar animación"));
  return cont;
}

function tarjetaAnimaciones(d) {
  const card = el("div", { class: "card" }, el("h2", {}, "Animaciones y sprite sheets"));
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
        cortada ? `✂ ${cortada.recortes.n_frames} recortados` : ""].filter(Boolean).join(" · ");
      const bloque = el("div", { class: "anim-grupo" },
        el("div", { class: "anim-cab" }, el("strong", {}, g),
          meta ? el("span", { class: "sub" }, meta) : null,
          el("span", { class: "sub" }, `${delGrupo.length} archivo${delGrupo.length > 1 ? "s" : ""}`)));
      const tira = el("div", { class: "anim-tira" });
      delGrupo.forEach((a) => {
        const b = el("button", {
          "aria-current": String(a.path === (sel && sel.path)),
          title: `${a.nombre} · ${CLASES_TXT[a.clase] || ""} · clic para ver la ficha`,
          onclick: () => { sel = a; pintarLista(); repintarDetalle(); },
        }, previewAnim(a, "mini", false), el("span", { class: "et" }, CLASES_TXT[a.clase] || "archivo"));
        botones.set(a.path, b);
        tira.append(b);
      });
      bloque.append(tira);
      lista.append(bloque);
    });
    card.append(lista);
    card.append(el("div", { class: "sub", style: "margin-top:6px" },
      `${anims.length} archivo${anims.length > 1 ? "s" : ""} en ` +
      `${grupos.length} ${grupos.length > 1 ? "animaciones" : "animación"} · ` +
      `viven en ${d.dir_animaciones}/`));
  } else {
    card.append(el("div", { class: "sub" },
      `Todavía no hay ninguna. Se suben acá o se dejan a mano en ${d.dir_animaciones}/ — ` +
      "hoja de sprites (png, webp), preview (gif, apng), video (mp4, webm) o atlas (json de Aseprite)."));
  }

  // ── subida
  const file = el("input", { type: "file", multiple: "", style: "display:none",
    accept: ".png,.webp,.gif,.apng,.mp4,.webm,.json,image/*,video/*,application/json" });
  const sAnim = el("input", { type: "text", placeholder: "walk_e, idle, hablar…", list: "dl-anims" });
  const sEstado = el("input", { type: "text", placeholder: "oficinista, rockero…", list: "dl-estados" });
  const sDir = el("input", { type: "text", placeholder: "S, SO, O…", list: "dl-dirs" });
  const sNum = () => el("input", { type: "number", min: "0" });
  const sFrames = sNum(), sCols = sNum(), sFilas = sNum(), sFps = sNum();
  const sLoop = el("input", { type: "checkbox", checked: "" });
  const estado = el("span", { class: "saved" });
  const infoTanda = el("div", { class: "msg", style: "display:none;margin-top:8px" });
  card.append(el("div", { style: "margin-top:12px;border-top:1px solid var(--line);padding-top:10px" },
    el("div", { class: "sub", style: "margin-bottom:6px" },
      "Subir animaciones, hojas de sprites, videos o atlas"),
    zonaSoltar(file, "Arrastrá los archivos acá, o hacé clic para elegirlos"),
    file,
    el("div", { class: "campos", style: "margin-top:8px" },
      campo("Animación", sAnim), campo("Estado del personaje", sEstado),
      campo("Dirección", sDir), campo("Frames", sFrames),
      campo("Columnas", sCols), campo("Filas", sFilas),
      campo("FPS", sFps), campo("Loop", sLoop)),
    el("div", { class: "row", style: "margin-top:8px" },
      el("button", { class: "primary", onclick: async () => {
        const archivos = Array.from(file.files || []);
        if (!archivos.length) return mostrarError("elegí al menos un archivo");
        const datos = { animacion: sAnim.value, estado: sEstado.value, direccion: sDir.value,
          frames: sFrames.value, columnas: sCols.value, filas: sFilas.value,
          fps: sFps.value, loop: sLoop.checked };
        const { ok, fallados } = await subirTanda(archivos, "/api/subir_animacion",
          (f, data) => ({ id: d.id, nombre: f.name, data, datos }),
          (txt) => { estado.textContent = txt; });
        estado.textContent = "";
        const grupos = new Set(ok.map((r) => r.grupo));
        resumenTanda(infoTanda, ok, fallados, grupos.size
          ? el("span", {}, `En ${grupos.size === 1 ? "la animación" : `${grupos.size} animaciones`}: `,
              el("code", {}, [...grupos].join(", ")))
          : null);
        if (ok.length) setTimeout(() => abrir(d.id), 2200);
      } }, "subir"), estado,
      el("span", { class: "sub" },
        "los datos de arriba se aplican a toda la tanda; con el mismo nombre de animación, " +
        "la hoja, el preview y el atlas quedan juntos")),
    infoTanda));

  repintarDetalle();
  return el("div", {}, card, detalle);
}

async function abrirInterno(id) {
  const d = await api("GET", `/api/entidad?id=${encodeURIComponent(id)}`);
  if (d.error) return mostrarError(`no pude abrir ${id}: ${d.error}`);
  const m = $("#main");
  m.textContent = "";

  m.append(el("div", { class: "row", style: "margin-bottom:12px" },
    el("button", { onclick: () => volver(d.tipo), title: "vuelve a donde estabas" }, "← volver"),
    el("button", { onclick: () => irA(`#/tipo/${d.tipo}`) }, TITULOS[d.tipo]),
    el("strong", { style: "font-size:17px" }, d.entidad.nombre || d.id),
    el("code", {}, d.id), badge(d.entidad.estado),
    d.entidad.ronda ? el("span", { class: "sub" }, d.entidad.ronda) : null));

  const izq = el("div"), der = el("div");

  // ── imágenes: elegida, tira de candidatas, subida
  const cImg = el("div", { class: "card" }, el("h2", {}, "Imagen tentativa"));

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
          title: `${i.nombre}${esLaDeLaEntidad ? " · ES la imagen de la entidad" : ""}` +
                 `${i.prompt ? " · tiene prompt" : " · sin prompt"} · clic para previsualizarla`,
          onclick: () => { sel = i; pintarStrip(); pintarPreview(); repintarDetalle(); },
        }, img(i.path, i.nombre, "", false));
        if (esLaDeLaEntidad) b.append(el("span", { class: "marca" }, "EN USO"));
        strip.append(b);
      });
    };
    pintarStrip();
    cImg.append(strip);

    // El botón tiene que decir qué pasó. Si la seleccionada ya es la de la entidad,
    // guardarla no cambia nada en pantalla — y sin este aviso parece que no funciona.
    const avisoSel = el("span", { class: "saved" });
    const btnUsar = el("button", { class: "primary", onclick: async () => {
      if (!sel) return mostrarError("elegí una imagen de la tira primero");
      if (sel.path === d.imagen) {
        avisoSel.textContent = "✓ ya era la imagen de esta entidad, no cambió nada";
        return;
      }
      const r = await api("PUT", "/api/imagen", { id: d.id, path: sel.path });
      if (r.error) return;
      avisoSel.textContent = "✓ guardado en entidades.json";
      setTimeout(() => abrir(d.id), 500);
    } }, "usar esta como imagen de la entidad");
    cImg.append(el("div", { class: "row", style: "margin-top:8px" }, btnUsar,
      el("span", { class: "sub" }, `${d.imagenes.length} en el histórico · la marcada EN USO es la de la entidad`),
      avisoSel));
  }

  // subida
  const file = el("input", { type: "file", accept: "image/*", multiple: "",
                             style: "display:none" });
  const tprompt = el("textarea", { class: "chico",
    placeholder: "Prompt que las generó (opcional). Si una imagen ya lo trae en los metadatos, se lee de ahí." });
  // Si el prompt ya está en el historial (lo escribió el agente), se elige de acá:
  // la imagen hereda texto, herramienta y modelo, y el prompt pasa a generado.
  const selPrompt = el("select", {},
    el("option", { value: "" }, "— no sale de un prompt del historial —"),
    ...(d.prompts || []).filter((p) => p.estado !== "descartado").map((p) =>
      el("option", { value: p.id },
        `${p.estado === "pendiente" ? "◐ " : ""}${p.etiqueta || p.id} · ${p.fecha}` +
        (p.herramienta ? ` · ${p.herramienta}` : ""))));
  selPrompt.addEventListener("change", () => {
    tprompt.disabled = !!selPrompt.value;
    tprompt.placeholder = selPrompt.value
      ? "Se usa el prompt del historial elegido arriba."
      : "Prompt que las generó (opcional). Si una imagen ya lo trae en los metadatos, se lee de ahí.";
  });
  const estado = el("span", { class: "saved" });
  const infoSubida = el("div", { class: "msg", style: "display:none;margin-top:8px" });
  const cSubir = el("div", { class: "card" }, el("h2", {}, "Subir imágenes"),
    el("div", {},
    zonaSoltar(file, "Arrastrá las imágenes acá, o hacé clic para elegirlas"),
    file,
    (d.prompts && d.prompts.length)
      ? el("div", { class: "row", style: "margin:6px 0" },
          el("span", { class: "sub" }, "¿De qué prompt salen?"), selPrompt)
      : null,
    tprompt,
    el("div", { class: "sub", style: "margin:4px 0 0" },
      "El prompt se aplica a TODAS las de esta tanda. Si son de prompts distintos, " +
      "subilas por separado o cargalo después en el panel de cada una."),
    el("div", { class: "row", style: "margin-top:6px" },
      el("button", { class: "primary", onclick: async () => {
        const archivos = Array.from(file.files || []);
        if (!archivos.length) return mostrarError("elegí al menos un archivo");
        const { ok, fallados } = await subirTanda(archivos, "/api/subir",
          (f, data) => ({ id: d.id, nombre: f.name, data,
                          prompt: selPrompt.value ? "" : tprompt.value,
                          prompt_id: selPrompt.value }),
          (txt) => { estado.textContent = txt; });
        estado.textContent = "";
        // De dónde salió el prompt de cada una: es lo que evita que a los tres
        // meses nadie sepa con qué se generó una imagen.
        const conMeta = ok.filter((r) => r.meta.origen_prompt === "los metadatos de la imagen").length;
        const sinPrompt = ok.filter((r) => !r.meta.prompt).length;
        const detalle = el("span", {},
          conMeta ? `${conMeta} traían el prompt en sus metadatos. ` : "",
          sinPrompt ? `◐ ${sinPrompt} sin prompt: cargalo en el panel de cada una. ` : "");
        resumenTanda(infoSubida, ok, fallados, detalle);
        if (ok.length) setTimeout(() => abrir(d.id), 2200);
      } }, "subir"), estado),
    infoSubida));

  if (!d.imagenes.length) {
    cImg.append(el("div", { class: "sub", style: "margin-top:8px" },
      "Todavía no hay ninguna. También podés dejar archivos a mano en " +
      (d.tipo === "escenarios"
        ? `output/escenarios/${d.id}/ o docs/referencias/locaciones/${d.id}/`
        : `output/${d.tipo}/${d.id}/`) + "."));
  }
  izq.append(cImg);
  repintarDetalle();
  izq.append(detalleImg);
  izq.append(tarjetaPrompts(d));

  // ── animaciones y hojas de sprites (personajes e items)
  if (d.soporta_animaciones) izq.append(tarjetaAnimaciones(d));

  // ── prompt de la ficha (el del .md, distinto del de cada imagen)
  if (d.prompt) {
    izq.append(el("div", { class: "card" }, el("h2", {}, "Prompt base de la ficha"),
      el("pre", { class: "md" }, d.prompt),
      el("button", { onclick: () => navigator.clipboard.writeText(d.prompt) }, "copiar")));
  }

  // ---- relaciones
  const rel = el("div", { class: "card" }, el("h2", {}, "Relaciones"));
  let algo = false;
  for (const [k, lst] of Object.entries(d.relaciones)) {
    if (!lst.length) continue;
    algo = true;
    const ch = el("div", { class: "chips" });
    for (const r of lst) ch.append(el("button", { class: "chip", onclick: () => irA(`#/e/${r}`) }, r));
    rel.append(el("div", { style: "margin-bottom:8px" },
      el("div", { class: "sub", style: "margin-bottom:4px" }, k), ch));
  }
  rel.append(algo ? "" : el("div", { class: "sub" }, "Sin relaciones registradas."));
  izq.append(rel);

  // ---- pendientes
  if (d.pendientes.length) {
    const c = el("div", { class: "card" }, el("h2", {}, `Pendiente en esta ficha (${d.pendientes.length})`));
    const ul = el("ul", { class: "plain" });
    for (const p of d.pendientes) ul.append(el("li", { html: mdInline(p) }));
    c.append(ul);
    izq.append(c);
  }

  // ---- comentarios
  const cCom = el("div", { class: "card" }, el("h2", {}, `Tus comentarios (${d.comentarios.length})`));
  const lista = el("div");
  const pintarCom = (arr) => {
    lista.textContent = "";
    arr.forEach((c, i) => {
      const box = el("div", { class: "com" });
      const p = el("p", {}, c.texto);
      box.append(el("div", { class: "h" }, c.fecha, c.editado ? `· editado ${c.editado}` : "",
        el("span", { class: "sp" },
          el("button", { onclick: () => {
            const ta = el("textarea", { class: "chico" }); ta.value = c.texto;
            p.replaceWith(ta);
            box.querySelector(".sp").replaceWith(el("span", { class: "sp" },
              el("button", { class: "primary", onclick: async () => {
                const r = await api("PUT", "/api/comentario", { id: d.id, i, texto: ta.value });
                pintarCom(r.comentarios);
              } }, "guardar")));
          } }, "editar"),
          el("button", { class: "danger", onclick: async () => {
            if (!confirm("¿Borrar este comentario?")) return;
            const r = await api("DELETE", `/api/comentario?id=${encodeURIComponent(d.id)}&i=${i}`);
            pintarCom(r.comentarios);
          } }, "borrar"))));
      box.append(p);
      lista.append(box);
    });
    if (!arr.length) lista.append(el("div", { class: "sub" }, "Todavía no comentaste nada acá."));
  };
  pintarCom(d.comentarios);
  const ta = el("textarea", { class: "chico", placeholder: "Escribí un comentario… se guarda en gdd/comentarios.json y el agente lo lee." });
  cCom.append(lista, ta, el("div", { class: "row", style: "margin-top:8px" },
    el("button", { class: "primary", onclick: async () => {
      if (!ta.value.trim()) return;
      const r = await api("POST", "/api/comentario", { id: d.id, texto: ta.value });
      ta.value = ""; pintarCom(r.comentarios);
    } }, "agregar comentario")));
  der.append(cCom);

  // ── ficha: renderizada / texto / editar
  const cF = el("div", { class: "card" },
    el("h2", {}, "Ficha" + (d.ficha_path ? ` · ${d.ficha_path}` : " (sin archivo)")));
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
    barra.append(tab("render", "Renderizado"), tab("texto", "Texto"), tab("editar", "Editar"));

    if (modo === "render") {
      cuerpo.append(el("div", { class: "md-render", html: mdRender(d.ficha_md || "*(vacía)*") }));
    } else if (modo === "texto") {
      cuerpo.append(el("pre", { class: "md" }, d.ficha_md || "(vacía)"));
      barra.append(el("button", { onclick: () => navigator.clipboard.writeText(d.ficha_md) }, "copiar"));
    } else {
      const t = el("textarea");
      t.value = d.ficha_md;
      cuerpo.append(t);
      barra.append(
        el("button", { class: "primary", onclick: async () => {
          const r = await api("PUT", "/api/ficha", { id: d.id, markdown: t.value });
          if (r.error) return;
          d.ficha_md = t.value;
          aviso.textContent = `✓ guardado en ${r.path}`;
          modo = "render"; pintarFicha();
        } }, "guardar"),
        el("button", { onclick: () => { modo = "render"; pintarFicha(); } }, "cancelar"));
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

const irA = (hash) => {
  if (location.hash === hash) ruta();       // mismo destino: repintar sin duplicar historial
  else location.hash = hash;
};

function ruta() {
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
  const n = Object.keys(D.entidades).length;
  const v = D.validacion;
  $("#sub").textContent = `${n} entidades · ` +
    (v.ok ? (v.avisos.length ? `${v.avisos.length} aviso(s)` : "todo cierra") : `${v.errores.length} error(es)`);
  ruta();
}

for (const b of document.querySelectorAll("nav button[data-v]"))
  b.addEventListener("click", () => irA(b.dataset.v === "panel" ? "#/panel"
                                     : b.dataset.v === "pendientes" ? "#/pendientes"
                                     : `#/tipo/${b.dataset.v}`));
$("#tema").addEventListener("click", () => {
  const r = document.documentElement;
  r.dataset.theme = r.dataset.theme === "dark" ? "light" : "dark";
});
window.addEventListener("hashchange", ruta);
cargar();
