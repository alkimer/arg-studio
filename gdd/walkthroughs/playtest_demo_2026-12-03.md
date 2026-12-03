# Playtest de la demo — de la morgue al fin de la demo (2026-12-03)

> 🟡 **Registro de prueba, no canon.** Claude jugó la demo en Unity (Play mode, manejado por `unity-cli`)
> desde la escena `Morgue` hasta la pantalla `FinDemo` de la iglesia de López Lecube, siguiendo el camino
> feliz con todos los `Mirar`/`Examinar` de cada escena y las opciones de diálogo. Las frases citadas son
> las que salieron en pantalla (idioma español).
>
> **Resultado:** la demo se termina de punta a punta. **No encontré dead ends.** Sí hay problemas de
> lógica, textos y gráficos, listados abajo por gravedad.
>
> **Qué no se probó:** la intro y el BAR 27; las ramas equivocadas (rock en el parlante, respuestas
> erróneas en la llamada, «Mejor corto»); guardar/cargar partida; el juego en inglés.

---

## 1. El camino feliz, tal como se jugó

### Morgue
1. `Examinar` la ficha de la camilla propia → «PB : #37». `Examinar` la ficha de la camilla de al lado (DNI 28372505).
2. `Examinar` la planilla de traslados → el traslado de **hoy** es el 28372505 a Felipe Solá.
3. `Usar` la cajonera → número **37** → MP3, billetera, mapa, servilleta del BAR 27 («Paso uno: ir a Felipe Solá y hablar con Wipi»).
4. `Usar` la ficha de al lado y `Usar` la propia → las dos al inventario. `Usar` la ficha de Pérez con la camilla.
5. `Usar` el intercomunicador → HABLAR → «¿Cómo que no ve nunca a nadie?» (explica plataforma, chip, luz y READY). Eso habilita `Empujar` la camilla.
6. `Empujar` la camilla → plataforma, luz verde. Intercomunicador → **READY** → video → **estación de Felipe Solá**.

### Felipe Solá
7. Estación: «al pueblo» → mapa → **casa de los papás**.
8. Frente: `Agarrar` el bidón (opción «Agarrarlo igual»). `Usar` la puerta.
9. Living: `Hablar` con Wipi (prueba de la lamparita, La Tapera, López Lecube, el tango de la carrera de caballos). `Agarrar` a Wipi → pasa al HUD.
10. `Mirar` el control (pilas AA). `Hablar` con Papá → tango (no se acuerda), control (no lo presta), camioneta (Kelin).
11. `Usar` el cajón del mueble → pendrive. `Usar` pendrive con MP3 → tangos cargados.
12. MP3 → Tangos → rayo al parlante → Papá recupera la memoria, Cristian apaga la tele → «Dale, pa. Un ratito.»
13. `Hablar` con Papá → «Por una cabeza. Gardel.» → **camioneta prestada** (objetivo: gasoil). `Agarrar` el control → `Usar` el control → pilas AA.
14. Estación: chofer (`Hablar`, todas las opciones). `Examinar` el remito → pedido 3421, tel. 492012. `Mirar` el tanque de la ambulancia → Wipi manda a **lo de Jim** (se habilita en el mapa).
15. Lo de Jim: `Hablar` con Jim y Frames → «Jim, necesito esa bomba» → pide calza. Pasillo: `Agarrar` el trozo de madera. Taller: madera en la pata → **bomba**.
16. Pilas + bomba → bomba con pilas. Bomba + bidón → bidón con bomba.
17. Vereda: `Usar` el teléfono → 492012 → «…PampaPetrol» → «Dos mil litros de gasoil. Pedido 3421» → «Le paso con Despacho» (Wipi atiende).
18. Estación (chofer adentro): bidón con bomba en el tanque → **bidón con gasoil**.
19. Frente: bidón con gasoil en la camioneta. `Usar` la camioneta → **bloquea sin Wipi** (bien). Lo de Jim: `Agarrar` a Wipi del teléfono. `Usar` la camioneta → **López Lecube**.

### López Lecube
20. Exterior: `Mirar` todo, `Examinar` el cartel. `Usar` la puerta.
21. Interior: `Examinar` la partitura («Por una cabeza», final tapado con cera). `Usar` el órgano → **9 9 11 13 13 8** → se abre el arco ciego → **FIN DE LA DEMO**.

---

## 2. Lógica y pistas 🔴

| # | Dónde | Problema | Sugerencia |
|---|---|---|---|
| L1 | Iglesia, órgano | La última nota (el **8**) está tapada por la cera y no hay pista que la deduzca: sale por **prueba y error** (24 teclas) o con el spoiler de Wipi. Ya figura como 🔴 pendiente en la sección 12 de `historia_macro.md`. | Plantar el 8 en algo observable (MP3, otro libro, Papá tarareando). |
| L2 | Iglesia, `Examinar` órgano | «Es de fuelle: para que suene, **hay que darle al pedal con el pie**.» El minijuego vigente **no tiene pedal** (decisión 2026-12-02). Manda al jugador a buscar un pedal que no existe. `Usar` órgano también dice «Un poco de aire al fuelle». | Sacar lo del pedal de las dos frases. |
| L3 | Estación, chofer «¿Dónde está la persona que atiende acá?» | El chofer dice que tiene que explicar «en **Darregueira**» que perdió al muerto, pero la planilla de la morgue manda el traslado de hoy a **Felipe Solá**. | Unificar destino. |
| L4 | Morgue, plataforma | Con la camilla **vacía** la luz se pone verde. El chofer había explicado que el detector «siente el peso» y que READY va «con el cuerpo». Funciona porque el video acuesta a Cristian, pero contradice la explicación. | Que la luz cambie con Cristian acostado, o que el chofer no hable de peso. |
| L5 | Living, Papá | Con la tele **ya apagada**, la opción de salida sigue diciendo «Nada, pa. **Seguí mirando.**» (y Papá: «Mm.»). | Opción alternativa cuando `TeleApagada`. |
| L6 | Estación, `Mirar` ambulancia / chofer | «La ambulancia que **me llevó a la morgue**. La última vez viajé atrás, acostado» y «El que me llevó a la morgue»: Cristian acaba de llegar **desde** la morgue en esa ambulancia. | «…la que me trajo de la morgue». |
| L7 | Estación, primera visita | `Mirar` el tanque antes de que Papá preste la camioneta ya habla de sacarle gasoil con una manguera y prende `SabeDelCombustibleAmbulancia`, cuando Cristian todavía no tiene por qué querer gasoil. `Examinar` ambulancia también («lleno, seguro»). | Frase neutra mientras no `PapaPrestoCamioncito`. |
| L8 | Pasillo de Jim, madera | Después de que Jim pide algo que calce, `Agarrar` la madera dice «Me lo llevo. **Nunca se sabe.**» Y nada apunta al pasillo antes: la reja solo menciona olor a mate. | Si `JimPidioCalza`: «Del alto de la bomba… esto calza». Una pista que mande al pasillo (Jim/Frames: «en el fondo hay recortes de madera»). |
| L9 | Living, control | «Estas pilas me van a servir» sale sin motivo; recién después la bomba revela que le faltan dos AA. Es tolerable (aventura gráfica), pero queda flojo. | Opcional. |
| L10 | Wipi HUD | Saludo: «Wipi, si el cannabis da hambre, ¿por qué no sos gordo?» → Wipi contesta «¡All green, hermano! ¿Qué necesitás?», sin responder la pregunta. | Respuesta a la pregunta, o saludo que no pregunte. |
| L11 | Paso a paso | `felipe_sola_gasoil_paso_a_paso.md` quedó viejo: la calza ya **no es la billetera** sino la madera del pasillo (la billetera ahora se rechaza: «Necesitaría algo del tamaño justo»), y lo de Jim **no** se habilita al agarrar a Wipi sino al `Mirar` el tanque (o con la pista de Wipi). La billetera queda sin uso en la demo. | Actualizar el paso a paso. |

**Comprobado sin problema:** no se puede ir a López Lecube dejando a Wipi en el teléfono; READY sin camilla o con la ficha equivocada tiene su respuesta; la billetera y el control no calzan la mesa; la pista de Wipi en la iglesia escala de «mirá el libro» a la respuesta completa.

## 3. Textos e idioma 🟠

| # | Dónde | Problema |
|---|---|---|
| T1 | Frente, `Mirar` rueda | Sale en **inglés** con el juego en español: «♪ Watching the wheels... ♪ Sorry, Lennon: these ones haven't gone round in years.» La línea 1163 tiene el texto inglés en los dos idiomas. |
| T2 | Morgue, ficha propia | «Name: Cristian Gutierrez , ID 32.535.662 PB : #37» — mezcla inglés y espacios sueltos. |
| T3 | Morgue, ficha de al lado | El papel dice **Juan** Perez, pero el ítem y el hotspot se llaman «Ficha camilla **Jose** Perez». Además: «un  número Id :  28372505», «no sé **que** será eso..». |
| T4 | Morgue | «Esto puede servirme..» (doble punto), la misma frase para las dos fichas. |
| T5 | Etiquetas de hotspot | Se ve el nombre interno: «ficha-camilla-derecha-cristian-gutierrez», «intercomunicador» en minúscula, «puerta estacion» (hotspot duplicado de «Puerta de la oficina» en la estación). |
| T6 | Living, Papá | Argentinismos en una escena con voseo neutro: «**Che**, hijo», «Me mato **laburando**», «**Bárbaro**», «**nene**». (A Wipi ya se le sacó el «Che».) |
| T7 | Estación, chofer | «Ese es para el traslado. Si aparece **el que traslado**.» → «el que trasladaba». |
| T8 | Iglesia, cartel | «que hoy **hoy** se alza como Patrimonio…». |
| T9 | Estación, `Examinar` cartel QR | Responde «Mejor no. Creo que el chofer está dentro de ese kiosco…», la frase genérica de acercarse. |
| T10 | MP3 | El pendrive dice «Ochenta tangos» y el aparato muestra «Tangos (1)». El tema se llama «CARLOS GARDEL – tango» (no «Por una cabeza»). Hay una carpeta «[MGO]» con un archivo «[mgo] - ¿ (2001) [full album]» y otro «… (Official Audio)»: nombres de archivo que ve el jugador. |
| T11 | Lo de Jim | «Vivís a quinientos kilómetros del mar»: Felipe Solá está a unos 200 km de la costa (las locaciones son reales). |
| T12 | Estación, al llenar el bidón | «Ida y vuelta en ambulancia. La segunda parte la hago en bidón.» — no se entiende. |
| T13 | Morgue, chofer opción 3 | «¿Y usted adónde va?» es la única opción sin la frase de Cristian antes de la respuesta. |

## 4. Gráficos y técnica 🟡

| # | Dónde | Problema |
|---|---|---|
| G1 | Living | **Mancha magenta** en el piso, debajo de la maceta de Wipi (material/shader faltante; desaparece cuando Wipi pasa al HUD). |
| G2 | Taller de Jim | **Rectángulo magenta** grande debajo de la mesa del mate (misma causa: la sombra). |
| G3 | Taller de Jim | Wipi del HUD (abajo a la derecha) tapa al perro **Ray**, que es un hotspot. Verificar si se puede clickear. |
| G4 | Mapa de Felipe Solá | El amplificador del HUD tapa el título «FELIPE SOLÁ MAP» y la púa tapa parte de «Estación de servicio». |
| G5 | Fin de la demo | Con `FinDemo` en pantalla el juego queda en estado **Normal** con la barra `InGame` prendida: se puede seguir jugando detrás del cartel. |
| G6 | Morgue | `Usar` la ficha de la camilla propia tiene la acción del jugador en **DoNothing**: la agarra a distancia sin caminar. `Examinar` la planilla abre la hoja mientras Cristian todavía camina (WalkTo sin marker). |
| G7 | Morgue → estación | Al tocar READY: «Could not save Camilla derecha (grupo)'s parent since it has no Constant ID» (riesgo al guardar). Sin frase de transición al llegar a la estación (es `pz_escapar_de_la_ambulancia`, ya pendiente). |
| G8 | Varias | Avisos de consola: Input Actions faltantes (`ToggleCursor`, `CycleHotspots*`, `EndConversation`); «Cannot properly set Vertical constraint for GameCamera2D 'NavCam'» en el living; «The sprite child of 'Papá' is not positioned at (0,0,0)»; «Ended asset Mapa_doble_click, but ActiveList data is retained». |
| G9 | Inventario | La «Ficha camilla Cristian Gutierrez» viaja toda la demo sin uso. |
| G10 | Todas | El botón **Debug** sigue visible (ya anotado: sacarlo antes de publicar). |

---

## 5. Qué se hizo con cada punto (2026-12-03, decisiones del autor)

| # | Decisión | Qué quedó en Unity |
|---|---|---|
| L1 | **Se mantiene** (el 8 sale probando o con Wipi). | Sin cambios. |
| L2 | Que no hable de un pedal. | `Examinar` órgano: «Es de fuelle. Viejo, pero parece que todavía respira.» (línea 1070). `Usar` ya no nombraba el pedal. |
| L3 | Arreglar al chofer. | «…no sé cómo voy a explicar **en la morgue** que tengo el remito del muerto pero no tengo al muerto.» (200). |
| L4 | Arreglar la luz. | El detector **detecta la camilla y lee el chip** (no el peso): líneas 122 y 125 del chofer, 115 de Cristian («Rojo. La camilla está arriba…») y 957 del READY equivocado. El «con el cuerpo» queda como regla del chofer; Cristian se acuesta después de tocar READY (el video). |
| L5 | «Seguí escuchando música real» con la tele apagada. | `Papá: Hablar` → si `TeleApagada`, *Dialogue: Rename option* → «Nada, pa. Seguí escuchando música real.» (línea nueva 1179). Probado en Play. |
| L6 | «…que me trajo de la morgue». | `Mirar` ambulancia: «La ambulancia que me trajo de la morgue. Viajé atrás, acostado, haciéndome el muerto.» (251); chofer: «El que me trajo de la morgue.» (256). |
| L7 | No hablar de sacar gasoil antes de tiempo. | `Tanque: Mirar` empieza con `PapaPrestoCamioncito`: si no, «El tanque de combustible de la ambulancia. Ese chofer la cuida más que a los pasajeros.» (línea nueva 1178) y no prende `SabeDelCombustibleAmbulancia` ni la pista de Wipi. Probado en Play las dos ramas. |
| L8 | «Esto me va a servir.» | `Agarrar` la madera (979). |
| L11 | Paso a paso arreglado. | `felipe_sola_gasoil_paso_a_paso.md`: revisión del 2026-12-03 arriba y pasos 11, 15, 16, 24, 28 y 35. |
| T1 | **Se mantiene en inglés.** | Sin cambios. |
| T2–T4 | Juan Pérez y erratas. | Fichas: «Tiene un nombre, Juan Pérez, un número de documento, 28372505, y «PB»… Ni idea de qué será eso.» (130/154) y «Nombre: Cristian Gutiérrez. DNI 32.535.662. PB: #37.» (131); «Esto puede servirme.» (164/165). Ítem interno `Ficha camilla Juan Perez`, hotspot `ficha-camilla-izquierda-juan-perez` (el nombre visible ya era «Ficha de camilla: Juan Pérez»). |
| T5 | Sin nombres internos. | Hotspots con nombre visible: Cajonera, Intercomunicador, Ficha (la propia) y Puerta de la estación. Revisados todos los hotspots e ítems de las 10 escenas. |
| T6 | Papá sin argentinismos. | «Hijo… ¿y a vos cómo te está yendo…?», «Muy bien, pa. Me mato trabajando.», «unas ganas enormes…», «Qué humor tenés, hijo.» (403–406). |
| T7, T8, T11 | Erratas. | «Si aparece el que trasladaba.» (240); el «hoy» repetido se borró de la imagen `UI/ItemGrande/cartel_referencia_historica_grande.png`; «vivís a doscientos kilómetros del mar» (573). |
| G1, G2 | Arreglar sombras. | Causa: los renderers de `SombrasPersonaje` guardados en la escena traían casilleros de material de más, vacíos (el material es `DontSave`), y Unity redibujaba la malla con cada uno en magenta. `SombrasPersonaje.Obtener` ahora asigna `sharedMaterials = { mat }`. Verificado en Play en lo de Jim y en el living. |
| G3 | Ya lo arregló el autor. | — |
| G5 | Después del cartel no se juega más. | Menú `FinDemo` con *Pause game when enabled*: estado `Paused`, barra de verbos y Wipi ocultos. Probado en Play. |

**Quedan sin tocar** (no entraron en el pedido): T9 (respuesta del cartel QR de la estación), T10 (nombres de archivo del MP3), T12 («La segunda parte la hago en bidón»), T13, L9, L10, G4, G6–G10.
