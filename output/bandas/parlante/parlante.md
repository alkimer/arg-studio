# El parlante kelindumático

> Asset compartido de **Bandas en el juego** (`gdd/bandas_en_el_juego.md`). No es un ítem de
> inventario: es un objeto del escenario. El arte vive acá, una sola vez; cada escenario que tenga
> parlante lo anota en su campo `hotspots` de `gdd/entidades.json`.

## Qué es

Un parlante en algún lugar de cada escenario pasando una canción de Kelin Duma. Cristian le aplica
el MP3 (`item_mp3`) y lo cambia por música real.

## Arte

- **Un arte base con variantes por escenario:** de pared, de poste, de góndola. Mismo diseño, mismo
  "logo" del sistema, distinto soporte.
- **Tres estados que se vean distintos, no solo que se muevan:**

| Estado | Cómo se ve | Animación |
|--------|------------|-----------|
| Kelin | Lucecita pastel y rayos angulosos de sonido | Pulso parejo y mecánico |
| Apagado | Sin luz ni efecto de sonido | Quieto |
| Música real | Cambian la luz y el cono. Salen notas musicales | Las notas suben y se balancean de forma independiente |

### Efectos de sonido · diseño V1

- [Rayos de Kelin Duma](../../items/item_sonido_animacion_kelin/sonido_animacion_kelin.png). Seis rayos en rojo coral, con quiebres y contorno carbón. Están orientados de izquierda a derecha para poder girarlos y formar un abanico desde el cono.
- [Notas de música real](../../items/item_sonido_animacion_realmusic/sonido_animacion_realmusic.png). Seis siluetas en ámbar, naranja, crema y turquesa. Se leen como notas incluso a tamaño chico y se pueden mover por separado.

Cada hoja PNG RGBA mide 1536 × 1024 y tiene seis celdas de 512 × 512 en una grilla de 3 × 2. Son diseños estáticos para recortar y animar después en el juego.

- **Reglas de los sprites:** lados múltiplos de 4 y compresión CompressedHQ en Unity, o el juego
  anda lento. Sin iluminación muy marcada, para que se integre a cada escenario (lección L-007).

## En Adventure Creator

- Un **hotspot** por escenario, con respuestas a Mirar, Usar, Hablar y Patear, y una respuesta para
  cualquier ítem que no sea el MP3.
- El estado se guarda en una variable por parlante, con `Remember Animator` y `Remember Hotspot`.

## Dónde va

🟡 Ningún escenario tiene parlante asignado todavía. El primero se decide en la tarea **T-001**
de la pestaña Bandas (morgue o playón), y ese escenario recibe el hotspot en el registro.
