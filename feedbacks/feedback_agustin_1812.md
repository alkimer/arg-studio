# Feedback de Agustín sobre la demo (2026-12-18)

> Cada punto se revisó contra las escenas y los ActionLists de Unity
> (`~/UnityProjects/ARG2026/Assets/ARG2026`), `gdd/DIALOGOS.md` y el playtest anterior
> (`gdd/walkthroughs/playtest_demo_2026-12-03.md`).
>
> ✅ **Aplicado el 2026-12-18** a pedido del autor, salvo el punto 8. Para el punto 10 el autor eligió que el clic
> en un ítem abra la rueda de verbos. Ver **Qué se hizo** al final; las secciones de análisis quedan como estaban.
>
> Agustín jugó la build de la demo (morgue → Felipe Solá → López Lecube). Comentario general: «Bastante
> entretenida y muy bien logrado todo».

## Resumen

| # | Punto | ¿Es real? | Gravedad | Esfuerzo |
|---|---|---|---|---|
| 1 | La ficha de Juan Pérez se «transforma» en la de Cristian al pegarla en la camilla | ✅ Sí: el dibujo de la camilla es siempre la ficha de Cristian | 🔴 Alta (rompe el puzzle central de la morgue) | Bajo |
| 2 | No se puede volver a leer el número PB de la ficha de Cristian | 🟠 A medias: se puede, con clic derecho en el inventario, pero nadie lo descubre (ver 10) | 🟠 Media | Bajo |
| 3 | Cristian sigue diciendo que no sabe qué es el PB después de abrir el cajón | ✅ Sí | 🟡 Baja | Bajo |
| 4 | Después de hackear un parlante sigue diciendo «música de plástico» | ✅ Sí, en la morgue y en el pasillo de Jim | 🟠 Media | Medio |
| 5 | A veces Cristian dice la opción elegida y a veces el otro contesta directo | ✅ Sí, en 5 opciones | 🟡 Baja | Bajo |
| 6 | Opciones que suponen cosas que el jugador todavía no sabe (el chofer atiende la estación) | ✅ Sí | 🟠 Media | Bajo |
| 7 | El mapa de Felipe Solá aparece corrido, con franjas negras, al salir de lo de Jim | ✅ Sí, causa encontrada | 🟠 Media | Bajo |
| 8 | La morgue tiene otra relación de aspecto que el resto | ❓ No se confirma en los archivos | — | Falta una captura |
| 9 | El amplificador del HUD tapa el título del mapa | ✅ Sí (era el G4 del playtest del 03/12, sin resolver) | 🟡 Baja | Bajo |
| 10 | No se descubre que el clic derecho examina los objetos del inventario | ✅ Sí, problema de diseño | 🔴 Alta (frenó media hora al tester) | Bajo |

**Orden sugerido para arreglar:** 1 y 10 (los dos frenan al jugador), 7, 6, 4, 2 y 3 (van juntos con
la ficha), 5, 9. El 8 queda esperando una captura.

---

## 1. La ficha de Juan Pérez se «transforma» en la de Cristian

**Qué dice:** al pegar la ficha de Juan Pérez en la camilla de Cristian, se convierte en la ficha de
Cristian.

**¿Es real?** ✅ **Sí.** La lógica está bien: `FichaEnCamilla` pasa a 1, `Examinar` lee «Tiene un
nombre, Juan Pérez…» y READY la acepta. **El problema es lo que se ve.** El objeto
`ficha-camilla-derecha-cristian-gutierrez` de la morgue tiene un solo sprite,
`ficha-camilla-derecha-cristian-gutierrez.png` («Name: Cristian Gutierrez / ID: 32.535.662 / PB: #37»).
`Camilla derecha: poner ficha 1` solo lo vuelve a mostrar y nunca cambia la imagen, así que en la camilla
se sigue viendo la ficha de Cristian.

Hay además una confusión del caso «cambiazo»: si el jugador pega la ficha de Juan sin haber sacado
antes la de Cristian, la de Juan desaparece del inventario y aparece la de Cristian. Está pensado así
(«Cambiazo: Juan Pérez a la camilla, y Cristian Gutiérrez al bolsillo»), pero sumado al sprite equivocado
parece que el objeto se transformó.

**Cómo se corrige:**
- Duplicar el objeto de la ficha de la camilla derecha: un hijo con el sprite de Cristian y otro con el
  de Juan (`ficha-camilla-izquierda-jose-perez.png`). En `poner ficha 1` (las dos ramas, la del cambiazo
  y la de camilla vacía) prender el de Juan y apagar el de Cristian. En `Ficha Cristian Gutierrez: Use`
  apagar los dos. Todo con *Object: Visibility* de AC, sin scripts.
- Sumar un `Remember Visibility` a los dos hijos para que se guarde en la partida.
- Probar en Play los tres casos: camilla vacía → Juan, cambiazo, y volver a despegarla.

**Hallazgo extra:** el dibujo de la ficha de Juan dice **«Name: Jose Perez»**, y el texto, el ítem y el
hotspot dicen **Juan Pérez** (el cambio de nombre del 03/12 no llegó a la imagen). Hay que regenerar o
retocar `ficha-camilla-izquierda-jose-perez.png` (y su ícono de inventario) con «Juan Perez». Ya que se
retoca, conviene poner los rótulos en castellano («Nombre / DNI / PB») para que coincidan con el texto
de Cristian. Era parte del T2 del playtest anterior.

## 2. No se puede volver a leer el número PB de la ficha de Cristian

**Qué dice:** el número PB que lleva al cajón no se puede volver a consultar.

**¿Es real?** 🟠 **A medias.** Se puede: con **clic derecho** sobre la ficha en el inventario,
`Examinar_ficha-camilla-derecha-cristian-gutierrez` la abre en grande (menú ItemGrande) y se lee
«PB: #37». Pero:
- el tester no sabía que el clic derecho existe (punto 10), y
- la frase de Cristian al examinarla («Mi ficha de la morgue. Con mi nombre y todo. Por un rato fui un
  muerto prolijo.») no nombra el número, así que no lo refuerza.

Antes de despegarla, la ficha sí se lee en la camilla con `Examinar`. Una vez en el bolsillo, solo
queda el inventario.

**Cómo se corrige:**
- Lo principal es el punto 10: que se sepa que el clic derecho examina.
- Que la frase de examinar en el inventario mencione el número: «Mi ficha de la morgue. PB: #37… »
  (con la variante del punto 3 si ya abrió el cajón).
- Hacer lo mismo con la de Juan («…y PB: #12»).

## 3. Cristian sigue diciendo que no sabe qué es el PB

**Qué dice:** aunque ya se descubrió para qué sirve el número PB (el cajón), Cristian sigue diciendo
que no sabe qué es.

**¿Es real?** ✅ **Sí.** Las tres listas que leen la ficha de Juan (`ficha-camilla-jose-perez: Examine`,
`ficha-camilla-derecha-cristian-gutierrez: Examine` con la de Juan pegada, y la del inventario) terminan
siempre en «…y «PB: #12»… Ni idea de qué será eso.». Ninguna consulta `Cajon37Vaciado` (global 3) ni
`Cajon12Vaciado` (global 4), que `Cajonera_Abrir` ya activa.

**Cómo se corrige:**
- En las tres listas, un *Variable: Check* de `Cajon37Vaciado` antes de la frase. Si está activa:
  «Tiene un nombre, Juan Pérez, un DNI, 28372505, y «PB: #12»: el número de su cajón.» (y si además
  `Cajon12Vaciado`: «…el cajón que ya le revolví. Perdón, Juan.»).
- Lo mismo para la ficha de Cristian: si `Cajon37Vaciado`, «PB: #37. Mi cajón. Ya lo vacié.».
- Re-gather de textos y traducción EN/ES (las líneas nuevas van en los dos idiomas).

## 4. Después de hackear un parlante sigue diciendo «música de plástico»

**Qué dice:** aunque el MP3 ya sonó por un parlante, al mirarlo Cristian sigue diciendo que escupe
música de plástico.

**¿Es real?** ✅ **Sí, en dos de los tres parlantes:**

| Parlante | Lista | ¿Mira el estado? |
|---|---|---|
| Morgue | `Parlante1_woofer_ondas: Mirar` | ❌ Siempre «Un parlante escupiendo música de plástico…» |
| Pasillo de Jim | `Parlante2: Mirar` | ❌ Siempre «…para escuchar esa porquería las veinticuatro horas» |
| Living (papá) | `Parlante: Mirar` / `Usar` | ✅ Consulta `ParlantePapaHackeado` |
| Living (papá) | `Parlante: Examinar` | ❌ Siempre «Lo único que le falta es música», aunque ya suene |

**Ojo:** el estado real lo tiene `ParlanteHackeable` (`EstaHackeado`), y puede volver a Kelin
(`VolverAKelin`) o cortarse. Una Boolean que se prende una vez no alcanza: en la morgue y el pasillo el
parlante pasa a Kelin cuando termina el tema.

**Cómo se corrige:**
- Una acción de AC propia de chequeo, «Parlante: ¿suena el MP3?» (en `Scripts/AccionesAC`, como las
  otras acciones a medida), que lea `EstaHackeado` del parlante. Es una acción de AC y no un script
  encima, así que respeta la regla de no sobreescribir AC.
- En los tres `Mirar` (y el `Examinar` del living), si suena el MP3: «Por fin este parlante dice algo
  que vale la pena.» (cambiando la frase en cada escena). Si no, la frase actual.
- Probar en Play: mirar, hackear, mirar, dejar que termine el tema y mirar otra vez.

## 5. Unas veces Cristian dice la opción y otras el otro contesta directo

**Qué dice:** al elegir una opción de diálogo, a veces Cristian la dice en voz alta y a veces el otro
personaje ya contesta.

**¿Es real?** ✅ **Sí.** Auditadas todas las conversaciones de las 9 escenas, son estas cinco:

| Escena | Conversación | Opción | Lo primero que se oye |
|---|---|---|---|
| Morgue | Chofer | 1 «¿Con quién tengo el gusto?» | Chofer: «Con el chofer de la ambulancia…» |
| Morgue | Chofer | 3 «¿Y usted adónde va?» | Chofer: «¿Y yo qué sé?…» (ya estaba anotado como T13 el 03/12) |
| Morgue | Chofer | 6 «¿Por qué le dice fumón?» | Chofer: «Porque se fumó el ambientador…» |
| Living | Papá | 0 «¿Te acordás de un tango sobre una carrera de caballos?» | Papá: «Por una cabeza. Gardel.» |
| Living | Papá | 1 «Nada, pa. Seguí mirando.» | Papá: «Mm.» |

Las del bidón («Agarrarlo igual» / «Dejarlo ahí») son decisiones internas y está bien que no se digan
en voz alta. El resto de las opciones (Jim, Wipi, la llamada, el chofer de la estación) arrancan con
Cristian.

**Cómo se corrige:** agregar al principio de cada una la línea de Cristian con el texto de la opción
(o una variante, como en las demás). La opción 1 de Papá cambia de nombre cuando la tele está apagada
(«Seguí escuchando música real»): la línea tiene que seguir ese mismo *Variable: Check* de
`TeleApagada`. Re-gather + EN/ES. Queda como regla para cualquier conversación nueva: **toda opción que
Cristian dice en voz alta arranca con su línea.**

**Otra cosa para revisar:** la opción 6 de la morgue dice «fumón» y el ActionList se llama «…le dice
fumanchero». Hay que confirmar que el chofer use esa palabra antes en algún lado. En la opción 2 dice
«fumándose hasta las cortinas», pero nunca «fumón».

## 6. Opciones que suponen cosas que el jugador todavía no sabe

**Qué dice:** el ejemplo es el chofer de la estación. Con ciertas opciones, Cristian ya da por hecho
que el chofer atiende la estación, y recién con «¿Dónde está la persona que atiende acá?» se explica
que hace doble turno. Da la sensación de que uno se perdió parte de la historia.

**¿Es real?** ✅ **Sí.** Las cinco opciones del chofer aparecen juntas desde el saludo, y varias
suponen que el chofer es el playero:
- **«Necesito gasoil.»**: se lo pide al chofer de la ambulancia como si fuera el que vende, y además
  aparece **antes de que papá preste la camioneta** (solo pide `ChoferSaludoEstacion`), cuando Cristian
  todavía no tiene motivo para querer gasoil. Es el mismo problema que el L7 del 03/12, que se arregló en
  `Tanque: Mirar` pero no acá.
- **«¿Para quién trabajás?»**: contesta «para el dueño de la estación», sin haber dicho que trabaja
  ahí.
- En el saludo la pista existe («Llegaste tarde. Ahora estoy en el surtidor.»), pero es demasiado
  sutil, y en la segunda visita el saludo es otro («Si venís por gasoil, sigue sin haber»), que también
  da por hecho que vende.

**Cómo se corrige:**
- **Que el doble turno quede claro en el primer saludo**, que es lo que todos van a ver: «¿Otra vez
  vos? Llegaste tarde para la ambulancia: a esta hora soy el playero. Doble turno.» Después, la opción 6
  pasa a ser «¿Y el dueño?», con el chiste de «Yo. Pero como jefe soy una basura.», que hoy está en la
  opción 3.
- **«Necesito gasoil»** solo si `PapaPrestoCamioncito` (*Dialogue: Toggle option* detrás de un
  *Variable: Check*, como «Papá: Hablar»). Antes de eso, una opción neutra si hace falta.
- Revisar `gdd/saberes.json`: crear `SabeChoferDobleTurno`, activarla en el saludo y registrar sus
  palabras («playero», «surtidor», «atendés») para que el validador avise si otra línea las usa antes.
- Después de tocar los diálogos, correr `python3 scripts/validar.py` y leer los avisos `Diálogos:` /
  `Saberes:`.

**El tester dice «hay varias»**, y este es el ejemplo que dio. Conviene una pasada por todas las
conversaciones con esta misma pregunta: ¿qué tiene que saber Cristian para decir esto? Las de Jim, Wipi
y Papá ya están gateadas. La que queda dudosa es la del «fumón» de la morgue (punto 5).

## 7. El mapa de Felipe Solá aparece corrido al salir de lo de Jim

**Qué dice:** al abrir el mapa desde lo de Jim se ve descolocado, con espacios en negro.

**¿Es real?** ✅ **Sí, y la causa está clara.** El mapa (`MapaFelipeSola`) está copiado en cada escena
en la posición de mundo (-0.15, -0.20), centrado en la cámara. En la estación y en el frente de la casa
de los padres, la `NavCam` está en y = **-0.19**. En **CasaJimExterior** está en y = **0.72**: la
cámara de esa escena está casi una unidad más arriba, así que el mapa queda corrido hacia abajo y arriba
se ve el «Fondo negro».

**Cómo se corrige** (sin mover el NavMesh ni la cámara de la escena):
- Una `GameCamera2D` fija, «CamaraMapa», en (-0.17, -0.19) con el mismo tamaño (4.06). En `Ir al
  pueblo: abrir mapa` se pasa a esa cámara con *Camera: Switch*, y en `Mapa: quedarse en lo de Jim` y
  en cada `Mapa: ir a…` se vuelve a la `NavCam`. Es lo más prolijo, y sirve igual si mañana otra escena
  tiene la cámara corrida.
- (Alternativa rápida: mover el `MapaFelipeSola` de esa escena a la altura de su cámara. Es más
  frágil, porque si la cámara sigue a Cristian se vuelve a correr.)
- Revisarlo en las tres escenas con mapa con una captura en Play.

## 8. La morgue tiene otra relación de aspecto

**Qué dice:** en algunos lugares, por ejemplo la primera área, la relación de aspecto no es la misma
que en el resto. El tester supone que es «algún temita de la IA».

**¿Es real?** ❓ **No se confirma en los archivos.** El fondo de la morgue mide 1672×944, igual que la
estación y lo de Jim, con la misma cámara (tamaño 4.06) y sin escalas deformadas. Lo que sí cambia entre
escenas es el **zoom**: el living (4.7) y el taller de Jim (4.62/4.72) muestran el fondo entero, y el
resto se ve recortado y con scroll. El pasillo usa un fondo más chico (1456×816). El proyecto fuerza
16:9 (`aspectRatioEnforcement`), así que en una pantalla 16:10 (las Mac) aparecen bandas negras en
todas las escenas.

**Cómo se sigue:** pedirle a Agustín una **captura** de la morgue y de una escena que vea «bien», y
saber en qué pantalla jugó. Con eso se decide si es el zoom (unificar el tamaño de cámara o la escala de
Cristian), el arte (el dibujo de la morgue tiene otra perspectiva) o las bandas del 16:9. No se toca
nada hasta tener la captura.

## 9. El amplificador del HUD tapa el título del mapa

**Qué dice:** el control de volumen tapa el título del mapa de Felipe Solá. Sugiere moverlo al menú,
porque solo sube y baja el volumen, o darle una función en puzzles más adelante.

**¿Es real?** ✅ **Sí.** Es el **G4** del playtest del 03/12, que quedó sin tocar: el `AmplificadorUI`
tapa «FELIPE SOLÁ MAP», y la púa tapa parte de «Estación de servicio».

**Cómo se corrige:**
- **Lo inmediato:** esconder el `AmplificadorUI` (y Wipi del HUD si molesta) mientras el mapa está
  abierto, con *Menu: Change state* en `Ir al pueblo: abrir mapa`, y volver a mostrarlo al cerrar, igual
  que el mapa ya apaga los hotspots.
- **Sacarlo del HUD: no se recomienda.** El amplificador es identidad del juego (POWER, volumen, la
  música hackeada que se calla con él apagado). Es decisión del autor.
- **La idea de usar las perillas en puzzles** es buena y encaja con «el superpoder es la alfabetización
  musical». Va al banco de ideas (`/idea`), no a la demo.

## 10. No se descubre que el clic derecho examina los objetos

**Qué dice:** le costó mucho darse cuenta de que los objetos del inventario se pueden inspeccionar;
tardó media hora en sacarle las pilas al control remoto. Sugiere un texto debajo del objeto
seleccionado que diga que se inspecciona con clic derecho.

**¿Es real?** ✅ **Sí, y es el punto más importante.** El clic derecho que abre el objeto en grande es
canon (Sistema de interacción de `historia_macro.md`, 2026-11-27), pero **nada en la demo lo enseña**.
Y la demo depende de él:
- **La servilleta**, el diario de misión con los seis pasos, solo se lee examinándola.
- **Las pilas** salen de `Examinar_control_remoto` (también de `Usar`, pero el tester no lo encontró).
- **El número PB** se relee así (punto 2).

**Cómo se corrige:**
- **Enseñarlo en la morgue, en el primer minuto:** cuando la servilleta entra al inventario al
  despertar, Cristian dice algo como «Después la leo bien.» y aparece un cartelito de tutorial, una sola
  vez: «Clic derecho sobre un objeto del inventario para examinarlo». Se puede volver a mostrar si el
  jugador pasa N minutos sin examinar nada.
- **Recordatorio en la etiqueta de hover del inventario:** debajo del nombre del ítem, «Clic derecho:
  examinar», en un menú de AC con el mismo texto en EN/ES. Puede apagarse después de los primeros usos
  (global `YaExaminoAlgo`).
- **Pista de Wipi:** si el jugador le pregunta «¿Qué hago ahora?» con el control en el inventario y sin
  pilas, que Wipi diga «¿Lo miraste de cerca, hermano? Clic derecho y lo ves.».
- Probar en Play que el cartel salga una sola vez y que no tape la servilleta.

---

## Hallazgos de paso (no los marcó el tester)

| Dónde | Problema |
|---|---|
| Morgue, imagen de la ficha de Juan | Dice «Name: Jose Perez» (ver punto 1). |
| Estación, «Necesito gasoil» | Aparece antes de que Cristian necesite gasoil (ver punto 6). |
| Living, `Parlante: Examinar` | «Lo único que le falta es música» aunque ya esté sonando (ver punto 4). |
| Morgue, opción «fumón» | La palabra no aparece antes en la charla (ver punto 5). |

## Qué falta para cerrar

1. Que el autor apruebe los puntos (o los descarte, con el motivo).
2. Aplicarlos en Unity con `unity-cli`: Unity fuera de Play y sin pisar escenas con cambios sin guardar.
3. Re-gather y traducción EN/ES de las líneas nuevas.
4. `python3 scripts/validar.py`, y probar cada arreglo en Play.
5. Pedirle a Agustín la captura del punto 8.
6. Una línea en la sección 12 de `historia_macro.md` por cada decisión que cambie el diseño (el doble
   turno del chofer, el tutorial del clic derecho).

---

## Qué se hizo (2026-12-18)

Todo se probó en Play con `unity-cli`, salvo donde se aclara. Las líneas nuevas van en español y en inglés,
registradas a mano en el Speech Manager: no se hizo un re-gather general porque la escena `PasilloCasaJim` tenía
cambios del autor sin guardar.

| # | Qué quedó en Unity | Probado |
|---|---|---|
| 1 | Morgue: hijo nuevo `Ficha Juan en camilla derecha` (sprite de Juan) bajo la ficha de la camilla. `Camilla derecha: poner ficha 1` (las dos ramas, camilla vacía y cambiazo) apaga el sprite de Cristian y prende el de Juan; `Ficha Cristian Gutierrez: Use` apaga los dos (*affect children*). `ficha-camilla-izquierda-jose-perez.png` y su `_sel` ahora dicen **«Juan Perez»**: retoque sobre el original, con la «a» de «Name» y «u»/«n» en Courier Bold con la tinta del papel. | ✅ Cambiazo: queda visible Juan y la de Cristian pasa al bolsillo |
| 2 | `Examinar_ficha-*` (inventario) nombran el número: «Mi ficha de la morgue: «PB: #37»…» / «La ficha del finado Pérez: «PB: #12»…». Y el punto 10 hace que Examinar se encuentre. | ✅ |
| 3 | Si `Cajon37Vaciado`: en la camilla, «Juan Pérez, DNI 28372505, «PB: #12». Ahora lo entiendo: PB es el número de su cajón.»; en el inventario, «…«PB: #37»: el cajón donde guardaron mis cosas…» y «…«PB: #12»: el número de su cajón…». | ✅ |
| 4 | Acción propia de AC **`Object: Check parlante con MP3`** (`Scripts/AccionesAC/ActionParlanteSuena.cs`, lee `ParlanteHackeable.EstaHackeado`) al principio de `Parlante1_woofer_ondas: Mirar` (morgue) y `Parlante2: Mirar` (pasillo de Jim), con frase nueva si suena el MP3. Living: `Parlante: Examinar` consulta `ParlantePapaHackeado`. | ✅ Morgue, en las dos ramas. Pasillo y living no se probaron en Play. |
| 5 | Cristian dice la opción antes de la respuesta en Morgue 1, 3 y 6, y en Papá 0 (tango) y 1 («Nada, pa», con la variante «Seguí escuchando música real» si `TeleApagada`). **Agregado después:** las dos opciones de pista de Wipi (prefab `WipiHUD`, listas `WipiHUD_Pista` y `WipiHUD_PistaOtra`), «¿Qué hago ahora?» y «Dame otra pista.», que arrancaban con Wipi. Las confirmaciones de esas pistas ya arrancaban con Cristian. | ✅ Morgue 3 y la pista de Wipi |
| 6 | Estación: el primer saludo dice «Llegaste tarde: ahora atiendo la estación. Doble turno.». «Necesito gasoil» se prende solo con `PapaPrestoCamioncito` (*Variable: Check* + *Toggle option* en `Chofer: Hablar`). La opción 6 pasa a **«¿Doble turno?»** («De día llevo muertos y de noche les cargo combustible a los vivos…»). | ✅ Con y sin camioneta |
| 7 | En las tres escenas con mapa, un `Marker2D: mapa frente a la camara`, hijo de la `NavCam`, y *Object: Teleport* del `MapaFelipeSola` a ese marker antes de mostrarlo («Ir al pueblo: abrir mapa» y «Tanque: Wipi y mapa»). **La causa era doble:** la cámara de lo de Jim está más arriba *y* las cámaras siguen a Cristian en horizontal, así que el mapa también podía salir corrido de costado. | ✅ Lo de Jim, con Cristian en la punta derecha: mapa centrado y completo |
| 8 | **Sin cambios.** En las capturas de Play del editor (ventana 1534×1020) aparecen bandas negras arriba y abajo en todas las escenas, porque el proyecto fuerza 16:9. Es probable que sea lo que vio Agustín en una pantalla 16:10. Sigue faltando su captura. | — |
| 9 | Menú `Amplificador`: *Menu: Turn off* al abrir el mapa y *Turn on* en cada «Mapa: quedarse…» y «Mapa: ir a…» (y al cerrar el mapa de «Tanque: Wipi y mapa»). | ✅ Se esconde y vuelve |
| 10 | Settings Manager: inventario en **Multiple** con *Select item if Interaction is unhandled* = Usar. Cada ítem tiene **Mirar** (lista nueva `Inventario/Mirar_<ítem>`, 19 frases), **Examinar** (su `Examinar_*` de siempre) y **Usar** (agarra el ítem para usarlo con otra cosa; el MP3 abre el reproductor). Las listas `Usar_*` que ya existían siguen sin conectar: si se conectaran, Usar dejaría de agarrar el ítem y no se podría combinar. | ✅ La rueda muestra solo Mirar/Examinar/Usar/Cerrar; Usar agarra, Mirar habla, Examinar abre en grande. ⚠️ Falta probarla con el mouse de verdad: por código la rueda se cierra sola enseguida porque el cursor no está encima. |

**Quedó para el autor:**
- ~~Guardar `PasilloCasaJim`~~: la escena apareció guardada a las 16:43 (no la guardó Claude) y el arreglo del parlante está en disco.
- Probar a mano la rueda del inventario: clic en un ítem, elegir cada verbo, y combinar (Usar pilas → control sin pilas).
- Checkin en Unity Version Control: escenas Morgue, CasaPadresCristianInterior, EstacionFelipeSola, CasaJimExterior y
  CasaPadresCristianFrente; Settings, Inventory y Speech Manager; `ActionParlanteSuena.cs`; 19 listas `Mirar_*`; los dos
  `Examinar_ficha-*`; `WipiHUD_Pista` y `WipiHUD_PistaOtra`; y las dos imágenes de la ficha de Juan.
- De paso se vio que el botón «Menú» de arriba a la izquierda queda encima del logo de La Babosa en el mapa.
