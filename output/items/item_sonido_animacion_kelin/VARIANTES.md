# Variantes del sonido de Kelin Duma (rayos de plástico)

> ⚙️ Generado por `scripts/sonido_animaciones.py`. Para un parlante nuevo, agregar una línea en la tabla
> `VARIANTES` del script y volver a correrlo: no editar este archivo a mano.

La animación depende de **por dónde sale el sonido** de cada parlante. Las piezas son las seis de
`sonido_animacion_kelin.png`; cada variante las hace salir en otra dirección y a otra escala.

| Variante | Qué parlante la usa | Lienzo | Sale hacia |
|----------|---------------------|--------|------------|
| `kelin_derecha` | Morgue — Parlante1_woofer (parlante en la pared que apunta a la derecha) | 1.84×1.92 u · 200 px/u · pivote (0.0, 0.5) | 0° |
| `kelin_ambos_lados` | Casa de los papás — parlante_papa_cristian (apoyado, suena a los dos lados) | 4.28×2.0 u · 160 px/u · pivote (0.5, 0.5) | 0°, 180° |
| `kelin_tele` | Casa de los papás — Tele (pasa a Kelin hasta que la apagan; sale por los costados) | 4.84×2.6 u · 120 px/u · pivote (0.5, 0.5) | 0°, 180° |

Cada variante está en `animaciones/kelin_<variante>/`: hoja, cuadros sueltos con `frames.json` y
vista previa `.gif`.
