#!/usr/bin/env python3
"""
intro.py — las intros del juego, organizadas por id. Registro: output/intros/intros.json.

Cada intro (V2, social media…) tiene su .blend vigente, sus variantes, su carpeta en el repo con
docs y scripts, y su carpeta de exports. Así se trabaja en varias en paralelo sin que se pisen.
Las reglas para cualquier IA están en output/intros/README.md.

    python3 scripts/intro.py lista
    python3 scripts/intro.py info "intro social media"     # acepta id, nombre o alias
    python3 scripts/intro.py export v2 [--variante parpadeos] [--fondo]
    python3 scripts/intro.py estado v2                      # cómo va un export en curso
    python3 scripts/intro.py variante v2 "nombre nuevo"     # copia la vigente y la marca vigente
    python3 scripts/intro.py vigente v2 "INTRO VERSION 2 - parpadeos.blend"
    python3 scripts/intro.py nueva social_media "Intro social media" [--desde v2] [--alias "…"]

El visor web (pestaña Intros) usa estas mismas funciones.
"""
from __future__ import annotations

import argparse
import datetime as dt
import glob
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import time
import unicodedata
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
REGISTRO = REPO / "output" / "intros" / "intros.json"
HELPER = REPO / "scripts" / "intro_blender.py"
BLENDER_PROJECTS = Path("~/Documents/BlenderProjects").expanduser()
ESTADOS = ("activa", "en pausa", "elegida", "descartada")
ARCHIVO_ESTADO = ".export_en_curso.json"     # en la carpeta de exports de cada intro


# ───────────────────────────────────────────── registro
def _exp(p: str) -> Path:
    return Path(os.path.expanduser(p))


def cargar() -> dict:
    return json.loads(REGISTRO.read_text(encoding="utf-8"))


def guardar(reg: dict) -> None:
    REGISTRO.write_text(json.dumps(reg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def _norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def buscar(texto: str, reg: dict | None = None) -> dict:
    """Por id, nombre o alias, sin importar mayúsculas, tildes ni guiones."""
    reg = reg or cargar()
    q = _norm(texto)
    for it in reg["intros"]:
        claves = [it["id"], it["nombre"], *it.get("alias", [])]
        if q in {_norm(c) for c in claves}:
            return it
    # "social media" → "intro social media", pero solo si no hay dudas
    parciales = [it for it in reg["intros"]
                 if q and any(q in _norm(c) for c in [it["nombre"], *it.get("alias", [])])]
    if len(parciales) == 1:
        return parciales[0]
    if len(parciales) > 1:
        raise KeyError(f"«{texto}» puede ser: " + ", ".join(f'{i["id"]} ({i["nombre"]})' for i in parciales))
    ids = ", ".join(f'{i["id"]} ({i["nombre"]})' for i in reg["intros"])
    raise KeyError(f"No hay ninguna intro «{texto}». Registradas: {ids}")


def blender_bin(reg: dict | None = None) -> str:
    return (reg or cargar()).get("blender", "/Applications/Blender.app/Contents/MacOS/Blender")


# ───────────────────────────────────────────── archivos de una intro
def variantes(it: dict) -> list[dict]:
    d = _exp(it["blend_dir"])
    pref = it.get("prefijo_variante", "")
    out = []
    for p in sorted(d.glob(it.get("blend_patron", "*.blend")), key=lambda p: p.stat().st_mtime, reverse=True):
        if p.suffix != ".blend":
            continue
        st = p.stat()
        nombre = p.stem[len(pref):] if pref and p.stem.startswith(pref) else p.stem
        if pref and p.stem == pref.rstrip(" -"):
            nombre = "base"
        out.append({"archivo": p.name, "ruta": str(p), "variante": nombre or "base",
                    "modificado": dt.datetime.fromtimestamp(st.st_mtime).isoformat(timespec="minutes"),
                    "vigente": p.name == it.get("blend_vigente")})
    return out


def vigente_path(it: dict) -> Path:
    p = _exp(it["blend_dir"]) / it["blend_vigente"]
    if not p.exists():
        raise FileNotFoundError(f"El .blend vigente de {it['id']} no existe: {p}")
    return p


def nombre_variante(it: dict, archivo: str) -> str:
    for v in variantes(it):
        if v["archivo"] == archivo:
            return v["variante"]
    return Path(archivo).stem


def _ffprobe(p: Path) -> dict:
    try:
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                            "format=duration:stream=codec_type,width,height", "-of", "json", str(p)],
                           capture_output=True, text=True, timeout=20)
        j = json.loads(r.stdout or "{}")
        v = next((s for s in j.get("streams", []) if s.get("codec_type") == "video"), {})
        return {"duracion": round(float(j.get("format", {}).get("duration", 0)), 2),
                "ancho": v.get("width"), "alto": v.get("height"),
                "audio": any(s.get("codec_type") == "audio" for s in j.get("streams", []))}
    except Exception:  # noqa: BLE001
        return {}


def exports(it: dict, probe: bool = False) -> list[dict]:
    archivos = list(_exp(it["export_dir"]).glob("*.mp4")) if _exp(it["export_dir"]).exists() else []
    anteriores = set()
    for pat in it.get("exports_anteriores", []):
        for f in glob.glob(os.path.expanduser(pat)):
            anteriores.add(Path(f))
    archivos += sorted(anteriores)
    est = estado_export(it) or {}
    en_curso = est.get("salida") if est.get("estado") == "renderizando" else None
    out = []
    for p in sorted(set(archivos), key=lambda p: p.stat().st_mtime, reverse=True):
        st = p.stat()
        x = {"archivo": p.name, "ruta": str(p), "mb": round(st.st_size / 1e6, 1),
             "fecha": dt.datetime.fromtimestamp(st.st_mtime).isoformat(timespec="minutes"),
             "anterior": p in anteriores, "en_curso": str(p) == en_curso}
        if probe and not x["en_curso"]:
            x.update(_ffprobe(p))
        out.append(x)
    return out


def export_permitido(it: dict, ruta: str) -> Path | None:
    """Solo se sirven por la web los exports que figuran en la lista de la intro."""
    p = Path(ruta).resolve()
    return p if any(Path(e["ruta"]).resolve() == p for e in exports(it)) else None


def archivos_repo(it: dict) -> list[dict]:
    base = REPO / it["carpeta"]
    out = []
    if base.exists():
        for p in sorted(base.rglob("*")):
            if p.is_file() and not p.name.startswith("."):
                out.append({"path": str(p.relative_to(REPO)), "kb": round(p.stat().st_size / 1024, 1)})
    return out


# ───────────────────────────────────────────── export
def _f_estado(it: dict) -> Path:
    return _exp(it["export_dir"]) / ARCHIVO_ESTADO


def _vivo(pid: int) -> bool:
    try:
        os.kill(pid, 0)
        return True
    except OSError:
        return False


def estado_export(it: dict) -> dict | None:
    """El último export de la intro: renderizando (con %), listo (verificado) o error.
    Vive en un archivo, así que sobrevive a reiniciar el visor y se ve igual desde el CLI."""
    f = _f_estado(it)
    if not f.exists():
        return None
    e = json.loads(f.read_text())
    if e.get("estado") != "renderizando":
        return e
    log = Path(e["log"]).read_text(errors="replace") if Path(e["log"]).exists() else ""
    if m := re.search(r"^SALIDA:(.+)$", log, re.M):
        e["salida"] = m.group(1)
    if m := re.search(r"^FRAMES:(\d+)-(\d+)$", log, re.M):
        e["frame_ini"], e["frame_fin"] = int(m.group(1)), int(m.group(2))
    if m := re.search(r"^FPS:([\d.]+)$", log, re.M):
        e["fps"] = float(m.group(1))
    hechos = re.findall(r"(?i)append frame (\d+)", log) or re.findall(r"Fra:(\d+)", log)
    if hechos and e.get("frame_fin") is not None:
        total = e["frame_fin"] - e["frame_ini"] + 1
        e["progreso"] = round(100 * (int(hechos[-1]) - e["frame_ini"] + 1) / total, 1)
    e["rutas_rotas"] = re.findall(r"^RUTA_ROTA:(.+)$", log, re.M)
    if _vivo(e["pid"]):
        return e
    # terminó: verificar de verdad, no confiar en el código de salida
    ok = "LISTO" in log and e.get("salida") and Path(e["salida"]).exists()
    if ok:
        e.update(_ffprobe(Path(e["salida"])))
        esperado = (e["frame_fin"] - e["frame_ini"] + 1) / e.get("fps", 24)
        if not e.get("duracion") or abs(e["duracion"] - esperado) > 1.5:
            ok = False
            e["error"] = f"duración {e.get('duracion')} s, se esperaban {esperado:.1f} s"
    else:
        cola = [l for l in log.splitlines() if l.strip()][-8:]
        e["error"] = "Blender terminó sin terminar el render:\n" + "\n".join(cola)
    e["estado"] = "listo" if ok else "error"
    e["progreso"] = 100 if ok else e.get("progreso")
    e["fin"] = dt.datetime.now().isoformat(timespec="seconds")
    f.write_text(json.dumps(e, ensure_ascii=False, indent=2))
    return e


def lanzar_export(it: dict, archivo: str | None = None) -> dict:
    prev = estado_export(it)
    if prev and prev.get("estado") == "renderizando":
        raise RuntimeError(f"{it['nombre']} ya tiene un export en curso ({prev.get('progreso', 0)} %).")
    blend = _exp(it["blend_dir"]) / (archivo or it["blend_vigente"])
    if not blend.exists():
        raise FileNotFoundError(blend)
    out_dir = _exp(it["export_dir"])
    out_dir.mkdir(parents=True, exist_ok=True)
    var = nombre_variante(it, blend.name)
    base = f"ARG intro {it['id']} {var}_{{idioma}}_{dt.date.today().isoformat()}"
    log = out_dir / f".export_{dt.datetime.now():%Y%m%d_%H%M%S}.log"
    cmd = [blender_bin(), "-b", str(blend), "-S", it.get("escena", "Edit"), "--python", str(HELPER),
           "--", "export", str(out_dir), base, it.get("audio", "EN")]
    with open(log, "w") as fh:
        proc = subprocess.Popen(cmd, stdout=fh, stderr=subprocess.STDOUT, start_new_session=True)
    e = {"estado": "renderizando", "pid": proc.pid, "intro": it["id"], "blend": blend.name,
         "variante": var, "log": str(log), "inicio": dt.datetime.now().isoformat(timespec="seconds"),
         "fps": 24}
    _f_estado(it).write_text(json.dumps(e, ensure_ascii=False, indent=2))
    return e


def cancelar_export(it: dict) -> dict:
    e = estado_export(it)
    if not e or e.get("estado") != "renderizando":
        raise RuntimeError("No hay un export en curso.")
    os.killpg(e["pid"], signal.SIGTERM)
    e.update(estado="error", error="cancelado a mano", fin=dt.datetime.now().isoformat(timespec="seconds"))
    _f_estado(it).write_text(json.dumps(e, ensure_ascii=False, indent=2))
    if e.get("salida") and Path(e["salida"]).exists():   # el mp4 a medias no sirve: que no confunda
        Path(e["salida"]).rename(Path(e["salida"]).with_suffix(".incompleto.mp4"))
    return e


# ───────────────────────────────────────────── variantes y alta
def _seguro(nombre: str) -> str:
    return re.sub(r"[^\w\- áéíóúñÁÉÍÓÚÑ]+", "", nombre).strip()


def marcar_vigente(it_id: str, archivo: str) -> dict:
    reg = cargar()
    it = buscar(it_id, reg)
    if not (_exp(it["blend_dir"]) / archivo).exists():
        raise FileNotFoundError(archivo)
    it["blend_vigente"] = archivo
    guardar(reg)
    return it


def nueva_variante(it_id: str, nombre: str, desde: str | None = None) -> dict:
    """Copia el .blend (la vigente o `desde`) en la MISMA carpeta: las rutas relativas siguen
    valiendo. La copia nueva pasa a ser la vigente; la anterior queda intacta."""
    reg = cargar()
    it = buscar(it_id, reg)
    nombre = _seguro(nombre)
    if not nombre:
        raise ValueError("Falta el nombre de la variante.")
    origen = _exp(it["blend_dir"]) / (desde or it["blend_vigente"])
    destino = origen.parent / f"{it.get('prefijo_variante', '')}{nombre}.blend"
    if destino.exists():
        raise FileExistsError(f"Ya existe {destino.name}")
    shutil.copy2(origen, destino)
    it["blend_vigente"] = destino.name
    guardar(reg)
    return {"intro": it, "archivo": destino.name}


def _copiar_blend(origen: Path, destino: Path) -> str:
    r = subprocess.run([blender_bin(), "-b", str(origen), "--python", str(HELPER), "--", "copiar", str(destino)],
                       capture_output=True, text=True, timeout=300)
    m = re.search(r"COPIADO:.* rotas=(\d+)", r.stdout)
    if not m:
        raise RuntimeError("Blender no pudo copiar el .blend:\n" + (r.stdout + r.stderr)[-1500:])
    rotas = re.findall(r"^RUTA_ROTA:(.+)$", r.stdout, re.M)
    return f"{len(rotas)} rutas rotas" + (": " + "; ".join(rotas[:5]) if rotas else "")


def nueva_intro(iid: str, nombre: str, alias: list[str] | None = None, desde: str | None = None,
                descripcion: str = "") -> dict:
    """Da de alta una intro: carpeta en el repo con README y guion, carpeta propia en
    BlenderProjects/intros/<id>/, carpeta de exports. Con `desde`, arranca de una copia del
    .blend vigente de otra intro (rutas reescritas para la carpeta nueva)."""
    reg = cargar()
    iid = re.sub(r"[^a-z0-9_]+", "_", _norm(iid)).strip("_")
    if not iid:
        raise ValueError("Falta el id.")
    if any(i["id"] == iid for i in reg["intros"]):
        raise FileExistsError(f"Ya existe la intro {iid}.")
    carpeta = REPO / "output" / "intros" / iid
    blend_dir = BLENDER_PROJECTS / "intros" / iid
    export_dir = BLENDER_PROJECTS / "exports" / iid
    for d in (carpeta, blend_dir, export_dir, blend_dir / "media"):
        d.mkdir(parents=True, exist_ok=True)
    hoy = dt.date.today().isoformat()
    vig, aviso = "", "Sin .blend todavía: guardalo en la carpeta de Blender con el nombre de la variante."
    if desde:
        src = buscar(desde, reg)
        vig = f"{iid} - base.blend"
        aviso = f"Copia de {src['blend_vigente']} ({src['nombre']}): " + _copiar_blend(vigente_path(src), blend_dir / vig)
    it = {"id": iid, "nombre": nombre, "alias": alias or [nombre.lower()], "estado": "activa",
          "descripcion": descripcion, "blend_dir": "~/" + str(blend_dir.relative_to(Path.home())),
          "blend_patron": "*.blend", "prefijo_variante": f"{iid} - ", "blend_vigente": vig,
          "escena": "Edit", "audio": "EN", "export_dir": "~/" + str(export_dir.relative_to(Path.home())),
          "exports_anteriores": [], "carpeta": f"output/intros/{iid}", "scripts_dir": f"output/intros/{iid}/scripts",
          "docs": [f"output/intros/{iid}/README.md", f"output/intros/{iid}/guion.md"],
          "nota": "", "creada": hoy}
    if desde:
        it["desde"] = src["id"]
    (carpeta / "scripts").mkdir(exist_ok=True)
    readme = carpeta / "README.md"
    if not readme.exists():
        readme.write_text(_readme(it, aviso), encoding="utf-8")
    guion = carpeta / "guion.md"
    if not guion.exists():
        guion.write_text(f"# {nombre} · guion y montaje\n\n🟡 Propuesta, {hoy}.\n\n"
                         "| Tiempo | Imagen, cámara y montaje | Audio, texto y función |\n|---|---|---|\n", encoding="utf-8")
    reg["intros"].append(it)
    guardar(reg)
    return {"intro": it, "aviso": aviso}


def _readme(it: dict, aviso: str = "") -> str:
    return f"""# {it['nombre']} (`{it['id']}`)

🟡 Intro en trabajo, creada el {it['creada']}{f" a partir de `{it['desde']}`" if it.get('desde') else ""}.

| | |
|---|---|
| **Se la nombra como** | {", ".join(f"«{a}»" for a in it['alias'])} |
| **Blender** | `{it['blend_dir']}/` · vigente: el que marca `output/intros/intros.json` |
| **Escena del montaje** | `{it['escena']}` |
| **Exports** | `{it['export_dir']}/` |
| **Scripts de montaje** | `{it['scripts_dir']}/` |

{aviso}

## Para qué es

{it.get('descripcion') or '(completar)'}

## Decisiones

(Cada decisión con su fecha. Lo que se descarta, tachado y con el motivo.)
"""


# ───────────────────────────────────────────── CLI
def _info(it: dict) -> str:
    l = [f"{it['nombre']}  [{it['id']}]  · {it['estado']}",
         f"  alias:    {', '.join(it.get('alias', []))}",
         f"  blender:  {_exp(it['blend_dir']) / it['blend_vigente']}  (escena {it.get('escena')})",
         f"  exports:  {_exp(it['export_dir'])}",
         f"  docs:     {', '.join(it.get('docs', []))}",
         f"  scripts:  {it.get('scripts_dir')}"]
    if it.get("nota"):
        l.append(f"  nota:     {it['nota']}")
    for pieza in it.get("piezas", []):
        l.append(f"  pieza:    {pieza['id']} · {pieza['revision']} · {pieza['estado']} · {pieza.get('motor', 'pendiente')}")
        for idioma, ruta in pieza.get("videos", {}).items():
            l.append(f"    {idioma}: {REPO / ruta}")
        if pieza.get("receta"):
            l.append(f"    reconstruir: scripts/reproducir_intro.py {pieza['receta']} --destino <carpeta nueva>")
    return "\n".join(l)


def main() -> int:
    ap = argparse.ArgumentParser(description="Intros del juego (output/intros/intros.json)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("lista")
    for c in ("info", "estado", "cancelar"):
        sub.add_parser(c).add_argument("intro")
    e = sub.add_parser("export"); e.add_argument("intro"); e.add_argument("--variante"); e.add_argument("--fondo", action="store_true")
    v = sub.add_parser("variante"); v.add_argument("intro"); v.add_argument("nombre"); v.add_argument("--desde")
    g = sub.add_parser("vigente"); g.add_argument("intro"); g.add_argument("archivo")
    n = sub.add_parser("nueva"); n.add_argument("id"); n.add_argument("nombre"); n.add_argument("--desde")
    n.add_argument("--alias", action="append"); n.add_argument("--descripcion", default="")
    a = ap.parse_args()
    try:
        if a.cmd == "lista":
            for it in cargar()["intros"]:
                print(_info(it), end="\n\n")
        elif a.cmd == "info":
            it = buscar(a.intro)
            print(_info(it))
            print("  variantes:")
            for x in variantes(it):
                print(f"    {'★' if x['vigente'] else ' '} {x['modificado']}  {x['archivo']}")
            print("  exports:")
            for x in exports(it)[:10]:
                print(f"      {x['fecha']}  {x['mb']:>6} MB  {x['archivo']}{'  (carpeta anterior)' if x['anterior'] else ''}")
        elif a.cmd == "export":
            it = buscar(a.intro)
            archivo = None
            if a.variante:
                m = [x for x in variantes(it) if a.variante in (x["variante"], x["archivo"])]
                if not m:
                    raise KeyError(f"No hay variante «{a.variante}» en {it['id']}")
                archivo = m[0]["archivo"]
            ex = lanzar_export(it, archivo)
            print(f"▸ Exportando {it['nombre']} desde {ex['blend']}  (log: {ex['log']})")
            if a.fondo:
                print(f"  sigue en segundo plano: python3 scripts/intro.py estado {it['id']}")
                return 0
            while (st := estado_export(it))["estado"] == "renderizando":
                print(f"\r  {st.get('progreso', 0):5.1f} %", end="", flush=True)
                time.sleep(3)
            print()
            if st["estado"] == "listo":
                print(f"✓ {st['salida']}\n  {st.get('duracion')} s · {st.get('ancho')}×{st.get('alto')} · audio {'sí' if st.get('audio') else 'NO'}")
                for r in st.get("rutas_rotas", []):
                    print("  ⚠ ruta rota:", r)
            else:
                print("✗", st.get("error"))
                return 1
        elif a.cmd == "estado":
            print(json.dumps(estado_export(buscar(a.intro)), ensure_ascii=False, indent=2))
        elif a.cmd == "cancelar":
            print(json.dumps(cancelar_export(buscar(a.intro)), ensure_ascii=False, indent=2))
        elif a.cmd == "variante":
            r = nueva_variante(a.intro, a.nombre, a.desde)
            print(f"✓ {r['archivo']} es la nueva vigente de {r['intro']['nombre']}")
        elif a.cmd == "vigente":
            print(f"✓ vigente: {marcar_vigente(a.intro, a.archivo)['blend_vigente']}")
        elif a.cmd == "nueva":
            r = nueva_intro(a.id, a.nombre, a.alias, a.desde, a.descripcion)
            print(_info(r["intro"]))
            print(" ", r["aviso"])
    except (KeyError, FileNotFoundError, FileExistsError, RuntimeError, ValueError) as ex:
        print(f"✗ {ex}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
