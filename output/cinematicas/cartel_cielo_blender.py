"""La llegada al cielo: Cristian se para frente a la reja, lee, duda y entra.

Pedido del autor (2026-10-09): en intro-5-cielo, cuando Cristian está parado frente a la reja,
aparece "Heaven of premature deaths?", para que se entienda que está en la entrada del cielo.
Con el estilo de las últimas placas (Chalkduster, hueso), y la imagen se oscurece un poco mientras
está, para que se lea como las placas sobre negro.

Pone el cartel en los dos idiomas (CARTEL_EN_…, CARTEL_ES_…; idioma_blender.py elige cuál) y el velo
(CARTEL_velo). Se puede correr las veces que haga falta: siempre los rehace.
"""
import bpy

ESCENA = "Edit"
CLIP_B = "intro-5-cielo_b.mp4"
CUADRO = 1706                   # cuadro del montaje (frente a la reja, antes de que se abra)

PREFIJO = "CARTEL_"
TEXTOS = {"en": "Heaven of premature deaths?", "es": "¿El cielo de las muertes prematuras?"}
CARTEL_DESDE = 0                # cuadros después de CUADRO
CARTEL_DURA = 44                # se va cuando la reja ya se está abriendo (≈1,8 s)
FUNDIDO = 6
FUENTE = "/System/Library/Fonts/Supplemental/Chalkduster.ttf"   # la de las placas
HUESO = (0.894, 0.863, 0.784, 1.0)
TAMANO = 46                     # 2026-10-09: abajo, como un subtítulo (mismo tamaño y altura)
ALTURA = 0.075                  # la de los subtítulos (0 = abajo)
VELO = 0.0                      # sin velo: como subtítulo lo hace legible el borde (antes 0.45)

sc = bpy.data.scenes[ESCENA]
se = sc.sequence_editor
hecho = []


def fuente(path):
    for f in bpy.data.fonts:
        if bpy.path.abspath(f.filepath) == path:
            return f
    return bpy.data.fonts.load(path)


# (2026-10-09) El congelado de 1 s se probó y el autor lo sacó a mano: no le gustó. El cartel va
# sobre el clip en movimiento. El clip quedó cortado en dos (intro-5-cielo / intro-5-cielo_b) y así
# se deja: transiciones_blender.py ya usa la segunda mitad para la disolvencia de la puerta.

# 3) el cartel, en los dos idiomas
for nombre in [x.name for x in se.strips if x.name.startswith(PREFIJO)]:
    se.strips.remove(se.strips[nombre])
ini = CUADRO + CARTEL_DESDE
fin = ini + CARTEL_DURA
activo = sc.get("idioma", "en")
for idioma, texto in TEXTOS.items():
    canal = next(c for c in range(60, 128)
                 if all(x.channel != c or x.frame_final_end <= ini or x.frame_final_start >= fin
                        for x in se.strips_all))
    t = se.strips.new_effect(name=f"{PREFIJO}{idioma.upper()}_cielo", type='TEXT', channel=canal,
                             frame_start=ini, length=fin - ini)
    t.text = texto
    t.font = fuente(FUENTE)
    t.font_size = TAMANO
    t.color = HUESO
    t.use_outline = True                    # como los subtítulos
    t.outline_color = (0, 0, 0, 1)
    t.outline_width = 0.06
    t.use_shadow = True
    t.shadow_color = (0, 0, 0, 0.6)
    t.location = (0.5, ALTURA)
    t.alignment_x = 'CENTER'
    t.anchor_x = 'CENTER'
    t.anchor_y = 'BOTTOM'
    t.blend_type = 'ALPHA_OVER'
    for f, a in ((ini, 0.0), (ini + FUNDIDO, 1.0), (fin - FUNDIDO, 1.0), (fin, 0.0)):
        t.blend_alpha = a
        t.keyframe_insert("blend_alpha", frame=f)
    t.mute = idioma != activo
if VELO > 0:
    # el velo: la imagen se oscurece mientras está el cartel, para que se lea como las placas (sobre negro)
    canal = next(c for c in range(20, 60)
                 if all(x.channel != c or x.frame_final_end <= ini or x.frame_final_start >= fin
                        for x in se.strips_all) and c > se.strips_all[CLIP_B].channel)
    velo = se.strips.new_effect(name=f"{PREFIJO}velo", type='COLOR', channel=canal,
                                frame_start=ini, length=fin - ini)
    velo.color = (0, 0, 0)
    velo.blend_type = 'ALPHA_OVER'
    for f, a in ((ini, 0.0), (ini + FUNDIDO * 2, VELO), (fin - FUNDIDO, VELO), (fin, 0.0)):
        velo.blend_alpha = a
        velo.keyframe_insert("blend_alpha", frame=f)
hecho.append(f"cartel \"{TEXTOS['en']}\" de {ini} a {fin}, con la imagen oscurecida al {VELO:.0%} "
             f"(idioma activo: {activo})")
for h in hecho:
    print("·", h)
