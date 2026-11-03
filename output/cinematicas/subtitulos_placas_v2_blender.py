"""Subtítulos en castellano de las placas de la intro versión 2 "placas al beat"
(apertura_v2_beat_blender.py), para el video en inglés con subtítulos en castellano.

Las placas en inglés son la fuente: cada subtítulo se ubica donde está su placa en el .blend. En
las placas que se van armando por golpes (la lista, "artist."), el subtítulo crece con ellas para
no adelantar el remate. KELIN DUMA y #SAVETHEMUSIC no llevan subtítulo. Quedan silenciados;
idioma_blender.py los prende cuando los subtítulos van en otro idioma que las placas.
"""
import bpy

ESCENA = "Edit"
PREFIJO = "SUBPLACA_ES_"
MODELO = "SUB_ES_03_JANIS"
CANAL = 58
FUNDIDO = 3

# placa → traducción de cada renglón, en el orden en que aparecen
TEXTOS = {
    "B01": ["El 14 de octubre de 2026, un extraño Evento hizo que el mundo olvidara la música real."],
    "B02": ["Rock.", "Tango.", "Salsa.", "Ya no están."],
    "B03": ["Desde entonces existe un solo", "«artista»."],
    "B04": ["En cada radio.", "En cada TV.", "En todo internet.", "Las 24 horas."],
    "B06": ["Antes del Evento, Cristian tenía una banda de rock:", "La Babosa."],
    "B07": ["También se olvidó de eso."],
    "B08": ["Hoy, Cristian va a morir…", "y a recordar."],
}


def estilo(t, m):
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
activo = sc.get("idioma_subtitulos", "en") == "es" and sc.get("idioma", "en") == "en"

for placa, renglones in TEXTOS.items():
    lineas = sorted((s for s in se.strips_all if s.name.startswith(f"PLACA_EN_{placa}_") and s.name.endswith("_0")),
                    key=lambda s: int(s.name.split("_")[3]))
    pasos = []                       # los renglones que entran juntos son un solo paso
    for s in lineas:
        if not pasos or s.frame_final_start != pasos[-1].frame_final_start:
            pasos.append(s)
    lineas = pasos
    fin = lineas[0].frame_final_end
    for k, linea in enumerate(lineas):
        ini = linea.frame_final_start
        hasta = lineas[k + 1].frame_final_start if k + 1 < len(lineas) else fin
        t = se.strips.new_effect(name=f"{PREFIJO}{placa}_{k}", type='TEXT', channel=CANAL,
                                 frame_start=ini, length=hasta - ini)
        estilo(t, modelo)
        t.text = " ".join(renglones[:k + 1])
        t.mute = not activo
        claves = [(ini, 0.0 if k == 0 else 1.0), (ini + FUNDIDO, 1.0)]
        claves += [(hasta - FUNDIDO, 1.0), (hasta, 0.0)] if hasta == fin else [(hasta, 1.0)]
        for f, a in claves:
            t.blend_alpha = a
            t.keyframe_insert("blend_alpha", frame=f)
        print(f"{ini / sc.render.fps:6.2f}-{hasta / sc.render.fps:6.2f}  {t.text}")
