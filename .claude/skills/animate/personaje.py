"""Lista personajes vigentes o localiza su material desde cualquier directorio."""
import argparse
import json
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ALIAS = {"pincho": "npc_papa_cristian", "cristian": "npc_tocho", "wipi": "npc_wip"}


def normalizar(texto):
    return unicodedata.normalize("NFKD", texto.casefold()).encode("ascii", "ignore").decode().strip()


def leer(ruta):
    return json.loads((ROOT / ruta).read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("nombre", nargs="*")
    consulta = normalizar(" ".join(parser.parse_args().nombre))
    personajes = leer("gdd/entidades.json")["personajes"]
    if not consulta:
        for clave, ficha in personajes.items():
            if ficha.get("estado") == "aprobado":
                print(clave, ficha["nombre"])
        return
    exacto = ALIAS.get(consulta, consulta)
    candidatos = [exacto] if exacto in personajes else [
        clave for clave, ficha in personajes.items()
        if consulta in normalizar(clave + " " + ficha["nombre"])
    ]
    if len(candidatos) != 1:
        print("Coincidencias:", ", ".join(candidatos) or "ninguna")
        return
    clave = candidatos[0]
    print(clave, personajes[clave]["nombre"], personajes[clave]["estado"])
    ficha = Path("gdd/personajes") / (clave + ".md")
    print("Ficha:", ficha if (ROOT / ficha).is_file() else "buscar por id en gdd/personajes/")
    carpetas = [ROOT / "output/personajes" / clave]
    if clave == "npc_tocho":
        carpetas.append(ROOT / "output/personajes/cristian")
    for carpeta in carpetas:
        if not carpeta.is_dir():
            continue
        print("Material:", carpeta.relative_to(ROOT))
        for base in (carpeta, carpeta / "referencias"):
            if base.is_dir():
                for archivo in sorted(base.iterdir()):
                    if archivo.suffix.lower() in {".md", ".png", ".jpg", ".jpeg", ".webp"}:
                        print(archivo.relative_to(ROOT))
    registro = leer("gdd/animaciones.json")
    for ruta, datos in registro.items():
        if any((ROOT / ruta).is_relative_to(carpeta) for carpeta in carpetas) and ruta.endswith("_sheet.png"):
            print(datos.get("animacion"), datos.get("direccion"), ruta)


if __name__ == "__main__":
    main()
