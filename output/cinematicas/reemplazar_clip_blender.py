"""Reemplaza un clip del montaje de la intro por otro archivo, en el mismo lugar y canal.

Pone el clip nuevo (imagen y sonido) donde empezaba el viejo, copia su volumen y sus fundidos de
entrada y salida, y corre todo lo que venía después para que no quede hueco ni se pise (si el
nuevo dura distinto). El archivo viejo queda en intro_media, sin usar.

Uso: cambiar VIEJO y NUEVO y correrlo sobre el .blend abierto.
2026-11-03: intro-2.5 (la cocina, con "ANNONCES" mal escrito) → intro-2.5_kelin_tv.mp4 (5,97 s).
"""
import bpy

ESCENA = "Edit"
VIEJO = "intro-2.5.mp4"
NUEVO = "//intro_media/intro-2.5_kelin_tv.mp4"


def curvas(sc):
    from bpy_extras import anim_utils
    ad = sc.animation_data
    return anim_utils.action_get_channelbag_for_slot(ad.action, ad.action_slot).fcurves


def correr_curvas(sc, nombre, delta, desde=None):
    for fc in curvas(sc):
        if f'["{nombre}"]' in fc.data_path:
            for k in fc.keyframe_points:
                if desde is None or k.co[0] >= desde:
                    k.co[0] += delta
                    k.handle_left[0] += delta
                    k.handle_right[0] += delta
            fc.update()


sc = bpy.data.scenes[ESCENA]
se = sc.sequence_editor
m = se.strips[VIEJO]
snd = se.strips.get(VIEJO + ".001")
ini, fin, canal = m.frame_final_start, m.frame_final_end, m.channel

# los fundidos del viejo, medidos desde su principio y desde su final
alfa = []
for fc in curvas(sc):
    if fc.data_path == f'sequence_editor.strips_all["{VIEJO}"].blend_alpha':
        alfa = [(k.co[0] - ini if k.co[0] - ini < (fin - ini) / 2 else k.co[0] - fin, k.co[1])
                for k in fc.keyframe_points]
        curvas(sc).remove(fc)
        break
vol, canal_snd = (snd.volume, snd.channel) if snd else (0.0, None)
se.strips.remove(m)
if snd:
    se.strips.remove(snd)

nombre = bpy.path.basename(NUEVO)
n = se.strips.new_movie(nombre, NUEVO, canal, ini)
nuevo_fin = n.frame_final_end
delta = nuevo_fin - fin

# 1) todo lo que empezaba después del viejo, corrido (de atrás para adelante si se alarga)
for s in sorted(se.strips, key=lambda s: s.frame_final_start, reverse=delta > 0):
    if s.frame_final_start >= fin and getattr(s, "input_1", None) is None:
        s.frame_start += delta
for s in se.strips_all:
    if getattr(s, "input_1", None) is not None and s.frame_final_start >= nuevo_fin:
        correr_curvas(sc, s.name, delta)
# las tiras largas que ya sonaban (la música) tienen claves más adelante: también se corren
for s in se.strips_all:
    if s.frame_final_start < ini and s.frame_final_end > fin:
        correr_curvas(sc, s.name, delta, desde=fin)
for mk in sc.timeline_markers:
    if mk.frame >= fin:
        mk.frame += delta
sc.frame_end += delta

# 2) el sonido del clip nuevo y los fundidos
if canal_snd is not None:
    a = se.strips.new_sound(nombre + ".001", NUEVO, canal_snd, ini)
    a.frame_final_end = nuevo_fin
    a.volume = vol
for d, v in alfa:
    n.blend_alpha = v
    n.keyframe_insert("blend_alpha", frame=(ini + d) if d >= 0 else (nuevo_fin + d))

print(f"{VIEJO} → {nombre}: {ini}-{nuevo_fin} (antes {ini}-{fin}); lo de después se corrió {delta} cuadros.")
