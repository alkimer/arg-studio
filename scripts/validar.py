#!/usr/bin/env python3
"""
validar.py — integridad referencial del GDD de ARG.

El registro `gdd/entidades.json` es la única fuente de verdad de ids, estados y
relaciones. Los .md son la fuente de verdad del *contenido*. Este script:

  1. Valida que todo cierre: ids inexistentes, huérfanos, ciclos, cadenas de
     inventario abiertas, estados incoherentes, convención de nombres.
  2. Genera `gdd/RELACIONES.md` y `gdd/ESTADO.md`. Esos dos archivos NO se
     editan a mano: se regeneran.
  3. Si el proyecto de Unity está en la máquina, genera `gdd/DIALOGOS.md` (mapa de
     diálogos: cuándo aparece cada opción y qué activa) y avisa de opciones que nadie
     prende, variables que nadie activa y saberes de `gdd/saberes.json` usados antes
     de tiempo. Ver `scripts/dialogos.py`.

  python3 scripts/validar.py            valida y regenera
  python3 scripts/validar.py --check     solo valida (para hooks)
  python3 scripts/validar.py --strict    los avisos también fallan

Códigos de salida: 0 ok · 1 errores · 2 avisos en modo --strict
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
REGISTRO = REPO / "gdd" / "entidades.json"

# tipo -> (clave en el json, prefijo de id)
TIPOS = {
    "escenario": ("escenarios", "esc_"),
    "personaje": ("personajes", "npc_"),
    "item": ("items", "item_"),
    "puzzle": ("puzzles", "pz_"),
    "mapa": ("mapas", "mapa_"),
    "cinematica": ("cinematicas", "cin_"),
}
ESTADOS = {"aprobado", "propuesto", "descartado", "archivado", "banco"}
# Un aprobado no puede depender de algo que no lo esté.
ESTADOS_SOLIDOS = {"aprobado"}

# Dónde buscar ids mencionados en prosa, para detectar los que nadie registró.
# Se excluyen los espacios donde nombrar un id NO registrado es legítimo:
#   - índices generados y el propio registro
#   - ideas superadas
#   - debates, opiniones y walkthroughs: describen PROPUESTAS, y una propuesta
#     estrena ids que todavía no existen. Es su trabajo.
DIRS_PROSA = ["gdd", "output"]
EXCLUIR_PROSA = re.compile(
    r"(gdd/(RELACIONES|ESTADO|DIALOGOS)\.md|gdd/entidades\.json|gdd/ideas/idea_v0[1-5]\.md"
    r"|gdd/referencias/|gdd/debates/|gdd/opiniones/|gdd/walkthroughs/|_plantilla\.md)"
)

errores: list[str] = []
avisos: list[str] = []


def err(msg: str) -> None:
    errores.append(msg)


def avi(msg: str) -> None:
    avisos.append(msg)


def sin_acentos(s: str) -> bool:
    return not any(unicodedata.combining(c) for c in unicodedata.normalize("NFD", s))


# ─────────────────────────────────────────────────────────── carga
def cargar() -> dict:
    if not REGISTRO.exists():
        print(f"No existe {REGISTRO.relative_to(REPO)}", file=sys.stderr)
        sys.exit(1)
    try:
        return json.loads(REGISTRO.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        print(f"{REGISTRO.name} no es JSON válido: {e}", file=sys.stderr)
        sys.exit(1)


def indice(reg: dict) -> dict[str, dict]:
    """id -> entidad, con 'tipo' inyectado. Detecta duplicados entre tipos."""
    idx: dict[str, dict] = {}
    for tipo, (clave, _pref) in TIPOS.items():
        for eid, ent in (reg.get(clave) or {}).items():
            if eid in idx:
                err(f"id duplicado en dos tipos: `{eid}` ({idx[eid]['tipo']} y {tipo})")
            ent = dict(ent)
            ent["tipo"] = tipo
            idx[eid] = ent
    # alias -> apunta a la entidad principal
    for eid, ent in list(idx.items()):
        for alias in ent.get("alias", []):
            if alias in idx:
                err(f"alias `{alias}` de `{eid}` choca con una entidad existente")
            else:
                idx[alias] = {**ent, "_alias_de": eid}
    return idx


# ─────────────────────────────────────────────────────────── validaciones
def val_convencion(reg: dict) -> None:
    for tipo, (clave, pref) in TIPOS.items():
        for eid, ent in (reg.get(clave) or {}).items():
            if not eid.startswith(pref):
                err(f"`{eid}` es un {tipo} y debería empezar con `{pref}`")
            if not re.fullmatch(r"[a-z0-9_]+", eid):
                err(f"`{eid}` debe ser snake_case, minúsculas, sin espacios ni guiones")
            if not sin_acentos(eid):
                err(f"`{eid}` tiene acentos; los ids no llevan")
            est = ent.get("estado")
            if est not in ESTADOS:
                err(f"`{eid}` tiene estado inválido: {est!r}. Válidos: {sorted(ESTADOS)}")
            if not ent.get("nombre"):
                avi(f"`{eid}` no tiene `nombre` legible")
            if est in ("descartado", "archivado") and not ent.get("nota"):
                avi(f"`{eid}` está {est} y no tiene `nota` con el motivo. "
                    f"Sin ella, nadie sabe por qué se cayó y se vuelve a proponer.")
            ficha = ent.get("ficha")
            if ficha and not (REPO / ficha).exists():
                err(f"`{eid}` apunta a una ficha que no existe: {ficha}")


def val_referencias(reg: dict, idx: dict) -> None:
    """Todo id referenciado tiene que existir, y con el tipo correcto."""
    campos = {
        "escenario": "escenario",
        "escenarios": "escenario",
        "items_requeridos": "item",
        "items_otorgados": "item",
        "npcs": "personaje",
        "desbloquea": "puzzle",
        "requiere": "puzzle",
        "puzzles": "puzzle",
    }
    for tipo, (clave, _p) in TIPOS.items():
        for eid, ent in (reg.get(clave) or {}).items():
            for campo, tipo_esp in campos.items():
                val = ent.get(campo)
                if val is None:
                    continue
                for ref in [val] if isinstance(val, str) else val:
                    if ref not in idx:
                        err(f"`{eid}`.{campo} apunta a `{ref}`, que no está en el registro")
                    elif idx[ref]["tipo"] != tipo_esp:
                        err(
                            f"`{eid}`.{campo} apunta a `{ref}`, que es "
                            f"{idx[ref]['tipo']} y debería ser {tipo_esp}"
                        )


def val_estados(reg: dict, idx: dict) -> None:
    """Una entidad aprobada no puede depender de una que no lo esté."""
    for eid, ent in (reg.get("puzzles") or {}).items():
        if ent.get("estado") not in ESTADOS_SOLIDOS:
            continue
        deps = []
        if ent.get("escenario"):
            deps.append(ent["escenario"])
        for c in ("items_requeridos", "items_otorgados", "npcs"):
            deps += ent.get(c) or []
        for d in deps:
            e = idx.get(d)
            if e and e.get("estado") not in ESTADOS_SOLIDOS:
                err(
                    f"`{eid}` está **aprobado** pero depende de `{d}`, que está "
                    f"*{e.get('estado')}*. Un aprobado no puede colgar de un propuesto."
                )


def val_ciclos(reg: dict) -> None:
    g = {k: list(v.get("desbloquea") or []) for k, v in (reg.get("puzzles") or {}).items()}
    estado: dict[str, int] = {}

    def dfs(n: str, camino: list[str]) -> None:
        estado[n] = 1
        for m in g.get(n, []):
            if estado.get(m) == 1:
                err("ciclo de puzzles: " + " → ".join(camino + [m]))
            elif estado.get(m, 0) == 0:
                dfs(m, camino + [m])
        estado[n] = 2

    for n in g:
        if estado.get(n, 0) == 0:
            dfs(n, [n])


def val_inventario(reg: dict, idx: dict) -> None:
    """Todo item pedido tiene que tener origen, y todo item entregado, uso."""
    puzzles = reg.get("puzzles") or {}
    otorgados: dict[str, list[str]] = defaultdict(list)
    requeridos: dict[str, list[str]] = defaultdict(list)
    for pid, p in puzzles.items():
        for it in p.get("items_otorgados") or []:
            otorgados[it].append(pid)
        for it in p.get("items_requeridos") or []:
            requeridos[it].append(pid)

    for it, pids in requeridos.items():
        ent = idx.get(it) or {}
        if it not in otorgados and not ent.get("inicial"):
            err(
                f"`{it}` lo piden {', '.join(pids)} y **nadie lo entrega**. "
                f"O algún puzzle lo tiene que otorgar, o marcalo `\"inicial\": true`."
            )
    for it, pids in otorgados.items():
        if it not in requeridos and not (idx.get(it) or {}).get("terminal"):
            avi(f"`{it}` lo entrega {', '.join(pids)} y no lo pide nadie. ¿Sobra?")


def val_huerfanos(reg: dict, idx: dict) -> None:
    """Huérfano = nadie lo referencia Y él no referencia a nadie. Un personaje que
    declara sus escenarios está cableado aunque ningún puzzle lo mencione."""
    CAMPOS = ("escenario", "escenarios", "items_requeridos", "items_otorgados",
              "npcs", "desbloquea", "requiere", "puzzles")
    usados: set[str] = set()
    for tipo, (clave, _p) in TIPOS.items():
        for _eid, ent in (reg.get(clave) or {}).items():
            for campo in CAMPOS:
                v = ent.get(campo)
                if v:
                    usados.update([v] if isinstance(v, str) else v)
    for eid, ent in idx.items():
        if ent.get("_alias_de") or ent.get("tipo") == "puzzle":
            continue
        if ent.get("estado") in ("descartado", "archivado", "banco"):
            continue
        tiene_salientes = any(ent.get(c) for c in CAMPOS)
        if eid not in usados and not tiene_salientes:
            avi(f"`{eid}` ({ent['tipo']}, {ent.get('estado')}) no está cableado a nada todavía")


def val_prosa(idx: dict) -> None:
    """Ids que aparecen en los .md y nadie registró. Es la fuga más común."""
    pat = re.compile(r"\b(?:esc|npc|item|pz|mapa)_[a-z0-9_]+")
    sueltos: dict[str, set[str]] = defaultdict(set)
    for d in DIRS_PROSA:
        for f in sorted((REPO / d).rglob("*.md")):
            rel = str(f.relative_to(REPO))
            if EXCLUIR_PROSA.search(rel):
                continue
            for m in pat.findall(f.read_text(encoding="utf-8", errors="ignore")):
                if m not in idx and m != "npc_x":
                    sueltos[m].add(rel)
    for eid, files in sorted(sueltos.items()):
        err(f"`{eid}` se usa en {', '.join(sorted(files))} y **no está en el registro**")


# Marcas que vuelven histórica una línea o un bloque: lo tachado, lo marcado con ⚫ y las notas de cambio.
HIST_LINEA = re.compile(r"~~|⚫|[Hh]ist[oó]ric|[Dd]escartad|[Aa]rchivad|\(antes|antes:|[Ss]uperad|[Oo]bsolet")
HIST_TITULO = re.compile(r"⚫|[Hh]ist[oó]ric|[Hh]istorial|[Vv]ersiones anteriores|[Ss]uperad|[Dd]escartad")


def _lineas_vivas(texto: str):
    """Devuelve las líneas que hablan en presente: saltea las tachadas, las marcadas como
    históricas y los bloques que cuelgan de un título histórico (hasta el próximo título
    de igual o mayor nivel)."""
    cabeza = "\n".join(texto.splitlines()[:15])
    if re.search(r"⚫[^\n]*(SUPERAD|HIST[OÓ]RIC)", cabeza, re.I):
        return  # el documento entero está marcado como superado: es historial
    nivel_hist = 0
    for linea in texto.splitlines():
        m = re.match(r"(#{1,6})\s", linea)
        if m:
            nivel = len(m.group(1))
            if nivel_hist and nivel <= nivel_hist:
                nivel_hist = 0
            if not nivel_hist and HIST_TITULO.search(linea):
                nivel_hist = nivel
            continue
        if nivel_hist or HIST_LINEA.search(linea):
            continue
        yield linea


def val_terminos_vetados() -> None:
    """Palabras que una decisión sacó del juego y una IA puede volver a meter.

    Pasó el 2026-11-30: dos sesiones dejaron en el mismo archivo la prueba de Wipi con
    y sin Charly García. Lista en gdd/terminos_vetados.json. En Unity es error (es el
    texto que se ve en el juego); en los docs, aviso.
    """
    reg_path = REPO / "gdd" / "terminos_vetados.json"
    if not reg_path.exists():
        return
    terminos = json.loads(reg_path.read_text(encoding="utf-8"))["terminos"]
    vivos = [REPO / ".claude" / "gemini_biblia.md"] + sorted((REPO / "gdd").rglob("*.md"))
    excl = re.compile(r"gdd/(RELACIONES|ESTADO|DIALOGOS)\.md|gdd/ideas/|gdd/debates/|gdd/opiniones/|gdd/referencias/|_plantilla\.md")
    for t in terminos:
        rx = re.compile(t["regex"], re.I)
        rep = re.compile(re.escape(t["reemplazo"]), re.I)
        hits = []
        for f in vivos:
            rel = str(f.relative_to(REPO))
            if not f.exists() or excl.search(rel):
                continue
            for linea in _lineas_vivas(f.read_text(encoding="utf-8", errors="ignore")):
                if rx.search(linea) and not rep.search(linea):
                    hits.append(rel)
                    break
        if hits:
            avi(f"Término vetado «{t['termino']}» ({t['decision']}; ahora: {t['reemplazo']}) en "
                f"{', '.join(hits)}. Si es historial, tachalo o marcalo con ⚫.")
    try:
        import dialogos  # misma carpeta; sabe dónde está el proyecto de Unity
        raiz = dialogos.ASSETS / "ARG2026"
    except Exception:
        return
    if not raiz.exists():
        return
    campos = re.compile(r"^\s*-?\s*(messageText|label|m_Name): (.*)$")
    for f in sorted(list(raiz.rglob("*.unity")) + list(raiz.rglob("*.asset"))):
        for linea in f.read_text(encoding="utf-8", errors="ignore").splitlines():
            m = campos.match(linea)
            if not m:
                continue
            for t in terminos:
                if re.search(t["regex"], m.group(2), re.I):
                    (avi if m.group(1) == "m_Name" else err)(f"Unity: término vetado «{t['termino']}» en {f.name} ({m.group(1)}: "
                        f"{m.group(2)[:70]}). Va «{t['reemplazo']}» ({t['decision']}).")


def val_prosa_vigencia(idx: dict) -> None:
    """Ids descartados/archivados que siguen citados en documentos vivos.

    Es la fuga inversa de val_prosa: no un id que falta, sino un id que ya no
    corre y un documento de diseño (no un debate, no un walkthrough viejo) que
    todavía lo trata como vigente. Así se destapó que `demo_puzzles.md` seguía
    describiendo puzzles de la morgue rechazados en R18.
    """
    pat = re.compile(r"\b(?:esc|npc|item|pz|mapa)_[a-z0-9_]+")
    for d in DIRS_PROSA:
        for f in sorted((REPO / d).rglob("*.md")):
            rel = str(f.relative_to(REPO))
            if EXCLUIR_PROSA.search(rel):
                continue
            vistos: set[str] = set()
            texto = "\n".join(_lineas_vivas(f.read_text(encoding="utf-8", errors="ignore")))
            for m in pat.findall(texto):
                if m in vistos or m == f.stem:  # la ficha propia de una entidad descartada es su historial
                    continue
                ent = idx.get(m)
                if ent and ent.get("estado") in ("descartado", "archivado") and not ent.get("_alias_de"):
                    vistos.add(m)
                    avi(f"`{m}` está *{ent['estado']}* en el registro pero se sigue citando en "
                        f"{rel}. ¿El documento no se actualizó tras la ronda que lo descartó?")


def val_json_produccion(reg: dict, idx: dict) -> None:
    """Cruza el registro de diseño con los JSON de producción de Adventure Creator.

    `gdd/entidades.json` es el registro de DISEÑO. `output/capitulo_XX/puzzles/*.json`
    son los artefactos de PRODUCCIÓN que consume `scripts/grafo_puzzles.py` y que
    llevan hotspots, logica_ac y pasos_solucion. Son dos capas distintas a propósito,
    pero si divergen nadie se entera: este cruce lo impide.

    Equivalencias de campo entre las dos capas:
        puzzle_id            → la clave del puzzle en el registro
        titulo               → nombre
        escenario_principal  → escenario
        npcs_requeridos      → npcs
    """
    out = REPO / "output"
    jsons = sorted(out.glob("capitulo_*/puzzles/*.json")) if out.exists() else []
    if not jsons:
        return  # todavía no hay capa de producción: nada que cruzar

    puzzles = reg.get("puzzles") or {}
    for f in jsons:
        rel = str(f.relative_to(REPO))
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            err(f"{rel} no es JSON válido: {e}")
            continue

        pid = d.get("puzzle_id")
        if not pid:
            err(f"{rel} no tiene `puzzle_id`")
            continue
        if pid not in puzzles:
            err(f"{rel} define `{pid}`, que **no está en gdd/entidades.json**. "
                f"Todo puzzle de producción tiene que existir primero en el registro de diseño.")
            continue

        p = puzzles[pid]
        esc_json = d.get("escenario_principal")
        if esc_json and p.get("escenario") and esc_json != p["escenario"]:
            err(f"`{pid}` divergió: el registro dice escenario `{p['escenario']}` y "
                f"{rel} dice `{esc_json}`")

        for campo_json, campo_reg in (("items_requeridos", "items_requeridos"),
                                      ("items_otorgados", "items_otorgados"),
                                      ("npcs_requeridos", "npcs")):
            a = set(d.get(campo_json) or [])
            b = set(p.get(campo_reg) or [])
            if a != b:
                solo_json = ", ".join(f"`{x}`" for x in sorted(a - b)) or "—"
                solo_reg = ", ".join(f"`{x}`" for x in sorted(b - a)) or "—"
                avi(f"`{pid}`.{campo_json} divergió entre las capas. "
                    f"Solo en {rel}: {solo_json}. Solo en el registro: {solo_reg}.")

        for ref in (d.get("items_requeridos") or []) + (d.get("items_otorgados") or []) \
                 + (d.get("npcs_requeridos") or []) + (d.get("escenarios_requeridos") or []):
            if ref not in idx:
                err(f"{rel} referencia `{ref}`, que no está en el registro")


def val_versionado_prompts() -> None:
    """11. Los prompts de Midjourney se versionan, no se sobrescriben.

    Regla del autor: cuando un prompt se reemplaza hay que poder ver el anterior y por qué
    se cayó, o se repiten los mismos errores. Definida en .claude/agents/agente-escenarios.md
    y agente-personajes.md.
    """
    for f in sorted(REPO.glob("output/**/*.md")):
        try:
            txt = f.read_text(encoding="utf-8")
        except Exception:
            continue
        # ¿Tiene un prompt de Midjourney? Se reconoce por los parámetros.
        if not re.search(r"--ar \d+:\d+|--stylize \d+", txt):
            continue
        rel = f.relative_to(REPO)
        if not re.search(r"^##\s*Prompt vigente\s*—\s*v\d+", txt, re.M):
            avi(f"{rel} tiene un prompt de Midjourney y **no está versionado**. "
                f"Falta un encabezado `## Prompt vigente — vN · <fecha>`")
        if len(re.findall(r"^##\s*Prompt vigente", txt, re.M)) > 1:
            avi(f"{rel} declara **más de un prompt vigente**. Solo uno puede estarlo")
        if not re.search(r"^##\s*Versiones anteriores", txt, re.M):
            avi(f"{rel} no tiene sección `## Versiones anteriores`. "
                f"Si es la v1, poné la sección vacía: sirve de recordatorio de que no se sobrescribe")


def val_meta(reg: dict) -> None:
    meta = reg.get("meta") or {}
    vig = meta.get("version_idea_vigente")
    if not vig:
        err("falta `meta.version_idea_vigente`")
        return
    if not (REPO / "gdd" / "ideas" / vig).exists():
        err(f"`meta.version_idea_vigente` apunta a {vig}, que no existe")
    # Solo un archivo de ideas puede declararse vigente.
    declaran = [
        p.name for p in sorted((REPO / "gdd" / "ideas").glob("idea_v*.md"))
        if "Estado: **vigente**" in p.read_text(encoding="utf-8", errors="ignore")
    ]
    if len(declaran) > 1:
        err(
            "varios archivos de `gdd/ideas/` se declaran vigentes: "
            + ", ".join(declaran)
            + f". Solo {vig} puede. Los demás tienen que decir 'archivada' o 'superada'."
        )


# ─────────────────────────────────────────────────────────── generadores
MARCA = {"aprobado": "🟢", "propuesto": "🟡", "descartado": "⚫",
         "archivado": "⚫", "banco": "🔵"}


def gen_relaciones(reg: dict, idx: dict) -> str:
    puzzles = reg.get("puzzles") or {}
    por_esc: dict[str, list[str]] = defaultdict(list)
    for pid, p in puzzles.items():
        if p.get("escenario"):
            por_esc[p["escenario"]].append(pid)

    npcs_esc: dict[str, list[str]] = defaultdict(list)
    for nid, n in (reg.get("personajes") or {}).items():
        for e in n.get("escenarios") or []:
            npcs_esc[e].append(nid)

    items_esc: dict[str, set[str]] = defaultdict(set)
    for pid, p in puzzles.items():
        e = p.get("escenario")
        if e:
            items_esc[e].update((p.get("items_otorgados") or []) + (p.get("items_requeridos") or []))

    out = [
        "# RELACIONES — índice cruzado",
        "",
        "> ⚙️ **Archivo generado por `scripts/validar.py`. No editar a mano:** se sobrescribe.",
        "> La fuente de verdad de ids y relaciones es `gdd/entidades.json`.",
        "",
        "## Por escenario",
        "",
    ]
    for eid, e in sorted((reg.get("escenarios") or {}).items()):
        out.append(f"### `{eid}` — {e.get('nombre','')} {MARCA.get(e.get('estado'),'')}")
        out.append("")
        pz_txt = ", ".join(
            f"`{p}` {MARCA.get(puzzles[p].get('estado'), '')}".strip()
            for p in sorted(por_esc.get(eid, []))
        )
        out.append(f"- **Puzzles:** {pz_txt or '—'}")
        out.append(f"- **NPCs:** {', '.join(f'`{n}`' for n in sorted(npcs_esc.get(eid, []))) or '—'}")
        out.append(f"- **Items en juego:** {', '.join(f'`{i}`' for i in sorted(items_esc.get(eid, set()))) or '—'}")
        if e.get("ficha"):
            out.append(f"- **Ficha:** `{e['ficha']}`")
        out.append("")

    out += ["## Por item", "",
            "| item | estado | lo entrega | lo pide |", "|---|---|---|---|"]
    da: dict[str, list[str]] = defaultdict(list)
    pide: dict[str, list[str]] = defaultdict(list)
    for pid, p in puzzles.items():
        for i in p.get("items_otorgados") or []:
            da[i].append(pid)
        for i in p.get("items_requeridos") or []:
            pide[i].append(pid)
    for iid, i in sorted((reg.get("items") or {}).items()):
        origen = ", ".join(f"`{x}`" for x in sorted(da.get(iid, []))) or ("*inicial*" if i.get("inicial") else "—")
        out.append(f"| `{iid}` | {MARCA.get(i.get('estado'),'')} | {origen} | "
                   f"{', '.join(f'`{x}`' for x in sorted(pide.get(iid, []))) or '—'} |")
    out.append("")

    out += ["## Por personaje", "",
            "| personaje | estado | escenarios | puzzles donde interviene |", "|---|---|---|---|"]
    pz_npc: dict[str, list[str]] = defaultdict(list)
    for pid, p in puzzles.items():
        for n in p.get("npcs") or []:
            pz_npc[n].append(pid)
    for nid, n in sorted((reg.get("personajes") or {}).items()):
        out.append(
            f"| `{nid}` | {MARCA.get(n.get('estado'),'')} | "
            f"{', '.join(f'`{e}`' for e in sorted(n.get('escenarios') or [])) or '—'} | "
            f"{', '.join(f'`{p}`' for p in sorted(pz_npc.get(nid, []))) or '—'} |"
        )
    out.append("")

    out += ["## Por mapa", "",
            "Los mapas son la **capa de viaje**: qué escenarios se alcanzan desde cada uno.", "",
            "| mapa | estado | escenarios que conecta |", "|---|---|---|"]
    for mid, mp in sorted((reg.get("mapas") or {}).items()):
        escs = ", ".join(f"`{e}`" for e in sorted(mp.get("escenarios") or [])) or "—"
        out.append(f"| `{mid}` | {MARCA.get(mp.get('estado'),'')} | {escs} |")
    out.append("")

    out += ["## Cadena de puzzles", "", "```mermaid", "graph LR"]
    for pid, p in sorted(puzzles.items()):
        etiq = (p.get("nombre") or pid).replace('"', "'")
        out.append(f'  {pid}["{etiq}"]')
    for pid, p in sorted(puzzles.items()):
        for d in p.get("desbloquea") or []:
            out.append(f"  {pid} --> {d}")
    out += ["```", ""]
    return "\n".join(out)


def gen_estado(reg: dict) -> str:
    meta = reg.get("meta") or {}
    out = [
        "# ESTADO — qué está aprobado y qué se está discutiendo",
        "",
        "> ⚙️ **Archivo generado por `scripts/validar.py`. No editar a mano.**",
        "",
        f"- **Versión vigente de la idea:** `gdd/ideas/{meta.get('version_idea_vigente','?')}`",
        f"- **Última actualización del registro:** {meta.get('actualizado','?')}",
        "",
        "🟢 aprobado · 🟡 propuesto · 🔵 banco · ⚫ descartado o archivado",
        "",
        "## Resumen",
        "",
        "| Dominio | 🟢 | 🟡 | 🔵 | ⚫ | total |",
        "|---|---|---|---|---|---|",
    ]
    for tipo, (clave, _p) in TIPOS.items():
        ents = reg.get(clave) or {}
        c = defaultdict(int)
        for e in ents.values():
            c[e.get("estado")] += 1
        out.append(
            f"| {clave} | {c['aprobado']} | {c['propuesto']} | {c['banco']} | "
            f"{c['descartado'] + c['archivado']} | {len(ents)} |"
        )
    out.append("")

    for tipo, (clave, _p) in TIPOS.items():
        ents = reg.get(clave) or {}
        aprob = {k: v for k, v in ents.items() if v.get("estado") == "aprobado"}
        prop = {k: v for k, v in ents.items() if v.get("estado") == "propuesto"}
        out.append(f"## {clave.capitalize()}")
        out.append("")
        out.append("**🟢 Aprobado — la última versión aprobada**")
        out.append("")
        for k, v in sorted(aprob.items()):
            out.append(f"- `{k}` — {v.get('nombre','')}" + (f" · *{v['ronda']}*" if v.get("ronda") else ""))
        if not aprob:
            out.append("- *(nada aprobado todavía)*")
        out.append("")
        out.append("**🟡 En discusión — estado actual según la última charla**")
        out.append("")
        for k, v in sorted(prop.items()):
            nota = f" · {v['nota']}" if v.get("nota") else ""
            out.append(f"- `{k}` — {v.get('nombre','')}{nota}")
        if not prop:
            out.append("- *(nada en discusión)*")
        out.append("")

    bloq = meta.get("bloqueantes") or []
    if bloq:
        out += ["## 🔥 Bloqueantes", ""]
        out += [f"{i}. {b}" for i, b in enumerate(bloq, 1)]
        out.append("")

    # Comentarios del autor hechos desde la web. Van acá para que cualquier agente
    # que lea ESTADO.md los vea sin que nadie tenga que acordarse de mencionarlos.
    com = {}
    fcom = REPO / "gdd" / "comentarios.json"
    if fcom.exists():
        try:
            com = json.loads(fcom.read_text(encoding="utf-8")) or {}
        except json.JSONDecodeError:
            avi("gdd/comentarios.json no es JSON válido")
    if com:
        out += ["## 💬 Comentarios del autor", "",
                "Escritos desde el visor web (`scripts/gdd_web.py`). **Son instrucciones del autor:**",
                "leelos antes de trabajar sobre esa entidad.", ""]
        for eid in sorted(com):
            for c in com[eid]:
                out.append(f"- **`{eid}`** · {c.get('fecha','')} — {c.get('texto','').strip()}")
        out.append("")
    return "\n".join(out)


# ─────────────────────────────────────────────────────────── main
def val_escenas_duplicadas() -> None:
    """Escenas de Unity grabadas con copias de sí mismas (más de un GameEngine).

    La ventana Differences de Unity Version Control (collab-proxy 2.13.6) metía en
    la escena abierta dos copias de la escena que comparaba, cada vez que se
    refrescaba; al guardar, las copias quedaban en disco (2026-12-07 a 12-09).
    En Unity lo frena Assets/ARG2026/Scripts/Editor/GuardiaEscenasVersionControl.cs;
    esto lo detecta en disco por si algo se escapa.
    """
    try:
        import dialogos
        escenas = dialogos.ASSETS / "ARG2026" / "Scenes"
    except Exception:
        return
    if not escenas.exists():
        return
    for f in sorted(escenas.glob("*.unity")):
        n = len(re.findall(r"^  m_Name: GameEngine$", f.read_text(encoding="utf-8", errors="ignore"), re.M))
        if n > 1:
            err(f"Unity: {f.name} tiene {n} GameEngine (copias fantasma de la escena). No la subas a Version "
                f"Control: limpiala dejando la tanda original (ver la memoria escenas-fantasma-recarga-dominio).")


def val_escala_suelta() -> None:
    """El OnStart de cada escena tiene que empezar soltando la escala de Cristian (L-013).

    AC 1.82 no suelta la escala fijada con Change rendering al cambiar de escena:
    Cristian llegaba a la morgue con el 145 % del living (2026-12-26).
    """
    try:
        import dialogos
        escenas = dialogos.ASSETS / "ARG2026" / "Scenes"
    except Exception:
        return
    if not escenas.exists():
        return
    for f in sorted(escenas.glob("*.unity")):
        docs = {}
        for d in re.split(r"^--- !u!", f.read_text(encoding="utf-8", errors="ignore"), flags=re.M):
            m = re.match(r"\d+ &(-?\d+)", d)
            if m:
                docs[m.group(1)] = d
        inicio = next((m.group(1) for d in docs.values()
                       if (m := re.search(r"^  cutsceneOnStart: \{fileID: (-?\d+)", d, re.M))), None)
        if inicio is None:
            continue  # no es una escena de AC
        m = re.search(r"^  actions:\n  - \{fileID: (-?\d+)", docs.get(inicio, ""), re.M)
        primera = docs.get(m.group(1), "") if m else ""
        if not all(re.search(p, primera, re.M) for p in
                   (r"^  renderLock_scale: 2$", r"^  isPlayer: 1$", r"^  isEnabled: 1$")):
            avi(f"Unity: el OnStart de {f.name} no empieza con «Change rendering» → Player, Scale: Release. "
                f"Cristian puede llegar con la escala de otra escena (L-013).")


def main() -> int:
    ap = argparse.ArgumentParser(description="Valida el GDD y regenera los índices.")
    ap.add_argument("--check", action="store_true", help="solo valida, no escribe")
    ap.add_argument("--strict", action="store_true", help="los avisos también fallan")
    args = ap.parse_args()

    reg = cargar()
    idx = indice(reg)

    val_convencion(reg)
    val_referencias(reg, idx)
    val_estados(reg, idx)
    val_ciclos(reg)
    val_inventario(reg, idx)
    val_huerfanos(reg, idx)
    val_prosa(idx)
    val_prosa_vigencia(idx)
    val_terminos_vetados()
    val_json_produccion(reg, idx)
    val_meta(reg)
    val_versionado_prompts()
    val_escenas_duplicadas()
    val_escala_suelta()

    # Diálogos de Unity (opcional: solo si el proyecto de Unity está en esta máquina).
    dlg = None
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import dialogos
        dlg = dialogos.analizar()
        if dlg:
            for a in dlg[1]:
                avi(a)
    except Exception as e:  # nunca bloquea la validación del GDD
        avi(f"Diálogos: no pude leer el proyecto de Unity ({type(e).__name__}: {e})")

    if errores:
        print(f"\n❌ {len(errores)} ERROR(ES)\n")
        for e in errores:
            print(f"  • {e}")
    if avisos:
        print(f"\n⚠️  {len(avisos)} AVISO(S)\n")
        for a in avisos:
            print(f"  • {a}")

    if not errores and not args.check:
        (REPO / "gdd" / "RELACIONES.md").write_text(gen_relaciones(reg, idx), encoding="utf-8")
        (REPO / "gdd" / "ESTADO.md").write_text(gen_estado(reg), encoding="utf-8")
        print("\n⚙️  Regenerados gdd/RELACIONES.md y gdd/ESTADO.md")
        if dlg:
            (REPO / "gdd" / "DIALOGOS.md").write_text(dialogos.generar_md(*dlg), encoding="utf-8")
            print("⚙️  Regenerado gdd/DIALOGOS.md")

    if errores:
        return 1
    if avisos and args.strict:
        return 2
    if not avisos:
        print("\n✅ Todo cierra.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
