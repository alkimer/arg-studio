"""Subtítulos del diálogo del BAR 27 (intro-9, intro-10, intro-11) y de las dos frases habladas de la
intro (intro-3, intro-7.2, solo en castellano) en la escena "Edit".

Cada línea se ubica por segundos dentro de su clip, así que si se mueve el clip, al volver a correr
el script los subtítulos lo siguen. Se puede correr las veces que haga falta: primero borra los de
una corrida anterior. Para sacarlos, QUITAR = True.

Convención: lo que dice Cristian (voz en off, la cámara es él) va con otra letra, en amarillo y con
"CRISTIAN:" adelante, para que no se mezcle con lo que dicen los músicos.
"""
import json

import bpy

ESCENA = "Edit"
QUITAR = False
IDIOMAS = ("en", "es")            # se crean los dos; el activo lo elige idioma_blender.py
CANAL = {"en": 58, "es": 59}      # un canal por idioma, lejos de las placas (31-55)
PREFIJO = "SUB_"
FADE = 3                          # cuadros de fundido de cada subtítulo
TAMANO = 46
Y = 0.075                         # altura del renglón sobre el borde de abajo (0 = abajo, 1 = arriba)
FUENTE = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
# Cristian habla en off (la cámara es él): para que no se confunda con los músicos, su subtítulo va
# con otra letra (la de las placas), en amarillo, y con su nombre adelante. Pedido del autor, 2026-10-08.
FUENTE_CRISTIAN = "/System/Library/Fonts/Supplemental/Chalkduster.ttf"
COLOR_CRISTIAN = (1.0, 0.85, 0.45, 1.0)
ETIQUETA_CRISTIAN = "CRISTIAN: "
# Los clips del diálogo van sin su audio: Flow les generó voces que no son las definitivas.
SILENCIAR_CLIPS = False   # 2026-10-09 (tarde): vuelven las voces de los músicos; transiciones_blender.py
                          # las sube y silencia las de Cristian

# Diálogo del BAR 27, versión "clásica" + el chiste del zurdo (2026-10-08). Cada clip se busca por
# el comienzo de su nombre ("CLIP_1" encuentra "CLIP_1_1080p_….mp4"). Las líneas de clips que todavía
# no están en el montaje se saltean; los tiempos de esos clips son provisorios hasta verlos.
# (clip, desde_seg, hasta_seg, quién, {"en": ..., "es": ...})
LINEAS = [
    # La intro, antes del BAR 27 (2026-10-11): solo en castellano, el video en inglés no los lleva.
    # Tiempos medidos en el audio de cada clip.
    ("intro-3", 1.0, 2.8, "POLICIA", {
        "es": "¡Eh, Cristian, cuidado!"}),                       # "Hey Christian, watch out!"
    # intro-7.2 tiene dos variantes, Poe o Gardel (2026-10-11, prueba del autor); la elige
    # alternativa_gardel_blender.py y cada línea sale solo con la suya ("variante")
    ("intro-7.2", 4.4, 8.8, "POE", {"variante": "poe",
        "es": "No creas nada de lo que oís, y solo la mitad de lo que ves."}),
    ("intro-7.2", 0.6, 8.8, "GARDEL", {"variante": "gardel",       # cantado, en castellano
        "en": "Even if the world forgets… tango never dies.",
        "es": "Aunque el mundo se olvide… el tango no muere jamás."}),
    # CLIP-1.2 (2026-10-09, 10 s): se mira las manos de 0,5 a 3 s, levanta la vista, y Janis habla de 4,7 a 9,5.
    # 2026-10-11: el autor sacó "I remember now!" / "¡Ahora me acuerdo!" (0,6-2,4 s); se mira las manos en silencio
    ("CLIP_1", 3.0, 4.5, "CRISTIAN", {
        "en": "What is this place?",
        "es": "¿Qué es este lugar?"}),
    ("CLIP_1", 4.7, 9.6, "JANIS", {
        "en": "Welcome to BAR 27. Home of the rockers who died at 27.",
        "es": "Bienvenido al BAR 27. Acá vivimos los rockeros que murieron a los 27."}),
    ("CLIP_2", 0.1, 2.5, "CRISTIAN", {          # CLIP-2.1 (2026-10-09): tiempos medidos en su audio
        "en": "But… this place is falling apart.",
        "es": "Pero… esto se cae a pedazos."}),
    ("CLIP_2", 2.8, 7.7, "MORRISON", {
        "en": "This bar lives on every rock song played down there. Since the Event, there's been none.",
        "es": "El bar vive de cada canción de rock que suena allá abajo. Desde el Evento, no suena ninguna."}),
    ("CLIP_2", 8.0, 9.95, "HENDRIX", {
        "en": "No songs, no royalties. We're broke.",   # 2026-10-09: reemplaza a la lamparita
        "es": "Sin canciones no hay regalías. Estamos fundidos."}),
    ("CLIP_3", 0.3, 6.4, "MORRISON", {
        "en": "We'll give you your life back. In return, give real music back to the world.",
        "es": "Te devolvemos la vida. A cambio, devolvele la música real al mundo."}),
    # La misión (2026-11-01, gdd/debates/2026-11-01_intro_clip_mision.md): CLIP_3 se corta en 6,4 s y
    # entran CLIP-M1 (el 3C, Hendrix) y CLIP-M2 (el 3D, Janis). Tiempos medidos en su audio.
    ("CLIP_M1", 1.2, 4.1, "HENDRIX", {
        "en": "Reunite your old rock band. Record a rock song.",
        "es": "Reuní a tu vieja banda de rock. Grabá una canción de rock."}),
    ("CLIP_M1", 4.4, 9.3, "HENDRIX", {
        "en": "Go to Kelin Duma's radio. You'll have to smash the antenna behind the Event… and play your song.",
        "es": "Andá a la radio de Kelin Duma. Vas a tener que romper la antena que causó el Evento… y pasar tu canción."}),
    ("CLIP_M2", 0.9, 3.7, "JANIS", {
        "en": "Then the whole world will remember real music again.",
        "es": "Y el mundo entero va a volver a recordar la música real."}),
    ("CLIP_M2", 3.9, 9.7, "JANIS", {
        "en": "And don't panic, sugar: you'll wake up in a morgue. Map, MP3, instructions included.",
        "es": "Y no te asustes, corazón: te vas a despertar en una morgue. Mapa, MP3 e instrucciones incluidos."}),
    # CLIP_NO: la cola de CLIP_3 (6,4-8 s), los tres callados esperando; ahí pregunta Cristian
    ("CLIP_NO", 0.1, 1.55, "CRISTIAN", {
        "en": "And what if I say no?",
        "es": "¿Y si digo que no?"}),
    ("CLIP_4", 0.5, 3.7, "HENDRIX", {
        "en": "There's a heaven for office workers. You'll love it.",
        "es": "Hay un cielo para oficinistas. Te va a encantar."}),
    ("CLIP_4", 4.1, 6.1, "CRISTIAN", {
        "en": "Wait… weren't you left-handed?",
        "es": "¿Pero vos no eras zurdo?"}),
]

def curvas(sc):
    ad = sc.animation_data
    if not (ad and ad.action):
        return None
    if hasattr(ad.action, "fcurves"):
        return ad.action.fcurves
    from bpy_extras import anim_utils
    cb = anim_utils.action_get_channelbag_for_slot(ad.action, ad.action_slot)
    return cb.fcurves if cb else None


def fuente(path):
    for f in bpy.data.fonts:
        if bpy.path.abspath(f.filepath) == path:
            return f
    return bpy.data.fonts.load(path)


def canal_libre(se, desde, hasta, preferido):
    for c in [preferido] + list(range(60, 128)):
        if all(s.channel != c or s.frame_final_end <= desde or s.frame_final_start >= hasta
               for s in se.strips_all):
            return c
    raise SystemExit("No hay canal libre para los subtítulos")


def quitar(sc):
    se = sc.sequence_editor
    for nombre in [s.name for s in se.strips if s.name.startswith(PREFIJO)]:
        s = se.strips.get(nombre)
        if s is not None:
            se.strips.remove(s)
    fcs = curvas(sc)
    for fc in list(fcs or []):
        if f'["{PREFIJO}' in fc.data_path:
            fcs.remove(fc)


def poner(sc):
    se = sc.sequence_editor
    fps = sc.render.fps
    hechos = []
    activo = sc.get("idioma", "en")
    for idioma in IDIOMAS:
        for k, (clip, a, b, quien, textos) in enumerate(LINEAS, 1):
            if idioma not in textos:          # línea que ese idioma no subtitula
                continue
            if textos.get("variante", sc.get("variante_7_2", "poe")) != sc.get("variante_7_2", "poe"):
                continue                      # la otra variante del clip
            norma = lambda t: t.replace("-", "_").upper()     # CLIP_4_…, CLIP-4_…, CLIP_4-…: lo mismo
            c = se.strips_all.get(clip) or next(
                (x for x in se.strips_all if x.type == 'MOVIE' and norma(x.name).startswith(norma(clip))
                 and not x.name[len(clip):len(clip) + 1].isdigit()), None)
            if c is None:
                hechos.append(f"⚠ no está {clip}: se salteó la línea de {quien}")
                continue
            ini = c.frame_final_start + round(a * fps)
            fin = c.frame_final_start + round(b * fps)
            t = se.strips.new_effect(name=f"{PREFIJO}{idioma.upper()}_{k:02d}_{quien}", type='TEXT',
                                     channel=canal_libre(se, ini, fin, CANAL[idioma]),
                                     frame_start=ini, length=fin - ini)
            es_cristian = quien == "CRISTIAN"
            t.text = (ETIQUETA_CRISTIAN if es_cristian else "") + textos[idioma]
            t.font = fuente(FUENTE_CRISTIAN if es_cristian else FUENTE)
            t.font_size = TAMANO
            t.color = COLOR_CRISTIAN if es_cristian else (1, 1, 1, 1)
            t.use_outline = True
            t.outline_color = (0, 0, 0, 1)
            t.outline_width = 0.06
            t.use_shadow = True
            t.shadow_color = (0, 0, 0, 0.6)
            t.location = (0.5, Y)
            t.alignment_x = 'CENTER'
            t.anchor_x = 'CENTER'
            t.anchor_y = 'BOTTOM'
            t.wrap_width = 0.85
            t.blend_type = 'ALPHA_OVER'
            for f, v in ((ini, 0.0), (ini + FADE, 1.0), (fin - FADE, 1.0), (fin, 0.0)):
                t.blend_alpha = v
                t.keyframe_insert("blend_alpha", frame=f)
            t.mute = idioma != activo
            if idioma == activo:
                hechos.append(f"{quien:9} {ini}-{fin}  {t.text}")
    if SILENCIAR_CLIPS:
        clips = {c for c, *_ in LINEAS}
        for x in se.strips_all:
            if x.type == 'SOUND' and any(x.name.replace("-", "_").upper().startswith(c.replace("-", "_").upper())
                                         for c in clips):
                x.mute = True
                hechos.append(f"audio silenciado: {x.name}")
    return hechos

sc = bpy.data.scenes[ESCENA]
quitar(sc)
if QUITAR:
    print("Subtítulos quitados.")
else:
    for h in poner(sc):
        print("·", h)
