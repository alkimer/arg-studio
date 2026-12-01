# Walkthrough · El gasoil del camioncito · v2

> ⚫ **SUPERADO (2026-12-01).** Lo vigente de este tramo es [el paso a paso](felipe_sola_gasoil_paso_a_paso.md), `gdd/DIALOGOS.md` (Unity) y `gdd/historia_macro.md`. Este archivo queda como historial.

> **Actualización del 18 de noviembre de 2026.** El autor eligió desarrollar la distracción
> telefónica y rechazó el fantasma. El [walkthrough completo consolidado](felipe_sola_gasoil_walkthrough_completo.md)
> desarrolla la casa, Jim, las pilas, la llamada y el bidón lleno. La elección del fantasma indicada
> abajo corresponde a una etapa anterior de la conversación.

> 🟡 [Revisión jugable con Jim y Frames en la vereda](gasoil_felipe_sola_v3_propuesta.md), pendiente de aprobación.

> 📗 **El autor eligió la PROPUESTA 1, "El muerto que habla" (2026-11-18).** Queda canon como
> `pz_el_muerto_que_habla`. Las propuestas 2 y 3 quedan ⚫ descartadas por esa elección (se
> conservan abajo como registro). Wipi es **él** 📗. Kelin sale por **la tele** 📗.

> 🟡 Todo es propuesta de Claude salvo lo marcado 📗. Solo diálogo **necesario** (el que da una
> pista, un objetivo o un item). Las charlas de adorno van después.
> - Debate de origen: `gdd/debates/2026-11-18_gasoil_felipe_sola.md`.
> - Auditoría de Gemini (ronda 2): `gdd/opiniones/2026-11-18_gasoil_walkthroughs_r2_gemini.md`.
>   Sus correcciones ya están aplicadas y marcadas con **[G]**.

## Punto de partida (autor, 2026-11-18)

Cristian ya entró con la llave. **Interior:** Papá Cristian sentado en el sillón, **la tele pasando Kelin
Duma** a todo volumen, Wipi en su maceta al lado.
Inventario: `item_servilleta` · `item_llaves_casa` · `item_mp3` (con su música de siempre, sin tangos).

## Cómo se mueve por el pueblo 🟡

**`esc_mapa_felipe_sola`**: pantalla de mapa (como el de Mêlée en Monkey Island 1). Se entra al salir
por la calle desde el frente. Destinos: **Casa** · **Estación** · **Lo de Jim** (propuestas 1 y 3) ·
**La Sede** (propuesta 2). Cada destino aparece cuando alguien lo nombra.

---

# TRONCO COMÚN — interior de la casa (igual en las tres)

| # | Acción | Quién dice qué (necesario) | Resultado |
|---|---|---|---|
| T1 | *(al entrar, automático)* | Tele a todo volumen: Kelin Duma. **Papá Cristian**, sin darse vuelta: "Cerrá, que entra frío." | Presenta la escena |
| T2 | **`Hablar con`** Wipi | **Wipi:** "Mirá quién volvió. El que se fue a Bahía y me dejó acá con el viejo." · **Cristian:** "La servilleta dice que sos el único que me puede ayudar." · **Wipi:** "Soy el único que no tocó el Evento, man." | Reencuentro y reproche 📗 |
| T3 | *(misma charla)* → "Necesito instrumentos" | **Wipi:** "Hay un lugar: la tapera, cerca de la iglesia de López Lecube. Vi desde acá cuando tu viejo le dio las cajas de La Babosa a Palito." · **Cristian:** "¿Cómo se entra?" · **Wipi:** "Palito dijo que la llave era un tango. Un tango de un caballo… ¿cuál era? Se me fue." | **Objetivo: averiguar qué tango** 📗 |
| T4 | *(misma charla)* | **Wipi:** "Y de acá no salís sin mí. Ya me dejaste una vez." | Planta la condición |
| T5 | Intentar salir sin Wipi | **Wipi:** "¿Otra vez, hermano? ¡Llevame!" | Bloqueo sin dead end |
| T6 | **`Coger`** Wipi | **Wipi:** "Cuidado con las hojas." | Wipi en el inventario 📗; se le habla ahí |
| T7 | **`Coger`** el control *(en el apoyabrazos)* | **Papá Cristian:** "El control no se toca." | Planta el control (propuesta 1) |
| T8 | **`Hablar con`** Papá Cristian → "¿Te acordás de un tango de un caballo?" | **Papá Cristian:** "¿Un qué?" · **Cristian:** "Un tango, papá. Gardel." · **Papá Cristian:** "Gardel… sé quién era. El tango… ¿cómo era eso?" | Papá Cristian amnésico 📗. **Objetivo: devolverle la memoria** |
| T9 | *(Wipi salta sola al cerrar la charla)* **[G]** | **Wipi:** "Lo borraron como a todos. Hay que hacerlo recordar con un tango; con otra cosa no vuelve. Me ponía tangos todas las tardes, de un pendrive… del cajón, creo." | Pista del pendrive y de la regla 📗 |
| T10 | **`Usar`** el reproductor con la tele *antes del pendrive* **[G]** | Suena rock. **Papá Cristian:** "Apagá eso, nene." | Falla sin dead end; enseña la regla |
| T11 | **`Abrir`** el cajón del aparador · **`Coger`** el pendrive | **Cristian:** "Tangos. Un montón de tangos." | `item_pendrive` 📗 |
| T12 | **`Usar`** el pendrive con el reproductor | — | Se cargan los tangos, entre ellos *Por una cabeza* 📗 |
| T13 | **`Usar`** el reproductor con la tele | Se corta Kelin. Suena un tango. Papá Cristian se queda quieto. **Papá Cristian:** "…¿Cuánto hace que no escuchaba esto?" | Papá Cristian recupera TODA la memoria: **rememorante** 📗 |
| T14 | *(automático, al terminar el tema)* | Vuelve Kelin. **Papá Cristian:** "¿Y yo escuché esta porquería todo este tiempo?" Apaga la tele y **deja el control en la mesita**. Silencio | 🟡 Libera el control (propuesta 1) |
| T15 | **`Hablar con`** Papá Cristian → "un tango de un caballo" | **Papá Cristian:** "Por una cabeza. Gardel. Un burro que pierde por una cabeza." · **Wipi:** "¡Esa! Esa dijo Palito." | **Objetivo: tocar *Por una cabeza* en el órgano de López Lecube** 📗 |
| T16 | **`Hablar con`** Papá Cristian → "Necesito ir a López Lecube" | **Papá Cristian:** "Llevate el camioncito. Pero no tiene una gota de gasoil. Y plata no tengo. **Bidón hay en la caja térmica.**" **[G]** | `item_llaves_camioncito`. **Objetivo: conseguir gasoil.** Se habilita "Quiero gasoil" en la estación |
| T17 | Frente · **`Usar`** llaves con el camioncito *(opcional)* | **Cristian:** "Tenía razón el viejo." | Confirma el objetivo |
| T18 | Frente · **`Abrir`** la caja térmica · **`Coger`** el bidón | **Cristian:** "Vacío. Y con olor a pescado." | `item_bidon` (vacío). **El bidón sale de acá en las tres propuestas** **[G]** |

**Fuera de orden (tronco):**
- Si agarra el bidón antes de T16: *"Un bidón vacío. Por las dudas me lo llevo."*
- Si va a la estación antes de T16, el chofer solo tiene su charla de presentación (*"Se me perdió un muerto"*), que planta el tema temprano. La opción "Quiero gasoil" aparece recién después de T16. **[G]**

---

# PROPUESTA 1 · "El muerto que habla" 📗 *(elegida por el autor, 2026-11-18)*

**Regla:** la estación **no tiene gasoil**. El único que queda en el pueblo está en el tanque de la
ambulancia. No hace falta plata.

| # | Dónde | Acción | Quién dice qué (necesario) | Resultado |
|---|---|---|---|---|
| 1.1 | Estación | **`Mirar`** el surtidor | Cartel: **"SIN GASOIL"** | Planta el problema |
| 1.2 | Estación | **`Hablar con`** el chofer → "Quiero gasoil" | **Chofer:** "No hay. El último se lo cargué a la ambulancia. Nafta hay." | **El gasoil está en la ambulancia** |
| 1.3 | *(misma charla)* → "Dame nafta" | **Wipi:** "Hermano, el viejo dijo gasoil. Con nafta lo fundís." | Gag, sin dead end |
| 1.4 | Estación | **`Usar`** el bidón con el tanque de la ambulancia | **Cristian:** "Tendría que chupar la manguera. Ni loco. Ya estuve muerto una vez hoy." · **Wipi** (salta sola): "Jim compra cualquier cosa por internet, man. Algo que chupe va a tener." | **Objetivo: algo que chupe.** Aparece **Lo de Jim** en el mapa |
| 1.5 | Lo de Jim | **`Hablar con`** Jim → "¿Tenés una bomba, una manguera?" | **Jim:** "Algo tengo." Revuelve las cajas. "Una bomba de pecera a pilas. No tengo pecera. Estaba en oferta. Pilas no tiene." **Wipi:** "El control de tu viejo, man. Ya no mira más la tele." **[G]** | `item_bomba_pecera` (sin pilas). Pista de las pilas |
| 1.6 | Casa | **`Coger`** el control de la mesita | **Papá Cristian:** "Llevátelo. No la prendo más." | `item_control_remoto` |
| 1.7 | Inventario | **`Abrir`** el control | — | `item_pilas` |
| 1.8 | Inventario | **`Usar`** las pilas con la bomba | *bzzzz* | Bomba con pilas |
| 1.9 | Inventario | **`Usar`** la bomba con el bidón **[G]** | — | `item_bidon_con_bomba` |
| 1.10 | Estación | **`Usar`** el bidón con bomba con el tanque | **Chofer** (desde la casilla): "¡Eh! ¿Qué hacés con mi ambulancia? ¡Bastante tengo con que se me escapó el muerto de atrás!" Cristian se aleja. **Wipi** (salta sola): "¿Escuchaste, man? Cree que el muerto anda suelto. Poneme contra la puerta de atrás y le hago el fantasma." **[G]** | **Objetivo: asustarlo con Wipi**. *(Se cae el árbol de "describirte a vos mismo": no cambiaba el estado)* **[G]** |
| 1.11 | Estación | **`Usar`** Wipi con la puerta trasera de la ambulancia | Wipi queda escondido. **Wipi:** "Chofeeer… me dejaste sin frazada, man…" (se olvida) "…¿qué estaba diciendo?" · **Chofer:** "¿Juan Pérez era jamaiquino?" Sale de la casilla, **abre la puerta de atrás y se mete a revisar** | Casilla vacía; el tanque queda fuera de su vista |
| 1.12 | Estación | **`Usar`** el bidón con bomba con el tanque | — | `item_bidon` **lleno** (la bomba queda adentro) |
| 1.13 | Estación | **`Coger`** Wipi | **Chofer** (saliendo): "Nada. Se me escapó otra vez." | Wipi al inventario |
| 1.14 | Frente | **`Usar`** el bidón con el camioncito · **`Usar`** las llaves | Arranca | **Video del mapa** a López Lecube |

**Fuera de orden:**
- **Si usa a Wipi con la puerta antes de tener el bidón con bomba (1.9).** **Wipi:** "Pará, man. Primero conseguí con qué chupar; no hago el show al pedo." **[G]**
- **Si agarra el control después de T14 pero antes de lo de Jim**, se puede. Cuando Jim le da la bomba, ya tiene las pilas y la pista de Wipi de 1.5 no se dice.
- **Si usa el bidón vacío solo con el tanque** después de tener la bomba: *"Primero le pongo la bomba al bidón."*

**Necesitás:**
- **Personajes:**
  - chofer ✔ (sprite en la estación; nueva animación: entra y sale por la puerta trasera);
  - Wipi y Papá Cristian ✔;
  - **Jim**: sprite nuevo, quieto entre cajas.
- **Escenarios:** interior ✔ · frente ✔ · estación ✔ (le falta el cartel "SIN GASOIL") · **Lo de Jim** (nuevo) · **mapa** (nuevo).
- **Items nuevos:**
  - `item_bomba_pecera`;
  - `item_control_remoto`;
  - `item_pilas`;
  - `item_bidon_con_bomba`;
  - el bidón con dos estados: vacío y lleno.
- **Hotspots:**
  - en la estación: surtidor con cartel, tanque de la ambulancia, puerta trasera de la ambulancia, casilla;
  - en la casa: caja térmica, mesita con el control;
  - en lo de Jim: las cajas.
- **Variables de AC:**
  - `papa_cristian_rememorante`;
  - `tele_apagada`;
  - `necesita_gasoil`;
  - `chofer_grito` (habilita usar a Wipi con la puerta).

---

# ⚫ PROPUESTA 2 · "La libreta de fiado" — descartada (el autor eligió la 1)

**Regla:** la estación **tiene gasoil**, pero el chofer no fía. Se paga con la deuda que él tiene en
el Negocio de Nancy.

| # | Dónde | Acción | Quién dice qué (necesario) | Resultado |
|---|---|---|---|---|
| 2.1 | Estación | **`Dar`** el bidón al chofer | **Chofer:** "Son veinte litros. ¿Plata?" · **Cristian:** "Fiame." · **Chofer:** "No fío. Bastante con lo que me fían a mí: el almacén, la carnicería, medio pueblo." | **Objetivo: plata.** Planta la deuda |
| 2.2 | Casa | **`Hablar con`** Papá Cristian → "¿El chofer de la ambulancia?" *(aparece después de 2.1)* **[G]** | **Papá Cristian:** "¿Ese? Le debe a tu madre más que el Estado. Está todo en la libreta del fiado. Tu madre la lleva en la cartera. Y la cartera… vaya a saber. Siempre la deja en algún lado." · **Wipi** (salta sola): "Ayer vino a buscarla. Dijo 'la habré dejado en el club'." **[G]** | **Objetivo: la libreta.** Aparece **La Sede** en el mapa |
| 2.3 | La Sede | **`Mirar`** atrás de la barra | **Cristian:** "La cartera de mi vieja. Con el llavero del caballito, igual al mío." | Planta el llavero |
| 2.4 | La Sede | **`Hablar con`** El Cabeza → "Esa cartera es de mi vieja" | **El Cabeza:** "Ya sé quién sos. Pero te fuiste hace mil años. A la seño se la doy en mano… salvo que me muestres que seguís entrando a esa casa." **[G]** | La pista apunta a las llaves |
| 2.5 | La Sede | **`Dar`** las llaves de la casa a El Cabeza | **El Cabeza:** "El caballito de los Gutiérrez… Tomá. Decile que me debe dos cafés." | `item_cartera_nancy`; las llaves vuelven |
| 2.6 | Inventario | **`Abrir`** la cartera | **Cristian:** "Plata no hay. Lentes, caramelos… y la libreta." | `item_libreta_fiado` |
| 2.7 | Estación | **`Dar`** la libreta al chofer | **Chofer:** "…¿Esto debo?" · **Cristian:** "Llename el bidón y te tacho veinte litros." · **Chofer:** "¿Y tu vieja?" · **Wipi:** "Es colgada, man. Ni se va a enterar." | `item_bidon` **lleno** |
| 2.8 | Frente | **`Usar`** el bidón con el camioncito · **`Usar`** las llaves | — | Video del mapa |

**Fuera de orden:**
- **La opción de 2.2 sobre el chofer** aparece recién después de 2.1 (variable `chofer_no_fia`). **[G]**
- **`Mirar` las llaves de la casa**, en cualquier momento: *"Las llaves de casa, con el llavero del caballito."* Así el llavero queda plantado desde el principio. **[G]**

**Necesitás:**
- **Personajes:**
  - chofer ✔;
  - **El Cabeza** (ficha ✔, sprite nuevo atrás de la barra);
  - **parroquianos** de fondo (opcionales);
  - Nancy **no aparece**.
- **Escenarios:** **La Sede** (nuevo en Unity) · mapa.
- **Items nuevos:** `item_cartera_nancy`, `item_libreta_fiado`. Además, la descripción del llavero en `item_llaves_casa`.
- **Hotspots:** barra, cartera atrás de la barra.
- **Debilidad que señaló Gemini:** casi todo es `Dar` y `Hablar con`. Es costumbrista y barata, pero tiene poco ingenio mecánico para una demo, y Wipi queda como un GPS.

---

# ⚫ PROPUESTA 3 · "Flato y la piedra que no es de acá" — descartada (el autor eligió la 1)

**Regla:** la estación **tiene gasoil**, pero el surtidor **se habilita desde la casilla** y el chofer
no se mueve de ahí.

| # | Dónde | Acción | Quién dice qué (necesario) | Resultado |
|---|---|---|---|---|
| 3.1 | Estación | **`Hablar con`** el chofer → "Quiero gasoil" | **Chofer:** "Contado. El surtidor lo habilito yo desde acá." · **Cristian:** "No tengo un mango." **[G]** · **Chofer:** "Entonces nada." | **Objetivo: sacarlo de la casilla** |
| 3.2 | *(misma charla)* | **Chofer:** "Se me perdió un muerto. No les miro la cara: algunos te miran raro, como si no fueran de acá. Y acá no viene nadie a charlar." | Planta: cree en cosas raras y está solo |
| 3.3 | Estación | **`Coger`** la piedra negra al lado del surtidor **[G]** | **Cristian:** "Escoria. O carbón. Qué sé yo." | `item_piedra_rara` |
| 3.4 | Estación | *(Wipi salta sola al salir)* | **Wipi:** "'No son de acá'… Eso es para Flato, hermano. Está siempre en lo de Jim." | Aparece **Lo de Jim** en el mapa |
| 3.5 | Lo de Jim | *(al entrar)* | Jim, Frames, Flato y Tatuana tomando mate | Presenta el lugar 📗 |
| 3.6 | Lo de Jim | **`Hablar con`** Flato → "El de la estación dice que los muertos lo miran raro" | **Flato:** "Reptilianos. No parpadean." | Flato se engancha, pero no se mueve |
| 3.7 | Lo de Jim | **`Dar`** la piedra a Flato | **Flato** (geólogo 📗): "¡Corteza de meteorito! ¿Dónde estaba?" · **Cristian:** "Al lado del surtidor. Y el de la estación ve cosas raras." · **Flato:** "Un impacto y un testigo. Vamos." Sale | Flato va a la estación |
| 3.8 | Estación | *(automático)* | Flato le muestra la piedra al chofer. **Chofer:** "¿Del espacio? ¿Al lado de mi surtidor?" Se van los dos atrás del galpón a buscar más y **se quedan ahí charlando el resto del capítulo** **[G]** | Casilla vacía, sin dead end |
| 3.9 | Estación | **`Abrir`** la puerta de la casilla · **`Tirar`** de la palanca del surtidor | — | Surtidor habilitado |
| 3.10 | Estación | **`Usar`** el bidón con el surtidor | — | `item_bidon` **lleno** |
| 3.11 | Frente | **`Usar`** el bidón con el camioncito · **`Usar`** las llaves | — | Video del mapa |

*(Se cae el bidón de la desmalezadora que había que enjuagar: Gemini lo marcó como relleno.)* **[G]**

**Necesitás:**
- **Personajes:**
  - chofer ✔;
  - **Flato**: sprite y walk cycle; aparece en dos escenarios;
  - **Jim**, **Frames** y **Tatuana** de fondo (Tatuana está propuesta, sin ficha).
- **Escenarios:** **Lo de Jim** · mapa · estación con la zona atrás del galpón.
- **Items nuevos:** `item_piedra_rara`.
- **Hotspots:** piedra junto al surtidor, puerta de la casilla, palanca del surtidor.
- **Debilidad:** es la más cara (cuatro personajes nuevos y una caminata) y el remate, tirar de una palanca, tiene menos gracia.

---

## Ranking (Claude y Gemini coinciden)

| | Propuesta | Por qué | Costo |
|---|---|---|---|
| 🥇 | **1 · El muerto que habla** | Mezcla inventario, diálogo y puesta en escena. Wipi activo. Paga la memoria de Papá Cristian con un segundo destrabe (la tele apagada). Remata la morgue (el muerto perdido sos vos) | Medio-bajo: Jim + Lo de Jim + mapa + 4 items |
| 🥈 | **2 · La libreta de fiado** | La más costumbrista y deducible | Bajo: El Cabeza + La Sede + mapa + 2 items. Tiene poco ingenio mecánico |
| 🥉 | **3 · Flato y la piedra** | Le da rol a Flato | Alto: 4 personajes y un walk cycle |
