# Opinión externa · Google Gemini

> 🟡 **Opinión de una IA externa. No es canon.** No se incorpora a
> `gdd/` sin que el autor la apruebe explícitamente.

| | |
|---|---|
| **IA** | Google Gemini |
| **Modelo** | `gemini-4-argon` (modo profundo) |
| **Biblia** | no (pregunta visual) |
| **Fecha** | 2026-12-11 |
| **Contexto enviado** | capturas del juego: it1_par.png |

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

## Qué cambió desde tu opinión anterior
Antes, parado mirando a la izquierda, el pie de atrás flotaba: el sistema no lo detectaba y no tenía sombra. Corregí la detección: ahora cada pie tiene su mancha, también el de atrás.

Imagen adjunta: recorte del juego ampliado 2×. Izquierda: Cristian parado mirando a la derecha. Derecha: parado mirando a la izquierda.

## Pregunta (iteración 1 de 3)
¿La sombra bajo los pies se ve natural ahora? Respondé concreto y breve:
1. ¿Algún pie se ve flotando todavía? ¿Cuál?
2. ¿Tamaño, oscuridad y difuminado son creíbles? 
3. El cambio que más mejoraría el resultado, UNO solo y simple (qué valor, en qué dirección y cuánto). Valores disponibles: opacidad del óvalo (0,8), ancho×alto del óvalo (0,9×0,18 unidades), opacidad de las manchas por pie (0,85), alto de las manchas (0,06), ancho de las manchas respecto del zapato (1,2), opacidad de las proyectadas (0,35).

## Respuesta

Acá tenés mi devolución concreta sobre las dos capturas:

**1. ¿Algún pie se ve flotando todavía?**
El problema del pie trasero en la toma derecha (mirando a la izquierda) se solucionó, ambos pies apoyan bien ahí. Sin embargo, en la **imagen izquierda (mirando a la derecha)**, el **pie de atrás** (el que está más arriba) todavía se siente un poco despegado del piso, principalmente en la zona del talón, y el taco del pie de adelante también queda un poco en el aire.

**2. ¿Tamaño, oscuridad y difuminado son creíbles?**
La oscuridad y el difuminado están muy bien: se integran de forma orgánica con la suciedad y el tono de las baldosas sin parecer un parche duro. El problema es de **tamaño (alto) en las manchas individuales**: son tan finitas que apenas asoman por debajo de la suela, sobre todo en los tacos, lo que le quita peso al personaje.

**3. El cambio que más mejoraría el resultado:**
Aumentar el **alto de las manchas por pie** de **0,06 a 0,10**. 
Con un poco más de grosor vertical, la sombra de contacto va a envolver mejor la base de la suela y el taco, terminando de asentar el peso de Cristian contra el piso.
