# Revisión Integral y Crítica Constructiva — *ARG: A Rock Game*

> **Rol de lectura:** Diseño de Aventura Gráfica (escuela LucasArts / Wadjet Eye / Double Fine), Guion y Diseño Narrativo, y Consultoría de Producto para el Mercado Global (Steam / Kickstarter).  
> **Alcance auditado:** Biblia y macro-historia ([historia_macro.md](../historia_macro.md), [idea_v06.md](../ideas/idea_v06.md)), cinemáticas de apertura ([cin_intro_cielo.md](../../output/cinematicas/cin_intro_cielo.md), [2026-11-03_intro_textos_trailer.md](../debates/2026-11-03_intro_textos_trailer.md)), fichas de personajes ([personajes/](../personajes/README.md)), diseño del demo ([modo_demo.md](../modo_demo.md), [demo_puzzles.md](../demo_puzzles.md)), walkthroughs vigentes ([morgue_v4.md](../walkthroughs/morgue_v4.md), [felipe_sola_gasoil_paso_a_paso.md](../walkthroughs/felipe_sola_gasoil_paso_a_paso.md), [felipe_sola_gasoil_walkthrough_completo.md](../walkthroughs/felipe_sola_gasoil_walkthrough_completo.md)) y mapa real extraído de Unity ([DIALOGOS.md](../DIALOGOS.md), [saberes.json](../saberes.json)).

---

## 1. Veredicto Ejecutivo: Qué tenés entre manos

Tenés un **diamante en bruto con un *high-concept* de nivel internacional**, pero hoy sufre una **desconexión palpable entre la brillantez de su biblia narrativa y la ejecución concreta de sus primeros 35 minutos jugables**.

### Lo que es oro puro (no lo toques jamás)
1. **Un *elevator pitch* mundial e inmediato:** *"Un modelo de IA borró toda la música humana del planeta; te morís aplastado por un piano confiscado y el Club de los 27 te devuelve a la vida porque sin canciones no cobran regalías."* Se entiende en 10 segundos en Buenos Aires, Berlín, Tokio o Los Ángeles. El pivote de "rock vs. reggaetón" a **"creación humana vs. plástico algorítmico monopólico (`#SAVETHEMUSIC`)"** ([idea_v06.md](../ideas/idea_v06.md)) salvó comercial, ética y temáticamente al juego.
2. **El defecto interno de Tocho es magistral ([npc_tocho.md](../personajes/npc_tocho.md)):** Un frontman de 44 años que hizo cuatro giras y cero shows porque *"se esconde en la logística"* para no exponerse a cantar. En un género (Point & Click) que entrena al jugador durante horas a ganar *desde atrás* combinando objetos y armando planes, llegar a un clímax donde no hay ítem que te salve y solo queda pararse al micrófono es **resonancia ludonarrativa de primerísimo nivel**.
3. **Hiper-localismo con vocación universal:** Igual que *Disco Elysium*, *Norco* o *Kentucky Route Zero*, que el juego transcurra en **Bahía Blanca, Felipe Solá y la iglesia de López Lecube** ([locaciones.md](../locaciones.md)) le da un alma y una especificidad visual que ningún escenario genérico inventado podría comprar.
4. **El despertar de Papá Cristian con el tango:** Es el mejor *beat* escrito hasta hoy en todo el repositorio. Muestra el *loop* central del juego sin discursos, emociona sin golpes bajos y hace avanzar la trama.
5. **"Bandas en el juego" ([bandas_en_el_juego.md](../bandas_en_el_juego.md)):** Una mecánica que resuelve el *Content ID* para streamers y a la vez convierte a decenas de bandas indie reales en embajadoras del juego.

> [!IMPORTANT]
> **El problema central hoy:** Las tres mejores armas de tu biblia —el defecto logístico de Tocho, el contraste vocal oficinista/rockero y la ley de oro de [demo_puzzles.md](../demo_puzzles.md) (*"el superpoder es la alfabetización musical"* )— **casi no están presentes en los primeros 35 minutos implementados en Unity**. Hoy el jugador pasa tres cuartas partes del arranque haciendo trámites mecánicos (tipear `37` en una cajonera, cambiar una ficha con chip, sacar pilas AA, calzar una mesa con una billetera, tipear `492012` y repetir un remito de YPF) mientras Cristian habla en un registro neutro que oscila entre tutorial y chiste de Twitter.

---

## 2. Inconsistencias Críticas (Narrativa, Mundo y Canon vs. Unity)

Al cruzar toda la documentación con lo que hoy corre en Unity, aparecen **ocho cortocircuitos** que un jugador atento (o un publisher evaluando el demo) va a notar:

### 2.1. La línea de tiempo del "Evento" está rota en tres pedazos
- En [idea_v06.md](../ideas/idea_v06.md) fijaste una regla estricta: **prohibido poner número de años transcurridos desde el Evento**.
- En la intro ya montada en Blender ([2026-11-03_intro_textos_trailer.md](../debates/2026-11-03_intro_textos_trailer.md)), la placa 1 clava una fecha exacta: **"El 14 de octubre de 2026, un extraño Evento..."**.
- En [modo_demo.md](../modo_demo.md) y [npc_kurt.md](../personajes/npc_kurt.md) se habla de **"diez años sin regalías / diez años sin escuchar silencio"**, y Papá Cristian dice *"Años mirando a ese Kelin"*.
- Y en la estación ([felipe_sola_gasoil_paso_a_paso.md](../walkthroughs/felipe_sola_gasoil_paso_a_paso.md)), el chofer culpa al presidente Milei y Cristian responde: *"Pero Milei hace tres años que está"* (fijando el presente del juego exactamente en **diciembre de 2026**).
- **Resultado matemático imposible:** Si el Evento fue en octubre de 2026 y estamos a fines de 2026, ¡pasaron **dos meses**, no "años"! Sacar el año `2026` de la placa 1 (*"On October 14, a strange Event..."* o *"One Tuesday in October..."*) y eliminar el chiste de Milei repara todo de un plumazo.

### 2.2. El BAR 27: choque entre la cinemática y el juego
- En [demo_puzzles.md](../demo_puzzles.md) y [RELACIONES.md](../RELACIONES.md), `esc_bar_27` tiene el puzzle tutorial `pz_prueba_de_kurt` (*"Completá la estrofa"*), donde Cristian recupera la memoria jugando.
- Pero en el video de intro ([cin_intro_cielo.md](../../output/cinematicas/cin_intro_cielo.md)), apenas le sacan la bolsa, Cristian dice en off: **"My band, the Event… now I remember everything!"**, y el juego arranca directo en la morgue.
- Además, la servilleta en Unity ([item_servilleta.md](../../output/items/item_servilleta/item_servilleta.md)) está firmada **`— J. J. J.`** (Jimi, Janis, Jim), borrando a **Kurt** (que en todo el GDD es el mentor principal del bar) y a Brian Jones.
- Por último, en el clip de la intro Morrison dice *"This bar lives on every rock song played down there"* y Hendrix pide *"Record a rock song"*, rozando la regla de escritura de [historia_macro.md](../historia_macro.md) (*lo que hay que salvar y grabar es música real, aunque La Babosa toque rock*).

### 2.3. Dos Morgues incompatibles (y la de papel era mejor que la de Unity)
- En el canon escrito ([morgue_v4.md](../walkthroughs/morgue_v4.md)), Cristian despierta desnudo, se viste (cajón 14), sale al exterior (`esc_playon_penna`), habla con el chofer cara a cara, marca la columna **AVISADO** con una hojita de faso para que no llamen a la madre (`pz_familia_avisada`) y el chofer verifica el nombre leyendo el papel con los ojos.
- En Unity hoy ([2026-10-29_morgue_charla_chofer_intercomunicador.md](../debates/2026-10-29_morgue_charla_chofer_intercomunicador.md) + [DIALOGOS.md](../DIALOGOS.md)), Cristian despierta vestido, hay 50 cajones con keypad, no existe `pz_familia_avisada` (entonces **¿por qué el hospital no llama a los padres de Cristian?**), no se sale al playón (habla por intercomunicador) y la plataforma usa **un lector automatizado con chip RFID en cada ficha de papel**.
- **Problema de mundo:** En el sótano descascarado de un hospital público bonaerense donde dos empleados se odian, una balanza casera atada a un smartwatch barato (`morgue_v4`) es **100% creíble y graciosa**. Un sistema industrial de trazabilidad por chips RFID integrados en fichas de papel rompe la textura de "tecnología atrofiada y hospital público atado con alambre".

### 2.4. El agujero lógico del Chofer ubicuo
El mismo hombre maneja la ambulancia desde Bahía Blanca hasta Darregueira, frena en Felipe Solá, **pierde un cadáver en el camino**, y en vez de entrar en pánico o seguir viaje a Darregueira, se pone a atender el surtidor de la estación de servicio como si nada. Cinco minutos después aparece Cristian vivo, hablándole con **la misma voz** con la que charlaron ocho temas por el intercomunicador de la morgue, ¡y el chofer ni sospecha ni reacciona!
- *Cómo parcharlo con dos líneas gratis:* (1) En el intercomunicador de la morgue, aclarar con un efecto de audio roto y media línea del chofer (*"Este portero eléctrico frito hace que todos suenen como Darth Vader"* ) por qué después no le reconoce la voz cara a cara —¡y por qué sí le reconocería la voz limpia por teléfono desde lo de Jim, justificando doble que Cristian se tape la nariz al llamar!—. (2) Que el chofer mencione en la estación por qué todavía no siguió a Darregueira (*"Hasta que no aparezca el fiambre que perdí o me traigan los 2.000 litros, de acá no me muevo"*). (3) Limpiar de [demo_puzzles.md](../demo_puzzles.md) a "los dos camilleros" del cementerio (`pz_los_camilleros`), porque ahora el traslado lo hacía el chofer solo.

### 2.5. El "interruptor de voz" de Tocho desapareció en Felipe Solá
Según [npc_tocho.md](../personajes/npc_tocho.md), Cristian habla como **oficinista reprimido y formal** (*"en principio"*, trata de usted, evita el roce) hasta que Palito le da su ropa de rockero en La Tapera (`pz_la_pared_secreta`). En la morgue esto se respeta bárbaro. Pero **apenas pisa Felipe Solá (antes de ir a La Tapera)**, Cristian ya perdió todo rastro de oficinista: putea al jugador en el bidón, promete despertar a sus amigos *"de una cachetada"* y cancherea. Si gastás el Tocho rockero desde el minuto 8, cuando llegue a La Tapera y se ponga la campera de cuero **no va a haber ninguna transformación perceptible**.

### 2.6. Reglas difusas de tecnología y magia en la Tierra
- [idea_v06.md](../ideas/idea_v06.md) establece: *"Nada sobrenatural en la Tierra"* y *"tecnología atrofiada; se borró todo de internet"*.
- Sin embargo, en Felipe Solá el MP3 lanza **un rayo mágico** que rebota físicamente contra el televisor; Jim compra compulsivamente por internet; Frames instala internet inalámbrico; y el chofer dice trabajar de **Uber** (en un pueblo rural de ~600 habitantes donde Uber no existe).
- No está mal que los objetos traídos del BAR 27 tengan un toque sobrenatural (el MP3 tuneado en el más allá), pero conviene fijar la regla explícita: **lo único "mágico" en la Tierra vino del BAR 27**; todo lo demás es analógico/terrenal. Y sobre internet: aclarar en el lore que internet existe solo como shopping y red de Kelin Duma (*Garchify* + tiendas de porquerías), pero con toda la historia cultural humana purgada.

### 2.7. La servilleta spoilea el Acto III en el minuto 3
En [item_servilleta.md](../../output/items/item_servilleta/item_servilleta.md), los pasos 5 y 6 le explican a Cristian desde la morgue cómo funciona la antena del Evento y dónde está la radio de Kelin Duma. Eso aplana el misterio del segundo acto: Cristian ya no investiga *por qué* el mundo olvidó la música, solo tilda casilleros de un mandado.

### 2.8. Código y escenas huérfanas que ensucian el flujo
- En [DIALOGOS.md](../DIALOGOS.md) siguen apareciendo opciones que no se apagan tras cumplir su cometido (ej. volver a pedir la camioneta cuando `PapaPrestoCamioncito` ya es verdadero, o preguntar si eso es una bomba al mismo tiempo que decís *"necesito esa bomba"*).
- `esc_pasillo_casa_jim` quedó aprobado en el registro pero vacío de función frente a `esc_casa_jim_interior`.

---

## 3. Análisis de Diseño de Puzzles y Ritmo

```mermaid
flowchart LR
    subgraph Acto1A["Bloque Actual Jugable (~30-35 min)"]
        M["Morgue (Unity)<br/>Dificultad: 2/10<br/>Tipo: Administrativo / Keypad"] --> FS1["Living Papá + Wipi<br/>Dificultad: 3.5/10<br/>Tipo: Emocional / Muy guiado"]
        FS1 --> FS2["Gasoil: Estación + Lo de Jim<br/>Dificultad: 6/10<br/>Tipo: Inventario + Distracción"]
    end
    subgraph Acto1B["Bloque Siguiente Previsto (~35-45 min)"]
        FS2 --> IG["Iglesia López Lecube<br/>Dificultad: 5/10<br/>Tipo: Musical (Órgano 8 notas)"]
        IG --> TP["La Tapera (Palito)<br/>Dificultad: 6.5/10<br/>Tipo: Ritmo + Trivia atención"]
        TP --> CEM["La Sede + Cementerio<br/>Dificultad: 5/10<br/>Tipo: Deducción / Cotejo letra"]
    end
```

### 3.1. Problema macro de alcance y promesa: ¿dónde corta realmente el Demo?
En [modo_demo.md](../modo_demo.md) el objetivo era un demo de **20–30 minutos**. Con la expansión de Felipe Solá antes de López Lecube (44 pasos solo entre casa, estación y lo de Jim), **Morgue + Gasoil ya dura 30–35 minutos**. Si a eso le sumás Iglesia + Tapera + La Sede + Cementerio, tenés un vertical slice de **75–90 minutos** (casi medio juego comercial indie).
- **Riesgo de diseño:** En esos primeros 35 minutos actuales **hay cero puzzles musicales de ejecución o lectura** (solo elegir un archivo de tango de una lista). Un jugador que baje un demo llamado *A Rock Game* recién toca su primera nota o ritmo a los 40 minutos.

### 3.2. Evaluación puzzle por puzzle (qué funciona, qué es muy fácil y dónde hay fricción mala)

| Puzzle / Tramo | Dificultad real | Qué funciona muy bien | Problemas de diseño detectados | Cómo elevarlo |
|---|---|---|---|---|
| **Morgue: Cajón 37** (`pz_la_ropa` en Unity) | **1.5 / 10** (Trivial) | Enseña `Mirar`/`Examinar` tu propio cuerpo muerto como primer clic del juego: gran apertura temática. | Leer "37" y tipear "37" en un keypad de 50 cajones no exige deducción: es un CAPTCHA. Además se repite la misma mecánica de keypad en el teléfono público 20 min después. | Si mantenés la cajonera con keypad, agregá un mínimo giro de observación (ej. que la etiqueta esté manchada o invertida, o que el camillero fume en el cajón 37 y tus cosas estén corridas un lugar según una nota). O mejor: eliminá uno de los dos keypads del acto. |
| **Morgue: Ficha y Plataforma** (`pz_hacerse_cargo`) | **3 / 10** (Fácil) | El concepto de *"hacerse llevar porque solo transporta muertos"* es puro ADN LucasArts. | En Unity, el semáforo de chip RFID te dice en la cara qué falló antes de subirte. Se perdió el genial **"Camino B bajo la sábana"** de [morgue_v4.md](../walkthroughs/morgue_v4.md) y falta `pz_familia_avisada`. | Recuperar la secuencia a ciegas bajo la sábana cuando la ficha es incorrecta: escuchar los pasos, el smartwatch y la puteada del chofer es comedia inolvidable con costo cero de animación. |
| **Living: El tango de Papá** (`pz_por_una_cabeza`) | **3.5 / 10** (Muy guiado) | Emocionalmente impecable. La distinción entre poner rock (lo rechaza y menciona el bandoneón) vs. poner tango es excelente *feedback* diegético. | **Sobre-asistencia (*hand-holding*):** apenas Papá falla en recordar el tango, Wipi te dice gratis *"Tenía un pendrive en ese cajón"*. El jugador no investiga el living ni deduce nada. | Que Wipi solo diga *"Antes escuchaba tangos todas las tardes; en algún lado de este living tiene que quedar algo suyo"*. Dejá que el jugador explore el mueble solo, y guardá *"Fijate en ese cajón"* para el botón de pistas de Wipi. |
| **Lo de Jim: La calza de la mesa** (`pz_el_control_de_la_mesa`) | **5.5 / 10** (Justa, con detalle flojo) | Habilitar Lo de Jim en el paso 6 planta la bomba antes del problema. La cadena `control → pilas AA → bomba → bidón` es muy limpia. | Cambiar el **control vacío** por la **billetera vacía** como calza debilitó el puzzle: una billetera vacía es blanda (exigió el parche verbal de *"puro relleno"*), dejó al control vacío como ítem basura eterno en el inventario y mató el mejor gag visual (Frames apretando un botón de la calza para *"bajar la mesa un poquito"*). | Si podés volver al **control sin pilas como calza**, el puzzle sube dos puntos de elegancia (un objeto rinde dos usos y limpia el inventario). Si dejás la billetera, justificá su rigidez con personaje: *"Está llena de tarjetas de descuento vencidas y recibos de sueldo"*. |
| **Estación: Pista del teléfono** (`VioQueElTelefonoLoDistrae`) | **Fricción artificial** | Mostrar en escena que el chofer larga todo cuando suena el teléfono es *show, don't tell* clásico. | **El timer pasivo de 40 s es peligroso:** un jugador rápido habla con el chofer, lee el remito, mira el tanque y se va en 25 segundos sin ver sonar el teléfono jamás. Esperar 40 s quieto se siente como un *lag*, no como un puzzle. | Disparar el primer `¡RIIIINNG!` **por evento** (2 o 3 segundos después de que Cristian termina de examinar el tanque de la ambulancia por primera vez, cuando acaba de preguntarse cómo sacar al chofer de ahí). |
| **Lo de Jim: La llamada falsa** (`pz_la_llamada_falsa`) | **6 / 10** (Buen clímax local, pero burocrático) | El giro de *"estoy atado al tubo, necesito pasarle con Despacho a Wipi"* en pantalla partida es brillante, divertido y memorable. | **Exceso de papeleo telefónico:** discar `492012` a mano + responder 4 preguntas de memoria del remito (con trampas tipo `3412` vs `3421`) castiga la memoria de corto plazo, no el ingenio. Si no anotaste `3421`, tenés que caminar de vuelta a la estación solo para releer un papel que Cristian ya leyó. | Si `LeyoRemito` es verdadero, que el discado sea de un clic (o que el remito se vea en una esquina de la pantalla al discar/hablar) y reducí el filtro a **2 preguntas jugosas** con respuestas cómicas tentadoras, para llegar rápido al verdadero puzzle: cómo dejar al chofer en línea sin cortar. |
| **Wipi como sistema de pistas** (`Wipi_pista_Jim` / `WipiHUD`) | **Desbalanceado** | Tener al compañero vivo en la esquina estilo *Sam & Max* es comodísimo y evita que el jugador se trabe y cierre el juego. | **Wipi habla sola cuando no se lo piden:** en el paso 28, apenas mirás el tanque, Wipi te ordena ir a lo de Jim. Si el jugador ya visitó a Jim en el paso 6 y ya vio la bomba, ¡Wipi le arruina el momento *¡eureka!* diciéndole la conexión! | Regla de oro para Wipi: **nunca dar pistas de puzzles en automático** (salvo en el tutorial). Que Wipi opine con humor en automático, pero que las pistas de solución salgan **únicamente** cuando el jugador hace clic en *"¿Qué hago ahora?"*, con 2 niveles (1º sutil, 2º directo). |
| **Tapera: La prueba de Palito** (`pz_la_prueba_de_palito`, propuesto) | **8 / 10** (Riesgo alto) | El golpe rítmico de llamada y respuesta (`pz_el_golpe_ritmico`) es excelente y 100% temático. | En [demo_puzzles.md](../demo_puzzles.md) dice que Palito hace 3 preguntas sobre detalles de fondos anteriores (ej. el setlist del BAR 27). Pero `esc_bar_27` hoy es un video no interactivo, y volver atrás a Bahía Blanca es imposible. | Si un dato no está en un ítem del inventario del jugador o no se puede volver caminando a mirarlo, **prohibido preguntarlo en un examen**: obligaría a adivinar por fuerza bruta. |

---

## 4. Mirada Global: Cómo se lee *ARG* fuera de Argentina

Si este juego apunta a **Steam global, festivales internacionales (Steam Next Fest, Day of the Devs, AdventureX) y Kickstarter**, hay cinco decisiones estratégicas urgentes:

### 4.1. El falso dilema del "Español neutro con voseo"
En la Revisión 10 fijaste: *"vocabulario neutro: sin argentinismos ni modismos locales, se mantiene el voseo"*.  
Como guionista internacional te lo digo sin rodeos: **esa regla te quita identidad en español y no te suma ni una venta en el mercado global.**
- El **85–90% de tus compradores globales van a jugar en inglés** (con subtítulos en alemán, francés, portugués y chino simplificado si te va bien), jamás van a leer el script en castellano.
- En cambio, para el público hispanohablante (España, México, Colombia, Cono Sur), escuchar a un jubilado tanguero de 75 años de Felipe Solá decir **"Gasolina no le pongas, que me la fundís"** ([felipe_sola_gasoil_paso_a_paso.md](../walkthroughs/felipe_sola_gasoil_paso_a_paso.md), paso 19) mientras usa voseo rioplatense suena a doblaje roto —máxime cuando cinco minutos después en el surtidor y con el chofer vuelven a decir **"nafta"**.
- **La fórmula probada internacionalmente:** Escribí un rioplatense limpio y natural (evitando lunfardo cerrado incomprensible tipo *"rescatate wachín"*, pero manteniendo palabras orgánicas como *nafta*, *plata*, *mate*, *viejo*, *quilombo*), e invertí fuerte en **un localizador nativo de comedia al inglés** que adapte el tono a un *dry indie rock American/British English* delicioso.

### 4.2. Chistes y guiños que rebotan afuera (y cómo blindarlos)
1. **«¿Quién es Charly García?» — «Dios.» (Paso 8–9):** En Argentina es religión; en EE. UU., Alemania o Japón **casi nadie sabe quién es Charly García**. Al ponerlo en el minuto 8 como contraseña obligatoria y automática, el jugador extranjero siente que se perdió el chiste.
   - *Cómo resolverlo mejor:* Volvé a la versión anterior que tenías escrita en el borrador (**«¿Quién es Kelin Duma?»** con tres respuestas ácidas elegibles por el jugador: *"Una licuadora con autotune"*, *"El que tiene a papá hipnotizado"*, etc.). Funciona en **todos los idiomas del planeta** (porque el jugador acaba de ver y sufrir a Kelin en la intro y en el living) y además le devuelve interactividad cómica al diálogo. Si querés homenajear a Charly, ponelo en un póster o en una tarjeta de memoria coleccionable con contexto propio.
2. **El chiste de Milei en la estación:** Afuera de Argentina o no se entiende el cálculo de los 3 años o mete política partidaria real donde no suma nada; adentro de Argentina envejece apenas cambie el calendario. Cambialo por inflación o burocracia eterna y el chiste se vuelve inmortal.
3. **El tango del caballo (*Por una cabeza*):** La melodía es mundialmente famosa (*Scent of a Woman*, *True Lies*), pero el título en español es un modismo turfístico (*"winning by a head"*). Asegurate de que en inglés Wipi diga *"a tango about horse racing"* y cuando Papá diga *"Por una cabeza"*, sume tres palabras de contexto (*"winning by a horse's head"*), para que el jugador extranjero conecte la pista del caballo con el título en español y se sienta parte del descubrimiento.

### 4.3. Tres minas terrestres legales y de prensa internacional

> [!WARNING]
> **1. Derechos de imagen del BAR 27 ([npc_kurt.md](../personajes/npc_kurt.md)):** Los patrimonios de **Jimi Hendrix**, **Kurt Cobain** y **Jim Morrison** litigan agresivamente en EE. UU. y Europa contra usos comerciales no licenciados de nombre e imagen. En [cin_intro_cielo.md](../../output/cinematicas/cin_intro_cielo.md) ya hablan en primer plano y en el guion tienen sus nombres reales. Para salir en Steam global y buscar un publisher sin bloqueos legales, usá **nombres y diseños paródicos/arquetípicos inequívocos** (ej. *Kurtis, Jimmy, Janice, El Rey Lagarto, El Rubio Transparente*): legalmente quedan blindados como parodia transformativa y narrativamente encajan perfecto con el tono irreverente.

- **2. El acento jamaiquino de Wipi ([npc_wip.md](../personajes/npc_wip.md)):** En la prensa anglosajona, una planta de cannabis con rastas hablando en *mock-Jamaican patois* hecho con IA o por un actor no caribeño tiene altísimo riesgo de ser tildada de caricatura racial noventosa. Apoyá la comedia de Wipi en su personalidad (colgado, leal, rencoroso porque lo dejaron cuidando a un jubilado, fanático del dub y del reggae real borrado por el Evento) y, en inglés, usá un actor de voz caribeño auténtico o un registro *chill stoner* cálido sin caricaturizar el dialecto escrito.
- **3. La paradoja pública de la IA ([idea_v06.md](../ideas/idea_v06.md), bloqueante #14):** Steam exige declarar en la tienda cualquier asset generado con IA, y el público de aventuras gráficas en Kickstarter es de los más militantes contra el *GenAI art*. Como **la tesis moral de tu juego es literalmente que la IA generativa es plástico sin alma que mató al arte humano**, si salís a campaña con fondos/voces generados por IA sin una narrativa transparente, las redes te van a comer vivo por "hipocresía". **Tu mejor jugada maestra de campaña:** decir de frente en Kickstarter *"Somos un micro-estudio argentino; usamos herramientas para prototipar la maqueta jugable, y esta campaña existe precisamente para pagar ilustradores, animadores, actores de voz y bandas humanas reales que reemplacen cada pixel y cada voz de máquina en el juego final. #SAVETHEMUSIC"*. Convertís tu mayor vulnerabilidad de RP en el argumento de venta más coherente del año.

---

## 5. Auditoría de Guion y Diálogos (Línea por Línea)

Tenés momentos brillantes de escritura (casi todo el chofer en la morgue, el intercambio corto *"¿Tenés pecera?" / "Tengo mesa"*, *"¿Por qué afuera?" / "Porque es público"*, y el despertar del padre). Ahí los diálogos son **secos, rítmicos y de menos de 12 palabras**, como en *Full Throttle* o *Grim Fandango*.

Donde el guion cae es cuando entra en **modo explicativo**, **modo meme largo** o **modo texto funcional de prueba**. Acá tenés los casos concretos y cómo mejorarlos:

### 5.1. Líneas demasiado largas o expositivas (cortar un 60%)

| Dónde | Texto actual | Problema | Reescritura sugerida |
|---|---|---|---|
| **Frente casa: Bidón antes de tiempo** ([DIALOGOS.md](../DIALOGOS.md)) | Cristian tira un discurso de 45 palabras sobre aventuras gráficas + Opción 1 de 38 palabras (*«Me importa un carajo el plot… walkthrough en 2X… (?)»*) + Opción 2 (*«Soy re Lisa Simpson…»*). | Destruye el ritmo en la vereda de tus padres, usa jerga vieja de foros (`(?)`), castiga al jugador por explorar y borra la voz de Tocho oficinista. | Sin menú. Al agarrarlo: **Cristian:** *«Un bidón vacío. En principio no lo necesito, pero cargar cosas por las dudas es mi único talento.»* *(17 palabras, mantiene el gag meta sin romper la cuarta pared a martillazos y refuerza el defecto de Tocho).* |
| **Morgue: Cajón 37 + Servilleta** ([item_servilleta.md](../../output/items/item_servilleta/item_servilleta.md)) | Cristian comenta los 4 ítems con pausas de `2,5 s` y después **lee en voz alta los 6 pasos enteros + PD** con pausas de `1,5 s` (~115 palabras seguidas de monólogo). | El jugador acaba de escuchar la misión en el video de intro hace un minuto y encima está viendo la servilleta gigante en pantalla. Leerle un cartel entero en voz alta mata el ritmo del primer cuarto. | Que la servilleta se abra en pantalla y Cristian solo reaccione a lo imposible: **Cristian:** *«¿Cómo llegó una servilleta del BAR 27 a un cajón precintado del hospital? Bueno… en principio no fue un sueño.»* / *«Paso uno: ir a Felipe Solá y buscar a Wipi. Mi planta.»* *(El resto lo lee el jugador en el dibujo).* |
| **MP3: Examinar** ([felipe_sola_gasoil_paso_a_paso.md](../walkthroughs/felipe_sola_gasoil_paso_a_paso.md)) | *«Hay letras chicas atrás… Dice que permite des-kelindumizar parlantes: "Elegí una canción, apretá el rayo y después tocá el parlante."»* | Suena a manual de usuario de Unity metido con calzador y deja sin explicar por qué un MP3 tira rayos. | **Cristian:** *«Tiene un sticker pegado atrás: "Modificado por Jimi — elegí un tema de verdad y apuntale el rayo a cualquier parlante infectado."»* *(Más corto, diegético y conecta con Hendrix).* |

### 5.2. Líneas planas, aburridas o fuera de personaje (darles voz y subtexto)

| Dónde | Texto actual | Problema | Reescritura sugerida |
|---|---|---|---|
| **Living: Wipi tras la prueba** ([felipe_sola_gasoil_paso_a_paso.md](../walkthroughs/felipe_sola_gasoil_paso_a_paso.md)) | **Wipi:** *«¿Cómo recuperaste la memoria? ¡Qué milagro y qué alegría!»* | Suena a tarjeta de comunión, cero voz de planta rasta colgada e irreverente. | **Wipi:** *«¡Humo blanco, hermano! ¡Estás despierto! Pensé que me iba a marchitar en este living escuchando plástico todo el día.»* |
| **Living: Cajón del pendrive** | **Cristian:** *«El pendrive de tangos de mi papá. Me lo llevo.»* / Al cargar: *«Listo. Tangos cargados.»* | Pura descripción mecánica de inventario (*"Veo X. Agarro X"*). Desperdicia el vínculo padre-hijo. | **Cristian:** *«El pendrive de papá. Ochenta tangos y en todos llueve.»* / Al cargar: *«Adentro. Gardel conviviendo con mi carpeta de rock.»* |
| **Estación: Teléfono del kiosco** | **Cristian:** *«(Suena el teléfono y larga todo. Si lo llamaran a él, me dejaría un rato solo con la ambulancia.)»* | Explica demasiado el chiste y le mastica la deducción al jugador. | **Cristian:** *«(Mirá qué obediente. Suena un timbre en la oficina y se olvida hasta de la ambulancia.)»* |
| **Estación: Chofer pluriempleo** | **Chofer:** *«De día, la ambulancia. De tarde, la estación. Los fines de semana, Uber. Y a la noche, OnlyFans de osos.»* | Chiste de stand-up de redes que rompe el pueblo chico y desarma el tono seco de *noir* cansado que el chofer tenía en la morgue. | **Chofer:** *«De mañana traslado muertos, de tarde despacho nafta. En Felipe Solá son los dos únicos rubros que no funden.»* / **Cristian:** *«¿Cuál da menos trabajo?»* / **Chofer:** *«Los muertos. Nunca piden factura.»* |
| **Lo de Jim: Pata y billetera** | **Cristian:** *«La billetera es del mismo grosor que la bombita de peces.»* | Narración literal de geometría para justificar el clic. | **Cristian:** *«Sin un billete, pero gorda de recibos y tarjetas vencidas. Por fin mi vida de oficina sostiene algo.»* |
| **Taller de Jim: Frames** ([DIALOGOS.md](../DIALOGOS.md)) | Frames casi no tiene peso propio en el menú frente a Jim. | Su ficha ([npc_frames.md](../personajes/npc_frames.md)) define un rasgo cómico brillante (*hiper-educado que explota de calentura dos segundos*) que hoy no brilla en escena. | Sumar un intercambio breve al preguntar por La Babosa o el mate: Frames contesta con cortesía quirúrgica (*«Disculpame, Cristian, con el mayor de los respetos…»*), se saca de quicio medio segundo por una pavada (*«¡NO SE LAVA EL MATE, JIM, LA PUTA MADRE!»*) y vuelve a sonreír (*«…como te decía, Kelin Duma es muy agradable»*). |

### 5.3. Regla práctica de oro para pulir todos los diálogos futuros
1. **Tope de 18–20 palabras por burbuja de subtítulo:** en Adventure Creator, si una línea pasa de dos renglones cortos, partila en dos golpes con reacción o cortá adjetivos. Los mejores remates que ya tenés (*"Tengo mesa"*, *"Porque es público"*, *"Dios"*) tienen entre **1 y 4 palabras**.
2. **Prohibido describir lo que ya muestra el dibujo:** si el jugador ve un bidón vacío tirado contra el paredón, `Mirar` no debe decir *"Un bidón vacío tirado contra el paredón"*; debe dar **actitud, historia o pista** (*"El bidón viejo de la camioneta. Sigue igual de seco que las cuentas de papá"*).
3. **Cuidar las muletillas de Tocho antes de La Tapera:** meter 3 o 4 veces sus giros de oficinista (*"en principio"*, *"disculpe"*, acomodarse la corbata) en Felipe Solá va a hacer que cuando se cambie de ropa en La Tapera el cambio de actitud explote con fuerza real.

---

## 6. Minijuegos y Mecánicas Musicales: Qué Meter y Qué Evitar

En un juego que se llama *A Rock Game* y cuya ley fundacional ([demo_puzzles.md](../demo_puzzles.md)) dice que *"el superpoder del jugador es la alfabetización musical"*, **sí hace falta que la música se juegue con las manos**, no solo que suene en cinemáticas o al revolear un ítem de inventario. Pero el cementerio de las aventuras gráficas está lleno de minijuegos musicales odiados. Acá está la línea divisoria exacta.

### 6.1. Qué NO meter bajo ningún punto de vista (las dos trampas mortales)

> [!CAUTION]
> **1. Prohibido el clon de *Guitar Hero / Friday Night Funkin'* (notas cayendo en tiempo real):**  
> - Viola tu regla innegociable de **cero cronómetro**.  
> - Traiciona al público de Point & Click (que juega con mouse, pensando tranquilo, no buscando reflejos arcade).  
> - Te obliga a programar sincronización de latencia de audio en C# por fuera de Adventure Creator.

- **2. Prohibido el puzzle de "oído absoluto" sin traducción visual (el síndrome *Myst*):**  
  Aproximadamente un 15–20% de los jugadores no distingue intervalos musicales de oído (o juega con volumen bajo, o necesita accesibilidad para hipoacusia en Steam). **Regla de hierro:** cada nota, timbre o golpe rítmico de un minijuego debe tener un **equivalente visual claro** (número, forma, color, vibración o gesto de personaje) para que quien tiene oído lo saque escuchando y quien no, lo deduzca mirando.

---

### 6.2. Cinco mecánicas musicales ideales para *ARG* (cero reflejos, 100% Adventure Creator)

Estas cinco propuestas respetan **cero cronómetro / cero dead ends**, aprovechan el **modo *Loom*** que ya aprobaste en [historia_macro.md](../historia_macro.md) y escalan de menor a mayor a lo largo del juego:

| # | Minijuego / Mecánica | Dónde va | Cómo se juega (sin reloj) | Costo en AC / Unity |
|---|---|---|---|---|
| **1** | **El Órgano con Fuelle Cooperativo** *(ajuste sobre `pz_el_organo`)* | Iglesia de López Lecube (Acto I) | Ya tenés definidas las **8 notas numéricas** de *Por una cabeza* y una tecla de fuelle ([felipe_sola_v1.md](../walkthroughs/felipe_sola_v1.md)). **Clave:** que el fuelle *no* se desinfle por tiempo obligándote a apurarte con el mouse. Que al intentar tocar se quede sin aire a la 3ª nota, y la solución sea **poner a Wipi a bombear el fuelle** (o trabarlo con peso) mientras Cristian toca las 8 cifras tranquilo mirando el libro. | **Bajo:** menú AC con 8 botones + chequeo booleano `WipiEnFuelle`. |
| **2** | **Llamada y Respuesta por Pasos** *(resolución interna de `pz_el_golpe_ritmico`)* | Puerta de La Tapera de Palito (Acto I) | Tenías abierto cómo ingresar un ritmo sin usar cronómetro. Solución estilo *duelo de banjo de Monkey Island 3*: Palito golpea desde adentro un compás clásico (ej. `PUM - PUM - CHAS - silencio`) que se **oye y se dibuja** con 4 íconos de tiza/luz. La barra inferior se convierte en **4 casilleros de un compás**: el jugador elige qué golpe va en cada tiempo (`Grave`, `Agudo`, `Púa`, `Silencio`) y aprieta **Responder**. Cero reflejos, 100% rítmico. | **Bajo:** 4 variables enteras (0–3) en AC + reproducción de 4 clips cortos en secuencia. |
| **3** | **Rescates por Instrumento (Desarmar el Loop)** | Rescates de Jim y Frames (Acto II) | Con Papá Cristian bastó darle play a un tango. Para que los rescates de **Jim** (batería) y **Frames** (guitarra) escalen y no repitan el mismo clic de MP3, que despertar a un músico exija **intervenir su instrumento**: ej. armar con objetos del taller un ritmo crudo que tape el beat cuadrado de Kelin Duma, o afinar/acoplar un amplificador hasta encontrar el acorde de su banda favorita (The Doors / Guns N' Roses). | **Medio:** reutiliza props del escenario con feedback sonoro inmediato. |
| **4** | **La Consola "Anti-Perfección" (Ensuciar la Toma)** ⭐ *La joya del Acto II/III* | Estudio de grabación — Grabar LA CANCIÓN | Toma la semilla genial de [idea_v06.md](../ideas/idea_v06.md) (*"el error como prueba de vida"*). La primera toma sale "perfecta" y la antena/sistema la filtra porque suena igual de limpia que la IA. Abrís una **consola de 4 pistas en primer plano** (Voz, Guitarra, Bajo, Batería) corriendo en *loop* sincronizado. Tenés que activarle **imperfecciones humanas reales** a cada canal: dejar la toma donde Tocho respira/tose antes de entrar, subir la saturación rota del ampli de Frames, desfasar un pelito el redoblante de Jim, meter ruido de púa. Escuchar cómo la canción cobra sangre real canal por canal mientras movés perillas es **adictivo, emocionante y clava la tesis del juego sin una sola palabra de sermón**. | **Muy bajo para lo que rinde:** 4 pistas `.ogg`/`.wav` en loop simultáneo cambiando volumen según switches de un menú AC. |
| **5** | **El Show en Vivo por Turnos (Duelo de Frontman)** ⭐ *Clímax de Tocho* | Tercer Acto / Debut en vivo ([npc_tocho.md](../personajes/npc_tocho.md) R24) | Decidiste que tocar en vivo sea un tramo grande y que Tocho jamás se animó a cantar frente a gente. ¿Cómo se juega cantar en vivo en un Point & Click? **Igual que el duelo de insultos de *Monkey Island* cruzado con *Stray Gods*:** la banda sostiene el riff base en loop infinito (sin apuro de tiempo); el público amnésico o Kelin tiran un obstáculo en cada vuelta, y el jugador elige **qué verso improvisar o qué gesto de frontman hacer** entre 3 opciones antes del próximo estribillo. Al principio a Tocho le aparecen opciones cobardes de oficinista (*"Bueno, en principio buenas noches…"* ) que enfrían la sala; el jugador tiene que romper su coraza eligiendo versos armados con lo que vivió en el viaje hasta poner a toda la multitud a cantar. | **Bajo-Medio:** conversaciones estándar de AC sobre música en loop por compases + barra de "Temperatura del Público" (Vúmetro). |

### 6.3. ¿Y en los primeros 30 minutos actuales conviene meter algo?
**No metas un minijuego grande nuevo en Felipe Solá** porque el tramo del gasoil ya es largo y tiene suficiente carga logística. Lo que sí te suma muchísimo por **costo casi cero** en el arranque es darle un **toque táctil al Reproductor MP3 (`item_mp3`)**: que abrir el MP3 en grande muestre una pantallita retro con *Play / Stop / Carpeta / Botón de Rayo* donde el jugador pueda escuchar pedacitos reales de los temas que va juntando (las bandas humanas invitadas, el tango de Gardel, y un jingle insoportable de Kelin antes de pisarlo). No traba el avance, funciona como *jukebox* jugable desde el minuto 5 y hace que la música esté viva en las manos del jugador todo el tiempo.

---

## 7. Hoja de Ruta Recomendada (Priorizada por Impacto / Costo)

> [!TIP]
> No hace falta rehacer nada de la arquitectura que ya levantaste en Unity. El **80% de la mejora de calidad** está en ajustes de escritura, condiciones de ActionLists y recorte fino.

### Prioridad 1 — *Quick Wins* de alto impacto y costo casi cero (1 a 2 días)
1. **Silenciar las pistas no pedidas de Wipi:** Condicionar `Wipi_pista_Jim` (y la pista del cajón del pendrive) para que Wipi **no spoilee el puzzle en automático**; moverlas exclusivamente al clic voluntario del jugador en el HUD (*"¿Qué hago ahora?"*).
2. **Cambiar el teléfono del kiosco de timer fijo a evento:** Que el primer `¡RIIIINNG!` en la estación se dispare apenas Cristian termina de examinar el tanque (o el remito), garantizando al 100% que ningún jugador rápido se pierda la pista visual.
3. **Podar el monólogo del Cajón 37 y el menú meta del Bidón:** Que la servilleta no se lea entera en voz alta (solo reacción de 2 líneas) y reemplazar el testamento de cuarta pared del bidón por una línea corta en personaje.
4. **Limpiar las incoherencias de fecha y localismos raros:** Sacar `"2026"` de la placa de la intro, reemplazar el chiste de Milei/Uber/OnlyFans del chofer por humor seco atemporal, y cambiar *"gasolina"* por *"nafta"* en el texto en español.
5. **Cerrar las opciones "zombies" en [DIALOGOS.md](../DIALOGOS.md):** Apagar o mutar *"Pa, ¿me prestás la camioneta?"* cuando ya te la prestó, y evitar que *"¿Eso es una bomba?"* y *"Jim, necesito esa bomba"* convivan encendidas a la vez.

### Prioridad 2 — Mejoras medianas que multiplican la calidad del Demo (3 a 5 días)
1. **Agilizar la llamada falsa (`pz_la_llamada_falsa`):** Si `LeyoRemito` está activo, mostrar los datos anotados en pantalla (o auto-discar el número agendado) y bajar el interrogatorio del chofer de 4 preguntas contables a 2 con opciones cómicas, para que el foco sea el *gag* de Wipi en "Despacho".
2. **Adelantar un micro-puzzle musical al primer bloque:** Para que los primeros 30 minutos cumplan la promesa de *A Rock Game*, sumar un pequeño gesto musical antes de López Lecube (por ejemplo, que para elegir el tango correcto del pendrive o destrabar el parlante haya un mínimo reconocimiento auditivo/rítmico jugable, no solo un clic de inventario).
3. **Recuperar el tono oficinista de Cristian en Felipe Solá** y darle 3 líneas con su rasgo explosivo-educado a **Frames** en el taller.
4. **Volver a la prueba interactiva de Wipi (*"¿Quién es Kelin Duma?"* con 3 respuestas)** en vez del *"Charly García / Dios"* automático, ganando agencia para el jugador y comprensión 100% global.

### Prioridad 3 — Decisiones estratégicas de producto antes de mostrar afuera (Kickstarter / Steam)
1. **Definir el corte exacto del Demo:** Si el demo para inversores/jugadores apunta a 30–40 minutos, **cerrar el demo en la pared secreta de La Tapera** (cuando Cristian se viste de rockero, suena el primer tema de rock real y se abre el arsenal) ya funciona como un *cliffhanger* espectacular y te ahorra tener que comprimir La Sede + Cementerio adentro de la misma sentada. (O bien aceptar formalmente un demo largo de ~75 min).
2. **Blindar legalmente al Club 27:** Decidir nombres/rasgos paródicos antes de grabar voces definitivas y lanzar página de Steam.
3. **Definir la narrativa pública sobre IA:** Alinear el discurso del devlog/campaña (*prototipado asistido → financiación para reemplazar con arte y música 100% humana*) con el corazón moral de `#SAVETHEMUSIC`.

---

## REVISIÓN 1 — Estado luego de la primera tanda de correcciones (2026-11-29)

> [!IMPORTANT]
> Todos los cambios aprobados en esta iteración quedaron aplicados y sincronizados **tanto en el proyecto de Unity** (`ARG2026`) **como en la documentación del GDD** (`arg-studio`), con validación limpia de [validar.py](../../scripts/validar.py) (`0` errores y `0` avisos nuevos en [DIALOGOS.md](../DIALOGOS.md) y [saberes.json](../saberes.json)).

### 1. Cambios implementados y cerrados (✅)

| Bloque | Punto | Cómo quedó implementado (Unity + GDD) |
|---|---|---|
| **Prioridad 1.1** | **Silenciar spoilers automáticos de Wipi** | Wipi dejó de interrumpir sola al preguntar por el tango del caballo (`Assets/ARG2026/Scenes/CasaPadresCristianInterior.unity`) y al mirar/usar el tanque de la ambulancia (`Assets/ARG2026/Scenes/EstacionFelipeSola.unity`). Ambas pistas (*pendrive en el cajón del mueble* y *visitar a Jim por sus compras de internet*, activando `WipiMandoALoDeJim` + `LoDeJimEnMapa`) ahora viven únicamente bajo demanda en `Assets/ARG2026/UI/WipiHUD/WipiHUD_Pista.asset` (*«¿Qué hago ahora?»*). |
| **Prioridad 1.2** | **Teléfono de la estación por evento** | En `Assets/ARG2026/Scenes/EstacionFelipeSola.unity`, `Telefono: suena` se dispara en el acto la primera vez que Cristian examina el tanque de la ambulancia o el remito en el seteo 2 (si `VioQueElTelefonoLoDistrae` aún es falso). El temporizador de fondo quedó en `120 s` como respaldo y se pulió la deducción de Cristian. |
| **Prioridad 1.3** | **Cajón 37, sticker del MP3 y menú meta del Bidón** | En `Assets/ARG2026/ActionLists/Morgue/Cajonera_Abrir.asset` Cristian ya no recita los 6 pasos de la servilleta: reacciona en 2 líneas cortas y las esperas bajaron de `2,5 s` a `1,2 s`. En `Assets/ARG2026/ActionLists/Inventario/Examinar_reproductor.asset` se ajustó el sticker del BAR 27. En `Assets/ARG2026/Scenes/CasaPadresCristianFrente.unity` quedó la línea elegida: *«Agarrarlo igual. Juego aventuras gráficas desde los noventa: todo sirve.»* / *«Dejarlo ahí. No voy a entrar a ver a papá abrazado a un bidón vacío.»*. |
| **Prioridad 1.4** | **Fecha del Evento, «nafta» y nuevos chistes del chofer** | Se quitó *«2026»* de la placa del 14 de octubre en [2026-11-03_intro_textos_trailer.md](../debates/2026-11-03_intro_textos_trailer.md). Papá ahora dice *«Nafta no le pongas»*. En `Assets/ARG2026/Scenes/EstacionFelipeSola.unity` se reemplazó Milei por **A5 — Cínico con su propio jefe** (*«¿Para quién trabajás?»*) y Uber/OnlyFans por **7 — Contabilidad creativa** (*«¿Dónde está la persona que atiende acá?»*, con el muerto perdido camino a Darregueira: *«Les voy a decir que era cremación y hubo viento.»*). |
| **Prioridad 1.5** | **Cierre de opciones zombis y solapadas** | Se apagan al resolverse *«Pa, ¿me prestás la camioneta?»*, *«¿Eso de abajo de la pata es una bomba?»* (nueva global `JimVioBomba`), *«Jim, necesito esa bomba.»* y *«Jim, ¿me prestás la moto?»* (nueva global `JimPidioMoto`). Las dos opciones sobre la bomba nunca aparecen juntas en `Assets/ARG2026/Scenes/CasaJimInterior.unity`. |
| **Nuevo (autor)** | **Traje roto y manchas de sangre del piano** | Papá sigue sin notarlo por estar absorbido por la tele, pero al verlo por primera vez reaccionan brevemente **Wipi** (*«¿Qué te pasó en el traje, hermano? ¿Y esas manchas de sangre? Parece que te peleaste con un acoplado.»*), **Frames y Jim** (*«¿Venís de un casamiento o de un choque en cadena?»* / *«No me ensucies el piso del taller que limpié en febrero.»*) y **el chofer de la estación** (global `ChoferSaludoEstacion`: *«Mientras no te me mueras acá y me hagas llenar otra planilla, todo bien.»*). Documentado también en [npc_tocho.md](../personajes/npc_tocho.md). |
| **Prioridad 2.1** | **Llamada falsa agilizada (`pz_la_llamada_falsa`)** | En `Assets/ARG2026/Scenes/CasaJimExterior.unity`, con `NumeroEstacion` activo, `Usar` el teléfono público disca **492012** en un clic (sin teclado numérico repetido) y condensa el interrogatorio de 4 menús a **2 menús** (`Llamada: quién` → `Llamada: reclamo`, con *«Dos mil litros de gasoil. Pedido 3421.»* entre distractores cómicos) + `Llamada: final` (*«Le paso con Despacho.»*). |
| **Prioridad 2.3** | **Unificación del tono de Cristian (adiós «tono oficinista»)** | Por decisión canónica del autor, Cristian mantiene **un solo tono en todo el juego** porque ya recuperó la memoria en el BAR 27. Se eliminaron las muletillas de oficina (*«en principio»*, *«planilla de Excel»*, *«pongo voz de oficina»*) en `Assets/ARG2026/ActionLists/Morgue/Intercomunicador_Hablar.asset` (donde ahora se aclara que el intercomunicador roto saca «voz de lata», tapando de paso el bache de por qué el chofer no le reconoce la voz después), en `Assets/ARG2026/Scenes/CasaJimExterior.unity` y en toda la documentación del GDD ([npc_tocho.md](../personajes/npc_tocho.md), [secundarios.md](../personajes/secundarios.md), [idea_v06.md](../ideas/idea_v06.md), [modo_demo.md](../modo_demo.md), [demo_puzzles.md](../demo_puzzles.md)). |

---

### 2. Pendientes para las próximas iteraciones (⏳)

1. **Prioridad 2.2 — Micro-puzzle o gesto musical en el primer bloque *(dejado en pendiente por el autor)*:** Evaluar si sumar una interacción musical corta antes de López Lecube (o el *jukebox* táctil del MP3 de la sección 6.3) para que la música sea jugable más temprano.
2. **Prioridad 2.4 — Prueba de memoria de Wipi (*Charly García / «Dios.»*) *(dejado en pendiente por el autor)*:** Revisar más adelante si se mantiene tal cual, se le da elección al jugador o se adapta pensando en público internacional.
3. **Personalidad de Frames en lo de Jim *(remanente menor de 2.3)*:** Hoy Frames ya interviene en el saludo por el traje roto; queda ver si más adelante querés sumarle un cruce propio con su rasgo explosivo-educado cuando entren los puzzles de rescate del Acto II.
4. **Detalles finos detectados en el análisis general *(por si querés atacarlos en Revisión 2)*:**
   - **Morgue (`pz_leer_la_planilla` / `pz_cambio_de_ficha`):** Revisar si las fichas ya muestran *«Pérez, Juan — Destino: Darregueira (vía Felipe Solá)»* y un detalle físico en la camilla para que el cambio de ficha sea 100% deducible sin prueba y error.
   - **Pata chueca de la mesa de Jim (`pz_el_control_de_la_mesa`):** Evaluar si conviene aceptar también el `control sin pilas` como calza válida (o justificar por altura/forma por qué solo calza la billetera).
   - **Prioridad 3 (Estrategia de Demo / Kickstarter):** Corte exacto del Demo, nombres/parodia del Club 27 y discurso público sobre el uso de IA en prototipado.

---

## REVISIÓN 2 — Contraste con auditoría externa y cierre de Prioridad 2 (2026-11-30)

> [!IMPORTANT]
> Tras evaluar [2026-11-29_auditoria_externa_la_babosa.md](2026-11-29_auditoria_externa_la_babosa.md), quedaron aplicadas en Unity y en el GDD las decisiones aprobadas por el autor y validado todo con [validar.py](../../scripts/validar.py) (`0` errores y `0` avisos nuevos en [DIALOGOS.md](../DIALOGOS.md)). Con esta tanda **quedan cerradas todas las tareas de Prioridad 1 y Prioridad 2**.

### 1. Cambios implementados y decisiones cerradas (✅)

| Punto | Decisión | Cómo quedó en Unity y GDD |
|---|---|---|
| **1. `ServilletaPaso1`** | **Aprobado** | Se eliminó el tachado prematuro del `Cutscene: OnStart` de las 6 escenas de Felipe Solá (`Assets/ARG2026/Scenes/CasaPadresCristianFrente.unity`, `Assets/ARG2026/Scenes/CasaPadresCristianInterior.unity`, `Assets/ARG2026/Scenes/EstacionFelipeSola.unity`, `Assets/ARG2026/Scenes/CasaJimInterior.unity`, `Assets/ARG2026/Scenes/CasaJimExterior.unity` y `Assets/ARG2026/Scenes/PasilloCasaJim.unity`) y se movió a `Wipi: se da cuenta`, para que *«1. Buscá a Wipi»* recién se tache al encontrarlo. Actualizado también en [item_servilleta.md](../../output/items/item_servilleta/item_servilleta.md). |
| **2a. Preescucha local en MP3** *(cierra Prioridad 2.2)* | **Aprobado *(sin gesto animado de Papá)*** | En `Assets/ARG2026/Scripts/Reproductor/ReproductorMP3.cs` y `Assets/ARG2026/Scripts/Reproductor/PantallaReproductor.cs` se sumó preescucha local cuando no hay parlantes hackeados en la escena: al elegir un tema en la pantalla del reproductor suena ahí mismo (atenuando la música de fondo y a Kelin mientras el menú está abierto, y deteniéndose al cerrar o al apuntar el rayo). No se agregó animación de dedos en Papá. |
| **2b. Prueba de Charly García** *(cierra Prioridad 2.4)* | **Aprobado** | Se conserva *«¿Quién es Charly García?» / «Dios.»* y en `Wipi: se da cuenta` (`Assets/ARG2026/Scenes/CasaPadresCristianInterior.unity`) Wipi responde *«¡Humo blanco, hermano! Listo, sos vos: acá ya nadie se acuerda de un solo músico.»*, dejando clara la regla en cualquier idioma sin perder identidad local. |
| **3a. Quedarse a escuchar el tango con Papá** | **Aprobado** | Al final de `Papá escucha el parlante` (`Assets/ARG2026/Scenes/CasaPadresCristianInterior.unity`), Papá pregunta *«¿Te quedás un ratito a escucharla conmigo?»* (`Papá: ¿te quedás a escuchar?`), permitiendo elegir entre quedarse `5,5 s` en silencio compartiendo el bandoneón (*«Dale, pa. Un ratito.»*) o escaparse enseguida con un trámite (*«Después, pa. Ando a las corridas con un trámite.»*). |
| **3b. Frames y el mate en la calza** *(cierra remanente de 2.3)* | **Aprobado** | En `Calza: cambiar por la billetera` (`Assets/ARG2026/Scenes/CasaJimInterior.unity`), Frames sostiene la mesa y mete su arranque educado-explosivo (*«Sacala tranquilo, yo te sostengo la mesa.»* → *«¡EL MATE!»* → *«…Disculpá. Me puse nervioso. Ahora sí.»*). |
| **4. Remito en llamada y notas de `npc_kelin_duma.md`** | **No aplicar** | Por decisión del autor, la llamada falsa y [npc_kelin_duma.md](../personajes/npc_kelin_duma.md) quedan como están. |
| **5. Cotejo A/B de Kelin vs. ensayo de La Babosa** | **Descartado (⚫)** | Se descarta formalmente la propuesta de la auditoría externa de hacer un puzzle de comparación A/B entre un tema de Kelin y un ensayo privado de La Babosa en el Acto II, porque subrayaría el vínculo íntimo antes de tiempo y arruinaría la revelación del clímax de que Kelin es Axel. Registrado en [felipe_sola_gasoil_paso_a_paso.md](../walkthroughs/felipe_sola_gasoil_paso_a_paso.md). |

---

### 2. Verificación consolidada de estado de todo el documento (al 2026-11-30)

Al cruzar las secciones 2 a 7 del análisis original contra `REVISIÓN 1` y `REVISIÓN 2`, este es el tablero real de situación:

#### A. Cerrado e implementado en Unity + GDD (✅)
- **Prioridad 1 completa (1.1 a 1.5):** Spoilers automáticos de Wipi movidos al HUD bajo demanda; teléfono de la estación disparado por evento al examinar tanque/remito; Cajón 37 podado a 2 líneas (`1,2 s`), sticker del MP3 del BAR 27 y menú noventoso del bidón; placa de intro sin `"2026"`, `"Nafta"` en vez de `"Gasolina"`, nuevos chistes atemporales del chofer (*Cínico con su propio jefe* y *Contabilidad creativa / cremación con viento*); opciones zombis y solapadas apagadas (`camioneta`, `bomba`, `moto`).
- **Coherencia visual-narrativa nueva (autor):** Reacciones breves al traje roto y manchado de sangre del accidente del piano en Wipi, Frames/Jim y el chofer de la estación (Papá no se da cuenta por la tele).
- **Prioridad 2 completa (2.1 a 2.4):** Llamada falsa agilizada (discado `492012` en un clic + 2 menús `quién` y `reclamo`); **preescucha local en el MP3** (`ReproductorMP3.cs` / `PantallaReproductor.cs`); unificación canónica de **un solo tono de voz** para Cristian en todo el juego + «voz de lata» en el intercomunicador roto + **beat emocional con Papá** (*«¿Te quedás un ratito a escucharla conmigo?»*) + **gag educado-explosivo de Frames** con el mate en la calza; prueba de Wipi (*Charly García / «Dios.»*) aclarada para cualquier idioma.
- **Estado de la servilleta:** `ServilletaPaso1` corregido para tacharse recién al reencontrarse con Wipi en el living, no en los `OnStart` del pueblo.

#### B. Descartado o dejado sin cambios por decisión del autor (⚫)
- **Dos tonos de voz / «tono oficinista» de Cristian:** Eliminado del canon (Cristian ya recuperó la memoria en el BAR 27).
- **Gesto animado de dedos de Papá:** Descartado por costo/escala y respeto al personaje homenaje.
- **Puzzle A/B en Acto II (Kelin vs. ensayo íntimo de La Babosa):** Descartado para no quemar antes del clímax que Kelin es Axel.
- **Mostrar el remito durante la llamada / limpiar notas históricas de `npc_kelin_duma.md`:** Dejado como está por indicación del autor.

#### C. Únicos pendientes reales de acá en adelante (⏳)
1. **Playtest corrido en Unity Editor (Morgue → Salida a López Lecube):** Probar de punta a punta tiempos, preescucha del MP3 (recordando activar `SwitchPowerHUD` o pasar `EncendidoAlArrancar = true` antes de compilar un build) y rutas alternativas (visitar a Jim antes de la estación, cortar en la llamada, etc.).
2. **Detalles menores opcionales en Morgue / Taller (solo si saltan en el playtest):**
   - El arte gráfico de la planilla de la morgue todavía tiene impreso `2026` en filas secundarias; y si se aprieta `READY` con peso pero ficha equivocada se puede evaluar si alcanza el feedback actual o suma media línea del chofer.
   - Evaluar en playtest si algún jugador insiste con el `control sin pilas` como calza en lo de Jim (hoy ya responde *«Del control solo me sirven las pilas»*).
   - `esc_pasillo_casa_jim` sigue sin puzzle propio (funciona como paso de tránsito).
3. **Producción del siguiente bloque jugable (López Lecube — Iglesia y La Tapera):** Órgano cooperativo sin reloj (`pz_el_organo`), golpe rítmico por pasos (`pz_el_golpe_ritmico`), prueba de Palito verificando que no pregunte nada inaccesible y apertura de la pared secreta (`pz_la_pared_secreta`).
4. **Prioridad 3 (Decisiones estratégicas de producto antes de campaña / tienda pública):**
   - Confirmar el corte oficial del Demo (La Tapera como cierre recomendado).
   - Definir nombres/rasgos paródicos del BAR 27 por derechos de imagen.
   - Alinear la comunicación pública del proceso de arte/audio humano frente al prototipado (`#SAVETHEMUSIC`).

---

## REVISIÓN 3 — Verificación automatizada de C.1 / C.2, Unity CLI y Corte Oficial de la Demo (2026-11-30)

### 1. Verificación técnica y simulación de juego completa (`C.1` y `C.2`)

| Qué se verificó | Resultado y hallazgos corregidos |
|---|---|
| **Compilación C# real (`Assembly-CSharp.csproj`)** | `dotnet build` ejecutado contra las librerías de Unity `6000.6.0f1` y `AC.dll`: **`0` errores** en todo el proyecto (incluyendo `Assets/ARG2026/Scripts/Reproductor/ReproductorMP3.cs` y `Assets/ARG2026/Scripts/Reproductor/PantallaReproductor.cs`). |
| **Auditoría de grafos en los 69 archivos `.unity` y `.asset`** | Se verificaron saltos `skipAction`, referencias a `Conversation` / `DialogueOption`, `ActionSpeech` y textos residuales. Se detectó y **corrigió un bug real en `Assets/ARG2026/Scenes/Morgue.unity`**: `Camilla derecha: Arrastrar` tenía `skipAction: -1` en la rama negativa de la servilleta (abortaba en silencio en vez de decir la pista *«no me voy sin mis cosas»*); quedó apuntando a `skipAction: 1`. También se limpiaron los últimos cuatro *«en principio»* que habían quedado en `Assets/ARG2026/Scenes/Morgue.unity` e `Assets/ARG2026/ActionLists/Morgue/Intercomunicador_Ready.asset`, más cuatro nodos huérfanos viejos en `Assets/ARG2026/Scenes/EstacionFelipeSola.unity`. |
| **Detalles de `C.2` en Morgue y Taller de Jim** | • **Feedback de `READY` en Morgue:** Ya estaba implementado en `Assets/ARG2026/ActionLists/Morgue/Intercomunicador_Ready.asset` tanto para plataforma vacía como para peso con ficha equivocada (*«Peso hay, sí, pero el chip de la ficha no coincide con el traslado…»*).<br/>• **Control sin pilas en pata chueca:** En `Assets/ARG2026/Scenes/CasaJimInterior.unity` (`147781956`) ahora justifica físicamente por qué no sirve de calza: *«El plástico es muy finito y baila debajo de la pata. Del control solo me sirven las pilas.»*<br/>• **Arte de [planilla-traslados.png](../../output/escenarios/esc_morgue_penna/planilla-traslados.png):** La fila clave de Juan Pérez ya dice `28372505 · Felipe Sola · TODAY` (deducible al 100%). Solo quedan fechas `/2026` escritas a mano en cuatro filas secundarias de relleno, sin impacto en el puzzle (retocar la imagen solo si más adelante querés sacar todo número de año). |
| **Simulación de punta a punta de 3 rutas completas** | Se corrió un intérprete de estado sobre los YAML reales de AC cubriendo: **(1) Ruta completa Morgue → Salida a López Lecube** (probando también errores: arrastrar camilla temprano, `READY` vacío y con ficha mal, rock antes de tango, cortar en la llamada e intentar irse en la camioneta sin levantar a Wipi del teléfono), **(2) Exploración temprana a lo de Jim antes de pisar la estación en seteo 2**, y **(3) Ruta rápida sin agarrar el bidón al inicio y eligiendo la excusa del trámite con Papá**. Las 3 rutas pasaron **al 100% sin bloqueos ni *dead ends***. |
| **Unity CLI + `com.unity.pipeline`** | Se localizó el binario oficial en `/Applications/Unity Hub.app/Contents/Resources/unity` y se ejecutó `unity pipeline install` sobre `ARG2026`, dejando instalado `"com.unity.pipeline": "1.0.1"` en `Packages/manifest.json` (al reiniciar/recargar el Unity Editor abierto ya queda activo el servidor directo de `unity command`). |

---

### 2. Decisión canónica cerrada: Corte oficial de la Demo (📗 autor, 2026-11-30)

- **Dónde corta oficialmente la Demo:** En la **Iglesia de López Lecube (`esc_iglesia_lopez_lecube`)**, exactamente **cuando Cristian toca de forma correcta las notas de *Por una cabeza* en el órgano (`pz_el_organo`) y se abre la puerta secreta**.
- **Por qué cierra redondo a nivel diseño y producción:**
  1. Incluye música ejecutada por el jugador como clímax jugable del Demo (pagando toda la cadena de pistas del tango del caballo).
  2. Ya demuestra el *loop* central del juego en Felipe Solá (despertar a Papá Cristian con el MP3).
  3. Termina arriba en un *cliffhanger* clásico de aventura gráfica cuando se abre el pasaje oculto, ahorrando producir La Tapera, Palito, La Sede y el Cementerio antes de salir a buscar financiación.
- Documentado como canon en [modo_demo.md](../modo_demo.md) y [demo_puzzles.md](../demo_puzzles.md).

### 3. Cronología oficial de 6 meses y origen de La Babosa (📗 autor, 2026-11-30)

- **Línea de tiempo unificada:** Cristian vivía en **Felipe Solá** con sus padres y **armó La Babosa ahí mismo en el pueblo** (banda con potencial y buenos discos, pero sin debutar nunca en vivo por el pánico escénico de Cristian). **Hace 6 meses** ocurrió el Evento: la banda se apagó sin conflicto y Cristian se fue a trabajar de administrativo a **Bahía Blanca**, dejando a sus padres y a Wipi. Medio año después lo aplasta el piano confiscado y vuelve del BAR 27 (que lleva 6 meses sin regalías, al borde del cierre antes del debut mundial de Kelin).
- **Aplicado en Unity (`Assets/ARG2026/Scenes/CasaPadresCristianInterior.unity`) y GDD ([npc_tocho.md](../personajes/npc_tocho.md), [npc_papa_cristian.md](../personajes/npc_papa_cristian.md), [npc_kurt.md](../personajes/npc_kurt.md), [idea_v06.md](../ideas/idea_v06.md), [modo_demo.md](../modo_demo.md), [felipe_sola_gasoil_paso_a_paso.md](../walkthroughs/felipe_sola_gasoil_paso_a_paso.md)):**
  - Se reemplazaron las 5 referencias a *«años»* del living por *«meses»* / *«seis meses»*.
  - En `Papá escucha el parlante`, apenas recupera la memoria, Papá le pregunta *«Che, hijo… ¿y a vos cómo te está yendo en la oficina en Bahía?»*, y Cristian le contesta con doble sentido ácido sin contarle que murió (*«Bárbaro, pa. Me mato laburando.»* / *«Café quemado, planillas eternas y unas ganas bárbaras de que me caiga un piano encima.»* — **Papá:** *«Qué humor tenés, nene. Por lo menos no dejaste de ser vos.»*).
  - Re-validado con [playtest_simulator.py](file:///Users/marcoustarroz/.gemini/antigravity/brain/e30eec12-a85b-405b-b98a-1e9b23283538/scratch/playtest_simulator.py) (3/3 rutas OK) y [validar.py](../../scripts/validar.py) (`0` errores).

---

### 4. Qué queda abierto ahora para terminar la Demo

1. **En Unity Editor:** Aceptar recargar `Morgue.unity` (o reiniciar una vez el Editor para que levante `com.unity.pipeline` `1.0.1`) y recordar prender el switch `POWER` del HUD al probar audio (`Assets/ARG2026/Scripts/HUD/SwitchPowerHUD.cs`).
2. **Construir la única escena que falta para completar la Demo:** **`esc_iglesia_lopez_lecube` (`pz_el_organo`)** — libro de partituras numéricas + órgano donde al tocar las notas de *Por una cabeza* se abre la puerta secreta y salta la placa final de la Demo.
3. **Prioridad 3 restante (campaña / tienda):** Nombres/parodia del BAR 27 y texto de transparencia sobre prototipado vs. arte/música humana final.
