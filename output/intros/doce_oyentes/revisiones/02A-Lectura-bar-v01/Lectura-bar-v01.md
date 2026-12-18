# 02A · El traslado y la bienvenida

17 de diciembre de 2026 · Pruebas de lectura para revisión interna. Ambas cubren del segundo 27 al 52 de la propuesta 07. Las placas identifican las voces y los planos. El negro entre réplicas marca la funda.

**Recomendación de ChatGPT · B.** La empleada trata a Cristian como si fuera un paquete. La funda vuelve literal el «envío». Dejar que Kurt se la saque, dar tiempo a que Cristian la mire y hacer que Morrison responda sin levantar la vista. Reservar la primera mención del bar para Janis. Marco todavía tiene que elegir.

| Prueba | Empleada | Cristian | Tiempo entre las dos voces |
| --- | --- | --- | --- |
| [A · Texto del plan 07](02A-Bar-A-v01.mp4) | Transportation is included. | Was the bag really necessary? | 0,50 s |
| [B · Propuesta](02A-Bar-B-v01.mp4) | Delivery’s included. | In a bag? | 1,51 s |

En ambas, Morrison contesta «It’s policy». En A comprimimos pausas entre intervenciones y apenas entran dos roces de tela y un golpe. En B se distinguen la funda, dos pasos, la silla y la retirada de la tela. Los efectos son marcas de montaje sintetizadas. Las voces mantienen su velocidad original.

## Tiempos aproximados de voz dentro de la intro

| Acción | A (s) | B (s) |
| --- | --- | --- |
| Causa y destino | 27,00–29,91 | 27,09–29,80 |
| Cómo llegar | 30,12–31,18 | 30,20–31,22 |
| Respuesta de la empleada | 31,55–33,05 | 31,76–32,88 |
| Pregunta por la funda | 33,55–35,46 | 34,53–35,39 |
| Reglamento | 35,93–36,84 | 35,97–36,81 |
| Cristian descubre el lugar | 37,00–38,22 | 37,00–38,22 |
| Saludo de Janis | 38,46–43,25 | 38,46–43,25 |
| Oferta de Morrison | 43,50–48,34 | 43,50–48,34 |
| Encargo de Hendrix | 49,10–51,78 | 49,10–51,78 |

**Prueba compartida.** Anticipar el saludo unos 13 cuadros. Los últimos seis cuadros de voz de Janis caen sobre el contraplano de Cristian. Así se preservan el corte de imagen en 43 s y una pausa de un cuarto de segundo antes de la oferta. Evaluar el saludo con la interpretación de referencia de CLIP-M2_3D_1080p.mp4 en 04A. La frase larga del subtítulo de la oferta puede necesitar simplificación al cerrar los subtítulos.

## Fuentes y reproducción

- La lectura local salió muda. Se hicieron dos tomas de mesa de ElevenLabs con Sarah, eleven_v4, con los dos textos en cada una. Se usó guia1.mp3 (20,32 s) y quedó guia2.mp3 (20,48 s) de reserva. Costo estimado conjunto de 455 créditos, unos USD 0,09. Los primeros 10 s de cada prueba contienen voz guía. La asignación definitiva de voces sigue intacta. Ver [tomas.json](tomas.json).
- Desde el segundo 37 se usan 15 s de montaje común con referencias de audio de ~/Documents/BlenderProjects/intro_media. En orden, CRISTIAN_02.wav, CLIP-1.2.mp4, CLIP_3_1080p_20261008174155.mp4 y CLIP-M1_3C_1080p.mp4. El ambiente cambia entre grabaciones. Para producción se regeneran los planos y capturas.
- El script [lectura_bar_02a_v01.py](../../scripts/lectura_bar_02a_v01.py) contiene los cortes de audio y genera dos MP4 de 600 cuadros a 24 fps, 1280 × 720, audio mono a 48 kHz. Se ejecuta con Python de Anaconda, FFmpeg, NumPy, SciPy y Pillow en la Mac de trabajo. Para una revisión nueva cambiar la carpeta y la versión de destino.
