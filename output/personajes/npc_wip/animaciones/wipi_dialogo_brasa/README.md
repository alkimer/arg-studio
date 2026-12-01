# Nube de diálogo Brasa de Wipi

La fuente es [el ciclo Brasa original](../../referencias/wipi-nube-brasa-loop.webp). El atlas
`BrasaCiclo.png` conserva el ciclo de tres segundos y suma cuatro volutas separadas que ascienden
desde el borde. `BrasaDisolucion.png` levanta y dispersa la nube en 19 cuadros a 24 fps. El último
cuadro tiene alfa cero en toda la superficie. Los atlas se pueden volver a generar con
`generar_atlas.py` usando Pillow, NumPy y SciPy.

## Integración con Adventure Creator

`InstalarWipiBrasa.cs` es una herramienta de Editor. Genera `SubtitlesWipiBrasa.prefab`, los clips y
los Animator Controllers bajo `Assets/ARG2026/UI/WipiHUD/DialogoBrasa`, y enlaza el menú existente
`SubtitlesWipi`. AC sigue mostrando la línea del idioma activo, aplica el filtro de Wipi
y posiciona el menú sobre el personaje. El cierre usa **Custom Animation States** de AC.
`Off` quita el texto de inmediato y mezcla el cuadro del ciclo en curso con la disolución.
La integración usa el mismo menú y los mismos elementos de AC, con nuevos enlaces Unity UI por
Constant ID. El efecto vive en la interfaz y no requiere un ítem de inventario.

Con ARG2026 abierto en Edit Mode y Unity Pipeline conectado, correr desde este directorio
`bash instalar.sh`. Si los PNG y el archivo C# ya están en el proyecto, se puede repetir el enlace
desde **Tools → ARG → Instalar diálogo Brasa de Wipi**. El instalador actualiza los assets
generados conservando sus GUID.

## Verificación

- Se midió el ajuste del texto con Chunk Five y el rectángulo de 432 × 110 sobre las líneas
  registradas de Wipi en ambos idiomas. Se revisó la línea más extensa sobre el fondo de la estación.
- Para verificar en Play, probar una pista larga en ambos idiomas, una línea saltada, dos frases
  consecutivas y el cambio de escena. Confirmar que el texto queda dentro del centro oscuro,
  que se oculta al terminar y que se ve el humo hasta desaparecer.
- Instalación confirmada en ARG2026 el 2026-12-01. El menú de AC referencia el GUID del prefab
  nuevo y Unity guardó los clips y controladores. Queda la prueba visual en Play Mode.
