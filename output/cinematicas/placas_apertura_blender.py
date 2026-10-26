"""Placas de apertura de la intro, en inglés y en castellano, para el montaje en Blender.

Cómo usarlo: en Blender, pestaña Scripting → Open → este archivo → Run Script.
Trabaja sobre la escena "Edit" del proyecto INTRO PARTE 1.blend:

  1. corre todo el montaje hacia adelante para hacerle lugar a las placas;
  2. agrega las placas al principio, en canales libres arriba de todo, sobre negro.

Se puede correr las veces que haga falta: si ya hay placas de una corrida anterior, primero las
borra y devuelve el montaje a su lugar. Para sacarlas del todo, poner QUITAR = True y correrlo.

Una sola tipografía (Chalkduster) para todas las placas. Kelin Duma entra con un glitch de
autotune: dos copias en rojo y cian que tiemblan. El estilo "p" (de plástico) queda disponible
pero hoy ninguna placa lo usa.
"""
import blf
import bpy

ESCENA = "Edit"
QUITAR = False
PREFIJO = "PLACA_"
CANAL_BASE = 30                 # negro en 30, textos de 31 en adelante: lejos del montaje
FPS_FADE = 8                    # cuadros de fundido de entrada y de salida
HUECO = 4                       # cuadros de negro entre placas
NEGRO_INICIO = 12
NEGRO_FINAL = 12
# La última placa (#SAVETHEMUSIC) se estira hasta casi el primer clip del video, sobre el negro que
# hay antes de la cama, sin correr el montaje. MARGEN_ULTIMA cuadros de negro antes de que entre.
ESTIRAR_ULTIMA_HASTA = "intro-1.mp4"
MARGEN_ULTIMA = 6
ESCALA = 1.2                    # 2026-10-07: el autor pidió la letra un poco más grande
ANCHO_MAX = 0.88                # ninguna línea pasa del 88 % del ancho de la imagen

FUENTE_HUMANA = "/System/Library/Fonts/Supplemental/Chalkduster.ttf"
FUENTE_PLASTICO = "/System/Library/Fonts/Supplemental/DIN Alternate Bold.ttf"
HUESO = (0.894, 0.863, 0.784, 1.0)      # #E4DCC8, el neutro de la Guía de arte
BLANCO_FRIO = (0.93, 0.97, 1.0, 1.0)

# Las dos versiones del video conviven en el mismo montaje: cada idioma tiene sus propias tiras
# (PLACA_EN_…, PLACA_ES_…) en sus propios canales, y la que no se usa queda silenciada. Las
# duraciones son las mismas para los dos idiomas, para que el montaje no se mueva al cambiar.
# Para elegir el idioma: idioma_blender.py.
IDIOMAS = ("en", "es")
CANAL_IDIOMA = {"en": CANAL_BASE + 1, "es": CANAL_BASE + 14}   # en 31-42, es 44-55 (hasta 4 renglones)

DURACIONES = [4.5, 2.5, 4.0, 4.0, 4.5, 3.5, 2.5, 3.0, 4.5, 2.5]   # 2026-10-11: la banda pasa a la placa 5; la 9 crece con la memoria   # 2026-10-09: termina en "Today, he's going to die."

# [(texto, estilo, tamaño)] por placa · estilo: "h" humana, "p" plástico, "k" Kelin con glitch
# Texto del 2026-10-08 (autor): la música que quedó no tiene armonía; Kelin entra solo, como un
# golpe, al final de la frase de las 7:30; la banda no se nombra (2026-10-09); muere para recordar el mundo de antes.
PLACAS = {
    "en": [
        [("One day, real music stopped existing.", "h", 64),
         ("What was left had no harmony,", "h", 64),
         ("no melody, no poetry.", "h", 64)],
        [("They called it the Event.", "h", 64)],
        [("Almost everyone forgot it.", "h", 64),
         ("Only a few still remember it.", "h", 64)],
        [("The Art Police are hunting them down,", "h", 60),
         ("seizing records and instruments", "h", 60),
         ("to destroy them.", "h", 60)],
        # 2026-10-11 (autor, opción C): la banda va antes de su mañana, para que "no se acuerda" quede
        # pegado al olvido de la placa 3; antes era "He forgot that too." y quedaba suelto
        [("Before the Event,", "h", 60),
         ("Cristian sang in a rock band.", "h", 60),   # 2026-10-09: sin nombrar a La Babosa (autor)
         ("He doesn't remember.", "h", 60)],
        [("Now, every morning at 7:30,", "h", 64),
         ("he wakes up", "h", 64),
         ("to the plastic songs of…", "h", 64)],
        [("KELIN DUMA", "h", 150)],   # 2026-10-09: sin glitch, como las demás (autor)
        [("The only voice left in the world.", "h", 64)],
        [("Today, he's going to die,", "h", 64),   # 2026-10-11 (autor): muere y recupera la memoria;
         ("and get back the memories", "h", 64),   # reemplaza al "Today, he's going to die." solo
         ("the Event stole from him.", "h", 64)],
        [("#SAVETHEMUSIC", "h", 120)],
    ],
    "es": [
        [("Un día, la música real dejó de existir.", "h", 64),
         ("Lo que quedó no tenía armonía,", "h", 64),
         ("ni melodía, ni poesía.", "h", 64)],
        [("Lo llamaron el Evento.", "h", 64)],
        [("Casi todos la olvidaron.", "h", 64),
         ("Solo unos pocos todavía la recuerdan.", "h", 64)],
        [("La Policía del Arte los persigue", "h", 60),
         ("y confisca discos e instrumentos", "h", 60),
         ("para destruirlos.", "h", 60)],
        [("Antes del Evento,", "h", 60),
         ("Cristian cantaba en una banda de rock.", "h", 60),
         ("Ya no se acuerda.", "h", 60)],
        [("Ahora, todas las mañanas a las 7:30,", "h", 64),
         ("se despierta", "h", 64),
         ("con las canciones de plástico de…", "h", 64)],
        [("KELIN DUMA", "h", 150)],   # 2026-10-09: sin glitch, como las demás (autor)
        [("La única voz que suena en el mundo.", "h", 64)],
        [("Hoy se va a morir,", "h", 64),
         ("y recuperará los recuerdos", "h", 64),
         ("que el Evento le robó.", "h", 64)],
        [("#SAVETHEMUSIC", "h", 120)],                   # el hashtag es uno solo, en los dos idiomas
    ],
}
assert all(len(PLACAS[i]) == len(DURACIONES) for i in IDIOMAS)

def curvas(sc):
    """Las curvas de animación de la escena. En Blender 5 viven en el "channelbag" del slot."""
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


def fundido(strip, ini, fin, alpha=1.0):
    strip.blend_alpha = 0.0
    strip.keyframe_insert("blend_alpha", frame=ini)
    strip.blend_alpha = alpha
    strip.keyframe_insert("blend_alpha", frame=ini + FPS_FADE)
    strip.keyframe_insert("blend_alpha", frame=fin - FPS_FADE)
    strip.blend_alpha = 0.0
    strip.keyframe_insert("blend_alpha", frame=fin)


def correr(sc, delta):
    """Corre el montaje `delta` cuadros. Blender mueve solo la animación de cada clip (fundidos,
    transiciones, volumen) junto con el clip: no hay que tocar las claves a mano."""
    se = sc.sequence_editor
    for s in sorted(se.strips, key=lambda s: s.frame_final_start, reverse=delta > 0):
        if s.name.startswith(PREFIJO):
            continue
        if getattr(s, "input_1", None) is not None:   # efectos con entrada (el desenfoque del
            continue                                   # desmayo): se mueven solos con su entrada
        s.frame_start += delta
    sc.frame_end += delta


def quitar(sc):
    se = sc.sequence_editor
    for s in [s for s in se.strips if s.name.startswith(PREFIJO)]:
        se.strips.remove(s)
    corrido = sc.get("placas_corrimiento", 0)
    if corrido:
        correr(sc, -corrido)
        sc["placas_corrimiento"] = 0
    # borrar las curvas de fundido que quedaron huérfanas
    fcs = curvas(sc)
    for fc in list(fcs or []):
        if PREFIJO in fc.data_path:
            fcs.remove(fc)
    return corrido


def poner(sc):
    se = sc.sequence_editor
    total = NEGRO_INICIO + sum(round(seg * sc.render.fps) + HUECO for seg in DURACIONES) + NEGRO_FINAL

    # 1) correr el montaje: de atrás para adelante, para que nada se pise
    correr(sc, total)
    sc["placas_corrimiento"] = total

    # 2) fondo negro
    negro = se.strips.new_effect(name=PREFIJO + "negro", type='COLOR', channel=CANAL_BASE,
                                 frame_start=sc.frame_start, length=total)
    negro.color = (0, 0, 0)

    humana, plastico = fuente(FUENTE_HUMANA), fuente(FUENTE_PLASTICO)
    primer_clip = se.strips_all.get(ESTIRAR_ULTIMA_HASTA)
    for idioma in IDIOMAS:
        f = sc.frame_start + NEGRO_INICIO
        for n, (seg, lineas) in enumerate(zip(DURACIONES, PLACAS[idioma]), 1):
            dur = round(seg * sc.render.fps)
            if n == len(DURACIONES) and primer_clip is not None:
                dur = max(dur, primer_clip.frame_final_start - MARGEN_ULTIMA - f)
            # la placa entera se agranda por ESCALA, salvo que alguna línea no entre: entonces se
            # achica lo justo, igual para todas sus líneas, para que la placa no quede despareja
            factor = ESCALA
            for txt, estilo, tam in lineas:
                fid = blf.load(FUENTE_PLASTICO if estilo == "p" else FUENTE_HUMANA)
                blf.size(fid, tam)
                ancho = blf.dimensions(fid, txt)[0]
                factor = min(factor, ANCHO_MAX * sc.render.resolution_x / ancho)
            lineas = [(txt, estilo, round(tam * factor)) for txt, estilo, tam in lineas]
            # cada línea ocupa 1,5 veces su tamaño de letra; el bloque queda centrado en la pantalla
            altos = [tam * 1.5 / sc.render.resolution_y for _, _, tam in lineas]
            y = 0.5 + sum(altos) / 2
            for k, (txt, estilo, tam) in enumerate(lineas):
                y -= altos[k] / 2
                capas = [(0.0, 0.0, BLANCO_FRIO if estilo == "p" else HUESO, 'ALPHA_OVER', 1.0)]
                if estilo == "k":   # glitch: dos copias corridas en rojo y cian, sumadas
                    capas += [(+0.004, 0.0, (1, 0.1, 0.2, 1), 'ADD', 0.8),
                              (-0.004, 0.0, (0.1, 0.9, 1, 1), 'ADD', 0.8)]
                for c, (dx, dy, color, blend, alpha) in enumerate(capas):
                    t = se.strips.new_effect(name=f"{PREFIJO}{idioma.upper()}_{n:02d}_{k}_{c}",
                                             type='TEXT', channel=CANAL_IDIOMA[idioma] + k * 3 + c,
                                             frame_start=f, length=dur)
                    t.text = txt
                    t.font = plastico if estilo == "p" else humana   # Kelin: misma letra que el resto
                    t.font_size = tam
                    t.color = color
                    t.location = (0.5 + dx, y + dy)
                    t.alignment_x = 'CENTER'
                    t.anchor_x = 'CENTER'
                    t.anchor_y = 'CENTER'
                    t.wrap_width = 1.0
                    t.blend_type = blend
                    fundido(t, f, f + dur, alpha)
                    if estilo == "k" and c:   # el temblor del autotune: saltos cortos de posición
                        for j, salto in enumerate((0.012, -0.008, 0.016, -0.004, 0.0, 0.010, -0.012, 0.0)):
                            t.location = (0.5 + dx + salto * (1 if c == 1 else -1), y)
                            t.keyframe_insert("location", frame=f + FPS_FADE + j * 3)
                y -= altos[k] / 2
            f += dur + HUECO
    # queda activo el idioma elegido la última vez (o inglés); el otro, silenciado
    activo = sc.get("idioma", "en")
    for t in se.strips:
        if t.name.startswith(PREFIJO) and t.name[len(PREFIJO):len(PREFIJO) + 3] in ("EN_", "ES_"):
            t.mute = not t.name.startswith(f"{PREFIJO}{activo.upper()}_")
    return total


sc = bpy.data.scenes[ESCENA]
if sc.sequence_editor is None:
    raise SystemExit(f"La escena {ESCENA!r} no tiene montaje")
deshecho = quitar(sc)
if QUITAR:
    print(f"Placas quitadas; el montaje volvió {deshecho} cuadros atrás.")
else:
    total = poner(sc)
    print(f"Placas puestas: {len(DURACIONES)} placas en {' y '.join(IDIOMAS)}, {total} cuadros "
          f"({total / sc.render.fps:.1f} s). El montaje se corrió {total} cuadros.")
