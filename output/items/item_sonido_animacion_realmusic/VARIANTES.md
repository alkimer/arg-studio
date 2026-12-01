# Variantes del sonido de música real (notas)

> ⚙️ Generado por `scripts/sonido_animaciones.py`. Para un parlante nuevo, agregar una línea en la tabla
> `VARIANTES` del script y volver a correrlo: no editar este archivo a mano.

La animación depende de **por dónde sale el sonido** de cada parlante. Las piezas son las seis de
`sonido_animacion_realmusic.png`; cada variante las hace salir en otra dirección y a otra escala.

| Variante | Qué parlante la usa | Lienzo | Sale hacia |
|----------|---------------------|--------|------------|
| `realmusic_derecha` | Morgue — Parlante1_woofer (parlante en la pared que apunta a la derecha) | 0.92×0.96 u · 400 px/u · pivote (0.0, 0.5) | 0° |
| `realmusic_ambos_lados` | Casa de los papás — parlante_papa_cristian (apoyado, suena a los dos lados) | 2.5×1.0 u · 320 px/u · pivote (0.5, 0.5) | 0°, 180° |
| `realmusic_tele` | Casa de los papás — Tele (pasa a Kelin hasta que la apagan; sale por los costados) | 3.4×1.3 u · 240 px/u · pivote (0.5, 0.5) | 0°, 180° |

Cada variante está en `animaciones/realmusic_<variante>/`: hoja, cuadros sueltos con `frames.json` y
vista previa `.gif`.
