"""Las voces de Cristian en el diálogo del BAR 27, en la escena "Edit".

Salen de Google Flow (prompt: cin_intro/video/voces_cristian_v2_flow_prompt.txt; solo se usó el
audio), cortadas una por frase en cin_intro/audio/voces_cristian/flow/CRISTIAN_0N.wav y copiadas a
intro_media, al lado del .blend. Van en inglés en las dos versiones del video (la de castellano lleva
subtítulos), así que no tienen versión por idioma.

Cada voz arranca donde arranca su subtítulo (los tiempos salen de LINEAS en subtitulos_blender.py),
cada una en su canal. Se puede correr las veces que haga falta: primero borra las de antes.
El audio de Flow de los clips en esos tramos lo silencia transiciones_blender.py.
"""
import ast
import os

import bpy

ESCENA = "Edit"
PREFIJO = "VOZ_CRISTIAN_"
MEDIA = os.path.expanduser("~/Documents/BlenderProjects/intro_media")
SUBTITULOS = os.path.expanduser("~/PycharmProjects/arg-studio/output/cinematicas/subtitulos_blender.py")
VOLUMEN = 1.4          # cortes normalizados a ≈ -21 LUFS; ×1,4 queda a la par de los músicos (×2)
ANTES = 0.10           # el corte trae 0,1 s antes de la primera sílaba: se adelanta eso
CANAL = 62             # canales propios, lejos de las placas (31-55) y los subtítulos (58-61)
# Qué grabación dice cada frase. Va por texto y no por orden: el 2026-10-11 salió "I remember now!"
# (CRISTIAN_01.wav) y, contando, todas las demás habrían quedado corridas una frase.
ARCHIVOS = {
    "What is this place?": "CRISTIAN_02.wav",
    "But… this place is falling apart.": "CRISTIAN_03.wav",
    "And what if I say no?": "CRISTIAN_04.wav",
    "Wait… weren't you left-handed?": "CRISTIAN_05.wav",
}

sc = bpy.data.scenes[ESCENA]
se = sc.sequence_editor
fps = sc.render.fps

for nombre in [s.name for s in se.strips if s.name.startswith(PREFIJO)]:
    se.strips.remove(se.strips[nombre])

arbol = ast.parse(open(SUBTITULOS).read())
lineas = next(ast.literal_eval(n.value) for n in arbol.body
              if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "LINEAS")
norma = lambda t: t.replace("-", "_").upper()
k = 0
for clip, a, b, quien, textos in lineas:
    if quien != "CRISTIAN":
        continue
    k += 1
    if textos.get("en") not in ARCHIVOS:
        print(f"⚠ no hay grabación para {textos.get('en')!r}: se saltea")
        continue
    archivo = os.path.join(MEDIA, ARCHIVOS[textos["en"]])
    c = next((x for x in se.strips_all if x.type == 'MOVIE' and norma(x.name).startswith(norma(clip))
              and not x.name[len(clip):len(clip) + 1].isdigit()), None)
    if c is None or not os.path.exists(archivo):
        print(f"⚠ falta {clip} o {archivo}: se saltea la voz {k}")
        continue
    ini = c.frame_final_start + round((a - ANTES) * fps)
    s = se.strips.new_sound(name=f"{PREFIJO}{k:02d}", filepath=bpy.path.relpath(archivo),
                            channel=CANAL + (k - 1) % 2, frame_start=ini)
    s.volume = VOLUMEN
    print(f"· {s.name}  {ini}-{s.frame_final_end}  ({clip} {a:.1f} s)  {textos['en']}")
