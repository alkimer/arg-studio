# Distracción del chofer — música de espera · desarrollo v3

> [Walkthrough completo desde la casa de los padres hasta obtener el gasoil](../walkthroughs/felipe_sola_gasoil_walkthrough_completo.md), con diálogos, chistes, inventario y variantes.

> 📗 El autor eligió desarrollar la distracción telefónica (2026-11-18). Cristian intenta hacerse pasar por el proveedor y necesita que Wipi continúe la llamada para poder ir solo a la estación. 📗 El autor pide motivaciones lógicas y deducibles para todas las acciones. 🟡 Los detalles de esta versión siguen pendientes de aprobación.

## Últimas intervenciones del autor

- El número del pedido en un papel tirado en un cesto no le convence. Se retira de la candidata vigente. La alternativa de una pizarra con el faltante sigue propuesta.
- Sugiere un teléfono público comprado por Jim, afuera de su casa, como otra de sus compras por internet. Se incorpora como candidata concreta.
- Pide que descubrir la necesidad de dejar a Wipi al teléfono sea natural y deducible.

## Proveedor e información 🟡

Una distribuidora mayorista de combustible tiene pendiente llevarle gasoil a la estación. Nombre ficticio provisional, «La Reserva». Al preguntar por el desabastecimiento, el chofer cuenta «Me trajeron la nafta y se olvidaron de los dos mil litros de gasoil. Estoy esperando que llamen de reparto». Se puede leer la misma información en una pizarra de trabajo, con varios «llamar otra vez» tachados.

El número de la estación está en su cartel comercial. El jugador aprende el nombre del proveedor y el faltante preguntando al chofer o leyendo la pizarra. Para iniciar el engaño, Cristian dice «Hablo de La Reserva, por los dos mil litros de gasoil que quedaron pendientes». Se usa un asunto comercial reconocible. El número de pedido y el documento del cesto quedan fuera de esta variante.

Los datos descubiertos se conservan en las opciones del teléfono. Una llamada antes de conocer al proveedor permite una charla normal y pistas, y se puede cortar y reintentar.

## El teléfono público de Jim 🟡

El autor propone que esté afuera y sea otra de sus compras. Desarrollarlo como un viejo teléfono público con cable hacia la casa, conectado por Jim, que sabe electrónica. Hay una repisa donde se puede apoyar el auricular y colocar la maceta.

Al mirarlo o preguntar si se puede usar, Jim cuenta «Lo compré por internet. Le anulé el monedero». Cristian pregunta «¿Entonces por qué lo pusiste afuera?». Jim responde «Porque es público». Este diálogo muestra que funciona y permite llamar sin un paso adicional de conseguir monedas. La adaptación es propuesta, pendiente de aprobación.

El jugador puede probarlo y ver el cable antes de conocer el plan telefónico. Al colocar a Wipi junto al aparato, el auricular queda a la altura de su cara. El sprite y el cambio de posición de la maceta hacen visible que alguien se quedó sosteniendo la llamada.

## Cómo el jugador descubre el relevo 🟡

1. El jugador ya sabe que el chofer espera una llamada de reparto y que para contestar entra al local. Usa el teléfono de Jim para llamar a la estación.
2. Con los datos del faltante, Cristian logra que el chofer crea que llama el proveedor. La reacción confirma el éxito, «¡Por fin! A ver, anote porque tengo tres reclamos».
3. El chofer empieza a reclamar por la entrega y requiere respuestas. «¿Me está escuchando?». El jugador puede elegir «Aguarde un momento, voy a consultar el reparto».
4. El chofer rechaza quedarse desatendido. «Otra vez no. Ayer me dejaron veinte minutos hasta que se cortó. Atiéndame usted». Esta línea fija su conducta para los siguientes intentos.
5. Si el jugador intenta marcharse dejando el auricular apoyado, se representa una secuencia breve, sin cronómetro. «¿Hola? ¿Hay alguien?». El chofer corta. Cristian sigue en la vereda de Jim y dice «Conseguí que entre. Pero mientras hablo, estoy atado acá». El fracaso es reversible y aporta información.
6. El jugador ve el auricular, a Wipi como compañero disponible y su objetivo de ir hasta la estación. `Usar` Wipi con el teléfono permite decir «Seguí vos con el reclamo mientras yo voy a buscar el gasoil». Wipi acepta. La lógica del relevo se expresa antes de activarlo.
7. En el nuevo intento, Cristian puede iniciar la llamada y anunciar «Lo paso con Despacho», entregando el auricular a Wipi. El cambio de voz tiene una explicación dentro del engaño. Wipi sigue respondiendo y haciendo preguntas para mantener al chofer en el local.
8. Cristian recupera el control libre y puede ir solo a la estación. Wipi queda físicamente junto al teléfono. El chofer permanece en la llamada mientras el jugador resuelve la extracción.

Si el jugador deduce el relevo de antemano, puede preparar a Wipi antes de llamar o pasárselo durante el primer intento. La llamada fallida enseña, pero no es obligatoria. La escena debe aceptar esta solución anticipada.

## Humor y continuidad 🟡

Wipi mantiene una conversación activa. El chofer pide que revisen el faltante y Wipi solicita aclaraciones redundantes. «¿El gasoil es para la estación?» «Sí». «¿La de servicio?» «¿A cuál cree que llamo?». Las preguntas vienen después de que el jugador decidió dejarlo a cargo. El humor acompaña una función que ya se entiende.

La espera completamente muda o dejar un auricular junto a la radio no sostiene la distracción, según la reacción mostrada en el intento de Cristian. Kelin puede sonar de fondo en lo de Jim, y el chofer se queja de que hasta cuando reclama escucha esa música. El requisito es que Wipi siga contestando.

La llamada activa se mantiene por estado, sin cuenta atrás ni pruebas de rapidez. Si Cristian vuelve sin gasoil, Wipi puede seguir hablando o terminar el intento y repetirlo después. Con el bidón lleno, Cristian vuelve a lo de Jim, termina la llamada y recoge a Wipi antes de salir del pueblo. El cierre no confirma una entrega falsa ni cancela el pedido auténtico. Wipi puede decir «El horario se lo confirma Reparto» y despedirse.

## Puesta en la estación 🟡

Se inspeccionó `output/escenarios/esc_felipe_sola_estacion_servicio/estacion-isaura-sin-chofer.png`. El local visible tiene puerta y ventana a la izquierda de la ambulancia. Se propone colocar el teléfono al fondo, de modo que el chofer entre a contestar y no vigile el tanque. Falta ajustar la ubicación exacta y su oclusión en el fondo real. El teléfono interior y la pizarra son assets nuevos propuestos.

## Orden y alcance

Conseguir el equipo de extracción y preparar la llamada son ramas que pueden hacerse en distinto orden. Para llenar el bidón se necesitan bomba, manguerita y pilas. El engaño telefónico puede ensayarse antes. La representación debe conservar al salir, volver, guardar y cargar el estado del chofer, la llamada, el bidón y la ubicación de Wipi.

El relevo usa al compañero habitual que el jugador lleva en inventario y que puede colocar en la repisa. La escena también incluye a Jim y Frames. Si se agregan opciones de pedirles ayuda con la llamada, sus respuestas tendrán que ser coherentes con sus personajes. No se ha establecido una incapacidad especial de ellos ni un talento exclusivo de Wipi para hablar por teléfono.

## Historial y estado

La versión inicial proponía una nota junto al cartel y una llamada con menú automático. La v2 desarrollaba un duplicado del pedido en un cesto. El autor cuestionó ese hallazgo. Esta v3 desarrolla su idea del teléfono público comprado por Jim y propone usar el conocimiento del faltante en lugar de un número de pedido. Sustituye la espera muda indefinida por un interlocutor que necesita atención activa, mostrando por qué Cristian requiere un relevo. El núcleo de la distracción telefónica está elegido por el autor. Proveedor, pizarra, faltante, puesta, diálogos y mecanismo específico del relevo siguen como propuestas.
