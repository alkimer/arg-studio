"""Intro versión 2 (INTRO VERSION 2.blend): las placas nuevas sobre el reggaetón de Kelin Duma.

Propuesta en gdd/debates/2026-11-02_intro_v2_reggaeton.md y la canción en
gdd/debates/2026-11-02_kelin_duma_estilo_musical.md. Solo para la versión 2: la versión 1
(INTRO PARTE 1.blend) sigue con placas_apertura_blender.py.

  1. saca las placas 1 a 9 de los dos idiomas (la 10, #SAVETHEMUSIC, queda);
  2. corre el montaje desde "Today, he's going to die." para que entre la canción entera;
  3. pone "Intro" de Kelin Duma desde el cuadro 0 y la va bajando hasta el silencio a los 32 s;
  4. pone las placas nuevas en inglés, cada una en el comienzo de una frase de la canción.

Los tiempos salen de la transcripción y del tempo medido de intro-kelin-duma.mp3 (96,8 bpm, un
tiempo cada 0,62 s). Se corre una sola vez: si ya está la canción, no hace nada.
"""
import blf
import bpy

ESCENA = "Edit"
CANCION = "/Users/marcoustarroz/Documents/BlenderProjects/intro_media/intro-kelin-duma.mp3"
NOMBRE_CANCION = "KELIN_intro"
CANAL_CANCION = 28
BAJA_DESDE = 24.7         # 2026-11-02 (autor): en vez del corte en seco, la canción va bajando
SILENCIO = 32.0           # desde "Cristian used to sing…" hasta el silencio total
VOLUMEN = 1.4             # la canción está en -13,4 LUFS y Guasones en -7,8: Guasones tiene que pegar más
CORTE = 30.83             # segundos: a mitad de "Ke-lin Du—" (2026-11-02: antes 34,58, con la placa
                          # de las 7:30, que el autor sacó por larga)
VIEJA_TODAY = 728         # cuadro donde empezaba "Today, he's going to die." en la versión 1
DUR_TODAY = 96            # la última placa, en silencio
VIEJA_DUR_TODAY = 72
REMATE = 1.2              # segundos hasta que aparece "…and remember."
FADE = 6
FADE_LINEA = 3
FUENTE = "/System/Library/Fonts/Supplemental/Chalkduster.ttf"
HUESO = (0.894, 0.863, 0.784, 1.0)
TAMANO = 77
ANCHO_MAX = 0.88
CANAL = 31

# (desde, hasta, [(texto, aparece_en_seg | None)], tamaño, glitch)
PLACAS = [
    (0.5, 4.3, [("This is music now.", None)], TAMANO, False),
    (4.4, 9.0, [("It plays on every radio,", None), ("every phone, every store.", None),
                ("24 hours a day.", None)], TAMANO, False),
    (9.14, 11.9, [("KELIN DUMA", None)], 180, True),
    # un género por tiempo, sobre "Light, light, light"
    (12.28, 17.3, [("Rock and roll.", 12.28), ("Punk.", 12.90), ("Tango.", 13.52),
                   ("Grunge.", 14.14), ("All gone after the Event.", 14.76)], TAMANO, False),
    (17.44, 19.85, [("Almost everyone forgot", None), ("they ever existed.", None)], TAMANO, False),
    (19.94, 24.6, [("The Art Police make sure nobody remembers,", None),
                   ("seizing and destroying", None),
                   ("every guitar, piano and record.", None)], TAMANO, False),
    # "He forgot that too." entra en el golpe del último "Ke-lin Du-ma"
    (24.7, CORTE, [("Cristian used to sing in a rock band.", None), ("He forgot that too.", 28.94)],
     TAMANO, False),
]
TODAY = ("But today, he's going to die…", "…and remember.")


def curvas(sc):
    ad = sc.animation_data
    if not (ad and ad.action):
        return None
    if hasattr(ad.action, "fcurves"):
        return ad.action.fcurves
    from bpy_extras import anim_utils
    cb = anim_utils.action_get_channelbag_for_slot(ad.action, ad.action_slot)
    return cb.fcurves if cb else None


def texto(se, nombre, canal, ini, fin, txt, tam, y, color=HUESO, blend='ALPHA_OVER', alpha=1.0,
          fade_in=FADE, dx=0.0):
    t = se.strips.new_effect(name=nombre, type='TEXT', channel=canal, frame_start=ini, length=fin - ini)
    t.text = txt
    t.font = next((f for f in bpy.data.fonts if bpy.path.abspath(f.filepath) == FUENTE), None) \
        or bpy.data.fonts.load(FUENTE)
    t.font_size = tam
    t.color = color
    t.location = (0.5 + dx, y)
    t.alignment_x = 'CENTER'
    t.anchor_x = 'CENTER'
    t.anchor_y = 'CENTER'
    t.wrap_width = 1.0
    t.blend_type = blend
    for f, v in ((ini, 0.0), (ini + fade_in, alpha), (fin - FADE, alpha), (fin, 0.0)):
        t.blend_alpha = v
        t.keyframe_insert("blend_alpha", frame=f)
    return t


sc = bpy.data.scenes[ESCENA]
se = sc.sequence_editor
fps = sc.render.fps
if se.strips_all.get(NOMBRE_CANCION):
    raise SystemExit("La canción ya está: el script ya se corrió.")

# 1) fuera las placas 1 a 9, y sus curvas antes que nada (los nombres nuevos son iguales)
viejas = [s.name for s in se.strips if s.name[:9] in ("PLACA_EN_", "PLACA_ES_") and s.name[9:11] != "10"]
fcs = curvas(sc)
for fc in list(fcs or []):
    if any(f'["{n}"]' in fc.data_path for n in viejas):
        fcs.remove(fc)
for n in viejas:
    se.strips.remove(se.strips[n])

# 2) correr el montaje desde la vieja "Today" (Blender mueve con cada tira su animación)
corte = round(CORTE * fps)
delta = corte + DUR_TODAY - (VIEJA_TODAY + VIEJA_DUR_TODAY)
for s in sorted(se.strips, key=lambda s: s.frame_final_start, reverse=True):
    if s.frame_final_start >= VIEJA_TODAY and getattr(s, "input_1", None) is None:
        s.frame_start += delta
# los efectos con entrada (los desenfoques del golpe y el despertar) se mueven con su clip, pero su
# animación no: hay que correrla a mano
for fc in list(curvas(sc) or []):
    s = se.strips_all.get(fc.data_path.split('"')[1]) if '"' in fc.data_path else None
    if s is not None and getattr(s, "input_1", None) is not None and s.frame_final_start >= corte:
        for k in fc.keyframe_points:
            k.co[0] += delta
            k.handle_left[0] += delta
            k.handle_right[0] += delta
        fc.update()
for m in sc.timeline_markers:
    if m.frame >= VIEJA_TODAY:
        m.frame += delta
negro = se.strips["PLACA_negro"]
negro.frame_final_end += delta
sc.frame_end += delta

# 3) la canción, cortada en seco
c = se.strips.new_sound(NOMBRE_CANCION, CANCION, CANAL_CANCION, 0)
c.frame_final_end = round(SILENCIO * fps)
for f, v in ((round(BAJA_DESDE * fps), VOLUMEN), (round(SILENCIO * fps), 0.0)):
    c.volume = v
    c.keyframe_insert("volume", frame=f)

# 4) las placas: cada bloque centrado; si una línea no entra, se achica toda la placa
for n, (a, b, lineas, tam, glitch) in enumerate(PLACAS, 1):
    ini, fin = round(a * fps), round(b * fps)
    for txt, _ in lineas:
        fid = blf.load(FUENTE)
        blf.size(fid, tam)
        tam = min(tam, int(tam * ANCHO_MAX * sc.render.resolution_x / blf.dimensions(fid, txt)[0]))
    alto = tam * 1.5 / sc.render.resolution_y
    y = 0.5 + alto * (len(lineas) - 1) / 2
    for k, (txt, aparece) in enumerate(lineas):
        desde = round(aparece * fps) if aparece is not None else ini
        base = f"PLACA_EN_{n:02d}_{k}_"
        texto(se, base + "0", CANAL + k * 3, desde, fin, txt, tam, y,
              fade_in=FADE_LINEA if aparece is not None else FADE)
        if glitch:   # dos copias corridas en rojo y cian que tiemblan, como el autotune
            for g, (dx, color) in enumerate(((+0.004, (1, 0.1, 0.2, 1)), (-0.004, (0.1, 0.9, 1, 1))), 1):
                t = texto(se, base + str(g), CANAL + k * 3 + g, desde, fin, txt, tam, y, color, 'ADD',
                          0.8, dx=dx)
                for j, salto in enumerate((0.012, -0.008, 0.016, -0.004, 0.0, 0.010, -0.012, 0.0)):
                    t.location = (0.5 + dx + salto * (1 if g == 1 else -1), y)
                    t.keyframe_insert("location", frame=desde + FADE + j * 3)
        y -= alto
alto = TAMANO * 1.5 / sc.render.resolution_y
n = len(PLACAS) + 1
texto(se, f"PLACA_EN_{n:02d}_0_0", CANAL, corte, corte + DUR_TODAY, TODAY[0], TAMANO, 0.5 + alto / 2)
texto(se, f"PLACA_EN_{n:02d}_1_0", CANAL + 3, corte + round(REMATE * fps), corte + DUR_TODAY, TODAY[1],
      TAMANO, 0.5 - alto / 2)

print(f"Canción hasta el cuadro {corte} ({CORTE} s); montaje corrido {delta} cuadros; "
      f"{len(PLACAS) + 1} placas en inglés.")
