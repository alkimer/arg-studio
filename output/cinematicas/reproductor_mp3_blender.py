"""Agrega a la intro la toma del reproductor MP3 (grabación del autor, 2026-11-06).

Cristian abre el aparato, elige "I don't look back" de [MGO], le tira el rayo al parlante y Kelin Duma se calla: suena
una banda real. Es el gancho de "Bandas en el juego": las bandas locales de cualquier país pueden sonar en el juego.

2026-11-07 (autor): que no sea la última toma, así que va entre el intercomunicador (GP_5) y la camilla (GP_6): "Rock 'n'
roll never dies" sigue cerrando antes del póster. Y 3 s más de Kelin antes del hackeo (reproductor_mp3_v2.*): el arranque
de la grabación, con la miniatura de macOS tapada con un parche y estirado de 2,4 a 3 s.

Corre todo lo que venía después y baja la canción de Guasones debajo de la toma. Guarda en un .blend nuevo; no toca el
de origen. Los archivos ya tienen que estar en intro_media/gameplay/:

    Blender -b "<origen>.blend" --python reproductor_mp3_blender.py -- <destino>.blend
"""
import sys

import bpy
from bpy_extras import anim_utils

DESTINO = sys.argv[sys.argv.index("--") + 1]
INICIO = 4851            # termina GP_5, el intercomunicador
CANCION = "del olvido-guasones.mp3"
CANCION_BAJO = 0.05      # debajo de la toma
CANAL_IMAGEN, CANAL_SONIDO = 33, 34

sc = bpy.data.scenes["Edit"]
se = sc.sequence_editor
tiras = se.strips_all
ad = sc.animation_data
curvas = anim_utils.action_get_channelbag_for_slot(ad.action, ad.action_slot).fcurves


def correr_claves(c, desde, cuadros):
    for k in c.keyframe_points:
        if k.co[0] >= desde:
            k.co[0] += cuadros
            k.handle_left[0] += cuadros
            k.handle_right[0] += cuadros
    c.update()


# Se decide qué se corre antes de crear el clip, que también arranca en INICIO
corridas = [s for s in tiras if s.frame_final_start >= INICIO]

# El clip nuevo se crea primero en un canal libre para saber cuánto dura de verdad
clip = se.strips.new_movie("GP_7", "//intro_media/gameplay/reproductor_mp3_v2.mp4", 200, INICIO, fit_method="ORIGINAL")
LARGO = clip.frame_final_duration
FIN = INICIO + LARGO

# de la última a la primera, para que ninguna caiga encima de otra en el camino
for s in sorted(corridas, key=lambda s: -s.frame_final_start):
    s.frame_start += LARGO

# Las claves de las tiras corridas (fundidos del cartel, del póster…) las corre Blender solo al cambiar frame_start:
# correrlas acá otra vez las dejaba fuera de la tira y el póster salía invisible (2026-11-08).

clip.channel = CANAL_IMAGEN
sonido = se.strips.new_sound("GP_7.snd", "//intro_media/gameplay/reproductor_mp3_v2.wav", CANAL_SONIDO, INICIO)

# Guasones: venía en 0,13 por las voces del intercomunicador. Se corre lo que sigue y queda baja durante la toma.
c = curvas.find(f'sequence_editor.strips_all["{CANCION}"].volume')
correr_claves(c, INICIO, LARGO)
for f, v in [(INICIO + 4, CANCION_BAJO), (FIN - 10, CANCION_BAJO)]:
    c.keyframe_points.insert(f, v)
c.update()

sc.frame_end += LARGO
bpy.ops.wm.save_as_mainfile(filepath=DESTINO, copy=False)
print(f"@@OK clip {INICIO}-{FIN} ({LARGO} cuadros), sonido {sonido.frame_final_duration}, "
      f"GP_6 en {tiras['GP_6'].frame_final_start}, póster en {tiras['POSTER_final'].frame_final_start}, "
      f"fin {sc.frame_end} → {DESTINO}")
print("@@guasones", [(round(k.co[0]), round(k.co[1], 2)) for k in c.keyframe_points if 4600 <= k.co[0] <= FIN + 300])
