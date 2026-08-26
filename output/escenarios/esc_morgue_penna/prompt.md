# esc_morgue_penna - Morgue del Hospital Penna

- Capitulo: demo
- Puzzles: `pz_leer_la_planilla`, `pz_cambio_de_etiqueta`, `pz_los_zapatos`, `pz_el_silencio`, `pz_ponerse_frio`
- Funcion jugable: gavetas refrigeradas a la izquierda; camilla y sabana en el centro; escritorio con reloj y planilla a la derecha; tablero electrico visible; ventana hacia la oficina del camillero y salida al fondo.
- Estado/variante: base, con electricidad; variante: `sin_electricidad`.
- Referencia real: Hospital Penna, Bahia Blanca. No hay fotografias disponibles en `docs/referencias/locaciones/`; la arquitectura interior no se presenta como reconstruccion documental.

## Prompt con electricidad

```text
/imagine Argentine public-hospital morgue, warped hand-drawn 2D background, refrigerator drawers left, empty gurney center, transfer desk and breaker right, office window rear, thick irregular ink, flat two-tone shading, cold teal fluorescents, dirty bone and rust palette, wide establishing shot, eye-level slightly elevated camera, open walkable foreground --ar 16:9 --stylize 180 --chaos 8 --v 7 --no people, characters, humans, figures, text, watermark, signature, ui, hud, photorealism, 3d
```

## Prompt sin electricidad

Fluorescentes y radio apagados; luz de emergencia roja y rebote frio desde la oficina.

```text
/imagine Argentine public-hospital morgue during blackout, warped hand-drawn 2D background, refrigerator drawers left, empty gurney center, transfer desk and breaker right, office window rear, thick irregular ink, flat two-tone shading, dim red emergency light, cold blue spill, dirty bone palette, wide establishing shot, eye-level slightly elevated camera, open walkable foreground --ar 16:9 --stylize 180 --chaos 8 --v 7 --no people, characters, humans, figures, text, watermark, signature, ui, hud, photorealism, 3d
```

## Notas de produccion

- Mantener libre el 30% inferior para NavMesh y barra de verbos.
- Separar como overlays interactivos: cuerpo cubierto, etiquetas, zapatos, planilla, reloj y puerta de una gaveta.
- El tablero electrico debe conservar una silueta clara y contraste suficiente en el tercio derecho.
- La ventana de la oficina debe permitir sumar al camillero y la radio como sprites independientes.
- Agregar nombres, horarios y demas texto en postproduccion; no depender del texto generado por Midjourney.
- La primera imagen aprobada de esta exploracion debe proporcionar el `--seed` o `--sref` canonico para los demas escenarios.
