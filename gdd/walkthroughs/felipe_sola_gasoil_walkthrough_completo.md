# Felipe Solá — walkthrough completo del gasoil

> ⚫ **SUPERADO (2026-12-01).** Lo vigente de este tramo es [el paso a paso](felipe_sola_gasoil_paso_a_paso.md), `gdd/DIALOGOS.md` (Unity) y `gdd/historia_macro.md`. Este archivo queda como historial.

> **Versión de trabajo del 18 de noviembre de 2026.** Desde el frente de la casa de los padres de Cristian hasta llenar el bidón, recuperar a Wipi y dejar el camioncito listo para López Lecube.
>
> ⚠️ **Vigencia (27 de noviembre de 2026):** lo implementado en Unity manda. La referencia al día es
> [el paso a paso](felipe_sola_gasoil_paso_a_paso.md) + `gdd/DIALOGOS.md`. En el cuerpo de este archivo quedan
> partes viejas: **el camioncito** (es la camioneta de Papá), **el control sin pilas como calza** (es la billetera;
> del control solo sirven las pilas), **La Reserva, la pizarra y el cartel** (es PampaPetrol y el remito del surtidor,
> pedido 3421, tel. 492012), **la prueba de Kelin** (es el chiste de la lamparita: «¿cuántos guitarristas hacen falta para cambiar una lamparita?» — «Cinco. Uno la cambia y los otros cuatro dicen que ellos la hubieran cambiado mejor.»; Charly García salió el 2026-11-30), **la mesa de carrete en el pasillo** (es una mesa de madera con una pata corta, adentro de la casa de Jim) y **Wipi como ítem
> del inventario** (vive en la pantalla y pasa al teléfono con «Le paso con Despacho»). Los pasos 10b, 17 y 18 ya
> están al día.
>
> 📗 indica decisiones expresadas por el autor. 🟡 indica una propuesta de escritura o diseño pendiente de aprobación. Los diálogos son borradores. El recorrido desarrolla una solución completa para discutir y producir, con las decisiones pendientes identificadas al final.
>
> El Ford 4000 usa **gasoil**. Ese es el combustible que se busca en este tramo. 📗 Es siempre gasoil: si alguna nota vieja dice nafta, es un error.
>
> **Verbos:** los seis de la rueda implementada en Adventure Creator — `Mirar`, `Examinar`, `Usar`, `Empujar`, `Hablar` y `Agarrar`. Abrir un cajón, una caja o una tapa se hace con `Usar`. Combinar es `Usar` *objeto* con *objeto*.
>
> **Revisión 4, 19 de noviembre de 2026 — alternativa 6 aprobada por el autor.** El control de Papá Cristian reemplaza a la bomba que calzaba la mesa de Jim. Sus pilas alimentan la bomba. Los pasos 19 a 27 desarrollan la solución vigente. El teléfono público está separado de las reposeras y su repisa sirve para la llamada de Wipi.
>
> **Revisión 5, 20 de noviembre de 2026 — flujo C del living aprobado por el autor.** 📗 Se hackea el **parlante** del papá, no la tele. La tele solo pasa a Kelin y se apaga con su botón rojo, porque la tecla del control no anda. Con rock, Pincho pide cortarlo y la tele sigue prendida. Con un tango, Pincho pide apretar el botón rojo; con la tele apagada recupera la memoria y recién ahí suelta el control. Se agregaron tres pistas para el móvil del tango: Pincho casi tararea, Wipi une la tele con el olvido y Cristian dice el plan al cargar el pendrive. Discusión en `gdd/opiniones/2026-11-20_control_tele_parlante_living_gemini.md`. Pasos 7 a 9 y 11, y las tablas de las secciones 14 y 15.
>
> **Revisión 6, 24 de noviembre de 2026 — cuándo se habilita lo de Jim, aprobado por el autor.** 📗 Lo de Jim aparece en el mapa **en el paso 6, al llevarse a Wipi**: Cristian pregunta por Jim y Frames porque la misión es rearmar La Babosa. La línea de Wipi del paso 18 queda como **pista de respaldo**, no como lo que abre el lugar. Lo que habilita *llevarse* la bomba es haber visto el tanque de la ambulancia (paso 17). 📗 **Jim y Frames están afectados por el Evento**: no se acuerdan de La Babosa y escuchan Kelin Duma. Discusión en `gdd/opiniones/2026-11-24_habilitar_casa_jim_mapa_gemini.md` y una segunda opinión externa que el autor pegó. Sección 2, pasos 6 y 18, y la nueva «Visita temprana» de la sección 7.
>
> **Revisión 7, 26 de noviembre de 2026 — casa y frente, indicado por el autor.** 📗 El **bidón está tirado en la vereda**, al lado del camioncito, no en la caja térmica. 📗 **Wipi cree que a Cristian también lo tomó el Evento**: en la charla se da cuenta de que no y se alegra. Recién ahí Cristian le dice que es una larga historia, que tiene que recuperar a su vieja banda y que necesita instrumentos. 📗 Wipi abre con «Mirá quién volvió. El que se fue y me dejó acá… Igual sin rencores. ¡ALL GREEN!». 🟡 Se aclara **por qué gasoil y cuándo da Papá las llaves**: en la charla con Papá, después de *Por una cabeza*. Pasos 1, 3, 4, 5, 10 y 12, y las tablas.
>
> **Revisión 9, 26 de noviembre de 2026 (autor).** 📗 López Lecube se activa en el **mapa grande del inventario**, no en el mapa de Felipe Solá. 📗 Lo de Jim sí va en el mapa de Felipe Solá. 📗 Wipi dice «tu vieja guitarra», no «Telecaster».
>
> **Revisión 10, 26 de noviembre de 2026 (autor), implementada en Unity.** 📗 El camioncito pasa a ser **la camioneta** de Papá en todo el juego. 📗 Vocabulario neutro: sin argentinismos ni modismos locales, se mantiene el voseo. 📗 Wipi prueba a Cristian con ~~«¿Quién es Charly García?» — «Dios.»~~ *(hoy: el chiste de la lamparita)* — «¿Cómo recuperaste la memoria? ¡Qué milagro y qué alegría!» (se cae la prueba de Kelin Duma con tres respuestas). 📗 Wipi no va al inventario: queda siempre visible abajo a la derecha, animada; un clic y se habla con ella (da una pista del objetivo del momento) y habla en un globo de humo con borde rasta que se desvanece. 📗 La calza de Jim es la billetera vacía; del control solo se usan las pilas. 📗 El comedor: «Por el momento no hay nada que me interese ahí.» 📗 El cursor cambia sobre los destinos habilitados de los dos mapas. 🟡 Pendiente: el paso de dejar a Wipi en el teléfono público hay que rediseñarlo, porque ya no es un ítem que se pueda usar.
>
> **Revisión 8, 26 de noviembre de 2026 — implementado en Unity, indicado por el autor.** 📗 **Cada lugar nuevo que aparece en una charla abre el mapa y resalta el destino** (López Lecube en la charla de la tapera, lo de Jim al llevarse a Wipi). 📗 **No hay ítem de llaves del camioncito**: Papá dice que tiene la llave puesta. 📗 El pedido del camioncito **nace en el mapa**: al elegir López Lecube, Cristian dice que es demasiado lejos para ir caminando, y recién ahí se le puede pedir el camioncito a Papá. 📗 Si se le pide la moto a Jim, **está rota**. 📗 Mirar el camioncito: «El camioncito de reparto de mi viejo»; Usar: «Si lo necesito, se lo voy a pedir a mi viejo». La alegría de Wipi (hojas, humo verde) queda **pendiente**. Pasos 5, 6, 10, 13 y la nueva sección «López Lecube en el mapa».

## 1. Punto de partida y decisiones de esta versión

Cristian llegó a Felipe Solá escondido en la ambulancia y salió sin que el chofer lo viera. La estación pertenece al chofer, que también trabaja trasladando cuerpos. El chofer cree que perdió al muerto que llevaba. Cristian se dirige a la casa de sus padres porque la servilleta del BAR 27 le indicó que buscara a Wipi.

### Base de la historia 📗

- Wipi no fue afectado por el Evento. Conoce la existencia de la tapera y sabe que allí quedan instrumentos y equipos.
- Wipi vio que Papá Cristian entregó las cajas de La Babosa a Palito. Recuerda que la entrada se relaciona con «un tango de un caballo», pero olvidó el título.
- Papá Cristian es amnésico. Cualquier tango del pendrive del cajón puede devolverle la memoria. Entonces identifica *Por una cabeza*.
- El reproductor de Cristian puede reemplazar a Kelin en los aparatos del escenario. En esta casa, Kelin suena en la tele.
- Papá Cristian presta el camioncito, un Ford 4000 gasolero con caja térmica. Está sin combustible.
- La estación está sin gasoil. La ambulancia tiene combustible y se obtiene con la bomba que entrega Jim.
- Jim y Frames toman mate afuera de la casa de Jim. Jim sabe electrónica y compra por internet cosas que no necesita.
- 📗 **Alternativa 6, aprobada el 19 de noviembre de 2026.** La bomba calza la mesa del mate. Cristian la sustituye por el control vacío de Papá Cristian, conserva las pilas y obtiene la bomba con sus dos mangueras.
- 📗 **La mesa ya no es un carrete** (autor, 27 de noviembre de 2026): es una **mesa de madera con patas**, adentro de la casa de Jim. La pata de adelante a la izquierda no llega al piso y la bomba la calza; se reemplaza con la billetera. *(Antes, 25 de noviembre: carrete de madera con la bomba bajo un borde de su base circular. Descartado.)*
- El autor eligió desarrollar una llamada de falso proveedor. Cristian necesita dejar a Wipi manteniendo la conversación para poder ir solo a la estación.
- El autor sugirió un teléfono público afuera de lo de Jim, comprado por él.
- El fantasma de Wipi en la puerta trasera (`pz_el_muerto_que_habla`) quedó **descartado**. La llamada es `pz_la_llamada_falsa`.

### Resoluciones de trabajo para completar el recorrido 🟡

| Elemento | Elección para este documento |
|---|---|
| Bomba de Jim | 📗 Mini bomba de trasvase con carcasa rígida que Jim usa como calza de la mesa de carrete. Admite las dos AA del control e incluye dos mangueras transparentes del mismo grosor, una corta y una larga: la larga chupa del tanque y la corta larga al bidón. |
| Destrabe de la bomba | 📗 «El control de la mesa». Usar el control sin pilas con el borde del carrete mantiene firme la mesa y libera la bomba. Jim ayuda levantando ese borde durante el intercambio. |
| Proveedor | Distribuidora de combustible «La Reserva», nombre ficticio provisional. |
| Información para el engaño | Nombre de la distribuidora y entrega pendiente de 2.000 litros de gasoil. Se conocen por el chofer o una pizarra. |
| Teléfono de Jim | Viejo teléfono público conectado a la casa. Jim anuló el monedero. |
| Teléfono de la estación | Está dentro del local, suficientemente al fondo para que al atender el chofer deje de ver el tanque. |
| Duración de la distracción | Wipi mantiene la llamada hasta que Cristian vuelve a buscarlo. La actividad se sostiene por estado de escena. |

## 2. Inventario y objetivos al empezar

**Inventario inicial** — servilleta del BAR 27, llaves de la casa y reproductor de Cristian. El reproductor tiene música de su catálogo base. Los tangos se consiguen en la casa.

**Objetivo inicial** — encontrar a Wipi y averiguar dónde conseguir instrumentos.

El jugador se mueve mediante el mapa del pueblo. La casa y la estación ya son lugares conocidos. 📗 Lo de Jim se habilita en el paso 6, cuando Cristian se lleva a Wipi y pregunta por Jim y Frames (variable global `LoDeJimEnMapa`). Desde ahí es un destino opcional en paralelo al tango del papá.

## 3. Frente de la casa — volver a entrar

### Paso 1 — Mirar la casa y el camioncito

**Acción** — `Mirar` la puerta y el Ford 4000 estacionado en la calle.

Se oye la tele desde afuera. 📗 Contra el paredón de la vereda, al lado del camioncito, hay un bidón de gasoil viejo tirado (revisión 7).

> **Cristian** — El camioncito de reparto de mi viejo. 📗

**Función** — presentar el futuro transporte antes de necesitarlo.

**Chiste alternativo, opcional**

> **Cristian** — Si arranca, es patrimonio histórico. Si no arranca, también.

### Paso 2 — Probar el timbre, opcional

**Acción** — `Usar` el timbre.

Suena adentro. La tele continúa a todo volumen y nadie abre.

> **Cristian** — Lo debe tener de adorno.

Este intento muestra por qué tiene sentido usar las llaves que Cristian ya lleva.

### Paso 3 — Entrar

**Acción** — `Usar` las llaves de la casa con la puerta.

Cristian entra. Papá Cristian está sentado mirando Kelin Duma. Wipi está en su maceta.

> **Papá Cristian**, sin darse vuelta — Cerrá, que entra frío.

El bidón de la vereda se puede agarrar antes de entrar (ver paso 12). En ese caso Papá no lo menciona en el paso 10.

## 4. Interior — Wipi, la tapera y el tango

### Paso 4 — Reencontrarse con Wipi

**Acción** — `Hablar` con Wipi.

📗 **El beat** (autor, 26 de noviembre de 2026): Wipi cree que a Cristian también lo tomó el Evento. En la charla se da cuenta de que no, y se alegra. Recién ahí Cristian le cuenta que es una larga historia, que tiene que recuperar a su vieja banda y que necesita instrumentos.

> ~~**Wipi** — Mirá quién volvió. El que se fue y me dejó acá… Igual sin rencores. ¡ALL GREEN!~~ *(sacada, 2026-12-25)*
>
> **Wipi**, bajando el humo — Aunque… vos también venís con el bocho lavado, ¿no? Como todos. A ver, decime: ¿quién es Kelin Duma?

🟡 **Opciones de Cristian** (las tres sirven; ninguna es un callejón):

| Opción | Respuesta |
|---|---|
| «Una licuadora con autotune.» | **Wipi** — ¿Licuadora? … ¿LICUADORA? |
| «El que tiene al viejo hipnotizado.» | **Wipi** — Hipnotizado. Dijiste hipnotizado. Los tomados dicen «un artista». |
| «Ni idea. ¿Uno que grita en la tele?» | **Wipi** — ¿Ni idea? Hermano, los tomados lo tienen de fondo de pantalla en el alma. |

Las tres terminan igual:

> **Wipi** — ¡No te tocó! ¡Volviste, hermano, volviste de verdad! *(las hojas se le sacuden; larga una bocanada de humo verde)* Acá soy el único al que no tocó el Evento, man. Pensé que me quedaba solo con el viejo y la tele.
>
> **Cristian** — Es una larga historia. Pero tengo que recuperar a mi vieja banda. Y para eso necesito instrumentos.

**Por qué Wipi se da cuenta** — los que tomó el Evento solo conocen a Kelin y lo admiran; Cristian se burla de él. La prueba sale de lo que Wipi ve todos los días en el living: Papá mirando a Kelin sin pestañear.

🟡 Se sacan del texto anterior «La servilleta dice que sos el único que puede ayudarme» y el remate de la mudanza: el reencuentro ya tiene su chiste con el ALL GREEN y la prueba.

### Paso 5 — Preguntar por instrumentos

**Acción** — la charla sigue sola desde «necesito instrumentos». Si se corta, `Hablar` con Wipi otra vez y elegir «Necesito instrumentos. ¿Dónde consigo?».

> **Wipi** — Uh, hermano. Eso está bravísimo. La policía del arte confisca y destruye todo lo que huela a música de verdad.
>
> **Wipi** — Quedan poquitos a los que no tocó el Evento y todavía guardan cosas. Palito, por ejemplo. Vino a esta casa unos días después del Evento y, con un verso, se llevó cosas de La Babosa. Tu vieja guitarra, equipos, material.
>
> **Cristian** — ¿Mi guitarra? ¿Y adónde se la llevó?
>
> **Wipi** — Armó un escondite con todo lo que pudo rescatar y le dice La Tapera.
>
> **Cristian** — ¿Y cómo llego?
>
> **Wipi** — Queda cerca de la iglesia de López Lecube. Parece que la entrada está en la iglesia misma, pero es supersecreta.

📗 **Se abre el mapa grande** (el ítem Mapa del inventario, no el de Felipe Solá; revisión 9): López Lecube parpadea con un anillo amarillo y Cristian dice «López Lecube. Queda lejos, pero ya está en el mapa.» Se cierra el mapa y la charla sigue:

> **Wipi** — A tu viejo le habló de un órgano… y de un tango. Uno de un caballo. Se me fue el nombre.
>
> **Cristian** — ¿El viejo se acordará?
>
> **Wipi** — Antes te decía hasta quién había tosido en la grabación. Ahora no se acuerda ni de lo que cenó. Pero escuché a Palito decir que a uno le devolvió la memoria haciéndole escuchar otra vez la música que le gustaba.
>
> **Cristian** — Al viejo le gustaban los tangos…

**Lo que puede deducir el jugador** — Papá Cristian es una fuente razonable para identificar el tango. El destino es López Lecube porque allí está la entrada que lleva a los instrumentos.

### Paso 6 — Llevar a Wipi

**Acción** — `Agarrar` Wipi.

Antes de recogerlo, Wipi dice en la charla de despedida que quiere acompañar a Cristian.

> **Wipi** — Y esta vez me llevás. Ya me dejaste una vez.
>
> **Cristian** — Dale.
>
> **Wipi** — Cuidado con las hojas, hermano.

Wipi pasa al inventario. Se puede `Hablar` con él desde allí. Si se intenta salir sin recogerlo, llama a Cristian y permite volver a buscarlo.

📗 **Al llevárselo, Cristian pregunta por el resto de la banda** (revisión 6):

> **Cristian** — Che, ¿y Jim y Frames? ¿Siguen haciendo guardia con el mate en lo de Jim?
>
> **Wipi** — Firme como siempre. Pero ahorrate el discurso de La Babosa: el Evento les lavó el bocho y ahora no salen de Kelin Duma.
>
> **Cristian** — ¿Kelin qué? Dejá, cuando pase por ahí los despabilo de un sopapo.

📗 **Se abre el mapa y se resalta lo de Jim** con el anillo. **Cristian** — Lo de Jim. Donde siempre.

**Resultado** — se habilita **Lo de Jim** en el mapa del pueblo (`LoDeJimEnMapa = true`). Cristian conoce la casa de su baterista de toda la vida; lo que le da Wipi es el motivo para ir ahora: ver si a sus compañeros también los alcanzó el Evento. Ir es opcional y no compite con el tango del papá.

### Paso 7 — Preguntar a Papá Cristian por el tango

**Acción** — `Hablar` con Papá Cristian y elegir «¿Te acordás de un tango de un caballo?».

> **Papá Cristian** — ¿Un qué?
>
> **Cristian** — Un tango. Gardel.
>
> **Papá Cristian** — Gardel… Me suena el nombre. Me suena… ta-ra-rá, ta-ra… No. Se fue.
>
> **Wipi** — Ponía tangos todas las tardes. Tenía un pendrive en ese cajón. Desde que la tele le pasa a ese Kelin, no se acuerda ni de lo que cenó.

Se hace visible la pérdida de memoria. La respuesta no revela el título que busca el jugador.

📗 **El móvil del tango** (2026-11-20). El tarareo muestra que la música sigue adentro de Pincho y que algo la puede despertar. Wipi une la tele de Kelin con el olvido y señala el cajón. El jugador deduce: si el viejo escucha sus tangos, se puede acordar del título. Leer los títulos no alcanza, porque *Por una cabeza* no dice «caballo»: eso lo sabe Pincho.

Se puede descubrir el pendrive mirando y abriendo el mueble antes de pedir la pista.

### Paso 8 — Encontrar los tangos

**Acción** — `Usar` el cajón del mueble. El cajón tiene `Mirar`, `Examinar` y `Usar`; no tiene `Agarrar`.

Se ve el primer plano del cajón abierto con el pendrive.

> **Cristian** — El pendrive de tangos de mi papá. Me lo llevo.

Dos segundos después suena el ruido del inventario, el pendrive pasa a Cristian y el primer plano cambia al cajón vacío.

📗 **Pista del puerto** (autor, 2026-11-20) — `Examinar` el reproductor en el inventario, en cualquier momento:

> **Cristian** — Mi reproductor. Tiene un puerto USB al costado: se le puede cargar música desde un pendrive.

Con los tangos ya cargados dice «Ya tiene los tangos del viejo, cargados desde el pendrive.» `Usar` el pendrive solo responde «Así solo no suena. Tiene que ir al reproductor.»

**Acción** — `Usar` el pendrive con el reproductor. Se carga el tango de Gardel (`StreamingAssets/Musica/Tangos/CARLOS GARDEL – tango.mp3`).

📗 (autor, 26 de noviembre de 2026) Se muestra el reproductor con el pendrive enchufado (`output/items/item_mp3/mp3-player-loading-01.png`, *LOADING MP3 FROM USB*). La barra vacía se llena en diez tramos, con un pitido cada uno; al 100 % suena un pitido doble, se cierra la imagen y:

> **Cristian** — Listo. Tangos cargados.

No se explica para qué: que el tango le devuelve la memoria al viejo ya lo dijo Wipi.

Se agregan los tangos al catálogo, incluido *Por una cabeza*. Cristian dice el plan en voz alta: el jugador confirma que va por buen camino.

### Paso 9 — Ponerle un tango a Papá Cristian 📗 (flujo C, 2026-11-20)

**Acción** — con el reproductor, tirarle el rayo al **parlante** del mueble y elegir cualquier tango del pendrive. El parlante empieza a sonar y le salen ondas.

> **Papá Cristian** — ¿Qué es eso? ¡Qué hermoso! Apagá esa tele de porquería, nene.

📗 (autor, 2026-11-25) Cristian va solo hasta la tele y la apaga con el botón rojo; el jugador no tiene que hacerlo a mano. Si la tele ya estaba apagada, Papá Cristian pasa directo a escuchar.

> **Cristian** — Botón rojo. Chau, Kelin.

La tele queda negra y muda. Solo se oye el tango.

> **Papá Cristian** — …Ahora sí. Ahora se escucha.
>
> **Papá Cristian** — Esto es un tango. Con bandoneón y todo.
>
> **Papá Cristian** — Yo esto lo bailaba con tu vieja en el club. Los sábados.
>
> **Papá Cristian** — ¿Cuánto hace que no escuchaba música, nene? ¿Qué me pasó?
>
> **Cristian** — Kelin Duma te pasó, pa.
>
> **Papá Cristian** — Años mirando a ese Kelin… y me olvidé de lo que era la música.

Papá Cristian recupera la memoria. La escena no obliga a escuchar el tema completo.

**Intentos alternativos**

| Intento | Respuesta |
|---|---|
| Rock (u otra música que no sea tango) en el parlante | **Papá Cristian** — ¿Qué es ese ruido a lata? ¿Es lo nuevo de Kelin Duma? En mi época la música tenía bandoneón. ¡Cortá eso, nene! **Cristian** — Bueno, bueno… Cristian corta el parlante y la tele sigue con Kelin. «Bandoneón» empuja hacia el tango. |
| `Usar` la tele antes de que Pincho lo pida | **Papá Cristian** — No me la apagues, que estoy mirando. |
| Tirarle el rayo a la tele, o `Usar` el reproductor con la tele | **Cristian** — El rayo rebota en la tele. El parlante del viejo, en cambio… |
| Examinar el parlante | **Cristian** — Enchufado y prendido. Lo único que le falta es música. |

Qué cuenta como tango: cualquier tema de la carpeta *Tangos* o con «tango» en el nombre del archivo.

### Paso 10 — Obtener el título y el transporte

**Acción** — `Hablar` con Papá Cristian sobre el tango del caballo.

> **Papá Cristian** — *Por una cabeza*. Gardel.
>
> **Wipi** — ¡Esa! Esa dijo Palito.

**Objetivo actualizado** — llegar a López Lecube y tocar *Por una cabeza* en el órgano para descubrir la entrada a la tapera.

### Paso 10b — López Lecube queda lejos 📗

📗 **Revisión 2026-11-27 (autor):** lo dice Wipi en la charla de la tapera, apenas el mapa grande señala López Lecube:

> **Cristian** — ¿Y no puedo ir caminando?
>
> **Wipi** — ¿Caminando? Son kilómetros y kilómetros de campo pelado, hermano. Llegarías con la barba hasta las rodillas.
>
> **Wipi** — Tu papá tiene la camioneta ahí afuera, juntando polvo. Pedísela.

Sigue valiendo además `Examinar` el **Mapa** del inventario y hacer clic en **López Lecube**: *«No puedo ir caminando, es demasiado lejos. Necesito algo que me lleve.»* En el mapa grande, López Lecube y La Tapera se ven en gris hasta que la camioneta tiene gasoil; una púa naranja marca Felipe Solá.

**Desde acá** (`NecesitaTransporte`) aparecen dos pedidos:

| Dónde | Opción | Respuesta |
|---|---|---|
| Papá, en el living | «Pa, ¿me prestás el camioncito?» | Ver abajo. |
| Jim, en el taller | «Jim, ¿me prestás la moto?» | **Jim** — Está rota. **Cristian** — ¿No era nueva? **Jim** — Usada. Vino rota. Por eso estaba en oferta. **Frames** — Todo lo que compra viene roto, Cristian. Es su modelo de negocios. |

**Acción** — `Hablar` con Papá Cristian y elegir «Pa, ¿me prestás el camioncito?».

> **Cristian** — Pa, tengo que ir a López Lecube. ¿Me prestás el camioncito?

Si Papá todavía no recuperó la memoria:

> **Papá Cristian** — Shh. Después, nene, que está hablando Kelin.

Si ya la recuperó:

> **Papá Cristian** — Llevátelo. Tiene la llave puesta, como siempre. 📗
>
> **Papá Cristian** — Pero no tiene una gota de gasoil, eh. Y plata no tengo.
>
> **Papá Cristian** — Y es gasolero. Nafta no le pongas, que me lo fundís.

Si Cristian todavía no agarró el bidón: **Papá Cristian** — Afuera, contra el paredón, hay un bidón viejo. Para algo tiene que servir.
Si ya lo tiene: **Cristian** — Bidón ya tengo. **Papá Cristian** — Mirá vos. Lo que no tenés es gasoil.

> **Cristian** — Gasoil, en Felipe Solá, sin un peso. Arrancamos bien.

📗 **No hay ítem de llaves** (`item_llaves_camioncito` descartado): la llave está puesta en el camioncito. Se activa `PapaPrestoCamioncito`. Si se le vuelve a pedir: «Ya te lo presté, nene. Lo que le falta es gasoil, no permiso.»

**Objetivo inmediato** — conseguir gasoil para el Ford 4000. Gasoil, no nafta, porque el camioncito es gasolero y Papá lo dice; eso deja preparado el «Nafta tengo» del chofer en la estación.

Desde ahí, elegir López Lecube en el mapa dice: «El camioncito del viejo me lleva… cuando tenga gasoil.»

### Paso 11 — El control, adquisición opcional anticipada

El control está a la vista sobre la mesita, al lado del sillón, desde el principio.

**Acción** — `Examinar` el control.

> **Cristian** — El control de la tele. Tiene la tecla roja hundida hasta el fondo, como si hubieran querido matar a Kelin Duma con el pulgar.

Planta que la tecla de apagar no anda.

**Antes del tango** — `Agarrar` el control:

> **Papá Cristian** — Dejalo ahí, che. Es lo único que me queda para bajarle el volumen cuando este muchacho grita mucho.

**Después del tango** — `Agarrar` el control y, en el inventario, `Usar` el control para abrir la tapa. `Examinar` en el inventario muestra el reverso con las dos pilas.

> **Papá Cristian** — Llevátelo. No la prendo más.
>
> **Cristian**, al abrirlo — Dos pilas AA.

El jugador obtiene las pilas.

Si el jugador lo deja, más adelante descubrirá para qué necesita las pilas y tendrá una razón para regresar. El recorrido acepta ambas conductas.

## 5. Frente — conseguir el bidón

### Paso 12 — Agarrar el bidón de la vereda 📗

📗 (autor, 26 de noviembre de 2026) El bidón está tirado en la vereda, contra el paredón, al lado del camioncito. No está en la caja térmica. Se puede agarrar en cualquier momento, también antes de entrar a la casa.

**Acciones** — salir de la casa, `Mirar`/`Examinar` el bidón y `Agarrar` el bidón.

> **Cristian**, al mirarlo — Un bidón de combustible, tirado contra el paredón. 📗
>
> **Cristian**, al examinarlo — Lo muevo con el pie: suena hueco. Vacío. Para el camioncito del viejo me viene bárbaro… si consigo con qué llenarlo.
>
> **Cristian**, al agarrarlo — Un bidón de combustible, vacío. 📗

📗 (autor, 26 de noviembre de 2026) Fuera el «olor a pescado»: es directamente un bidón de combustible, vacío.

Las líneas son las que están en Unity.

### Paso 13 — El camioncito 📗

| Acción | Antes de que Papá lo preste | Después |
|---|---|---|
| `Mirar` | «El camioncito de reparto de mi viejo.» 📗 | Igual. |
| `Examinar` | «El camioncito de reparto de mi viejo. Un Ford 4000 blanco, con caja térmica. Mitad camión, mitad heladera.» | Igual. |
| `Usar` | «Si lo necesito, se lo voy a pedir a mi viejo.» 📗 | «Tiene la llave puesta, como dijo el viejo. Pero sin gasoil no arranca ni a empujones.» |
| `Usar` bidón vacío | «¿Y qué le cargo? ¿Aire? Primero hay que llenar el bidón.» | Igual. |

## 6. Estación — descubrir el combustible y la oportunidad

### Paso 14 — Leer el cartel del surtidor

**Acción** — `Mirar` el cartel **SIN GASOIL**.

> **Cristian** — Arrancamos bien.

Se ve la ambulancia, la misma que trajo a Cristian. El chofer atiende afuera y puede ver a cualquiera que se acerque al tanque.

### Paso 15 — Preguntar por el combustible

**Acción** — `Hablar` con el chofer y elegir «Necesito gasoil».

> **Chofer** — No hay. Lo último se lo cargué a la ambulancia cuando llegué. Nafta tengo.
>
> **Cristian** — ¿Y cuándo traen?
>
> **Chofer** — Los de La Reserva me trajeron la nafta y se olvidaron de los dos mil litros de gasoil. Espero que llamen de reparto para decir cuándo vienen.

**Lo que aprende el jugador** — el gasoil disponible está en la ambulancia y el chofer tiene interés en una llamada de la distribuidora.

**Una línea que planta la conducta durante la llamada**

> **Chofer** — Ayer me dejaron colgado veinte minutos. Si vuelven a llamar, esta vez me van a escuchar.

Esto justifica que reclame atención activa cuando Cristian trate de dejarlo esperando.

**Pedir del tanque de la ambulancia** — la opción «¿Y no me vendés un poco del de la ambulancia?».

> **Cristian** — ¿Y no me vendés un poco del de la ambulancia?
>
> **Chofer** — Ese es para el traslado. Si aparece el que traslado. ¿Y con qué me lo pagás?
>
> **Cristian** — …Con simpatía.
>
> **Chofer** — La simpatía no la acepta el surtidor.

Cierra la vía directa: el chofer no lo vende y Cristian no tiene plata. Queda claro que hay que sacarlo del tanque sin que él mire.

**Charla opcional sobre la ambulancia**

> **Chofer** — Encima se me perdió el que llevaba atrás.
>
> **Cristian** — ¿Un pasajero?
>
> **Chofer** — Ojalá.

Cristian mantiene oculta su muerte. El comentario paga el tramo de la morgue y no es una pista de la distracción telefónica.

### Paso 16 — Leer los datos visibles

**Acción** — `Mirar` la pizarra de trabajo propuesta, accesible desde fuera del local.

Texto de la pizarra:

```text
LA RESERVA
Nafta — entregada ✓
Gasoil — 2.000 litros — FALTA
Llamar otra vez
Llamar otra vez
```

La pizarra permite obtener proveedor y faltante por observación. La charla del paso anterior aporta la misma información. Cualquiera de las dos vías sirve.

**Acción** — `Mirar` el cartel comercial con el teléfono de la estación.

El número queda disponible como destino en los teléfonos del juego. El arte usará un número ficticio que se defina para producción. La interfaz de la llamada muestra «Estación de Felipe Solá», sin pedir al jugador que memorice cifras.

### Paso 17 — Mirar el tanque de la ambulancia

**Acción** — `Mirar` o `Examinar` el tanque, o `Usar` el bidón vacío con él.

📗 *(Revisión 2026-11-27, autor.)*

> **Cristian** — Para sacarle gasoil necesito una manguera. Y aunque la tuviera, no lo chupo ni muerto.
>
> **Cristian** — Bueno… ni muerto otra vez.
>
> **Cristian** — Además, con el chofer mirando, imposible. Si encontrara la manera de que se vaya un rato…

Con el bidón vacío: *«Está buena la idea, pero necesito una manera de pasar el gasoil de un lado al otro.»* Descarta sifonear con la boca y deja planteados los dos problemas: algo que pase el líquido solo, y sacar al chofer de ahí.

📗 **El teléfono del kiosco:** cada 20 segundos suena (¡RIIIINNG!), el chofer entra a atender y vuelve: *«Pensé que era PampaPetrol con el gasoil. Y no: otra vez los insoportables de las estafas telefónicas.»* La primera vez Cristian piensa: *«(Suena el teléfono y larga todo. Si lo llamaran a él, me dejaría un rato solo con la ambulancia.)»* Es la pista de la llamada desde lo de Jim.

### Paso 18 — Wipi manda a lo de Jim 📗

📗 *(Revisión 2026-11-27, autor.)* Apenas Cristian falla con el tanque (paso 17), Wipi habla sola, una vez:

> **Wipi** — Ey, hermano. Para pasar algo de un tanque a otro no hace falta chupar nada.
>
> **Wipi** — Jim vive comprando porquerías por internet. ¿Por qué no lo visitás y ves qué podés conseguir?
>
> **Cristian** — Lo de Jim. Anotado.

Lo de Jim queda habilitado en el mapa si no lo estaba. Respaldo: clic en Wipi → «¿Qué hago ahora?» → *«Jim vive comprando porquerías por internet. Andá a verlo: algo para pasar el gasoil tiene que tener.»* Ver el tanque ya alcanza para poder llevarse la bomba.

Wipi da una dirección útil. Las conexiones del control con las pilas y del teléfono con la distracción quedan para que las haga el jugador.

**Intentar tocar el tanque ante el chofer**

> **Chofer** — ¡Eh! La ambulancia no se toca.

Cristian se aparta y conserva los objetos. La respuesta presenta el segundo problema, el equipo por sí solo no alcanza mientras el chofer esté mirando.

## 7. Lo de Jim — el control de la mesa 📗

> **Solución aprobada por el autor el 19 de noviembre de 2026, alternativa 6.** Registro `pz_el_control_de_la_mesa`. Los diálogos siguientes reproducen el diseño aprobado. La colocación concreta y las animaciones se ajustarán al producir la escena.

### Visita temprana — antes de ver el tanque de la ambulancia 📗

> **Aprobado por el autor el 24 de noviembre de 2026 (revisión 6).** Diálogos 🟡: son borradores.

Como Lo de Jim se abre en el paso 6, el jugador puede llegar antes de saber que necesita una bomba. Esta visita presenta a Jim y a Frames y **siembra el arco de rescate sin resolverlo**: Cristian intenta hablarles de La Babosa, ellos no se acuerdan y le hablan de Kelin Duma. Con charla sola no los recupera, igual que con su papá: hace falta música real.

Todo se resuelve con una variable global, `SabeDelCombustibleAmbulancia`, que se activa en el paso 17 al mirar el tanque.

| Objeto | Antes del paso 17 | Desde el paso 17 |
|---|---|---|
| La bomba bajo el carrete | `Mirar`/`Hablar`: Jim se jacta de la oferta online y cuenta que calza justo («La compré para una pecera» / «Tengo mesa»). `Agarrar`: 🟡 «¿Para qué corno quiero una bomba de líquidos ahora? Además, si la saco les tiro el mate al piso». | Se abre «Necesito la bomba» y el intercambio de los pasos 21 a 24. No hace falta que Wipi diga nada. |
| El control con el carrete | 🟡 «No le voy a cambiar el control de mi viejo por una bombita china que ni necesito». | Funciona el paso 24. |
| El teléfono público | `Mirar`: 🟡 «Un teléfono público que todavía anda en pleno Felipe Solá. Lástima que no tengo a quién joder todavía». No hay número ni motivo para llamar. | Con el número de la estación (paso 16) se habilita la llamada. |
| Volver por segunda vez | Un saludo corto en vez de la presentación. | Igual. |

Ver la bomba y el teléfono antes de necesitarlos **es la pista plantada**: al mirar el tanque, el jugador que estuvo en lo de Jim conecta solo. Wipi en el paso 18 cubre al que no lo hizo.

### Paso 19 — Entrar al pasillo y ver el apoyo improvisado

Desde la vereda (`esc_casa_jim_exterior`), Cristian cruza la reja abierta hacia `esc_pasillo_casa_jim`. Jim, con gorra, y Frames están sentados tomando mate en una mesa hecha con un carrete grande de madera. El termo y el mate están sobre la mesa. El parlante pasa Kelin.

El teléfono público azul y turquesa que compró Jim queda en la vereda, al lado del árbol y de frente a la cámara. Su cable se mete por debajo de la persiana metálica de la casa. Debajo del auricular hay un estante rectangular y horizontal, del mismo azul que el teléfono, para apoyar la maceta de Wipi. Al principio está vacío.

> **Jim** — Mirá quién apareció.
>
> **Frames** — Buenas tardes, desaparecido.

📗 **Puesta con el carrete** (autor, 2026-11-25): la bomba de carcasa plana queda a la vista bajo un borde desnivelado de la base circular, del lado que mira a cámara, y asoman sus dos mangueras. El control vacío reemplaza la calza en ese mismo punto.

🟡 **Por qué baila un carrete tan pesado** (pista observable): la base circular apoya sobre el ripio y le falta un pedazo de tabla en ese borde, así que el carrete se hamaca hacia ese lado. Sin calza, el termo arriba queda torcido. Bomba y control van como sprites encima del fondo, porque cambian de estado.

### Paso 20 — Examinar el teléfono público

**Acción** — `Mirar` el teléfono en el frente y `Hablar` con Jim en el pasillo sobre él.

> **Cristian** — ¿Eso es un teléfono público?
>
> **Jim** — Lo compré por internet. Funciona. Le anulé el monedero.
>
> **Cristian** — ¿Y por qué lo pusiste afuera?
>
> **Jim** — Porque es público.

Se establece que está conectado y se puede llamar sin monedas. Su ubicación queda separada de la mesa del mate.

### Paso 21 — Reconocer la bomba y pedirla

**Acción** — `Mirar` la bomba que asoma bajo el borde del carrete y `Hablar` con Jim.

> **Cristian** — ¿Eso no es una bomba?
>
> **Jim** — La compré para una pecera.
>
> **Cristian** — ¿Tenés pecera?
>
> **Jim** — Tengo mesa.

**Acción** — pedirle la bomba para llenar el bidón.

> **Jim** — Llevátela, pero dejame algo que calce. Si la saco, se nos va el mate.

**Objetivo local** — sustituir la calza del carrete para poder retirar la bomba. Jim explica la función que necesita conservar y se ofrece a prestar el aparato cuando se resuelva.

### Paso 22 — Examinar el apoyo y la alimentación

**Acción** — `Examinar` la bomba bajo la mesa.

El acercamiento muestra la carcasa rígida y plana sosteniendo el borde del carrete, las dos mangueras y la indicación de **dos pilas AA**. Se puede examinar sin sacarla.

> **Cristian** — Le calza justo al carrete. Y para andar necesita dos AA.

**Intento opcional** — `Agarrar` la bomba antes de tener reemplazo. El carrete se hamaca y el termo se tuerce; Jim sostiene el borde y Cristian vuelve a colocarla.

> **Jim** — Primero dejame algo abajo.

El jugador conserva todos sus objetos. El intento muestra por qué hace falta reemplazar el apoyo. Se puede resolver sin probar este fallo.

**Deducción disponible** — el control de Papá Cristian tiene una carcasa firme de grosor parecido. Sus pilas pueden alimentar la bomba y el cuerpo vacío puede seguir sosteniendo el borde del carrete.

### Paso 23 — Preparar el control de Papá Cristian

**Acción** — `Usar` el control en inventario para abrir la tapa y extraer las pilas. La interacción lo vuelve a cerrar y conserva el cuerpo como **Control sin pilas**.

> **Cristian** — Las pilas para la bomba. Y esto todavía sirve de calza.

Si el control quedó en la casa, el jugador vuelve a buscarlo ahora. Desde que Papá Cristian apagó la tele está sobre la mesita y permite llevárselo. Esta visita tiene una motivación concreta, conseguir el reemplazo y la energía que acaba de descubrir.

Si ya extrajo las pilas al principio, puede usar el cuerpo vacío directamente. Si intenta colocar el control completo bajo el carrete, la secuencia del intercambio muestra la extracción antes de dejarlo. Se conserva el mismo resultado y nunca quedan las pilas bloqueadas debajo de la mesa.

### Paso 24 — Cambiar el apoyo y obtener la bomba

**Acción** — `Usar` el control sin pilas con el borde del carrete. Se admite también usarlo con la bomba instalada, entendiendo la intención del reemplazo.

> **Cristian** — Probá con esto. Es del mismo alto.

Jim levanta el borde del carrete. Cristian retira la bomba y coloca el control vacío debajo. La mesa queda firme. El control queda visible en el escenario y la bomba con las dos mangueras pasa al inventario.

La sustitución se ejecuta completa después del clic. No exige sostener el carrete manualmente ni acertar un momento preciso. Se acepta aunque el jugador haya deducido el intercambio sin agotar la charla.

**Remate aprobado dentro de la alternativa**

Frames pulsa un botón del control que quedó bajo el carrete.

> **Jim** — ¿Qué hacés?
>
> **Frames** — Quiero bajar la mesa un poquito.

**Resultado** — préstamo resuelto. La mesa conserva su función, Cristian obtiene la bomba y mantiene las pilas. El control vacío queda en lo de Jim como calza. La reunión musical y el rescate de Jim siguen en su arco posterior.

### Respuestas y orden del intercambio

| Intento | Resultado |
|---|---|
| Agarrar la bomba sin reemplazo | Breve inclinación y vuelta a colocarla. Jim recuerda que necesita una calza. |
| Usar control con pilas todavía dentro | Cristian extrae las pilas durante la secuencia y deja la carcasa cerrada. Las pilas se agregan una sola vez. |
| Usar control después de haber sacado las pilas | Intercambio directo. Se conserva la unidad de pilas que ya tenía. |
| Colocar el control sin examinar la bomba primero | Se acepta. Durante la secuencia se muestra el compartimento de dos AA y se guardan las pilas si hacía falta extraerlas. |
| Pedir nuevamente la bomba después del intercambio | Jim señala que Cristian ya la tiene. |
| Intentar recoger el control que quedó como calza | Jim advierte que la mesa volvería a inclinarse. El control permanece en su sitio. |
| Usar otro objeto firme y con grosor adecuado, si se incorpora al inventario | Se evalúa como reemplazo equivalente por sus propiedades. El diseño de producción debe contemplar los objetos realmente disponibles. |

## 8. Alimentar la bomba y preparar el bidón

### Paso 25 — Examinar la bomba recibida

**Acción** — `Examinar` la bomba en inventario.

> **Cristian** — Es la bomba de succión de la pecera de Jim. Por esta manguera chupa y por esta otra sale. Pero le faltan las baterías: dos AA.

El compartimento sigue visible. Las dos mangueras pertenecen a la bomba y llegan con ella: la larga chupa del tanque y la corta larga al bidón. El cuerpo del control está bajo la mesa de Jim y sus pilas están en el inventario de Cristian.

### Paso 26 — Colocar las pilas

**Acción** — `Usar` las pilas con la bomba.

La bomba hace *bzzzz*. El estado cambia a bomba preparada y las pilas quedan instaladas. No se generan pilas ni bombas adicionales al repetir la interacción.

### Paso 27 — Montar el equipo con el bidón

**Acción** — `Usar` la bomba preparada con el bidón vacío.

La manguera corta entra en el pico del bidón y la larga queda libre para meterla en el tanque. El inventario muestra el equipo listo.

> **Cristian** — Ahora me falta que el dueño mire para otro lado.

La frase se usa si el chofer ya advirtió a Cristian al acercarse al tanque. Si aún no ocurrió, puede decir «Con esto puedo pasarlo al bidón».

También se acepta usar la bomba preparada directamente con el tanque teniendo el bidón en inventario. La interacción coloca el recipiente automáticamente. El puzzle siguiente es mantener al chofer ocupado al teléfono mientras se consigue el gasoil.

## 9. La primera llamada — aprender el problema del relevo

### Paso 28 — Llamar a la estación desde lo de Jim

**Acción** — `Usar` el teléfono público y elegir «Estación de Felipe Solá».

Con los datos aprendidos se ofrece «Hacerse pasar por La Reserva, por el gasoil pendiente».

Cristian cambia la voz apretándose la nariz. El chofer lo acaba de escuchar en la estación, así que el disfraz de voz tiene un motivo que el jugador ve.

> **Cristian**, con voz nasal — Hablo de La Reserva, por los dos mil litros de gasoil que quedaron pendientes.
>
> **Chofer** — ¡Por fin! Anote, porque tengo tres reclamos.

Un corte breve de cámara muestra al chofer entrar al local y levantar el teléfono. La [ilustración de la llamada en pantalla dividida](../../output/escenarios/esc_felipe_sola_estacion_servicio/llamada-cristian-chofer-pantalla-dividida.png) muestra en primer plano a Cristian a la izquierda, con el teléfono público de lo de Jim, y al chofer a la derecha, con las estanterías de la estación desenfocadas. Se vuelve a la vereda de Jim. La información visual confirma que el plan sirve para alejarlo de la ambulancia.

El teléfono de la estación está al fondo del local. Su ubicación tiene que dejar el tanque fuera de la vista del chofer. La puesta debe mostrar esto de forma consistente.

### Paso 29 — Intentar dejarlo esperando

**Acción** — elegir «Aguarde un momento, voy a consultar el reparto».

> **Chofer** — ¡Otra vez no! Ayer me dejaron veinte minutos hasta que se cortó. Atiéndame usted.

El jugador sigue teniendo tres opciones claras, continuar atendiendo, intentar irse o terminar la llamada.

### Paso 30 — Intentar irse, opcional

**Acción** — elegir «Apoyar el auricular e ir a la estación».

Se representa una secuencia breve. Cristian apoya el auricular y da unos pasos.

> **Chofer**, desde el auricular — ¿Hola? ¿Hay alguien? …Estos tipos.

Se oye que cuelga. Cristian sigue en lo de Jim. El intento terminó sin perder objetos.

> **Cristian** — Conseguí que entre. Pero mientras hablo, estoy atado acá.

**Lo que acaba de aprender el jugador** — el chofer necesita que alguien siga contestando. Cristian debe ir a la estación. Wipi puede permanecer junto al teléfono.

La secuencia responde a elegir irse. El tiempo que el jugador tarda en leer o pensar no hace fallar la llamada.

## 10. Wipi al teléfono — la solución que permite ir solo

### Paso 31 — Proponer el relevo

**Acción** — `Usar` Wipi con el teléfono. También se puede `Hablar` con Wipi y elegir «Necesito que sigas con la llamada». Las dos opciones están disponibles siempre, también antes de la primera llamada (ver la solución anticipada del Paso 32).

Antes de colocarlo se representa la propuesta.

> **Cristian** — ¿Lo mantenés hablando mientras voy a buscar el gasoil?
>
> **Wipi** — ¿Tengo que resolverle algo?
>
> **Cristian** — Con que lo escuches alcanza.
>
> **Wipi** — Ah, atención al cliente. Puedo.

**Diálogo de vínculo, opcional**

> **Wipi** — Pero esta vez volvés a buscarme.
>
> **Cristian** — Esta vez vuelvo.

Wipi acepta quedarse. Su separación temporal es parte de un plan compartido y el regreso por él cierra el pequeño arco.

Cristian coloca la maceta en la repisa del teléfono. El auricular queda junto a la cara de Wipi. El objeto sale del inventario y el personaje aparece en la escena. Wipi sostendrá la llamada para mantener ocupados al chofer de la ambulancia y al vendedor de combustible mientras Cristian va por el gasoil.

### Paso 32 — Repetir la llamada y pasarla a Despacho

**Acción** — `Usar` el teléfono y repetir la presentación con los datos de La Reserva, con la voz cambiada.

> **Cristian**, con voz nasal — Por el gasoil pendiente. Lo paso con Despacho.
>
> **Chofer** — Pero no me deje colgado.
>
> **Wipi** — Despacho, buenas. Cuénteme desde el principio.
>
> **Chofer** — ¡Mire, hace tres días que…!

La transferencia explica por qué cambia la voz. En la [pantalla dividida de la transferencia](../../output/escenarios/esc_felipe_sola_estacion_servicio/llamada-wipi-chofer-telefono-con-vidrios.png), Wipi reemplaza a Cristian en la mitad izquierda, con la maceta sobre la repisa azul y el tubo en la mano. Wipi sostiene la charla mientras Cristian recupera el movimiento libre.

**Solución anticipada** — si el jugador propuso a Wipi antes de llamar, se ejecuta directamente esta presentación. Si lo hace durante el primer intento, Cristian puede anunciar la transferencia sin cortar. El fallo del paso 30 es opcional.

### Paso 33 — Salir solo hacia la estación

**Acción** — caminar a la salida y elegir la estación en el mapa.

Wipi queda en la repisa. La llamada continúa. Se oye un último intercambio al salir.

> **Wipi** — ¿El gasoil es para la estación?
>
> **Chofer** — Sí.
>
> **Wipi** — ¿La de servicio?
>
> **Chofer** — ¿A cuál cree que estoy llamando?

La gracia aparece después de que el jugador eligió el plan. El uso del personaje ya tiene un propósito comprensible antes de escuchar el chiste.

## 11. Estación — llenar el bidón

### Paso 34 — Verificar que la distracción funcionó

Cristian vuelve solo. El chofer está dentro del local, al teléfono. El sitio desde donde vigilaba la ambulancia queda vacío. Su pose o silueta interior lo muestra de espaldas, con el auricular.

Se oye una frase breve desde adentro.

> **Chofer** — ¡Eso ya se lo expliqué al otro!

El jugador puede explorar y pensar. La llamada se mantiene hasta que la termine al recuperar a Wipi.

### Paso 35 — Llenar el bidón

**Acción** — `Usar` el bidón con bomba preparada con el tanque de la ambulancia.

Cristian mete la manguera larga en el tanque; la corta sigue en el pico del bidón. Una secuencia corta muestra la extracción y el cambio de estado del bidón. El sonido del teléfono sigue dentro del local. El plano no necesita explicar procedimientos técnicos reales.

**Resultado** — bidón lleno con suficiente gasoil para el trayecto del juego. La ambulancia conserva combustible. Se retira la bomba con sus mangueras, que vuelve al inventario como objeto separado para no dejarla dentro del vehículo.

> **Cristian**, al mirar el bidón — Ahora sí.

**Chiste alternativo, opcional**

> **Cristian** — Ida y vuelta en ambulancia. La segunda parte la hago en bidón.

El chiste se puede sustituir por silencio para que el éxito tenga una pausa breve.

### Paso 36 — Salir de la estación

**Acción** — caminar a la salida y volver a lo de Jim.

Si el jugador intenta extraer más, Cristian indica que ya tiene lo que necesita. El inventario conserva un solo bidón lleno.

Si intenta ir directamente al camioncito, puede cargarlo, pero antes de partir recuerda que Wipi sigue esperando en lo de Jim. Puede ir a buscarlo libremente.

## 12. Recuperar a Wipi — terminar la llamada

### Paso 37 — Volver al teléfono de Jim

Wipi sigue en el estante del teléfono, escuchando al chofer. Jim y Frames continúan en el pasillo.

> **Wipi**, al teléfono — Entiendo. ¿Y eso fue antes o después de quedarse sin gasoil?

Cuando ve a Cristian, le pregunta por lo bajo si ya está. El jugador puede elegir «Ya está, podemos cortar» o «Seguí un poco más».

Si se vuelve antes de llenar el bidón, se puede mantener la llamada o cancelarla y volver a empezar después.

### Paso 38 — Cerrar y recoger a Wipi

**Acción** — `Hablar` con Wipi y elegir «Ya está, podemos cortar». `Agarrar` Wipi produce el mismo cierre si el bidón está lleno o el jugador confirma cancelar el intento.

> **Wipi**, al chofer — El horario se lo confirma Reparto. Gracias por explicármelo.
>
> **Chofer** — ¡Pero si usted era de…!

Wipi cuelga y Cristian levanta la maceta. La llamada termina y el chofer vuelve a su puesto. El pedido auténtico sigue pendiente.

**Remate de vínculo, opcional**

> **Wipi** — Volviste.
>
> **Cristian** — Te dije.
>
> **Wipi** — Bueno. Ahora sacame de Despacho.

El remate reconoce que Cristian cumplió su promesa y que Wipi participó en la solución.

## 13. Cierre en la casa — el camioncito queda listo

### Paso 39 — Cargar el Ford 4000

**Acción** — volver al frente de la casa y `Usar` el bidón lleno con el camioncito.

Cristian carga el combustible. El bidón queda vacío. La bomba con sus mangueras permanece en el inventario. Wipi ya está con Cristian.

### Paso 40 — Arrancar

**Acción** — `Usar` el camioncito (la llave está puesta).

El motor arranca. Se abre la transición de viaje por el mapa a López Lecube.

> **Wipi**, opcional — ¿Te acordás de lo que había que tocar?
>
> **Cristian** — *Por una cabeza*.
>
> **Wipi** — Esa. Yo me la acuerdo hasta la iglesia. Después vemos.

El jugador sale del tramo con su objetivo narrativo claro, encontrar la entrada a la tapera mediante el órgano de la iglesia.

## 14. Recorrido resumido por acciones

| Tramo | Acciones principales | Recompensa o conocimiento |
|---|---|---|
| Frente | Usar llaves con puerta | Entrar a casa |
| Casa | Hablar con Wipi (pasar su prueba de Kelin) y agarrarlo | Wipi sabe que Cristian no está tomado; tapera, iglesia, tango del caballo, compañero y Lo de Jim en el mapa |
| Casa | Hablar con Papá Cristian, usar el cajón, cargar el pendrive, tirarle un tango al parlante (Cristian apaga la tele cuando Papá se lo pide) | Papá Cristian recuerda |
| Casa | Preguntar por el tango; enterarse por Wipi de que a López Lecube no se llega caminando y pedirle la camioneta a Papá | *Por una cabeza*, permiso para el camioncito (llave puesta) y objetivo del gasoil |
| Casa/frente | Agarrar control si se desea, abrirlo, agarrar el bidón de la vereda | Pilas anticipadas y recipiente vacío |
| Estación | Mirar cartel, hablar con chofer, leer pizarra y teléfono | Gasoil en ambulancia, La Reserva, faltante y número de estación |
| Estación | Mirar tanque (y, si hace falta, preguntar a Wipi por una bomba) | Se puede pedir la bomba en lo de Jim |
| Jim | Mirar teléfono y preguntar por él | Llamadas gratuitas desde una ubicación fija |
| Jim | Pedir bomba, examinar la calza, sacar pilas del control y usar su carcasa como calza del carrete | Bomba con sus mangueras y pilas conservadas |
| Inventario | Instalar las pilas y montar la bomba con el bidón | Equipo de extracción |
| Jim | Llamar al falso proveedor e intentar irse | Descubrir que alguien tiene que continuar hablando |
| Jim | Usar Wipi con teléfono y transferir a Despacho | Chofer ocupado dentro del local |
| Estación | Usar equipo con tanque | Bidón lleno |
| Jim | Terminar llamada y agarrar Wipi | Compañero recuperado |
| Frente | Cargar Ford y usar llaves | Viaje a López Lecube |

## 15. Intentos alternativos y respuestas

| Intento del jugador | Respuesta y continuidad |
|---|---|
| Agarrar el control antes del tango | Papá Cristian lo impide: lo usa para el volumen. Queda disponible cuando recupera la memoria. |
| Poner rock en el parlante | Papá Cristian pide cortarlo («En mi época la música tenía bandoneón»). Cristian lo corta y la tele sigue prendida. |
| Apagar la tele antes del tango | «No me la apagues, que estoy mirando.» |
| Encontrar antes el pendrive o el bidón | Se pueden recoger y usar cuando corresponda. Se omiten pistas ya resueltas (Papá no menciona el bidón si ya lo tiene). |
| Elegir otro tango del pendrive | Papá Cristian recuerda igual. Él identifica el título específico al preguntarle por el caballo. |
| Pedirle combustible al chofer para el Ford | Cristian no tiene plata. Chofer — «Nafta tengo, pero se paga. Y ese Ford es gasolero». No pasa nada más. |
| Usar bidón sin equipo | Cristian expresa que necesita una forma de pasar el líquido. |
| Usar bomba sin pilas | Se indica el compartimento para dos AA. Los objetos siguen disponibles. |
| Usar equipo preparado ante el chofer | El chofer lo frena. No pierde equipo ni combustible. |
| Llamar antes de aprender el proveedor y el faltante | Se puede hablar normalmente con la estación y colgar. No aparece una mentira con datos que Cristian desconoce. |
| Dejar auricular apoyado o junto a música | El chofer exige una respuesta y corta durante la secuencia de intento de salida. La música puede ambientar la charla activa. |
| Resolver el relevo antes del primer fallo | Funciona. Wipi se puede preparar de antemano o recibir la primera llamada. |
| Intentar agarrar Wipi durante la llamada | Se pregunta si se quiere terminar. Al aceptar, se cuelga y el chofer vuelve al puesto. |
| Volver a Jim sin gasoil | Wipi puede seguir o terminar la llamada. Se puede repetir la operación sin consumos. |
| Colgar tras haber llenado el bidón | El combustible obtenido se conserva. El chofer vuelve al puesto y no se reinicia el éxito. |
| Irse a López Lecube sin Wipi | Cristian recuerda que tiene que recogerlo. Se permite volver a Jim. |
| Ir al teléfono con el bidón ya lleno | La llamada de distracción no se vuelve a iniciar. |

### Jim y Frames como interlocutores alternativos

> 🟡 **INCONCLUSO — en charla con el autor (2026-11-18).** Falta definir qué contestan Jim y Frames si se les pide que atiendan el teléfono.

El recorrido principal utiliza a Wipi, compañero que se lleva y se coloca desde el inventario. No requiere establecer que Jim o Frames sean incapaces de hablar por teléfono. Si se ofrecen opciones explícitas para pedirles ese mismo favor, hay que definir una respuesta coherente o aceptar una solución alternativa. Esa rama sigue abierta y no condiciona la ejecución principal de este documento.

## 16. Pistas opcionales graduadas

Las pistas salen al pedir ayuda o inspeccionar. Se omiten si el jugador ya resolvió el paso.

| Atasco | Primera pista | Pista más explícita al volver a preguntar |
|---|---|---|
| Memoria de Papá Cristian | «Antes ponía tangos todas las tardes». | «El pendrive estaba en ese cajón». |
| Conseguir bomba | «Jim vive comprando aparatos». | «Preguntale por algo para pasar líquidos». |
| Bomba como calza | Jim necesita que la mesa siga firme. | Examinar el control describe su cuerpo rígido y un extremo de grosor adecuado. |
| Alimentar bomba | Mirar indica dos AA. | Mirar el control de la casa describe el mismo tipo de pilas. |
| Sacar al chofer de su puesto | El chofer explica que espera llamada de reparto. | Mirar el teléfono recuerda que el número de la estación ya está aprendido. |
| Dejar la llamada | El chofer necesita respuestas. | Cristian dice «Mientras hablo estoy atado acá». |
| Recuperar Wipi | Su maceta aparece en la repisa al volver a Jim. | Al intentar arrancar, Cristian recuerda que sigue allí. |

## 17. Banco de chistes para elegir

Estos remates son opciones de escritura. Conviene seleccionar pocos y dejar respirar la escena.

| Momento | Remate posible |
|---|---|
| Timbre que Papá Cristian no escucha | «Lo debe tener de adorno». |
| Estación con dos trabajos | Chofer — «Acá el negocio es que alguien se quede. Sin nafta o para siempre». Usar solo si se quiere un tono más negro. |
| Teléfono público de Jim | «¿Por qué afuera?» «Porque es público». |
| Bomba de pecera | «La compré para una pecera». «¿Tenés pecera?». «Tengo mesa». |
| Control como calza | Frames pulsa un botón. «Quiero bajar la mesa un poquito». |
| Kelin de fondo en la llamada | Chofer — «Hasta para reclamar tengo que escuchar a esta». Puede sonar otro parlante de fondo durante la charla, sin deshacer la música que el jugador dejó en lo de Jim. |
| Wipi como Despacho | «Cuénteme desde el principio». |
| Reclamo interminable | Wipi — «Espere, me perdí en la parte donde usted llamó otra vez». |
| El chofer exige hablar con alguien superior | Wipi — «Puedo subir la maceta, pero lo sigo atendiendo yo». Es una alternativa más absurda que arriesga revelar la planta, a evaluar por tono. |
| Fin de llamada | Wipi — «Ahora sacame de Despacho». |

El remate de la maceta es prescindible si hace que el chofer deba sospechar demasiado para sostener la escena. El funcionamiento principal se apoya en el reclamo real que quiere resolver.

## 18. Objetos, decorado y estados para producir

### Inventario

| Objeto | Origen | Uso en el tramo |
|---|---|---|
| Llaves de casa | Ya las tiene Cristian | Entrar |
| Servilleta | BAR 27 | Motivación de buscar a Wipi |
| Reproductor | Ya lo tiene Cristian | Cargar tangos y recordar a Papá Cristian; música general del escenario de Jim |
| Pendrive de tangos | Cajón | Agregar canciones |
| Wipi | Casa | Compañero y relevo en la llamada |
| Bidón | Vereda, contra el paredón, al lado del camioncito | Vacío, equipo preparado, lleno y vacío después de cargar |
| Control | Mesita tras el tango | Extraer las pilas y dejar la carcasa cerrada como calza en lo de Jim |
| Dos pilas AA | Control | Alimentar bomba |
| Bomba con dos mangueras | Bajo el borde de la mesa de carrete de Jim | Retirarla al reemplazarla por el control. Trasvasar después de instalar las pilas |

Los datos telefónicos se conservan en el menú de llamadas. El control mantiene su identidad de objeto, con estados con pilas, sin pilas y colocado bajo la mesa; su carcasa no requiere otro objeto de inventario.

### Escenarios y elementos de escena

| Lugar | Elementos necesarios |
|---|---|
| Casa | Tele con Kelin y apagada, Papá Cristian, Wipi recogible, cajón con pendrive, control antes y después del tango |
| Frente | Ford 4000, bidón recogible en la vereda, estado de combustible |
| Estación | SIN GASOIL, número de teléfono, pizarra, chofer afuera y adentro, teléfono interior, tanque interactuable |
| Vereda de Jim | Teléfono público con estante para Wipi, cable bajo la persiana y reja abierta hacia el pasillo |
| Pasillo de Jim | Jim y Frames, dos sillas, mesa de carrete, termo, mate y parlante. Bomba como calza y control como reemplazo |
| Mapa | Casa, estación, Jim y transición final a López Lecube |

### Persistencia y continuidad

Los estados mínimos distinguen a Papá Cristian rememorante, tele apagada, tangos cargados, clave del órgano conocida, llaves disponibles, datos del proveedor aprendidos, número de estación aprendido, control vacío colocado bajo la mesa, pilas extraídas, bomba recibida y preparada, llamada inactiva o atendida por Wipi, ubicación de Wipi, bidón lleno y Ford cargado.

Mientras Cristian habla activamente con el chofer, la conversación ofrece la opción de transferencia. Si hay que usar inventario durante la llamada, se cierra la interfaz de conversación y se conserva el estado correspondiente antes de habilitar la interacción. Tras el relevo de Wipi, Cristian recupera navegación y verbos normales mientras la llamada existe como estado del mundo. Se implementa mediante las herramientas nativas de Adventure Creator descritas en `docs/ADVENTURE_CREATOR.md`.

Al cargar una partida o volver de otra escena se reconstruyen la ubicación de la maceta, el auricular, la pose del chofer, la música local, los objetos recogidos y el estado del bidón. Las secuencias saltables deben terminar con los mismos estados lógicos y visuales que las completas.

## 19. Qué comprobar jugando

- El jugador entiende por qué va a López Lecube antes de ocuparse del combustible.
- Mirar el tanque descarta chupar con manguera («Ya estuve muerto una vez hoy») y lleva a buscar algo que pase el líquido solo.
- La bomba bajo el borde del carrete se reconoce como calza y su compartimento muestra dos AA.
- El control tiene una carcasa con grosor adecuado para mantener firme el carrete.
- Se acepta el reemplazo directo sin haber agotado diálogos ni intentos fallidos.
- Se pueden sacar las pilas antes del intercambio o durante su secuencia, conservándolas una sola vez.
- El control permanece como apoyo y la bomba permanece en inventario al salir, volver, guardar y cargar.
- El teléfono público está separado de Jim y Frames y su repisa permite colocar a Wipi.
- Los datos de la distribuidora están disponibles por charla y observación.
- El teléfono de Jim se presenta como utilizable y conectado antes de pedir el relevo.
- La primera llamada muestra la necesidad de alguien que siga respondiendo.
- La solución anticipada con Wipi se acepta.
- El chofer queda fuera de la vista del tanque cuando está dentro del local.
- El jugador puede pensar y explorar durante la llamada sin sufrir un corte por tiempo.
- Volver sin llenar el bidón, terminar y repetir la llamada conserva todo coherentemente.
- Se puede guardar y cargar con Wipi en lo de Jim y Cristian en la estación.
- Llenar el bidón una vez conserva el resultado aunque la llamada termine después.
- El cierre recupera a Wipi antes del viaje y recuerda la pista de *Por una cabeza*.

## 20. Decisiones que quedan para el autor

1. Producir la puesta del puzzle aprobado «El control de la mesa», con bomba rígida bajo el borde del carrete y control de grosor adecuado. La solución está aprobada; falta su producción visual.
2. Preparar los sprites de la bomba sin pilas y lista, y el control con pilas, vacío y colocado como calza.
3. Elegir el nombre final del proveedor y confirmar si la pizarra muestra 2.000 litros como faltante.
4. Definir dónde se ve el número comercial ficticio de la estación.
5. Aprobar los diálogos del primer intento, la transferencia y el regreso por Wipi.
6. Ajustar el teléfono público y su repisa en el fondo de Jim, y el teléfono interior en la estación.
7. Elegir los chistes finales.
8. 🟡 **INCONCLUSO** — qué contestan Jim y Frames si se les pide que atiendan el teléfono.

## 21. Procedencia

- [Recorrido original del gasoil](gasoil_felipe_sola_v1.md).
- [Revisión anterior de Jim y el ensayo, superada en este tramo](gasoil_felipe_sola_v3_propuesta.md).
- [Variante anterior de la bomba por gravedad, retirada](../debates/2026-11-18_bomba_mate_por_gravedad.md).
- [Debate del Termo-Matic y The Doors](../debates/2026-11-18_jim_bomba_doors.md).
- [Desarrollo de la llamada y el relevo](../debates/2026-11-18_distraccion_chofer_musica_espera.md).
- [Recorrido de Felipe Solá hacia la tapera](felipe_sola_v1.md).

Este documento consolida la conversación hasta el 19 de noviembre de 2026 y la aprobación de la alternativa 6 para obtener la bomba. La distracción telefónica es el núcleo elegido para continuar el diseño. Las versiones anteriores del fantasma y del pedido en el cesto quedan como historial de lo que se cambió durante la charla.
