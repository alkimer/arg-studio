"""Cambia el clip de Poe (intro-7.2) por la alternativa de Gardel (intro-7.3), o lo vuelve a Poe.

Prueba del autor, 2026-10-11, para comparar cuál queda mejor. Las tiras conservan el nombre
"intro-7.2.mp4", así que el resto de los scripts (transiciones, subtítulos) las siguen encontrando:
solo cambia el archivo que leen, el del clip y su sonido, y la foto fija del golpe del desmayo.

VARIANTE = "gardel" o "poe". Después correr subtitulos_blender.py: el subtítulo de ese clip depende
de la variante. El golpe de Gardel cae en el 9,2 s y el de Poe en el 9,0 (GOLPE_SEG de
transiciones_blender.py): el desmayo arranca en el 9,0 con la foto del impacto, así que con Gardel
se saltea 5 cuadros de antes del golpe y no hace falta mover nada.
"""
import bpy

ESCENA = "Edit"
VARIANTE = "gardel"
MEDIA = "//intro_media/"
ARCHIVOS = {   # clip, foto fija del golpe
    "poe": ("intro-7.2.mp4", "intro-7.2_golpe.png"),
    "gardel": ("intro-7.3.mp4", "intro-7.3_golpe.png"),   # Flow, prompt: cin_intro_cielo/video/video_v3_gardel_flow_prompt.txt
}

sc = bpy.data.scenes[ESCENA]
se = sc.sequence_editor
clip, golpe = ARCHIVOS[VARIANTE]
peli = se.strips_all["intro-7.2.mp4"]
peli.filepath = MEDIA + clip
sonido = se.strips_all["intro-7.2.mp4.001"]
sonido.sound = bpy.data.sounds.load(MEDIA + clip, check_existing=True)
foto = se.strips_all.get("TRANS_golpe_foto")
if foto is not None:
    foto.directory = MEDIA
    foto.elements[0].filename = golpe
sc["variante_7_2"] = VARIANTE
print(f"intro-7.2 → {VARIANTE}: {clip}, golpe {golpe}. Ahora correr subtitulos_blender.py.")
