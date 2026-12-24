# La Babosa · Una canción y doce oyentes

🟡 Propuesta de ChatGPT · 24/12/2026 · Para revisar con Marco. [Tráiler de referencia v07](../../output/intros/mashup/revisiones/trailer-maqueta-v07/La-Babosa-Trailer-Mashup-v07.mp4) · [Traspaso](../../output/intros/mashup/Traspaso-trailer-v07.md). No hay v08 renderizada. Los tiempos de abajo son minutos, segundos y milésimas del archivo actual.

## La idea de dirección

El público tiene dos caras. Para Cristian son las personas que abuchean detrás del telón. Para el espectador termina siendo Wipi, que se acuerda de la banda cuando hasta los músicos la olvidaron. El chofer convierte los doce oyentes en un fracaso. Wipi convierte a uno de esos doce en alguien a quien le importó la banda.

Del planteo de Gemini tomaría el antes, el Evento y la apuesta. El antes ya está en los dos segundos de póster con la Strato roja. El mismo hombre despierta apagado y escucha al mismo cantante en todos lados. La voz nombra el Evento. El trato pone en juego su vida. Reservar la condición más difícil para el final. No contar el origen de la señal ni anticipar quién recuerda.

## Prueba de locución

Barítono estadounidense maduro, grave y cálido, con autoridad tranquila. Como alguien que conoce el final y le tiene cariño a Cristian. Sostener la seriedad frente al absurdo. Grabar cada intervención por separado, sin acelerar palabras para encajarlas. Quitar las franjas bilingües de la voz guía. En la versión subtitulada dejar una sola traducción discreta fuera de la interfaz. Mantener los diálogos, el inglés del juego y los nombres de los lugares.

| Ventana v07 | Voz en inglés | SUB_ES y dirección |
|---|---|---|
| 00:00,45–00:02,45 | They call it the Event. | Lo llaman el Evento. Entrar en la cola del golpe del póster. |
| 00:02,75–00:06,95 | Six months ago, the world forgot real music. | Hace seis meses, el mundo olvidó la música real. |
| TV, antes del piano | Only Kelin Duma remained. | Solo quedó Kelin Duma. Decirlo con la misma solemnidad, sin placa. Hacer una pausa breve y dejar que se escuche «Like, like, like» en la tele hasta que caiga el piano. |

En la v07 el piano cae a los 8,12 s. Quedan apenas 1,17 s después de «real music». Para esta prueba, prolongar el plano de la tele lo necesario para que entren la frase y la pausa sin acelerar la voz. Los tiempos siguientes siguen referidos a la v07.

| Ventana v07 | Voz en inglés | SUB_ES y dirección |
|---|---|---|
| 00:26–00:30 | Cristian used to sing in a rock band. | Cristian cantaba en una banda de rock. Sobre el haz. |
| 00:30,5–00:34 | One song could bring it all back. | Una canción podría devolverle la memoria al mundo. Dejar que el clic del jugador muestre cómo. |
| 00:35–00:41,5 | Hack Kelin Duma’s speakers. Play tracks by real underground rock bands. | Hackeá los parlantes kelindumizados. Hacé sonar a bandas de rock reales del under. Dar aire entre las dos frases y salir antes del rayo. |
| 01:07,8–01:13,7 | But first, he owes an apology to the friend he left behind. | Pero antes, le debe una disculpa al amigo que dejó atrás. No pronunciar Wipi ni planta. |
| 01:20,8–01:23,5 | Now he needs his old band back. | Ahora necesita reunir a su vieja banda. Empezar al final del abrazo y entrar al taller sin placa. |
| 01:54,25–01:56,4 | He’s faced death. | Ya se enfrentó a la muerte. Dejar una respiración. |
| 01:56,65–01:59,6 | He’s never faced an audience. | Nunca se enfrentó a un público. Subrayar «never» con una pausa breve. El plano de Cristian y Jim queda sin voz. |

Probar primero apertura y cierre con la misma voz. Si en el centro hay demasiada explicación, retirar la frase «One song could bring it all back» antes de sacrificar el audio del juego ya elegido. No hay narrador asignado. Elegir y cotizar antes de generar.

## Montaje y mezcla

Mediciones del MP4 estéreo mediante FFmpeg ebur128, análisis de ataques y revisión visual por cuadros. No hubo escucha crítica de corrido. Integrada −16,8 LUFS, rango 10,5 LU, pico verdadero −1,0 dBTP. Los valores de ajuste son puntos de partida relativos a la mezcla actual, no medidas de pistas aisladas. Conservar el volumen global aproximado y medir de nuevo después de añadir la voz.

| Marca de origen | Propuesta para la prueba |
|---|---|
| 00:00–00:11,5 | Mantener los dos segundos de póster. Bajar el golpe inicial unos 3 dB bajo la voz. Dejar oír la alarma y la tele por turnos. Cortar a Kelin con la caída del piano. Probar 6–8 cuadros de aire después del impacto. El tramo del piano alcanza −7,2 LUFS momentáneos. Probar primero −2 dB solo ahí. |
| 00:11,5–00:25,25 | Dejar seca la burocracia. Conservar «Transportation is included» y la bolsa. No encimar al locutor con el trato. Subir la oferta unos 2 dB si queda lejos de la empleada. |
| 00:25,25–00:44,25 | Mantener el comienzo bajo de MGO como anticipo. Evitar una subida completa en la resurrección. En la v07 el rayo visible ocupa los cuadros 1012–1061. El aumento de ganancia llega en el 1063, pero hay un ataque musical marcado recién cerca de 44,83 s. Probar adelantar el audio de este primer bloque unos 14 cuadros, conservando la envolvente de volumen en la línea de tiempo. Revisar el final del rayo y el cambio a notas. Mantener el fotograma completo. |
| 00:44,25–01:03,17 | Conservar POINT. CLICK. ROCK. Probar las tres palabras acumuladas a intervalos de 15 cuadros, sobre acentos medidos de la pista ya desplazada. Pulso aproximado de 0,63 s, unos 95 pulsos por minuto. Ajustar a los ataques locales. Cortar en seco al chofer. Nada debajo de «twelve monthly listeners». |
| 01:03,17–01:20,83 | Hacer coincidir la vuelta del tema con el movimiento del pin. Mantener el mapa y los pueblos reales. Bajar la música 5–7 dB adicionales bajo la disculpa. Dejar la voz de Wipi en primer plano y dos segundos de abrazo. |
| 01:20,83–01:37,92 | Eliminar la placa de la banda y anticipar la voz sobre el abrazo. Preservar la entrada, las miradas, la selección y el chiste de Jim. El juego tiene texto en inglés sin doblaje en este tramo. Dejarlo leer. Probar −4 dB de música durante el taller y un hueco de medio pulso al aparecer «garden slug». Evitar otro narrador sobre las opciones. |
| 01:37,92–01:52,92 | Desde la misión hasta LIVE. hay unos 32 s con la ganancia de MGO constante. Recuperar los 4 dB del taller progresivamente en teléfono, llamada, iglesia y órgano. Conservar gameplay mudo. Usar como referencias los ataques actuales de 97,75, 101,55, 104,69 y 107,84 s. Alinear las acciones visibles, no cada corte por obligación. Una sola placa con RECORD ONE SONG. y luego LIVE. Mantener el corte musical de 112,92 s, ya cercano al acento de 112,89 s. |
| 01:54,25–02:14,67 | Cambiar el regreso al cielo por negro breve y abucheos lejanos. Dejar que el público irrumpa al decir «audience». Al pasar detrás del telón, conservar el cambio de perspectiva y los cuatro segundos de duda. No abrir el telón. Micrófono, título y COMING SOON. Wipi conserva las dos frases, la sonrisa y el último rostro. Terminar en #SAVETHEMUSIC. |

Los dos bloques de MGO se montan por separado. Si se mueve el primero, revisar la continuidad en el regreso del mapa. No desplazar en bloque la segunda parte ni estirar el gameplay. Después de sacar placas, volver a marcar los acentos sobre el nuevo corte. Priorizar la comprensión del taller y de la confesión sobre una duración objetivo.

## Qué comparar

Una prueba A/B de la apertura hasta la ficha y otra desde RECORD ONE SONG. hasta Wipi. Misma imagen y sonoridad comparable. A conserva las guías escritas de v07. B lleva voz y subtítulos breves. Verificar si quien lo ve por primera vez puede contar qué se perdió, por qué cantar en vivo es un problema y qué significan los doce. Si se pierde el chiste del piano o cuesta leer el juego, quitar locución antes de subirla.
