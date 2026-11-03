"""Intro versión 2, apertura 2 "El comercial de Kelin, interrumpido"
(gdd/debates/2026-11-02_intro_v2_tres_aperturas.md).

Corre sobre la versión 2 de placas_v2_kelin_blender.py (no sobre la apertura 1 ni la 3). Arranca
como un comercial de Kelin Duma (zoom a la TV de la cocina, placas en letra de plástico, aplausos y
brillo), un disco rayado lo corta, en silencio las placas en letra humana, el comercial vuelve con el
mismo loop, la mañana rápida, el piano, golpe, silencio, #SAVETHEMUSIC con Guasones y el cielo.

estatica.mp4 la generó Claude con ffmpeg; los efectos son de Freesound, CC0. Se corre una sola vez.
"""
import bpy

ESCENA = "Edit"
MEDIA = "/Users/marcoustarroz/Documents/BlenderProjects/intro_media/"
AUD = MEDIA + "v2_apertura/"
HUMANA = "/System/Library/Fonts/Supplemental/Chalkduster.ttf"
PLASTICO = "/System/Library/Fonts/Supplemental/DIN Alternate Bold.ttf"
HUESO = (0.894, 0.863, 0.784, 1.0)
BLANCO_FRIO = (0.93, 0.97, 1.0, 1.0)
VIEJO_CIELO = 1701
VIEJO_GUASONES = 840
COMERCIAL = (24, 216)
VUELVE = 360            # la estática y el comercial que vuelve
GOLPE = 696
HASHTAG = 720
CIELO = 780

# la TV de la cocina, en grande, centrada en Kelin y con el zócalo ("ANNONCES") fuera de cuadro
TV_ESCALA, TV_OFFSET = 3.6, (1512, -1368)
Y_PLASTICO = 0.2        # las placas del comercial, en el tercio de abajo

# clips: (nombre, desde, cuadros, segundos que se saltean del clip)
CLIPS = [("intro-1.mp4", 384, 48, 0.0), ("intro-2.mp4", 432, 48, 0.0), ("intro-2.5.mp4", 480, 60, 5.0),
         ("intro-3.mp4", 576, 48, 1.0), ("intro-4.mp4", 624, 72, 1.0)]

# (desde, hasta, [(texto, aparece)], fuente, tamaño, glitch)
PLACAS = [
    (24, 72, [("KELIN DUMA", None)], "p", 180, True),
    (72, 120, [("The only voice left in the world.", None)], "p", 100, False),
    (120, 168, [("Every radio. Every phone. Every store.", None)], "p", 100, False),
    (168, 216, [("24/7. Forever.", None)], "p", 120, False),
    (240, 300, [("Rock.", 240), ("Punk.", 252), ("Tango.", 264), ("Grunge.", 276)], "h", 77, False),
    (300, 324, [("Gone.", None)], "h", 77, False),
    (324, 360, [("Everyone forgot.", None), ("Even Cristian.", 336)], "h", 77, False),
    (540, 576, [("Today, he's going to die.", None)], "h", 77, False),
]
# (archivo, desde, hasta | None, volumen, segundos que se saltean)
SONIDOS = [
    ("tv_static_1.mp3", 0, 24, 0.5, 0.0),
    (MEDIA + "intro-kelin-duma.mp3", COMERCIAL[0], COMERCIAL[1] + 4, 1.4, 0.0),
    ("crowd_cheer_2.mp3", COMERCIAL[0], COMERCIAL[1], 0.25, 0.0),
    ("sparkle_1.mp3", COMERCIAL[0], None, 0.6, 0.0),
    ("sparkle_2.mp3", 168, None, 0.5, 0.0),
    ("record_scratch_1.mp3", COMERCIAL[1] - 2, None, 1.0, 0.0),
    ("amp_hum_1.mp3", 240, VUELVE, 0.5, 0.0),
    ("tv_static_1.mp3", VUELVE, VUELVE + 24, 0.5, 0.0),
    (MEDIA + "intro-kelin-duma.mp3", VUELVE + 20, GOLPE + 2, 1.2, 0.0),   # el mismo loop, desde el principio
    ("impact_3.mp3", GOLPE, HASHTAG - 8, 1.0, 0.0),
    ("piano_crash_1.mp3", GOLPE, HASHTAG - 8, 0.8, 0.05),
    ("record_scratch_1.mp3", GOLPE, None, 0.9, 0.0),
    ("impact_2.mp3", HASHTAG, None, 0.8, 1.15),
]
CANAL_AUDIO = 90
CANAL_IMAGEN = 25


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


def fuente(path):
    return next((f for f in bpy.data.fonts if bpy.path.abspath(f.filepath) == path), None) or bpy.data.fonts.load(path)


def texto(se, nombre, canal, ini, fin, txt, tam, y, letra, color, blend='ALPHA_OVER', alpha=1.0, dx=0.0):
    t = se.strips.new_effect(name=nombre, type='TEXT', channel=canal, frame_start=ini, length=fin - ini)
    t.text, t.font, t.font_size, t.color = txt, fuente(letra), tam, color
    t.location = (0.5 + dx, y)
    t.alignment_x = t.anchor_x = t.anchor_y = 'CENTER'
    t.wrap_width = 1.0
    t.blend_type = blend
    if blend == 'ALPHA_OVER':   # sobre la imagen del comercial hace falta contorno para leerse
        t.use_outline, t.outline_color, t.outline_width = True, (0, 0, 0, 1), 0.05
    claves(t, "blend_alpha", [(ini, 0.0), (ini + 2, alpha), (fin - 3, alpha), (fin, 0.0)])
    return t


sc = bpy.data.scenes[ESCENA]
se = sc.sequence_editor
fps = sc.render.fps
if se.strips_all.get("V2B_tv"):
    raise SystemExit("Ya está armada.")

# 1) fuera las placas de antes, el reggaetón y el negro
fuera = [s.name for s in se.strips if s.name in ("KELIN_intro", "PLACA_negro")
         or s.name.startswith(("PLACA_EN_0", "PLACA_ES_0", "SUBPLACA_"))]
borrar_curvas(sc, set(fuera))
for n in fuera:
    se.strips.remove(se.strips[n])

# 2) la mañana rápida
for nombre, desde, cuadros, salteo in CLIPS:
    pares = [p for p in (se.strips[nombre], se.strips.get(nombre + ".001")) if p]
    borrar_curvas(sc, {p.name for p in pares})
    off = round(salteo * fps)
    for p in pares:
        p.frame_offset_start = 0
        p.frame_start = desde - off
        p.frame_offset_start = off
        p.frame_final_end = desde + cuadros
    sal = [] if nombre == "intro-4.mp4" else [(desde + cuadros - 3, 1.0), (desde + cuadros, 0.0)]
    claves(pares[0], "blend_alpha", [(desde, 0.0), (desde + 3, 1.0)] + sal)

# 3) Guasones arranca en el hashtag; su volumen sigue al cielo
g = se.strips["del olvido-guasones.mp3"]
g.frame_start += HASHTAG - VIEJO_GUASONES
correr_curvas(sc, g.name, (CIELO - VIEJO_CIELO) - (HASHTAG - VIEJO_GUASONES))
for n in ("PLACA_EN_10_0_0", "PLACA_ES_10_0_0"):
    t = se.strips[n]
    borrar_curvas(sc, {n})
    t.frame_start = HASHTAG
    t.frame_final_end = CIELO
    claves(t, "blend_alpha", [(HASHTAG, 0.0), (HASHTAG + 3, 1.0), (CIELO - 6, 1.0), (CIELO, 0.0)])
poster = next(s for s in se.strips if s.name.startswith("Gemini_Generated_Image"))
borrar_curvas(sc, {poster.name})
poster.frame_start = HASHTAG
poster.frame_final_end = CIELO

# 4) el cielo y lo que sigue, para atrás
delta = CIELO - VIEJO_CIELO
for s in sorted(se.strips, key=lambda s: s.frame_final_start):
    if s.frame_final_start >= VIEJO_CIELO and getattr(s, "input_1", None) is None:
        s.frame_start += delta
for s in se.strips_all:
    if getattr(s, "input_1", None) is not None and s.frame_final_start >= CIELO:
        correr_curvas(sc, s.name, delta)
for m in sc.timeline_markers:
    if m.frame >= VIEJO_CIELO:
        m.frame += delta
sc.frame_end += delta

# 5) la estática y el comercial: la TV de la cocina en grande
for k, (a, b) in enumerate(((0, COMERCIAL[0]), (VUELVE, VUELVE + 24)), 1):
    e = se.strips.new_movie(f"V2B_estatica_{k}", AUD + "estatica.mp4", CANAL_IMAGEN + 1, a)
    e.frame_final_end = b
tv = se.strips.new_movie("V2B_tv", MEDIA + "intro-2.5.mp4", CANAL_IMAGEN, COMERCIAL[0] - 48)
tv.frame_offset_start = 48     # los 2 primeros segundos del clip la cámara se mueve y asoma el zócalo
tv.frame_final_end = COMERCIAL[1]
tv.transform.scale_x = tv.transform.scale_y = TV_ESCALA
tv.transform.offset_x, tv.transform.offset_y = TV_OFFSET
tv.color_saturation = 1.3

# 6) las placas: de plástico sobre el comercial, humanas sobre negro
for n, (a, b, lineas, letra, tam, glitch) in enumerate(PLACAS, 1):
    path, color = (PLASTICO, BLANCO_FRIO) if letra == "p" else (HUMANA, HUESO)
    alto = tam * 1.4 / sc.render.resolution_y
    y = (Y_PLASTICO if letra == "p" else 0.5) + alto * (len(lineas) - 1) / 2
    for k, (txt, aparece) in enumerate(lineas):
        ini = aparece if aparece is not None else a
        base = f"PLACA_EN_C{n:02d}_{k}_"
        texto(se, base + "0", 31 + k * 3, ini, b, txt, tam, y, path, color)
        if glitch:
            for g_, (dx, col) in enumerate(((+0.004, (1, 0.1, 0.2, 1)), (-0.004, (0.1, 0.9, 1, 1))), 1):
                t = texto(se, base + str(g_), 31 + k * 3 + g_, ini, b, txt, tam, y, path, col, 'ADD', 0.8, dx)
                for j, salto in enumerate((0.012, -0.008, 0.016, -0.004, 0.0, 0.010, -0.012, 0.0) * 2):
                    if ini + 2 + j * 3 < b:
                        t.location = (0.5 + dx + salto * (1 if g_ == 1 else -1), y)
                        t.keyframe_insert("location", frame=ini + 2 + j * 3)
        y -= alto

# 7) sonido
for k, (arch, a, b, vol, salteo) in enumerate(SONIDOS, 1):
    ruta = arch if arch.startswith("/") else AUD + arch
    s = se.strips.new_sound(f"V2B_snd_{k:02d}_{ruta.split('/')[-1].split('.')[0]}", ruta, CANAL_AUDIO + k, a)
    if salteo:
        s.frame_offset_start = round(salteo * fps)
        s.frame_start = a - s.frame_offset_start
    if b is not None and b < s.frame_final_end:
        s.frame_final_end = b
        claves(s, "volume", [(b - 4, vol), (b, 0.0)])
    s.volume = vol

print(f"Apertura 2 armada: golpe en {GOLPE}, #SAVETHEMUSIC en {HASHTAG}, cielo en {CIELO} (corrido {delta}). "
      f"Fin de escena {sc.frame_end}.")
