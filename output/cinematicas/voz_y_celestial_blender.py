"""Pone la toma elegida de "Heaven of premature deaths?" y hace que la música celestial se escuche.

La celestial sonaba unos 10 dB debajo de la canción. Ahora suena a la par mientras Cristian habla y se apaga antes
de que termine el plano de la puerta (pedido del autor: que no dure tanto). La canción baja poco ahí y en el clip
de Gardel (pedido del autor: que no baje tanto), y sigue su curva hasta quedar a pleno al final de `intro-6`.

Se corre sobre un .blend que ya tenga la tira VOZ_CRISTIAN_cielo y guarda en el archivo que se le indica:

    Blender -b "<origen>.blend" --python voz_y_celestial_blender.py -- <toma.wav> <destino>.blend
"""
import sys

import bpy
from bpy_extras import anim_utils

TOMA, DESTINO = sys.argv[sys.argv.index("--") + 1:][:2]
ENTRA, SE_VA = 1665, 1981    # fundido a blanco → fin de intro-6
PLENO = 1705                 # la música ya entró
FIN_PUERTA = 1866            # termina el plano: la celestial ya se fue
FADE_DESDE = 1800            # arranca el fade, apenas termina el subtítulo
FUNDIDO = 6
CELESTIAL = 0.8              # mientras habla
CANCION = (0.25, 0.35, 1.0)  # mientras habla, al terminar el plano, a pleno
TANGO = (2184, 2388, 2418, 2442)   # claves de la canción debajo del clip de Gardel (estaban en 0,1 y 0,13)
CANCION_TANGO = 0.25

sc = bpy.data.scenes["Edit"]
se = sc.sequence_editor
tiras = se.strips_all
ac = sc.animation_data.action
curvas = anim_utils.action_get_channelbag_for_slot(ac, sc.animation_data.action_slot).fcurves


def curva(tira, prop):
    return curvas.find(f'sequence_editor.strips_all["{tira}"].{prop}')


def reescribir(c, desde, hasta, claves):
    # de atrás para adelante: borrar corre los índices de las que siguen
    for i in range(len(c.keyframe_points) - 1, -1, -1):
        if desde <= c.keyframe_points[i].co[0] <= hasta:
            c.keyframe_points.remove(c.keyframe_points[i])
    for f, v in claves:
        c.keyframe_points.insert(f, v)
    c.update()


vieja = tiras["VOZ_CRISTIAN_cielo"]
canal, ini = vieja.channel, vieja.frame_final_start
se.strips.remove(vieja)
voz = se.strips.new_sound("VOZ_CRISTIAN_cielo", TOMA, canal, ini)
voz.sound.filepath = bpy.path.relpath(TOMA)
fin_voz = voz.frame_final_end
fin_sub = fin_voz + FUNDIDO
assert fin_sub <= FADE_DESDE, f"la toma es demasiado larga: {fin_voz}"

sub = tiras["CARTEL_ES_cielo"]
sub.frame_final_end = fin_sub
reescribir(curva("CARTEL_ES_cielo", "blend_alpha"), ini + 1, 10 ** 6, [(fin_voz, 1.0), (fin_sub, 0.0)])

reescribir(curva("MUSICA_celestial", "volume"), ENTRA, SE_VA, [
    (ENTRA, 0.0), (PLENO, CELESTIAL), (FADE_DESDE, CELESTIAL), (FIN_PUERTA, 0.0)])
tiras["MUSICA_celestial"].frame_final_end = FIN_PUERTA
reescribir(curva("del olvido-guasones.mp3", "volume"), ENTRA, SE_VA, [
    (ENTRA, 0.0), (PLENO, CANCION[0]), (FADE_DESDE, CANCION[0]),
    (FIN_PUERTA, CANCION[1]), (SE_VA, CANCION[2])])
reescribir(curva("del olvido-guasones.mp3", "volume"), TANGO[0], TANGO[-1], [(f, CANCION_TANGO) for f in TANGO])

bpy.ops.wm.save_as_mainfile(filepath=DESTINO, copy=False)
print(f"@@OK voz {ini}-{fin_voz}, subtítulo hasta {fin_sub} → {DESTINO}")
