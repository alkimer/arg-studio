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
    los .md de las fichas  el contenido
    output/, docs/referencias/  las imágenes
"""
from __future__ import annotations

import argparse
import json
import mimetypes
import re
import subprocess
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

REPO = Path(__file__).resolve().parent.parent
WEB = REPO / "web"
REGISTRO = REPO / "gdd" / "entidades.json"
COMENTARIOS = REPO / "gdd" / "comentarios.json"
IMAGENES = REPO / "gdd" / "imagenes.json"      # histórico: prompt y comentarios por imagen
LOG_JS = REPO / "gdd" / ".errores_web.log"     # errores del front, para poder depurarlos
EMBED = REPO / "scripts" / "embed_prompt_metadata.py"

TIPOS = {"escenarios": "esc_", "personajes": "npc_", "items": "item_",
         "puzzles": "pz_", "mapas": "mapa_"}
EXT_IMG = {".png", ".jpg", ".jpeg", ".webp", ".gif"}

# Dónde buscar imágenes de cada entidad, por tipo.
DIRS_IMG = {
    "escenarios": ["output/escenarios/{id}", "docs/referencias/locaciones/{id}"],
    "personajes": ["output/personajes/{id}"],
    "items": ["output/items/{id}"],
    "mapas": ["output/mapas/{id}", "docs/referencias/mapas/{id}"],
    "puzzles": [],
}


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
    if not EMBED.exists() or not f.exists():
        return ""
    try:
        r = subprocess.run([sys.executable, str(EMBED), "read", str(f)],
                           capture_output=True, text=True, timeout=20)
    except Exception:  # noqa: BLE001
        return ""
    if r.returncode != 0:
        return ""
    m = re.search(r"^--- prompt ---\n(.*?)(?=^--- |\Z)", r.stdout, re.S | re.M)
    return m.group(1).strip() if m else ""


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


def meta_imagen(rel: str) -> dict:
    """Metadatos de una imagen: prompt (del registro o del propio archivo) y comentarios."""
    reg = leer_json(IMAGENES, {}).get(rel) or {}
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
        "comentarios": reg.get("comentarios") or [],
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
    return meta_imagen(rel)


def comentario_imagen(op: str, rel: str, texto: str = "", i: int = -1) -> list:
    from datetime import date
    im = leer_json(IMAGENES, {})
    e = im.setdefault(rel, {})
    lst = e.setdefault("comentarios", [])
    if op == "add":
        lst.append({"fecha": date.today().isoformat(), "texto": texto})
    elif op == "edit" and 0 <= i < len(lst):
        lst[i]["texto"] = texto
        lst[i]["editado"] = date.today().isoformat()
    elif op == "del" and 0 <= i < len(lst):
        lst.pop(i)
    guardar_json(IMAGENES, im)
    return lst


def subir_imagen(eid: str, nombre: str, data_url: str, prompt: str = "") -> dict:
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

    base = REPO / (DIRS_IMG[tipo][0].format(id=eid) if DIRS_IMG.get(tipo)
                   else f"output/{tipo}/{eid}")
    base.mkdir(parents=True, exist_ok=True)
    limpio = re.sub(r"[^a-zA-Z0-9._-]+", "_", Path(nombre or "subida").stem)[:50] or "subida"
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
    guardar_json(IMAGENES, im)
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
    return {"path": rel, "meta": meta_imagen(rel)}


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
            rel = str(f.relative_to(REPO))
            if rel in vistos:
                continue
            vistos.add(rel)
            out.append({"path": rel, "grupo": str(f.parent.relative_to(REPO)),
                        "nombre": f.name, **meta_imagen(rel)})
    return out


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
                 REPO / "output" / "escenarios" / f"{eid}.md"):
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
                "imagen": e.get("imagen") or (imgs[0]["path"] if imgs else None),
                "n_comentarios": len(com.get(eid) or []),
                "n_pendientes": len(pendientes_de(f)),
            }
    return {
        "entidades": ents,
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
        "imagen": ent.get("imagen") or (imgs[0]["path"] if imgs else None),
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
        self.send_response(200)
        self.send_header("Content-Type", ctype or mimetypes.guess_type(p.name)[0]
                         or "application/octet-stream")
        self.send_header("Content-Length", str(len(b)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(b)

    # -- rutas
    def do_GET(self):  # noqa: N802
        u = urlparse(self.path)
        q = parse_qs(u.query)
        if u.path in ("/", "/index.html"):
            return self._archivo(WEB / "index.html", "text/html; charset=utf-8")
        if u.path == "/app.js":
            return self._archivo(WEB / "app.js", "text/javascript; charset=utf-8")
        if u.path == "/api/todo":
            return self._json(resumen())
        if u.path == "/api/entidad":
            d = detalle((q.get("id") or [""])[0])
            return self._json(d) if d else self._json({"error": "no existe"}, 404)
        if u.path == "/file":
            rel = (q.get("path") or [""])[0]
            return self._archivo(REPO / rel)
        return self._json({"error": "ruta desconocida"}, 404)

    def do_PUT(self):  # noqa: N802
        u = urlparse(self.path)
        b = self._body()
        try:
            if u.path == "/api/imagen":
                set_imagen(b["id"], b.get("path"))
                return self._json({"ok": True})
            if u.path == "/api/imagen_prompt":
                return self._json({"ok": True,
                                   "meta": set_prompt_imagen(b["path"], b.get("prompt", ""))})
            if u.path == "/api/imagen_comentario":
                return self._json({"ok": True, "comentarios": comentario_imagen(
                    "edit", b["path"], b.get("texto", ""), int(b.get("i", -1)))})
            if u.path == "/api/ficha":
                return self._json({"ok": True, "path": set_ficha(b["id"], b["markdown"])})
            if u.path == "/api/comentario":
                lst = comentarios_op("edit", b["id"], b.get("texto", ""), int(b.get("i", -1)))
                return self._json({"ok": True, "comentarios": lst})
        except Exception as e:  # noqa: BLE001
            return self._json({"error": str(e)}, 400)
        return self._json({"error": "ruta desconocida"}, 404)

    def do_POST(self):  # noqa: N802
        u = urlparse(self.path)
        b = self._body()
        try:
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
                    b["id"], b.get("nombre", ""), b.get("data", ""), b.get("prompt", ""))})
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
