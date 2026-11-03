"""Intro versión 2, apertura 1 "La mañana con Kelin" (gdd/debates/2026-11-02_intro_v2_tres_aperturas.md).

Corre sobre INTRO VERSION 2.blend después de placas_v2_kelin_blender.py. Saca las placas sobre negro
y arma la mañana con el reggaetón de Kelin Duma sonando DENTRO del mundo: del celular, de otra
habitación, de la TV y de los auriculares. El piano mata a Cristian y al reggaetón a la vez (golpe +
la cinta que frena), un segundo de silencio, y #SAVETHEMUSIC con el póster entra con Guasones.
Desde el cielo en adelante, todo igual que antes (corrido para atrás).

Los audios están en intro_media/v2_apertura/: las versiones del reggaetón las hizo Claude con ffmpeg
(kelin_tel, kelin_cuarto, kelin_tv, kelin_tapestop) y los efectos son de Freesound, CC0
(~/Downloads/sfx_trailer/CREDITOS.txt). Se corre una sola vez.
"""
import blf
import bpy

ESCENA = "Edit"
MEDIA = "/Users/marcoustarroz/Documents/BlenderProjects/intro_media/"
AUD = MEDIA + "v2_apertura/"
FUENTE = "/System/Library/Fonts/Supplemental/Chalkduster.ttf"
HUESO = (0.894, 0.863, 0.784, 1.0)
TAMANO = 77
VIEJO_CIELO = 1701      # TRANS_blanco, donde arranca el cielo en la versión anterior
VIEJO_GUASONES = 840

# los clips de la mañana: (nombre, desde, cuadros) · el piano termina en GOLPE
CLIPS = [("intro-1.mp4", 14, 96), ("intro-2.mp4", 146, 72), ("intro-2.5.mp4", 302, 120),
         ("intro-3.mp4", 506, 96), ("intro-4.mp4", 602, 96)]
GOLPE = 698
HASHTAG = 722           # 1 s de silencio después del golpe
POSTER = 746
CIELO = 782             # #SAVETHEMUSIC 2,5 s sobre negro: el póster está en el canal 1, silenciado por el autor
INICIO_CANCION = 14     # el reggaetón arranca con la cama

# placas: (desde, hasta, [(texto, aparece)])
PLACAS = [
    (110, 146, [("This is music now.", None)]),
    (218, 302, [("Rock.", 218), ("Punk.", 233), ("Tango.", 248), ("Grunge.", 263), ("All gone.", 280)]),
    (422, 458, [("Cristian forgot too.", None)]),
    (458, 506, [("Today, he's going to die.", None)]),
]
# el reggaetón por tramos, con la canción siempre en el mismo punto: (archivo, desde, hasta)
KELIN = [("kelin_tel.wav", 14, 146), ("kelin_cuarto.wav", 146, 302), ("kelin_tv.wav", 302, 458),
         ("intro-kelin-duma.mp3", 458, GOLPE)]
# efectos: (archivo, cuadro, volumen, segundos que se saltean del principio)
EFECTOS = [
    ("phone_alarm_1.mp3", 0, 0.8, 0.0),
    ("impact_3.mp3", 110, 0.6, 0.0),
    *[("whoosh_1.mp3", f - 3, 0.5, 0.0) for f in (218, 233, 248, 263, 280)],
    ("impact_3.mp3", 458, 0.4, 0.0),
    ("riser_1.mp3", GOLPE - 198, 0.5, 0.0),        # su golpe (8,25 s) cae en el del piano
    ("kelin_tapestop.wav", GOLPE, 1.0, 0.0),
    ("impact_3.mp3", GOLPE, 1.0, 0.0),
    ("piano_crash_1.mp3", GOLPE, 0.8, 0.05),
    ("sub_drop_2.mp3", GOLPE, 0.8, 0.0),
    ("impact_2.mp3", HASHTAG, 0.8, 1.15),
]
CANAL_AUDIO = 90


def curvas(sc):
    ad = sc.animation_data
    from bpy_extras import anim_utils
    cb = anim_utils.action_get_channelbag_for_slot(ad.action, ad.action_slot)
    return cb.fcurves


def borrar_curvas(sc, nombres):
    fcs = curvas(sc)
    for fc in list(fcs):
        if '"' in fc.data_path and fc.data_path.split('"')[1] in nombres:
            fcs.remove(fc)


def claves(s, prop, pares):
    for f, v in pares:
        setattr(s, prop, v)
        s.keyframe_insert(prop, frame=f)


def correr_curvas(sc, nombre, delta):
    for fc in curvas(sc):
        if f'["{nombre}"]' in fc.data_path:
            for k in fc.keyframe_points:
                k.co[0] += delta
                k.handle_left[0] += delta
                k.handle_right[0] += delta
            fc.update()


sc = bpy.data.scenes[ESCENA]
se = sc.sequence_editor
if se.strips_all.get("V2A_kelin_1"):
    raise SystemExit("Ya está armada.")

# 1) fuera las placas sobre negro, el reggaetón de antes y el negro
fuera = [s.name for s in se.strips if s.name == "KELIN_intro" or s.name == "PLACA_negro"
         or (s.name.startswith(("PLACA_EN_0", "PLACA_ES_0", "SUBPLACA_")))]
borrar_curvas(sc, set(fuera))
for n in fuera:
    se.strips.remove(se.strips[n])

# 2) la mañana: cada clip (imagen y sonido) a su lugar nuevo, sin los fundidos viejos
for nombre, desde, cuadros in CLIPS:
    pares = [se.strips[nombre], se.strips.get(nombre + ".001")]
    borrar_curvas(sc, {p.name for p in pares if p})
    for p in pares:
        if p is None:
            continue
        p.frame_start = desde - p.frame_offset_start
        p.frame_final_end = desde + cuadros
    m = pares[0]
    ent = 6
    sal = 0 if nombre == "intro-4.mp4" else 4      # el piano corta en seco con el golpe
    claves(m, "blend_alpha", [(desde, 0.0), (desde + ent, 1.0)] +
           ([(desde + cuadros - sal, 1.0), (desde + cuadros, 0.0)] if sal else []))

# 3) Guasones arranca en el hashtag; su volumen (lo que baja en el cielo y el bar) sigue al cielo
g = se.strips["del olvido-guasones.mp3"]
g.frame_start += HASHTAG - VIEJO_GUASONES
correr_curvas(sc, g.name, (CIELO - VIEJO_CIELO) - (HASHTAG - VIEJO_GUASONES))

# 4) #SAVETHEMUSIC y el póster de ARG
for n in ("PLACA_EN_10_0_0", "PLACA_ES_10_0_0"):
    t = se.strips[n]
    borrar_curvas(sc, {n})
    t.frame_start = HASHTAG
    t.frame_final_end = CIELO
    claves(t, "blend_alpha", [(HASHTAG, 0.0), (HASHTAG + 3, 1.0), (CIELO - 6, 1.0), (CIELO, 0.0)])
poster = next(s for s in se.strips if s.name.startswith("Gemini_Generated_Image"))
borrar_curvas(sc, {poster.name})
poster.frame_start = POSTER
poster.frame_final_end = CIELO + 10
claves(poster, "blend_alpha", [(POSTER, 0.0), (POSTER + 8, 1.0)])

# 5) el cielo y todo lo que sigue, para atrás (de adelante para atrás, para no pisarse)
delta = CIELO - VIEJO_CIELO
for s in sorted(se.strips, key=lambda s: s.frame_final_start):
    if s.frame_final_start >= VIEJO_CIELO and getattr(s, "input_1", None) is None:
        s.frame_start += delta
for s in se.strips_all:     # los efectos con entrada se mueven con su clip, su animación no
    if getattr(s, "input_1", None) is not None and s.frame_final_start >= CIELO:
        correr_curvas(sc, s.name, delta)
for m in sc.timeline_markers:
    if m.frame >= VIEJO_CIELO:
        m.frame += delta
sc.frame_end += delta

# 6) las placas, sobre negro entre los clips
fuente = next((f for f in bpy.data.fonts if bpy.path.abspath(f.filepath) == FUENTE), None) or bpy.data.fonts.load(FUENTE)
for n, (a, b, lineas) in enumerate(PLACAS, 1):
    tam = TAMANO
    alto = tam * 1.5 / sc.render.resolution_y
    y = 0.5 + alto * (len(lineas) - 1) / 2
    for k, (txt, aparece) in enumerate(lineas):
        ini = aparece if aparece is not None else a
        t = se.strips.new_effect(name=f"PLACA_EN_{n:02d}_{k}_0", type='TEXT', channel=31 + k * 3,
                                 frame_start=ini, length=b - ini)
        t.text, t.font, t.font_size, t.color = txt, fuente, tam, HUESO
        t.location = (0.5, y)
        t.alignment_x = t.anchor_x = t.anchor_y = 'CENTER'
        t.wrap_width = 1.0
        t.blend_type = 'ALPHA_OVER'
        claves(t, "blend_alpha", [(ini, 0.0), (ini + 3, 1.0), (b - 4, 1.0), (b, 0.0)])
        y -= alto

# 7) el reggaetón por tramos (2 cuadros de fundido cruzado entre uno y otro) y los efectos
for k, (arch, a, b) in enumerate(KELIN, 1):
    ruta = MEDIA + arch if arch.endswith(".mp3") else AUD + arch
    ini = a - (2 if k > 1 else 0)
    # cada tramo empieza en INICIO_CANCION y se recorta: así el cuadro X suena igual en todas
    s = se.strips.new_sound(f"V2A_kelin_{k}", ruta, CANAL_AUDIO + k, INICIO_CANCION)
    s.frame_offset_start = ini - INICIO_CANCION
    s.frame_final_end = b
    entra = [(ini, 0.0), (ini + 2, 1.0)] if k > 1 else []
    sale = [(b - 2, 1.0), (b, 0.0)] if k < len(KELIN) else []
    if entra or sale:
        claves(s, "volume", entra + sale)
for k, (arch, f, vol, salteo) in enumerate(EFECTOS, 1):
    ruta = AUD + arch
    s = se.strips.new_sound(f"V2A_sfx_{k:02d}_{arch.split('.')[0]}", ruta, CANAL_AUDIO + 5 + k, f)
    if salteo:
        s.frame_offset_start = round(salteo * sc.render.fps)
        s.frame_start = f - s.frame_offset_start
    s.volume = vol
    if f == GOLPE and arch != "kelin_tapestop.wav":   # las colas del golpe se apagan: silencio antes del hashtag
        claves(s, "volume", [(GOLPE + 6, vol), (HASHTAG - 8, 0.0)])
        s.frame_final_end = HASHTAG - 8
    if arch == "riser_1.mp3":
        claves(s, "volume", [(GOLPE + 4, vol), (GOLPE + 12, 0.0)])
        s.frame_final_end = GOLPE + 12
    if arch == "phone_alarm_1.mp3":       # solo el primer pitido: después suena Kelin en el celular
        s.frame_final_end = f + 24
        claves(s, "volume", [(f + 16, vol), (f + 24, 0.0)])

print(f"Apertura 1 armada: golpe en {GOLPE}, #SAVETHEMUSIC en {HASHTAG}, cielo en {CIELO} "
      f"(corrido {delta}). Fin de escena {sc.frame_end}.")
