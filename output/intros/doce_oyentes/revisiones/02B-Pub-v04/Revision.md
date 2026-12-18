# 02B · El público espera a Cristian

18 de diciembre de 2026 · En revisión por Marco

[Pub y telón, 5 s](../02B-Pub-y-telon-v04.mp4) · [Con ensayo, 9 s](../02B-Ensayo-pub-telon-v04.mp4) · [Comparar con v03](../02B-Pub-y-telon-v03.mp4)

Se eligieron los cuadros 12 a 59 inclusive porque el hombre de la izquierda se inclina para gritar, el de anteojos silba y la mujer abre la mano hacia el micrófono vacío. El espectador del centro gira la cabeza antes del corte. A la derecha, por un momento cuesta distinguir de quién es el brazo que levanta el puño detrás de la mujer.

El telón central, la abertura y Cristian se conservaron a partir del primer cuadro de v03. El público proviene del video a 720p, escalado a 1080p. La mezcla aprobada conserva los gritos, los silbidos y el silencio. Se descartó el sonido generado por Google.

## Control y costo

- Una toma autorizada con Google Gemini Omni 1.2 Flash. [Base](Pub-base-v03.png), [prompt](prompt.txt), [original de 4 s](Pub-original-v04.mp4) y [registro de consumo](trabajo.json).
- 23.168 tokens de video y 1.351 de entrada. Unos USD 0,28 estimados por la toma, USD 0,14 por segundo usado. [Precios de referencia](https://aistudio.google.com/docs/pricing#gemini-omni-1.2-flash). Factura sin verificar.
- [Script de montaje](../../scripts/pub_animado_02b_v04.sh). Ambos cortes tienen 1920 × 1080 a 24 fps. Se verificaron 120 y 216 cuadros, el mismo audio AAC de cada v03 por SHA-256, los mismos 72 cuadros de I6, los 96 de ensayo y el mismo plano de 48 cuadros del pub en ambas versiones.
- Falta decidir si funciona la espera antes del primer plano. No se tocaron el corte 05b, la maqueta 06 ni los tiempos de 07.
