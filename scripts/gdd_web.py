#!/usr/bin/env python3
"""
gdd_web.py — visor y editor web del GDD de ARG.

Una representación visual de todo lo que hay en el repo, que **escribe de vuelta
en los archivos**: lo que edites acá lo ve el agente en la próxima charla.

    python3 scripts/gdd_web.py          → http://127.0.0.1:8777
    python3 scripts/gdd_web.py -p 9000

Sin dependencias: solo la stdlib. Escucha solo en localhost.

Fuentes de verdad (no las duplica, las lee):
    gdd/entidades.json     ids, estados, relaciones
    gdd/comentarios.json   tus comentarios por entidad
    gdd/lecciones.json     lecciones aprendidas, para no repetir errores
    los .md de las fichas  el contenido
    output/, docs/referencias/  las imágenes
    Unity: StreamingAssets/Musica  los MP3 del reproductor del juego (musica_juego.py)
"""
from __future__ import annotations

import argparse
import json
import mimetypes
import os
import re
import shutil
import subprocess
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
import prompts_registro as PR  # noqa: E402  historial de prompts por entidad
import embed_prompt_metadata as EP  # noqa: E402  lectura de prompts embebidos, sin subproceso
import intro as INTRO  # noqa: E402  las intros: registro, variantes de Blender y exports
import musica_juego as MUSICA  # noqa: E402  los MP3 del reproductor de Cristian, en el proyecto de Unity

REPO = Path(__file__).resolve().parent.parent
WEB = REPO / "web"
REGISTRO = REPO / "gdd" / "entidades.json"
COMENTARIOS = REPO / "gdd" / "comentarios.json"
IMAGENES = REPO / "gdd" / "imagenes.json"      # histórico: prompt y comentarios por imagen
ANIMACIONES = REPO / "gdd" / "animaciones.json"  # ficha de cada hoja de sprites y animación
LECCIONES = REPO / "gdd" / "lecciones.json"    # lo aprendido a los golpes, para no repetirlo
BANDAS = REPO / "gdd" / "bandas.json"          # bandas reales que suenan en los parlantes del juego
BANDAS_TAREAS = REPO / "gdd" / "bandas_tareas.json"  # plan de implementación de "Bandas en el juego"
CANCIONES = REPO / "gdd" / "canciones.json"    # las canciones del juego: las de Kelin, las de La Babosa…
LOG_JS = REPO / "gdd" / ".errores_web.log"     # errores del front, para poder depurarlos
EMBED = REPO / "scripts" / "embed_prompt_metadata.py"
CORTAR = REPO / "scripts" / "cortar_spritesheet.py"
# Borrar desde la web NO borra: mueve acá, con un manifiesto de dónde salió cada
# cosa. Un archivo de arte que se pierde no se recupera de ningún lado.
PAPELERA = REPO / ".papelera"
MANIFIESTO = PAPELERA / "papelera.json"
# Sólo se puede mandar a la papelera lo que vive en estas carpetas: son las de
# assets. Nunca el registro, las fichas ni los scripts.
BORRABLES = ("output/", "docs/referencias/")

TIPOS = {"escenarios": "esc_", "personajes": "npc_", "items": "item_",
         "puzzles": "pz_", "mapas": "mapa_", "cinematicas": "cin_"}
# Los mismos que valida validar.py. Una entidad nueva nace SIEMPRE `propuesto`:
# nada entra al canon sin que el autor lo apruebe a mano.
ESTADOS_VAL = ("aprobado", "propuesto", "banco", "archivado", "descartado")
ESTADO_NUEVO = "propuesto"
# Campos que la web deja cargar al crear, por tipo. Los que son lista van vacíos
# si no se declaran, y los ids que referencian se verifican contra el registro.
CAMPOS_NUEVO = {
    "escenarios": ("locacion_real", "capitulo", "en_demo"),
    "personajes": ("alias", "escenarios"),
    "items": ("inicial", "terminal"),
    "puzzles": ("escenario", "dificultad", "cadena"),
    "mapas": ("escenarios",),
    "cinematicas": (),
}
CAMPOS_LISTA = {"escenarios", "alias", "npcs", "items_requeridos", "items_otorgados",
                "desbloquea", "puzzles", "hotspots"}
CAMPOS_BOOL = {"en_demo", "inicial", "terminal"}
CAMPOS_INT = {"cadena"}
SUF_FRAMES = "_frames"   # subcarpeta con los sprites ya recortados de una hoja
# Qué tipo tiene que ser cada id referenciado, para no dejar una referencia rota.
TIPO_DE_CAMPO = {"escenario": "escenarios", "escenarios": "escenarios",
                 "npcs": "personajes", "items_requeridos": "items",
                 "items_otorgados": "items", "desbloquea": "puzzles",
                 "puzzles": "puzzles"}
EXT_IMG = {".png", ".jpg", ".jpeg", ".webp", ".gif"}

# ── Animaciones. Un walk cycle no es "una imagen más": la hoja de sprites, su
# preview animado y su atlas de datos son EL MISMO asset en tres archivos. Por eso
# viven en su propia subcarpeta y se agrupan por nombre de animación, no por archivo.
SUBDIR_ANIM = "animaciones"          # subcarpeta dentro de la carpeta de la entidad
TIPOS_ANIM = set(TIPOS)              # cualquier entidad puede tener animaciones
EXT_ANIM = {".png", ".webp", ".gif", ".apng", ".mp4", ".webm", ".json"}
CLASES_ANIM = {".png": "hoja", ".webp": "hoja", ".gif": "preview", ".apng": "preview",
               ".mp4": "video", ".webm": "video", ".json": "atlas"}
MIME_ANIM = {"image/png": ".png", "image/webp": ".webp", "image/gif": ".gif",
             "image/apng": ".apng", "video/mp4": ".mp4", "video/webm": ".webm",
             "video/quicktime": ".mp4", "application/json": ".json", "text/json": ".json"}
# Campos de la ficha de una animación. `animacion` es la clave de agrupación: los
# archivos que comparten nombre de animación son el mismo asset.
CAMPOS_ANIM = ("animacion", "estado", "direccion", "frames", "columnas", "filas",
               "fps", "loop", "notas")
CAMPOS_ANIM_NUM = ("frames", "columnas", "filas", "fps")
MAX_SUBIDA = 60 * 1024 * 1024   # 60 MB: un mp4 entra por JSON en base64, pero no uno largo

# Dónde buscar imágenes de cada entidad, por tipo.
DIRS_IMG = {
    "escenarios": ["output/escenarios/{id}", "docs/referencias/locaciones/{id}"],
    "personajes": ["output/personajes/{id}"],
    "items": ["output/items/{id}"],
    "mapas": ["output/mapas/{id}", "docs/referencias/mapas/{id}"],
    "cinematicas": ["output/cinematicas/{id}"],
    "puzzles": [],
}


def git_add(*rutas: str) -> list[str]:
    """Deja en el índice de git lo que el visor acaba de escribir.

    Una imagen subida desde la web no la agrega nadie, y así se queda fuera de git
    —sin estar ignorada— hasta que alguien se acuerda. Un asset de arte que nunca
    entró al repo no se recupera de ningún lado.

    Sólo `add`, nunca `commit`: el commit lo hace el autor cuando quiere. Y siempre
    por ruta exacta, jamás `-A`, para no pisar lo que ya tenía preparado.
    """
    limpias = [r for r in rutas if r and ".." not in Path(r).parts]
    if not limpias:
        return []
    # `git add` aborta ENTERO si una ruta no existe ni la conoce el índice —y al
    # borrar le pasamos justamente rutas que ya no están—, así que las que faltan
    # sólo se mandan si git ya las tenía. Con `-A`, esas quedan registradas como baja.
    faltan = [r for r in limpias if not (REPO / r).exists()]
    if faltan:
        try:
            c = subprocess.run(["git", "ls-files", "--", *faltan],
                               capture_output=True, text=True, timeout=20, cwd=REPO)
            conocidas = set(c.stdout.split("\n")) if c.returncode == 0 else set()
        except Exception:  # noqa: BLE001
            conocidas = set()
        limpias = [r for r in limpias if (REPO / r).exists() or r in conocidas]
    if not limpias:
        return []
    try:
        r = subprocess.run(["git", "add", "-A", "--", *limpias],
                           capture_output=True, text=True, timeout=30, cwd=REPO)
    except Exception as e:  # noqa: BLE001
        print(f"  ⚠ no pude hacer git add: {e}", file=sys.stderr)
        return []
    if r.returncode != 0:
        # Que falle git no puede romper la subida: el archivo ya está en disco.
        print(f"  ⚠ git add falló: {(r.stderr or '').strip()[:200]}", file=sys.stderr)
        return []
    return limpias


def dir_entidad(eid: str, tipo: str) -> Path:
    """Carpeta canónica de una entidad: la primera de DIRS_IMG, que es donde se sube."""
    return REPO / (DIRS_IMG[tipo][0].format(id=eid) if DIRS_IMG.get(tipo)
                   else f"output/{tipo}/{eid}")


def dir_animaciones(eid: str, tipo: str) -> Path:
    return dir_entidad(eid, tipo) / SUBDIR_ANIM


# ───────────────────────────────────────────────────────────── datos
def leer_json(p: Path, default):
    if not p.exists():
        return default
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return default


def guardar_json(p: Path, data) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def tipo_de(eid: str) -> str | None:
    for tipo, pref in TIPOS.items():
        if eid.startswith(pref):
            return tipo
    return None


def validar() -> dict:
    """Corre el validador y separa errores de avisos."""
    try:
        r = subprocess.run(
            [sys.executable, str(REPO / "scripts" / "validar.py"), "--check"],
            capture_output=True, text=True, timeout=60, cwd=REPO,
        )
        salida = (r.stdout or "") + (r.stderr or "")
    except Exception as e:  # noqa: BLE001
        return {"errores": [f"no pude correr el validador: {e}"], "avisos": [], "ok": False}
    errores, avisos, dest = [], [], None
    for linea in salida.splitlines():
        if "ERROR(ES)" in linea:
            dest = errores
        elif "AVISO(S)" in linea:
            dest = avisos
        elif linea.strip().startswith("•") and dest is not None:
            dest.append(linea.strip().lstrip("• ").strip())
    return {"errores": errores, "avisos": avisos, "ok": not errores}


def prompt_embebido(rel: str) -> str:
    """Lee el prompt de dentro del archivo de imagen.

    Prioridad: el sidecar `<img>.prompt.json` que deja embed_prompt_metadata.py,
    y si no, la salida de su subcomando `read`. Si la imagen no trae nada, "".
    """
    f = REPO / rel
    side = f.with_suffix(f.suffix + ".prompt.json")
    if side.exists():
        d = leer_json(side, {})
        if d.get("prompt"):
            return str(d["prompt"]).strip()
    if not f.exists():
        return ""
    # Antes se lanzaba un subproceso de embed_prompt_metadata.py por imagen: con ~1900
    # imágenes la primera carga de /api/todo tardaba casi 2 minutos. Ahora se leen los
    # metadatos acá mismo con sus funciones, y el resultado queda en un caché en disco
    # (ruta + mtime + tamaño), así que reiniciar el visor tampoco lo vuelve lento.
    try:
        st = f.stat()
    except OSError:
        return ""
    firma = f"{st.st_mtime_ns}:{st.st_size}"
    cache = _cache_prompts()
    if cache.get(rel, [None])[0] == firma:
        return cache[rel][1]
    try:
        data = f.read_bytes()
        tipo = EP._kind(data)
        meta = EP._png_read(data) if tipo == "png" else EP._jpeg_read(data) if tipo == "jpeg" else {}
        out = str(meta.get("prompt", "")).strip()
    except Exception:  # noqa: BLE001  una imagen rota no puede tirar el visor
        out = ""
    cache[rel] = [firma, out]
    _CACHE_SUCIO[0] = True
    return out


CACHE_PROMPTS = REPO / "gdd" / ".cache_prompts_embebidos.json"
_CACHE_PROMPT: dict[str, list] = {}
_CACHE_SUCIO = [False]


def _cache_prompts() -> dict[str, list]:
    if not _CACHE_PROMPT and CACHE_PROMPTS.exists():
        try:
            _CACHE_PROMPT.update(json.loads(CACHE_PROMPTS.read_text(encoding="utf-8")))
        except (OSError, json.JSONDecodeError):
            pass
    return _CACHE_PROMPT


def guardar_cache_prompts() -> None:
    if _CACHE_SUCIO[0]:
        tmp = CACHE_PROMPTS.with_suffix(".tmp")
        tmp.write_text(json.dumps(_CACHE_PROMPT, ensure_ascii=False), encoding="utf-8")
        tmp.replace(CACHE_PROMPTS)
        _CACHE_SUCIO[0] = False


def embeber_prompt(rel: str, prompt: str) -> bool:
    """Escribe el prompt DENTRO del archivo, para que viaje con la imagen."""
    if not EMBED.exists() or not prompt.strip():
        return False
    try:
        r = subprocess.run([sys.executable, str(EMBED), "embed", str(REPO / rel),
                            "--prompt", prompt],
                           capture_output=True, text=True, timeout=30)
        return r.returncode == 0
    except Exception:  # noqa: BLE001
        return False


# Midjourney nombra sus descargas `<prompt recortado>_<job id>_<índice>.png`. El job
# id es lo único que lleva de vuelta a la imagen en la web, así que se detecta y se
# convierte en link: https://www.midjourney.com/jobs/<job>?index=<i>
# Con o sin extensión: los nombres de Midjourney traen puntos en el medio ("morning._Hand")
# y `Path.stem` los confunde con la extensión.
RE_MJ_JOB = re.compile(r"_([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})_(\d+)"
                       r"(?:\.[A-Za-z0-9]+)?$")


def job_midjourney(nombre: str) -> tuple[str, int] | None:
    m = RE_MJ_JOB.search(Path(nombre).name)
    return (m.group(1), int(m.group(2))) if m else None


def url_midjourney(nombre: str) -> str:
    j = job_midjourney(nombre)
    return f"https://www.midjourney.com/jobs/{j[0]}?index={j[1]}" if j else ""


def meta_imagen(rel: str) -> dict:
    """Metadatos de una imagen: prompt (del registro o del propio archivo) y comentarios."""
    # con caché por mtime: se llama una vez por imagen (~2000) y releer el JSON
    # entero cada vez costaba 2-3 s por carga
    reg = leer_json_ro(IMAGENES, {}).get(rel) or {}
    prompt = (reg.get("prompt") or "").strip()
    # `prompt_origen` recuerda de dónde salió: si lo adoptamos del archivo al subirlo,
    # decirlo "del registro" sería engañoso — el autor no lo escribió.
    origen_prompt = reg.get("prompt_origen") or ("lo escribiste vos" if prompt else "")
    if not prompt:
        prompt = prompt_embebido(rel)
        if prompt:
            origen_prompt = "los metadatos de la imagen"
    return {
        "prompt": prompt,
        "origen_prompt": origen_prompt,
        "fecha": reg.get("fecha", ""),
        "origen": reg.get("origen", ""),
        "comentarios": list(reg.get("comentarios") or []),
        # con qué se generó: lo completa el historial de prompts (prompts_registro.py)
        **{c: reg.get(c, "") for c in (*PR.CAMPOS_GEN, "prompt_id")},
        # se deriva del nombre del archivo: funciona también con las ya subidas
        # y si el archivo se renombró sin el job id, queda el que se guardó al subirla
        "mj_url": url_midjourney(rel) or reg.get("url", ""),
    }


def set_prompt_imagen(rel: str, prompt: str, embeber: bool = True) -> dict:
    im = leer_json(IMAGENES, {})
    e = im.setdefault(rel, {})
    e["prompt"] = prompt
    e["prompt_origen"] = "lo escribiste vos"
    if not e.get("fecha"):
        from datetime import date
        e["fecha"] = date.today().isoformat()
    guardar_json(IMAGENES, im)
    if embeber:
        e["embebido"] = embeber_prompt(rel, prompt)
        guardar_json(IMAGENES, im)
    # El prompt se escribe DENTRO del archivo: el binario cambió, hay que re-agregarlo.
    git_add(rel, rel + ".prompt.json", str(IMAGENES.relative_to(REPO)))
    return meta_imagen(rel)


def comentario_asset(store: Path, op: str, rel: str, texto: str = "", i: int = -1) -> list:
    """Comentarios de un archivo, en el registro que le toque (imágenes o animaciones)."""
    from datetime import date
    reg = leer_json(store, {})
    e = reg.setdefault(rel, {})
    lst = e.setdefault("comentarios", [])
    if op == "add":
        lst.append({"fecha": date.today().isoformat(), "texto": texto})
    elif op == "edit" and 0 <= i < len(lst):
        lst[i]["texto"] = texto
        lst[i]["editado"] = date.today().isoformat()
    elif op == "del" and 0 <= i < len(lst):
        lst.pop(i)
    guardar_json(store, reg)
    return lst


def comentario_imagen(op: str, rel: str, texto: str = "", i: int = -1) -> list:
    return comentario_asset(IMAGENES, op, rel, texto, i)


def comentario_animacion(op: str, rel: str, texto: str = "", i: int = -1) -> list:
    return comentario_asset(ANIMACIONES, op, rel, texto, i)


def subir_imagen(eid: str, nombre: str, data_url: str, prompt: str = "",
                 prompt_id: str = "") -> dict:
    """Guarda una imagen subida desde la web en la carpeta que le toca por tipo."""
    import base64
    from datetime import date

    tipo = tipo_de(eid)
    if not tipo:
        raise ValueError(f"id desconocido: {eid}")
    m = re.match(r"^data:image/([a-zA-Z0-9.+-]+);base64,(.+)$", data_url or "", re.S)
    if not m:
        raise ValueError("el archivo no es una imagen")
    ext = {"jpeg": ".jpg", "svg+xml": ".svg"}.get(m.group(1).lower(), "." + m.group(1).lower())
    if ext not in EXT_IMG:
        raise ValueError(f"extensión no soportada: {ext}")

    base = dir_entidad(eid, tipo)
    base.mkdir(parents=True, exist_ok=True)
    crudo = Path(nombre or "subida").name
    crudo = crudo[: -len(Path(crudo).suffix)] if Path(crudo).suffix.lower() in EXT_IMG else crudo
    # El nombre se acorta, pero el final `_<job id>_<índice>` de Midjourney se conserva
    # entero: sin él no hay forma de volver a la imagen en la web.
    j = job_midjourney(crudo)
    cola = f"_{j[0]}_{j[1]}" if j else ""
    cuerpo = crudo[: len(crudo) - len(cola)] if cola else crudo
    limpio = (re.sub(r"[^a-zA-Z0-9._-]+", "_", cuerpo)[:50] + cola) or "subida"
    dest = base / f"{limpio}{ext}"
    n = 2
    while dest.exists():
        dest = base / f"{limpio}_{n}{ext}"
        n += 1
    dest.write_bytes(base64.b64decode(m.group(2)))

    rel = str(dest.relative_to(REPO))
    im = leer_json(IMAGENES, {})
    im[rel] = {"origen": "subida desde la web", "fecha": date.today().isoformat(),
               "comentarios": [], "prompt": prompt.strip(),
               "prompt_origen": "lo escribiste vos" if prompt.strip() else ""}
    if j:
        im[rel].update({"herramienta": "midjourney", "job": j[0], "url": url_midjourney(rel)})
    guardar_json(IMAGENES, im)
    if prompt_id:
        # Sale de un prompt del historial: hereda texto, herramienta y modelo, y el
        # prompt pasa de pendiente a generado.
        PR.vincular(eid, prompt_id, rel, origen="subida desde la web")
        git_add(rel, rel + ".prompt.json", str(IMAGENES.relative_to(REPO)),
                str(PR.PROMPTS.relative_to(REPO)))
        return {"path": rel, "meta": meta_imagen(rel), "en_git": True}
    if prompt.strip():
        embeber_prompt(rel, prompt)
    else:
        # si la imagen ya traía el prompt adentro, lo adoptamos
        p = prompt_embebido(rel)
        if p:
            im = leer_json(IMAGENES, {})
            im[rel]["prompt"] = p
            im[rel]["prompt_origen"] = "los metadatos de la imagen"
            guardar_json(IMAGENES, im)
    git_add(rel, rel + ".prompt.json", str(IMAGENES.relative_to(REPO)))
    return {"path": rel, "meta": meta_imagen(rel), "en_git": True}


def renombrar_imagen(rel: str, nuevo: str) -> dict:
    """Renombra una imagen y arrastra todo lo que cuelga de su ruta: el sidecar del
    prompt, su entrada en imagenes.json (prompt, comentarios, job), las referencias
    del historial de prompts y la imagen principal de la entidad si era esta."""
    src = (REPO / rel).resolve()
    if REPO not in src.parents or not src.is_file():
        raise ValueError(f"no existe: {rel}")
    if not rel.startswith(BORRABLES):
        raise ValueError("solo se renombran assets de output/ o docs/referencias/")
    base = Path(nuevo.strip()).name
    if base.lower().endswith(src.suffix.lower()):
        base = base[: -len(src.suffix)]
    base = re.sub(r"[^a-zA-Z0-9._-]+", "_", base).strip("._")
    if not base:
        raise ValueError("el nombre nuevo está vacío")
    dst = src.with_name(base + src.suffix)
    if dst == src:
        return {"path": rel, "meta": meta_imagen(rel)}
    if dst.exists():
        raise ValueError(f"ya existe un archivo con ese nombre: {dst.name}")
    nrel = str(dst.relative_to(REPO))

    # Si el nombre viejo tenía el job de Midjourney y el nuevo no, se guarda antes
    # de perderlo: el link a la web sale de ahí.
    im = leer_json(IMAGENES, {})
    e = im.pop(rel, {"comentarios": []})
    j = job_midjourney(rel)
    if j and not e.get("url"):
        e.update({"herramienta": e.get("herramienta") or "midjourney", "job": j[0],
                  "url": url_midjourney(rel)})
    e.setdefault("renombrada_de", []).append(Path(rel).name)
    im[nrel] = e
    src.rename(dst)
    side = src.with_suffix(src.suffix + ".prompt.json")
    if side.exists():
        side.rename(dst.with_suffix(dst.suffix + ".prompt.json"))
    guardar_json(IMAGENES, im)

    pr = leer_json(PR.PROMPTS, {})
    tocado = False
    for lst in pr.values():
        for p in lst:
            if rel in (p.get("imagenes") or []):
                p["imagenes"] = [nrel if x == rel else x for x in p["imagenes"]]
                tocado = True
    if tocado:
        guardar_json(PR.PROMPTS, pr)

    reg = leer_json(REGISTRO, {})
    for tipo in TIPOS:
        for ent in (reg.get(tipo) or {}).values():
            if ent.get("imagen") == rel:
                ent["imagen"] = nrel
                tocado = True
    guardar_json(REGISTRO, reg)

    git_add(rel, rel + ".prompt.json", nrel, nrel + ".prompt.json",
            str(IMAGENES.relative_to(REPO)), str(PR.PROMPTS.relative_to(REPO)),
            str(REGISTRO.relative_to(REPO)))
    return {"path": nrel, "meta": meta_imagen(nrel)}


# ─────────────────────────────────────────── animaciones y hojas de sprites
_CACHE_JSON: dict[str, tuple[int, object]] = {}


def leer_json_ro(path: Path, default):
    """leer_json con caché por mtime, SOLO para lecturas: no mutar lo que devuelve."""
    try:
        mt = path.stat().st_mtime_ns
    except OSError:
        return default
    hit = _CACHE_JSON.get(str(path))
    if hit and hit[0] == mt:
        return hit[1]
    d = leer_json(path, default)
    _CACHE_JSON[str(path)] = (mt, d)
    return d


def frames_atlas(rel: str) -> int:
    """Cuenta los frames declarados en un atlas de Aseprite o TexturePacker."""
    d = leer_json_ro(REPO / rel, {})
    # No todo .json de una carpeta de animación es un atlas (p. ej. los análisis
    # del termo del mate son listas): esos no declaran frames.
    fr = d.get("frames") if isinstance(d, dict) else None
    return len(fr) if isinstance(fr, (list, dict)) else 0


def meta_animacion(rel: str) -> dict:
    """Ficha de un archivo de animación: cómo se reproduce, más sus comentarios."""
    reg = leer_json_ro(ANIMACIONES, {}).get(rel) or {}
    m = {c: reg.get(c, "") for c in CAMPOS_ANIM}
    m.update({
        "clase": CLASES_ANIM.get(Path(rel).suffix.lower(), "otro"),
        "fecha": reg.get("fecha", ""),
        "origen": reg.get("origen", ""),
        "comentarios": reg.get("comentarios") or [],
        "frames_origen": "",
    })
    # Un atlas ya sabe cuántos frames tiene: no hay que pedírselo al autor.
    if m["clase"] == "atlas" and not m["frames"]:
        n = frames_atlas(rel)
        if n:
            m["frames"] = n
            m["frames_origen"] = "contados en el atlas"
    return m


def animaciones_de(eid: str, tipo: str) -> list[dict]:
    if tipo not in TIPOS_ANIM:
        return []
    d = dir_animaciones(eid, tipo)
    if not d.is_dir():
        return []
    out = []
    for f in sorted(d.rglob("*")):
        if not f.is_file() or f.suffix.lower() not in EXT_ANIM:
            continue
        if f.name.endswith(".prompt.json"):   # sidecar de prompts, no es un atlas
            continue
        # Los sprites recortados viven en `<hoja>_frames/` y son DECENAS: listarlos
        # sueltos taparía las animaciones. Cuelgan de su hoja, más abajo.
        if any(x.endswith(SUF_FRAMES) for x in f.relative_to(d).parts[:-1]):
            continue
        rel = str(f.relative_to(REPO))
        m = meta_animacion(rel)
        if m["clase"] == "hoja":
            m["recortes"] = recortes_de(f)
        # Sin nombre declarado, agrupa por el nombre del archivo: así la hoja
        # walk_e.png, su preview walk_e.gif y su atlas walk_e.json caen juntos.
        out.append({"path": rel, "nombre": f.name,
                    "grupo": str(m["animacion"] or f.stem), **m})
    out.sort(key=lambda a: (a["grupo"], a["clase"], a["nombre"]))
    return out


def recortes_de(hoja: Path) -> dict | None:
    """Lo que dejó el corte de esta hoja, si ya se cortó."""
    carpeta = hoja.parent / f"{hoja.stem}{SUF_FRAMES}"
    info = leer_json(carpeta / "frames.json", {})
    if not info:
        return None
    return {
        "carpeta": str(carpeta.relative_to(REPO)),
        "n_frames": info.get("n_frames", 0),
        "modo": info.get("modo", ""),
        "tam_frame": info.get("tam_frame"),
        "archivos": [str((carpeta / f["archivo"]).relative_to(REPO))
                     for f in info.get("frames", [])],
    }


def cortar_hoja(rel: str, opciones: dict) -> dict:
    """Corta una hoja de sprites en frames, con scripts/cortar_spritesheet.py."""
    hoja = REPO / rel
    if not hoja.exists():
        raise ValueError(f"no existe: {rel}")
    if hoja.suffix.lower() not in (".png", ".webp"):
        raise ValueError("sólo se pueden cortar hojas .png o .webp")
    if not CORTAR.exists():
        raise ValueError("falta scripts/cortar_spritesheet.py")

    o = opciones or {}
    modo = o.get("modo") or "auto"
    cmd = [sys.executable, str(CORTAR), str(hoja), "--modo", modo, "--json"]
    if modo == "grilla":
        cols, filas = str(o.get("columnas") or ""), str(o.get("filas") or "")
        if not (cols.isdigit() and filas.isdigit() and int(cols) and int(filas)):
            raise ValueError("el modo grilla necesita columnas y filas")
        cmd += ["--columnas", cols, "--filas", filas]
    for bandera, clave in (("--margen", "margen"), ("--min-area", "min_area"),
                           ("--juntar", "juntar")):
        v = str(o.get(clave, "")).strip()
        if v.isdigit():
            cmd += [bandera, v]
    if o.get("uniforme") is False:
        cmd.append("--sin-uniformar")

    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=180, cwd=REPO)
    except Exception as e:  # noqa: BLE001
        raise ValueError(f"no pude correr el cortador: {e}") from e
    salida = (r.stdout or "").strip().splitlines()
    info = {}
    for linea in reversed(salida):       # la última línea es el JSON
        try:
            info = json.loads(linea)
            break
        except json.JSONDecodeError:
            continue
    if info.get("error"):
        raise ValueError(info["error"])
    if r.returncode != 0 or not info:
        raise ValueError((r.stderr or "el cortador falló sin decir por qué").strip()[:300])

    # Dejar anotado en la ficha lo que el corte descubrió: frames reales y, si fue
    # por grilla, las columnas y filas con las que salió.
    datos = {"frames": info.get("n_frames", 0)}
    if modo == "grilla":
        datos.update({"columnas": o.get("columnas"), "filas": o.get("filas")})
    set_datos_animacion(rel, datos)
    info["aviso"] = (r.stderr or "").strip()
    info["recortes"] = recortes_de(hoja)
    if info.get("carpeta"):
        git_add(info["carpeta"], str(ANIMACIONES.relative_to(REPO)))
    return info


def set_datos_animacion(rel: str, datos: dict) -> dict:
    from datetime import date
    reg = leer_json(ANIMACIONES, {})
    e = reg.setdefault(rel, {})
    for c in CAMPOS_ANIM:
        if c not in datos:
            continue
        v = datos[c]
        if c in CAMPOS_ANIM_NUM:
            v = str(v).strip()
            e[c] = int(v) if v.isdigit() else ""
        elif c == "loop":
            e[c] = bool(v)
        else:
            e[c] = str(v).strip()
    if not e.get("fecha"):
        e["fecha"] = date.today().isoformat()
    guardar_json(ANIMACIONES, reg)
    return meta_animacion(rel)


def subir_animacion(eid: str, nombre: str, data_url: str, datos: dict | None = None) -> dict:
    """Guarda una hoja de sprites, un preview, un video o un atlas en `<entidad>/animaciones/`."""
    import base64
    from datetime import date

    tipo = tipo_de(eid)
    if not tipo:
        raise ValueError(f"id desconocido: {eid}")
    if tipo not in TIPOS_ANIM:
        raise ValueError(f"{tipo} no lleva animaciones (solo {', '.join(sorted(TIPOS_ANIM))})")
    m = re.match(r"^data:([-\w.+/]+);base64,(.+)$", data_url or "", re.S)
    if not m:
        raise ValueError("no pude leer el archivo subido")
    crudo = base64.b64decode(m.group(2))
    if len(crudo) > MAX_SUBIDA:
        raise ValueError(f"el archivo pesa {len(crudo) // 1048576} MB y el tope son "
                         f"{MAX_SUBIDA // 1048576} MB — subí un mp4 más corto o una hoja sin video")
    # La extensión del archivo original manda: es la que distingue un atlas .json
    # de cualquier otro json, y un .apng de un .png.
    ext = Path(nombre or "").suffix.lower()
    if ext not in EXT_ANIM:
        ext = MIME_ANIM.get(m.group(1).lower(), "")
    if ext not in EXT_ANIM:
        raise ValueError(f"formato no soportado: {nombre or m.group(1)} — "
                         f"se aceptan {', '.join(sorted(EXT_ANIM))}")

    base = dir_animaciones(eid, tipo)
    base.mkdir(parents=True, exist_ok=True)
    datos = datos or {}
    # Si declaraste el nombre de la animación, el archivo se llama así: es lo que
    # hace que la hoja, el preview y el atlas queden agrupados solos.
    crudo_nombre = str(datos.get("animacion") or "").strip() or Path(nombre or "anim").stem
    limpio = re.sub(r"[^a-zA-Z0-9._-]+", "_", crudo_nombre)[:50] or "anim"
    dest = base / f"{limpio}{ext}"
    n = 2
    while dest.exists():
        dest = base / f"{limpio}_{n}{ext}"
        n += 1
    dest.write_bytes(crudo)

    rel = str(dest.relative_to(REPO))
    reg = leer_json(ANIMACIONES, {})
    reg[rel] = {"origen": "subida desde la web", "fecha": date.today().isoformat(),
                "comentarios": []}
    guardar_json(ANIMACIONES, reg)
    meta = set_datos_animacion(rel, datos) if datos else meta_animacion(rel)
    git_add(rel, str(ANIMACIONES.relative_to(REPO)))
    return {"path": rel, "nombre": dest.name,
            "grupo": str(meta["animacion"] or dest.stem), "meta": meta}


def imagenes_de(eid: str, tipo: str) -> list[dict]:
    out = []
    vistos = set()
    for patron in DIRS_IMG.get(tipo, []) or [f"output/{tipo}/{{id}}"]:
        d = REPO / patron.format(id=eid)
        if not d.is_dir():
            continue
        for f in sorted(d.rglob("*")):
            if f.suffix.lower() not in EXT_IMG:
                continue
            # Las hojas de sprites son .png y caerían acá como si fueran concept art:
            # la galería de imágenes NO entra en la subcarpeta de animaciones.
            if SUBDIR_ANIM in f.relative_to(d).parts[:-1]:
                continue
            rel = str(f.relative_to(REPO))
            if rel in vistos:
                continue
            vistos.add(rel)
            out.append({"path": rel, "grupo": str(f.parent.relative_to(REPO)),
                        "nombre": f.name, **meta_imagen(rel)})
    return out


def portada(ent: dict, imgs: list[dict]) -> str | None:
    """La imagen de tapa: la elegida en el registro si el archivo sigue existiendo.
    Si se renombró o se borró por fuera del visor, el registro queda apuntando a la
    nada; en vez de mostrar una imagen rota, cae a la primera de la galería."""
    elegida = ent.get("imagen")
    if elegida and (REPO / elegida).is_file():
        return elegida
    return imgs[0]["path"] if imgs else None


def prompt_de(ficha: Path | None) -> str:
    """Extrae el primer bloque de código bajo '## Prompt base'."""
    if not ficha or not ficha.exists():
        return ""
    t = ficha.read_text(encoding="utf-8", errors="ignore")
    m = re.search(r"##\s*Prompt base\s*\n+```[^\n]*\n(.*?)```", t, re.S)
    return m.group(1).strip() if m else ""


def pendientes_de(ficha: Path | None) -> list[str]:
    """Líneas con 🔴 y los bullets de la sección 'Abierto'. Es el 'qué falta'."""
    if not ficha or not ficha.exists():
        return []
    t = ficha.read_text(encoding="utf-8", errors="ignore")
    out = [l.strip(" -*") for l in t.splitlines() if "🔴" in l]
    m = re.search(r"^#{2,3}\s*\d*\.?\s*Abierto.*?$(.*?)(?=^#{2,3}\s|\Z)", t, re.S | re.M)
    if m:
        out += [l.strip(" -*[]x") for l in m.group(1).splitlines()
                if l.strip().startswith(("-", "*")) and l.strip(" -*[]x")]
    vistos, unicos = set(), []
    for x in out:
        if x and x not in vistos:
            vistos.add(x)
            unicos.append(x)
    return unicos[:25]


def ficha_de(ent: dict, eid: str, tipo: str) -> Path | None:
    if ent.get("ficha"):
        p = REPO / ent["ficha"]
        if p.exists():
            return p
    for cand in (REPO / "gdd" / "personajes" / f"{eid}.md",
                 REPO / "output" / "escenarios" / f"{eid}.md",
                 REPO / "output" / "cinematicas" / f"{eid}.md"):
        if cand.exists():
            return cand
    return None


def resumen() -> dict:
    reg = leer_json(REGISTRO, {})
    com = leer_json(COMENTARIOS, {})
    fuera = []
    ents = {}
    for tipo in TIPOS:
        for eid, e in (reg.get(tipo) or {}).items():
            f = ficha_de(e, eid, tipo)
            imgs = imagenes_de(eid, tipo)
            if not f and e.get("estado") not in ("descartado", "archivado"):
                fuera.append(eid)
            ents[eid] = {
                **e, "id": eid, "tipo": tipo,
                "ficha": str(f.relative_to(REPO)) if f else None,
                "n_imagenes": len(imgs),
                "n_animaciones": len(animaciones_de(eid, tipo)),
                "imagen": portada(e, imgs),
                "n_comentarios": len(com.get(eid) or []),
                "n_pendientes": len(pendientes_de(f)),
            }
    guardar_cache_prompts()
    return {
        "entidades": ents,
        # La raíz del repo, para poder mostrar la ruta ABSOLUTA de una imagen en el
        # visor: es la que sirve para abrirla en el Finder o pegarla en otra herramienta.
        "repo": str(REPO),
        "meta": reg.get("meta") or {},
        "validacion": validar(),
        "sin_ficha": fuera,
    }


def detalle(eid: str) -> dict | None:
    reg = leer_json(REGISTRO, {})
    tipo = tipo_de(eid)
    if not tipo:
        return None
    ent = (reg.get(tipo) or {}).get(eid)
    if ent is None:
        return None
    f = ficha_de(ent, eid, tipo)
    imgs = imagenes_de(eid, tipo)

    # relaciones derivadas
    puzzles = reg.get("puzzles") or {}
    rel: dict[str, list[str]] = {"puzzles": [], "items": [], "npcs": [], "escenarios": []}
    if tipo == "escenarios":
        rel["puzzles"] = sorted(p for p, v in puzzles.items() if v.get("escenario") == eid)
        it = set()
        for p in rel["puzzles"]:
            it |= set(puzzles[p].get("items_otorgados") or [])
            it |= set(puzzles[p].get("items_requeridos") or [])
        rel["items"] = sorted(it)
        rel["npcs"] = sorted(n for n, v in (reg.get("personajes") or {}).items()
                             if eid in (v.get("escenarios") or []))
    elif tipo == "personajes":
        rel["escenarios"] = list(ent.get("escenarios") or [])
        rel["puzzles"] = sorted(p for p, v in puzzles.items() if eid in (v.get("npcs") or []))
    elif tipo == "items":
        rel["puzzles"] = sorted(p for p, v in puzzles.items()
                                if eid in (v.get("items_otorgados") or [])
                                or eid in (v.get("items_requeridos") or []))
    elif tipo == "mapas":
        rel["escenarios"] = list(ent.get("escenarios") or [])
    elif tipo == "cinematicas":
        rel["npcs"] = list(ent.get("personajes") or [])
        rel["escenarios"] = list(ent.get("escenarios") or [])
    elif tipo == "puzzles":
        rel["escenarios"] = [ent["escenario"]] if ent.get("escenario") else []
        rel["items"] = list(ent.get("items_requeridos") or []) + list(ent.get("items_otorgados") or [])
        rel["npcs"] = list(ent.get("npcs") or [])
        rel["puzzles"] = list(ent.get("desbloquea") or [])

    return {
        "id": eid, "tipo": tipo, "entidad": ent,
        "ficha_path": str(f.relative_to(REPO)) if f else None,
        "ficha_md": f.read_text(encoding="utf-8") if f else "",
        "prompt": prompt_de(f),
        "imagenes": imgs,
        "prompts": PR.prompts_de(eid),
        "imagen": portada(ent, imgs),
        "animaciones": animaciones_de(eid, tipo),
        "soporta_animaciones": tipo in TIPOS_ANIM,
        "dir_animaciones": str(dir_animaciones(eid, tipo).relative_to(REPO))
                           if tipo in TIPOS_ANIM else None,
        "pendientes": pendientes_de(f),
        "comentarios": leer_json(COMENTARIOS, {}).get(eid) or [],
        "relaciones": rel,
    }


# ───────────────────────────────────────────────────────────── escrituras
def set_imagen(eid: str, path: str | None) -> None:
    reg = leer_json(REGISTRO, {})
    tipo = tipo_de(eid)
    if not tipo or eid not in (reg.get(tipo) or {}):
        raise KeyError(eid)
    if path:
        reg[tipo][eid]["imagen"] = path
    else:
        reg[tipo][eid].pop("imagen", None)
    guardar_json(REGISTRO, reg)


def set_estado(eid: str, estado: str, motivo: str = "") -> dict:
    """Cambia el estado de una entidad desde la grilla (la cruz de descartar).

    Descartar sin motivo está prohibido: el motivo va a la `nota` de la entidad, y es lo
    que evita que un agente la vuelva a proponer (ver CLAUDE.md)."""
    from datetime import date
    reg = leer_json(REGISTRO, {})
    tipo = tipo_de(eid)
    if not tipo or eid not in (reg.get(tipo) or {}):
        raise ValueError(f"no existe {eid}")
    if estado not in ESTADOS_VAL:
        raise ValueError(f"estado inválido: {estado!r}")
    motivo = (motivo or "").strip()
    if estado == "descartado" and not motivo:
        raise ValueError("para descartar hace falta el motivo: es lo que evita que se vuelva a proponer")
    ent = reg[tipo][eid]
    anterior = ent.get("estado", "")
    ent["estado"] = estado
    hoy = date.today().isoformat()
    marca = (f"DESCARTADO por el autor el {hoy} desde la web: {motivo}" if estado == "descartado"
             else f"Vuelve a «{estado}» el {hoy} desde la web (estaba «{anterior}»)"
             + (f": {motivo}" if motivo else ""))
    ent["nota"] = f"{ent['nota'].rstrip()} {marca}" if ent.get("nota") else marca
    guardar_json(REGISTRO, reg)
    git_add(str(REGISTRO.relative_to(REPO)))
    return {"id": eid, "estado": estado, "nota": ent["nota"]}


def set_ficha(eid: str, md: str) -> str:
    reg = leer_json(REGISTRO, {})
    tipo = tipo_de(eid)
    ent = (reg.get(tipo) or {}).get(eid) or {}
    f = ficha_de(ent, eid, tipo)
    if f is None:  # no tenía ficha: la creamos donde corresponde por tipo
        f = (REPO / "gdd" / "personajes" / f"{eid}.md") if tipo == "personajes" \
            else (REPO / "output" / "escenarios" / f"{eid}.md")
        f.parent.mkdir(parents=True, exist_ok=True)
        reg[tipo][eid]["ficha"] = str(f.relative_to(REPO))
        guardar_json(REGISTRO, reg)
    f.write_text(md, encoding="utf-8")
    return str(f.relative_to(REPO))


def comentarios_op(op: str, eid: str, texto: str = "", i: int = -1) -> list:
    from datetime import date
    com = leer_json(COMENTARIOS, {})
    lst = com.setdefault(eid, [])
    if op == "add":
        lst.append({"fecha": date.today().isoformat(), "texto": texto})
    elif op == "edit" and 0 <= i < len(lst):
        lst[i]["texto"] = texto
        lst[i]["editado"] = date.today().isoformat()
    elif op == "del" and 0 <= i < len(lst):
        lst.pop(i)
    if not lst:
        com.pop(eid, None)
    guardar_json(COMENTARIOS, com)
    return com.get(eid) or []


# ───────────────────────────────────────────── lecciones aprendidas
# Una lección es un error que ya costó caro una vez. Se escribe para que no se
# repita: qué pasó y qué hacer la próxima vez. El agente las lee antes de trabajar
# en el área que tocan (ver CLAUDE.md), así que la regla tiene que ser accionable.
CAMPOS_LECCION = ("titulo", "area", "que_paso", "leccion")


def lecciones() -> list:
    return leer_json(LECCIONES, {}).get("lecciones") or []


def leccion_op(op: str, datos: dict | None = None, lid: str = "") -> list:
    from datetime import date
    reg = leer_json(LECCIONES, {})
    lst = reg.setdefault("lecciones", [])
    datos = {c: str((datos or {}).get(c) or "").strip() for c in CAMPOS_LECCION}
    if op in ("add", "edit") and not (datos["titulo"] and datos["leccion"]):
        raise ValueError("una lección necesita título y qué hacer la próxima vez")
    hoy = date.today().isoformat()
    if op == "add":
        # id numérico y estable: se cita como L-007 en una charla o un commit. El
        # contador no baja al borrar, así un número no pasa a nombrar otra lección.
        usados = [int(x["id"][2:]) for x in lst if str(x.get("id", "")).startswith("L-")]
        n = max([reg.get("ultimo_id", 0), *usados]) + 1
        reg["ultimo_id"] = n
        lst.append({"id": f"L-{n:03d}", "fecha": hoy, **datos})
    else:
        i = next((k for k, x in enumerate(lst) if x.get("id") == lid), -1)
        if i < 0:
            raise ValueError(f"no existe la lección {lid}")
        if op == "edit":
            lst[i].update(datos)
            lst[i]["editado"] = hoy
        elif op == "del":
            lst.pop(i)
    guardar_json(LECCIONES, reg)
    git_add(str(LECCIONES.relative_to(REPO)))
    return lst


# ───────────────────────────────────────────────────────────── suscripciones
# Qué servicios se pagan, si están activos y cuánto queda. El registro no va a git
# (.gitignore) y no guarda claves: las claves se leen de .env y de
# .claude/ai_providers.json solo para el chequeo en vivo, y nunca se mandan al navegador.
SUSCRIPCIONES = REPO / ".claude" / "suscripciones.json"
CAMPOS_SUSCRIPCION = ("nombre", "uso", "tipo", "plan", "costo", "moneda", "periodo", "renueva",
                      "estado", "chequeo", "panel", "notas", "saldo", "chequeado")


def suscripciones() -> list:
    return leer_json(SUSCRIPCIONES, {}).get("servicios") or []


def suscripcion_op(op: str, datos: dict | None = None, sid: str = "") -> list:
    import re
    reg = leer_json(SUSCRIPCIONES, {})
    lst = reg.setdefault("servicios", [])
    datos = {c: str((datos or {}).get(c) or "").strip() for c in CAMPOS_SUSCRIPCION}
    if op in ("add", "edit") and not datos["nombre"]:
        raise ValueError("falta el nombre del servicio")
    if op == "add":
        base = re.sub(r"[^a-z0-9]+", "_", datos["nombre"].lower()).strip("_") or "servicio"
        sid, n = base, 2
        while any(x.get("id") == sid for x in lst):
            sid, n = f"{base}_{n}", n + 1
        lst.append({"id": sid, **datos})
    else:
        i = next((k for k, x in enumerate(lst) if x.get("id") == sid), -1)
        if i < 0:
            raise ValueError(f"no existe el servicio {sid}")
        if op == "edit":
            lst[i].update(datos)
        elif op == "del":
            lst.pop(i)
    guardar_json(SUSCRIPCIONES, reg)
    return lst


def _clave_env(nombre: str) -> str:
    k = os.environ.get(nombre, "").strip()
    env = REPO / ".env"
    if not k and env.exists():
        for linea in env.read_text().splitlines():
            if linea.startswith(nombre + "="):
                k = linea.split("=", 1)[1].strip().strip("\"'")
    return k


def _get_json(url: str, headers: dict) -> dict:
    import urllib.request
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=20) as r:
        return json.loads(r.read())


def suscripcion_vivo(sid: str) -> dict:
    """Consulta el servicio en vivo. Devuelve {ok, estado, saldo, detalle} o {ok: False, error}."""
    import urllib.error
    from datetime import date, datetime
    s = next((x for x in suscripciones() if x.get("id") == sid), None)
    if not s:
        return {"ok": False, "error": f"no existe el servicio {sid}"}
    tipo = s.get("chequeo") or ""
    try:
        if tipo == "aimlapi":
            k = _clave_env("AIMLAPI_KEY")
            if not k:
                return {"ok": False, "error": "falta AIMLAPI_KEY en .env (se crea en aimlapi.com/app/keys)"}
            r = _get_json("https://api.aimlapi.com/v1/billing/balance", {"Authorization": f"Bearer {k}"})
            usd = r.get("balance_usd")
            if usd is None and isinstance(r.get("balance"), (int, float)):
                usd = r["balance"] / 2_000_000          # 2.000.000 créditos = USD 1
            bajo = r.get("low_balance", r.get("lowBalance"))
            saldo = f"USD {usd:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".") if usd is not None else json.dumps(r)
            res = {"estado": "activa", "saldo": saldo + (" (saldo bajo)" if bajo else ""), "detalle": r}
        elif tipo == "elevenlabs":
            k = _clave_env("ELEVENLABS_API_KEY")
            if not k:
                return {"ok": False, "error": "falta ELEVENLABS_API_KEY en .env (elevenlabs.io/app/settings/api-keys)"}
            r = _get_json("https://api.elevenlabs.io/v1/user/subscription", {"xi-api-key": k})
            usados, tope = r.get("character_count", 0), r.get("character_limit", 0)
            reset = r.get("next_character_count_reset_unix")
            res = {"estado": "activa" if r.get("status") == "active" else str(r.get("status")),
                   "saldo": f"{tope - usados:,} de {tope:,} créditos (usados {usados:,})".replace(",", "."),
                   "plan": str(r.get("tier") or ""),
                   "renueva": datetime.fromtimestamp(reset).date().isoformat() if reset else "",
                   "detalle": {c: r.get(c) for c in ("tier", "status", "character_count", "character_limit",
                                                    "next_character_count_reset_unix", "billing_period")}}
        elif tipo == "gemini":
            k = (leer_json(REPO / ".claude" / "ai_providers.json", {}).get("proveedores", {})
                 .get("gemini", {}).get("key") or _clave_env("GEMINI_API_KEY"))
            if not k:
                return {"ok": False, "error": "no hay clave de Gemini en .claude/ai_providers.json"}
            r = _get_json("https://generativelanguage.googleapis.com/v1beta/models?pageSize=1", {"x-goog-api-key": k})
            res = {"estado": "activa", "saldo": "clave válida (Google no informa el saldo por API)",
                   "detalle": {"modelos": len(r.get("models", []))}}
        else:
            return {"ok": False, "error": "este servicio no tiene chequeo automático: se actualiza a mano"}
    except urllib.error.HTTPError as e:
        cuerpo = e.read().decode(errors="replace")[:300]
        return {"ok": False, "error": f"HTTP {e.code}: {cuerpo}"}
    except Exception as e:  # noqa: BLE001 — sin red, DNS, timeout…
        return {"ok": False, "error": str(e)}
    # lo último que se vio queda guardado, así la pestaña lo muestra aunque falte la clave otro día
    reg = leer_json(SUSCRIPCIONES, {})
    for x in reg.get("servicios", []):
        if x.get("id") == sid:
            x["saldo"], x["estado"] = res["saldo"], res["estado"]
            x["chequeado"] = date.today().isoformat()
            for c in ("plan", "renueva"):
                if res.get(c):
                    x[c] = res[c]
    guardar_json(SUSCRIPCIONES, reg)
    return {"ok": True, **res, "servicios": reg.get("servicios", [])}


# ───────────────────────────────────────────────────────────── bandas en el juego
# Bandas reales de cualquier país que mandan su música para sonar en los parlantes
# del juego, en lugar de Kelin Duma. Diseño: `gdd/bandas_en_el_juego.md`.
# Las dos reglas que no se negocian se chequean acá, no en la memoria de nadie:
# sin licencia firmada y sin música hecha por humanos, una banda no entra al juego.
CAMPOS_BANDA = ("nombre", "pais", "ciudad", "genero", "tema", "link", "uso",
                "escenario", "npc", "estado", "notas")
ESTADOS_BANDA = ("recibida", "aprobada", "en el juego", "rechazada")
USOS_BANDA = ("", "mision secundaria", "hacer recordar", "las dos")
ARCHIVOS_BANDA = {"mp3": {".mp3"}, "qr": {".png", ".jpg", ".jpeg", ".webp", ".svg"}}
MIME_BANDA = {"audio/mpeg": ".mp3", "audio/mp3": ".mp3", "image/png": ".png",
              "image/jpeg": ".jpg", "image/webp": ".webp", "image/svg+xml": ".svg"}


def bandas() -> list:
    return leer_json(BANDAS, {}).get("bandas") or []


def _chequear_banda(b: dict) -> None:
    if not b.get("nombre"):
        raise ValueError("una banda necesita nombre")
    if b.get("estado") not in ESTADOS_BANDA:
        raise ValueError(f"estado inválido: {b.get('estado')!r}")
    if b.get("uso") not in USOS_BANDA:
        raise ValueError(f"uso inválido: {b.get('uso')!r}")
    if b["estado"] == "rechazada" and not b.get("notas"):
        raise ValueError("una banda rechazada lleva el motivo en notas: es lo que evita volver a evaluarla")
    if b["estado"] in ("aprobada", "en el juego"):
        faltan = [x for x, ok in (("licencia firmada", b.get("licencia")),
                                  ("música hecha por humanos", b.get("humana")),
                                  ("el mp3", b.get("mp3"))) if not ok]
        if faltan:
            raise ValueError(f"no puede estar «{b['estado']}» sin: {', '.join(faltan)}")
    reg = leer_json(REGISTRO, {})
    for campo, tipo in (("escenario", "escenarios"), ("npc", "personajes")):
        v = b.get(campo)
        if v and v not in (reg.get(tipo) or {}):
            raise ValueError(f"{campo}: no existe {v} en el registro")


def banda_op(op: str, datos: dict | None = None, bid: str = "") -> list:
    from datetime import date
    reg = leer_json(BANDAS, {})
    lst = reg.setdefault("bandas", [])
    hoy = date.today().isoformat()
    if op in ("add", "edit"):
        crudo = datos or {}
        limpio = {c: str(crudo.get(c) or "").strip() for c in CAMPOS_BANDA}
        limpio["estado"] = limpio["estado"] or "recibida"
        limpio["licencia"] = bool(crudo.get("licencia"))
        limpio["humana"] = bool(crudo.get("humana"))
    if op == "add":
        # Mismo criterio que las lecciones: B-007 se cita en un mail o un commit,
        # y el contador no baja al borrar para que un número no cambie de banda.
        usados = [int(x["id"][2:]) for x in lst if str(x.get("id", "")).startswith("B-")]
        n = max([reg.get("ultimo_id", 0), *usados]) + 1
        nueva = {"id": f"B-{n:03d}", "fecha": hoy, "mp3": "", "qr": "", **limpio}
        _chequear_banda(nueva)
        reg["ultimo_id"] = n
        lst.append(nueva)
    else:
        i = next((k for k, x in enumerate(lst) if x.get("id") == bid), -1)
        if i < 0:
            raise ValueError(f"no existe la banda {bid}")
        if op == "edit":
            cand = {**lst[i], **limpio, "editado": hoy}
            _chequear_banda(cand)
            lst[i] = cand
        elif op == "del":
            lst.pop(i)
    guardar_json(BANDAS, reg)
    git_add(str(BANDAS.relative_to(REPO)))
    if op == "del":
        # Lo que mandó la banda va a la papelera, no a la nada: se puede restaurar.
        carpeta = REPO / "output" / "bandas" / bid.lower()
        for f in sorted(carpeta.glob("*")) if carpeta.is_dir() else []:
            if f.is_file():
                a_papelera(str(f.relative_to(REPO)))
    return lst


def subir_archivo_banda(bid: str, campo: str, nombre: str, data_url: str) -> list:
    """Guarda el mp3 o el QR de una banda en `output/bandas/<id>/` y lo anota en su ficha."""
    import base64
    if campo not in ARCHIVOS_BANDA:
        raise ValueError(f"campo inválido: {campo}")
    reg = leer_json(BANDAS, {})
    b = next((x for x in reg.get("bandas") or [] if x.get("id") == bid), None)
    if not b:
        raise ValueError(f"no existe la banda {bid}")
    m = re.match(r"^data:([-\w.+/]+);base64,(.+)$", data_url or "", re.S)
    if not m:
        raise ValueError("no pude leer el archivo subido")
    crudo = base64.b64decode(m.group(2))
    if len(crudo) > MAX_SUBIDA:
        raise ValueError(f"el archivo pesa {len(crudo) // 1048576} MB y el tope son {MAX_SUBIDA // 1048576} MB")
    ext = Path(nombre or "").suffix.lower()
    if ext not in ARCHIVOS_BANDA[campo]:
        ext = MIME_BANDA.get(m.group(1).lower(), "")
    if ext not in ARCHIVOS_BANDA[campo]:
        raise ValueError(f"formato no soportado para {campo}: se aceptan {', '.join(sorted(ARCHIVOS_BANDA[campo]))}")
    base = REPO / "output" / "bandas" / bid.lower()
    base.mkdir(parents=True, exist_ok=True)
    limpio = re.sub(r"[^a-zA-Z0-9._-]+", "_", Path(nombre or campo).stem)[:50] or campo
    dest = base / f"{campo}_{limpio}{ext}"
    n = 2
    while dest.exists():
        dest = base / f"{campo}_{limpio}_{n}{ext}"
        n += 1
    dest.write_bytes(crudo)
    # El archivo anterior no se borra: queda en la carpeta y se manda a la
    # papelera desde la web si hace falta. Un mp3 que mandó una banda no se pierde.
    b[campo] = str(dest.relative_to(REPO))
    guardar_json(BANDAS, reg)
    git_add(b[campo], str(BANDAS.relative_to(REPO)))
    return reg["bandas"]


# El plan de implementación de "Bandas en el juego": tareas que se tildan,
# se editan y se comentan desde la pestaña Bandas.
CAMPOS_TAREA = ("titulo", "detalle", "area", "fase")
FASES_TAREA = ("rebanada vertical", "después")


def tareas_bandas() -> list:
    return leer_json(BANDAS_TAREAS, {}).get("tareas") or []


def tarea_op(op: str, datos: dict | None = None, tid: str = "") -> list:
    from datetime import date
    reg = leer_json(BANDAS_TAREAS, {})
    lst = reg.setdefault("tareas", [])
    hoy = date.today().isoformat()
    crudo = datos or {}
    if op in ("add", "edit"):
        limpio = {c: str(crudo.get(c) or "").strip() for c in CAMPOS_TAREA if c in crudo or op == "add"}
        if op == "add" and not limpio.get("titulo"):
            raise ValueError("una tarea necesita título")
        if "titulo" in limpio and not limpio["titulo"]:
            raise ValueError("una tarea necesita título")
        if limpio.get("fase") and limpio["fase"] not in FASES_TAREA:
            raise ValueError(f"fase inválida: {limpio['fase']!r}")
    if op == "add":
        usados = [int(x["id"][2:]) for x in lst if str(x.get("id", "")).startswith("T-")]
        n = max([reg.get("ultimo_id", 0), *usados]) + 1
        reg["ultimo_id"] = n
        lst.append({"id": f"T-{n:03d}", "fecha": hoy, "hecha": False, "comentarios": [],
                    **{c: "" for c in CAMPOS_TAREA}, **limpio})
    else:
        i = next((k for k, x in enumerate(lst) if x.get("id") == tid), -1)
        if i < 0:
            raise ValueError(f"no existe la tarea {tid}")
        if op == "edit":
            lst[i].update(limpio)
            if "hecha" in crudo:
                hecha = bool(crudo["hecha"])
                if hecha != bool(lst[i].get("hecha")):
                    lst[i]["hecha"] = hecha
                    lst[i]["hecha_el"] = hoy if hecha else ""
            lst[i]["editado"] = hoy
        elif op == "del":
            lst.pop(i)
    guardar_json(BANDAS_TAREAS, reg)
    git_add(str(BANDAS_TAREAS.relative_to(REPO)))
    return lst


def tarea_comentario(op: str, tid: str, texto: str = "", i: int = -1) -> list:
    from datetime import date
    reg = leer_json(BANDAS_TAREAS, {})
    t = next((x for x in reg.get("tareas") or [] if x.get("id") == tid), None)
    if not t:
        raise ValueError(f"no existe la tarea {tid}")
    com = t.setdefault("comentarios", [])
    if op == "add":
        texto = (texto or "").strip()
        if not texto:
            raise ValueError("comentario vacío")
        com.append({"texto": texto, "fecha": date.today().isoformat()})
    elif op == "del":
        if not 0 <= i < len(com):
            raise ValueError("no existe ese comentario")
        com.pop(i)
    guardar_json(BANDAS_TAREAS, reg)
    git_add(str(BANDAS_TAREAS.relative_to(REPO)))
    return reg["tareas"]


# ───────────────────────────────────────────────────────────── canciones
# Todas las canciones del juego en un solo lugar: las de Kelin Duma (Suno, ver
# gdd/debates/2026-11-02_kelin_duma_estilo_musical.md), las de La Babosa y las de las
# bandas reales. Se guardan en gdd/canciones.json y el audio en output/canciones/<id>/.
CAMPOS_CANCION = ("titulo", "artista", "estilo", "bpm", "suena_en", "escenario", "estado",
                  "letra", "prompt", "notas")
ESTADOS_CANCION = ("idea", "letra escrita", "generada", "en el juego", "descartada")
EXT_CANCION = {".mp3", ".wav", ".ogg"}
MIME_CANCION = {"audio/mpeg": ".mp3", "audio/mp3": ".mp3", "audio/wav": ".wav",
                "audio/x-wav": ".wav", "audio/ogg": ".ogg"}


def canciones() -> list:
    return leer_json(CANCIONES, {}).get("canciones") or []


def _chequear_cancion(c: dict) -> None:
    if not c.get("titulo"):
        raise ValueError("una canción necesita título")
    if c.get("estado") not in ESTADOS_CANCION:
        raise ValueError(f"estado inválido: {c.get('estado')!r}")
    if c["estado"] == "descartada" and not c.get("notas"):
        raise ValueError("una canción descartada lleva el motivo en notas: es lo que evita volver a proponerla")
    v = c.get("escenario")
    if v and v not in (leer_json(REGISTRO, {}).get("escenarios") or {}):
        raise ValueError(f"escenario: no existe {v} en el registro")


def cancion_op(op: str, datos: dict | None = None, cid: str = "") -> list:
    from datetime import date
    reg = leer_json(CANCIONES, {})
    lst = reg.setdefault("canciones", [])
    hoy = date.today().isoformat()
    if op in ("add", "edit"):
        crudo = datos or {}
        limpio = {c: str(crudo.get(c) or "").strip() for c in CAMPOS_CANCION}
        limpio["estado"] = limpio["estado"] or "idea"
    if op == "add":
        # Como las bandas: C-001 se cita en un commit, y el contador no baja al borrar.
        usados = [int(x["id"][2:]) for x in lst if str(x.get("id", "")).startswith("C-")]
        n = max([reg.get("ultimo_id", 0), *usados]) + 1
        nueva = {"id": f"C-{n:03d}", "fecha": hoy, "audio": "", **limpio}
        _chequear_cancion(nueva)
        reg["ultimo_id"] = n
        lst.append(nueva)
    else:
        i = next((k for k, x in enumerate(lst) if x.get("id") == cid), -1)
        if i < 0:
            raise ValueError(f"no existe la canción {cid}")
        if op == "edit":
            cand = {**lst[i], **limpio, "editado": hoy}
            _chequear_cancion(cand)
            lst[i] = cand
        elif op == "del":
            lst.pop(i)
    guardar_json(CANCIONES, reg)
    git_add(str(CANCIONES.relative_to(REPO)))
    if op == "del":
        carpeta = REPO / "output" / "canciones" / cid.lower()
        for f in sorted(carpeta.glob("*")) if carpeta.is_dir() else []:
            if f.is_file():
                a_papelera(str(f.relative_to(REPO)))
    return lst


def subir_audio_cancion(cid: str, nombre: str, data_url: str) -> list:
    """Guarda el audio de una canción en `output/canciones/<id>/` y lo anota en su ficha."""
    import base64
    reg = leer_json(CANCIONES, {})
    c = next((x for x in reg.get("canciones") or [] if x.get("id") == cid), None)
    if not c:
        raise ValueError(f"no existe la canción {cid}")
    m = re.match(r"^data:([-\w.+/]+);base64,(.+)$", data_url or "", re.S)
    if not m:
        raise ValueError("no pude leer el archivo subido")
    crudo = base64.b64decode(m.group(2))
    if len(crudo) > MAX_SUBIDA:
        raise ValueError(f"el archivo pesa {len(crudo) // 1048576} MB y el tope son {MAX_SUBIDA // 1048576} MB")
    ext = Path(nombre or "").suffix.lower()
    if ext not in EXT_CANCION:
        ext = MIME_CANCION.get(m.group(1).lower(), "")
    if ext not in EXT_CANCION:
        raise ValueError(f"formato no soportado: se aceptan {', '.join(sorted(EXT_CANCION))}")
    base = REPO / "output" / "canciones" / cid.lower()
    base.mkdir(parents=True, exist_ok=True)
    limpio = re.sub(r"[^a-zA-Z0-9._-]+", "_", Path(nombre or "audio").stem)[:50] or "audio"
    dest = base / f"{limpio}{ext}"
    n = 2
    while dest.exists():
        dest = base / f"{limpio}_{n}{ext}"
        n += 1
    dest.write_bytes(crudo)
    # El audio anterior no se borra: queda en la carpeta (cada toma de Suno es distinta).
    c["audio"] = str(dest.relative_to(REPO))
    guardar_json(CANCIONES, reg)
    git_add(c["audio"], str(CANCIONES.relative_to(REPO)))
    return reg["canciones"]


def id_normalizado(tipo: str, crudo: str) -> str:
    """`La Morgue del Penna` → `esc_la_morgue_del_penna`. Los ids no llevan acentos
    ni mayúsculas, y el prefijo lo pone el tipo: escribirlo a mano es un error más."""
    import unicodedata
    pref = TIPOS[tipo]
    t = unicodedata.normalize("NFKD", (crudo or "").strip().lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    t = re.sub(r"[^a-z0-9]+", "_", t).strip("_")
    if not t:
        raise ValueError("hace falta un id o un nombre para derivarlo")
    # Si ya viene con el prefijo (o con el de otro tipo), no se duplica.
    for p_ in TIPOS.values():
        if t.startswith(p_):
            t = t[len(p_):]
            break
    return pref + t


def crear_entidad(tipo: str, crudo_id: str, datos: dict) -> dict:
    """Da de alta una entidad en gdd/entidades.json, ya validada."""
    if tipo not in TIPOS:
        raise ValueError(f"tipo desconocido: {tipo}")
    reg = leer_json(REGISTRO, {})
    eid = id_normalizado(tipo, crudo_id or (datos or {}).get("nombre", ""))
    if not re.fullmatch(r"[a-z0-9_]+", eid):
        raise ValueError(f"id inválido: {eid}")
    # Un id repetido en OTRO tipo también rompe: el registro es plano para validar.py.
    for t_, ents in reg.items():
        if t_ == "meta" or not isinstance(ents, dict):
            continue
        if eid in ents:
            raise ValueError(f"`{eid}` ya existe como {t_[:-1]} — abrilo en vez de crearlo")
        for e_ in ents.values():
            if eid in (e_.get("alias") or []):
                raise ValueError(f"`{eid}` ya está tomado como alias de otra entidad")

    datos = datos or {}
    estado = (datos.get("estado") or ESTADO_NUEVO).strip()
    if estado not in ESTADOS_VAL:
        raise ValueError(f"estado inválido: {estado!r}")
    nombre = (datos.get("nombre") or "").strip()
    if not nombre:
        raise ValueError("hace falta un nombre legible")

    ent: dict = {"nombre": nombre, "estado": estado}
    for campo in ("ronda", "nota") + CAMPOS_NUEVO.get(tipo, ()):
        if campo not in datos:
            continue
        v = datos[campo]
        if campo in CAMPOS_BOOL:
            ent[campo] = bool(v)
            continue
        if campo in CAMPOS_INT:
            v = str(v).strip()
            if v.isdigit():
                ent[campo] = int(v)
            continue
        if campo in CAMPOS_LISTA:
            lst = [x.strip() for x in (v if isinstance(v, list) else str(v).split(","))
                   if str(x).strip()]
            if lst:
                ent[campo] = lst
            continue
        v = str(v).strip()
        if v:
            ent[campo] = v

    # Referencias: si apuntan a algo que no existe, validar.py lo marca como ERROR.
    # Mejor negarlo acá, con el nombre del campo, que dejar el registro roto.
    for campo, t_destino in TIPO_DE_CAMPO.items():
        if campo not in ent:
            continue
        for ref in ([ent[campo]] if isinstance(ent[campo], str) else ent[campo]):
            if ref not in (reg.get(t_destino) or {}):
                raise ValueError(f"`{ref}` (en {campo}) no existe como {t_destino[:-1]}")

    reg.setdefault(tipo, {})[eid] = ent
    guardar_json(REGISTRO, reg)
    git_add(str(REGISTRO.relative_to(REPO)))
    return {"id": eid, "tipo": tipo, "entidad": ent}


# ───────────────────────────────────────────────────── borrar y restaurar
def _quitar_del_registro(store: Path, rel: str) -> dict:
    """Saca la ficha de un archivo del registro y la devuelve, para poder reponerla."""
    reg = leer_json(store, {})
    datos = reg.pop(rel, None)
    if datos is not None:
        guardar_json(store, reg)
    return datos or {}


def a_papelera(rel: str) -> dict:
    """Manda un archivo a `.papelera/`, con todo lo que lo acompaña."""
    from datetime import datetime

    rel = rel.replace("\\", "/").lstrip("/")
    if ".." in Path(rel).parts:
        raise ValueError("ruta inválida")
    if not rel.startswith(BORRABLES):
        raise ValueError(f"sólo se pueden borrar archivos de {' o '.join(BORRABLES)}")
    f = REPO / rel
    if not f.is_file():
        raise ValueError(f"no existe: {rel}")

    ts = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    destino = PAPELERA / ts
    destino.mkdir(parents=True, exist_ok=True)

    # El archivo, su sidecar de prompt, y —si es una hoja— sus frames recortados:
    # borrar la hoja y dejar los frames huérfanos sería peor que no borrar nada.
    acompañan = [f]
    side = f.with_suffix(f.suffix + ".prompt.json")
    if side.exists():
        acompañan.append(side)
    carpeta_frames = f.parent / f"{f.stem}{SUF_FRAMES}"
    if carpeta_frames.is_dir():
        acompañan.append(carpeta_frames)

    movidos = []
    for origen in acompañan:
        rel_o = str(origen.relative_to(REPO))
        dest = destino / rel_o.replace("/", "__")
        shutil.move(str(origen), str(dest))
        movidos.append({"origen": rel_o, "en_papelera": dest.name})

    entrada = {
        "id": ts,
        "path": rel,
        "fecha": datetime.now().isoformat(timespec="seconds"),
        "archivos": movidos,
        "registro_imagenes": _quitar_del_registro(IMAGENES, rel),
        "registro_animaciones": _quitar_del_registro(ANIMACIONES, rel),
        "era_imagen_de": None,
    }

    # Si era la imagen elegida de una entidad, el registro quedaría apuntando a un
    # archivo que ya no está: la tarjeta mostraría un hueco roto.
    reg = leer_json(REGISTRO, {})
    for tipo, ents in reg.items():
        if tipo == "meta" or not isinstance(ents, dict):
            continue
        for eid, ent in ents.items():
            if ent.get("imagen") == rel:
                ent.pop("imagen", None)
                entrada["era_imagen_de"] = eid
    if entrada["era_imagen_de"]:
        guardar_json(REGISTRO, reg)

    man = leer_json(MANIFIESTO, [])
    man.append(entrada)
    guardar_json(MANIFIESTO, man)
    # El archivo ya no está: `git add` de su ruta registra la baja en el índice.
    git_add(*[m["origen"] for m in movidos], str(IMAGENES.relative_to(REPO)),
            str(ANIMACIONES.relative_to(REPO)), str(REGISTRO.relative_to(REPO)))
    return {"papelera": ts, "path": rel, "archivos": len(movidos),
            "era_imagen_de": entrada["era_imagen_de"]}


def restaurar(pid: str) -> dict:
    """Deshace un borrado: devuelve los archivos y sus fichas a donde estaban."""
    man = leer_json(MANIFIESTO, [])
    entrada = next((e for e in man if e.get("id") == pid), None)
    if not entrada:
        raise ValueError(f"no hay nada con id {pid} en la papelera")

    for mov in entrada["archivos"]:
        origen = PAPELERA / pid / mov["en_papelera"]
        destino = REPO / mov["origen"]
        if not origen.exists():
            continue
        if destino.exists():
            raise ValueError(f"{mov['origen']} ya existe: no lo piso, movelo a mano")
        destino.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(origen), str(destino))

    for store, clave in ((IMAGENES, "registro_imagenes"), (ANIMACIONES, "registro_animaciones")):
        datos = entrada.get(clave) or {}
        if datos:
            reg = leer_json(store, {})
            reg[entrada["path"]] = datos
            guardar_json(store, reg)

    if entrada.get("era_imagen_de"):
        reg = leer_json(REGISTRO, {})
        tipo = tipo_de(entrada["era_imagen_de"])
        if tipo and entrada["era_imagen_de"] in (reg.get(tipo) or {}):
            reg[tipo][entrada["era_imagen_de"]]["imagen"] = entrada["path"]
            guardar_json(REGISTRO, reg)

    carpeta = PAPELERA / pid
    if carpeta.is_dir() and not any(carpeta.iterdir()):
        carpeta.rmdir()
    man = [e for e in man if e.get("id") != pid]
    guardar_json(MANIFIESTO, man)
    git_add(*[m["origen"] for m in entrada["archivos"]], str(IMAGENES.relative_to(REPO)),
            str(ANIMACIONES.relative_to(REPO)), str(REGISTRO.relative_to(REPO)))
    return {"restaurado": entrada["path"]}


def papelera_listar(limite: int = 50) -> list[dict]:
    man = leer_json(MANIFIESTO, [])
    return [{"id": e["id"], "path": e["path"], "fecha": e.get("fecha", ""),
             "archivos": len(e.get("archivos") or [])} for e in man[-limite:]][::-1]


# ───────────────────────────────────────────────────────────── intros
# Las intros del juego (V2, social media…), cada una con su .blend vigente, sus variantes,
# su carpeta en el repo y sus exports. La lógica vive en scripts/intro.py; acá solo se expone.
INTROS_DIR = "output/intros/"


def intros_todo() -> dict:
    reg = INTRO.cargar()
    out = []
    for it in reg["intros"]:
        x = dict(it)
        x["blend_dir_abs"] = str(INTRO._exp(it["blend_dir"]))
        x["export_dir_abs"] = str(INTRO._exp(it["export_dir"]))
        x["variantes"] = INTRO.variantes(it)
        x["exports"] = INTRO.exports(it)
        x["export_estado"] = INTRO.estado_export(it)
        x["archivos"] = INTRO.archivos_repo(it)
        out.append(x)
    return {"intros": out, "estados": list(INTRO.ESTADOS)}


def intro_doc_path(rel: str) -> Path:
    p = (REPO / rel).resolve()
    if not rel.startswith(INTROS_DIR) or p.suffix != ".md":
        raise ValueError("solo se editan los .md de output/intros/")
    p.relative_to(REPO / INTROS_DIR)
    return p


def intro_editar(iid: str, datos: dict) -> dict:
    reg = INTRO.cargar()
    it = INTRO.buscar(iid, reg)
    if "estado" in datos and datos["estado"] not in INTRO.ESTADOS:
        raise ValueError(f"estado inválido: {datos['estado']}")
    if datos.get("estado") == "descartada" and not (datos.get("nota") or it.get("nota")):
        raise ValueError("Para descartar una intro escribí el motivo en la nota.")
    for k in ("nombre", "descripcion", "estado", "nota", "escena", "audio"):
        if k in datos:
            it[k] = str(datos[k]).strip()
    if "alias" in datos:
        al = datos["alias"]
        it["alias"] = [a.strip() for a in (al.split(",") if isinstance(al, str) else al) if a.strip()]
    INTRO.guardar(reg)
    return it


def intro_abrir(iid: str, que: str, path: str = "") -> dict:
    """Abre en la Mac (Finder o Blender) solo rutas que pertenecen a la intro."""
    it = INTRO.buscar(iid)
    if que == "blend":
        nombres = {v["archivo"] for v in INTRO.variantes(it)}
        if path not in nombres:
            raise ValueError("ese .blend no es de esta intro")
        cmd = ["open", "-a", "Blender", str(INTRO._exp(it["blend_dir"]) / path)]
    elif que == "carpeta_blender":
        cmd = ["open", str(INTRO._exp(it["blend_dir"]))]
    elif que == "exports":
        cmd = ["open", str(INTRO._exp(it["export_dir"]))]
    elif que == "repo":
        cmd = ["open", str(REPO / it["carpeta"])]
    elif que == "export":
        p = INTRO.export_permitido(it, path)
        if not p:
            raise ValueError("ese archivo no es un export de esta intro")
        cmd = ["open", "-R", str(p)]
    else:
        raise ValueError(f"no sé abrir «{que}»")
    subprocess.Popen(cmd)
    return {"ok": True}


# ───────────────────────────────────────────────────────────── servidor
class H(BaseHTTPRequestHandler):
    server_version = "gdd-web"

    def log_message(self, fmt, *a):  # menos ruido, y sin romperse si a[0] no es str
        try:
            if a and "/api/" in str(a[0]):
                sys.stderr.write("  %s\n" % (fmt % a))
        except Exception:  # noqa: BLE001
            pass

    def handle_one_request(self):
        """Cualquier excepción del handler se devuelve como JSON, nunca como HTML.
        Si el front recibe HTML donde espera JSON, `r.json()` explota y la UI se
        queda muda: eso es lo que hace un bug indepurable."""
        try:
            super().handle_one_request()
        except (BrokenPipeError, ConnectionResetError):
            # el cliente cortó antes de la respuesta (pestaña cerrada, recarga, un curl
            # con timeout): no hay a quién contestarle y no es un error del visor
            self.close_connection = True
        except Exception as e:  # noqa: BLE001
            import traceback
            tb = traceback.format_exc()
            sys.stderr.write(tb)
            try:
                self._json({"error": f"{type(e).__name__}: {e}", "traceback": tb}, 500)
            except Exception:  # noqa: BLE001
                pass

    # -- helpers
    def _json(self, obj, code=200):
        b = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(b)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(b)

    def _body(self) -> dict:
        n = int(self.headers.get("Content-Length") or 0)
        if not n:
            return {}
        try:
            return json.loads(self.rfile.read(n))
        except json.JSONDecodeError:
            return {}

    def _archivo(self, p: Path, ctype: str | None = None):
        if not p.exists() or not p.is_file():
            return self._json({"error": "no existe"}, 404)
        # nunca servir fuera del repo
        try:
            p.resolve().relative_to(REPO)
        except ValueError:
            return self._json({"error": "fuera del repo"}, 403)
        b = p.read_bytes()
        tipo = ctype or mimetypes.guess_type(p.name)[0] or "application/octet-stream"
        # Un <video> pide rangos: sin responder 206 no se puede buscar dentro del
        # clip, y algunos navegadores directamente no lo reproducen.
        rango = self.headers.get("Range") or ""
        m = re.match(r"bytes=(\d*)-(\d*)$", rango.strip())
        if m and (m.group(1) or m.group(2)):
            fin_total = len(b) - 1
            if m.group(1):
                ini = min(int(m.group(1)), len(b))
                fin = min(int(m.group(2)), fin_total) if m.group(2) else fin_total
            else:  # sufijo: los últimos N bytes
                ini = max(len(b) - int(m.group(2)), 0)
                fin = fin_total
            if ini > fin:
                self.send_response(416)
                self.send_header("Content-Range", f"bytes */{len(b)}")
                self.end_headers()
                return
            trozo = b[ini:fin + 1]
            self.send_response(206)
            self.send_header("Content-Type", tipo)
            self.send_header("Content-Range", f"bytes {ini}-{fin}/{len(b)}")
            self.send_header("Accept-Ranges", "bytes")
            self.send_header("Content-Length", str(len(trozo)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(trozo)
            return
        self.send_response(200)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(b)))
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(b)

    def _video_externo(self, p: Path):
        """Un export de intro vive fuera del repo y pesa >100 MB: se sirve por rangos leyendo
        solo el trozo pedido, nunca el archivo entero en memoria."""
        total = p.stat().st_size
        tipo = mimetypes.guess_type(p.name)[0] or "video/mp4"
        m = re.match(r"bytes=(\d*)-(\d*)$", (self.headers.get("Range") or "").strip())
        ini, fin = 0, total - 1
        parcial = bool(m and (m.group(1) or m.group(2)))
        if parcial:
            if m.group(1):
                ini = int(m.group(1))
                fin = min(int(m.group(2)), total - 1) if m.group(2) else total - 1
            else:
                ini = max(total - int(m.group(2)), 0)
            fin = min(fin, ini + 8 * 1024 * 1024 - 1)   # trozos de 8 MB
        self.send_response(206 if parcial else 200)
        self.send_header("Content-Type", tipo)
        self.send_header("Accept-Ranges", "bytes")
        if parcial:
            self.send_header("Content-Range", f"bytes {ini}-{fin}/{total}")
        self.send_header("Content-Length", str(fin - ini + 1))
        self.end_headers()
        with open(p, "rb") as fh:
            fh.seek(ini)
            falta = fin - ini + 1
            while falta > 0:
                b = fh.read(min(1024 * 1024, falta))
                if not b:
                    break
                try:
                    self.wfile.write(b)
                except (BrokenPipeError, ConnectionResetError):
                    return
                falta -= len(b)

    # -- rutas
    def do_GET(self):  # noqa: N802
        u = urlparse(self.path)
        q = parse_qs(u.query)
        if u.path in ("/", "/index.html"):
            return self._archivo(WEB / "index.html", "text/html; charset=utf-8")
        if u.path == "/app.js":
            return self._archivo(WEB / "app.js", "text/javascript; charset=utf-8")
        if u.path == "/api/ping":   # liviano: lo usa web.sh para saber cuándo abrir el navegador
            return self._json({"ok": True})
        if u.path == "/api/todo":
            return self._json(resumen())
        if u.path == "/api/entidad":
            d = detalle((q.get("id") or [""])[0])
            return self._json(d) if d else self._json({"error": "no existe"}, 404)
        if u.path == "/api/papelera":
            return self._json({"ok": True, "items": papelera_listar()})
        if u.path == "/api/canciones":
            return self._json({"canciones": canciones()})
        if u.path == "/api/bandas":
            return self._json({"bandas": bandas(), "tareas": tareas_bandas()})
        if u.path == "/api/lecciones":
            return self._json({"ok": True, "lecciones": lecciones()})
        if u.path == "/api/suscripciones":
            return self._json({"ok": True, "servicios": suscripciones()})
        if u.path == "/api/suscripcion_vivo":
            return self._json(suscripcion_vivo((q.get("id") or [""])[0]))
        if u.path == "/file":
            rel = (q.get("path") or [""])[0]
            return self._archivo(REPO / rel)
        if u.path == "/api/musica":
            try:
                return self._json(MUSICA.listar())
            except (ValueError, OSError) as e:
                return self._json({"error": str(e)}, 400)
        if u.path == "/api/musica_audio":
            try:
                return self._video_externo(MUSICA.ruta_tema((q.get("carpeta") or [""])[0],
                                                            (q.get("archivo") or [""])[0]))
            except ValueError as e:
                return self._json({"error": str(e)}, 404)
        if u.path == "/api/intros":
            return self._json(intros_todo())
        if u.path == "/api/intro_doc":
            p = intro_doc_path((q.get("path") or [""])[0])
            return self._json({"path": str(p.relative_to(REPO)),
                               "markdown": p.read_text(encoding="utf-8") if p.exists() else ""})
        if u.path == "/api/intro_video":
            it = INTRO.buscar((q.get("id") or [""])[0])
            p = INTRO.export_permitido(it, (q.get("path") or [""])[0])
            return self._video_externo(p) if p else self._json({"error": "no es un export de esta intro"}, 403)
        return self._json({"error": "ruta desconocida"}, 404)

    def do_PUT(self):  # noqa: N802
        u = urlparse(self.path)
        b = self._body()
        try:
            if u.path == "/api/intro":
                return self._json({"ok": True, "intro": intro_editar(b.get("id", ""), b.get("datos") or {})})
            if u.path == "/api/intro_vigente":
                return self._json({"ok": True, "intro": INTRO.marcar_vigente(b.get("id", ""), b.get("archivo", ""))})
            if u.path == "/api/intro_doc":
                p = intro_doc_path(b.get("path", ""))
                p.write_text(b.get("markdown", ""), encoding="utf-8")
                return self._json({"ok": True, "path": str(p.relative_to(REPO))})
            if u.path == "/api/imagen":
                set_imagen(b["id"], b.get("path"))
                return self._json({"ok": True})
            if u.path == "/api/renombrar":
                return self._json({"ok": True, **renombrar_imagen(b["path"], b.get("nombre", ""))})
            if u.path == "/api/imagen_prompt":
                return self._json({"ok": True,
                                   "meta": set_prompt_imagen(b["path"], b.get("prompt", ""))})
            if u.path == "/api/imagen_comentario":
                return self._json({"ok": True, "comentarios": comentario_imagen(
                    "edit", b["path"], b.get("texto", ""), int(b.get("i", -1)))})
            if u.path == "/api/animacion_datos":
                return self._json({"ok": True,
                                   "meta": set_datos_animacion(b["path"], b.get("datos") or {})})
            if u.path == "/api/animacion_comentario":
                return self._json({"ok": True, "comentarios": comentario_animacion(
                    "edit", b["path"], b.get("texto", ""), int(b.get("i", -1)))})
            if u.path == "/api/ficha":
                return self._json({"ok": True, "path": set_ficha(b["id"], b["markdown"])})
            if u.path == "/api/estado":
                return self._json({"ok": True, **set_estado(
                    b.get("id", ""), b.get("estado", ""), b.get("motivo", ""))})
            if u.path == "/api/leccion":
                return self._json({"ok": True, "lecciones": leccion_op("edit", b.get("datos"), b.get("id", ""))})
            if u.path == "/api/suscripcion":
                return self._json({"ok": True, "servicios": suscripcion_op("edit", b.get("datos"), b.get("id", ""))})
            if u.path == "/api/cancion":
                return self._json({"ok": True, "canciones": cancion_op("edit", b.get("datos"), b.get("id", ""))})
            if u.path == "/api/banda":
                return self._json({"ok": True, "bandas": banda_op("edit", b.get("datos"), b.get("id", ""))})
            if u.path == "/api/banda_tarea":
                return self._json({"ok": True, "tareas": tarea_op("edit", b.get("datos"), b.get("id", ""))})
            if u.path == "/api/comentario":
                lst = comentarios_op("edit", b["id"], b.get("texto", ""), int(b.get("i", -1)))
                return self._json({"ok": True, "comentarios": lst})
        except Exception as e:  # noqa: BLE001
            return self._json({"error": str(e)}, 400)
        return self._json({"error": "ruta desconocida"}, 404)

    def _origen_propio(self) -> bool:
        """Que otra página abierta en el navegador no pueda bajar ni borrar música por su cuenta."""
        o = self.headers.get("Origin")
        return not o or o == f"http://{self.headers.get('Host')}"

    def _musica_subir(self, q: dict):
        # El archivo viene crudo y no en base64 dentro de un JSON: un zip pesa cientos de MB.
        self.close_connection = True   # si se rechaza sin leer el cuerpo, la conexión no sirve más
        if not self._origen_propio():
            return self._json({"error": "pedido de otro sitio"}, 403)
        try:
            return self._json({"ok": True, **MUSICA.subir(
                self.rfile, int(self.headers.get("Content-Length") or 0),
                (q.get("carpeta") or [""])[0], (q.get("nombre") or [""])[0])})
        except Exception as e:  # noqa: BLE001
            return self._json({"error": str(e)}, 400)

    def do_POST(self):  # noqa: N802
        u = urlparse(self.path)
        if u.path == "/api/musica_subir":   # antes de _body(): no es JSON
            return self._musica_subir(parse_qs(u.query))
        b = self._body()
        try:
            if u.path == "/api/musica":
                if not self._origen_propio():
                    return self._json({"error": "pedido de otro sitio"}, 403)
                return self._json({"ok": True, **MUSICA.operar(b)})
            if u.path == "/api/comentario":
                texto = (b.get("texto") or "").strip()
                if not texto:
                    return self._json({"error": "comentario vacío"}, 400)
                return self._json({"ok": True, "comentarios":
                                   comentarios_op("add", b["id"], texto)})
            if u.path == "/api/imagen_comentario":
                texto = (b.get("texto") or "").strip()
                if not texto:
                    return self._json({"error": "comentario vacío"}, 400)
                return self._json({"ok": True, "comentarios":
                                   comentario_imagen("add", b["path"], texto)})
            if u.path == "/api/subir":
                return self._json({"ok": True, **subir_imagen(
                    b["id"], b.get("nombre", ""), b.get("data", ""), b.get("prompt", ""),
                    b.get("prompt_id", ""))})
            if u.path == "/api/animacion_comentario":
                texto = (b.get("texto") or "").strip()
                if not texto:
                    return self._json({"error": "comentario vacío"}, 400)
                return self._json({"ok": True, "comentarios":
                                   comentario_animacion("add", b["path"], texto)})
            if u.path == "/api/leccion":
                return self._json({"ok": True, "lecciones": leccion_op("add", b.get("datos"))})
            if u.path == "/api/suscripcion":
                return self._json({"ok": True, "servicios": suscripcion_op("add", b.get("datos"))})
            if u.path == "/api/cancion":
                return self._json({"ok": True, "canciones": cancion_op("add", b.get("datos"))})
            if u.path == "/api/cancion_audio":
                return self._json({"ok": True, "canciones": subir_audio_cancion(
                    b.get("id", ""), b.get("nombre", ""), b.get("data", ""))})
            if u.path == "/api/banda":
                return self._json({"ok": True, "bandas": banda_op("add", b.get("datos"))})
            if u.path == "/api/banda_tarea":
                return self._json({"ok": True, "tareas": tarea_op("add", b.get("datos"))})
            if u.path == "/api/banda_tarea_comentario":
                return self._json({"ok": True, "tareas": tarea_comentario(
                    "add", b.get("id", ""), b.get("texto", ""))})
            if u.path == "/api/banda_archivo":
                return self._json({"ok": True, "bandas": subir_archivo_banda(
                    b.get("id", ""), b.get("campo", ""), b.get("nombre", ""), b.get("data", ""))})
            if u.path == "/api/intro_export":
                it = INTRO.buscar(b.get("id", ""))
                return self._json({"ok": True, "estado": INTRO.lanzar_export(it, b.get("archivo") or None)})
            if u.path == "/api/intro_cancelar":
                return self._json({"ok": True, "estado": INTRO.cancelar_export(INTRO.buscar(b.get("id", "")))})
            if u.path == "/api/intro_variante":
                return self._json({"ok": True, **INTRO.nueva_variante(b.get("id", ""), b.get("nombre", ""), b.get("desde") or None)})
            if u.path == "/api/intro":
                al = b.get("alias") or ""
                al = [a.strip() for a in (al.split(",") if isinstance(al, str) else al) if a.strip()]
                return self._json({"ok": True, **INTRO.nueva_intro(
                    b.get("id", ""), b.get("nombre", "").strip(), al or None,
                    b.get("desde") or None, b.get("descripcion", ""))})
            if u.path == "/api/intro_abrir":
                return self._json(intro_abrir(b.get("id", ""), b.get("que", ""), b.get("path", "")))
            if u.path == "/api/restaurar":
                return self._json({"ok": True, **restaurar(b["id"])})
            if u.path == "/api/cortar":
                return self._json({"ok": True, **cortar_hoja(
                    b["path"], b.get("opciones") or {})})
            if u.path == "/api/entidad":
                return self._json({"ok": True, **crear_entidad(
                    b.get("tipo", ""), b.get("id", ""), b.get("datos") or {})})
            if u.path == "/api/subir_animacion":
                return self._json({"ok": True, **subir_animacion(
                    b["id"], b.get("nombre", ""), b.get("data", ""), b.get("datos") or {})})
            if u.path == "/api/log":
                # el front manda acá sus errores para que queden en disco y se puedan leer
                LOG_JS.parent.mkdir(parents=True, exist_ok=True)
                with LOG_JS.open("a", encoding="utf-8") as fh:
                    fh.write(json.dumps(b, ensure_ascii=False) + "\n")
                print(f"  ⚠ error del front: {b.get('mensaje')}", file=sys.stderr)
                return self._json({"ok": True})
        except Exception as e:  # noqa: BLE001
            return self._json({"error": str(e)}, 400)
        return self._json({"error": "ruta desconocida"}, 404)

    def do_DELETE(self):  # noqa: N802
        u = urlparse(self.path)
        q = parse_qs(u.query)
        if u.path == "/api/comentario":
            eid = (q.get("id") or [""])[0]
            i = int((q.get("i") or ["-1"])[0])
            return self._json({"ok": True, "comentarios": comentarios_op("del", eid, "", i)})
        if u.path == "/api/imagen_comentario":
            rel = (q.get("path") or [""])[0]
            i = int((q.get("i") or ["-1"])[0])
            return self._json({"ok": True, "comentarios": comentario_imagen("del", rel, "", i)})
        if u.path == "/api/animacion_comentario":
            rel = (q.get("path") or [""])[0]
            i = int((q.get("i") or ["-1"])[0])
            return self._json({"ok": True, "comentarios": comentario_animacion("del", rel, "", i)})
        if u.path == "/api/suscripcion":
            try:
                return self._json({"ok": True, "servicios": suscripcion_op("del", sid=(q.get("id") or [""])[0])})
            except ValueError as e:
                return self._json({"error": str(e)}, 400)
        if u.path == "/api/leccion":
            try:
                return self._json({"ok": True, "lecciones": leccion_op("del", lid=(q.get("id") or [""])[0])})
            except Exception as e:  # noqa: BLE001
                return self._json({"error": str(e)}, 400)
        if u.path == "/api/cancion":
            try:
                return self._json({"ok": True, "canciones": cancion_op("del", cid=(q.get("id") or [""])[0])})
            except Exception as e:  # noqa: BLE001
                return self._json({"error": str(e)}, 400)
        if u.path == "/api/banda":
            try:
                return self._json({"ok": True, "bandas": banda_op("del", bid=(q.get("id") or [""])[0])})
            except Exception as e:  # noqa: BLE001
                return self._json({"error": str(e)}, 400)
        if u.path == "/api/banda_tarea":
            try:
                return self._json({"ok": True, "tareas": tarea_op("del", tid=(q.get("id") or [""])[0])})
            except Exception as e:  # noqa: BLE001
                return self._json({"error": str(e)}, 400)
        if u.path == "/api/banda_tarea_comentario":
            try:
                return self._json({"ok": True, "tareas": tarea_comentario(
                    "del", (q.get("id") or [""])[0], i=int((q.get("i") or ["-1"])[0]))})
            except Exception as e:  # noqa: BLE001
                return self._json({"error": str(e)}, 400)
        if u.path == "/api/archivo":
            try:
                return self._json({"ok": True, **a_papelera((q.get("path") or [""])[0])})
            except Exception as e:  # noqa: BLE001
                return self._json({"error": str(e)}, 400)
        return self._json({"error": "ruta desconocida"}, 404)


def main() -> int:
    ap = argparse.ArgumentParser(description="Visor web del GDD de ARG")
    ap.add_argument("-p", "--puerto", type=int, default=8777)
    a = ap.parse_args()
    if not (WEB / "index.html").exists():
        print(f"falta {WEB.relative_to(REPO)}/index.html", file=sys.stderr)
        return 1
    try:
        srv = ThreadingHTTPServer(("127.0.0.1", a.puerto), H)
    except OSError as e:
        print(f"No pude abrir el puerto {a.puerto}: {e}", file=sys.stderr)
        print("  · Si dice 'Address already in use', ya hay algo ahí: probá "
              f"`./web.sh -p {a.puerto + 1}`.", file=sys.stderr)
        print("  · Si dice 'Operation not permitted', el entorno no permite abrir "
              "puertos (p. ej. un sandbox). Corrélo desde tu terminal.", file=sys.stderr)
        return 1
    print(f"▸ GDD de ARG en http://127.0.0.1:{a.puerto}")
    print("  Lo que edites acá se escribe en los archivos del repo.")
    print("  Ctrl+C para parar.\n")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\nchau")
    return 0


if __name__ == "__main__":
    sys.exit(main())
