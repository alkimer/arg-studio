# Estructura de carpetas por entidad

Cada entidad (`npc_*`, `item_*`, `esc_*`) tiene una carpeta con su `id` y adentro:

| Carpeta | Qué va | Formato |
|---|---|---|
| `referencias/` | Imágenes de Midjourney / inspiración que alimentaron el diseño | png, jpg |
| `fuente/` | Archivos editables de trabajo: Photoshop, Blender, Aseprite | psd, blend, aseprite → **Git LFS** |
| `render/` | Exportaciones limpias a partir de `fuente/`: frente, perfil, hoja de expresiones | png |
| `animaciones/` | Clips de walk cycle y demás, con su prompt `.json` al lado | mp4, gif → LFS |
| `sprites/` | Lo que va a Adventure Creator: spritesheets recortados, nombrados por animación | png |

Los formatos pesados van por Git LFS (ver `.gitattributes` en la raíz). Los backups automáticos
de Blender (`*.blend1`) y temporales de Photoshop están ignorados en `.gitignore`.
