"""El accidente del piano y el parpadeo de CLIP-M1 → CLIP-M2, sobre la intro v2 "placas al beat".

Pedido del autor (2026-11-04):
1. Después de "...and play your song" (Hendrix), CLIP-M1 → CLIP-M2 se veía cortado: lleva el mismo parpadeo corto
   que CLIP_2 → CLIP_3 y CLIP_3 → CLIP-M1 (transiciones_blender.py): cierra en 4 cuadros, 2 en negro, abre en 5.
   El sonido no se toca: el diálogo sigue de corrido.
2. Cuando el piano lo choca (el final de intro-4): ruido fuerte y corte a negro. En el negro, sirenas de ambulancia
   y un policía por radio que avisa del accidente y de una persona muerta. Después, la entrada al cielo, como estaba.

Todo lo que empieza desde el TRANS_blanco se corre EXTRA cuadros, con sus claves. La canción se parte: termina seca en
el golpe y retoma en el mismo punto donde estaba, así lo de después sigue sincronizado como antes.

Uso (sin interfaz; no toca el .blend de origen):
  Blender -b "INTRO VERSION 2 - placas al beat.blend" --python accidente_piano_blender.py
"""
import os

import bpy
from bpy_extras import anim_utils

ESCENA = "Edit"
SALIDA = "INTRO VERSION 2 - accidente.blend"
MEDIA = "//intro_media/"
MUSICA = "del olvido-guasones.mp3"

GOLPE = 1459        # intro-4 trae sus últimos 4 cuadros en negro: acá se apaga la imagen y el piano llega a la espalda
BLANCO = 1485       # donde empezaba TRANS_blanco, la entrada al cielo
EXTRA = 180         # cuadros de negro que se agregan (7,5 s)
FUNDIDO_MUSICA = 40
PICO_PIANO = 14     # cuadros de piano_crash_1.mp3 antes de su impacto (0,60 s)
VOZ_DESDE = 66      # la radio entra 2,75 s después del golpe

TEXTO_EN = "POLICE (radio): Dispatch, Unit Twelve. There's been an accident. We've got one person dead at the scene."
TEXTO_ES = "POLICÍA (por radio): Central, Unidad Doce. Hubo un accidente. Tenemos una persona muerta en el lugar."
ESTILO_SUB = ("font", "font_size", "color", "use_outline", "outline_color", "outline_width", "use_shadow",
              "shadow_color", "location", "wrap_width", "alignment_x", "anchor_x", "anchor_y", "use_box", "blend_type")


def curvas(sc):
    ad = sc.animation_data
    return anim_utils.action_get_channelbag_for_slot(ad.action, ad.action_slot).fcurves


def correr_curvas(sc, nombre, delta):
    for fc in curvas(sc):
        if f'["{nombre}"]' in fc.data_path:
            for k in fc.keyframe_points:
                k.co[0] += delta
                k.handle_left[0] += delta
                k.handle_right[0] += delta
            fc.update()


def claves(s, prop, pares):
    for f, v in pares:
        setattr(s, prop, v)
        s.keyframe_insert(prop, frame=f)


def sonido(se, nombre, archivo, canal, desde, recorte, fin, vol, pares=None):
    s = se.strips.new_sound(nombre, MEDIA + archivo, canal, desde - recorte)
    s.frame_final_start = desde
    s.frame_final_end = fin
    s.volume = vol
    if pares:
        claves(s, "volume", pares)
    return s


sc = bpy.data.scenes[ESCENA]
se = sc.sequence_editor
m = se.strips_all[MUSICA]

# 1) todo lo que viene después del golpe, corrido (de atrás para adelante, para que nada se pise)
mover = [s for s in se.strips if s.frame_final_start >= BLANCO and s.name != MUSICA]
for s in sorted(mover, key=lambda s: s.frame_final_start, reverse=True):
    if getattr(s, "input_1", None) is None:
        s.frame_start += EXTRA
# Blender corre solo las claves de la tira a la que se le cambia frame_start; los efectos con entrada (los blur) siguen
# a su entrada sin que nadie les toque frame_start, así que sus claves van a mano.
for s in se.strips_all:
    if getattr(s, "input_1", None) is not None and s.frame_final_start >= BLANCO + EXTRA:
        correr_curvas(sc, s.name, EXTRA)
for mk in sc.timeline_markers:
    if mk.frame >= BLANCO:
        mk.frame += EXTRA
sc.frame_end += EXTRA

# 2) la canción: se parte en el golpe y retoma donde estaba (el tramo largo conserva nombre y curva de volumen)
m.frame_start += EXTRA
m.frame_final_start = BLANCO + EXTRA
claves(m, "volume", [(BLANCO + EXTRA, 0.0), (BLANCO + EXTRA + FUNDIDO_MUSICA, 1.0)])
antes = se.strips.new_sound("MUSICA_hasta_el_piano", m.sound.filepath, m.channel, 808)
antes.frame_final_end = GOLPE
antes.volume = 1.0

# 3) el golpe, las sirenas y la radio, sobre el negro
fin_negro = BLANCO + EXTRA
sonido(se, "SFX_piano_golpe", "v2_apertura/piano_crash_1.mp3", 116, GOLPE, PICO_PIANO, GOLPE + 72, 0.72,
       [(GOLPE, 0.72), (GOLPE + 45, 0.72), (GOLPE + 72, 0.0)])
sonido(se, "SFX_piano_grave", "v2_apertura/sub_drop_2.mp3", 117, GOLPE, 0, GOLPE + 40, 0.25)
voz = se.strips.new_sound("VOZ_POLICIA_radio", MEDIA + "VOZ_POLICIA_radio.wav", 120, GOLPE + VOZ_DESDE)
voz.volume = 1.8
v0, v1 = voz.frame_final_start, voz.frame_final_end
# las sirenas crecen, bajan debajo de la radio y se van mientras entra el cielo
sonido(se, "SFX_sirena_yelp", "SFX_sirena_ambulancia_yelp.mp3", 118, GOLPE + 8, 0, fin_negro + 28, 0.5,
       [(GOLPE + 8, 0.5), (v0 - 6, 1.0), (v0 + 6, 0.3), (v1 - 6, 0.3), (v1 + 8, 0.8), (fin_negro + 28, 0.0)])
sonido(se, "SFX_sirena_wail", "SFX_sirena_ambulancia_wail.mp3", 119, GOLPE + 20, 0, fin_negro + 28, 0.8,
       [(GOLPE + 20, 0.8), (v0 - 6, 0.8), (v0 + 6, 0.15), (v1 - 6, 0.15), (v1 + 8, 0.7), (fin_negro + 28, 0.0)])

# 4) el subtítulo de la radio, con el mismo estilo que los del bar (se alternan con idioma_blender.py)
for nombre, modelo, canal, texto in (("SUB_EN_POLICIA_radio", "SUB_EN_M1a_HENDRIX", 58, TEXTO_EN),
                                     ("SUB_ES_POLICIA_radio", "SUB_ES_M1a_HENDRIX", 59, TEXTO_ES)):
    mod = se.strips_all[modelo]
    t = se.strips.new_effect(name=nombre, type='TEXT', channel=canal, frame_start=v0, length=v1 - v0 + 4)
    t.text = texto
    for a in ESTILO_SUB:
        if hasattr(mod, a):
            v = getattr(mod, a)
            setattr(t, a, v if a == "font" or isinstance(v, (int, float, str, bool)) else tuple(v))
    t.mute = mod.mute
    fin = t.frame_final_end
    claves(t, "blend_alpha", [(v0, 0.0), (v0 + 3, 1.0), (fin - 3, 1.0), (fin, 0.0)])

# 5) CLIP-M1 → CLIP-M2: el parpadeo corto
m1, m2 = se.strips_all["CLIP-M1_3C_1080p.mp4"], se.strips_all["CLIP-M2_3D_1080p.mp4"]
c = m2.frame_final_start
claves(m1, "blend_alpha", [(c - 4, 1.0), (c, 0.0)])
claves(m2, "blend_alpha", [(c, 0.0), (c + 2, 0.0), (c + 7, 1.0)])

destino = os.path.join(os.path.dirname(bpy.data.filepath), SALIDA)
bpy.ops.wm.save_as_mainfile(filepath=destino)
print(f"@@OK golpe {GOLPE}, voz {v0}-{v1}, cielo {fin_negro}, parpadeo en {c}, fin {sc.frame_end} → {destino}")
