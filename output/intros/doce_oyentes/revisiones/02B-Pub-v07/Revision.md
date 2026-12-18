# 02B · El público pierde la paciencia

18 de diciembre de 2026 · Aprobado por Marco · Pub, corte a I6 y sonido

[Pub y telón, 5 s](../02B-Pub-y-telon-v07.mp4) · [Con ensayo, 9 s](../02B-Ensayo-pub-telon-v07.mp4) · [Comparación v06](../02B-Pub-y-telon-v06.mp4)

Marco pidió una reacción enojada en toda la sala. El plano conserva la perspectiva desde atrás del público. Los espectadores gritan, levantan puños, señalan hacia el escenario, chiflan y tiran objetos. Algunos de los que están al fondo quedan tapados. La reacción se escucha en conjunto y las acciones se reparten entre los espectadores. La cámara corta a Cristian al cabo de dos segundos. El ruido se apaga hasta llegar al silencio.

## Composición

- Una toma autorizada de 4 s a 720p con Google Gemini Omni 1.2 Flash. [Base de v05](../02B-Pub-v05/Pub-base-v05.png), [original](Pub-original-v07.mp4), [prompt](prompt.txt) y [consumo](trabajo.json). Se eligieron los cuadros 18–65 inclusive. El rostro y la abertura vuelven a la referencia de escala v03.
- Siete gestos adicionales en distintas filas mediante [texturas](Brazos-v07.png) y [animación de los brazos](../../scripts/brazos_02b_v07.py). [Prompt de las texturas](prompt-brazos.txt). Se superponen algunos brazos cuando el público levanta los puños.
- [Objetos 3D](../../scripts/objetos_02b_v07.py) con giro y rebote. Dos botellas de cerveza desde los laterales y una lata desde el centro izquierdo. Los bollos de papel provienen de la toma original. El render local por CPU evita la dependencia de Metal.
- [Mezcla](../../scripts/sonido_02b_v07.py) con los chiflidos de la toma nueva, voces previas, silbidos aislados de la grabación CC0 y golpes sincronizados en los cuadros 23, 35 y 43 del pub. Los envases caen sobre el piso y rebotan. No se muestra vidrio roto.
- [Montaje local](../../scripts/pub_animado_02b_v07.sh) en 1920 × 1080 y 24 fps. Los dos archivos tienen 120 y 216 cuadros. Se comprobaron los 48 cuadros del pub idénticos en ambos montajes, el ensayo y el primer plano intactos frente a v03, y el último segundo en silencio. Picos de audio por debajo de −1,4 dBFS.
- Generación de video con 23.168 tokens de salida de video y 1.476 de entrada. Unos USD 0,28 estimados por la toma, USD 0,14 por segundo usado. [Precios de referencia](https://aistudio.google.com/docs/pricing#gemini-omni-1.2-flash). Factura sin verificar.

No se ajustaron los tiempos de 07 ni se modificaron el montaje 05b o la maqueta 06.
