"""Subtítulos de las placas de apertura: debajo de cada placa en un idioma, su texto en el otro.

Para la versión en inglés con subtítulos en castellano (2026-10-14, autor): la placa se lee en
inglés y abajo va la traducción, con el mismo estilo que los subtítulos del BAR 27 (SUB_…).
El texto se copia de las tiras PLACA_<idioma>_… del .blend, que es la fuente de verdad: no hay
texto escrito acá. Las placas que se escriben igual en los dos idiomas (KELIN DUMA,
#SAVETHEMUSIC) no llevan subtítulo.

Crea tiras SUBPLACA_ES_<placa> (y SUBPLACA_EN_<placa>, para el caso inverso). Se puede correr las
veces que haga falta: primero borra las de una corrida anterior. Quedan silenciadas;
idioma_blender.py las prende solo cuando el idioma de los subtítulos no es el de las placas.
"""
import bpy

ESCENA = "Edit"
PREFIJO = "SUBPLACA_"
MODELO = "SUB_ES_03_JANIS"     # de este subtítulo se copia el estilo (fuente, tamaño, borde, lugar)
CANAL = {"es": 58, "en": 57}   # debajo de los SUB_ (59), arriba de las placas (31-55)
FUNDIDO = 8                    # los mismos cuadros de fundido que las placas


def fuente_y_estilo(t, m):
    for p in ("font", "font_size", "color", "use_outline", "outline_color", "outline_width",
              "use_shadow", "shadow_color", "location", "wrap_width", "alignment_x", "anchor_x",
              "anchor_y", "use_box", "blend_type"):
        if hasattr(m, p):
            v = getattr(m, p)
            setattr(t, p, tuple(v) if hasattr(v, "__len__") and not isinstance(v, str) else v)


sc = bpy.data.scenes[ESCENA]
se = sc.sequence_editor
for s in [s for s in se.strips_all if s.name.startswith(PREFIJO)]:
    se.strips.remove(s)
modelo = se.strips_all[MODELO]

hechas = []
for sub in ("es", "en"):
    otro = "en" if sub == "es" else "es"
    placas = {}
    for s in se.strips_all:
        if s.name.startswith(f"PLACA_{sub.upper()}_"):
            n, linea = s.name.split("_")[2:4]          # PLACA_ES_01_2_0 → placa 01, renglón 2
            placas.setdefault(n, []).append((int(linea), s))
    for n, lineas in sorted(placas.items()):
        lineas.sort()
        texto = " ".join(s.text.strip() for _, s in lineas)
        original = " ".join(s.text.strip() for s in se.strips_all
                            if s.name.startswith(f"PLACA_{otro.upper()}_{n}_"))
        if texto.casefold() == original.casefold():    # KELIN DUMA, #SAVETHEMUSIC
            continue
        ini, fin = lineas[0][1].frame_final_start, lineas[0][1].frame_final_end
        t = se.strips.new_effect(name=f"{PREFIJO}{sub.upper()}_{n}", type='TEXT', channel=CANAL[sub],
                                 frame_start=ini, length=fin - ini)
        fuente_y_estilo(t, modelo)
        t.text = texto
        t.mute = True
        for f, a in ((ini, 0.0), (ini + FUNDIDO, 1.0), (fin - FUNDIDO, 1.0), (fin, 0.0)):
            t.blend_alpha = a
            t.keyframe_insert("blend_alpha", frame=f)
        hechas.append(t.name)
print(f"{len(hechas)} subtítulos de placa:", ", ".join(hechas))
