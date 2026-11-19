"""Transiciones más profesionales entre clips: reemplaza las bajadas a negro rápidas (opacidad lineal de
los clips) por dos recursos, según lo que cuenta cada corte.

- PARPADEO (la mirada de Cristian): dos párpados negros con borde curvo y difuminado bajan y suben
  sobre el corte, con desenfoque y un poco de oscurecimiento mientras se cierran. Cierra rápido, abre
  más lento, como un parpadeo real.
- FUNDIDO (cambio de lugar): un negro encima que sube y baja con curva suave (ease in / ease out).

No mueve ni recorta clips. Saca las claves de opacidad de los clips que tapan esos cortes, para que la
transición quede a cargo de las tiras nuevas (prefijo PARP_). Las transiciones dramáticas (desmayo,
choque del piano, blanco del cielo) no se tocan.

Uso: Blender -b "<origen>.blend" --python parpadeos_blender.py -- "<destino>.blend" ["<video sin .mp4>"]
Sin el segundo argumento, solo guarda el .blend y saca cuadros de prueba a PRUEBAS (si está definido).
"""
import os
import re
import sys

import bpy
import numpy as np

ESCENA = "Edit"
PREFIJO = "PARP_"
MEDIA = os.path.expanduser("~/Documents/BlenderProjects/intro_media")

# Parpadeo: cuadros cerrando, cerrado, abriendo (24 fps). Un parpadeo real dura ~0,3-0,4 s.
CIERRA, CERRADO, ABRE = 5, 2, 8
BLUR_MAX = 14.0      # desenfoque en el punto cerrado
OSCURO = 0.55        # brillo de la imagen con el ojo casi cerrado
PLUMA = 110          # px de difuminado del borde del párpado
CURVA = 60           # px que baja el centro del párpado respecto de los costados

# Fundido a negro: cuadros bajando, en negro, subiendo
F_BAJA, F_NEGRO, F_SUBE = 12, 3, 14

# (clip que termina, clip que empieza, tipo). Los nombres se buscan por el comienzo.
CORTES = [
    ("intro-1.mp4", "intro-2.mp4", "parpadeo"),            # la rutina medio dormido
    ("intro-2.mp4", "intro-2.5_kelin_tv.mp4", "parpadeo"),
    ("intro-2.5_kelin_tv.mp4", "intro-3.mp4", "fundido"),  # de la cocina a la calle
    ("intro-7.6.mp4", "intro-8.1.mp4", "despertar"),       # le sacan la bolsa: cierra, negro, abre a tumbos
    ("CLIP-1.2", "CLIP-2.1", "parpadeo"),                  # el diálogo del BAR 27, por los ojos de Cristian
    ("CLIP-2.1", "CLIP_3", "parpadeo"),
    ("CLIP_3", "CLIP-M1", "parpadeo"),
    ("CLIP-M1", "CLIP-M2", "parpadeo"),
    ("CLIP-M2", "CLIP_NO", "parpadeo"),
    ("fiery_notes_morgue.mp4", "GP_1", "fundido"),         # de las notas de fuego a la morgue
    ("GP_6_quieto", "POSTER_final", "al_poster"),          # el último plano se va a negro suave
]

args = sys.argv[sys.argv.index("--") + 1:]
destino = args[0]
video = args[1] if len(args) > 1 else None

sc = bpy.data.scenes[ESCENA]
se = sc.sequence_editor
W, H = sc.render.resolution_x, sc.render.resolution_y
act = sc.animation_data.action
fcs = act.fcurves if hasattr(act, "fcurves") else None
if fcs is None:
    from bpy_extras import anim_utils
    fcs = anim_utils.action_get_channelbag_for_slot(act, sc.animation_data.action_slot).fcurves


def strip(nombre):
    if nombre in se.strips_all:
        return se.strips_all[nombre]
    n = lambda t: t.replace("-", "_").upper()
    for s in se.strips_all:
        if s.type in ("MOVIE", "IMAGE") and n(s.name).startswith(n(nombre)):
            return s
    raise KeyError(nombre)


def quitar_opacidad(s, desde, hasta):
    """Saca las claves de opacidad del clip en esa ventana; si no le queda ninguna, opacidad fija 1."""
    ruta = f'sequence_editor.strips_all["{s.name}"].blend_alpha'
    for fc in [f for f in fcs if f.data_path == ruta]:
        for k in reversed(list(fc.keyframe_points)):
            if desde <= k.co[0] <= hasta:
                fc.keyframe_points.remove(k)
        if len(fc.keyframe_points) == 0:
            fcs.remove(fc)
            s.blend_alpha = 1.0
        else:
            fc.update()


def canal(desde, hasta, minimo=45, maximo=57):
    for c in range(minimo, maximo + 1):
        if se.channels[c].mute:
            continue
        if all(s.channel != c or s.frame_final_end <= desde or s.frame_final_start >= hasta for s in se.strips_all):
            return c
    if minimo == maximo:
        return None
    raise SystemExit(f"Sin canal libre entre {minimo} y {maximo} para {desde}-{hasta}")


def claves(obj, prop, puntos):
    for f, v in puntos:
        setattr(obj, prop, v)
        obj.keyframe_insert(prop, frame=f)


def imagen_parpado(nombre, arriba):
    """PNG del tamaño del cuadro: negro en una mitad, con el borde curvo y difuminado."""
    ruta = os.path.join(MEDIA, nombre)
    x = np.linspace(-1, 1, W)
    borde = H / 2 + CURVA * (1 - x ** 2)                 # desde el borde del párpado, en px
    y = np.arange(H)[:, None]                            # 0 = arriba del cuadro
    a = np.clip((borde[None, :] + PLUMA - y) / PLUMA, 0, 1)
    a = a * a * (3 - 2 * a)                              # borde suave (smoothstep)
    if not arriba:
        a = a[::-1]
    px = np.zeros((H, W, 4), np.float32)
    px[..., 3] = a
    img = bpy.data.images.new(nombre, W, H, alpha=True)
    img.pixels.foreach_set(px[::-1].ravel())             # Blender guarda de abajo hacia arriba
    img.filepath_raw = ruta
    img.file_format = "PNG"
    img.save()
    bpy.data.images.remove(img)
    return ruta


SUP = imagen_parpado("parpado_superior.png", arriba=True)
INF = imagen_parpado("parpado_inferior.png", arriba=False)
FUERA = int(H / 2 + CURVA + PLUMA + 20)                  # corrimiento que deja el párpado fuera de cuadro


def parpadeo(c, curva_ojo, n):
    """curva_ojo: [(cuadro, apertura)] con apertura 1 = abierto, 0 = cerrado.
    Canales, de abajo a arriba: ajuste (oscurece), desenfoque del ajuste, párpado sup., párpado inf."""
    a, b = curva_ojo[0][0], curva_ojo[-1][0]
    ch = next(c0 for c0 in range(45, 54) if all(canal(a, b, c0 + k, c0 + k) for k in range(4)))
    aj = se.strips.new_effect(name=f"{PREFIJO}{n}_ajuste", type="ADJUSTMENT", channel=ch,
                              frame_start=a, length=b - a)
    claves(aj, "color_multiply", [(f, OSCURO + (1 - OSCURO) * v) for f, v in curva_ojo])
    bl = se.strips.new_effect(name=f"{PREFIJO}{n}_blur", type="GAUSSIAN_BLUR", channel=ch + 1,
                              frame_start=a, length=b - a, input1=aj)
    for prop in ("size_x", "size_y"):
        claves(bl, prop, [(f, BLUR_MAX * (1 - v)) for f, v in curva_ojo])
    for tag, ruta, signo, k in (("sup", SUP, 1, 2), ("inf", INF, -1, 3)):
        p = se.strips.new_image(name=f"{PREFIJO}{n}_{tag}", filepath=ruta, channel=ch + k,
                                frame_start=a, fit_method="ORIGINAL")
        p.frame_final_duration = b - a
        p.blend_type = "ALPHA_OVER"
        claves(p.transform, "offset_y", [(f, signo * FUERA * v) for f, v in curva_ojo])


def fundido(c, n, baja=F_BAJA, negro=F_NEGRO, sube=F_SUBE):
    a, b = c - baja, c + negro + sube
    k = se.strips.new_effect(name=f"{PREFIJO}{n}_negro", type="COLOR", channel=canal(a, b),
                             frame_start=a, length=b - a)
    k.color = (0, 0, 0)
    k.blend_type = "ALPHA_OVER"
    claves(k, "blend_alpha", [(a, 0.0), (c, 1.0), (c + negro, 1.0), (b, 0.0)])


hecho = []
for i, (x, y, tipo) in enumerate(CORTES, 1):
    A, B = strip(x), strip(y)
    c, d = A.frame_final_end, B.frame_final_start         # d > c si hay negro entre los dos
    quitar_opacidad(A, c - 16, c)
    quitar_opacidad(B, d, d + 16)
    n = f"{i:02d}"
    if tipo == "parpadeo":
        parpadeo(c, [(c - CIERRA - 1, 1.0), (c - 1, 0.0), (c + CERRADO - 1, 0.0), (c + CERRADO - 1 + ABRE, 1.0)], n)
    elif tipo == "despertar":
        # cierra al final de 7.6, queda cerrado en el negro, y en 8.1 abre a medias, se le cierra y abre del todo
        parpadeo(c, [(c - 8, 1.0), (c - 1, 0.0), (d, 0.0), (d + 5, 0.55), (d + 9, 0.2), (d + 18, 1.0)], n)
    elif tipo == "fundido":
        fundido(c, n)
    elif tipo == "al_poster":
        fundido(c, n, baja=14, negro=d - c, sube=0)
    hecho.append(f"{x} → {y} ({c}): {tipo}")

print("\n".join("· " + h for h in hecho))
bpy.ops.wm.save_as_mainfile(filepath=destino, copy=False)
print("Guardado:", destino)

PRUEBAS = os.environ.get("PARP_PRUEBAS")
if PRUEBAS:
    sc.render.image_settings.media_type = "IMAGE"
    sc.render.image_settings.file_format = "JPEG"
    sc.render.resolution_percentage = 40
    for f in [int(v) for v in os.environ.get("PARP_CUADROS", "").split(",") if v]:
        sc.frame_set(f)
        sc.render.filepath = os.path.join(PRUEBAS, f"p{f:05d}.jpg")
        bpy.ops.render.render(write_still=True, scene=ESCENA)

if video:
    import glob
    sc.render.filepath = video + "_"
    bpy.ops.render.render(animation=True, scene=ESCENA)
    hecho = max(glob.glob(video + "_*.mp4"), key=os.path.getmtime)
    os.replace(hecho, video + ".mp4")
    print("Exportado:", video + ".mp4")
