"""La placa #SAVETHEMUSIC dura EXTRA cuadros más, para que el corte a la primera escena caiga mejor
con la letra de la canción de fondo (del olvido-guasones, que arranca junto con la placa).

- La placa (EN y ES) se alarga EXTRA cuadros; su fundido de salida se corre con ella.
- La música que arranca con la placa (MUSICA_hasta_el_piano) NO se mueve: se alarga EXTRA al final
  para seguir empalmando con el golpe de piano.
- Todo lo que viene después de la placa (y la imagen de Gemini que está debajo) se corre EXTRA
  cuadros, con sus keyframes.

Uso (no toca el .blend de origen: guarda uno nuevo y exporta EN con subtítulos ES):
  Blender -b "<origen>.blend" --python savethemusic_largo_blender.py -- "<destino>.blend" "<video sin .mp4>"
"""
import os
import re
import sys

import bpy

EXTRA = 24  # 1 segundo a 24 fps
ESCENA = "Edit"
PLACAS = ("PLACA_EN_10_0_0", "PLACA_ES_10_0_0")
MUSICA = "MUSICA_hasta_el_piano"
DEBAJO = ("Gemini_Generated_Image_thvi1vthvi1vthvi.jpeg",)  # empieza antes del corte, va con lo de después
IDIOMA, SUBTITULOS = "en", "es"
PREFIJOS = ("PLACA_", "SUBPLACA_", "SUB_", "CARTEL_")

args = sys.argv[sys.argv.index("--") + 1:]
destino, video = args[0], (args[1] if len(args) > 1 else None)
sc = bpy.data.scenes[ESCENA]
strips = sc.sequence_editor.strips_all
corte = strips[PLACAS[0]].frame_final_end  # 936

fcurves = sc.animation_data.action.fcurves if hasattr(sc.animation_data.action, "fcurves") else [
    fc for l in sc.animation_data.action.layers for st in l.strips for cb in st.channelbags for fc in cb.fcurves]


def keys_de(nombre):
    return [fc for fc in fcurves if re.match(rf'sequence_editor\.strips_all\["{re.escape(nombre)}"\]', fc.data_path)]


def correr_keys(nombre, desde=None):
    for fc in keys_de(nombre):
        for k in fc.keyframe_points:
            if desde is None or k.co[0] >= desde:
                k.co[0] += EXTRA
                k.handle_left[0] += EXTRA
                k.handle_right[0] += EXTRA
        fc.update()


# 1) Correr todo lo posterior a la placa (de atrás para adelante, para no pisar tiras en el mismo canal).
#    Ojo: Blender a veces arrastra solo los keyframes de la tira que se mueve (y a veces no, como en los
#    efectos que siguen a su entrada). Para no correrlos dos veces, se anotan antes y después se dejan
#    en su cuadro original + EXTRA, en absoluto.
mover = [s for s in strips if s.frame_final_start >= corte or s.name in DEBAJO]
antes = {}
for s in mover:
    for fc in keys_de(s.name):
        antes[(fc.data_path, fc.array_index)] = [(k.co[0], k.handle_left[0], k.handle_right[0])
                                                 for k in fc.keyframe_points]
for s in sorted(mover, key=lambda s: -s.frame_final_start):
    if not getattr(s, "input_1", None):  # los efectos con entrada (blur) se mueven solos con ella
        s.frame_start += EXTRA
for fc in fcurves:
    orig = antes.get((fc.data_path, fc.array_index))
    if orig is None:
        continue
    for k, (x, hl, hr) in zip(fc.keyframe_points, orig):
        k.co[0], k.handle_left[0], k.handle_right[0] = x + EXTRA, hl + EXTRA, hr + EXTRA
    fc.update()

# 2) Alargar las placas y correr su fundido de salida
for n in PLACAS:
    strips[n].frame_final_end = corte + EXTRA
    correr_keys(n, desde=strips[n].frame_final_start + 10)

# 3) La música sigue sonando EXTRA cuadros más hasta el piano
strips[MUSICA].frame_final_end += EXTRA
sc.frame_end += EXTRA

# 4) Idioma: placas en inglés, subtítulos en castellano (misma lógica que idioma_blender.py)
sc["idioma"], sc["idioma_subtitulos"] = IDIOMA, SUBTITULOS
for s in strips:
    for p in PREFIJOS:
        if s.name.startswith(p) and s.name[len(p):len(p) + 3] in ("EN_", "ES_"):
            lengua = SUBTITULOS if p in ("SUB_", "SUBPLACA_") else IDIOMA
            s.mute = not s.name.startswith(f"{p}{lengua.upper()}_") or (p == "SUBPLACA_" and SUBTITULOS == IDIOMA)

print(f"Corridas {len(mover)} tiras +{EXTRA}; placa {strips[PLACAS[0]].frame_final_start}-"
      f"{strips[PLACAS[0]].frame_final_end}; música hasta {strips[MUSICA].frame_final_end}; fin {sc.frame_end}")
bpy.ops.wm.save_as_mainfile(filepath=destino, copy=False)
print("Guardado:", destino)

# 5) Exportar (si se pasó el nombre del video)
if not video:
    raise SystemExit(0)
import glob
sc.render.filepath = video + "_"
bpy.ops.render.render(animation=True, scene=ESCENA)
hecho = max(glob.glob(video + "_*.mp4"), key=os.path.getmtime)
os.replace(hecho, video + ".mp4")
print("Exportado:", video + ".mp4")
