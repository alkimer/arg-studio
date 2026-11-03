"""Transiciones cinematográficas entre los clips de la intro, en la escena "Edit".

No mueve ni recorta ningún clip: todo se hace con la opacidad (blend_alpha) y el volumen de los
clips, más una placa blanca para la llegada al cielo. Así el montaje y la música quedan donde están.

Se puede correr las veces que haga falta: primero borra las transiciones de una corrida anterior.
Para sacarlas del todo, poner QUITAR = True.

Cada transición dice qué cuenta:
  - "parpadeo": baja a negro un instante, como un parpadeo. La rutina de la mañana, y abrir los ojos
    en el bar.
  - "disolvencia": un clip se funde en el siguiente. Solo donde los clips ya se superponen.
  - "blanco": del negro del choque al blanco, y del blanco al cielo. La muerte.
  - "desde negro" / "a negro": entrar o salir del negro (el despertar en el bar, el final).
  - corte seco: donde la acción sigue (la combi y el piano; la calle del cielo; el bar).
"""
import json
import os

import bpy

ESCENA = "Edit"
QUITAR = False
PREFIJO = "TRANS_"
# El batazo de intro-7.2: segundo del impacto dentro del clip, y la foto fija de ese cuadro
# (sacada con ffmpeg) sobre la que se arma el desmayo, porque el clip corta a negro enseguida.
GOLPE_SEG = 9.0
# El final: el último clip del diálogo del BAR 27, la música debajo del diálogo y la placa de cierre.
# Todo lo que va a pantalla, en inglés (es el video de fundraising).
PRIMER_DIALOGO = "CLIP_1"          # el diálogo del BAR 27: los clips se buscan por el comienzo del nombre
ULTIMO_CLIP = "CLIP_4"             # (CLIP_1_…, CLIP-1-NEW_…, CLIP-4_… valen igual)
FINAL_CORTE_SECO = True            # el chiste del zurdo termina en corte seco a negro, sin fundido
# El empalme 8.1 → 9: cuánto desenfoque tiene intro-9 al entrar (para igualar el final de 8.1) y en
# cuántos cuadros se aclara.
ENFOQUE_DESENFOQUE = 18.0
ENFOQUE_CUADROS = 30
MUSICA_DIALOGO = 0.18  # 2026-10-09: vuelven las voces de los músicos; las voces de Flow están ~16 dB
                       # por debajo de la canción, así que la canción baja debajo del diálogo…
MUSICA_TANGO = 0.25    # 2026-10-14: en el clip del batazo (Gardel, intro-7.3) cantan un tango; la canción
                       # está ~10 dB arriba del clip, así que baja al 25 % (−12 dB) mientras dura.
VOZ_DIALOGO = 2.0      # …y las voces suben al doble (+6 dB). Quedan ~6 dB arriba de la música.
# Las líneas de Cristian se silencian dentro del audio de los clips (Flow le puso una voz que no va;
# la suya se graba aparte). Los tiempos salen de LINEAS en subtitulos_blender.py.
SUBTITULOS = os.path.expanduser("~/PycharmProjects/arg-studio/output/cinematicas/subtitulos_blender.py")
CIERRE_TEXTO = "#SAVETHEMUSIC"
# 2026-10-14 (autor): el cierre es la imagen de La Babosa (logo + #SAVETHEMUSIC), 4 s. Antes era el texto
# CIERRE_TEXTO, y un rato "#LABABOSA" arriba de "#SAVETHEMUSIC". Si falta la imagen, vuelve el texto.
CIERRE_IMAGEN = os.path.expanduser("~/Documents/BlenderProjects/intro_media/la_babosa_cierre.png")
CIERRE_SEG = 4.0
CIERRE_FUENTE = "/System/Library/Fonts/Supplemental/Chalkduster.ttf"
GOLPE_IMG = os.path.expanduser("~/Documents/BlenderProjects/intro_media/intro-7.2_golpe.png")   # 2026-10-09: los archivos del montaje viven junto al .blend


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


def strip(nombre):
    """La tira por su nombre exacto o, si no, el clip cuyo nombre empieza así (sin importar guiones o
    guiones bajos): "CLIP_1" encuentra "CLIP-1-NEW_1080p_….mp4"."""
    se = bpy.data.scenes[ESCENA].sequence_editor
    if nombre in se.strips_all:
        return se.strips_all[nombre]
    norma = lambda t: t.replace("-", "_").upper()
    for x in se.strips_all:
        if x.type == 'MOVIE' and norma(x.name).startswith(norma(nombre)) \
                and not x.name[len(nombre):len(nombre) + 1].isdigit():
            return x
    raise KeyError(f"No está el clip {nombre!r} en el montaje")


def sonido(nombre_clip):
    se = bpy.data.scenes[ESCENA].sequence_editor
    return se.strips_all.get(strip(nombre_clip).name + ".001")


# Curvas que ya existían antes de esta corrida: son animación del autor y no se tocan.
PREVIAS = set()
VALORES = []      # [data_path, valor fijo de antes], para restaurarlo al quitar
CREADAS = []      # data_path de las curvas que crea este script (para poder sacarlas después)
RESPETADOS = []   # (clip, propiedad) que se saltearon porque el autor ya los animó


def ruta(s, prop):
    if isinstance(s, bpy.types.StripTransform):          # el transform de una tira
        return f'{s.path_from_id()}.{prop}'
    return f'sequence_editor.strips_all["{s.name}"].{prop}'


def clave(s, prop, frame, valor):
    r = ruta(s, prop)
    if r in PREVIAS:
        if (s.name, prop) not in RESPETADOS:
            RESPETADOS.append((s.name, prop))
        return
    if r not in CREADAS:
        CREADAS.append(r)
        sc = bpy.data.scenes[ESCENA]
        VALORES.append([r, float(getattr(s, prop))])
    setattr(s, prop, valor)
    s.keyframe_insert(prop, frame=frame)


def opacidad(nombre, puntos):
    s = strip(nombre)
    if ruta(s, "blend_alpha") not in PREVIAS:
        s.blend_type = 'ALPHA_OVER'
    for frame, valor in puntos:
        clave(s, "blend_alpha", frame, valor)


def volumen(nombre, puntos):
    s = sonido(nombre)
    if s is None or s.volume < 0.01:        # clips con el audio apagado: no se tocan
        return
    base = s.volume
    for frame, factor in puntos:
        clave(s, "volume", frame, base * factor)


def canal_libre(se, desde, hasta, debajo_de):
    """El canal más bajo que esté sin silenciar y vacío en ese tramo, debajo del clip dado."""
    for c in range(1, debajo_de):
        if se.channels[c].mute:
            continue
        if all(s.channel != c or s.frame_final_end <= desde or s.frame_final_start >= hasta
               for s in se.strips_all):
            return c
    raise SystemExit("No hay un canal libre debajo del cielo para la placa blanca")


def canal_libre_arriba(se, desde, hasta, encima_de):
    """El primer canal vacío en ese tramo, por encima del clip dado (sin pisar las placas)."""
    for c in list(range(encima_de + 1, 30)) + list(range(60, 128)):
        if se.channels[c].mute:
            continue
        if all(s.channel != c or s.frame_final_end <= desde or s.frame_final_start >= hasta
               for s in se.strips_all):
            return c
    raise SystemExit("No hay canal libre para el desmayo")


def limpiar(sc):
    """Saca solo lo que puso este script: sus tiras y sus curvas. La animación del autor queda."""
    se = sc.sequence_editor
    # por nombre y de a una: al borrar el ajuste, Blender borra solo el desenfoque que cuelga de él
    for nombre in [s.name for s in se.strips if s.name.startswith(PREFIJO)]:
        s = se.strips.get(nombre)
        if s is not None:
            se.strips.remove(s)
    # el estado va como JSON: Blender no guarda listas de textos ni claves de más de 63 caracteres
    estado = json.loads(sc.get("trans_estado", "{}"))
    propias = set(estado.get("curvas", []))
    fcs = curvas(sc)
    for fc in list(fcs or []):
        if PREFIJO in fc.data_path or fc.data_path in propias:
            fcs.remove(fc)
    for r, valor in estado.get("valores", []):   # el valor fijo de antes
        nombre, prop = r.split('"]')[0].split('["')[1], r.rsplit(".", 1)[1]
        s = se.strips_all.get(nombre)
        if s is not None:
            setattr(s.transform if ".transform." in r else s, prop, valor)
    if estado.get("fin"):
        sc.frame_end = estado["fin"]
    sc["trans_estado"] = "{}"
    PREVIAS.clear()
    PREVIAS.update(fc.data_path for fc in (curvas(sc) or []))


def poner(sc):
    se = sc.sequence_editor
    ini = lambda n: strip(n).frame_final_start
    fin = lambda n: strip(n).frame_final_end
    hecho = []

    # 1) placas → imagen de título: aparece desde negro
    g = "Gemini_Generated_Image_thvi1vthvi1vthvi.jpeg"
    if se.channels[strip(g).channel].mute:
        hecho.append("placas → título: la imagen de título está en un canal silenciado; no se tocó")
    else:
        opacidad(g, [(ini(g), 0.0), (ini(g) + 18, 1.0)])
        hecho.append("placas → título: entra desde negro (0,75 s)")

    # 2) título → cama: disolvencia lenta, aprovechando que ya se superponen
    a = ini("intro-1.mp4")
    opacidad("intro-1.mp4", [(a, 0.0), (a + 24, 1.0)])
    hecho.append("título → cama: disolvencia (1 s)")

    # 3-4) cama → espejo → cocina: parpadeos, la rutina medio dormido
    for x, y in (("intro-1.mp4", "intro-2.mp4"), ("intro-2.mp4", "intro-2.5.mp4")):
        c = fin(x)
        opacidad(x, [(c - 5, 1.0), (c, 0.0)])
        opacidad(y, [(c, 0.0), (c + 7, 1.0)])
        volumen(x, [(c - 5, 1.0), (c, 0.0)])
        volumen(y, [(c, 0.0), (c + 7, 1.0)])
    hecho.append("cama → espejo → cocina: parpadeos (≈0,5 s)")

    # 5) cocina → calle: baja a negro un poco más largo, cambio de lugar
    c = fin("intro-2.5.mp4")
    opacidad("intro-2.5.mp4", [(c - 10, 1.0), (c, 0.0)])
    opacidad("intro-3.mp4", [(c, 0.0), (c + 10, 1.0)])
    hecho.append("cocina → calle: a negro y desde negro (≈0,8 s)")

    # 6) combi → piano: corte seco (la acción sigue)
    hecho.append("combi → piano: corte seco")

    # 7) el choque → el cielo: el negro se vuelve blanco y el cielo aparece desde el blanco
    cielo = ini("intro-5-cielo.mp4")
    blanco = se.strips.new_effect(name=PREFIJO + "blanco", type='COLOR',
                                  channel=canal_libre(se, cielo - 10, cielo + 30,
                                                      debajo_de=strip("intro-5-cielo.mp4").channel),
                                  frame_start=cielo - 10, length=10 + 30)
    blanco.color = (1.0, 0.98, 0.92)
    for f, v in ((cielo - 10, 0.0), (cielo, 1.0)):
        clave(blanco, "blend_alpha", f, v)
    opacidad("intro-5-cielo.mp4", [(cielo, 0.0), (cielo + 30, 1.0)])
    volumen("intro-5-cielo.mp4", [(cielo, 0.0), (cielo + 30, 1.0)])
    hecho.append("choque → cielo: del negro al blanco, y el cielo sale del blanco (≈1,7 s)")

    # 8) puerta → calle del cielo: disolvencia sobre la superposición que ya existe. Desde el
    #   cartel del cielo (cartel_cielo_blender.py) el clip está cortado y el final es intro-5-cielo_b.
    puerta = "intro-5-cielo_b.mp4" if "intro-5-cielo_b.mp4" in se.strips_all else "intro-5-cielo.mp4"
    a, b = ini("intro-6.mp4"), fin(puerta)
    opacidad("intro-6.mp4", [(a, 0.0), (b, 1.0)])
    volumen("intro-6.mp4", [(a, 0.0), (b, 1.0)])
    volumen(puerta, [(a, 1.0), (b, 0.0)])
    hecho.append(f"puerta → Salón de los Decapitados: disolvencia ({(b - a) / 24:.1f} s)")

    # 9-10) calle del cielo y el bar: cortes secos (caminata continua; empalme sobre el bar).
    # El sonido sí se funde 4 cuadros a cada lado, para que el corte no haga "clic".
    for x, y in (("intro-6.mp4", "intro-6.5.mp4"), ("intro-6.5.mp4", "intro-7.2.mp4")):
        c = fin(x)
        volumen(x, [(c - 4, 1.0), (c, 0.0)])
        volumen(y, [(c, 0.0), (c + 4, 1.0)])
    hecho.append("decapitados → galería → bar y Poe: cortes secos, con el sonido fundido 4 cuadros")

    # 11) EL DESMAYO: el batazo de intro-7.2 → negro → se despierta en el bar (intro-7.6)
    #   El clip corta a negro apenas después del golpe, así que el desmayo se arma sobre una foto
    #   fija del cuadro del impacto (GOLPE_IMG): destello, sacudón, la imagen se inclina y se
    #   acerca, pierde color, se desenfoca y los párpados se cierran a los tumbos. La canción se
    #   aleja. Negro. Y el despertar al revés: los ojos se abren a los tumbos, desenfocado.
    H = ini("intro-7.2.mp4") + round(GOLPE_SEG * sc.render.fps)     # cuadro del impacto
    W = H + 44                                                          # empieza a despertar
    tope = strip("intro-7.6.mp4").channel

    def nueva(nombre, tipo, desde, largo, encima=None, **kw):
        c = canal_libre_arriba(se, desde, desde + largo, encima_de=encima or tope)
        return se.strips.new_effect(name=PREFIJO + nombre, type=tipo, channel=c,
                                    frame_start=desde, length=largo, **kw)

    if GOLPE_IMG and os.path.exists(GOLPE_IMG):
        foto = se.strips.new_image(name=PREFIJO + "golpe_foto", filepath=GOLPE_IMG,
                                   channel=canal_libre_arriba(se, H, W, encima_de=tope),
                                   frame_start=H, fit_method='FIT')
        foto.frame_final_duration = W - H
    ajuste = nueva("golpe_ajuste", 'ADJUSTMENT', H, W - H)
    for k, (dx, dy) in enumerate(((0, 0), (22, -14), (-18, 10), (14, 8), (-9, -6), (5, 3), (0, 0))):
        clave(ajuste.transform, "offset_x", H + k * 2, dx)           # el sacudón del golpe
        clave(ajuste.transform, "offset_y", H + k * 2, dy)
    clave(ajuste.transform, "rotation", H + 6, 0.0)                  # la cabeza que se va
    clave(ajuste.transform, "rotation", W, -0.12)
    for prop in ("scale_x", "scale_y"):        # arranca un poco acercada: el sacudón no muestra el borde
        clave(ajuste.transform, prop, H, 1.06)
        clave(ajuste.transform, prop, W, 1.18)
    clave(ajuste, "color_saturation", H + 4, 1.0)
    clave(ajuste, "color_saturation", W - 10, 0.15)
    desenfoque = nueva("golpe_blur", 'GAUSSIAN_BLUR', H, W - H, input1=ajuste)
    for f, t in ((H + 4, 0.0), (H + 18, 18.0), (W, 45.0)):
        clave(desenfoque, "size_x", f, t)
        clave(desenfoque, "size_y", f, t)
    destello = nueva("golpe_destello", 'COLOR', H, 4)
    destello.color = (1.0, 0.97, 0.9)
    for f, v in ((H, 0.9), (H + 4, 0.0)):
        clave(destello, "blend_alpha", f, v)
    parpados = nueva("golpe_parpados", 'COLOR', H, W - H)            # negro que se cierra a tumbos
    parpados.color = (0, 0, 0)
    for f, v in ((H + 6, 0.0), (H + 12, 0.7), (H + 15, 0.15), (H + 21, 0.85), (H + 24, 0.45),
                 (H + 31, 1.0), (W, 1.0)):
        clave(parpados, "blend_alpha", f, v)
    m = se.strips_all["del olvido-guasones.mp3"]                     # el mundo se aleja
    base_m = m.volume
    t = ini("intro-7.2.mp4")                                          # el tango del clip, que se oiga
    clave(m, "volume", t - 12, base_m)
    clave(m, "volume", t + 12, base_m * MUSICA_TANGO)
    clave(m, "volume", H, base_m * MUSICA_TANGO)
    clave(m, "volume", H + 30, base_m * 0.2)
    clave(m, "volume", W + 10, base_m * 0.2)
    clave(m, "volume", W + 60, base_m)
    hecho.append(f"batazo → desmayo (cuadro {H}): destello, sacudón, se inclina, pierde color, "
                 "desenfoque, párpados a los tumbos, la música se aleja (≈1,8 s)")

    # el despertar: los ojos se abren a los tumbos, desenfocados, y se aclara
    a = ini("intro-7.6.mp4")
    opacidad("intro-7.6.mp4", [(a, 0.0), (W, 0.0), (W + 6, 0.5), (W + 9, 0.15), (W + 16, 0.75),
                               (W + 20, 0.4), (W + 30, 1.0)])
    volumen("intro-7.6.mp4", [(W, 0.0), (W + 30, 1.0)])
    aj2 = nueva("despertar_ajuste", 'ADJUSTMENT', W, 40)
    bl2 = nueva("despertar_blur", 'GAUSSIAN_BLUR', W, 40, input1=aj2)
    for f, t in ((W, 30.0), (W + 22, 10.0), (W + 40, 0.0)):
        clave(bl2, "size_x", f, t)
        clave(bl2, "size_y", f, t)
    hecho.append("→ se despierta en el bar (intro-7.6): abre los ojos a los tumbos y se enfoca (≈1,7 s)")

    # 12) le sacan la bolsa → lo que ve (intro-8.1): parpadeo doble, abre los ojos
    c, d = fin("intro-7.6.mp4"), ini("intro-8.1.mp4")
    opacidad("intro-7.6.mp4", [(W + 30, 1.0), (c - 4, 1.0), (c, 0.0)])
    opacidad("intro-8.1.mp4", [(d, 0.0), (d + 3, 0.6), (d + 6, 0.1), (d + 14, 1.0)])
    hecho.append("bolsa → los del bar (intro-8.1): parpadeo doble, como abrir los ojos")

    # 12b) los del bar (intro-8.1) → el trato (intro-9). El autor corta 8.1 con la vista medio
    #   desenfocada, a mitad de un parpadeo: intro-9 arranca igual de desenfocado, entra fundido sobre
    #   los cuadros en que se pisan, y se aclara de a poco. Así no se nota el empalme.
    e = ini(PRIMER_DIALOGO)
    pisada = max(1, fin("intro-8.1.mp4") - e)          # los cuadros en que los dos clips se pisan
    opacidad(strip(PRIMER_DIALOGO).name, [(e, 0.0), (e + pisada, 1.0)])
    aj3 = nueva("enfoque_ajuste", 'ADJUSTMENT', e, ENFOQUE_CUADROS,
                encima=strip(PRIMER_DIALOGO).channel)
    bl3 = nueva("enfoque_blur", 'GAUSSIAN_BLUR', e, ENFOQUE_CUADROS, input1=aj3,
                encima=strip(PRIMER_DIALOGO).channel)
    for f, t in ((e, ENFOQUE_DESENFOQUE), (e + pisada + 6, ENFOQUE_DESENFOQUE * 0.8),
                 (e + ENFOQUE_CUADROS * 2 // 3, ENFOQUE_DESENFOQUE * 0.2), (e + ENFOQUE_CUADROS, 0.0)):
        clave(bl3, "size_x", f, t)
        clave(bl3, "size_y", f, t)
    hecho.append(f"los del bar → el trato: {strip(PRIMER_DIALOGO).name} entra desenfocado como termina 8.1 y se aclara "
                 f"({ENFOQUE_CUADROS / 24:.1f} s)")

    # 12b2) el trato, CLIP_1 → CLIP_2: los dos encuadres no empalman (el 2 arranca un 20 % más cerca y
    #   con otras poses). Probados y descartados por el autor (2026-10-09): fundido cruzado de 8 y 12
    #   cuadros, acercamiento al encuadre siguiente + fundido de 6 ("sigue muy fea"), y el parpadeo
    #   doble de la entrada a intro-8.1 ("no me gustó"). Ahora: fundido a negro y desde negro.
    c = fin("CLIP_1")
    opacidad(strip("CLIP_1").name, [(c - 10, 1.0), (c, 0.0)])
    opacidad(strip("CLIP_2").name, [(c, 0.0), (c + 1, 0.0), (c + 11, 1.0)])
    hecho.append("el trato, CLIP_1 → CLIP_2: fundido a negro y desde negro (≈0,9 s)")

    # 12c) el trato, CLIP_2 → CLIP_3: los dos clips arrancan con otro encuadre y otras poses, y el corte
    #   se veía como un salto. Como es la mirada de Cristian, se tapa con un parpadeo corto (≈0,4 s).
    #   El sonido no se toca: el diálogo sigue de corrido.
    c = ini("CLIP_3")
    opacidad(strip("CLIP_2").name, [(c - 4, 1.0), (c, 0.0)])
    opacidad(strip("CLIP_3").name, [(c, 0.0), (c + 2, 0.0), (c + 7, 1.0)])
    hecho.append("el trato, CLIP_2 → CLIP_3: parpadeo corto en vez del salto (≈0,4 s)")

    # 12d) la misión (2026-11-01): CLIP_3 → CLIP_M1 y CLIP_M2 → CLIP_NO (la cola de CLIP_3) cambian de
    #   encuadre; se tapan con el mismo parpadeo corto. CLIP_M1 → CLIP_M2 y CLIP_NO → CLIP_4 empalman
    #   solos: corte seco.
    for x, y in (("CLIP_3", "CLIP_M1"), ("CLIP_M2", "CLIP_NO")):
        if not any(s.name.replace("-", "_").upper().startswith(y) for s in se.strips_all):
            continue
        c = ini(y)
        opacidad(strip(x).name, [(c - 4, 1.0), (c, 0.0)])
        opacidad(strip(y).name, [(c, 0.0), (c + 2, 0.0), (c + 7, 1.0)])
        hecho.append(f"la misión, {x} → {y}: parpadeo corto (≈0,4 s)")

    # 13) el trato (intro-9, 10 y 11): la canción baja y queda de fondo mientras hablan
    m = se.strips_all["del olvido-guasones.mp3"]
    base = m.volume
    dialogo, z = ini(PRIMER_DIALOGO), fin(ULTIMO_CLIP)
    clave(m, "volume", dialogo - 24, base)
    clave(m, "volume", dialogo, base * MUSICA_DIALOGO)
    clave(m, "volume", z - 24, base * MUSICA_DIALOGO)
    hecho.append(f"el trato: la canción baja al {MUSICA_DIALOGO:.0%} debajo del diálogo")

    # 13b) las voces del trato: suenan los músicos, más fuerte; Cristian, en silencio
    import ast
    arbol = ast.parse(open(SUBTITULOS).read())
    lineas = next(ast.literal_eval(n.value) for n in arbol.body
                  if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "LINEAS")
    lineas = [l for l in lineas if l[0].upper().startswith("CLIP")]   # solo el BAR 27, no la intro
    fps = sc.render.fps
    for clip in dict.fromkeys(c for c, *_ in lineas):
        snd = sonido(clip)
        if snd is None:
            continue
        snd.mute = False
        c0, c1 = ini(clip), fin(clip)
        propias = sorted((a, b, q) for c, a, b, q, _ in lineas if c == clip)
        ventanas = []
        for i, (a, b, q) in enumerate(propias):
            if q != "CRISTIAN":
                continue
            antes = max([bb for aa, bb, qq in propias[:i] if qq != "CRISTIAN"] + [0.0])
            despues = min([aa for aa, bb, qq in propias[i + 1:] if qq != "CRISTIAN"] + [99.0])
            ventanas.append((c0 + round(max(antes, a - 0.3) * fps), c0 + round(min(despues, b + 0.6) * fps)))
        dentro = lambda f: any(lo <= f <= hi for lo, hi in ventanas)
        puntos = {c0: 0.0 if dentro(c0) else VOZ_DIALOGO}
        for lo, hi in ventanas:
            puntos.update({lo: 0.0, hi: 0.0})
            for f in (lo - 3, hi + 3):
                if c0 <= f <= c1 and not dentro(f):
                    puntos[f] = VOZ_DIALOGO
        if not dentro(c1):
            puntos[c1] = VOZ_DIALOGO                     # la última clave queda arriba
        for f in sorted(puntos):
            clave(snd, "volume", f, puntos[f])
    hecho.append(f"el trato: las voces de los músicos al {VOZ_DIALOGO:.0%}; las de Cristian, en silencio")

    # 14) final: a negro, la canción vuelve a subir, placa de cierre, y la canción se apaga
    ultimo = strip(ULTIMO_CLIP).name
    if FINAL_CORTE_SECO:
        volumen(ultimo, [(z - 4, 1.0), (z, 0.0)])          # solo el sonido, para que no haga clic
    else:
        opacidad(ultimo, [(z - 24, 1.0), (z, 0.0)])
        volumen(ultimo, [(z - 24, 1.0), (z, 0.0)])
    clave(m, "volume", z + 8, base)
    ini_c = z + 12
    fin_c = ini_c + round(CIERRE_SEG * sc.render.fps)
    c = canal_libre_arriba(se, ini_c, fin_c, encima_de=1)
    if CIERRE_IMAGEN and os.path.exists(CIERRE_IMAGEN):     # la placa de La Babosa (2026-10-14)
        t = se.strips.new_image(name=PREFIJO + "cierre", filepath=CIERRE_IMAGEN, channel=c,
                                frame_start=ini_c, fit_method='FIT')
        t.frame_final_duration = fin_c - ini_c
    else:
        t = se.strips.new_effect(name=PREFIJO + "cierre", type='TEXT', channel=c,
                                 frame_start=ini_c, length=fin_c - ini_c)
        t.text = CIERRE_TEXTO
        t.font = next((f for f in bpy.data.fonts
                       if bpy.path.abspath(f.filepath) == CIERRE_FUENTE), None) \
            or bpy.data.fonts.load(CIERRE_FUENTE)
        t.font_size = 144
        t.color = (0.894, 0.863, 0.784, 1.0)          # el hueso de las placas
        t.location = (0.5, 0.5)
        t.alignment_x = 'CENTER'
        t.anchor_x = 'CENTER'
        t.anchor_y = 'CENTER'
    t.blend_type = 'ALPHA_OVER'
    for f, v in ((ini_c, 0.0), (ini_c + 12, 1.0), (fin_c - 12, 1.0), (fin_c, 0.0)):
        clave(t, "blend_alpha", f, v)
    clave(m, "volume", fin_c - 36, base)
    clave(m, "volume", fin_c, 0.0)
    fin_original = sc.frame_end
    sc.frame_end = fin_c + 12
    hecho.append(f"final: {'corte seco' if FINAL_CORTE_SECO else 'fundido'} a negro, {CIERRE_TEXTO} ({CIERRE_SEG:.0f} s) con la canción arriba, "
                 f"y la canción se apaga. La escena termina en {sc.frame_end} (antes {fin_original})")
    sc["trans_estado"] = json.dumps({"curvas": CREADAS, "valores": VALORES, "fin": fin_original})
    for nombre, prop in RESPETADOS:
        hecho.append(f"respetado: {nombre} ya tenía su propia animación de {prop}; no se tocó")
    return hecho


sc = bpy.data.scenes[ESCENA]
limpiar(sc)
if QUITAR:
    print("Transiciones quitadas.")
else:
    for h in poner(sc):
        print("·", h)
