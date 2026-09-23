# Corte recomendado

Numeracion de la linea de tiempo de Blender, empezando en 1.

- Pareja recomendada por pose y movimiento cercano: 67 y 107.
- Repetir 67 a 106 inclusive. El 107 corresponde al nuevo inicio y se excluye.
- 40 cuadros a 24 fps: 1.666667 segundos.
- Pareja de menor diferencia de imagen aislada: 68 y 108.
- Rango de previsualizacion configurado en Blender: 67-106.
- Marcadores agregados en 67 y 107. El strip original no fue recortado.
- Rango de render original conservado: 26-92. No se guardo el proyecto.

Se compararon los cuadros del video separando el personaje del fondo verde
y excluyendo la marca de agua. Se buscaron parejas separadas por al menos
24 cuadros, comparando color, silueta, cinco cuadros vecinos y direccion de
cambio visual. Se inspeccionaron las parejas candidatas y sus vecinos.

El cierre 106 a 67 tiene una diferencia ponderada de 0.062, frente a 0.058
para el avance original 106 a 107. Son valores del criterio implementado,
no porcentajes de similitud ni garantia de un cierre perfecto. Persisten
pequenas diferencias de dibujo. La reproduccion visual continua completa
no fue evaluada; se verificaron la secuencia y los tiempos de exportacion.

`loop_67-106.mp4` conserva la resolucion original, sin fundidos ni cuadros
sinteticos. `loop_67-106.gif` es una previsualizacion reducida; el formato
GIF cuantiza el tiempo a centesimas. `scores.json` contiene los resultados.
