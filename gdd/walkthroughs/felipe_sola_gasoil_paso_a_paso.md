# Felipe Solá — paso a paso: de la casa al gasoil

> 🟡 **Walkthrough de jugador, 26 de noviembre de 2026.** Es la solución acción por acción (verbo y
> objeto) del diseño de [el walkthrough completo](felipe_sola_gasoil_walkthrough_completo.md).
> 📗 **Desde el 27 de noviembre de 2026, este paso a paso y `gdd/DIALOGOS.md` (generado desde Unity) son la
> referencia vigente**: el cuerpo del completo conserva partes viejas (camioncito, control como calza,
> La Reserva y pizarra, Wipi en el inventario). Si algo choca, mandan Unity y este archivo.
>
> **Revisión 26 de noviembre de 2026 (autor), implementada en Unity:** bidón en la vereda; Wipi cree que a Cristian lo tomó el Evento y se alegra al ver que no; cada lugar nuevo de una charla abre el mapa y lo resalta (López Lecube en el mapa grande del inventario, lo de Jim en el de Felipe Solá); el camioncito se pide después de que Wipi avisa que a López Lecube no se llega caminando (antes: después de intentar ir desde el mapa grande; cambiado el 2026-11-27); no hay ítem de llaves (está puesta); la moto de Jim está rota.
>
> **Revisión 26 de noviembre de 2026 (autor), segunda tanda:** el camioncito ahora es **la camioneta** de Papá; vocabulario neutro (sin argentinismos, con voseo); Wipi prueba a Cristian con ~~**«¿Quién es Charly García?» — «Dios.»**~~ *(reemplazado el 2026-11-30 por el chiste de la lamparita, paso 8)*; Wipi deja de estar en el inventario y queda **siempre visible abajo a la derecha**, animada, y se le habla con un clic (habla en un globo de humo rasta); ~~la calza de la mesa de Jim es **la billetera vacía**, no el control;~~ *(superado: la calza es el **trozo de madera** del pasillo de Jim; la billetera se rechaza y no tiene uso en la demo)*; el comedor responde *«Por el momento no hay nada que me interese ahí.»*; el cursor cambia sobre los destinos habilitados de los dos mapas. 📗 Todo lo que se recoge **titila** sobre el inventario al entrar (menos Wipi, que va a su lugar fijo).
>
> **Revisión 3 de diciembre de 2026 (autor, después del playtest de la demo), aplicada en Unity:** la calza es la madera del pasillo (paso 35); lo de Jim se habilita con la pista de Wipi al mirar el tanque, no al agarrar a Wipi (pasos 11 y 28); `Mirar` el tanque antes de que Papá preste la camioneta ya no habla de sacarle gasoil (paso 28); el chofer pierde el muerto «en la morgue», no en Darregueira (paso 24); Papá sin argentinismos (paso 15); con la tele apagada la salida de la charla con Papá es «Nada, pa. Seguí escuchando música real.» (paso 16). Registro completo: [playtest de la demo](playtest_demo_2026-12-03.md).
>
> **Verbos:** `Mirar` · `Examinar` · `Usar` · `Empujar` · `Hablar` · `Agarrar`. Combinar es `Usar` *objeto* con *objeto*.
>
> **Arranca con:** lo que sacó del cajón 37 de la morgue: reproductor (MP3), billetera vacía, servilleta del BAR 27 y mapa de los alrededores. 📗 *(autor, 2026-11-28: sin llaves ni celular.)*
> **Termina con:** el bidón lleno de gasoil en el inventario.

---

## Frente de la casa

1. `Mirar` la camioneta. — 📗 *«La camioneta de mi papá. Roja, oxidada y más vieja que yo.»*
2. *(Opcional)* `Usar` la camioneta. — 📗 *«Antes de usarla, se la tengo que pedir a papá.»*
3. `Mirar` el bidón tirado contra el paredón, al lado de la camioneta. — 📗 *«Un bidón de combustible, tirado contra el paredón.»*
4. `Agarrar` el bidón. 📗 Como Papá todavía no prestó la camioneta, primero sale la pregunta de cuarta pared (*«Está vacío. Todavía no sé para qué lo quiero… pero esto es una aventura gráfica.»* → *«Agarrarlo igual. Juego aventuras gráficas desde los noventa: todo sirve.»* / *«Dejarlo ahí. No voy a entrar a ver a papá abrazado a un bidón vacío.»*); con la primera opción: *«Un bidón de combustible vacío.»* 📗 Está en la vereda, no en la caja térmica. *(Se puede dejar para después: Papá lo nombra en el paso 19.)*
5. *(Opcional)* `Usar` el timbre. — *«No funciona. Igual mi papá está bastante sordo.»*
6. `Usar` la puerta. Cristian entra. 📗 *(autor, 2026-11-28: no necesita llaves; Cristian no tiene ninguna.)*
   - `Mirar`: «La puerta de la casa de mi infancia… sin llave.» `Usar` o `Empujar` la abren y Cristian entra (autor, 2026-11-30; antes decía «Está cerrada.»).

## Living

7. Al entrar: Papá mira a Kelin Duma en la tele, Wipi en su maceta (Papá está tan hipnotizado con la tele que ni registra el traje roto de Cristian).
8. `Hablar` con Wipi. 📗 — **Wipi:** ~~«Mirá quién volvió. El que se fue y me dejó acá… Igual sin rencores. ¡ALL GREEN!»~~ *(sacada por el autor, 2026-12-25: repetía la cinemática del reencuentro)* repara en su aspecto: *«¿Y ese traje todo roto, hermano? ¿De dónde venís?»* *(autor, 2026-12-13; ~~«¿Y ese traje roto y con manchas de sangre?…»~~)* — **Cristian:** *«Me cayó un piano encima. Gajes del oficio.»*
   Wipi cree que a Cristian también le borró la memoria el Evento y lo prueba: 📗 *«Tranqui, peor está el mundo: el Evento les borró la memoria a todos. Por las dudas, una prueba: ¿cuántos guitarristas hacen falta para cambiar una lamparita?»* *(autor, 2026-11-30: sin «Che» y sin Charly García, que es muy local; la prueba tiene que entenderse en cualquier país.)*
9. **Cristian:** 📗 *«Cinco. Uno la cambia y los otros cuatro dicen que ellos la hubieran cambiado mejor.»*
   **Wipi:** 📗 *«¡Humo blanco, hermano! Listo, sos vos: acá ya nadie se acuerda de un solo músico.»* / *«En esta casa fui el único que se acordaba de la música. Casi pierdo la cordura escuchando a Kelin las 24 horas del día. Pensé que me quedaba solo para siempre con tu papá y la tele.»* *(autor, 2026-12-13)* *(Acá se tacha el paso 1 de la servilleta, `ServilletaPaso1`.)*
   **Cristian:** *«Es una larga historia. Pero tengo que recuperar a mi vieja banda. Y para eso necesito instrumentos.»*
10. La charla sigue sola: la policía del arte, Palito se llevó las cosas de La Babosa (la guitarra de Cristian), La Tapera queda cerca de la iglesia de López Lecube.
    📗 **Se abre el mapa grande** (el del inventario) con **López Lecube** resaltado y una flecha naranja hacia La Tapera. Cristian, que es del pueblo y conoce la zona, dice para sí: 📗 *«López Lecube… Voy a tener que conseguir algo que me lleve.»* (prende `NecesitaTransporte`). *(autor, 2026-11-30: se sacaron «¿Y no puedo ir caminando?» y la respuesta de Wipi.)*
    Sigue: 📗 *«A tu papá le habló de un órgano… y de un tango. Uno sobre una carrera de caballos. Se me fue el nombre.»*; a uno le devolvieron la memoria con la música que le gustaba. — **Cristian:** *«A papá le gustaban los tangos…»* **Objetivo: averiguar qué tango.**
11. `Agarrar` a Wipi. *(autor, 2026-11-30: al levantarla Wipi ya no dice nada de Jim y Frames y no se abre el mapa con lo de Jim resaltado.)* 📗 *(2026-12-03: lo de Jim **no** se habilita acá; sigue en gris hasta la pista de Wipi al mirar el tanque de la ambulancia, paso 28, o hasta «¿Qué hago ahora?». Lo que sigue en este paso es el texto anterior.)*
    ~~Cristian pregunta por Jim y Frames: el Evento les lavó el cerebro. Se abre el mapa con lo de Jim resaltado. — «Lo de Jim. Donde siempre.»~~ 📗 Primero Cristian la levanta: Wipi desaparece de la maceta y aparece en pantalla, grande, abajo a la derecha, animada (no va al inventario). Recién ahí sigue la charla de Jim y Frames, y Wipi la cuenta desde su globo de humo. Antes de agarrarla habla con subtítulos comunes; el globo es solo desde la pantalla. Lo primero que dice desde la pantalla: *«Si vas a reunir a La Babosa, tenés que ir a ver a Jim y a Frames.»* Queda en la esquina inferior derecha. Clic en Wipi → *«¿Todo bien, Wipi?»* y opciones: ¿Qué hago ahora? (pista según el avance) · ¿Qué es la policía del arte? · Nada. Seguí fumando. Un clic sobre ella y Cristian le habla; Wipi contesta con una pista del objetivo del momento.
12. `Hablar` con Papá → 📗 **«¿Te acordás de un tango sobre una carrera de caballos?»** *(autor, 2026-11-30; antes «de un caballo»)*. Casi lo tararea y se le va. *(Wipi ya no sopla sola dónde está el pendrive; si el jugador se traba y le pregunta «¿Qué hago ahora?» en el HUD, Wipi le recuerda que su papá guardaba un pendrive en el cajón del mueble.)*
13. `Usar` el cajón del mueble. 📗 Se ve el cajón abierto con el **pendrive** (el mapa no está acá: vino de la morgue). — *«Un pendrive viejo. Conociendo a papá, acá tiene toda su discoteca de tangos.»* Suena el sonido de recoger y va al inventario. Si se vuelve a abrir: *«Vacío. Lo único que valía la pena ya lo tengo.»*
14. `Usar` el pendrive con el reproductor. 📗 Aparece el reproductor con el pendrive enchufado (*LOADING MP3 FROM USB*): la barra se llena de a diez, con un pitido por tramo, y suena un pitido doble al 100 %. — *«Listo. Tangos cargados.»* 📗 El pendrive vuelve al inventario. Si se repite: *«Ya tiene los tangos cargados.»* *(Al abrir el MP3 en cualquier momento sin parlante hackeado, el jugador puede **preescuchar** tanto los temas de rock como los tangos directamente en el aparato antes de disparar el rayo.)*
15. Elegir un tango en el reproductor y apuntar el rayo al **parlante** (si elige rock, Papá se queja del «ruido a lata» y sigue pegado a la tele). **Papá:** *«¡Qué hermoso! Apagá esa tele de porquería, hijo.»* Cristian apaga la tele con el botón rojo. Papá recupera la memoria (*«Meses mirando a ese Kelin… y me olvidé de lo que era la música.»*), le pregunta cómo le está yendo en la oficina en Bahía Blanca (📗 2026-12-03, sin argentinismos — **Papá:** *«Hijo… ¿y a vos cómo te está yendo en la oficina en Bahía?»* — **Cristian:** *«Muy bien, pa. Me mato trabajando.»* / *«Café quemado, planillas eternas y unas ganas enormes de que me caiga un piano encima.»* — **Papá:** *«Qué humor tenés, hijo. Por lo menos no dejaste de ser vos.»*) y después le pregunta: *«¿Te quedás un ratito a escucharla conmigo?»* → el jugador puede elegir quedarse unos segundos en silencio compartiendo el tango con su papá (*«Dale, pa. Un ratito.»*) o seguir apurado con sus vueltas (*«Después, pa. Ando a las corridas con un trámite.»*).
16. `Hablar` con Papá → el tango de la carrera de caballos. — *«Por una cabeza. Gardel.»* **Wipi:** *«¡Esa!»*
    📗 *(2026-12-03: con la tele apagada, la opción de salida de la charla con Papá pasa de «Nada, pa. Seguí mirando.» a **«Nada, pa. Seguí escuchando música real.»** — `Papá: Hablar` la renombra si `TeleApagada`.)*
17. *(Antes, en cualquier momento)* `Mirar` el control: 📗 *«El control de la tele. El cetro de papá. Es tan viejo que todavía anda con dos pilas AA.»* (prende `SabeControlConPilas`). Si se lo quiere `Agarrar` mientras papá mira la tele: *«No lo toques, hijo, que estoy mirando la tele. Están por presentar el nuevo video de Kelin Duma.»* Desde ahí, `Hablar` con Papá tiene **«Pa, ¿me prestás el control remoto?»** — *«¿Justo ahora, hijo? Están presentando el nuevo video de Kelin Duma.» «Sin control me quedo a merced de la tele.»* — **Cristian:** *«Ya estás a merced de la tele, pa.»* La opción se apaga cuando papá recupera la memoria.
    `Agarrar` el control de la mesita. — *«Llevátelo. No la prendo más.»* `Usar` el control en el inventario: salen **dos pilas AA** y queda el **control sin pilas**. *(Si no se hace ahora, se vuelve después.)*

## Mapa grande → Papá

18. *(Ya pasó en el paso 10: Wipi avisó que a López Lecube no se llega caminando.)* *(Opcional)* `Examinar` el Mapa del inventario y clic en **López Lecube**: *«No puedo ir caminando, es demasiado lejos. Necesito algo que me lleve.»*
19. `Hablar` con Papá → **«Pa, ¿me prestás la camioneta?»** (está desde la charla con Wipi del paso 10; antes de que Papá recupere la memoria contesta lo de Kelin, ahora te hace caso, y una vez prestada la opción se apaga).
    — 📗 *«Llevátela. Tiene la llave puesta, como siempre.» «Pero no tiene una gota de gasoil, eh. Y plata no tengo.» «Y anda a gasoil. Nafta no le pongas, que me la fundís.»*
    Si Cristian no tiene el bidón: *«Afuera, contra el paredón, hay un bidón viejo. Para algo tiene que servir.»*
    — *«Gasoil, en Felipe Solá, sin un peso. Arrancamos bien.»* **Objetivo: conseguir gasoil.**

> *(Opcional)* En el taller de Jim → **«Jim, ¿me prestás la moto?»** — 📗 *«Está rota.» «¿No era nueva?» «Usada. Vino rota. Por eso estaba en oferta.»* (se apaga después de preguntarlo).
> *(Si Papá todavía no recuperó la memoria:)* *«Shh. Después, hijo, que está hablando Kelin.»*

## Frente de la casa

20. *(Si no lo agarró en el paso 4)* `Agarrar` el bidón de la vereda.
21. *(Opcional)* `Usar` la camioneta. — *«Tiene la llave puesta, como dijo papá. Pero sin gasoil no arranca ni a empujones.»*
22. `Usar` *Ir al pueblo* → mapa → **Estación**.

## Estación de servicio

23. `Mirar` el cartel del surtidor: **SIN GASOIL**. Ahí está la ambulancia que trajo a Cristian.
24. `Hablar` con el chofer. La primera vez, el chofer se fija en el traje roto. En Unity (autor, 2026-12-13): **Chofer:** *«¿Con el traje así buscás ambulancia? Llegaste tarde. Ahora estoy en el surtidor.»* — **Cristian:** *«Tranquilo, ya pasé por el hospital.»* — **Chofer:** *«Menos mal. Porque gasoil tampoco hay.»* ~~Versión vieja, con manchas de sangre.~~
    → **«Necesito gasoil»**: lo último se lo cargó a la ambulancia; **PampaPetrol** le trajo la nafta y se olvidó de los **2.000 litros** de gasoil; él espera que llamen de reparto (*«Ayer me dejaron colgado veinte minutos.»*).
    *(Opcionales de comedia)* → **«¿Para quién trabajás?»** (chiste cínico sobre su propio jefe que lo explota en dos puestos por un sueldo) · **«¿Dónde está la persona que atiende acá?»** (contabilidad creativa: se le perdió un muerto en el viaje y no sabe cómo explicarlo **en la morgue** —📗 2026-12-03, antes decía Darregueira, que contradecía la planilla— y piensa decir que *«era cremación y hubo viento»*).
25. *(Opcional)* → **«¿No me vendés un poco del de la ambulancia?»**. No, y Cristian no tiene plata.
26. `Examinar` el **remito** pegado en el surtidor (seteo 2; Cristian camina hasta el surtidor y lo ve en grande): *PampaPetrol, dos mil litros de gasoil, pedido 3421* y el teléfono de la estación, *492012*.
27. Con el remito leído, el número de la estación queda agendado (`LeyoRemito` + `NumeroEstacion`).
28. `Mirar` o `Examinar` el tanque de la ambulancia. 📗 *(2026-12-03: si Papá todavía no prestó la camioneta, `Mirar` dice solo «El tanque de combustible de la ambulancia. Ese chofer la cuida más que a los pasajeros.» y no prende `SabeDelCombustibleAmbulancia` ni la pista de Wipi; Cristian todavía no tiene por qué querer gasoil.)* Con la camioneta prestada: — 📗 *«Para sacarle gasoil necesito una manguera. Y aunque la tuviera, no lo chupo ni muerto.» «Bueno… ni muerto otra vez.» «Además, con el chofer mirando, imposible. Si encontrara la manera de que se vaya un rato…»* (o `Usar` el bidón con el tanque: 📗 *«Está buena la idea, pero necesito una manera de pasar el gasoil de un lado al otro.»*). **Desde acá se puede pedir la bomba en lo de Jim.**
    📗 *(autor, 2026-11-30: al mirar el tanque, si Wipi ya está en pantalla, interrumpe con la pista de lo de Jim —`Wipi_pista_Jim`, prende `WipiMandoALoDeJim` y `LoDeJimEnMapa`— y después suena el teléfono. La misma pista sale en el HUD con «¿Qué hago ahora?». Lo de Jim arranca deshabilitado en el mapa hasta esa pista.)*
    📗 **Al examinar por primera vez el tanque o el remito suena enseguida el teléfono del kiosco** (¡RIIIINNG!, más un respaldo cada 2 minutos): el chofer va a atender, vuelve y se queja: *«Pensé que era PampaPetrol con el gasoil. Y no: otra vez los insoportables de las estafas telefónicas.»* La primera vez, Cristian piensa: *«(Mirá cómo larga la ambulancia apenas suena ese teléfono… Lástima que corten enseguida.)»* — es la pista de la llamada.
29. *(Solo si el control quedó en la casa)* mapa → Casa → `Agarrar` el control y `Usar` el control para sacarle las pilas.
30. Mapa → **Lo de Jim**.

## Lo de Jim — vereda e interior

31. `Mirar` el teléfono público de la vereda.
32. Entrar a lo de Jim. Jim y Frames toman mate en una **mesa de madera**: 📗 *«Una mesa de madera. La pata de adelante a la izquierda no llega al piso.»* Al saludarlos por primera vez, Frames comenta el traje roto. En Unity (autor, 2026-12-13): **Frames:** *«Buenas tardes, desaparecido. Disculpame la consulta… ¿venís de trabajar o te echaron de un auto?»* — **Cristian:** *«Tuve un entredicho con un piano en Bahía. Nada grave.»* — **Jim:** *«Mientras no me manches el piso del taller, pasá.»* ~~Versión vieja, con el traje manchado de sangre.~~
33. `Hablar` con Jim sobre el teléfono. — *«Lo compré por internet. Le anulé el monedero.» «¿Y por qué afuera?» «Porque es público.»*
34. `Mirar` la bomba que calza la pata corta de la mesa (📗 *«Una bomba chiquita con dos mangueras. Está calzando la pata corta de la mesa.»*). Si todavía no vio el tanque de la ambulancia, en la charla aparece *«¿Eso de abajo de la pata es una bomba?»* (se apaga al preguntarlo); si ya sabe lo del tanque, pasa directo a *«Jim, necesito esa bomba.»* (nunca conviven las dos).
35. Pedirle la bomba. — **Jim:** *«Llevátela, pero dejame algo que calce. Si la saco, se nos va el mate.»* (se apaga al pedirla).
    📗 Salir a la vereda → **al pasillo** → `Agarrar` el **trozo de madera**. — *«Esto me va a servir.»* *(2026-12-03; antes «Me lo llevo. Nunca se sabe.»)*
    *(Pista: `Examinar` el trozo de madera en el inventario — 📗 «Un taco de madera vieja, bajito y macizo. Para sostener algo, viene justo.» Se recoge en el pasillo de Jim.)*
36. *(Opcional)* `Examinar` la bomba: carcasa plana, dos mangueras, **dos pilas AA**.
37. `Mirar` o `Examinar` la **pata chueca de la mesa**. — 📗 *«El piso es plano, pero la pata es más corta que el resto… Necesita algo que la sostenga, si no, se cae todo.»* (Siempre dice esto.)
    `Usar` el **trozo de madera** con la pata chueca (o con la mesa o la bomba). — 📗 *«Este taco de madera tiene el mismo alto que la bomba. Queda perfecto.»* **Frames:** *«Sacala tranquilo, yo te sostengo la mesa.»* Se hace el cambio y Frames pega el grito cuidando el mate: *«¡EL MATE!»* → *«…Disculpá. Me puse nervioso. Ahora sí.»* La madera queda sosteniendo la pata y **la bomba va al inventario** (titila al entrar). **Jim:** *«Firme. Ni se mueve. Llevate la bomba, es tuya.»*
    *(Si se intenta con el control o el control sin pilas: «El plástico es muy finito y baila debajo de la pata. Del control solo me sirven las pilas.»)*
38. `Usar` las pilas con la bomba. *Bzzzz.* Bomba lista.
39. `Usar` la bomba con el bidón. La manguera corta va al pico. **Equipo de extracción listo.** El ítem «Bidón con bomba» usa `output/items/item_bidon_con_bomba/bidon-con-bomba-lateral.png`; `Examinar`: *«La parte corta de la manguera va metida en el bidón. La larga me sirve para llegar hasta el fondo del tanque.»*

## Lo de Jim — la llamada

40. `Usar` el teléfono público (alcanza con haber visto que el teléfono distrae al chofer, `VioQueElTelefonoLoDistrae`; el remito ya no hace falta para llamar — autor, 2026-12-02): 📗 se abre el **teclado Entel** (`item_telefono_publico`): el jugador disca tecla por tecla (los números aparecen en la pantalla LCD) y aprieta **DIAL**. Con **492012** suena dos veces y atiende el chofer; con otro número, ocupado (*«Ocupado.»*; ~~y una pista hacia el remito~~ sin pista, autor 2026-12-02); clic fuera del teléfono cuelga. Cristian se aprieta la nariz para cambiar la voz. Atiende la estación en pantalla partida (`UI/LlamadaSplit/llamada_cristian_chofer.png`: Cristian en el teléfono público y el chofer). Sin haber leído el remito, las respuestas correctas no aparecen y el chofer corta. Dos menús ágiles: **quién habla** (**…PampaPetrol. Por su reclamo.**) y **por qué reclamo llama** (**Dos mil litros de gasoil. Pedido 3421.**). Con un error, el chofer corta.
41. Con todo acertado: **«Le paso con Despacho.»** — Cristian deja a Wipi en la repisa con el tubo (`WipiEnTelefono`). — **Wipi:** *«Despacho, buenas. Cuénteme desde el principio.»* El chofer queda adentro, al teléfono, lejos de la ambulancia. La pantalla partida se va y queda **Wipi chiquito arriba a la izquierda** (menú AC `LlamadaWipi`, `llamada_wipi_mini.png`) mientras Cristian va a buscar el gasoil, también en otras escenas; se apaga al `Agarrar` a Wipi del teléfono. *(Si elige «Mejor corto», el chofer sale; la pista de Wipi: «Si cortás, sale. Alguien tiene que seguir hablando con ese hombre…»)*

42. Mapa → **Estación**.

## Estación — el gasoil

43. El chofer está adentro, de espaldas, al teléfono. — *«¡Eso ya se lo expliqué al otro!»*
44. `Usar` el bidón con bomba con el tanque de la ambulancia. Cristian mete la manguera larga en el tanque; el bidón se llena.
    — *«Ahora sí.»* … 📗 *«Listo, ya tenemos el gasoil. Ahora, a buscar a Wipi.»*

**🛢️ Bidón lleno de gasoil.**

---

### Lo que sigue (fuera de este tramo)

Volver a lo de Jim y `Agarrar` a Wipi de la repisa (corta la llamada y Wipi vuelve a su lugar en la pantalla). 📗 Mientras Cristian no tenga el gasoil (bidón lleno o ya cargado en la camioneta), Wipi sigue al teléfono y no se lo puede agarrar; y sin Wipi la camioneta no sale para López Lecube → Casa → `Usar` el bidón lleno con el tanque de combustible de la camioneta (Cristian camina hasta el costado del tanque y echa el gasoil) → `Usar` la camioneta → López Lecube.


## Agregados 2026-11-26 — estante de radios de lo de Jim 🟡

- **Radio (×2)** · Examinar → Cristian se acerca: *«Por lo que veo, son solo carcasas.»*
- **Radiograbador** · Examinar → se acerca: *«Parece enterito.»* · Usar → ruido de switch, *«No hace nada. Está muerto.»* — Jim: 📗 *«Está roto. Y por el momento no lo voy a arreglar.»* (sin puzzle por ahora; se sacó lo de la resistencia).
- Los diálogos se adelantan con clic.

## Correcciones de diálogo 2026-11-26 (autor) 📗 — aplicadas en Unity

- **Kelin:** Cristian ya conoce a Kelin. Se sacaron «¿Kelin qué?» y el chiste de los Guns N' Roses en lo de Jim.
- **Al recoger a Wipi:** — *«¿Siguen juntándose en lo de Jim a escuchar The Doors?»* — **Wipi:** *«Ahora se juntan a escuchar a Kelin. El Evento les lavó el cerebro, hermano.»* — *«Bueno, cuando pase por ahí los despierto de una cachetada.»*
- **Tango:** — ~~*«Un tango, pa. Uno de un caballo.»* — **Papá:** *«¿De un caballo? Me suena...»*~~ *(desde el 2026-11-30 es «una carrera de caballos»; ver la última revisión)* Si Wipi ya está recogida, sus líneas salen del globo de humo de la pantalla; si no, de la maceta.
- **Moto:** — *«¿Rota? ¿No la habías comprado hace poco?»* — **Jim:** *«Usada. Vino rota. Por eso estaba en oferta.»*
- **Bomba:** *«Es una bomba de succión a pilas…»* (la pecera no existe; queda solo el chiste de Jim).
- **Wipi en la maceta, antes de charlar:** *«Antes de llevármelo, charlemos. Hace seis meses que no lo veo.»*
- ~~**Celular · Examinar:** *«Mi celular. Tiene la pantalla rota y no enciende…»*~~ ⚫ *Descartado (autor, 2026-11-28): Cristian no tiene celular ni llaves.*
- **Wipi, sin repetir «Ya me dejaste una vez»:** al agarrarla, *«Esta vez me llevás, hermano. Get up, stand up!»*; en la puerta sin ella, *«¡Ey, ey! ¿Y yo qué? ¿Te vas así nomás, con un «gracias totales»?»*
- **El rayo rebota en la tele:** se queda (el MP3 tira rayos).
- **Pasillo de lo de Jim:** queda por ahora, sin función.

## Estación y llamada — diseño del autor 2026-11-26 📗 (maqueta implementada en Unity)

> ⚠️ **Histórico (aviso del 2026-11-27):** este bloque describe la versión con La Reserva, pizarra, cartel y tres preguntas. Lo vigente es el remito de PampaPetrol (subsección «Remito en el surtidor», más abajo) y los pasos 23–28 y 40–44 de arriba.

Reemplaza los pasos 23–28 y 40–44 donde choquen.

**Afuera de la estación (sin escenario interior).** El chofer está afuera, al lado de la ambulancia.
- `Hablar` con el chofer: «Necesito gasoil» · «¿No me vendés del de la ambulancia?» · **«¿Para quién trabajás?»** — *es ambulanciero y además atiende la estación hace diez años; no le alcanza «por culpa del presidente Milei».* — **Cristian:** *«Pero Milei hace tres años que está.»* — el chofer cambia de tema. · Chau.
- `Mirar` la pizarra: *LA RESERVA — Gasoil 2.000 litros — FALTA*. Solo da la pista.
- `Mirar` el cartel con el teléfono de la estación: el número queda agendado.

**La llamada (teléfono público de lo de Jim).** `Usar` el teléfono → «Estación» (solo con el número agendado). En la [pantalla partida](../../output/escenarios/esc_felipe_sola_estacion_servicio/llamada-cristian-chofer-pantalla-dividida.png), Cristian llama desde el teléfono público a la izquierda y el chofer atiende desde el local de la estación a la derecha, ambos en primer plano.
- **¿De parte de quién?** — La Reserva · La Tosca · El intendente · Heather Brooks · otras pavadas. Solo «La Reserva» sigue; cualquier otra → corta.
- **¿Cuánto?** — 1.000 · 2.000 · 5.000 litros. Solo 2.000 sigue.
- **¿Gasoil o nafta?** — Solo gasoil sigue.
- Las opciones correctas aparecen solo si Cristian leyó la pizarra; sin leerla, todo lo que dice son pavadas que no llevan a nada.
- Si falla algo, el chofer corta y vuelve afuera.
- Si acierta todo, el chofer queda enganchado: *«Mientras hablo, estoy atado acá.»* Pero Cristian tiene que cortar para ir a la estación, y al cortar el chofer vuelve afuera. **Esa es la pista para Wipi.**
- **Con Wipi:** después de acertar todo aparece «Te paso con Despacho». Cristian deja a Wipi en la repisa azul del teléfono, con el tubo. En la [pantalla partida de la transferencia](../../output/escenarios/esc_felipe_sola_estacion_servicio/llamada-wipi-chofer-telefono-con-vidrios.png), Wipi ocupa la mitad izquierda y el chofer sigue a la derecha. — **Wipi:** *«Despacho, buenas. Cuénteme desde el principio.»*

**Gasoil.** Mapa → Estación: el chofer no se ve; se lo oye desde la oficina (*«¡Eso ya se lo expliqué al otro!»*). `Usar` el bidón con bomba con el tanque de la ambulancia → **bidón lleno**. Volver a lo de Jim y `Agarrar` a Wipi de la repisa: corta la llamada y vuelve a la pantalla. El chofer vuelve a estar afuera.

### Implementado en Unity (maqueta, 2026-11-26)

- **Chofer** con el sprite fijo `cuerpo-entero-sin-cigarro` sin fondo, al lado de la ambulancia. Sin animaciones: cuando está atendiendo, el sprite se oculta y se lo oye desde la oficina.
- **Charla del chofer:** «Necesito gasoil.» · «¿No me vendés un poco del de la ambulancia?» · «¿Para quién trabajás?» (Milei) · «¿Y la ambulancia?» · «Nada, gracias.».
- ~~Pizarra y cartel del teléfono~~ — **reemplazados por el remito** (ver abajo).
- **Llamada:** pantalla partida con `chofer-telefono-estacion-primer-plano` a la izquierda. Tres preguntas; con error, corta. Al acertar todo: «Le paso con Despacho» (Wipi a la repisa) o «Mejor corto».
- **Gasoil:** con Wipi en la repisa, el bidón con bomba sobre el tanque da el **Bidón con gasoil** (ítem 19). Sin Wipi: *«¡Eh! La ambulancia no se toca.»*
- **Volver por Wipi:** con el bidón lleno, Wipi cierra la llamada y vuelve a la pantalla. Sin el bidón, sigue atendiendo.
- **Tanque de combustible** (hotspot sobre la caja de la camioneta, 2026-12-02): `Mirar` / `Examinar` → *«Es el tanque de combustible. No tiene tapa, así que mi papá le puso un trapo.»* *«Una especie de molotov gigante.»* (la pista de dónde va el gasoil). El bidón con gasoil sobre el tanque **o** sobre la camioneta: Cristian camina hasta el tanque, lo mira y carga.
- **Camioneta:** bidón con gasoil → cargada; `Usar` → arranca, charla del tango con Wipi y *«López Lecube, allá vamos.»* La charla depende de `SabeTituloTango` (autor, 2026-12-13): si Papá ya le dijo el título, Wipi: *«¿Te acordás de lo que había que tocar?»* — Cristian: *«Por una cabeza.»* — Wipi: *«Esa. All green…»*; si el jugador no le preguntó a Papá, Cristian: *«¿Te acordás qué dijo Palito?»* — Wipi: *«Un tango sobre una carrera de caballos. Ojalá esté escrito en algún lado.»*, y el título lo revela la partitura de la iglesia (también prende `SabeTituloTango`). En las dos rutas se llega al órgano sin volver al pueblo. → se abre el mapa grande y la púa viaja de Felipe Solá a López Lecube (elemento `PuaViaje`, se prende `EnLopezLecube`) → escena `IglesiaLopezLecubeExterior` (2026-12-02): Cristian aparece al lado de la camioneta. `Mirar` la iglesia: *«La increíble iglesia de López Lecube, en el medio de la nada.»* `Usar` la puerta: camina hasta los escalones y entra a `IglesiaLopezLecubeInterior` (2026-12-02). Adentro: órgano, partitura en el atril («El tango de papá. Acá le falta el final: alguien le chorreó cera encima.»), banco del órgano, lámpara prendida, araña, vitrales, altar, arco ciego («O eso quieren que piense.»), banderas, crucifijo y bancos; `Ir` afuera vuelve a la puerta. `Usar` el órgano: «Un poco de aire al fuelle y... a ver qué sale.» y se abre el minijuego (2026-12-02): hojear el libro con las flechas hasta «Por una cabeza» (abre ahí), leer 9 9 11 13 13 y la mancha, y tocar **9 9 11 13 13 8**. Se abre el arco ciego con una escalera: «Se abrió la pared. Papá siempre decía que ese tango abría puertas.» «Yo pensaba que hablaba de mamá.» → cartel **Fin de la demo**. Si Wipi sigue en el teléfono, Cristian no se va sin ella.
- **Pistas de Wipi** para bomba, número, pizarra, llamada, relevo, bidón y camioneta.

### Remito en el surtidor (autor, 2026-11-26) 📗

- **No hay pizarra ni cartel.** El dato está en el **remito** pegado con cinta al surtidor de la derecha: *Logo de PampaPetrol · Felipe Sola · 492012 — REMITO — PAMPAPETROL – 2000L GASOIL – ORDER ID 3421*.
- **Primera visita** (llega en la ambulancia, `CasaPadresReencuentroVisto` apagada): se ve `surtidor-manguera-extendida`, con la manguera cargando la ambulancia. No hay remito.
- **Al volver después de la casa:** `surtidor-manguera-recogida` + `remito-isaura-cinta`. El chofer (el ambulanciero, que también atiende la estación) está afuera.
- **Remito:**
  - `Mirar`: *«Un papel pegado con cinta en el surtidor. Un remito.»*
  - `Examinar`: se ve en grande (*Handwritten Gasoil Delivery Slip*) y deja agendado el teléfono (`LeyoRemito` + `NumeroEstacion`). *«PampaPetrol, dos mil litros de gasoil, pedido 3421. Y arriba, el teléfono de la estación: 492012.»*
  - `Agarrar`: el chofer no lo deja: *«¡Eh, eh! El remito no se toca. Es lo único que prueba que me deben ese gasoil.»*
- **La llamada repite el remito, en orden:** quién (**PampaPetrol**) → cuánto (**2.000 litros**) → qué (**gasoil**) → número de pedido (**3421**; las otras opciones son 3412, 1234 y «no tengo el número a mano»). Si erra en algo, corta: *«Tengo que decirle exactamente lo que dice el remito.»*
- La distribuidora pasa a ser **PampaPetrol** en todos los diálogos (antes, La Reserva).

### Dos seteos de la estación y charla del chofer (autor, 2026-11-27) 📗 — aplicado en Unity

- **Seteo 1** (llegada en la ambulancia, y mientras `PapaPrestoCamioncito` = falso): manguera puesta en la ambulancia, **el chofer no está** (no se ve; adentro se oye una radio). Sin remito.
  - Mirar/Examinar la ventana: «Aceite, galletitas, un teléfono al fondo. Y alguien de espaldas, con la radio a todo volumen.»
  - Usar la puerta: ~~«Está cerrada. Adentro se escucha una radio y alguien que canta bastante mal.»~~ 📗 (autor, 2026-12-05: el fondo nuevo tiene la puerta abierta) «Está abierta. Distingo la silueta inconfundible del chofer adentro… y obvio, se escucha Kelin.»
  - Usar los surtidores: «La manguera está puesta en la ambulancia. Mejor no toco nada.»
- **Seteo 2** (desde que el papá le presta la camioneta y le avisa que no tiene gasoil: `PapaPrestoCamioncito` = verdadero, en "Opción: camioneta" del living): manguera recogida, remito pegado y **el chofer afuera**. Mientras está afuera:
  - Surtidores (Mirar, Usar, Usar Bidón) → Chofer: «Si necesitás combustible, no hay.»
  - Usar la puerta de la estación → Chofer: «¡Ey! ¿Dónde vas? Si necesitás algo, preguntame a mí. Yo soy el que atiende ahora.»
  - Examinar la ventana del kiosco → Chofer: «¿Necesitás algo?»
- **Charla nueva con el chofer:**
  - Cristian: «¿Dónde está la persona que atiende acá?»
  - Chofer: «La tenés enfrente.»
  - Cristian: «¿Vos? ¿No eras el de la ambulancia?»
  - Chofer: «De día, la ambulancia. De tarde, la estación. Los fines de semana, Uber.»
  - Chofer: «Y a la noche, OnlyFans de osos.»
  - Cristian: «…¿De osos?»
  - Chofer: «Hay público para todo. Y pelo me sobra.»
  - Cristian: «(Hay preguntas que uno no hace dos veces.)»
- **Mapa del pueblo:** al abrirlo se apagan todos los hotspots de la escena de atrás, para que no se abra la rueda de verbos encima del mapa. Al quedarse, se reponen según el estado. Corregido en la estación, en lo de Jim y en la casa de los padres.
- **Zona prohibida en el seteo 1** (autor, 2026-11-27): el trigger `trigger-zona-prohibida` (entre la ambulancia y el resto de la estación) está prendido solo en el seteo 1. Si Cristian intenta pasar: «Mejor no. Creo que el chofer está dentro de ese kiosco y me vería por la ventana.», y vuelve caminando al `Marker zona prohibida`. Así, al llegar, la única salida es el mapa del pueblo. En el seteo 2 el trigger se apaga.
- **Corrección 2026-11-27 (autor):** el seteo 2 no se activa por haber ido a la casa (`CasaPadresReencuentroVisto`) sino por `PapaPrestoCamioncito`. Agarrar el bidón y volver deja la estación en el seteo 1. Además, el OnStart de las tres escenas con mapa (estación, lo de Jim, frente de la casa de los padres) ahora cierra el mapa, apaga sus destinos, prende los hotspots de la escena y desbloquea el movimiento: AC recordaba el estado "mapa abierto" con el que se salió de la escena y al volver quedaba todo trabado.

### Bidón antes de tiempo (autor, 2026-11-27) 📗 — aplicado en Unity

Si Cristian agarra el bidón del frente de la casa **antes** de que el papá le preste la camioneta (`PapaPrestoCamioncito` = falso), rompe la cuarta pared:

- Cristian: «Entiendo que estamos en una aventura gráfica, y tiene sentido guardarse todo para más tarde, "por las dudas". Y la verdad es que sí, lo vas a necesitar. Pero bueno, ¿cómo querés? ¿Lo recogemos ahora o querés esperar a entender para qué lo vas a necesitar?»
- Opción 1: «Sí, recogerlo igual. Me importa un carajo el plot, soy ansioso y quiero que todo esto se termine. Es más, si hay un video con un walkthrough en 2X, prefiero mirarlo porque estoy apurado (?)» → lo agarra (Cristian no repite la opción).
- Opción 2: «No, dejalo. Lo voy a recoger cuando lo necesite de verdad. Soy re Lisa Simpson en la vida, hago todo lo correcto.» → el bidón queda donde está (sin repetir la opción).

Después de la charla de la camioneta, Agarrar lo levanta directo, sin preguntar.

### Correcciones del living (autor, 2026-11-27) 📗 — aplicado en Unity

- La pregunta al papá «¿Te acordás de un tango ~~de un caballo~~ sobre una carrera de caballos?» solo aparece después de que Wipi cuenta lo de La Tapera y el tango (`WipiContoTapera`). Antes estaba disponible desde el principio y Cristian preguntaba por algo que todavía no sabía.
- Escala de Cristian en el living recalibrada contra las puertas (≈141 % al fondo, ≈203 % adelante) y orden de dibujado corregido: ya no queda encima del sillón ni detrás de la chimenea.
- Charla con el chofer: «¿No me vendés un poco del de la ambulancia?» aparece recién cuando Cristian sabe que el gasoil se lo cargaron a la ambulancia (`SabeDelCombustibleAmbulancia`): después de elegir «Necesito gasoil.» (aparece en el mismo menú) o de mirar el tanque de la ambulancia. «Necesito gasoil.» no necesita condición: el chofer solo está afuera en el seteo 2, cuando el papá ya le dijo que la camioneta no tiene gasoil.

### Ajustes de interfaz (autor, 2026-11-27) — aplicado en Unity

- **Clic derecho en un ítem del inventario:** se abre en grande (menú `ItemGrande`) y Cristian lo describe. La imagen queda hasta tocar Cerrar. `ItemGrande` ya no pausa el juego: cada `Examinar_*` lo prende, habla y espera con Menu: Check + Pause, como el mapa grande. Frases nuevas: fichas de la morgue, llaves, porro, encendedor, pendrive, control (*«…adentro tiene dos pilas AA.»*, pista para la bomba), control sin pilas, pilas y mapa grande (*«El mapa de la zona. Felipe Solá es ese puntito que nadie encuentra.»*). El reproductor sigue con su propia pantalla.
- **Sin `Agarrar` en las personas:** se sacó de Jim, Frames, Papá y el chofer. Ray (perro) y Wipi (planta, necesario para el puzzle) lo conservan.
- **Mapa del pueblo:** los destinos no disponibles se ven en gris (*Casa de Jim* hasta `LoDeJimEnMapa`; *La Sede Social Club* siempre, porque todavía no es destino). Doble clic en un destino: el viaje va al triple de velocidad (lista `Mapa_doble_click` en segundo plano + Engine: Change timescale; se vuelve a 1 antes de cambiar de escena).
- Se quitó la frase *«López Lecube. Queda lejos, pero ya está en el mapa.»* al revelar López Lecube.
- **Revelación de López Lecube:** además del resaltado parpadeante, aparece una **flecha naranja** del cartel de López Lecube a la casa de La Tapera (elemento `Flecha` del menú `MapaGrande`) y el mapa queda 2,2 s antes de cerrarse.
- **Mapa del pueblo:** el pin de guitarra se reemplazó por una **púa naranja con un rayo** (`pua-naranja.png`), con la punta sobre el lugar donde está Cristian. Estación y casa de los padres siempre están habilitadas (Cristian las conoce); lo de Jim y La Sede siguen en gris hasta habilitarse.
- **Inventario sin fundido** (autor, 2026-11-27): el menú `Inventory` aparece y desaparece en el acto (antes se fundía en 0,2 s y en ese instante aceptaba un clic derecho aunque ya hubiera arrancado una charla).
- **Mapa grande del inventario (autor, 2026-11-27):** los lugares adonde todavía no se puede ir se ven en gris (cementerio de Felipe Solá, López Lecube, La Tapera, Sierra de la Ventana, Bahía Blanca) y una **púa naranja** marca Felipe Solá, donde está Cristian. López Lecube y La Tapera se ponen en color cuando la camioneta tiene gasoil (`CamionetaConGasoil`). Elementos `GrisLopezLecube` / `GrisTapera` del menú `MapaGrande`; el resto de los grises y la púa son imágenes fijas del prefab.
- **Wipi: cuenta la tapera:** después de señalar López Lecube en el mapa, Cristian pregunta «¿Y no puedo ir caminando?»; Wipi: «¿Caminando? Son kilómetros y kilómetros de campo pelado, hermano. Llegarías con la barba hasta las rodillas.» / «Tu papá tiene la camioneta ahí afuera, juntando polvo. Pedísela.» y se prende `NecesitaTransporte`, que habilita «Pa, ¿me prestás la camioneta?» en la charla con Papá (y la moto de Jim). Ya no hace falta tocar López Lecube en el mapa para que aparezca.

### Estación: tanque, teléfono y Wipi (autor, 2026-11-27) 📗 — aplicado en Unity

- **Chofer:** «Necesito gasoil.» ya contestaba *«No hay. Lo último se lo cargué a la ambulancia cuando llegué.»* (sin cambios).
- **Tanque de la ambulancia** (`Mirar` y ahora también `Examinar`): manguera + *«no lo chupo ni muerto»*; la línea del chofer mirando solo sale en el seteo 2 sin Wipi al teléfono. `Usar` el bidón vacío con el tanque: *«Está buena la idea, pero necesito una manera de pasar el gasoil de un lado al otro.»* Los dos prenden `SabeDelCombustibleAmbulancia` y corren `ActionLists/Wipi_pista_Jim`.
- **Wipi manda a lo de Jim al mirar el tanque** (autor, 2026-11-30) 📗 — aplicado en Unity: después de *«…no lo chupo ni muerto.» / «Bueno… ni muerto otra vez.»*, si Wipi está en pantalla, Wipi: *«Esperá, hermano. Tu amigo Jim, el ex baterista de La Babosa, vive comprando cosas por internet.» «Si alguien tiene algo que te sirva, es él.»* — Cristian: *«Lo de Jim. Anotado.»* y se habilita lo de Jim en el mapa (`LoDeJimEnMapa`). `Tanque: Mirar` vuelve a llamar a `Wipi_pista_Jim`, que se había silenciado.
- **Wipi manda a lo de Jim** (`Wipi_pista_Jim`): una sola vez (`WipiMandoALoDeJim`), solo si Wipi ya está en pantalla y Cristian todavía no tiene la bomba. Prende `LoDeJimEnMapa`. La pista de «¿Qué hago ahora?» (`WipiHUD_Pista`) dice lo mismo mientras falte la bomba y Cristian ya sepa lo del tanque.
- **Teléfono del kiosco:** `Telefono: temporizador` (en segundo plano, arranca en el OnStart del seteo 2 si Wipi no está al teléfono) espera 40 s la primera vez y después 2 minutos entre llamadas (📗 autor, 2026-11-27; antes 20 s) y, si no hay subtítulos, charla, mapa, rueda de verbos ni ítem en grande, corre `Telefono: suena`: sonido `Audio/SFX/telefono_ring.wav` + ~~«¡RIIIINNG! ¡RIIIINNG!» como subtítulo del NPC invisible `Teléfono`~~ 📗 (autor, 2026-12-02: se encimaba con los textos del chofer y de Cristian) letras de historieta **RIIING!** que tiemblan saliendo de la puerta y de la ventana del kiosco (`Ring telefono`, sin subtítulo), encendidas solo mientras suena cada timbrazo; el chofer: *«¡Ya va, ya va! ¡Ese tiene que ser PampaPetrol!»*, vuelve a sonar mientras camina a la puerta de la oficina (las letras se apagan cuando entra a atender), desaparece 3 s, vuelve a su lugar (`Marker puesto chofer`) y se queja de las estafas telefónicas. La primera vez Cristian saca la conclusión (`VioQueElTelefonoLoDistrae`). Se corta cuando Wipi queda al teléfono (`WipiEnTelefono`).

### Teléfono con teclado, ocupado, remito y Wipi (autor, 2026-11-27) 📗 — aplicado en Unity

- **«Usar X con Y»:** el texto del cursor con un objeto agarrado arriba de otro ahora dice *Usar <objeto> con <hotspot>* (prefijos del Cursor Manager; *Dar … a …* para dar).
- **Discar:** `Usar` el teléfono público abre el menú `Telefono` (`UI/Telefono/TelefonoUI.prefab`, copia del de la cajonera, seis dígitos). LLAMAR corre `ActionLists/Telefono_Llamar` (guarda el número en la global `NumeroDiscado`); la Interaction espera a que se cierre el menú: **492012** → discado (`telefono_discado.wav`) y atiende la estación; otro número → `telefono_ocupado.wav` + *«Ocupado.» «(Ese no es. El número de la estación estaba en el remito.)»*; COLGAR sin número → nada.
- **Timbre del kiosco:** 40 s la primera vez, después cada 2 minutos. El *«¡RIIIINNG!»* sale desde la puerta del kiosco.
- **Remito sin respuesta con Wipi al teléfono:** era la zona de clic de los surtidores, que tapaba la del remito; AC agarra un solo collider y a veces ganaba el de los surtidores. Ahora la zona de los surtidores tiene un hueco donde está el remito.
- **Wipi se queda al teléfono** hasta tener el gasoil: `Agarrar` a Wipi solo funciona con el bidón lleno **o** con la camioneta ya cargada (`CamionetaConGasoil`). Antes, si se cargaba la camioneta primero, Wipi quedaba atrapado y la camioneta no salía: un dead end.
- **Bidón lleno:** *«Listo, ya tenemos el gasoil. Ahora, a buscar a Wipi.»* La camioneta sigue sin salir mientras Wipi esté al teléfono (*«¿Y Wipi? Sigue atendiendo el teléfono en lo de Jim…»*).

### Living, mapa grande, HUD de Wipi y camioneta (autor, 2026-11-28) 📗 — aplicado en Unity

- **Prueba de Wipi:** la frase *«a todos los que volvieron el Evento les borró la memoria»* no se entendía (¿volvieron de dónde?). Ahora: *«Aunque… dicen que el Evento les borró la memoria a todos. Por las dudas, una prueba: ~~¿quién es Charly García?~~»* *(la pregunta cambió el 2026-11-30: es la de la lamparita, paso 8)*
- **Clic en Wipi sin que Cristian camine:** el menú `WipiHUD` tenía como borde un `RectTransform` copiado de otro menú (ConstantID 704201, que no existe en su prefab), así que AC no sabía que el mouse estaba sobre Wipi y el clic llegaba también a la escena. El borde ahora es el botón `Wipi` del prefab.
- **López Lecube resaltado pero gris:** `MapaGrande_mostrar_LopezLecube` ahora apaga `GrisLopezLecube` antes de resaltar, y `Examinar_mapa_grande` deja López Lecube en color desde que Wipi lo marca (`LopezLecubeEnMapa`). La Tapera sigue en gris hasta `CamionetaConGasoil`.
- **Control de papá:** `Mirar` dice que anda con dos pilas AA y prende la global `SabeControlConPilas` (registrada en `saberes.json`). `Agarrar` antes de que papá recupere la memoria: *«No lo toques, hijo, que estoy mirando la tele. Están por presentar el nuevo video de Kelin Duma.»* Opción nueva en la charla de Papá (id 3, «Pa, ¿me prestás el control remoto?»), prendida por `Papá: Hablar` si `SabeControlConPilas` y apagada si `PapaRecuerda`.
- **Camioneta sin permiso:** *«Antes de usarla, se la tengo que pedir a papá.»*


### Servilleta del BAR 27 (autor, 2026-11-28) 📗 — aplicado en Unity

- ~~Cristian arranca el juego con la servilleta en el inventario.~~ **Cambiado el mismo día (autor, 2026-11-28):** el inventario arranca **vacío**; la servilleta sale del cajón de pertenencias 37 de la morgue y Cristian la lee entera en voz alta. Ver la sección siguiente y `output/items/item_servilleta/item_servilleta.md`.
- Clic derecho → se abre en grande (menú `Servilleta`, `UI/Servilleta/ServilletaUI.prefab`, lista `Inventario/Examinar_servilleta`). La primera vez: *«Estas son las instrucciones que me dejaron los del BAR 27.»*
- Seis pasos; cada uno se **tacha con birome** cuando se cumple (globales `ServilletaPaso1`…`ServilletaPaso6`, elementos `Tachado1`…`Tachado6`). Hoy solo está cableado el **paso 1: se tacha al reencontrarse con Wipi** en el living de sus padres (`Wipi: se da cuenta`, corregido el 2026-11-30; antes se tachaba en el OnStart al pisar el pueblo). Los pasos 2 a 6 quedan listos para cablear cuando existan esos tramos: basta con poner su variable en sí.

### Inventario inicial, cajón 37 de la morgue y cajón de papá (autor, 2026-11-28) 📗 — aplicado en Unity

- **Al despertar, Cristian no tiene nada en el inventario.** El MP3 y la servilleta dejaron de arrancar cargados (`carryOnStart` apagado).
- **Cajón de pertenencias 37 (morgue)**, imagen `cajon-interior-pertenencias-cristian-v2.png` (MP3, servilleta, billetera y mapa), lista `Morgue/Cajonera_Abrir`. Se ve el cajón con todo adentro y después cada objeto en grande (menú `ItemGrande`) mientras Cristian lo comenta:
  1. MP3: *«¿Y este MP3? Parece que lo modificaron. Tiene unas indicaciones en letra chica… Después lo leo con detenimiento.»*
  2. Billetera: *«La billetera… mm, vacía.»*
  3. Mapa: *«Y el mapa de los alrededores. Lo voy a necesitar.»*
  4. Servilleta: se abre la servilleta (menú `Servilleta`, sin tachados) y Cristian dice *«Estas son las instrucciones que me dejaron los del BAR 27.»* y **lee los seis pasos uno por uno**, con la PD. Queda `ServilletaLeida` en sí.

  Después suena el sonido de recoger, **los cuatro entran juntos** al inventario y queda el cajón vacío.
- **Ya no hay llaves ni celular** (autor, 2026-11-28; un rato antes eran «llaves del departamento» y «celular roto»). La puerta de la casa de los padres no pide llave. La camilla de la morgue, que antes pedía las llaves para dejarse arrastrar, ahora pide la servilleta.
- **Las instrucciones de la servilleta** (texto vigente):
  1. Buscá a Wipi en la casa de tus papás, en Felipe Solá. Sí, la planta. Es el único al que el Evento no le borró nada, y sabe cosas que te van a servir.
  2. Conseguí los instrumentos y los amplificadores.
  3. Reuní a tu vieja banda, La Babosa.
  4. Graben una canción tocando en vivo. *(autor, 2026-12-16)*
  5. Después rompé la antena que provocó el Evento, así no le vuelve a borrar la música a nadie.
  6. Metete en la radio desde donde transmite Kelin Duma y pasá tu canción al aire, para que el mundo vuelva a escuchar música de verdad. (Y nosotros volvemos a cobrar.)

  PD: No la pierdas, que no tenemos otra servilleta. — J. J. J.
- **MP3, `Examinar`:** después de la frase de siempre agrega *«Hay letras chicas atrás… Dice que permite des-kelindumizar parlantes: «Elegí una canción, apretá el rayo y después tocá el parlante.»»*
- **Ritmo del cajón 37:** cada objeto queda 2,5 s más y cada renglón de la servilleta 1,5 s más (token `[wait:X]` al final de la línea, el subtítulo sigue en pantalla).
- **Cajón de papá (living):** solo el pendrive (imagen `cajon_abierto_con_pendrive.png`). El mapa **no** está ahí.
- **Probar una escena del pueblo directamente:** el OnStart de las seis escenas corre `Inventario/Inventario_reponer`: si Cristian no tiene la servilleta, le da MP3, billetera, servilleta y mapa.

### Mapa grande según dónde está Cristian (autor, 2026-11-28) 📗 — aplicado en Unity

- Global nueva **`EnFelipeSola`** (id 48), falsa al arrancar. La prende `Inventario/Inventario_reponer`, que corre en el OnStart de las seis escenas del pueblo.
- **En Bahía Blanca** (morgue): la púa naranja marca **Bahía Blanca**, que se ve en color; **Felipe Solá** queda habilitado y al tocarlo: *«Son 150 kilómetros. Necesito que alguien me lleve.»* (lista `Inventario/MapaGrande_FelipeSola`).
- **En Felipe Solá:** púa en Felipe Solá; Felipe Solá no se puede tocar.
- **Bahía Blanca siempre habilitada** (autor, 2026-11-30): ya no se pone gris. Cartel *«Ir a Bahía Blanca»* y al tocarla: *«¿Para qué?»* (botón `Bahia`, lista `Inventario/MapaGrande_Bahia`).
- Menú `MapaGrande`: elementos nuevos `PuaFelipeSola`, `PuaBahia`, `GrisBahia` y el botón `FelipeSola` (prefab `UI/MapaGrandeUI.prefab`: `Pua Bahia` y `FelipeSola` nuevos). `Examinar_mapa_grande` elige cuáles mostrar según `EnFelipeSola`; `Inventario_reponer` los deja en el estado de Felipe Solá para cuando Wipi abre el mapa desde una charla.
- ⚠️ Si alguna vez Cristian vuelve a Bahía, esa escena tiene que poner `EnFelipeSola` en falso.
- **Cartel «Ir a…» en los mapas** (autor, 2026-11-28): al pasar el mouse sobre un destino habilitado, el cursor cambia al ícono **Ir** y el cartel dice adónde se va. Mapa del pueblo: *«Ir a la casa de mis papás»*, *«Ir a la estación de servicio»*, *«Ir a lo de Jim»*; el lugar donde Cristian ya está conserva su nombre. Mapa grande: *«Ir a López Lecube»*, *«Ir a Felipe Solá»*, *«Ir a Bahía Blanca»*.
  - **Arreglo 2026-11-30:** en el mapa grande no aparecían ni el cartel ni el cursor por dos motivos. `Examinar_mapa_grande` se quedaba en un bucle esperando a que se cerrara el mapa, y mientras tanto el juego estaba en cutscene, que oculta el cartel. Además, el menú `Hotspot` estaba antes que los menús nuevos en la lista del Menu Manager, así que copiaba el cartel antes de que el mapa lo escribiera. Se sacó el bucle y `Hotspot` pasó al final de la lista.
- **Reproductor MP3** (autor, 2026-11-30): al pasar el mouse por el rayito, *«Rayo: des-kelindumizar un parlante»*; por la perilla roja del costado derecho, *«Perilla: subir, bajar, volver y elegir»* (botones `RayoAyuda` y `PerillaAyuda` del menú `ReproductorMP3`).
- **Wipi en pantalla chica** (autor, 2026-11-30): Wipi se ve al 30 % en la esquina inferior derecha. Al pasar el mouse crece a su tamaño completo y, mientras dura la charla con ella, queda grande aunque el mouse se vaya; al elegir *«Nada. Seguí fumando.»* vuelve a achicarse. Se arma con la capa `Tamaño` de `UI/WipiHUD/WipiHUD.controller` (estados Chico y Grande), un EventTrigger de Unity en el prefab y el parámetro `Hablando`, que prenden `WipiHUD_Hablar2` y apaga `WipiHUD_Nada`.
- **Charla con el chofer afuera de la estación** (autor, 2026-11-30): faltaba *«Nada, gracias.»* porque el menú de diálogo mostraba hasta 5 opciones y con *«¿No me vendés…?»* eran 6. Ahora muestra hasta 7.

### Revisión 1 de guion, pistas y ritmo (autor, 2026-11-29) 📗 — aplicado en Unity

- **Pistas automáticas de Wipi silenciadas (pasan al HUD bajo demanda):** Wipi ya no interrumpe sola al preguntar por el tango ~~del caballo~~ de la carrera de caballos ni al mirar el tanque de la ambulancia. Ambas pistas (*pendrive en el cajón del mueble* y *visitar a Jim por sus compras de internet*, prendiendo `WipiMandoALoDeJim` + `LoDeJimEnMapa`) salen únicamente cuando el jugador hace clic en Wipi → **«¿Qué hago ahora?»** (`WipiHUD_Pista`).
- **Teléfono del kiosco por evento:** `Telefono: suena` se dispara en el acto la primera vez que Cristian examina el tanque de la ambulancia o el remito en el seteo 2 (y `Telefono: temporizador` queda en 120 s como respaldo), eliminando la espera muerta.
- **Cajón 37, MP3 y bidón:** en `Cajonera_Abrir` Cristian reacciona a la servilleta en dos líneas cortas sin recitar los seis pasos (esperas bajadas a 1,2 s); `Examinar_reproductor` lee el sticker del BAR 27; el menú meta del bidón usa *«Agarrarlo igual. Juego aventuras gráficas desde los noventa: todo sirve.»* / *«Dejarlo ahí. No voy a entrar a ver a papá abrazado a un bidón vacío.»*.
- **Localización y chistes del chofer:** Papá dice *«Nafta no le pongas»* (no «Gasolina»). En la estación se reemplazaron las referencias a Milei, Uber y OnlyFans por dos intercambios atemporales: **«¿Para quién trabajás?»** (*cínico con su propio jefe*) y **«¿Dónde está la persona que atiende acá?»** (*contabilidad creativa*: perdió un muerto camino a Darregueira y piensa decir que *«era cremación y hubo viento»*).
- **Traje roto por el piano** *(sin sangre, autor 2026-12-07 y 2026-12-13)*: Papá no lo nota por estar absorbido por la tele, pero Wipi (`Wipi: Hablar`), Frames y Jim (`Jim y Frames: Hablar`, global `JimSaludado`) y el chofer de la estación (`Chofer: Hablar`, global `ChoferSaludoEstacion`) le hacen un comentario breve la primera vez que hablan con él.
- **Cierre de opciones zombis o solapadas:** se apagan al usarse *«Pa, ¿me prestás la camioneta?»*, *«¿Eso de abajo de la pata es una bomba?»* (`JimVioBomba`), *«Jim, necesito esa bomba.»* y *«Jim, ¿me prestás la moto?»* (`JimPidioMoto`), y las dos opciones sobre la bomba nunca aparecen juntas.
- **Llamada falsa agilizada (`CasaJimExterior`):** con `NumeroEstacion` activo, `Usar` el teléfono disca **492012** en un clic (sin repetir teclado de 6 dígitos) y el interrogatorio del chofer se condensa de cuatro menús a dos (`Llamada: quién` → `Llamada: reclamo` con *«Dos mil litros de gasoil. Pedido 3421.»*) más `Llamada: final`.
- **Un solo tono de voz de Cristian:** se eliminó todo rastro de «tono oficinista» en Unity (`Intercomunicador_Hablar` justifica por qué no le reconoce la voz con la distorsión de «voz de lata» del portero roto; `Telefono publico: Usar` deja solo la voz nasal apretándose la nariz) y en el GDD.

### Revisión 2 tras auditoría externa (autor, 2026-11-30) 📗 — aplicado en Unity

- **Tachado de `ServilletaPaso1` corregido:** se sacó de los `Cutscene: OnStart` de las seis escenas de Felipe Solá y se pasó a `Wipi: se da cuenta` (`CasaPadresCristianInterior`), para que *«1. Buscá a Wipi»* recién aparezca tachado después de encontrarlo.
- **Preescucha local en el MP3 (`ReproductorMP3.cs` y `PantallaReproductor.cs`):** cuando no hay parlantes hackeados sonando en la escena, elegir un tema dentro de la pantalla del reproductor ahora lo preescucha localmente (bajando la música de fondo y a Kelin mientras el menú está abierto, y cortando la preescucha al cerrar o al disparar el rayo). Sin gesto animado nuevo de Papá (decisión del autor).
- **Claridad global en la prueba de Wipi:** ~~se conserva *«¿Quién es Charly García?» / «Dios.»*~~ ⚫ *Reemplazado ese mismo día (autor, 2026-11-30; confirmado el 2026-12-01): la prueba es «¿cuántos guitarristas hacen falta para cambiar una lamparita?» / «Cinco. Uno la cambia y los otros cuatro dicen que ellos la hubieran cambiado mejor.», que se entiende en cualquier país.* Wipi agrega *«¡Humo blanco, hermano! Listo, sos vos: acá ya nadie se acuerda de un solo músico.»*, dejando explícita la regla de la prueba para cualquier idioma.
- **Beat emocional con Papá y el defecto de Cristian (`Papá escucha el parlante`):** al recuperar la memoria con el tango, Papá pregunta *«¿Te quedás un ratito a escucharla conmigo?»* (`Papá: ¿te quedás a escuchar?`), dando opción entre quedarse unos segundos en silencio con él o escaparse enseguida con la excusa de un trámite.
- **Frames y el mate al cambiar la calza (`Calza: poner la madera`):** Frames sostiene la mesa y mete su arranque educado-explosivo (*«Sacala tranquilo, yo te sostengo la mesa.»* → *«¡EL MATE!»* → *«…Disculpá. Me puse nervioso. Ahora sí.»*).
- **Descartado de la auditoría externa (autor, 2026-11-30):** ⚫ **NO** hacer un puzzle en el Acto II de cotejar A/B en el MP3 una canción de Kelin Duma contra un ensayo viejo de La Babosa; subrayaría la conexión privada antes de tiempo y arruinaría la revelación del clímax de que Kelin es Axel (`npc_kelin_duma.md`). Tampoco se modifica el remito durante la llamada ni se tocan por ahora las notas históricas de `npc_kelin_duma.md`.
- **Cronología oficial de 6 meses y pregunta de la oficina (autor, 2026-11-30):** pasaron **6 meses** entre el Evento y la muerte/regreso de Cristian (La Babosa nació en Felipe Solá y tras el Evento Cristian se fue de administrativo a Bahía Blanca dejando a sus papás y a Wipi). En `CasaPadresCristianInterior` se cambiaron todas las menciones a *«años»* por *«meses» / «seis meses»*, y en `Papá escucha el parlante` Papá le pregunta cómo le está yendo en la oficina en Bahía (con doble sentido ácido de Cristian sobre *«matarse laburando»* y *«ganas de que me caiga un piano encima»*, sin revelarle que murió).

### Revisión del 2026-11-30 (autor) 📗 — aplicado en Unity

- **Control remoto, `Examinar`:** *«El control de la tele. Le abro la tapita de atrás: dos pilas AA. Lo único con energía en esta casa.»* Además prende `SabeControlConPilas`, igual que `Mirar`. Se fue la línea de *«querer matar a Kelin Duma con el pulgar»*.
- **Charla inicial con Wipi, más corta:** se sacaron *«¿Y no puedo ir caminando?»*, *«¿Caminando? Son kilómetros…»* y *«Tu papá tiene la camioneta…»*. Cristian es de Felipe Solá y conoce la zona, así que después de que Wipi nombra la iglesia de López Lecube dice para sí: *«López Lecube… Voy a tener que conseguir algo que me lleve.»* Sigue prendiendo `NecesitaTransporte`, que habilita la opción de la camioneta con Papá.
- **El tango es de una carrera de caballos** (que se entienda también en inglés: *a tango about a horse race*). Wipi: *«…y de un tango. Uno sobre una carrera de caballos. Se me fue el nombre.»* Opción con Papá: *«¿Te acordás de un tango sobre una carrera de caballos?»*. Cristian: *«Un tango, pa. Uno sobre una carrera de caballos.»* Papá: *«¿Una carrera de caballos? Me suena... ta-ra-rá, ta-ra... No. Se fue.»* La respuesta sigue siendo *Por una cabeza*. En `saberes.json` se agregó la palabra «carrera de caballos».
- **Lo de Jim arranca deshabilitado en el mapa del pueblo.** `Wipi: Agarrar` ya no prende `LoDeJimEnMapa`; se habilita recién con la pista de Wipi al mirar el tanque, o con la de «¿Qué hago ahora?».
- **La bomba de Jim avisa para qué sirve:** si Cristian ya sabe que la ambulancia tiene el tanque cargado (`SabeDelCombustibleAmbulancia`), `Mirar` agrega *«Una bomba con mangueras… Con esto podría sacarle el gasoil a la ambulancia sin chupar nada.»* y `Examinar` agrega *«¡Esto es lo que necesito! Una punta en el tanque de la ambulancia, la otra en el bidón, y el gasoil pasa solo. Sin chupar nada.»*
- **Primer timbre apenas termina de mirar el tanque:** ya estaba armado, pero desde que se agregó la pista de Wipi al tanque, `Tanque: Mirar` se cortaba después de llamarla y nunca llegaba al teléfono. Se arregló, y quedó probado en el seteo 2 con Wipi en pantalla y sin ella. El remito ya lo disparaba bien.
- **«Usar X con Y»:** con un objeto del inventario agarrado, al pasar sobre un hotspot o sobre otro objeto, el cartel dice *«Usar Mapa con Control remoto»*. Se activó en el Cursor Manager: *Inventory handling* = *Change cursor and Hotspot label*, con los prefijos «Usar» / «con» (y «Dar» / «a» para dar).

### Revisión del 2026-12-01 (autor) 📗 — aplicado en Unity

- **Prueba de Wipi:** queda **solo** el chiste de la lamparita (paso 8). Charly García sale del juego como prueba; si vuelve, que sea como guiño de fondo (un póster), no como el chiste.
- **La distribuidora es PampaPetrol**, ficticia (antes YPF, marca registrada real que además no se entiende afuera). Cambiado en `EstacionFelipeSola` (remito, chofer, teléfono del kiosco), en `CasaJimExterior` (la llamada: *«…PampaPetrol. Por su reclamo.»*) y en las dos imágenes del remito.


### Pistas de Wipi en tres escalones (autor, 2026-12-01) 📗

`WipiHUD_Pista` ya no da la pista de una. Por cada objetivo: 1.ª pregunta → *«¿Estás seguro, hermano?
Una pista es como un porro armado por otro: pega, pero no es lo mismo. Si insistís, preguntame otra
vez.»*; 2.ª → pista sutil con chiste; 3.ª en adelante → pista explícita (verbo y objeto). El escalón se
guarda en `WipiPistaNivel` y el objetivo en `WipiPistaTema` (el índice de la línea de la pista); si el
objetivo cambia, vuelve al primer escalón. `LoDeJimEnMapa` y `WipiMandoALoDeJim` se prenden ya con la
pista sutil de ir a lo de Jim.

### Pistas de Wipi con preguntas, saludos rotativos y usos sin sentido (autor, 2026-12-03) 📗 — aplicado en Unity

- **Pistas en dos preguntas (reemplaza los tres escalones):** «¿Qué hago ahora?» → **Wipi:** *«¿Estás seguro de que querés una pista, hermano?»* → opciones *«No puedo descifrarlo por mí mismo: tengo TDAH, y si no resuelvo la dopamina en diez segundos, paso al siguiente juego.»* (pista sutil) o *«No. Yo puedo frenar la ansiedad: voy a respirar 3-4-7 y seguir intentando.»* (Wipi: *«Eso. Inhalá, aguantá, soltá... Igual es 4-7-8, hermano. Yo lo hago con humo.»*, sin pista). Después de la sutil, la opción pasa a ser **«Dame otra pista.»** → *«¿Estás seguro? ¿Te spoileo?»* → *Sí* (pista explícita) / *No* (*«Bien ahí. Lo que uno descubre solo pega más fuerte.»*). Si cambia el objetivo, vuelve «¿Qué hago ahora?».
  - En Unity: `WipiHUD_Hablar2` calcula el objetivo (`WipiPistaTema`) y prende la opción que corresponde según `WipiPistaNivel` (0 → opción 1, 1-2 → opción 5); `WipiHUD_Pista` (opción 1) y `WipiHUD_PistaOtra` (opción 5) usan las charlas `WipiConfirmaPista` y `WipiSpoiler` del prefab del HUD con *override options*.
  - **Objetivos nuevos:** sin bidón (*«Agarrá el bidón de la vereda de tu casa…»*), frente de la iglesia (*«Usá la puerta de la iglesia.»*) y adentro (*«Mirá la partitura del atril y usá el órgano: 9, 9, 11, 13, 13… y la que tapa la cera es el 8.»*). Antes, en la iglesia Wipi decía «Usá la camioneta…».
- **Saludo distinto en cada clic a Wipi:** 23 frases de Cristian en orden fijo y en bucle (`Variable: Run sequence` con la global `WipiSaludoN`); Wipi contesta siempre *«¡All green, hermano! ¿Qué necesitás?»*, como si fuera un «hola». Varias salen del informe «Frases anécdotas» con nombres alterados (Lenny de Motor-Cabeza, Kif Richars, el tío Ossi, Van Jalen, Jimi el Zurdo, Milles Davids, el 11 de los amplificadores).
- **«Usar X con Y» sin respuesta:** antes no pasaba nada; ahora Cristian dice una de cinco frases al azar (sin repetir la anterior), en `ActionLists/Inventario_SinSentido.asset`, asignada en el Inventory Manager a *unhandled combine* y *unhandled hotspot*.

### Mapa grande desde López Lecube (autor, 2026-12-03) 📗 — aplicado en Unity

- **Volver a Felipe Solá:** en López Lecube el botón `FelipeSola` del mapa grande ahora se ve (cartel *«Ir a Felipe Solá»*). Al tocarlo: *«De vuelta a Felipe Solá.»*, la púa hace el viaje al revés (`PuaViajeVuelta`, `Visuals/Mapa/pua_viaje_felipesola.anim`), `EnLopezLecube` pasa a falso y se va al frente de la casa (`CasaPadresCristianFrente`). Desde Bahía sigue diciendo *«Son 150 kilómetros…»* (`MapaGrande_FelipeSola`).
- **La Tapera:** botón nuevo `Tapera` (cartel *«Ir a La Tapera»*), visible cuando La Tapera ya no está gris (`CamionetaConGasoil`). Al tocarlo: *«Realmente no sé dónde queda. Sé que la entrada súper ultra top secret se activa de alguna manera en la iglesia de López Lecube.»* (`MapaGrande_Tapera`).

### Iglesia exterior: bandera y cartel turístico (autor, 2026-12-03) 📗 — aplicado en Unity

- Fondo nuevo `iglesia-exterior-06-cartel-turistico-y-bandera-sin-viento.png` (bandera argentina en el mástil y cartel turístico). El «Frente sin cielo» se rehízo con la bandera tapando las nubes.
- **Bandera** (hotspot `bandera`, Mirar): *«Ahí está mi gran amor: Argentina. Rock, tango, asado, amigos y mates. Eso no lo apaga ninguna IA.»*
- **Cartel** (hotspot `cartel_referencia`): Mirar → *«Un cartel turístico. Desde acá no llego a leerlo.»* (pista de Examinar). Examinar → camina al marcador `Frente cartel` y muestra el cartel en grande (menú `ItemGrande`, `UI/ItemGrande/cartel_referencia_historica_grande.png`), sin comentario de Cristian (autor, 2026-12-03)

### Estación: cartel con QR (autor, 2026-12-03) 📗 — aplicado en Unity

- Hotspot `cartel-isaura-qr-sprite-con-pastos-y-sombra-oscura` (lo creó el autor; cartel «Cartel» / «Sign»). Mirar → *«Un cartelito con un código QR. Desde acá no se ve bien.»* Examinar → camina a `Marker cartel QR` y muestra en grande `UI/ItemGrande/cartel_isaura_qr_grande.png`, sin comentario. El sprite pasó a order 4 (con 0 quedaba detrás del fondo). Mientras el chofer vigila desde el kiosco, el trigger de zona prohibida no deja llegar a esa parte de la estación, igual que al remito.

### Exterior de lo de Jim: cartel con QR (autor, 2026-12-03) 📗 — aplicado en Unity

- Hotspot `cartel-jim-qr-sprite-con-pastos-y-sombra` (lo creó el autor; «Cartel» / «Sign»). Mirar → *«Un cartelito con un código QR. Desde acá no se ve bien.»* Examinar → camina a `Frente cartel QR` y muestra en grande `UI/ItemGrande/cartel_jim_qr_grande.png`, sin comentario. Sprite en order 1 (con 0 quedaba detrás del fondo).

### Frente de la casa de los padres: cartel con QR (autor, 2026-12-03) 📗 — aplicado en Unity

- Hotspot `cartel-casa-padres-qr-sprite-con-sombra_0` (lo creó el autor; «Cartel» / «Sign»). Mirar → *«Un cartelito con un código QR. Desde acá no se ve bien.»* Examinar → camina a `Frente cartel QR` (a la derecha del cartel) y muestra en grande `UI/ItemGrande/cartel_casa_padres_qr_grande.png`, sin comentario.
