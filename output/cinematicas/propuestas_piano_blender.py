"""Otro piano roto y la música celestial, sobre "INTRO VERSION 2 - accidente".

Pedido del autor (2026-11-05): otro sonido del piano roto, más largo y menos seco, y una música celestial sutil al entrar
al cielo. Probó A, B y C y eligió C. El .blend de origen no se toca.

Si existe el archivo de la música, entra con el fundido a blanco y la canción queda baja hasta que termina el plano del
cartel, porque a volumen pleno la taparía. Si todavía no existe, la propuesta sale solo con el piano.

Uso (sin interfaz):
  Blender -b "INTRO VERSION 2 - accidente.blend" --python propuestas_piano_blender.py -- C
"""
import os
import sys

import bpy
from bpy_extras import anim_utils

ESCENA = "Edit"
MEDIA = "//intro_media/"
MUSICA = "del olvido-guasones.mp3"
GOLPE = 1459
PIANO_VOL = 0.72
PIANO_FIN = 190         # el autor pidió un golpe largo, no seco: la cola sigue debajo de la radio y se apaga antes del blanco

CELESTIAL = "MUSICA_celestial.mp3"
BLANCO = 1665           # empieza TRANS_blanco
CELESTIAL_VOL = 0.5
CELESTIAL_SALTEA = 120  # sus primeros 5 s casi no suenan: se saltean para que se oiga desde el blanco
CANCION_BAJA = 0.35
CANCION_SUBE = (1866, 1981)  # termina intro-5-cielo_b → termina intro-6

variante = sys.argv[sys.argv.index("--") + 1]
sc = bpy.data.scenes[ESCENA]
se = sc.sequence_editor
ad = sc.animation_data
fcurves = anim_utils.action_get_channelbag_for_slot(ad.action, ad.action_slot).fcurves


def claves(s, prop, pares):
    for f, v in pares:
        setattr(s, prop, v)
        s.keyframe_insert(prop, frame=f)


# el piano: se borra el golpe anterior con su curva y entra el nuevo, con el impacto justo en el corte a negro
for fc in [c for c in fcurves if '["SFX_piano_golpe"]' in c.data_path]:
    fcurves.remove(fc)
se.strips.remove(se.strips_all["SFX_piano_golpe"])
p = se.strips.new_sound("SFX_piano_golpe", f"{MEDIA}SFX_piano_roto_{variante}.mp3", 116, GOLPE)
p.frame_final_end = GOLPE + PIANO_FIN
claves(p, "volume", [(GOLPE, PIANO_VOL), (GOLPE + 150, PIANO_VOL), (GOLPE + PIANO_FIN, 0.0)])

# la música celestial
con_celestial = os.path.exists(bpy.path.abspath(MEDIA + CELESTIAL))
if con_celestial:
    c = se.strips.new_sound("MUSICA_celestial", MEDIA + CELESTIAL, 121, BLANCO - CELESTIAL_SALTEA)
    c.frame_final_start = BLANCO
    fin = min(c.frame_final_end, CANCION_SUBE[1])
    c.frame_final_end = fin
    claves(c, "volume", [(BLANCO, 0.0), (BLANCO + 40, CELESTIAL_VOL), (CANCION_SUBE[0], CELESTIAL_VOL), (fin, 0.0)])
    m = se.strips_all[MUSICA]
    claves(m, "volume", [(BLANCO + 40, CANCION_BAJA), (CANCION_SUBE[0], CANCION_BAJA), (CANCION_SUBE[1], 1.0)])

destino = os.path.join(os.path.dirname(bpy.data.filepath),
                       "INTRO VERSION 2 - accidente y cielo.blend" if con_celestial
                       else f"INTRO VERSION 2 - accidente piano {variante}.blend")
bpy.ops.wm.save_as_mainfile(filepath=destino)
print(f"@@OK piano {variante}, celestial: {con_celestial} → {destino}")
