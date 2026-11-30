# La Babosa · Auditoría externa de narrativa y diseño

29 de noviembre de 2026 · Propuestas para discutir

Leí la revisión de Antigravity, incluida su Revisión 1, y la contrasté con el GDD, las escenas, las ActionLists y la planilla gráfica del proyecto Unity. La comprobación fue estática. No hice una partida completa ni medí tiempos con jugadores. Las propuestas de este documento quedan pendientes de aprobación.

## Veredicto

La mejor escena del tramo es el tango de Papá. El jugador usa un objeto absurdo para hacer algo íntimo y enseguida ve una consecuencia concreta. La mejor resolución cómica es que Wipi se convierta en Despacho. Una planta sostiene una mentira telefónica mientras el jugador se va a hacer el trabajo. **Esos dos momentos ya muestran qué sabe hacer La Babosa.** La próxima mejora importante consiste en que el jugador sienta que descubrió ambos por su cuenta y en darle una razón personal para querer llegar a La Tapera.

El principal riesgo del primer acto es la acumulación de operaciones una vez que ya se entendió el plan. La auditoría anterior contaba keypads, registros y preguntas. Después de los cambios hay que mirar otra cosa: **¿en qué clic se le ocurre la solución al jugador y cuántos clics más necesita para verla funcionar?** Una deducción tan buena como «si corto, el chofer sale» merece que la ejecución vaya al ritmo del chiste.

## Qué cambió y qué falta verificar

| Punto | Estado observado | Criterio para la próxima revisión |
|---|---|---|
| Cajón 37 y llamada | El cajón ya presenta la servilleta sin recitar los seis pasos. La llamada agenda el número, disca en un clic y concentra el filtro en identidad y reclamo. | Conservaría el 37 como tutorial de observación. Manchar o invertir la etiqueta agregaría descifrado a un gesto inicial que ya tiene un buen chiste. |
| Morgue y ruta | La planilla gráfica contiene `28372505 · Felipe Sola · TODAY`. El diálogo de la ficha de Juan Pérez da el mismo ID. El chofer habla de Darregueira en la estación. | El cruce ya es deducible. Aclararía si Felipe Solá es la parada de ese traslado y Darregueira el destino final del chofer. La planilla también imprime `2026` en otras filas, por lo que conserva una referencia calendaria aunque se haya quitado el año de la placa escrita de la intro. |
| Wipi y la casa de Jim | `Wipi: Agarrar` habilita lo de Jim tras la charla de La Tapera. El HUD vuelve a marcarlo por la vía de pistas. En la charla de Papá queda el dato de que ponía tangos; el cajón se nombra en la ayuda a pedido. | No encontré una dependencia general del botón de pistas para habilitar a Jim. Probaría también la ruta en que el jugador visita el taller antes de saber que necesita la bomba. |
| Timbre y teléfono | Examinar el tanque o el remito puede activar la demostración según el estado. La voz de lata del intercomunicador y el remate de la cremación figuran en los assets. | Probar salida rápida, entrada anticipada y regreso a la estación. Importa que la confirmación de la pista corresponda a algo que el jugador pudo ver u oír. |
| Servilleta | `ServilletaPaso1` se activa en `OnStart` en seis escenas de Felipe Solá. El renglón dice «Buscá a Wipi», una acción que todavía puede estar pendiente. Los otros cinco renglones tienen estados previstos que aún no se activan. | Si se conserva el tachado, el paso 1 debe corresponder al encuentro con Wipi. Probar el flujo desde la morgue: recoger la servilleta, llegar al pueblo, leerla antes de hablar con él y volver a leerla después. |

Fuentes del proyecto: [índice de diálogos y variables](../DIALOGOS.md), [morgue y cambios de Unity](../walkthroughs/morgue_v4.md), [Felipe Solá paso a paso](../walkthroughs/felipe_sola_gasoil_paso_a_paso.md), [ficha de la servilleta](../../output/items/item_servilleta/item_servilleta.md) y [texto de la intro](../debates/2026-11-03_intro_textos_trailer.md).

## Lo que propondría probar primero

### 1. Morgue · Que el fracaso se acomode al desconocimiento del jugador

El keypad enseña que vale la pena mirar. La camilla enseña que se puede burlar un procedimiento. Mantendría el lector de ficha y el smartwatch. Ya conviven en la implementación, y la gracia puede estar en que el hospital tenga una máquina sofisticada cuyo operador esté harto. Haría que el primer intento fallido devuelva **una sola** señal clara para el dato que falta, con voz del chofer si hace falta. Si la luz queda roja con peso, el problema es la identidad; si falta peso, el problema es lo que lee la balanza. Después se puede reintentar al instante.

> **Chofer:** Peso hay. La ficha no coincide.  
> **Cristian:** Hasta muerto me piden otro documento.

El contraste que aprovecharía es que el jugador puede tener el número correcto y aun así necesitar entender qué representa. Haría que el ID se pueda volver a consultar sin recorrer toda la habitación, o que Cristian lo repita al reconocer la fila. No volvería a montar el playón ni el puzzle de avisar a la familia para mejorar este arranque. Solo arreglaría el aviso a los padres si el relato posterior depende de que hayan recibido una noticia del hospital. [Morgue e intercomunicador](../debates/2026-10-29_morgue_charla_chofer_intercomunicador.md)

### 2. Living · Que la música cambie lo que Papá está haciendo

Coincido con que la música tiene que intervenir temprano. **Primero haría que el tango ya presente se juegue mejor.** El jugador debería poder preescuchar un rock y un tango en el MP3, elegir cuál probar en el parlante y ver dos respuestas distintas. Con rock, Papá sigue pendiente de la TV. Cuando entra el bandoneón, pierde el hilo de Kelin, se vuelve hacia el parlante y él mismo pide apagar la tele. El gesto de apagarla sanciona la decisión del jugador. La familia, una preferencia observada y el sonido hacen el trabajo.

La pista para encontrar la entrada de La Tapera puede quedarse donde ya funciona: Papá, una vez despierto, completa «Por una cabeza». Así el jugador primero deduce **qué música le llega a su padre** y después recibe **qué tango le abre el camino**. Serían decisiones distintas. Para jugar sin audio, los nombres de las carpetas y la reacción subtitulada de Papá deben alcanzar. Probaría este cambio antes de sumar un minijuego nuevo o convertir la morgue en una demostración obligatoria del MP3.

> **Papá:** Esa parte la tocaban más despacio.  
> *Papá marca con dos dedos el compás en el apoyabrazos.*  
> **Papá:** Apagá la tele un segundo, hijo.

Mantendría **«¿Quién es Charly García?» / «Dios.»**. Cristian contesta solo, así que entender el referente en detalle no es condición para avanzar. Le daría a Wipi una réplica que haga entender la prueba en cualquier idioma. *«Listo. Sos vos. Acá ya nadie se acuerda de un músico.»* Una trivia de Kelin le quitaría un chiste local al reencuentro y mediría si el jugador presta atención a algo que todo el pueblo conoce. [Living y charla con Wipi](../walkthroughs/felipe_sola_gasoil_paso_a_paso.md#living)

### 3. Gasoil · Mantener el chiste de Despacho como el centro

En papel hay dos desafíos distintos: sacar a préstamo algo que mueve gasoil y conseguir que alguien atienda el teléfono en lugar de vigilar el tanque. Ambos convergen en un buen clímax. Dejaría el remito visible o consultable durante la llamada. El jugador ya lo encontró; una vez que sabe que tiene que hacerse pasar por quien debe el envío, recordar cuatro cifras aporta poco. Después del primer corte voluntario, una línea de Wipi basta para dejar planteado el problema sin adelantar quién se queda al tubo: *«Si colgás, sale. ¿Con qué lo vas a entretener desde la estación?»*

**Conservaría la billetera como primera solución de la calza.** Entra como prueba de que Cristian no tiene plata y sale como el objeto con el que se compra, por así decirlo, el préstamo más improbable del pueblo. Que el examen muestre el lomo hinchado de recibos y que la mesa se afirme al calzarla. Si la forma del control sin pilas parece igual de adecuada, aceptaría ambas salidas cuando tengan el mismo estado de inventario seguro, o mostraría por qué el control baila bajo la pata. Frames puede resolver esa diferencia en personaje, en el acto de proteger el mate.

> **Frames:** Agarrala tranquilo, te sostengo la mesa.  
> *La mesa se ladea.*  
> **Frames:** ¡EL MATE!  
> **Frames:** Disculpá. Ahora sí.

Para probar el tramo, incluiría una llamada errónea, un corte voluntario y un viaje a la estación sin el bidón preparado. La pregunta es si cada regreso sale de una decisión del jugador y si siempre puede recuperar el hilo sin perder lo que ya consiguió. [Llamada y vuelta por Wipi](../walkthroughs/felipe_sola_gasoil_paso_a_paso.md#lo-de-jim--la-llamada)

## El arco de Cristian y la pregunta del segundo acto

La decisión del autor de mantener **una sola voz** es buena. El defecto de Cristian vive en lo que hace ante el afecto, no necesita un cambio de registro. Plantaría dos gestos cortos. Después del tango, Papá pregunta *«¿Te quedás a escucharla conmigo?»* y Cristian mira el control o pregunta por la camioneta. Si el jugador no tiene apuro puede quedarse y escuchar unos segundos. En el taller Jim puede recordar un detalle trivial de una gira, y Cristian ponerse enseguida a hablar de la bomba. Dejaría las acusaciones para Axel. Su frase sobre que el Evento le vino bien a Cristian funciona como un golpe injusto, no como explicación de lo que sentía.

**Conservaría los seis pasos de la servilleta.** Revelan la misión y su orden: transmitir antes de romper. Dejan abiertas la identidad de Kelin, las consecuencias de lo que Cristian haga y la pregunta de si va a poder cantar delante de alguien. Para que la hoja no se convierta en un mandado, el segundo acto necesita cambiarle el significado a una instrucción, especialmente a «Graben una canción que valga la pena».

Mi candidato para ese giro: **una canción de Kelin lleva un fragmento auténtico que solo se entiende al escuchar un ensayo viejo de La Babosa**. La ficha del antagonista ya planta el verso reciclado. Lo convertiría en una comparación jugable mediante el MP3, con reproducción A/B y el fragmento cotejable por texto o motivo visual. La coincidencia revela que Kelin tiene acceso a algo íntimo sin resolver si lo confiscó, se lo vendieron o estaba ahí. Los demás indicios, incluida la lápida, conservan su función. Como consecuencia, Cristian se da cuenta de que recuperar un archivo viejo y pasarlo al aire se queda corto: necesita a la banda tocando algo que Kelin no controle. El giro puede ocurrir aunque Axel todavía no sepa que Cristian volvió.

La consola de grabación me interesa si el jugador elige **qué versión expresa algo**, entre dos tomas completas. Una entrada en que la banda se espera y vuelve junta dice más que cuatro botones cuyo valor correcto es «errores al máximo». La prueba de vida en el clímax debería ser una relación observable: alguien en el público reconoce algo y contesta, y Cristian tiene que seguir cantando para esa persona. En un bloque en vivo por turnos, haría que las decisiones cambien quién inicia, quién sostiene el compás y quién entra en el siguiente verso. El público puede reaccionar mal y el siguiente compás permite reparar. Así el jugador se expone con Cristian sin rendir una prueba de timing.

Hay una decisión causal que tomar antes de escribir los rescates: **qué consigue una canción al sonar y qué vuelve a perderse mientras la antena siga funcionando**. Mi punto de partida es que el tango abre una recuperación local y la antena aún puede volver a taparla. La transmisión amplifica esa recuperación a todo el mundo, y apagar la antena evita que la señal vuelva a imponerse. Es una propuesta para que la regla de los rescates coincida con la servilleta. La otra decisión es editorial: la ficha de Kelin y la de Tocho confirman que **Axel toca el bajo y Frames la segunda guitarra**. La macro todavía conserva la formación anterior. La ficha de Kelin, a su vez, habla de Axel y Tocho como si hubieran compartido escenario, aunque la ficha de Tocho establece que nunca tocó en vivo. Conviene unificar esos hechos antes de escribir los recuerdos de la banda. [Cristian](../personajes/npc_tocho.md) · [Kelin / Axel](../personajes/npc_kelin_duma.md) · [Macro v06](../ideas/idea_v06.md)

## Corte del demo y plan de prueba

Mi corte objetivo es **la pared de La Tapera**, con una condición: que el jugador ya haya hecho por lo menos un gesto musical con consecuencia y que la llegada pague el trabajo del viaje. Palito abre la pared, aparece el material de la banda, y Cristian puede **darle play a una grabación guardada ahí** en el MP3 de la morgue. Queda una pregunta personal para querer continuar. *«Hay que juntar a los demás.»* Si se conserva la prueba de Palito, usaría una llamada y respuesta breve y repetible, con iconos y sin reloj. Las pistas pueden revisarse desde ahí o desde el inventario. Una pregunta que comprueba si el jugador leyó un fondo de la cinemática no aporta lo mismo.

La tumba funciona después de que el jugador conoce a Axel y tiene una letra con la cual cotejar la inscripción. Cortar en Felipe Solá puede servir como build de prueba del flujo actual, justo cuando salen con Wipi hacia López Lecube. Mediría la duración antes de tratar cualquiera de esos cortes como un demo de 30, 40 o 75 minutos; los tiempos y números de dificultad de la revisión original son estimaciones.

| Orden | Qué probaría con jugadores nuevos | Qué observaría |
|---|---|---|
| 1 | Desde la morgue hasta salir con la camioneta, una vez sin abrir el HUD de pistas | Dónde se pierde el objetivo, dónde se entiende la solución y qué tiene que recordar el jugador sin ayuda. Probar también la visita temprana a Jim. |
| 2 | Dos versiones del tango, con y sin preescucha | Si el jugador puede explicar qué hizo volver a Papá y a qué atribuye la reacción. Una prueba sin audio y otra con la interfaz en inglés. |
| 3 | Llamada con una equivocación y traslados rápidos | Si el remito basta para volver a la conversación, si queda claro por qué Wipi se queda, y si los viajes posteriores se sienten como resolución o repetición. |
| 4 | Una versión corta grabada del cierre en La Tapera | Qué recuerda el jugador, qué pregunta se lleva y qué le dieron ganas de hacer a continuación, antes de ampliar al cementerio. |

Para una revisión comercial aparte, evitaría basar decisiones de escritura en el porcentaje de compradores en inglés de la auditoría anterior o en su promesa de que cambiar nombres blinda al Club 27. Tampoco prometería reemplazar cada asset en una campaña sin tener acordado ese alcance. En cuanto al guion, el voseo y el humor seco del pueblo son parte del atractivo. La localización debe preservar qué hizo gracia y qué pista dio cada línea, en especial el puente entre la pista del caballo y el título del tango.

La comprobación de scripts leyó 9 conversaciones y 255 listas. Dio cinco avisos de diálogo, todos por `ServilletaPaso2` a `ServilletaPaso6`, y cero avisos de saberes. El recorrido real, la legibilidad en pantalla y los tiempos siguen pendientes de prueba jugable.
