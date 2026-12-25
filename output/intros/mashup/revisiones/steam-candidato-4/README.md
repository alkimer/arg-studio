# steam-candidato-4

[Inglés](steam-candidato-4.mp4) · [Español subtitulado](steam-candidato-4-ES.mp4) · [Planos y cuadros de origen](planos.csv) · [Montaje reproducible](montaje.py)

24/12/2026 · ChatGPT · En revisión por Marco. Corte independiente de 75 s para presentar el juego en Steam. 1920 × 1080, H.264, 1800 cuadros a 24 fps, audio estéreo AAC 48 kHz. Medición del archivo final de −15,8 LUFS integrados, 8,1 LU de rango y −1,2 dBTP.

**Versión en español** · [montaje_es.py](montaje_es.py) usa los mismos 26 planos y la pista AAC del corte en inglés, sin recodificarla. Toma la imagen de [trailer-candidato-3-ES.mp4](../trailer-candidato-3/trailer-candidato-3-ES.mp4), salvo el plano limpio de Hendrix del largo inglés. Los subtítulos de G1 al inicio y de la oferta de Hendrix siguen el audio de Steam. La última frase queda debajo de las opciones de la banda. La TV y los botones del intercomunicador conservan el inglés. El cierre lleva PRÓXIMAMENTE y #SAVETHEMUSIC. Para reconstruir el ES, ejecutar `/opt/anaconda3/bin/python3 montaje_es.py` con ambos largos, montaje.py y el corte de Steam en inglés disponibles.

| Segundos | Qué se muestra |
|---|---|
| 0–8,50 | G1 presenta el olvido de la música. El jugador elige el parlante y el riff entra con la descarga en el cuadro 98. POINT. CLICK. ROCK. |
| 8,50–19,25 | G1 nombra el Evento, Kelin Duma aparece en la TV, cae el piano y llega el sello del Music Department. |
| 19,25–28,08 | La oferta de Hendrix continúa sobre la resurrección y las opciones de diálogo con la banda. La antena y el chiste del zurdo quedan en la pieza larga. |
| 28,08–38,08 | Intercambio completo con el chofer sobre los doce oyentes. |
| 38,08–47,92 | Mapa, abrazo, discado y Wipi al teléfono con el chofer. Se ve quién atiende. Falta una toma que muestre qué logra Cristian con esa distracción. |
| 47,92–59 | Iglesia, órgano, RECORD ONE SONG. y LIVE. El último acorde conserva su caída y la pausa antes del grito. |
| 59–75 | Público, telón, título con COMING SOON, remate de Wipi y #SAVETHEMUSIC. |

## Fuentes y mezcla

La imagen y la mezcla base salen de [trailer-candidato-3.mp4](../trailer-candidato-3/trailer-candidato-3.mp4). Los intervalos del CSV empiezan en cero y excluyen el cuadro de salida. Se preserva la velocidad de las capturas. El diálogo del intercomunicador sale de `/Users/marcoustarroz/Documents/BlenderProjects/intros/mashup/media/borrador20/son_B1.wav`.

El primer riff usa los cuadros de audio 932 a 1047 del largo. El segundo pasaje empieza en el 1050 y baja debajo de las voces. Desde el cuadro 806 de Steam se incorpora la mezcla final del largo a partir del 2430 y se conserva continua hasta el final. Se usó la llamada porque en el material del largo no se distingue la recuperación de la memoria de Papá. Sin capturas nuevas de Unity ni cambios en Blender.

Para reconstruir en otra carpeta hermana, copiar el script y ejecutar `/opt/anaconda3/bin/python3 montaje.py` con FFmpeg y FFprobe disponibles. Conservar el MP4 entregado. Para revisar, mirar los primeros ocho segundos sin sonido y comprobar si se entiende la acción del cursor y el cambio del parlante.
