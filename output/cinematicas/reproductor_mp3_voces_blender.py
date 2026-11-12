"""Las dos líneas de Cristian sobre la toma del reproductor MP3 (aprobadas por el autor, 2026-11-07: A1 y B2).

A1 cae con el aparato abierto, que tapa a Cristian: el cartel va abajo, debajo del aparato, y no arriba de su cabeza.
2026-11-07: tomas nuevas (al autor no le gustó la expresión), con la toma 3 s más larga y
antes de la camilla. B2 va a lo LucasArts arriba de Cristian, con la banda sonando más baja mientras habla. Voces: Gemini TTS "Orus" +
Seed-VC con la referencia de Cristian. Se corre sobre el .blend de reproductor_mp3_blender.py y guarda en uno nuevo:

    Blender -b "<origen>.blend" --python reproductor_mp3_voces_blender.py -- <destino>.blend
"""
import sys

import bpy

DESTINO = sys.argv[sys.argv.index("--") + 1]
MEDIA = "//intro_media/gameplay/"
FUNDIDO = 3
BANDA_BAJO = 0.4
# (nombre, cuadro, wav, inglés, castellano, (x, y, tamaño, ancho) del cartel, (y, tamaño) del subtítulo)
LINEAS = [
    ("MP3_A", 4931, "VOZ_CRISTIAN_mp3_a_v2.wav",
     "Twenty-four hours of Kelin Duma. And they say I'm the one who died.",
     "CRISTIAN: Veinticuatro horas de Kelin Duma. Y dicen que el muerto soy yo.",
     (0.5, 0.085, 44, 0.95), (0.02, 38)),
    ("MP3_B", 5139, "VOZ_CRISTIAN_mp3_b_v2.wav",
     "Every speaker I free pumps up the VU meter. Finally, good taste pays.",
     "CRISTIAN: Cada parlante que libero le sube al vúmetro. Por fin el buen gusto paga.",
     (0.42, 0.70, 54, 0.5), (0.075, 46)),
]
CANAL_VOZ, CANAL_CARTEL, CANAL_SUB = 115, 35, 59

sc = bpy.data.scenes["Edit"]
se = sc.sequence_editor
tiras = se.strips_all
ESTILO = ("font", "color", "use_outline", "outline_color", "outline_width", "use_shadow", "shadow_color",
          "alignment_x", "anchor_x", "anchor_y", "use_box", "blend_type")


def texto(nombre, canal, ini, fin, contenido, modelo, x, y, tamano, ancho):
    t = se.strips.new_effect(nombre, "TEXT", canal, ini, length=fin - ini)
    for p in ESTILO:
        setattr(t, p, getattr(tiras[modelo], p))
    t.text, t.font_size, t.location, t.wrap_width = contenido, tamano, (x, y), ancho
    for f, v in [(ini, 0.0), (ini + FUNDIDO, 1.0), (fin - FUNDIDO, 1.0), (fin, 0.0)]:
        t.blend_alpha = v
        t.keyframe_insert("blend_alpha", frame=f)
    return t


for nombre, ini, wav, en, es, (x, y, tam, ancho), (ys, tams) in LINEAS:
    voz = se.strips.new_sound(f"VOZ_CRISTIAN_{nombre}", MEDIA + wav, CANAL_VOZ, ini)
    fin = voz.frame_final_end + 4
    texto(f"CARTEL_EN_{nombre}", CANAL_CARTEL, ini, fin, en, "CARTEL_EN_GP_6", x, y, tam, ancho)
    texto(f"SUB_ES_{nombre}", CANAL_SUB, ini, fin, es, "SUB_ES_GP_6", 0.5, ys, tams, 0.9)
    print(f"@@ {nombre} {ini}-{fin}")
    if nombre == "MP3_B":
        banda = tiras["GP_7.snd"]
        for f, v in [(ini - 10, 1.0), (ini, BANDA_BAJO), (voz.frame_final_end, BANDA_BAJO),
                     (voz.frame_final_end + 8, 1.0)]:
            banda.volume = v
            banda.keyframe_insert("volume", frame=f)

bpy.ops.wm.save_as_mainfile(filepath=DESTINO, copy=False)
print(f"@@OK → {DESTINO}")
