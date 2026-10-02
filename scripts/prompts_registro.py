#!/usr/bin/env python3
"""
prompts_registro.py — historial de prompts por entidad, y con qué se generó cada imagen.

Dos casos, los dos terminan en el mismo historial que muestra el visor:

  1. El agente genera por MCP (Higgsfield, etc.): registra el prompt YA generado y
     sube la imagen con todos sus datos en un solo paso.

         python3 scripts/prompts_registro.py imagen cin_intro ruta/a/la.png \\
             --herramienta higgsfield --modelo nano_banana_pro \\
             --etiqueta "storyboard v9 · panel 2" --prompt-file p.txt --job 165cdc45-…

  2. El agente escribe un prompt que el autor genera a mano (Midjourney web): queda
     PENDIENTE. Cuando el autor sube la imagen desde el visor, elige de qué prompt
     salió y el prompt pasa a generado.

         python3 scripts/prompts_registro.py nuevo cin_intro \\
             --herramienta midjourney --modelo "V8.2" \\
             --etiqueta "storyboard v10 · panel 1" --prompt-file p1.txt

     y si la imagen la deja otro a mano en la carpeta:

         python3 scripts/prompts_registro.py vincular cin_intro <prompt_id> ruta/a/la.png

  python3 scripts/prompts_registro.py listar cin_intro

Fuentes de verdad:
    gdd/prompts.json    entidad -> lista de prompts (el historial)
    gdd/imagenes.json   imagen  -> prompt, herramienta, modelo, job, prompt_id
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import unicodedata
from datetime import date
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
PROMPTS = REPO / "gdd" / "prompts.json"
IMAGENES = REPO / "gdd" / "imagenes.json"
EMBED = REPO / "scripts" / "embed_prompt_metadata.py"

ESTADOS = ("pendiente", "generado", "descartado")
# Lo que describe CÓMO se generó. Se copia del prompt a cada imagen que sale de él.
CAMPOS_GEN = ("herramienta", "modelo", "parametros", "job", "costo")


def leer(p: Path, default):
    if not p.exists():
        return default
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return default


def guardar(p: Path, data) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def _slug(s: str) -> str:
    s = unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "_", s).strip("_")[:40] or "prompt"


def prompts_de(eid: str) -> list[dict]:
    """El historial de una entidad, el más nuevo primero."""
    lst = leer(PROMPTS, {}).get(eid) or []
    # Por fecha, y dentro del mismo día por orden de carga: así las versiones de una
    # misma jornada quedan en el orden en que se hicieron.
    orden = sorted(enumerate(lst), key=lambda x: (x[1].get("fecha", ""), x[0]), reverse=True)
    return [p for _, p in orden]


def nuevo(eid: str, prompt: str, herramienta: str, etiqueta: str = "", modelo: str = "",
          parametros: str = "", nota: str = "", estado: str = "pendiente",
          fecha: str = "", job: str = "", costo: str = "") -> dict:
    if estado not in ESTADOS:
        raise ValueError(f"estado inválido: {estado}. Válidos: {ESTADOS}")
    if not prompt.strip():
        raise ValueError("el prompt está vacío")
    reg = leer(PROMPTS, {})
    lst = reg.setdefault(eid, [])
    base = f"{eid}__{_slug(etiqueta or herramienta)}"
    pid, n = base, 2
    ids = {p["id"] for p in lst}
    while pid in ids:
        pid, n = f"{base}_{n}", n + 1
    ent = {"id": pid, "fecha": fecha or date.today().isoformat(), "etiqueta": etiqueta,
           "herramienta": herramienta, "modelo": modelo, "parametros": parametros,
           "prompt": prompt.strip(), "estado": estado, "nota": nota,
           "job": job, "costo": costo, "imagenes": []}
    lst.append({k: v for k, v in ent.items() if v != "" or k in ("imagenes", "prompt")})
    guardar(PROMPTS, reg)
    return lst[-1]


def buscar(eid: str, pid: str) -> dict | None:
    return next((p for p in leer(PROMPTS, {}).get(eid) or [] if p["id"] == pid), None)


def embeber(rel: str, prompt: str) -> bool:
    """El prompt viaja DENTRO del archivo (PNG/JPG), además del sidecar."""
    if not EMBED.exists() or not prompt.strip():
        return False
    try:
        r = subprocess.run([sys.executable, str(EMBED), "embed", str(REPO / rel),
                            "--prompt", prompt], capture_output=True, text=True, timeout=30)
        return r.returncode == 0
    except Exception:  # noqa: BLE001
        return False


def vincular(eid: str, pid: str, rel: str, origen: str = "") -> dict:
    """Ata una imagen a un prompt del historial: el prompt pasa a generado y la
    imagen hereda el texto y los datos de generación."""
    reg = leer(PROMPTS, {})
    p = next((x for x in reg.get(eid) or [] if x["id"] == pid), None)
    if p is None:
        raise KeyError(f"no existe el prompt {pid} en {eid}")
    if rel not in p.setdefault("imagenes", []):
        p["imagenes"].append(rel)
    if p.get("estado") == "pendiente":
        p["estado"] = "generado"
    guardar(PROMPTS, reg)

    im = leer(IMAGENES, {})
    e = im.setdefault(rel, {"comentarios": []})
    e.setdefault("fecha", p.get("fecha") or date.today().isoformat())
    if origen:
        e["origen"] = origen
    e["prompt"] = p["prompt"]
    e["prompt_origen"] = f"el historial de prompts ({p.get('etiqueta') or pid})"
    e["prompt_id"] = pid
    for c in CAMPOS_GEN:
        # el job de una imagen de Midjourney sale de su nombre y es propio de ella:
        # no se pisa con el del prompt
        if p.get(c) and not (c == "job" and e.get("job")):
            e[c] = p[c]
    guardar(IMAGENES, im)
    e["embebido"] = embeber(rel, p["prompt"])
    guardar(IMAGENES, im)
    return p


def imagen(eid: str, rel: str, prompt: str, herramienta: str, **kw) -> dict:
    """Caso MCP: el prompt ya se generó y la imagen ya está en disco."""
    if not (REPO / rel).exists():
        raise FileNotFoundError(rel)
    p = nuevo(eid, prompt, herramienta, estado="generado", **kw)
    return vincular(eid, p["id"], rel, origen=f"generada por MCP ({herramienta})")


def _git_add(*rutas: str) -> None:
    try:
        subprocess.run(["git", "add", "--", *[r for r in rutas if (REPO / r).exists()]],
                       capture_output=True, timeout=30, cwd=REPO)
    except Exception:  # noqa: BLE001
        pass


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)

    def comunes(s, con_estado=False):
        s.add_argument("eid")
        s.add_argument("--herramienta", required=True)
        s.add_argument("--modelo", default="")
        s.add_argument("--etiqueta", default="")
        s.add_argument("--parametros", default="")
        s.add_argument("--nota", default="")
        s.add_argument("--fecha", default="")
        s.add_argument("--job", default="")
        s.add_argument("--costo", default="")
        g = s.add_mutually_exclusive_group(required=True)
        g.add_argument("--prompt")
        g.add_argument("--prompt-file")
        if con_estado:
            s.add_argument("--estado", default="pendiente", choices=ESTADOS)

    s_nuevo = sub.add_parser("nuevo", help="prompt que se va a generar a mano")
    comunes(s_nuevo, con_estado=True)
    s_img = sub.add_parser("imagen", help="imagen ya generada (MCP) + su prompt")
    comunes(s_img)
    s_img.add_argument("ruta")
    s_vin = sub.add_parser("vincular", help="ata una imagen a un prompt existente")
    s_vin.add_argument("eid")
    s_vin.add_argument("prompt_id")
    s_vin.add_argument("ruta")
    s_lis = sub.add_parser("listar")
    s_lis.add_argument("eid")
    a = ap.parse_args()

    if a.cmd == "listar":
        for p in prompts_de(a.eid):
            print(f"{p['fecha']}  {p['estado']:<10} {p.get('herramienta',''):<12} "
                  f"{p.get('etiqueta','')}  [{p['id']}]  · {len(p.get('imagenes') or [])} img")
        return 0
    if a.cmd == "vincular":
        rel = str((REPO / a.ruta).resolve().relative_to(REPO)) if Path(a.ruta).is_absolute() else a.ruta
        vincular(a.eid, a.prompt_id, rel)
        _git_add(rel, rel + ".prompt.json", "gdd/prompts.json", "gdd/imagenes.json")
        print(f"✓ {rel} ← {a.prompt_id}")
        return 0

    prompt = a.prompt if a.prompt is not None else Path(a.prompt_file).read_text(encoding="utf-8")
    kw = dict(etiqueta=a.etiqueta, modelo=a.modelo, parametros=a.parametros, nota=a.nota,
              fecha=a.fecha, job=a.job, costo=a.costo)
    if a.cmd == "nuevo":
        p = nuevo(a.eid, prompt, a.herramienta, estado=a.estado, **kw)
        _git_add("gdd/prompts.json")
        print(f"✓ {p['estado']}: {p['id']}")
    else:
        rel = str(Path(a.ruta).resolve().relative_to(REPO)) if Path(a.ruta).is_absolute() else a.ruta
        p = imagen(a.eid, rel, prompt, a.herramienta, **kw)
        _git_add(rel, rel + ".prompt.json", "gdd/prompts.json", "gdd/imagenes.json")
        print(f"✓ generado: {p['id']} → {rel}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
