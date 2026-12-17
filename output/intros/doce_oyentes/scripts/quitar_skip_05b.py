"""Retira solo la placa de anuncio de la copia 05b en Blender."""
from pathlib import Path
import bpy

archivo = Path(bpy.data.filepath)
assert bpy.app.background and archivo.name == 'doce_oyentes - corte 05b.blend'
escena = bpy.data.scenes['Edit']
tiras = escena.sequence_editor.strips
botones = [t for t in tiras if t.type == 'TEXT' and 'SKIP AD' in t.text.upper()]
assert len(botones) == 1
boton = botones[0]
assert (boton.frame_final_start, boton.frame_final_end) == (663, 696)
tiras.remove(boton)
assert not any(t.type == 'TEXT' and 'SKIP AD' in t.text.upper() for t in tiras)
bpy.ops.wm.save_as_mainfile(filepath=str(archivo))
