"""
intro_blender.py — corre DENTRO de Blender (modo -b). Lo llama scripts/intro.py; no se usa a mano.

    Blender -b <blend> -S <escena> --python intro_blender.py -- export <dir_salida> <nombre_base> <audio>
    Blender -b <blend> --python intro_blender.py -- copiar <blend_destino>

export  Renderiza la escena del montaje (VSE) a un MP4 nuevo. El sufijo de idioma sale de lo que
        está activo en el .blend, no de lo que uno cree: audio + tiras SUB_xx sin silenciar
        (EN_subES, EN_subEN, EN). Nunca pisa un archivo: si existe, agrega -2, -3…
        Imprime SALIDA:<ruta> y FRAMES:<ini>-<fin> para que intro.py siga el progreso.
copiar  Guarda una copia del .blend en otra carpeta reescribiendo las rutas relativas
        (relative_remap), para que los clips no queden en rojo. El original no se toca.
"""
import os
import sys

import bpy

args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
modo = args[0] if args else ""


def rutas_rotas() -> list[str]:
    s = bpy.context.scene
    rotas = []
    if s.sequence_editor:
        for st in s.sequence_editor.strips_all:
            p = getattr(st, "filepath", None)
            if not p and getattr(st, "sound", None):
                p = st.sound.filepath
            if not p and st.type == "IMAGE":
                p = os.path.join(st.directory, st.elements[0].filename) if st.elements else None
            if p and not os.path.exists(bpy.path.abspath(p)):
                rotas.append(f"{st.name}: {p}")
    return rotas


if modo == "export":
    out_dir, base, audio = args[1], args[2], args[3]
    s = bpy.context.scene
    subs = set()
    if s.sequence_editor:
        for st in s.sequence_editor.strips_all:
            if st.type == "TEXT" and st.name.startswith("SUB_") and not st.mute:
                subs.add(st.name.split("_")[1])
    idioma = audio + ("_sub" + "+".join(sorted(subs)) if subs else "")
    nombre = base.replace("{idioma}", idioma)
    os.makedirs(out_dir, exist_ok=True)
    salida = os.path.join(out_dir, nombre + ".mp4")
    n = 2
    while os.path.exists(salida):
        salida = os.path.join(out_dir, f"{nombre}-{n}.mp4")
        n += 1
    rotas = rutas_rotas()
    for r in rotas:
        print("RUTA_ROTA:" + r, flush=True)
    s.render.filepath = salida
    s.render.use_file_extension = False
    print("SALIDA:" + salida, flush=True)
    print(f"FRAMES:{s.frame_start}-{s.frame_end}", flush=True)
    print(f"FPS:{s.render.fps / s.render.fps_base}", flush=True)
    bpy.ops.render.render(animation=True, scene=s.name)
    print("LISTO", flush=True)

elif modo == "copiar":
    destino = args[1]
    if os.path.exists(destino):
        print("ERROR:ya existe " + destino, flush=True)
        sys.exit(1)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=destino, copy=True, relative_remap=True)
    bpy.ops.wm.open_mainfile(filepath=destino)
    rotas = rutas_rotas()
    for r in rotas:
        print("RUTA_ROTA:" + r, flush=True)
    print(f"COPIADO:{destino} rotas={len(rotas)}", flush=True)

else:
    print("ERROR:modo desconocido " + modo, flush=True)
    sys.exit(2)
