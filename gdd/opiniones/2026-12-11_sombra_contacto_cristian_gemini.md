# Opinión externa · Google Gemini

> 🟡 **Opinión de una IA externa. No es canon.** No se incorpora a
> `gdd/` sin que el autor la apruebe explícitamente.

| | |
|---|---|
| **IA** | Google Gemini |
| **Modelo** | `gemini-4-argon` (modo profundo) |
| **Biblia** | no (pregunta visual) |
| **Fecha** | 2026-12-11 |
| **Contexto enviado** | captura del juego (Cristian quieto en la morgue) + recorte de los pies ampliado 3× |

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
Aventura gráfica 2D point & click (Unity + Adventure Creator). El personaje es un sprite pintado sobre un fondo pintado; no hay 3D. La sombra de contacto es un óvalo negro difuminado (textura radial) dibujado detrás del sprite, centrado bajo las suelas, con opacidad 0,8, más una mancha chica y oscura (opacidad 0,85) bajo la suela de cada pie apoyado. Aparte hay sombras proyectadas suaves (opacidad 0,35) que salen de las luces de la escena. La escena es una morgue con luz fría desde arriba y piso de baldosas oscuras y manchadas.

Imagen 1: captura del juego, Cristian quieto mirando a la izquierda. Imagen 2: recorte de los pies ampliado 3×.

## Pregunta
¿La sombra bajo los pies de Cristian se ve natural, como si el personaje estuviera parado sobre ese piso con esa luz? Respondé concreto:
1. ¿Se ve apoyado o flotando? ¿En qué pie se nota más?
2. ¿Tamaño, forma, oscuridad y difuminado del óvalo son creíbles para una luz fría cenital? ¿Sobra o falta algo?
3. ¿La sombra está bien ubicada respecto de los dos pies (centrada, corrida hacia atrás o hacia adelante)?
4. Si cambiarías algo, decí qué parámetro y en qué dirección (más/menos opacidad, más ancho/alto, más/menos difuminado, más corrida hacia X), máximo 3 cambios, ordenados por impacto.

## Respuesta

Acá va mi devolución directa sobre lo que se ve en las capturas:

**1. ¿Apoyado o flotando?**
Se ve **flotando**, sobre todo el **pie derecho** (el que está más atrás en perspectiva, hacia el fondo de la pantalla). Entre la suela de ese zapato y su mancha de sombra hay una franja clara de piso verde que rompe por completo la ilusión de contacto. El pie izquierdo (el de adelante) zafa un poco más en la punta, pero el taco también queda en el aire.

**2. Tamaño, forma, oscuridad y difuminado**
*   **Oscuridad y difuminado:** Están muy bien. El valor de negro se integra perfecto con la paleta de la morgue y el degradado suave acompaña el estilo pintado del fondo sin parecer un sticker duro.
*   **Tamaño y forma:** Faltan. El óvalo general se queda corto de ancho (no llega a cubrir del todo la punta del zapato de atrás ni el taco del de adelante) y es demasiado finito en el eje vertical. Para una luz cenital, el cuerpo entero debería proyectar una base un poco más amplia que envuelva ambos pies; hoy se leen solo dos manchitas aisladas.

**3. Ubicación**
Está **corrida hacia abajo** (en el eje Y de la pantalla) respecto del pie de atrás. Parece que las dos manchas de contacto están alineadas casi a la misma altura horizontal, ignorando que un pie está más "arriba" en el plano del piso por la perspectiva isométrica/frontal de la cámara.

**4. Cambios recomendados (ordenados por impacto)**

1.  **Posición (Eje Y):** **Subir** la sombra de contacto del pie de atrás (y el centro del óvalo general) unos píxeles en vertical para que muerda directamente el borde inferior de la suela. No tiene que quedar ningún píxel de piso iluminado entre la suela y el núcleo oscuro de la sombra.
2.  **Tamaño del óvalo general:** Hacerlo **más ancho (eje X) y más alto (eje Y)** (aprox. un 25-30% más en ambas direcciones). Necesitás que el óvalo principal haga de "colchón" unificador que abrace desde la puntera izquierda hasta el talón derecho, superando apenas el contorno de los zapatos.
3.  **Opacidad del óvalo general:** Bajarla un toque (de **0,8 a 0,65 o 0,7**) una vez que lo agrandes, dejando las manchas chicas de las suelas bien oscuras en **0,85 o 0,9**. Eso va a dar una transición más rica entre la oclusión pura del contacto (la suela) y la sombra general del cuerpo.
