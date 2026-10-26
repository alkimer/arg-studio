"""Elige el idioma del video de la intro: deja activas las placas y los subtítulos de ese idioma
y silencia los del otro. El montaje, el desmayo, las transiciones y la música son los mismos.

IDIOMA = "en" o "es". SUBTITULOS = idioma de los subtítulos (None: el mismo de IDIOMA). Si no es el
de IDIOMA, las placas también llevan abajo su traducción (SUBPLACA_…, de subtitulos_placas_blender.py).
Si EXPORTAR = True, además exporta el video a Descargas con el sufijo del
idioma (…_EN.mp4 / …_ES.mp4).
"""
import os

import bpy

ESCENA = "Edit"
IDIOMA = "es"
SUBTITULOS = None
EXPORTAR = False
NOMBRE = os.path.expanduser("~/Downloads/ARG intro completa")
PREFIJOS = ("PLACA_", "SUBPLACA_", "SUB_", "CARTEL_")

sc = bpy.data.scenes[ESCENA]
SUBTITULOS = SUBTITULOS or IDIOMA
sc["idioma"] = IDIOMA
sc["idioma_subtitulos"] = SUBTITULOS
activas = silenciadas = 0
for s in sc.sequence_editor.strips_all:
    for p in PREFIJOS:
        if s.name.startswith(p) and s.name[len(p):len(p) + 3] in ("EN_", "ES_"):
            lengua = SUBTITULOS if p in ("SUB_", "SUBPLACA_") else IDIOMA
            s.mute = not s.name.startswith(f"{p}{lengua.upper()}_") \
                or (p == "SUBPLACA_" and SUBTITULOS == IDIOMA)
            activas += not s.mute
            silenciadas += s.mute
print(f"Idioma: {IDIOMA}, subtítulos: {SUBTITULOS} · {activas} tiras activas, {silenciadas} silenciadas")
if EXPORTAR:
    import glob
    base = f"{NOMBRE}_{IDIOMA.upper()}" + (f"_sub{SUBTITULOS.upper()}" if SUBTITULOS != IDIOMA else "")
    sc.render.filepath = base + "_"
    bpy.ops.render.render(animation=True, scene=ESCENA)
    # Blender le agrega el rango de cuadros al nombre ("_0000-3640"): se lo sacamos
    hecho = max(glob.glob(base + "_*.mp4"), key=os.path.getmtime)
    os.replace(hecho, base + ".mp4")
    print("Exportado:", base + ".mp4")
