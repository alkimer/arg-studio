"""Intro versión 2, apertura 3 "Placas al beat y caída" (gdd/debates/2026-11-02_intro_v2_tres_aperturas.md).

Corre sobre la versión 2 de placas_v2_kelin_blender.py (no sobre la apertura 1). Placas cortas en
mayúscula, cortadas en el beat del reggaetón de Kelin; el reggaetón se traba ("Ke-lin, Ke-lin,
Ke-ke-ke…"), frena como una cinta, silencio con un reloj, "Today, Cristian is going to die." y
#SAVETHEMUSIC con Guasones. Desde ahí todo igual que antes (corrido para atrás).

kelin_p3.wav lo armó Claude: la canción hasta los 17,4 s de la canción, el "Ke-lin" trabado y la cinta que frena.
Efectos de Freesound, CC0. Se corre una sola vez.
"""
import bpy

ESCENA = "Edit"
AUD = "/Users/marcoustarroz/Documents/BlenderProjects/intro_media/v2_apertura/"
FUENTE = "/System/Library/Fonts/Supplemental/Chalkduster.ttf"
HUESO = (0.894, 0.863, 0.784, 1.0)
GRANDE = 110
VIEJO_HASHTAG = 840
HASHTAG = 712            # 2026-11-03 (autor): 1,5 s de negro en silencio después del último tic
TRABA = 490             # 20,4 s: arranca la traba
FRENO = 564             # 23,5 s: la cinta frena
SILENCIO = 581
FIN_HASHTAG = 840       # 2026-11-03 (autor): #SAVETHEMUSIC hasta los 35 s, y ahí entra la mañana
FIN_TODAY = 660
VIEJA_MANANA = 1055     # donde entraba intro-1 antes de correr nada

# (desde, hasta, [(texto, aparece)], tamaño, glitch)
# Texto del autor (2026-11-03), pasado a golpes: "Un Evento desconocido hizo que el mundo olvide la
# música real. Ahora solo se escucha un único "artista" 24/7 en cada radio, en la TV, en internet:
# KELIN DUMA. Cristian tuvo una banda de rock, pero el Evento lo hizo olvidarla también. Hoy va a
# morir, para recordar."
# (desde, hasta, [(texto, aparece)], tamaño, glitch)
# 2026-11-03 (autor), aplicado a mano sobre el .blend: la fecha en la primera placa (+1 s, todo lo de
# después se corrió 24 cuadros), "Since then" en la tercera, La Babosa en la sexta (con un golpe) y
# "He forgot that too." más corta. Los valores de abajo son los de antes de ese corrimiento.
PLACAS = [
    # 2026-11-03 (autor): la primera placa sola, en silencio (2,6 s); la canción entra con "Rock."
    # y los géneros caen uno por golpe. Repetir un compás de la canción para ganar tiempo sonó mal.
    # 2026-11-03 (autor, propuesta B): el misterio y los géneros en ráfaga, en vez de
    # "One day, the world forgot real music." / "Nobody knows why."
    (7, 71, [("Something made the world", None), ("forget real music.", None)], 77, False),
    (72, 164, [("Rock.", 72), ("Tango.", 87), ("Salsa.", 102), ("Gone.", 117)], 90, False),
    # 2026-11-03 (autor): "artist." duraba medio segundo; 24/7 pasa a ser la última línea de la lista
    (165, 208, [("Now there's only one", None), ("\u201cartist.\u201d", 180)], 100, False),
    (209, 290, [("Every radio.", 209), ("Every TV.", 224), ("All over the internet.", 239), ("24/7.", 254)],
     90, False),
    (291, 358, [("KELIN DUMA", None)], 180, True),
    (367, 425, [("Cristian had a rock band.", None)], 90, False),
    (426, 489, [("He forgot that too.", None)], 90, False),
    (SILENCIO, FIN_TODAY, [("Today, Cristian is going to die.", None), ("\u2026and remember.", 552)], 77, False),
]
# (archivo, cuadro, volumen, segundos que se saltean)
EFECTOS = [
    ("kelin_p3.wav", 72, 1.4, 0.0),
    ("impact_3.mp3", 7, 0.5, 0.0),
    *[("whoosh_1.mp3", f - 3, 0.5, 0.0) for f in (72, 87, 102, 117, 165, 209, 224, 239, 254, 367, 426)],
    ("impact_3.mp3", 180, 0.45, 0.0),            # "artist."
    ("impact_3.mp3", 291, 0.7, 0.0),
    ("riser_2.mp3", FRENO - 190, 0.6, 0.0),      # su pico (7,9 s) cae en el freno
    ("glitch_1.mp3", TRABA, 0.4, 0.0),
    ("sub_drop_2.mp3", FRENO, 0.7, 0.0),
    ("clock_tic_reverb.wav", SILENCIO, 1.2, 0.0),
    ("impact_2.mp3", HASHTAG, 0.8, 1.15),
]
CANAL_AUDIO = 90


def curvas(sc):
    from bpy_extras import anim_utils
    ad = sc.animation_data
    return anim_utils.action_get_channelbag_for_slot(ad.action, ad.action_slot).fcurves


def borrar_curvas(sc, nombres):
    fcs = curvas(sc)
    for fc in list(fcs):
        if '"' in fc.data_path and fc.data_path.split('"')[1] in nombres:
            fcs.remove(fc)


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


def texto(se, nombre, canal, ini, fin, txt, tam, y, color=HUESO, blend='ALPHA_OVER', alpha=1.0, dx=0.0):
    t = se.strips.new_effect(name=nombre, type='TEXT', channel=canal, frame_start=ini, length=fin - ini)
    t.text, t.font, t.font_size, t.color = txt, fuente, tam, color
    t.location = (0.5 + dx, y)
    t.alignment_x = t.anchor_x = t.anchor_y = 'CENTER'
    t.wrap_width = 1.0
    t.blend_type = blend
    claves(t, "blend_alpha", [(ini, 0.0), (ini + 2, alpha), (fin - 3, alpha), (fin, 0.0)])
    return t


def glitch(se, base, canal, ini, fin, txt, tam, y, parpadeo=False):
    """Kelin con el glitch de autotune: dos copias en rojo y cian que tiemblan."""
    capas = [texto(se, base + "0", canal, ini, fin, txt, tam, y)]
    for g, (dx, color) in enumerate(((+0.004, (1, 0.1, 0.2, 1)), (-0.004, (0.1, 0.9, 1, 1))), 1):
        t = texto(se, base + str(g), canal + g, ini, fin, txt, tam, y, color, 'ADD', 0.8, dx)
        for j, salto in enumerate((0.012, -0.008, 0.016, -0.004, 0.0, 0.010, -0.012, 0.0) * 3):
            if ini + 2 + j * 3 < fin:
                t.location = (0.5 + dx + salto * (1 if g == 1 else -1), y)
                t.keyframe_insert("location", frame=ini + 2 + j * 3)
        capas.append(t)
    if parpadeo:   # prende y apaga cada vez más rápido, como el audio que se traba
        for t in capas:
            fcs = curvas(sc)
            for fc in list(fcs):
                if fc.data_path.endswith(f'["{t.name}"].blend_alpha'):
                    fcs.remove(fc)
            f, paso, on = ini, 8, True
            while f < fin:
                t.blend_alpha = (0.8 if t is not capas[0] else 1.0) if on else 0.0
                t.keyframe_insert("blend_alpha", frame=f)
                on, f, paso = not on, f + paso, max(2, paso - 1)
            t.blend_alpha = 0.0
            t.keyframe_insert("blend_alpha", frame=fin)
            for fc in curvas(sc):
                if fc.data_path.endswith(f'["{t.name}"].blend_alpha'):
                    for k in fc.keyframe_points:
                        k.interpolation = 'CONSTANT'
    return capas


sc = bpy.data.scenes[ESCENA]
se = sc.sequence_editor
fps = sc.render.fps
if se.strips_all.get("V2C_sfx_01_kelin_p3"):
    raise SystemExit("Ya está armada.")

# 1) fuera las placas de antes y el reggaetón
fuera = [s.name for s in se.strips if s.name == "KELIN_intro"
         or s.name.startswith(("PLACA_EN_0", "PLACA_ES_0", "SUBPLACA_"))]
borrar_curvas(sc, set(fuera))
for n in fuera:
    se.strips.remove(se.strips[n])

# 2) desde #SAVETHEMUSIC, todo para atrás; el negro termina donde empezaba antes el póster
delta = HASHTAG - VIEJO_HASHTAG
for s in sorted(se.strips, key=lambda s: s.frame_final_start):
    if s.frame_final_start >= VIEJO_HASHTAG and getattr(s, "input_1", None) is None:
        s.frame_start += delta
for s in se.strips_all:
    if getattr(s, "input_1", None) is not None and s.frame_final_start >= HASHTAG:
        correr_curvas(sc, s.name, delta)
for m in sc.timeline_markers:
    if m.frame >= VIEJO_HASHTAG:
        m.frame += delta
se.strips["PLACA_negro"].frame_final_end += delta
sc.frame_end += delta

# 2b) #SAVETHEMUSIC más corto y la mañana pegada (Guasones sigue: se corre solo su volumen)
corto = FIN_HASHTAG - (VIEJA_MANANA + delta)
for s in sorted(se.strips, key=lambda s: s.frame_final_start):
    if s.frame_final_start >= VIEJA_MANANA + delta and getattr(s, "input_1", None) is None:
        s.frame_start += corto
for s in se.strips_all:
    if getattr(s, "input_1", None) is not None and s.frame_final_start >= FIN_HASHTAG:
        correr_curvas(sc, s.name, corto)
correr_curvas(sc, "del olvido-guasones.mp3", corto)
for n in ("PLACA_EN_10_0_0", "PLACA_ES_10_0_0"):
    t = se.strips[n]
    borrar_curvas(sc, {n})
    t.frame_final_end = FIN_HASHTAG
    claves(t, "blend_alpha", [(HASHTAG, 0.0), (HASHTAG + 3, 1.0), (FIN_HASHTAG - 6, 1.0), (FIN_HASHTAG, 0.0)])
for m in sc.timeline_markers:
    if m.frame >= VIEJA_MANANA + delta:
        m.frame += corto
sc.frame_end += corto

# 3) las placas
fuente = next((f for f in bpy.data.fonts if bpy.path.abspath(f.filepath) == FUENTE), None) or bpy.data.fonts.load(FUENTE)
for n, (a, b, lineas, tam, es_glitch) in enumerate(PLACAS, 1):
    alto = tam * 1.4 / sc.render.resolution_y
    y = 0.5 + alto * (len(lineas) - 1) / 2
    for k, (txt, aparece) in enumerate(lineas):
        ini = aparece if aparece is not None else a
        base = f"PLACA_EN_B{n:02d}_{k}_"
        if es_glitch:
            glitch(se, base, 31 + k * 3, ini, b, txt, tam, y)
        else:
            texto(se, base + "0", 31 + k * 3, ini, b, txt, tam, y)
        y -= alto
# durante la traba, KELIN DUMA vuelve y parpadea cada vez más rápido
glitch(se, f"PLACA_EN_B{len(PLACAS) + 1:02d}_0_", 31, TRABA, FRENO, "KELIN DUMA", 180, 0.5, parpadeo=True)

# 4) audio
for k, (arch, f, vol, salteo) in enumerate(EFECTOS, 1):
    s = se.strips.new_sound(f"V2C_sfx_{k:02d}_{arch.split('.')[0]}", AUD + arch, CANAL_AUDIO + k, f)
    if salteo:
        s.frame_offset_start = round(salteo * fps)
        s.frame_start = f - s.frame_offset_start
    s.volume = vol
    if arch == "riser_2.mp3":
        s.frame_final_end = FRENO + 4
    if arch == "sub_drop_2.mp3":         # un golpe grave corto: después, silencio y el reloj
        s.frame_final_end = SILENCIO + 4
        claves(s, "volume", [(SILENCIO - 6, vol), (SILENCIO + 4, 0.0)])
    if arch == "glitch_1.mp3":
        s.frame_final_end = FRENO
    if arch == "clock_tic_reverb.wav":
        # el tic-tac (clock_ticking_2 de Freesound) termina en el tic que cae con el fin de la placa, y
        # ese último tic se desvanece reverberando (2026-11-03, autor): lo armó Claude con numpy
        s.frame_final_end = HASHTAG

print(f"Apertura 3 armada: traba {TRABA}, freno {FRENO}, #SAVETHEMUSIC en {HASHTAG} (corrido {delta}). "
      f"Fin de escena {sc.frame_end}.")
