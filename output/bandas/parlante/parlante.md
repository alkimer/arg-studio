# El parlante kelindumático

> Asset compartido de **Bandas en el juego** (`gdd/bandas_en_el_juego.md`). No es un ítem de
> inventario: es un objeto del escenario. El arte vive acá, una sola vez; cada escenario que tenga
> parlante lo anota en su campo `hotspots` de `gdd/entidades.json`.

## Qué es

Un parlante en algún lugar de cada escenario pasando una canción de Kelin Duma. Cristian le aplica
el MP4 (`item_mp4`) y lo cambia por música real.

## Arte

- **Un arte base con variantes por escenario:** de pared, de poste, de góndola. Mismo diseño, mismo
  "logo" del sistema, distinto soporte.
- **Tres estados que se vean distintos, no solo que se muevan:**

| Estado | Cómo se ve | Animación |
|--------|------------|-----------|
| Kelin | Prolijo, de plástico, lucecita pastel | Pulso parejo y mecánico, siempre igual |
| Apagado | Sin luz | Quieto |
| Música real | Se le nota el cambio (la luz, el cono) | Se mueve con ganas, irregular |

- **Reglas de los sprites:** lados múltiplos de 4 y compresión CompressedHQ en Unity, o el juego
  anda lento. Sin iluminación muy marcada, para que se integre a cada escenario (lección L-007).

## En Adventure Creator

- Un **hotspot** por escenario, con respuestas a Mirar, Usar, Hablar y Patear, y una respuesta para
  cualquier ítem que no sea el MP4.
- El estado se guarda en una variable por parlante, con `Remember Animator` y `Remember Hotspot`.

## Dónde va

🟡 Ningún escenario tiene parlante asignado todavía. El primero se decide en la tarea **T-001**
de la pestaña Bandas (morgue o playón), y ese escenario recibe el hotspot en el registro.
