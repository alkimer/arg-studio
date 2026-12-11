# Opinión externa · Google Gemini

> 🟡 **Opinión de una IA externa. No es canon.** No se incorpora a
> `gdd/` sin que el autor la apruebe explícitamente.

| | |
|---|---|
| **IA** | Google Gemini |
| **Modelo** | `gemini-4-argon` (modo profundo) |
| **Biblia** | no (pregunta visual) |
| **Fecha** | 2026-12-11 |
| **Contexto enviado** | capturas del juego: it2_par.png |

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

## Qué cambió desde tu opinión anterior (iteración 1)
Seguí tu propuesta: subí el alto de las manchas por pie de 0,06 a 0,10. Valores actuales: óvalo 0,8 de opacidad, 0,9×0,18; manchas por pie 0,85 de opacidad, alto 0,10, ancho 1,2 × zapato; proyectadas 0,35.

Imagen adjunta: recorte del juego ampliado 2×. Izquierda: Cristian parado de frente. Centro: parado mirando a la derecha. Derecha: parado mirando a la izquierda.

## Pregunta (iteración 2 de 3)
¿La sombra bajo los pies se ve natural ahora en las tres poses? Respondé concreto y breve:
1. ¿Algún pie se ve flotando todavía? ¿En qué pose y cuál?
2. ¿Algo se ve peor que antes, o exagerado (demasiado oscuro, duro, grande)?
3. El cambio que más mejoraría el resultado, UNO solo y simple (qué valor, en qué dirección y cuánto), o decí "dejarlo así" si ya está bien.

## Respuesta

Mejoró mucho el apoyo general, los perfiles ahora asientan bien en el piso. Acá mi devolución concreta:

1. **¿Flota algún pie?** Sí, un poco:
   * **Pose izquierda (frente):** el pie derecho de la imagen (el izquierdo de Cristian) tiene la mancha desplazada hacia abajo respecto a la suela. Queda una franja de luz entre la punta del zapato y la sombra que da sensación de que está en el aire.
   * **Pose central (perfil derecho):** el pie de atrás (más arriba) queda un poquito despegado en la zona del taco; la mancha se le queda corta o muy suave ahí.

2. **¿Algo peor o exagerado?** No. Ni la oscuridad ni el tamaño se ven artificiales; en la pose de la derecha (perfil izquierdo) la integración con las baldosas funciona excelente y tiene el peso justo.

3. **El cambio que más mejoraría el resultado:** 
   Subir el **offset vertical (Y)** de las manchas por pie apenas un poco hacia arriba (hacia adentro de la suela, aprox. un 20% de su alto actual) para que muerdan bien el borde inferior del zapato y cierren ese hueco de luz en la pose de frente.
