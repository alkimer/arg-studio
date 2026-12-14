#!/usr/bin/env python3
"""Genera un video con AI/ML API por REST, sin MCP (para IAs que no tienen el servidor aimlapi).

La clave se lee de la variable AIMLAPI_KEY o del archivo .env de la raíz del repo (ignorado por git).
Nunca escribas la clave en este archivo ni en ningún otro que se suba al repo.

    python3 scripts/aimlapi_video.py \
        --modelo minimax/h3-lite \
        --imagen https://…/cris_idle_D_verde.png \
        --prompt-archivo /ruta/prompt.txt \
        --salida ~/Documents/BlenderProjects/cris_walk_media/cris_v2_talk_X_minimax.mp4

    python3 scripts/aimlapi_video.py --estado <generation_id> --salida …mp4   # retomar un trabajo ya lanzado

Por defecto: 768P, 6 s, ratio adaptive, primer y último cuadro = la misma imagen (vuelve a la pose quieta).
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

API = "https://api.aimlapi.com/v2/video/generations"
REPO = Path(__file__).resolve().parent.parent


def clave() -> str:
    k = os.environ.get("AIMLAPI_KEY", "").strip()
    env = REPO / ".env"
    if not k and env.exists():
        for linea in env.read_text().splitlines():
            if linea.startswith("AIMLAPI_KEY="):
                k = linea.split("=", 1)[1].strip().strip('"\'')
    if not k:
        sys.exit("Falta AIMLAPI_KEY (variable de entorno o línea AIMLAPI_KEY=… en .env). Se crea en https://aimlapi.com/app/keys")
    return k


def pedir(metodo: str, url: str, cuerpo: dict | None = None) -> dict:
    req = urllib.request.Request(url, method=metodo, data=json.dumps(cuerpo).encode() if cuerpo else None,
                                 headers={"Authorization": f"Bearer {clave()}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())


def buscar_url(o) -> str | None:
    """La URL del video, esté donde esté en la respuesta (video.url, output…)."""
    if isinstance(o, str) and o.startswith("http") and ".mp4" in o:
        return o
    if isinstance(o, dict):
        o = list(o.values())
    if isinstance(o, list):
        for v in o:
            if (u := buscar_url(v)):
                return u
    return None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--modelo", default="minimax/h3-lite")
    ap.add_argument("--prompt")
    ap.add_argument("--prompt-archivo")
    ap.add_argument("--imagen", help="URL pública de la imagen quieta (primer cuadro)")
    ap.add_argument("--ultima", help="URL del último cuadro; por defecto la misma que --imagen")
    ap.add_argument("--resolucion", default="768P")
    ap.add_argument("--duracion", type=int, default=6)
    ap.add_argument("--extra", default="{}", help='campos extra en JSON, p. ej. \'{"ratio":"adaptive"}\'')
    ap.add_argument("--estado", help="generation_id de un trabajo ya lanzado: solo consulta y descarga")
    ap.add_argument("--salida", required=True)
    a = ap.parse_args()

    gid = a.estado
    if not gid:
        prompt = a.prompt or Path(a.prompt_archivo).read_text().strip()
        cuerpo = {"model": a.modelo, "prompt": prompt, "duration": a.duracion, "resolution": a.resolucion, "ratio": "adaptive"}
        if a.imagen:
            cuerpo["image_url"] = a.imagen
            cuerpo["last_image_url"] = a.ultima or a.imagen
        cuerpo.update(json.loads(a.extra))
        r = pedir("POST", API, cuerpo)
        gid = r.get("id") or r.get("generation_id")
        print("lanzado:", json.dumps(r, ensure_ascii=False))
        print(f"GUARDÁ ESTE ID para retomar sin pagar de nuevo: {gid}")

    while True:
        r = pedir("GET", f"{API}?generation_id={gid}")
        st = str(r.get("status", "")).lower()
        print("estado:", st or json.dumps(r)[:200], flush=True)
        if st in ("completed", "complete", "succeeded", "success"):
            break
        if st in ("failed", "error", "cancelled"):
            sys.exit(json.dumps(r, ensure_ascii=False))
        time.sleep(20)

    url = buscar_url(r)
    if not url:
        sys.exit("Terminó pero no encontré la URL: " + json.dumps(r, ensure_ascii=False))
    salida = Path(a.salida).expanduser()
    salida.parent.mkdir(parents=True, exist_ok=True)
    urllib.request.urlretrieve(url, salida)
    print("video:", salida)


if __name__ == "__main__":
    main()
