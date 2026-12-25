#!/usr/bin/env python3
"""Reconstruye revisiones verificables sin escribir sobre sus originales."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

import intro

PYTHON = "/opt/anaconda3/bin/python3"
REPO = intro.REPO
M = REPO / "output/intros/mashup/revisiones"
MANIFEST = M.parent / "continuidad/reproduccion.json"


def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def resolve(path):
    return (REPO / Path(path).expanduser()).resolve()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("revision", nargs="?", help="ID registrado; sin argumento se listan las recetas")
    ap.add_argument("--destino", type=Path, help="Directorio nuevo para los MP4 regenerados")
    ap.add_argument("--solo-verificar", action="store_true", help="Comprueba entradas y entregas existentes sin render")
    args = ap.parse_args()
    data = json.loads(MANIFEST.read_text())
    recipes = data["recetas"]
    if not args.revision:
        for name in recipes:
            print(name)
        return 0
    recipe = recipes[args.revision]
    for row in recipe["entradas"]:
        path = resolve(row["path"])
        if not path.is_file() or sha(path) != row["sha256"]:
            raise SystemExit(f"Falta o cambió un insumo: {path}")
    for f in recipe["salidas"]:
        p = resolve(f["path"])
        if not p.is_file() or sha(p) != f["sha256"]:
            raise SystemExit(f"Falta o cambió la entrega de referencia: {p}")
    print("Insumos y entregas verificados", flush=True)
    if args.solo_verificar:
        return 0
    if args.destino is None:
        ap.error("indicá --destino con una carpeta nueva")
    dest = args.destino.expanduser().resolve()
    # mkdir exclusiva para evitar cualquier sobrescritura, incluso por error.
    if dest.exists():
        raise SystemExit(f"El destino ya existe: {dest}")
    # La estructura hermana conserva Path(__file__).parents y rutas relativas.
    folder = resolve(recipe["carpeta"])
    with tempfile.TemporaryDirectory(prefix="repro-intro-", dir=folder.parent) as temp:
        work = Path(temp)
        for row in recipe["locales"]:
            source = resolve(row)
            target = work / source.relative_to(folder)
            target.parent.mkdir(parents=True, exist_ok=True)
            if source.suffix in (".py", ".sh"):
                shutil.copy2(source, target)
            else:
                target.symlink_to(source)
        for command in recipe["comandos"]:
            subprocess.run([PYTHON if x == "$PYTHON" else x for x in command], cwd=work, check=True)
        results = []
        for f in recipe["salidas"]:
            made = work / Path(f["path"]).name
            if not made.is_file():
                raise SystemExit(f"No se generó {made.name}")
            digest = sha(made)
            results.append((made, digest, digest == f["sha256"]))
        dest.mkdir(parents=True, exist_ok=False)
        for made, digest, equal in results:
            shutil.copy2(made, dest / made.name)
            print(f"{made.name} · {'IDÉNTICO' if equal else 'DIFIERE'} · SHA256 {digest}")
        if not all(equal for _, _, equal in results):
            print("La nueva salida se conserva para comparar. No reemplazar la referencia.")
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
