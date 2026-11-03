"""El final de la intro v2 "placas al beat": de las notas de fuego al cierre, con el gameplay real de la morgue.

Cristian se levanta de la camilla (animación) y, mirando a cámara, "Who the fuck is Alice?"; después, tomas reales
del juego en Unity (grabaciones del autor con Cmd+Shift+5, pasadas a 24 cuadros en intro_media/gameplay/): camina,
la ventana, el porro en el cajón, el intercomunicador (imagen quieta del juego) y la camilla. Cierra el póster.

Los diálogos son solo del trailer (no existen en el juego), en inglés, a lo LucasArts: texto de color arriba del que
habla (CARTEL_EN_GP_*), y cada uno con su subtítulo en castellano exactamente al mismo tiempo (SUB_ES_GP_*). Donde el
juego muestra sus textos en castellano, la imagen se acerca para dejarlos fuera de cuadro. Algunas tomas terminan en
su último cuadro congelado (un PNG) para que se alcance a leer la frase.

Al final de todo, el póster de La Babosa (el mismo que abre el video).

Rehace el tramo entero cada vez que se corre: borra lo que había después de las notas de fuego y lo vuelve a armar.
"""
import bpy

ESCENA = "Edit"
MEDIA = "//intro_media/gameplay/"
FUENTE = "/System/Library/Fonts/Supplemental/Rockwell.ttc"
BLANCO, AMARILLO = (1.0, 1.0, 1.0, 1.0), (1.0, 0.84, 0.25, 1.0)
CANAL_IMAGEN, CANAL_SONIDO, CANAL_TEXTO, CANAL_SUB = 33, 34, 35, 59
ANTES_DEL_CIERRE = 12        # negro entre la última toma y el póster
POSTER, LARGO_POSTER, FUNDIDO_POSTER = "//intro_media/poster_la_babosa.png", 120, 12

# (archivo, desde s, hasta s, zoom, (offset x, y), congelado (png, cuadros) | None, sonido, [líneas])
# línea: (desde s, hasta s, contados desde que empieza la toma, texto, subtítulo, x, y, ancho, color)
TOMAS = [
    # 2026-11-03 (autor): versión nueva del clip, entero; termina parado entre las camillas, mirando a cámara
    ("se_levanta_camilla_v2.mp4", 0.0, 9.92, 1.0, (0, 0), ("levanta_fin_v2.png", 36), True, [
        (8.0, 11.42, "Who the fuck is Alice?", "CRISTIAN: ¿Quién carajo es Alice?", 0.43, 0.71, 0.36, BLANCO)]),
    # 2026-11-03 (autor): "camina hacia ventana 2.mov" en vez de gameplay_1; 1,2: el mismo tamaño que el congelado
    ("camina_ventana_2.mp4", 0.0, 3.54, 1.2, (10, 8), None, True, []),
    # 2026-11-03: el autor sacó la toma de la ventana ("Locked. Like my career.") a mano en el .blend
    ("gameplay_porro.mp4", 5.6, 7.65, 1.6, (31, -177), ("porro_con_encendedor.png", 50), True, [
        (0.3, 4.0, "One love. One lighter. Jah provides, mon.", "CRISTIAN: Un amor. Un encendedor. Jah provee, hermano.",
         0.5, 0.84, 0.8, BLANCO)]),
    # el intercomunicador: la imagen quieta del juego, no el video (pedido del autor), con un acercamiento lento.
    # 2026-11-03: con voces (VOZ_CHOFER_intercom.wav: Gemini TTS "Charon" con filtro de intercomunicador;
    # VOZ_CRISTIAN_intercom.wav: Gemini TTS pasada por Seed-VC con la voz de CRISTIAN_01-05). Se agregan a mano.
    ("intercomunicador.jpg", 0.0, 9.62, 1.0, (0, 0), None, False, [
        (0.33, 5.71, "AMBULANCE DRIVER (intercom): You were dead, man. Clinically. Like your band's Spotify numbers.",
         "CHOFER DE LA AMBULANCIA (por el intercomunicador): Estabas muerto, loco. Clínicamente. Como los números de tu "
         "banda en Spotify.", 0.5, 0.85, 0.8, AMARILLO),
        (5.96, 9.29, "Hey! We had twelve monthly listeners.", "CRISTIAN: ¡Ey! Teníamos doce oyentes mensuales.",
         0.83, 0.68, 0.3, BLANCO)]),
    # 2026-11-03: con la voz de Cristian (VOZ_CRISTIAN_rocknroll_v2.wav, comprimida; Guasones baja a 0,1; Gemini TTS + Seed-VC; se agrega a mano)
    ("gameplay_4.mp4", 0.0, 5.95, 1.0, (0, 0), ("camilla_fin.png", 88), True, [
        (4.58, 9.38, "Rock 'n' roll never dies. Apparently, neither do I.",
         "CRISTIAN: El rock and roll nunca muere. Parece que yo tampoco.", 0.72, 0.665, 0.42, BLANCO)]),
]
PREFIJOS = ("POSTER_final", "GP_", "CARTEL_EN_GP_", "SUB_ES_GP_", "se_levanta_camilla", "cristian_confundido")
ESTILO_SUB = ("font", "font_size", "color", "use_outline", "outline_color", "outline_width", "use_shadow",
              "shadow_color", "location", "wrap_width", "alignment_x", "anchor_x", "anchor_y", "use_box", "blend_type")


def curvas(sc):
    from bpy_extras import anim_utils
    ad = sc.animation_data
    return anim_utils.action_get_channelbag_for_slot(ad.action, ad.action_slot).fcurves


def claves(s, prop, pares, objeto=None):
    for f, v in pares:
        setattr(objeto or s, prop, v)
        (objeto or s).keyframe_insert(prop, frame=f)


sc = bpy.data.scenes[ESCENA]
se = sc.sequence_editor
fps = sc.render.fps
ancho_cuadro = sc.render.resolution_x
fuente = next((f for f in bpy.data.fonts if bpy.path.abspath(f.filepath) == FUENTE), None) or bpy.data.fonts.load(FUENTE)
modelo = se.strips_all["SUB_ES_03_JANIS"]
DESDE = se.strips_all["fiery_notes_morgue.mp4"].frame_final_end   # donde terminan las notas de fuego
subs_es = sc.get("idioma_subtitulos", "en") == "es"
placas_en = sc.get("idioma", "en") == "en"

# 1) fuera lo que había: las tomas, sus textos y sus claves
fuera = {s.name for s in se.strips_all if s.name.startswith(PREFIJOS)}
for fc in list(curvas(sc)):
    if '"' in fc.data_path and fc.data_path.split('"')[1] in fuera:
        curvas(sc).remove(fc)
for n in fuera:
    se.strips.remove(se.strips_all[n])


def ubicar(v, zoom, ox, oy):
    v.transform.scale_x = v.transform.scale_y = zoom * ancho_cuadro / v.elements[0].orig_width
    v.transform.offset_x, v.transform.offset_y = ox, oy


# 2) las tomas, una detrás de otra
t = DESDE
n = 0
for k, (arch, a, b, zoom, (ox, oy), congela, con_sonido, lineas) in enumerate(TOMAS, 1):
    ini = t
    largo = round((b - a) * fps)
    if arch.endswith(".jpg"):
        v = se.strips.new_image(f"GP_{k}", MEDIA + arch, CANAL_IMAGEN, t)
        v.frame_final_end = t + largo
        base = ancho_cuadro / v.elements[0].orig_width
        for f, z in ((t, 1.0), (t + largo, 1.06)):
            v.transform.scale_x = v.transform.scale_y = base * z
            v.transform.keyframe_insert("scale_x", frame=f)
            v.transform.keyframe_insert("scale_y", frame=f)
    else:
        off = round(a * fps)
        v = se.strips.new_movie(f"GP_{k}", MEDIA + arch, CANAL_IMAGEN, t - off)
        v.frame_offset_start = off
        v.frame_final_end = t + largo
        ubicar(v, zoom, ox, oy)
        if con_sonido:
            s = se.strips.new_sound(f"GP_{k}.snd", MEDIA + arch, CANAL_SONIDO, t - off)
            s.frame_offset_start = off
            s.frame_final_end = t + largo
            s.volume = 3.0 if k == 1 else 0.6   # en la 1 Cristian dice "Who the fuck is Alice?" en el clip
    if k == 1:   # de las notas de fuego (que se van a negro) a la primera toma
        claves(v, "blend_alpha", [(t, 0.0), (t + 6, 1.0)])
    t += largo
    if congela:
        png, cuadros = congela
        q = se.strips.new_image(f"GP_{k}_quieto", MEDIA + png, CANAL_IMAGEN, t)
        q.frame_final_end = t + cuadros
        ubicar(q, zoom, ox, oy)
        t += cuadros
    for (la, lb, txt, es, x, y, ancho, color) in lineas:
        n += 1
        a_, b_ = ini + round(la * fps), min(ini + round(lb * fps), t)
        c = se.strips.new_effect(name=f"CARTEL_EN_GP_{n}", type='TEXT', channel=CANAL_TEXTO, frame_start=a_,
                                 length=b_ - a_)
        c.text, c.font, c.font_size, c.color = txt, fuente, 54, color
        c.location = (x, y)
        c.alignment_x = c.anchor_x = 'CENTER'
        c.anchor_y = 'BOTTOM'
        c.wrap_width = ancho
        c.use_outline, c.outline_color, c.outline_width = True, (0, 0, 0, 1), 0.12
        c.use_shadow, c.shadow_color = True, (0, 0, 0, 0.8)
        c.blend_type = 'ALPHA_OVER'
        c.mute = not placas_en
        sub = se.strips.new_effect(name=f"SUB_ES_GP_{n}", type='TEXT', channel=CANAL_SUB, frame_start=a_,
                                   length=b_ - a_)
        for p in ESTILO_SUB:
            if hasattr(modelo, p):
                val = getattr(modelo, p)
                setattr(sub, p, tuple(val) if hasattr(val, "__len__") and not isinstance(val, str) else val)
        sub.text = es
        sub.mute = not subs_es
        for s in (c, sub):
            claves(s, "blend_alpha", [(a_, 0.0), (a_ + 3, 1.0), (b_ - 3, 1.0), (b_, 0.0)])

# 3) el póster, después de la última toma (2026-11-03, autor: sin los #SAVETHEMUSIC / #LABABOSA de antes);
#    Guasones se apaga con él
cierre = t + ANTES_DEL_CIERRE
po = se.strips.new_image("POSTER_final", POSTER, CANAL_IMAGEN, cierre)
po.frame_final_end = fin = cierre + LARGO_POSTER
claves(po, "blend_alpha", [(cierre, 0.0), (cierre + FUNDIDO_POSTER, 1.0), (fin - 30, 1.0), (fin, 0.0)])
for fc in curvas(sc):
    if "del olvido-guasones" in fc.data_path and fc.data_path.endswith("volume"):
        for kp in [kp for kp in fc.keyframe_points if kp.co[0] > DESDE][::-1]:
            fc.keyframe_points.remove(kp)
        fc.keyframe_points.insert(fin - 48, 1.0)
        fc.keyframe_points.insert(fin, 0.0)
        fc.update()
sc.frame_end = fin

print(f"Final: tomas {DESDE}-{t} ({(t - DESDE) / fps:.1f} s), póster {cierre}-{fin} "
      f"({sc.frame_end / fps:.1f} s). {n} líneas.")
