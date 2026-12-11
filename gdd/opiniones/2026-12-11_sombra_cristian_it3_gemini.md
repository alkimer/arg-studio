# Opinión externa · Google Gemini

> 🟡 **Opinión de una IA externa. No es canon.** No se incorpora a
> `gdd/` sin que el autor la apruebe explícitamente.

| | |
|---|---|
| **IA** | Google Gemini |
| **Modelo** | `gemini-4-argon` (modo profundo) |
| **Biblia** | no (pregunta visual) |
| **Fecha** | 2026-12-11 |
| **Contexto enviado** | capturas del juego: it3_par.png |

## Pregunta

## ALCANCE DE ESTE ENCARGO
- **En alcance:** la sombra de contacto bajo los pies de Cristian (el protagonista) en esc_morgue, tal como se ve en las dos imágenes adjuntas.
- **Fuera de alcance:** todo lo demás del juego: el dibujo del personaje, el fondo, la iluminación de la escena, la historia, los puzzles.
- **Ya descartado, NO lo propongas:**
  - *Huella* (el sprite del zapato espejado y aplastado contra el piso): se apagó porque se veía como un reflejo duro, no como sombra.
  - *Óvalo inclinado* de la suela de un pie a la del otro: con Cristian parado de perfil quedaba tapado por los zapatos y la sombra "desaparecía".
  - *Óvalo recalculado de cero en cada cuadro de la caminata*: latía y saltaba con cada paso; hoy se suaviza (0,3 s).
- **Constitución que siempre aplica:** la Guía de arte y el Sistema de interacción de `historia_macro.md`, y las leyes de diseño — cero cronómetro, cero muertes, cero dead ends.

## Contexto técnico
Aventura gráfica 2D point & click (Unity + Adventure Creator). Sprite pintado sobre fondo pintado; no hay 3D. Bajo los pies hay: un óvalo negro difuminado (opacidad 0,8) que abarca las dos suelas, y una mancha chica y oscura (0,85) bajo la suela de cada pie apoyado. Más sombras proyectadas suaves (0,35) desde las luces de la escena. Morgue con luz fría desde arriba, piso de baldosas verdosas.

## Qué cambió desde tu opinión anterior (iteración 2)
Seguí tu propuesta: subí las manchas por pie para que muerdan el borde de la suela (centro a 0,40 de su alto por encima de la suela, antes 0,25). Valores actuales: óvalo 0,8 de opacidad, 0,9×0,18; manchas por pie 0,85 de opacidad, alto 0,10, ancho 1,2 × zapato; proyectadas 0,35.

Imagen adjunta: recorte del juego ampliado 2×. Izquierda: Cristian parado de frente. Centro: parado mirando a la derecha. Derecha: parado mirando a la izquierda.

## Pregunta (iteración 3 de 3, la última)
¿La sombra bajo los pies se ve natural ahora en las tres poses? Respondé concreto y breve:
1. ¿Algún pie se ve flotando todavía? ¿En qué pose y cuál?
2. ¿Algo empeoró respecto de la iteración anterior?
3. Veredicto: ¿se puede dar por cerrada? Si hay un último ajuste simple que valga la pena, UNO solo (qué valor, dirección y cuánto); si no, decí "cerrarla así".

## Respuesta

1. **¿Flota algún pie?** No. El ajuste funcionó: al subir las manchas para que muerdan la suela, los seis zapatos quedaron bien anclados al piso. En la pose central, el pie de atrás (el más conflictivo por estar más arriba en Y) ahora tiene su propio peso y apoya de verdad.
2. **¿Algo empeoró?** Nada. Al contrario, la transición entre el cuero negro del zapato y la baldosa verdosa ahora es limpia y continua, sin ese filetito de luz que los despegaba.
3. **Veredicto:** Cerrarla así. El peso del personaje se lee perfecto en las tres vistas y a escala 1× en movimiento va a funcionar impecable. ¡A otra cosa!
