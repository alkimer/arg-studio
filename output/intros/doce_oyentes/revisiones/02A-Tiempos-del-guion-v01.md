# Doce oyentes · 02A · Tiempos de la propuesta 07

**17 dic 2026 · Prueba de trabajo.** La duración prevista es 1:50. El primer ajuste a probar está entre el trámite y el saludo del bar. El segundo está en el intercambio con la empleada. Ningún cambio de texto o duración está aprobado.

## Ensayo y telón

[Ver la prueba de siete segundos](02A-Ensayo-y-telon-v01.mp4). Las dos imágenes son fijas. El cambio de dibujo ocurre al comenzar el cuadro 96 a 24 fps. La prueba aísla I5 e I6 para evaluar el gesto y el silencio. En el plan completo, B8 y B9 ocupan seis segundos entre ellos. Conviene repetir la prueba con esos planos antes de fijar el ritmo final.

| Tiempo local | Imagen y sonido |
| --- | --- |
| 0–3,625 s | I5 v02. Dos compases de rock a 120 bpm, con batería y bajo. |
| 3,625–4 s | Entra la ovación sobre el final del riff. |
| 4–5,8 s | I6 v02. Se corta la banda. El público se va apagando y pierde agudos. |
| 5,8–7 s | Cristian queda en silencio tras el telón. |

Riff provisional compuesto para la prueba con síntesis local y ataques de los efectos `output/sonidos/cristian_kurt/guitarra_2.mp3` y `guitarra_4.mp3`. La ovación es *Crowd Cheer* de FoolBoyMedia, CC0 según `intro_media/v2_apertura/CREDITOS.txt`. No hay voces, música externa ni placas en esta prueba. El script `scripts/prueba_02a_v01.py` recibe como argumento una ruta MP4 nueva. Se necesita NumPy, SciPy, FFmpeg y la carpeta compartida de audio.

## Diálogo en inglés

Duraciones aproximadas obtenidas por escucha y medición de archivos o segmentos. Los intervalos corresponden al plan 07, secciones 09 y 10. La variante de la sección 11 es excluyente. La lectura corrida sigue pendiente. Para las frases sin toma se estimó una lectura de 165 palabras por minuto, sin pausas. Una interpretación natural puede tardar más.

| Ventana | Voz o intervención | Duración y fuente | Lectura de montaje |
| --- | --- | --- | --- |
| 00:00–00:06 | Chofer | 5,62 s · VOZ_CHOFER_intercom.wav | Entra con 0,38 s disponibles. |
| 00:06–00:10 | Cristian | 3,16 s · VOZ_CRISTIAN_intercom_v2.wav | Reservar la reacción antes de responder. |
| 00:27–00:30 | Empleada | 1,82 s estimados | La pausa entre los dos datos puede ocupar parte del margen. |
| 00:30–00:31 | Cristian | 1,82 s estimados para “How do I get there?” | Un segundo exigiría 300 palabras por minuto. Darle parte de la ventana anterior. |
| 00:31–00:33 | Empleada | 1,09 s estimados | “Transportation” es larga. Medir con la voz real. |
| 00:33–00:36 | Cristian | 1,82 s estimados | Dejar que mire la funda. |
| 00:36–00:37 | Morrison | 0,73 s estimados | Mantener la respuesta seca. |
| 00:37–00:39 | Cristian | 1,22 s · CRISTIAN_02.wav | Usar la pregunta grabada. El fragmento de CLIP-1.2 entre 3 y 4,58 s que cita la maqueta 06 contiene ambiente. |
| 00:39–00:43 | Janis | 4,79 s · CLIP-1.2.mp4 entre 4,69 y 9,48 s | Con la pregunta son 6,01 s en 6 s. Probar la entrada de Janis a 38,45 s y dejar la cola hasta 43,24 s. |
| 00:43–00:49 | Oferta | 4,84 s · CLIP_3_1080p_20261008174155.mp4 entre 1,58 y 6,42 s | Probar inicio a 43,50 s. Termina cerca de 48,34 s y deja lugar al gesto de la púa. |
| 00:49–00:52 | Encargo | 2,68 s · CLIP-M1_3C_1080p.mp4 entre 1,36 y 4,04 s | Conservar la pausa entre las instrucciones. |
| 00:56–01:00 | Janis | 2,62 s · CLIP-M2_3D_1080p.mp4 entre 1,08 y 3,70 s | Comparar el timbre con el saludo provisional. Evitar que la placa compita con la voz. |
| 01:05–01:09 | Jim | 3,84 s · corte03/jim0.mp3 | Entra ajustado. Voz aún por revisar. |
| 01:20–01:33 | Wipi | 12,26 s · Andre teasing B, comienzo hasta 12,26 s | Conservar la risa y la pausa. El corte visual de los 86 s puede caer durante la risa. |
| 01:34–01:39 | Cristian | 4,27 s · VOZ_CRISTIAN_rocknroll_t5.wav | Quedan unos 0,73 s. |
| 01:43–01:49 | Wipi | 4,42 s · Andre teasing B, desde 13,58 s hasta el final | Quedan 1,58 s para la respuesta silenciosa de Cristian. |

**Propuesta para el trámite** · Dentro de los seis segundos de B5, probar 27,00–29,25 para la empleada, 29,25–31,15 para Cristian y 31,15–33,00 para la respuesta. Cronometrar con interpretación antes de cambiar la planilla. No acelerar las voces aprobadas.

Los WAV de intercom y despedida de Cristian están en `intro_media/gameplay`. Los clips del bar y CRISTIAN_02 están en `intro_media`. Para Jim y Wipi se siguieron las referencias de `scripts/mezcla05.py`. Las voces se consultaron para medir tiempos. No se modificó el montaje 05b.
