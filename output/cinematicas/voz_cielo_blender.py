"""Cristian dice "Heaven of premature deaths?" frente a la puerta del cielo.

Pone la voz (VOZ_CRISTIAN_cielo.wav: Gemini TTS "Orus" pasada por Seed-VC con la voz de CRISTIAN_01-05),
reemplaza el cartel en inglés por el subtítulo en español con el estilo de los diálogos de Cristian
y baja la música mientras habla. Se corre una sola vez, sobre "INTRO VERSION 2 - accidente y cielo.blend";
guarda en un archivo nuevo.
"""
import bpy
from bpy_extras import anim_utils

DESTINO = "/Users/marcoustarroz/Documents/BlenderProjects/INTRO VERSION 2 - voz cielo.blend"
VOZ = "/Users/marcoustarroz/Documents/BlenderProjects/intro_media/VOZ_CRISTIAN_cielo.wav"
VOZ_DESDE = 1712      # el cartel ya terminaba de aparecer en este cuadro
CANAL_VOZ = 115       # el mismo de VOZ_CRISTIAN_rocknroll
FUNDIDO = 6
MUSICA = {"del olvido-guasones.mp3": 0.15, "MUSICA_celestial": 0.3}   # volumen mientras habla
RECUPERA = 36         # cuadros para volver al volumen original

sc = bpy.data.scenes["Edit"]
se = sc.sequence_editor
tiras = se.strips_all
assert "VOZ_CRISTIAN_cielo" not in tiras, "ya se corrió"

voz = se.strips.new_sound("VOZ_CRISTIAN_cielo", VOZ, CANAL_VOZ, VOZ_DESDE)
voz.sound.filepath = bpy.path.relpath(VOZ)
fin_voz = voz.frame_final_end

ac = sc.animation_data.action
curvas = anim_utils.action_get_channelbag_for_slot(ac, sc.animation_data.action_slot).fcurves


def curva(tira, prop):
    return curvas.find(f'sequence_editor.strips_all["{tira}"].{prop}')


def borrar_claves(c, desde, hasta):
    # de atrás para adelante: borrar corre los índices de las que siguen
    for i in range(len(c.keyframe_points) - 1, -1, -1):
        if desde <= c.keyframe_points[i].co[0] <= hasta:
            c.keyframe_points.remove(c.keyframe_points[i])


# subtítulo: el cartel en español, con el estilo de SUB_ES_02_CRISTIAN y el tiempo de la voz
molde = tiras["SUB_ES_02_CRISTIAN"]
sub = tiras["CARTEL_ES_cielo"]
tiras["CARTEL_EN_cielo"].mute = True
sub.mute = False
sub.text = "CRISTIAN: ¿El cielo de las muertes prematuras?"
sub.color = molde.color
sub.wrap_width = molde.wrap_width
fin_sub = fin_voz + FUNDIDO
sub.frame_final_end = fin_sub
alfa = curva("CARTEL_ES_cielo", "blend_alpha")
borrar_claves(alfa, VOZ_DESDE + 1, 10 ** 6)
alfa.keyframe_points.insert(fin_voz, 1.0)
alfa.keyframe_points.insert(fin_sub, 0.0)
alfa.update()

# la música baja desde que ya está entrando y vuelve a su curva cuando él termina
for nombre, vol in MUSICA.items():
    c = curva(nombre, "volume")
    vuelta = fin_sub + RECUPERA
    original = c.evaluate(vuelta)
    borrar_claves(c, VOZ_DESDE - 7, vuelta)
    for f, v in ((VOZ_DESDE - 7, vol), (fin_sub, vol), (vuelta, original)):
        c.keyframe_points.insert(f, v)
    c.update()

bpy.ops.wm.save_as_mainfile(filepath=DESTINO, copy=False)
print(f"@@OK voz {VOZ_DESDE}-{fin_voz}, subtítulo hasta {fin_sub} → {DESTINO}")
