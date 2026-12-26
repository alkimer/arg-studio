# Historia Macro — La Babosa: save the music

> **Estado (2026-12-01): esta es la biblia.** Si algo no está escrito acá, no es canon. Las secciones
> 1 a 8 se llenaron el 2026-12-01 por pedido del autor, moviendo **solo lo aprobado** (📗/🟢) desde
> `gdd/ideas/idea_v06.md`, las fichas de `gdd/personajes/`, los walkthroughs y lo implementado en
> Unity. Lo que sigue abierto se marca 🟡 (propuesta) o 🔴 (falta decidir) y nunca se trata como canon.
>
> **Orden de autoridad cuando dos fuentes chocan:**
> 1. **Unity** (lo implementado), leído en `gdd/DIALOGOS.md`, que se genera desde las escenas.
> 2. **Este archivo.**
> 3. El paso a paso vigente de cada tramo (`gdd/walkthroughs/felipe_sola_gasoil_paso_a_paso.md`).
> 4. Las fichas de `gdd/personajes/` y `gdd/entidades.json`.
> 5. Todo lo demás (`gdd/ideas/`, `gdd/debates/`, `gdd/opiniones/`, walkthroughs viejos) es
>    **historial o propuesta**.
>
> Si Unity cambia algo que este archivo dice, se corrige acá en la misma sesión.

## 1. Pitch

📗 Cristian "Tocho" Gutiérrez, 44 años, ex líder de una banda de rock barrial que nunca se animó a
tocar en vivo, muere aplastado por un piano confiscado por la policía del arte. En el BAR 27, cinco
rockstars muertos a los 27 que llevan seis meses sin cobrar regalías le ofrecen volver a la vida con
una misión: reunir a La Babosa, grabar una canción que valga la pena y pasarla al aire en la radio
de Kelin Duma, el único artista del planeta, para que el mundo vuelva a escuchar **la música**
(#SAVETHEMUSIC). Lo que no sabe es que detrás de Kelin hay un modelo de IA y, detrás del modelo, el
bajista de su propia banda.

*(Cada pieza está aprobada: el detonante, el trato y la misión de la servilleta. La redacción de este
párrafo es nueva: si el autor la quiere cambiar, se cambia acá.)*

## 2. Tono y género

- **Género:** 🟢 aventura gráfica point & click de comedia, estilo LucasArts.
- **Registro de humor:** 🟢 ácido, rockero, a lo *Monkey Island*.
  - **Humor negro sin consecuencia** (R2): el gag de los muertos de 27 no se cobra en la trama.
  - **Violencia de comedia** (R3): el captador noquea y embolsa, en registro cartoon.
  - **Absurdo burocrático:** el más allá con expedientes y departamentos, el Evento con su feriado y
    su monumento, la morgue con planillas y fichas con chip.
  - **El chiste es con Tocho, nunca a costa de él** (ver `npc_tocho.md` sección 9).
  - 📗 **Todo chiste respeta la lógica interna de la situación**, y las reacciones de los NPC siguen
    lo que saben y lo que quieren (autor, 2026-11-18).
- **Idioma de los diálogos:** 📗 voseo sí, argentinismos no (autor, 2026-11-26). Los chistes centrales
  se tienen que entender en cualquier país: por eso la prueba de Wipi es la lamparita y no Charly
  García, y el tango es «uno sobre una carrera de caballos» (autor, 2026-11-30).
- **Marcas y personas reales:** 📗 la distribuidora de combustible es **PampaPetrol**, ficticia (antes: YPF y, por unas horas, PetroPampa; autor,
  2026-12-01). 📗 **La estación de servicio es Isaura** y se queda así (autor, 2026-12-01). 🟡
  *Propuesta sin votar:* ninguna otra marca real en pantalla. Las personas reales que murieron hace más de un
  siglo van con su nombre; las que tienen herederos que controlan la imagen, con nombre guiñado
  (autor, 2026-09-30).
- **Referencias declaradas:** 🟢 point & click **estilo LucasArts**, con *Monkey Island* como registro
  de diálogo (autor, 2026-11-26); *Thimbleweed Park* y *Loom* como referencias de interfaz (R15, R16).
  El resto de los juegos de comparación está en `gdd/referencias/benchmark.md`.
- 🔴 **Sin decidir:** cuánto humor político explícito.

## 3. Universo y época

- **Lugar y época:** 🟢 **presente, Argentina.** Geografía real de **Bahía Blanca y su zona**
  (`gdd/locaciones.md`): el Hospital Penna, Felipe Solá, López Lecube. No existe "Peronia" (autor,
  2026-10-07).
- **Reglas de la tierra** 🟢 *(R5)*:
  - Existe **un solo modelo de IA** capaz de generar música. Axel Kirchof lo encontró en la deep web.
    Es único, solo él lo tiene y genera canciones **adictivas y únicas**. Quién lo construyó no se
    sabe, y nadie en el juego lo averigua.
  - 📗 **IMPACTO FM tiene dos antenas** (autor, 2026-12-16): la vieja, de la FM del pueblo, y la que montó Axel
    para el Evento. **Todas las radios del mundo están enganchadas a la señal de IMPACTO FM**, por obra de Axel.
  - El modelo **está enchufado a la antena ~~de IMPACTO FM~~ que montó Axel en IMPACTO FM** y genera y emite desde ahí. **Modelo y
    Amnesia Soundwave son lo mismo.** La música de plástico **monopolizó las radios, las redes y las
    plataformas** (garchify).
  - La amnesia es **adicción más saturación total**. Nada sobrenatural.
  - **La música real**, de cualquier género, desapareció. La **policía del arte** confisca, destruye y
    encarcela, y está **sobornada por Axel**. **Se borró todo de internet.**
  - **El Evento:** el día en que se encendieron las antenas. Todos usan el nombre y **nadie recuerda
    qué pasó**.
  - 📗 **Cronología oficial** (autor, 2026-11-30): **pasaron 6 meses** entre el Evento y la muerte y
    regreso de Cristian. En ese semestre se impuso el monopolio de Kelin Duma y el BAR 27 se quedó
    sin regalías.
  - Los que olvidaron son **AMNÉSICOS**. Los que conservan la memoria, **REMEMORANTES**: son un
    puñado y viven escondidos de la policía del arte (autor, 2026-10-07).
  - 📗 **Hay excepciones que el Evento no tocó:** Wipi, la planta (autor, 2026-11-13).
  - 📗 **La música real despierta a un amnésico:** el tango que le gustaba le devuelve la memoria a
    Papá. Es el loop central de la demo.
    - **Grabada en estudio**, con instrumentos reales: despierta a quien ya gustaba de esa canción.
    - **En vivo:** despierta a cualquiera que ya amaba la música (autor, 2026-12-16).
- **Reglas del más allá** 🟢 *(R2–R3)*:
  - Compartimentado **por causa de muerte**, con expediente y papeleo. Departamentos que viven de su
    clientela: el Salón de los Decapitados, la Gran Galería de Arte, el BAR 27…
  - Cada departamento **capta clientes en la calle**. El BAR 27 reparte palazos.
  - Un departamento puede **reclamar a un muerto por tecnicismo**, si lo tiene adentro antes de que
    se firme el expediente.
  - **La moneda del cielo son las regalías.** Seis meses sin cobrar y el bar quiebra.
  - **Un fantasma se sostiene mientras se lo recuerde.** Brian Jones está medio borrado; Hendrix,
    nítido.
  - Los muertos **no pueden actuar sobre la tierra**.
  - 📗 **Lo que saben de los vivos les llega por algunos médiums**, y es información parcial: el BAR 27
    no sabe que Kelin Duma es Axel (autor, 2026-12-16).
- **Qué es normal para los habitantes** *(resumen de las reglas de arriba)*: una sola radio, un solo artista, una tele que hipnotiza, y
  nadie que note que falta algo. El cuerpo sí lo nota: queda una tristeza sin nombre.

## 4. Protagonista

Ficha completa: `gdd/personajes/npc_tocho.md`.

- **Nombre / id:** 📗 **Cristian Gutiérrez, "Tocho"**, 44 años · `npc_tocho`.
- **Origen:** 📗 de **Felipe Solá**. Vivía en la casa de sus papás y ahí armó **La Babosa**, una banda
  con potencial y buenos discos. Tras el Evento, hace 6 meses, se fue a trabajar de administrativo a
  **Bahía Blanca** y dejó a sus papás y a Wipi (autor, 2026-11-30).
- **Deseo:** 📗 al principio, **sin objeto**: está triste y no sabe qué le falta. El objetivo llega de
  afuera, con el trato del BAR 27. Debajo, sin poder nombrarlo: que algo le importe otra vez.
- **Herida:** 📗 *(R5)* **un duelo sin objeto.** La Babosa no se rompió por una pelea: la música dejó
  de existir. Aun así el cuerpo se acuerda de que su destino era otro.
- **Defecto:** 📗 *(R23)* **se esconde en la logística.** Ante un beat emocional, ofrece un plan;
  consigue, organiza y calcula la vuelta, así no le toca exponerse. Es el defecto que el point & click
  premia, y por eso se juega: en el final lo único que sirve es pararse adelante y cantar.
  - 📗 *(R24)* **Era el líder y nunca tocó en vivo.** Hubo giras y no hubo shows. Es la deuda vieja
    que la banda le cobra.
  - 📗 En el clímax, Axel sin la máscara le tira: *«Igual te vino bien el Evento.»* Se dice una vez,
    nadie lo confirma y no es la tesis del juego.
- **Voz:** 📗 **un solo tono en todo el juego** (autor, 2026-11-29). Recupera toda la memoria de golpe
  en el BAR 27, así que desde la morgue habla con su propia voz: ácida, rápida, seca, irónica, con
  calle y cansancio de 44 años. No hay «tono oficinista». En La Tapera cambia de ropa, no de manera
  de hablar.
- **Descripción visual:** 📗 **look rollinga, rock barrial**, cuerpo de 44 años (nada de arrugas
  borradas). En la demo lleva el **traje roto** ~~y manchado de sangre~~ *(sin sangre, autor 2026-12-07)* del accidente del piano; Papá no
  lo nota porque está hipnotizado con la tele, pero Wipi, Jim, Frames y el chofer sí se lo comentan.

## 5. Antagonista / fuerza opositora

Ficha completa: `gdd/personajes/npc_kelin_duma.md`.

- **Nombre / id:** 📗 **Axel Kirchof**, disfrazado de **"Kelin Duma"** · `npc_kelin_duma`. 🟡 Candidata a
  pista: «Kelin Duma» era el nombre de la camioneta de La Babosa (`npc_kelin_duma.md`, pista D).
- **Quién es:** 📗 el **bajista** de La Babosa (autor, 2026-11-14). Nació en Felipe Solá, como Tocho:
  se conocen de chicos. Pasó por varias bandas buscando fama y plata, no por amor a la música.
  📗 **Apostó a La Babosa y vio que nunca iba a llegar a nada por el pánico escénico de Cristian**
  (autor, 2026-12-09). Ahí encontró el atajo.
- **Objetivo propio:** 📗 *(R6)* que lo escuchen. Es el hombre más rico del mundo por las regalías y
  con eso soborna a la policía del arte. Su motivo es **arribismo y resentimiento de carácter**:
  📗 siempre fue un resentido, con hambre de fama y envidia (autor, 2026-12-09). El pánico de Cristian
  no lo volvió así: es la excusa que él se cuenta. Culpar a Cristian es **la versión de Axel**, no la
  tesis del juego.
- **Por qué es el espejo del protagonista:** 📗 la envidia de Axel es la del que miraba a alguien que
  *tenía la voz y no la gastaba* (`npc_tocho.md`). 🟡 *Redacción propuesta:* Tocho no se anima a
  exponerse; Axel se expone, pero con una máscara y con una voz que no hizo nadie.
- **Reglas de la revelación:** 📗 *(R6)*
  - **Tiene cuerpo, y es el de Axel**, disfrazado: 📗 corte de pelo nuevo, lentes negros, maquillaje
    y ropa de escenario (autor, 2026-12-09; ~~peluca~~). El
    disfraz solo tiene que engañar a Tocho, porque nadie más recuerda a La Babosa.
  - Se **borró a sí mismo** con su propia máquina y montó una **lápida falsa** en el cementerio de
    Felipe Solá. 📗 **Fingió su muerte unos meses antes del Evento** (autor, 2026-12-09). 🔴 Falta
    inventar **cómo** la fingió.
  - **No sabe que Tocho volvió hasta el clímax.** Se quita el disfraz en el clímax y se enteran
    Tocho y el jugador a la vez.
  - La revelación tiene que ser justa: pistas obligatorias, el **gesto de la mano izquierda** en un
    videoclip y la **lápida sospechosa**. 🟡 La tercera, sin elegir (candidatas en la ficha).
- **Descripción visual:** 📗 estética **pop vacía, comercial y opulenta** (referencias del autor: Lali
  Espósito, Madonna, algo reggaetonero vacío). Kelin ocupa espacio; Axel sin el disfraz se hace chico.
- 🔴 **Abierto:** qué se hace con el modelo al final (destruirlo, robarlo, apagarlo o liberarlo); si
  Kelin aparece en persona antes del clímax.

## 6. Reparto secundario

📗 **La Babosa: 4 miembros, 2 rescates** (autor, 2026-11-14). Maira, el bajista sin nombre y el quinto
miembro están descartados.

| id | Nombre | Función narrativa | Función de puzzle | Descripción visual |
|----|--------|-------------------|-------------------|--------------------|
| `npc_tocho` | Cristian "Tocho" Gutiérrez | Voz, 2ª guitarra y líder de La Babosa *(~~1ª guitarra~~, autor 2026-12-13)* | Protagonista | Ver sección 4 |
| `npc_frames` | Frames | 1ª guitarra · rescate *(~~2ª guitarra~~, autor 2026-12-13)* | En la demo, sostiene la mesa cuando se cambia la calza (*«¡EL MATE!»*) | 45 años, 1,70 m, flaco, pelo negro, remera negra, afeitado |
| `npc_jim` | Jim | Batería · rescate | Entrega la bomba a pilas que calza su mesa; tiene el teléfono público «porque es público» | 45 años, pelado; taller de electrónica en su casa |
| `npc_kelin_duma` | Axel Kirchof / Kelin Duma | Bajo · antagonista *(«Axel» es nombre provisional, autor 2026-12-13)* | — | Ver sección 5 |
| `npc_wip` | Wipi | La planta de faso de Cristian; ~~el único al que el Evento no tocó~~ en la casa fue el único que se acordaba de la música (casi pierde la cordura con Kelin las 24 horas; autor, 2026-12-13). Hay otros que conservaron la memoria, como Palito; compañero de todo el juego y guía de la misión | Pistas bajo demanda («¿Qué hago ahora?») y «Despacho» en la llamada falsa | Planta con gorrito rasta, siempre abajo a la derecha de la pantalla; habla en un globo de humo |
| `npc_papa_cristian` | Papá | El papá de Cristian, 75 años, hipnotizado con Kelin en la tele | Lo despierta el tango (*Por una cabeza*); presta la camioneta y el control remoto | Ver ficha |
| `npc_kurt` | Kurt | Mentor y acreedor: le ofrece a Tocho la segunda vida con una misión | Entrega la misión y el plazo | 27 años para siempre; el único de los cinco que no se transparenta |
| `npc_captador` | El captador del BAR 27 | Noquea y embolsa a Tocho antes de que lo manden al cielo de los oficinistas | — | Ver ficha |
| `npc_chofer_ambulancia` | El chofer de la ambulancia | Lleva muertos «exclusivamente»; atiende además la estación de Felipe Solá | En la morgue, solo por el intercomunicador; en la estación, el que hay que sacar de al lado del tanque | Ver `secundarios.md` |
| `npc_juan_perez` | Juan Pérez | El cuerpo de la camilla de al lado, que va a Darregueira | Cristian se hace pasar por él con su ficha | — |
| `npc_palito` | Palito | REMEMORANTE, guardián del arsenal de La Babosa en La Tapera | Instrumentos, material de la banda, reconoce a Tocho por la púa | Viejo rockero; un ángel con alas negras: murió y nadie lo sabe, solo Cristian ve las alas; voz súper grave y rasposa |
| `npc_el_cabeza` | El Cabeza | Dueño de La Sede, memoria de Felipe Solá | Le dice a Tocho dónde está la lápida de Axel *(~~le cuenta que murió~~: Tocho ya lo creía, autor 2026-12-16)* | 🟡 |

- 🔥 **Abierto y bloqueante para publicar:** **los cinco del BAR 27** (Kurt Cobain, Jimi Hendrix, Janis Joplin,
  Jim Morrison y Brian Jones) son personas reales con herederos. Ver `npc_kurt.md` sección 9 y la regla de nombres
  guiñados de la sección 2.
- 🟡 Otros: la policía del arte, Nancy (la mamá), Ray (el perro de Jim), MELO y Wason (banco).

## 7. Arco principal (3 actos)

**La misión es la servilleta** 📗 (texto vigente en Unity, autor 2026-12-16). Los seis pasos se
tachan a medida que se cumplen:
1. Buscá a Wipi en la casa de tus papás, en Felipe Solá.
2. Conseguí los instrumentos y los amplificadores.
3. Reuní a tu vieja banda, La Babosa.
4. Graben una canción tocando en vivo. *(📗 Se toca con público e instrumentos reales, y se graba ese
   registro: en una PC no funcionaría. Autor, 2026-12-16.)*
5. Después rompé la antena que provocó el Evento.
6. Metete en la radio desde donde transmite Kelin Duma y pasá tu canción al aire.

- **Detonante:** 🟢 la policía del arte carga instrumentos confiscados en una combi en lo alto de una
  calle empinada; el piano se les escapa, baja rodando y choca de atrás a Cristian, que iba con los
  ojos cerrados y auriculares. **La música real lo mata**, y ese tecnicismo le da jurisdicción al
  BAR 27.
- **Acto I — el trato y la vuelta:**
  - 🟢 **Cielo de las muertes prematuras:** turismo; el captador lo embolsa; Kurt le cuenta la verdad
    sin adornos (seis meses sin regalías, el bar cierra). Plazo: **el debut mundial en vivo de Kelin
    Duma**. **Recupera toda la memoria acá.**
  - 📗 **Por qué el BAR 27 llama a Cristian** (autor, 2026-12-13): La Babosa era una buena banda de
    rock, capaz de grabar la canción que el mundo necesita para recuperar la memoria. Tenerlo presente
    al escribir el diálogo del BAR 27.
  - 📗 **Morgue del Penna** (Unity): despierta en la morgue, encuentra la servilleta en el bolsillo, recupera MP3 y mapa del cajón 37, convence
    al sistema del chofer de que él es Juan Pérez y se va en la ambulancia.
  - 📗 **Felipe Solá** (Unity): encuentra a Wipi; despierta a Papá con *Por una cabeza*; consigue
    gasoil para la camioneta con la llamada falsa y la bomba de Jim.
  - 📗 **Iglesia de López Lecube — el cierre de la demo** (autor, 2026-12-01): a la partitura de *Por
    una cabeza* le faltan las últimas notas; Cristian las saca probando, de oído o comparando con el
    MP3. Cristian acciona el fuelle con el pie al sentarse. Acorde triunfal, se abre la **entrada
    secreta a La Tapera** con luz cálida, una guitarra eléctrica lejana, y **corte a negro: «TO BE
    CONTINUED — #SAVETHEMUSIC»**. Diseño en `gdd/walkthroughs/felipe_sola_v1.md` sección 4.
  - 🟡 **La Tapera:** Palito, los instrumentos, el material de La Babosa; Tocho deja el traje roto y se
    viste de rockero.
- **Punto medio (giro):** 🔴 sin votar. Candidatos en `gdd/ideas/idea_v06.md`.
- **Acto II:** 🟡 los rescates de Frames y Jim, y la búsqueda de Axel. 🟢 *(R6)* Tocho busca a Axel y
  encuentra su lápida en el cementerio de Felipe Solá; ya lo creía muerto desde antes del Evento (autor,
  2026-12-16) y sigue sin él.
- **El show de Sierra de la Ventana** 📗 (autor, 2026-12-16): un show chico de Kelin que no se transmite,
  el ensayo general de su debut mundial. La Babosa sube a tocar en su lugar, ante ese público, y graba LA CANCIÓN.
  A Kelin lo dejan encerrado (🔴 lugar a definir) y no se entera de qué banda tocó.
- **Clímax:** 📗 la radio, días después, en el debut mundial de Kelin: rompen la antena de Axel y pasan la canción al
  aire por la antena vieja, con todo el planeta escuchando (autor, 2026-12-16).
  ~~🟡 El asalto durante el debut mundial (ventana de máxima audiencia).~~ 📗 Kelin se quita
  el disfraz: es Axel. 📗 Tocho tiene que tocar en vivo, y es un bloque grande del juego, no un beat
  final (R24).
- **Resolución:** 🟡 la canción suena en todo el mundo, se apaga el modelo, vuelve la memoria, el
  BAR 27 se llena.

## 8. Temas y motivos
- **Tema central** 🟢 *(decisión del autor, 2026-10-06)*: **salvar la música.** El juego está
  centrado en el rock, pero lo que se perdió y lo que hay que salvar es **la música real**, de
  cualquier género. La música generada por IA —**de plástico, sin alma**— monopolizó las radios, las
  redes y las plataformas y, junto con **la antena que emite las ondas** (la Amnesia Soundwave), hizo
  que la música real deje de existir. El rock es el corazón de Tocho y la lente del juego, no el
  límite de lo perdido.
  - **Regla de escritura:** cuando se habla de lo perdido o de lo que hay que salvar, se dice **la
    música** (o **la música real**), no "el rock".
- **Motivos recurrentes:**
  - **#SAVETHEMUSIC** y **#SAVETHEROCKANDROLL**, los dos parte de la narrativa: el primero es lo que
    está en juego; el segundo, la bandera de Tocho y de La Babosa.
  - 🟢 *(R5)* **Humano contra generado:** lo que se perdió no es un género, es que alguien *haga* algo.
  - 🟢 *(R2)* **Existís mientras alguien te recuerde:** es la regla de los fantasmas del BAR 27. 🟡 Que
    la amnesia del mundo, la de los fantasmas y la de Papá sean el mismo mecanismo en tres escalas es
    lectura, no decisión.
  - 🟡 **Objetos como memoria:** la púa, la servilleta, el MP3, el pendrive de tangos de Papá.
  - 🟡 **El Evento que nadie recuerda:** un aniversario vacío.
  - 🟡 *Nombres que duraron más que su significado* ("El Cabeza", "el Evento", "Kelin Duma") y *el
    error como prueba de vida*: heredados sin votar, en `gdd/ideas/idea_v06.md`.

## 9. Guía de arte (biblia visual)

### Cristian según el origen del plano

- **Unity y grabaciones de gameplay real.** Usar el Cristian del juego, con la cabeza agrandada un 15 %. Las capturas ya incluyen el ajuste.
- **Videos generados con IA.** Para los fotogramas de referencia y la animación, usar la versión de Cristian de los videos que compartió el autor, sin agrandar la cabeza.

En una intro o un tráiler que combine ambos tipos de plano, conservar las proporciones de cada versión.

### Estilo visual

> **Contrato de estilo.** `agente-escenarios` y `agente-personajes` obedecen esta
> sección al pie de la letra. Debe ser concreta, no evocadora.

> 🟢 **Estilo visual V1, aprobado.** Cruza la puesta deformada y legible de
> *Day of the Tentacle* con el dibujo gráfico, oscuro y texturado de *Jengo*. Se toman principios de
> diseño, no personajes, locaciones ni composiciones concretas de esas obras.

- **Medio / técnica:** ilustración digital 2D dibujada a mano; formas de color plano con sombreado
  en dos tonos, contorno de tinta oscuro, grueso e irregular; textura puntual de pincel seco,
  rayones y salpicaduras. Nada de volumen 3D, acabado fotográfico ni aerógrafo suave.
- **Lenguaje de formas — las cuatro reglas del estilo Peter Chan** 🟢 *(R22, del autor)*:
  1. **Prohibidas las líneas rectas y los ángulos rectos.** No "casi ninguno": **ninguno.** Nada es
     perfectamente vertical, horizontal ni cuadrado. **Las paredes se inclinan hacia adentro**, las
     puertas están torcidas, **las mesas se afinan agresivamente** hacia el fondo.
  2. **Perspectiva forzada y distorsionada.** Distorsión de lente gran angular —efecto ojo de pez—
     combinada con horizontes exagerados. **El primer plano se ve enorme y el fondo se encoge rápido.**
  3. **"Wacky but solid".** Aunque las formas estén deformadas, **conservan peso y volumen**. Los
     muebles no pueden parecer derretidos: tienen que sentirse **estructuralmente sólidos dentro de su
     propia física de dibujo animado.** ⚠️ Es el modo de fallo típico de Midjourney: pide deformación y
     entrega cosas fundidas.
  4. **Formas gráficas y siluetas rotundas.** Las nubes son **rayos dentados o bloques geométricos**;
     las sombras son **triángulos de borde duro o charcos afilados**, nunca manchas blandas.
  - La deformación exagera carácter y función **sin volver confusa la circulación**. Props importantes
    con silueta grande, simple e inequívoca.
  - ⚠️ **La regla 2 tiene un límite:** el primer plano enorme **enmarca por los lados y por arriba, no
    por el piso.** El 30% inferior tiene que quedar libre para caminar (ver Composición).
- **Paleta** 🟢 *(decisión del autor, 2026-08-31 — resuelve la contradicción que estaba abierta)*:
  **el juego va siempre en color saturado. No hay paleta base apagada.** El aporte del autor en R22
  es la regla, no una propuesta: *"saturated and vibrant tones: loud bold primaries and secondaries,
  toxic greens, deep purples, fiery oranges"*.
  - **Los dos colores de estructura se mantienen**, porque no son colores de saturación: **tinta
    carbón `#211E1A`** (el contorno, que sigue siendo tinta oscura) y **hueso sucio `#E4DCC8`** (el
    neutro, el papel, el fondo de los items de inventario).
  - **Y el óxido `#C65A32` también se mantiene**, porque es un **color de material**, no de paleta: la
    herrumbre de un caño oxidado es óxido esté el mundo saturado o no. No cuenta como acento cálido.
  - **Se caen los tres apagados:** azul petróleo `#07566C`, **verde hospital apagado** `#789487` y
    gris violáceo `#696579`. El nombre del segundo los descalifica solo: eran la paleta desaturada.
  - **El rojo de rock pasa a ser un rojo saturado** y sigue **reservado a la música humana**: es
    señalética narrativa, no decoración. El hex `#9B2937` era el de la paleta apagada y queda a
    confirmar junto con el resto.
  - **Familias cromáticas, con las palabras del autor:** verdes tóxicos · púrpuras profundos ·
    naranjas ardientes · primarios y secundarios audaces. Rojo saturado para los acentos de rock.
  - 🟡 **Los valores hex exactos se fijan contra el primer render saturado**, igual que la semilla de
    estilo. Hasta entonces se nombran por palabra en el prompt (*toxic green, deep violet, fiery
    orange, saturated bold primaries*), no por número. **No inventar hex y darlos por canon.**
- **Contraste temático** 🟢 — **atención: ahora es el que sostiene el arco solo.** Las instituciones
  dominadas por la música generada usan **repetición, superficies más vacías y luz fría azul-verde**.
  La música humana introduce **asimetría, textura, acumulación de objetos y acentos cálidos
  rojos/naranjas**. Ambos mundos conservan la misma técnica **y ahora también la misma saturación**.
  - ⚠️ **Consecuencia directa de la decisión de paleta, y hay que tenerla presente:** antes el arco
    tenía un eje extra —el mundo desaturado que se saturaba cuando volvía la música— y **ese eje ya no
    existe.** El arco pasa a viajar entero sobre los tres que quedan: **frío ↔ cálido**, **vacío ↔
    acumulado** y **repetitivo ↔ asimétrico**. Son los que hay que exagerar para que la morgue y el
    BAR 27 sigan leyéndose como dos mundos.
  - ✅ **Lo que la decisión gana:** desaparece el riesgo de fundraising que tenía anotado la propuesta
    vieja. El demo ya no queda casi todo desaturado, y la primera media hora entra en color pleno.
- **Iluminación temática** 🟢 *(R22)*: cada habitación tiene **una sola fuente dominante** que crea
  **gradientes muy estilizados y de alto contraste** — duros, no blandos.
- 🔴 **Sangrado atmosférico (atmospheric bleed)** 🟢 *(R22)* — **la regla que hace que las capas
  pertenezcan a la misma imagen.** El color del ambiente tiñe las sombras de los objetos: **si la
  habitación es predominantemente violácea, el lado oscuro de un mueble de madera va hacia azules y
  violetas profundos, nunca hacia negro ni marrón.**
  - ⚠️ **Consecuencia de producción directa:** los assets se generan **aislados sobre gris plano**, así
    que salen con sombras neutras y **se ven pegoteados al componerlos.** El sangrado no es un gusto:
    es **el paso obligatorio de composición** que los integra. Cada asset se recolorea en su lado
    oscuro hacia el tono dominante de la habitación **antes** de darlo por hecho.
- **Referencias visuales:** *Day of the Tentacle* para perspectiva torcida, siluetas y lectura de
  aventura gráfica; *Jengo* para contorno, masas oscuras oclusivas, color plano, textura sucia y
  tono adulto. Referencia observada: carrusel oficial de Steam de *Jengo*.
- **Composición y cámara:** fondo jugable `--ar 16:9`, plano general lateral 2.5D, cámara fija a la
  altura de los ojos y elevada 10-15 grados. Tres planos claros; marco oscuro oclusivo en primer
  plano, hotspots en el plano medio y una salida legible al fondo. El 30% inferior queda libre para
  caminar y para la interfaz.
- **Iluminación:** una fuente direccional dominante por escenario, recortada en masas gráficas de
  luz y sombra. Interiores institucionales: fluorescente frío desde arriba con un rebote lateral
  cálido puntual. Evitar iluminación cinematográfica realista y degradados blandos.
- **Cielo de los exteriores de la demo.** Mantener el atardecer después de la lluvia. Una luz naranja suave se asoma entre las nubes cerca del horizonte. Conservar los tonos fríos en las sombras y limitar los reflejos cálidos a las superficies mojadas que reciben esa luz. La llegada nocturna a la iglesia conserva su iluminación propia.
- **Nivel de detalle y textura:** detalle medio concentrado alrededor de hotspots; fondos y suelo
  respiran. Desgaste dibujado, manchas y grietas selectivas, nunca ruido uniforme. Sin texto crítico
  generado dentro de la imagen: carteles y documentos se agregan como assets controlados.
- **Semilla de estilo canónica:** pendiente de elegir tras la primera exploración de la morgue.
  Hasta entonces: `--stylize 180`, `--chaos 8`; no inventar `--sref` ni `--seed`.
- **Versión del modelo** 🟢 *(decisión del autor, 2026-08-31)*: **Midjourney V8.2**, la más nueva.
  **Todo prompt escribe `--v 8.2`** — el default de la cuenta es V8.1, así que sin pinearlo sale de
  la versión anterior, y un prompt sin versión no es reproducible.
  - ⚠️ **Costo asumido de ir a V8.2:** la consistencia de personaje **no es un parámetro**. Se logra
    con el *edit model* adjuntando hasta 4 imágenes de referencia en la interfaz, y **eso no se
    escribe en el prompt**. Por eso todo `.md` de personaje lleva un bloque **⚠️ ADVERTENCIA** con la
    imagen madre y las referencias usadas: sin él, el prompt versionado no reproduce el asset.
  - `--cref` (V6) y `--oref` (V7) **no existen en V8.2**. Tampoco los multi-prompts `::`.
- **Reglas de items de inventario:** misma tinta y sombreado en dos tonos, fondo hueso neutro,
  objeto centrado, luz frontal-superior desde la izquierda, `--ar 1:1`, sin sombra proyectada ni
  texto.
- **Escala de personajes respecto al escenario:** personaje adulto de pie ocupa 42-48% de la altura
  útil de pantalla. Puertas y mobiliario pueden deformarse, pero deben conservar una escala jugable
  coherente entre escenarios.

## 10. Alcance del proyecto
- **Juego completo:** 🔴 sin cifras (capítulos, escenarios, puzzles, duración).
- **Demo** 📗 *(corte oficial del autor, 2026-11-30; detalle en `gdd/modo_demo.md`)*: intro + BAR 27 →
  Morgue del Penna → Felipe Solá (casa de los papás, frente e interior; estación de servicio; lo de
  Jim, exterior e interior) → Iglesia de López Lecube. **Corta cuando Cristian toca bien *Por una
  cabeza* en el órgano y se abre la entrada secreta a La Tapera.**
  - Escenarios jugables: 8 (BAR 27, morgue, frente y living de la casa, estación, lo de Jim afuera y
    adentro, iglesia).
  - Puzzles: `pz_la_ropa`, `pz_leer_la_planilla`, `pz_la_placa`, `pz_hacerse_cargo`,
    `pz_el_traslado`, `pz_por_una_cabeza`, `pz_el_camioncito`, `pz_el_control_de_la_mesa`,
    `pz_la_llamada_falsa` y `pz_el_organo`.
  - 🔴 Falta en Unity: la iglesia y el órgano, y cómo se baja Cristian de la ambulancia
    (`pz_escapar_de_la_ambulancia`).
- **Leyes de diseño** 🟢: cero cronómetro, cero muertes, cero dead ends. Todo puzzle tiene una
  motivación lógica y deducible y una pista previa (autor, 2026-11-18).

### Sistema de interacción: RUEDA PUNK DE 6 VERBOS

🟢 **Vigente desde el 2026-11-12 (autor) e implementado en Unity.** Reemplaza la barra de verbos de R15
(⚫ historial al final de esta sección).

- **Modo de AC:** `Choose Hotspot Then Interaction`. Primero se hace clic en el objeto y ahí se abre
  la rueda con los verbos que ese objeto acepta.
- **La rueda:** seis gajos y una X central para cerrar (arte en `output/ui/rueda-acciones/`). En
  sentido horario desde arriba: **Mirar, Examinar, Usar, Empujar, Hablar, Agarrar**. Cada gajo tiene
  tres estados: crema (disponible), rojo (el mouse encima) y gris (ese objeto no acepta el verbo).
- **Mirar y Examinar no son lo mismo** (así está hecho en Unity): `Mirar` describe de lejos; `Examinar`
  acerca a Cristian y da el detalle (el número, la letra chica, la pista).
- **Combinar es `Usar` objeto con objeto.** Con un objeto del inventario agarrado, el cartel dice
  *«Usar Mapa con Control remoto»* (Cursor Manager: *Change cursor and Hotspot label*, 2026-11-30).
- ~~**Clic derecho en un ítem del inventario:** se abre en grande y Cristian lo describe (2026-11-27).~~
- **Clic en un ítem del inventario abre la misma rueda de verbos que el escenario, con Mirar, Examinar y Usar** (autor, 2026-12-18). Mirar: una frase corta. Examinar: se abre en grande y Cristian lo describe (lo que antes hacía el clic derecho). Usar: Cristian lo agarra para usarlo con otra cosa (el MP3 abre el reproductor). Con un ítem agarrado, clic derecho lo suelta.
- **Caminar** es clic en el piso, sin verbo.
- **Pistas:** Wipi, siempre en pantalla, contesta «¿Qué hago ahora?» con la pista del objetivo del
  momento (2026-11-29), **en tres escalones** (autor, 2026-12-01): la primera vez pregunta «¿Estás
  seguro, hermano?»; la segunda tira una pista sutil con chiste; la tercera, y las siguientes, la pista
  explícita (verbo y objeto). Al cambiar el objetivo vuelve a empezar. En Unity: `WipiHUD_Pista` con
  las globales enteras `WipiPistaTema` y `WipiPistaNivel`.
- **Teclados y aparatos** (cajonera, teléfono, reproductor MP3) son menús propios que se abren con
  `Usar`.
- 📗 **El órgano de López Lecube** (autor, 2026-12-01): teclado numerado como menú propio. Cristian
  acciona el fuelle con el pie como parte de la animación. Las notas que faltan se prueban sin
  penalidad. El MP3 permite comparar el remate de oído o con una guía visual. 🟡 El primer plano y
  las interacciones del prototipo están detallados en el walkthrough de Felipe Solá.
- 🟡 `Abrir`, `Cerrar`, `Dar` y `Tirar` no existen como verbos: se resuelven con los seis.

#### Historial: la barra de 9 verbos y los verbos efímeros (R15–R17) ⚫

Superado por la rueda del 2026-11-12. Se conserva el razonamiento porque explica decisiones que
siguen en pie:

- **R15:** barra fija con los 9 verbos de *Thimbleweed Park* (Abrir, Cerrar, Dar, Coger, Mirar,
  Empujar, Tirar, Hablar con, Usar). Sigue vigente lo que derogó: **un hotspot acepta varios verbos con
  respuestas distintas** (muere la regla de R13 de «un hotspot = una acción») y **todo verbo necesita
  respuesta**, que es presupuesto de escritura.
- **R16–R17:** verbos efímeros (`Golpear`, solo en las gavetas de la morgue) y «la barra se convierte
  en el instrumento», a lo *Loom*. Las gavetas y el `Golpear` salieron con el rediseño de la morgue, y
  sin barra no hay barra que convertir. **La idea de fondo sobrevive:** al tocar un instrumento, la
  interfaz se convierte en el instrumento (como el teclado de la cajonera o la pantalla del MP3).

## 11. Glosario y nombres propios
| Término | Significado | Notas de uso |
|---------|-------------|--------------|
| **la música / la música real** | La creada y tocada por humanos, de cualquier género | Es lo que se perdió. No decir «el rock» para eso (sección 8) |
| **música de plástico, sin alma** | La generada por el modelo de Kelin | |
| **el Evento** | El día en que se encendieron las antenas | Todos usan el nombre; nadie recuerda qué pasó. Fue hace 6 meses |
| **AMNÉSICOS** | Los que olvidaron la música | R5 |
| **REMEMORANTES** | Los pocos que conservan la memoria | Viven escondidos. R3 |
| **la policía del arte** | Confisca y destruye instrumentos, discos y material | Sobornada por Axel. Antes «del rock» |
| **Amnesia Soundwave** | Las ondas de la antena de IMPACTO FM | Es lo mismo que el modelo |
| **IMPACTO FM** | La radio desde donde se genera y se emite | Felipe Solá. Blanco del clímax |
| **garchify** | La plataforma de streaming monopolizada | |
| **Kelin Duma** | El único artista del planeta | Es Axel disfrazado |
| **La Babosa** | La banda de Tocho | 4 miembros. Nunca tocó en vivo |
| **BAR 27** | El bar del más allá de los muertos a los 27 | Hub con 4 estados (R2) |
| **la tapera** | La tapera de Palito, cerca de la iglesia de López Lecube | Se entra por el órgano de la iglesia |
| **regalías celestiales** | La moneda del cielo | |
| **cielo de las muertes prematuras / de los oficinistas** | Departamentos del más allá | |
| **#SAVETHEMUSIC / #SAVETHEROCKANDROLL** | Los dos lemas | Los dos son parte de la narrativa |
| **la servilleta** | Las instrucciones del BAR 27, en seis pasos | Firmada «J. J. J.». Se tachan al cumplirse |
| **des-kelindumizar** | Lo que hace el rayo del MP3 modificado sobre un parlante | Sticker del MP3: «Elegí una canción, apretá el rayo y después tocá el parlante» |
| **Despacho** | El papel de Wipi en la llamada falsa | *«Le paso con Despacho.»* |
| **PampaPetrol** | La distribuidora de combustible, ficticia | Reemplaza a YPF (2026-12-01) |
| **Wipi** | La planta de Cristian | Es varón. WIP = *work in progress* |

## 12. Decisiones

- 2026-12-26 — **Nombre del juego (autor):** se llama **La Babosa: save the music**. Reemplaza a «ARG: A Rock Game» en todos los documentos vigentes, los textos públicos y el juego. `arg-studio` y `ARG2026` quedan solo como nombres técnicos del repo y del proyecto de Unity.
- 2026-12-26 — **Cristian gigante en la morgue, corregido (autor):** traía trabada la escala de 145 % del reencuentro en el living. El OnStart de cada escena ahora suelta la escala antes de todo; los Sorting Map no cambiaron. Ver `L-013`.
- 2026-12-25 — **Menú de pausa = consola de mezcla (autor):** cada canal es una opción y se elige subiendo su fader hasta arriba. Va en inglés en los dos idiomas. El amplificador del HUD queda siempre visible, el botón MENU reemplaza a la perilla REVERB y la aguja del vúmetro se mueve con la música. Arte y maquetas en `output/ui/menu_mixer/`.
- 2026-12-25 — **Taller de Jim (autor).** En el juego y en el tráiler, Cristian pregunta a Jim y Frames «¿Se acuerdan de nuestra banda, La Babosa?» / «Do you guys remember our band, La Babosa?». En CasaJimInterior coinciden la opción 621 y la línea 602. La respuesta de Jim se mantiene.
- 2026-12-23 — **Primer ingreso a la casa de los padres (autor):** cutscene de AC en tiempo real, con los sprites del juego. Cristian entra y saluda a Papá («Hey, Dad!»); Papá contesta sentado, sin sacar la vista de la tele. Cristian se agacha junto a Wipi, que le hace el reclamo de Bahía Blanca, «No hard feelings! All green, bro!» y el abrazo (el mismo que el del mashup), y «This time, I'm coming with you» ~~con fundido a negro~~ (final cambiado el 2026-12-25). Reemplaza al video viejo de la puerta. Voces en inglés con subtítulos EN/ES. Ver `output/cinematicas/cin_casa_reencuentro/trabajos.md`.
- 2026-12-18 — **Axel en la demo y el bajo de la banda reunida (autor):** la demo deja ver que reunir a toda La Babosa es imposible porque Axel murió (lo que Cristian cree). Axel se nombra en la demo. Tres momentos: la primera lectura de la servilleta («…Toda la banda, imposible: a Axel lo enterramos unos meses antes del Evento»), Wipi en el living («Sin Axel ya no es La Babosa. Que en paz descanse.» / «Ya veremos… Los Dors no tenían bajo.» / «Tenían a Mansarek haciendo el bajo con la mano izquierda, hermano. ¿Vos tenés un Mansarek?») y la respuesta de Wipi al chiste del bajista y la planta («El de ustedes no. Axel se paraba adelante del cantante para salir en las fotos.», que siembra su hambre de fama). **En la banda reunida del juego completo, Frames toca el bajo** y Cristian queda como única guitarra; la formación original no cambia. Doors y Manzarek van con nombre guiñado (regla de la sección 2).
- 2026-12-18 — **Arreglos del feedback de Agustín (autor):** el inventario usa la rueda de verbos (Mirar, Examinar, Usar) en vez del clic derecho escondido; el chofer de la estación dice en el primer saludo que hace doble turno y atiende la estación, «Necesito gasoil» aparece recién cuando Papá presta la camioneta, y la opción «¿Dónde está la persona que atiende acá?» pasa a «¿Doble turno?»; los parlantes hackeados ya no dicen «música de plástico»; las fichas de la morgue nombran el PB y lo reconocen después de abrir el cajón; la ficha de Juan se ve en la camilla y su dibujo dice «Juan Perez». Detalle en `feedbacks/feedback_agustin_1812.md`.
- 2026-12-17 — **Doce oyentes · arte aprobado por el autor**. La púa de Cristian (`item_pua_lababosa`, v05) es naranja con la B blanca de La Babosa, contorno negro y desgaste leve. En el ensayo y tras el telón lleva la Stratocaster roja.
- 2026-12-17 — **Guitarras de Cristian** (autor). Tocho tiene una Stratocaster roja y una Telecaster negra. Ambas tienen desgaste moderado tipo relic.
- 2026-12-25 — **Final del reencuentro con Wipi (autor):** después del abrazo la cámara se acerca, se separan y Wipi le dice «This time, I'm coming with you» mirándolo. El fundido a negro va después, sin voz.
- 2026-12-25 — **Primera charla con Wipi (autor):** arranca por el traje roto. Se saca «Mirá quién volvió…», porque el reclamo y el «sin rencores» ya pasan en la cinemática.
- 2026-12-26 — **DNI de Juan Pérez (autor):** pasa a ser 08.123.456 (08123456 en la planilla) en la ficha de la camilla, la etiqueta del pie, la planilla de traslados y los diálogos, en español e inglés. El anterior no se vuelve a usar.
### Cerradas
- 2026-12-24 — **Entrada al taller de Jim** (autor). Cristian entra caminando desde la puerta y se para al costado de la mesa, entre la ventana y Jim; Jim gira la cabeza hacia él antes de saludarlo. En la charla queda mirando a Jim y Frames. Aplicado en Unity.
- 2026-12-17 — **Dos versiones de Cristian** (autor). El aumento de cabeza del 15 % corresponde a Unity y al gameplay real. En videos generados con IA se respetan las proporciones de los videos de referencia del autor, sin aumento.
- 2026-12-16 — **Solo en el tráiler Doce oyentes** (autor). Por la muerte por piano, Música traslada a Cristian con una bolsa por reglamento. Tras el remate, mira el bar derruido, pregunta dónde está, Janis presenta el Bar 27 y llega la oferta. Ver output/intros/doce_oyentes/guion.md. La intro larga conserva su versión.
- 2026-12-16 — **Voz inglesa de Wipi** (autor). Andre, toma «teasing B», para el juego y las intros. Registro y referencia en `output/audio/voces.json` bajo `npc_wip`.
- 2026-12-16 — **Doce oyentes** (autor). Wipi era uno de los doce oyentes mensuales de La Babosa. Cristian llegó a invocar una alerta de tsunami en La Pampa para cancelar un show. En el tráiler, el recuerdo de Wipi se reserva para el remate.
- 2026-12-16 — **A Kelin lo dejan encerrado durante el show de la sierra (autor):** se entera de que una banda tocó en su lugar, pero no de cuál. Sigue sin saber que Cristian volvió hasta el clímax. 🔴 Dónde lo encierran y cómo se define más adelante: está fuera del alcance de la demo.
- 2026-12-16 — **En IMPACTO FM hay dos antenas (autor):** la vieja, la de siempre de la FM del pueblo, y la que montó Axel, que provocó el Evento. Rompen la de Axel y pasan LA CANCIÓN por la vieja. Llega a todo el mundo porque todas las radios ya están enganchadas a la señal de IMPACTO FM, por obra del propio Axel.
- 2026-12-16 — **El show de Sierra de la Ventana es el ensayo general del debut mundial de Kelin (autor):** el debut mundial sale días después, desde la radio, y sigue siendo el plazo del BAR 27. LA CANCIÓN suena cuando todo el planeta está escuchando.
- 2026-12-16 — **La Babosa le roba a Kelin un show chico en Sierra de la Ventana (autor):** suben a tocar en su lugar, con el público que fue a ver a Kelin, y graban ahí LA CANCIÓN. Ese show **no se transmite** al mundo: por eso después hay que ir a la radio, romper la antena del Evento y poner la canción al aire.
- 2026-12-16 — **Servilleta nueva (autor):** el paso 4 dice «Graben una canción tocando en vivo» y se invierten los dos últimos: 5, romper la antena que provocó el Evento; 6, meterse en la radio y pasar la canción. Imagen y tachados aplicados en Unity (`servilleta-bar-27-instrucciones-en-v2`).
- 2026-12-16 — **Los dos poderes de la música real (autor):** una canción **grabada en estudio** con instrumentos reales despierta solo a quienes ya gustaban de esa canción (Papá y su tango). Una **performance en vivo** tiene un poder superior: le devuelve la memoria a cualquiera que ya amaba la música. Por eso no alcanza con los discos de La Babosa y hay que tocar en vivo y grabar ese registro.
- 2026-12-16 — **LA CANCIÓN se toca en vivo y se graba ese registro (autor):** la música real se hace con instrumentos reales; armada en una PC no funcionaría. La misión choca así de frente con el pánico escénico de Cristian, y superarlo pasa a ser parte central de la historia. ~~El paso 4 de la servilleta no cambia.~~ **Se graba con público** (autor, 2026-12-16). Dónde y ante quién: ver el show de Sierra de la Ventana.
- 2026-12-16 — **El BAR 27 no sabe que Kelin Duma es Axel (autor):** lo que saben de los vivos les llega por algunos **médiums**, y ese dato nunca les llegó. Kurt no le oculta nada a Cristian: se enteran después, como todos. Descartado que el bar lo supiera y callara (por la excusa de no tocar, para no alertar a Axel, por miedo a que cambie de bando, por secreto burocrático o por un malentendido): al autor no le convenció ningún motivo.
- 2026-12-16 — **Cristian cree que Axel murió desde antes del Evento (autor):** El Cabeza ya no le da la noticia. En el clímax se entera de que está vivo y es Kelin. 🔴 Cómo se entera queda abierto: está fuera del alcance de la demo.
- 2026-12-15 — **La música hackeada sigue entre escenarios (autor):** lo que el MP3 pone en un parlante sigue sonando al pasar a un lugar sin parlantes. Se calla con el amplificador apagado y se corta al entrar a un lugar con un parlante sin hackear. Con videos o transiciones con audio baja al 10 %.
- 2026-12-15 — **idle_charly (pedido del autor):** tercer idle especial, con las mismas reglas que idle_axl e idle_kurt; nunca sale el mismo dos veces seguidas. Cristian aparece flaco, descalzo, con chaleco, pantalón a rayas y bigote mitad negro y mitad blanco (75/25), escribe SAY NO MORE en el aire con un aerosol, la frase queda un momento y se deshace. Es un guiño visual: no hace falta reconocerlo para jugar, y la prueba de Wipi sigue siendo la lamparita.
- 2026-12-15 — **idle_kurt (pedido del autor):** segundo idle especial, con las mismas reglas que idle_axl. Sale el humo, Cristian aparece vestido como Kurt Cobain, se descuelga la guitarra, la rompe contra el piso y vuelve a su traje. Entre los dos se van alternando. Es Cristian disfrazado, no el personaje Kurt del BAR 27.
- 2026-12-15 — **idle_axl (pedido del autor):** si el jugador deja quieto a Cristian, de frente, unos 72 segundos (el autor pidió más de 70), un humo lo envuelve, aparece vestido como Axl Rose (vincha, pelo largo, camisa a cuadros en la cintura, jeans rotos y micrófono), grita «yeaaah» y vuelve a su traje. No pasa en charlas ni cinemáticas, y hay al menos 3 minutos entre una vez y otra. Es solo un chiste visual: no cambia nada de la historia ni de los puzzles.
- 2026-12-15 — **Cielo y árbol vivos en el frente de la casa de Jim (autor):** en `CasaJimExterior` pasan nubes lentas y las hojas del árbol se mecen apenas, como en el frente de la casa de los padres. Son capas con Animator (`Cielo vivo`), generadas con `scripts/unity_eval/casa_jim_cielo_gen.py`.
- 2026-12-15 — **Nube de Wipi al lado de su cabeza (autor):** en la charla común (Wipi grande) la nube vuelve a ir pegada a la cabeza. Hay una posición por tamaño, en los clips `wipi_hud_grande` (-475, -100) y `wipi_hud_chico` (-1030, -115). Las frases sueltas con Wipi chico y la de «Despacho, buenas…» en el teléfono no cambian.
- 2026-12-15 — **Fondo vigente del frente de la casa de Jim (autor):** `CasaJimExterior` usa `jim-lluvia-v1-suave-pasillo-ventana-casa-vecina`, que reemplaza a `jim-lluvia-v1-suave`. Cambia solo el lado derecho: detrás de la reja se ve la casa vecina, con su pared y una ventana de postigos cerrados, en lugar de los árboles. Nubes y hojas se regeneraron para este fondo.
- ~~2026-12-15 — **Fondo del frente de la casa de Jim (autor):** `CasaJimExterior` usa `jim-lluvia-v1-suave` en lugar de `frente-casa-jim-atardecer-despues-de-la-lluvia`. Mismo encuadre y misma luz, con superficies más lisas y sin puntitos brillantes; rejas y hotspots quedan donde estaban.~~
- 2026-12-14 — **El intercomunicador de la morgue muestra al que habla (autor):** mientras dura la llamada, la pantalla partida sigue a quién habla. El que habla aprieta SPEAK, habla con el botón apretado durante un tiempo que sale del largo de la frase (palabras × 0,38 s, mínimo 1,2 s, redondeado a vueltas del tramo de hablar), suelta y queda en reposo. En silencio no habla. Si encadena frases, no suelta el botón. Cuando habla el otro, el primero suelta, y el otro aprieta recién cuando el primero está en reposo. No depende de ninguna línea en particular: el componente `ARG.IntercomunicadorTurnos` (en `LlamadaIntercomunicadorUI`) escucha los eventos de habla de AC. Si habla el Player, muestra a Cristian; si habla cualquier otro personaje, al chofer. Los diálogos se pueden cambiar sin tocar nada. Hay un video por personaje, hecho solo con cuadros del original y sin ningún fundido: apretar 0–35 · hablar 36–100 en ida y vuelta (101–163) mientras le quede por decir · soltar 164–190 · reposo 191–282 en ida y vuelta. Los saltos van siempre a un cuadro idéntico (el espejo de la ida) o al siguiente del original, armado con `scripts/intercomunicador_loop.py turnos` y montado con `scripts/unity_eval/intercomunicador_turnos.cs`. ~~Versiones descartadas el mismo día: un loop fijo que alternaba a los dos; cuatro videos sueltos con elementos de menú de AC, que se veían cortados; un loop de hablar que arrancaba con la mano todavía moviéndose, de modo que parecía apretar de nuevo en cada vuelta y seguía hablando en silencio; y loops cerrados con fundidos de 8 cuadros, que se veían como una doble exposición borrosa.~~ La versión del chofer enojado (`LlamadaIntercomunicadorEnojado`) sigue en loop: los dos clips (reta y sermón) van pegados sin fundido, porque empiezan y terminan en la misma imagen.
- 2026-12-14 — **Llamada al chofer desde lo de Jim (autor):** cuando el chofer le corta, Cristian ya no dice «(Tengo que decirle exactamente lo que dice el remito…)». Lo hacía demasiado fácil. La pista es el remito mismo (la acción queda desactivada en «Llamada: corta»). La imagen de la pantalla partida muestra a Cristian **al atardecer después de la lluvia**, como el exterior. Mientras Wipi se queda hablando con el chofer, el recuadro de arriba a la izquierda **anima en loop** (`LlamadaWipiUI`, clip `llamada_wipi_chofer_loop`). La nube de «Despacho, buenas. Cuénteme desde el principio.» sale del teléfono (NPC «Wipi (tubo)»).
- 2026-12-14 — **El libro de partituras del órgano abre en la primera página (autor).** «Por una cabeza» va siempre última: el jugador la encuentra hojeando, no aparece de entrada.
- 2026-12-14 — **Sonido del interior de la iglesia (autor).** Al entrar, Cristian arranca abajo y camina de espaldas hacia el altar: 4 pisadas sincronizadas con la animación, con eco largo de nave de piedra. Después camina en silencio, como en el resto del juego. De fondo, muy sutil, un tono de nave vacía en loop y, cada 20 a 40 s al azar, un aleteo de murciélago o una rata lejos, con mucho eco. Las notas del órgano también tienen el eco de la iglesia. El eco va metido en los WAV (`scripts/reverb_iglesia.py`, respuesta sintética, sin licencia de terceros); los secos quedan en `output/audio/`.
- 2026-12-14 — **Continuidad del cielo (autor).** Mantener el atardecer después de la lluvia con luminosidad naranja suave en los exteriores de la demo. Ver la Guía de arte.
- 2026-12-13 — **Continuidad y diálogos de La Babosa (autor; registro en `gdd/debates/2026-12-13_decisiones_continuidad_dialogos.md`):**
  - **BAR 27:** llama a Cristian porque La Babosa era una buena banda de rock, capaz de grabar la canción que el mundo necesita para recuperar la memoria (ver el Acto I). Queda abierto cómo pudo Palito intervenir en la Tierra estando muerto.
  - **Formación:** Frames, primera guitarra; Cristian, voz y segunda guitarra; Jim, batería; Axel (nombre provisional), bajo. ~~En el taller, la pregunta de Cristian pasa a «¿Se acuerdan de La Babosa? Ensayábamos acá.» (sin «nosotros tres»).~~ Actualizada el 25/12/2026.
  - **Wipi:** «En esta casa fui el único que se acordaba de la música. Casi pierdo la cordura escuchando a Kelin las 24 horas del día.» reemplaza a ~~«Soy el único al que no tocó el Evento»~~. Se conserva la mención de Palito y de los otros que conservaron la memoria.
  - **Traje roto, sin sangre:** Wipi «¿Y ese traje todo roto, hermano? ¿De dónde venís?»; Frames «Buenas tardes, desaparecido. Disculpame la consulta… ¿venís de trabajar o te echaron de un auto?»; chofer «¿Con el traje así buscás ambulancia? Llegaste tarde. Ahora estoy en el surtidor.»
  - **Título del tango:** global nueva `SabeTituloTango` (la prende Papá al decir «Por una cabeza» o la partitura de la iglesia). Al arrancar la camioneta, si la tiene, el intercambio de siempre; si no, Cristian «¿Te acordás qué dijo Palito?» y Wipi «Un tango sobre una carrera de caballos. Ojalá esté escrito en algún lado.» Probadas las dos rutas: se llega al órgano sin volver al pueblo.
  - **Morgue:** la opción 5 del chofer pasa a «¿Y cómo hacen para sacar a los muertos de acá?», y Cristian ahora la dice en voz alta antes de la explicación del chofer (antes la opción no tenía línea propia).
  - **Canción y antena:** sin cambios.
- **2026-12-12 — Cristian habla de frente con dos clips alternados.** `Talk_D` ahora tiene el clip de siempre y uno nuevo más sutil (`Talk_D_b`: labios apenas, hombros con la respiración, sin asentir). `HablaAlAzar` nunca repite el anterior, así que se alternan, dentro de una línea larga y de una línea a la otra. Lo usa el monólogo del arranque de la morgue y cualquier charla de frente (Wipi).
- 2026-12-12 — **Teléfono de lo de Jim: Cristian pasa por detrás (autor):** el teléfono público estaba en la capa Default, que siempre se dibuja debajo de Cristian. Pasó a la capa Personajes (orden −225) y el SortingMap del exterior tiene un límite nuevo en la base del teléfono (y = −1,6): arriba Cristian queda detrás, abajo delante. Las escalas no cambiaron.
- 2026-12-12 — **Efectos de sonido a la mitad y caminata vertical más rápida en lo de Jim (autor):** el volumen por defecto de los efectos (Settings Manager de AC) baja de 0,9 a 0,45. En `CasaJimInterior` la caminata hacia arriba y hacia abajo usa el factor vertical de escena 0,35, como el frente de la casa de los padres (el global sigue en 0,2).
- 2026-12-11 — **Lo de Jim: Cristian no camina sobre la mesa, la moto ni el perro (autor):** el piso caminable termina en el frente de la mesa y de la moto (antes quedaba una franja por encima de la mesa, donde están sentados Jim y Frames, y otra detrás de la moto). El hueco del perro se agrandó un poco. Los Markers de estantería, estante de radios, banco y moto pasaron adelante (Cristian los mira desde el frente), y el hotspot de Ray se movió encima del perro (estaba sobre el piso vacío, a la derecha).
- 2026-12-11 — **Papá ya no dice que mamá está «en el Negocio» (autor):** no se entendía. A «¿Y mamá?» responde «Recién salió a hacer las compras para la cena.» / «She just went out to buy groceries for dinner.». El resto de la charla queda igual.
- 2026-12-11 — **Intro sin interacción, recoger caminando, cajón 37 con cada ítem y sonido de inventario más bajo (autor):** la cutscene de inicio de la morgue pasa a *PauseGameplay*: mientras Cristian habla, el clic solo adelanta los diálogos y no se puede tocar el escenario (era la única lista de fondo con diálogos en todo el juego). **Todo lo que se recoge o se deja en el escenario: Cristian camina hasta el objeto, lo mira y recién ahí lo agarra** (`WalkToMarker` + mirar; `WalkTo` de AC no camina a menos de 2 unidades). Corregidos: ficha de Cristian (agarrar y pegar la de Juan; el marker de la ficha viaja con la camilla), ficha de Juan y trozo de madera (ahora miran), y «poner la madera» en la mesa de Jim (no caminaba). Cajón 37: el menú grande muestra el MP3, la billetera y el mapa mientras Cristian habla de cada uno (antes cambiaba la imagen con el menú abierto y Unity no la redibujaba; ahora se cierra y abre con cada ítem). El sonido de ítem recogido (`inventario_guitar_lick.wav`) bajó al 50 % de amplitud.
- 2026-12-11 — **La plataforma de la morgue avisa con luz roja y sonido de error (autor):** si Cristian pisa la plataforma caminando, o sube la camilla sin la ficha de Juan Pérez, suena **una vez** el error y la caja de la pared **titila alternando rojo y apagado (tres veces, 0,35 s cada estado) y queda roja** (cutscene `Luz roja: error`; sprites `caja-luz-roja.png` y `caja-luz-apagada.png`, generados por `scripts/morgue_luz_roja_assets.py`; sonido `plataforma_error.mp3`, «error.mp3» de saha213131 en Freesound, CC0, LIC-007. Reemplaza al zumbido sintetizado, que al autor no le gustó). **Ojo: el fondo de la morgue trae el LED pintado en rojo**, por eso el apagado necesita su propio sprite encima; sin él, el titileo no se ve. Al bajar caminando se apaga. Sacar la ficha con la camilla arriba vuelve al rojo. El pitido de OK (`detector_carga_verde.wav`) suena **solo** cuando la luz pasa a verde, sea al empujar la camilla con Juan pegado o al pegarle la ficha con la camilla ya arriba (antes sonaba también con rojo). **La ficha de Cristian ya no se puede volver a pegar en su camilla:** «¿Volver a pegarle mi propio nombre? ¿Qué sentido tendría?». **Mirar la luz** (hotspot «Luz de la plataforma»): sin saber nada, «Una luz roja… No sé qué indicará.»; si el chofer ya explicó el sistema (`ChoferExplicoSistema`), «Roja. Según el chofer, se pone verde cuando hay una camilla arriba con la ficha del próximo traslado.»; con la luz en verde, «Verde. La máquina está conforme.».
- 2026-12-10 — **QR turísticos con enlaces directos a Google Maps (autor):** [iglesia de López Lecube](https://maps.app.goo.gl/DLE5qQCTnxcwjzUw7), [estación Isaura](https://maps.app.goo.gl/gK6toeBmxxaX2MGy6), [frente de los padres de Cristian](https://maps.app.goo.gl/6kJJzikTuVva5cfu7) y [frente de Jim](https://maps.app.goo.gl/iz28tWny7B5bavTx6). Los nuevos códigos están en la carpeta de QR de `output/items/`. Los reemplazos de los carteles y primeros planos están verificados como PNG y pendientes de instalar en Unity.
- 2026-12-04 — **El DNI de Cristian no está en la planilla de traslados, a propósito (autor):** el camillero tampoco cargó su traslado. La fila clave es 08123456 (Juan Pérez) → Felipe Solá → hoy. Juan Pérez queda en la morgue con la ficha de Cristian y nadie lo traslada. Al examinar la planilla, Cristian: «A ver... El 08123456 viaja hoy a Felipe Solá.» / «Y mi documento ni figura. Qué eficiente el camillero: oficialmente no estoy ni para que me entierren.» / «Ese traslado tiene que ser mío.» (las tres solo la primera vez). Superada la nota vieja de Bahía Blanca/Darregueira.
- 2026-12-04 — **Idle de Cristian (de frente) a velocidad normal, con esperas (autor):** quieto 15 s → idle (6 s, velocidad 1) → quieto 20 s → idle → quieto 25 s → idle, y sigue cada 25 s; después de unos 5 minutos el ciclo vuelve a empezar. Cualquier movimiento o cambio de animación reinicia la cuenta. Está todo en el clip `Characters/Tocho/Animaciones/Idle_D.anim` (las esperas son el primer cuadro sostenido), porque AC fuerza el estado `Idle_D` y no permite encadenar estados.
- 2026-12-05 — **Segundo idle de Papá: tamborilea con los dedos mirando la tele (autor):** se intercala con el idle sentado de siempre en un solo clip, `Characters/Papa/papa_sentado_tamborileo.anim` (idle ×2, 17,4 s → tamborileo, 5,1 s → loop), asignado al estado `papa_sentado`, por la misma razón que el idle de Cristian (AC fuerza el estado). El clip viejo `papa_sentado.anim` queda sin usar, para volver atrás. ~~Mueve las dos manos (aprobado así).~~ ~~Corregido el mismo día: el brazo derecho quedaba mal; ahora solo tamborilea la mano izquierda y la derecha queda quieta (autor).~~ Segunda corrección del mismo día: la toma anterior movía la mano **derecha** (la de cerca de cámara: Papá mira a la derecha de la pantalla). Ahora tamborilea la **izquierda**, la de atrás, que sube al apoyabrazos; sale de la primera toma de video, y la derecha queda quieta (autor).
- 2026-12-05 — **Papá habla con su propia animación (autor):** labios y gestos sutiles de cabeza, sentado, reutilizable en todos los diálogos. Clip `Characters/Papa/papa_hablando.anim`, estado `papa_hablando`; el NPC Papá de `CasaPadresCristianInterior` tiene `talkAnimSprite = papa_hablando` (antes hablaba con el idle).
- 2026-12-05 — **Tercer idle de Papá: mueve un poco las piernas (autor):** estira la pierna de cerca, la cruza apenas y vuelve las botas a su lugar. Va en el mismo clip `papa_sentado_tamborileo.anim`, alternando: idle ×2 → tamborileo → idle ×2 → piernas (45 s en loop).
- 2026-12-05 — **Papá tiene charla trivial desde que Cristian entra (autor):** antes, sin hablar con Wipi, solo aparecía «Nada, pa. Seguí mirando.». En «Papá: charla» se suman tres opciones prendidas de arranque: «Vine a verte, pa.» (Papá, sin sacar los ojos de la tele, le pregunta por la oficina; Cristian: «Tranquilo. Últimamente, muy tranquilo.»), «¿Qué estás mirando, pa?» (hoy sale el nuevo single de Kelin Duma) y «¿Y mamá?» (~~está en el Negocio~~ → desde 2026-12-11: «Recién salió a hacer las compras para la cena.»; con ella lo extrañan desde que se fue a vivir a Bahía). Cuando Papá recupera la memoria (`PapaRecuerda`), «Papá: Hablar» apaga las dos primeras; «¿Y mamá?» queda. La pregunta de la oficina después del tango sigue igual: antes era distraída, ahí es la de verdad.
- 2026-12-05 — **Animaciones del chofer de la ambulancia (autor):** referencia `cuerpo-entero-sin-cigarro.png` (sin cigarro detrás de la oreja, pinito ni pantalla verde del reloj). Dos idles parados (respira con leve vaivén; se rasca la panza) que alternan en `chofer_idle.anim` (respira ×2 → panza), y dos de habla (habla-1 de frente con desgano; habla-2 escéptico, gira la cabeza y levanta una ceja) que alternan en `chofer_habla.anim`. El NPC `Chofer` de EstacionFelipeSola pasa de la maqueta quieta a un Animator con `Chofer.controller`, sin direcciones de sprite, mismo tamaño y pies que la maqueta.
- 2026-12-05 — **Estación Isaura: la puerta de la oficina está abierta (autor):** el fondo pasa a `estacion-isaura-sin-surtidor-derecho-puerta-abierta.png`. Usar la puerta mientras el chofer atiende adentro (seteo 1): «Está abierta. Distingo la silueta inconfundible del chofer adentro… y obvio, se escucha Kelin.» (antes: «Está cerrada…»).
- ~~2026-12-05 — **El chofer atiende el teléfono (autor):** en la cutscene `Telefono: suena` el chofer camina apurado a regañadientes hasta la puerta, entra de costado forcejeando, se ve su silueta negra hablando detrás de la ventana, cuelga, sale y vuelve a su puesto (clips `chofer_camina_izq/der`, `chofer_entra`, `chofer_sale`, `chofer_silueta_telefono`; reemplaza la pausa de 3 s en que solo desaparecía).~~ ⚫ superado el mismo día:
- 2026-12-05 — **El chofer atiende el teléfono, versión 2 (autor):** «caminando tranquilo directo hacia la puerta, entrando», la silueta negra en la ventana, y vuelve caminando directo a su lugar. Sin forcejeo en la puerta ni caminata apurada. En Unity, `Telefono: suena` oculta al NPC y corre los clips `chofer_va` / `chofer_vuelve` en el objeto `Chofer clip telefono` (video de la escena real, con perspectiva); entre medio, `chofer_silueta_telefono` detrás del vidrio.
- ~~2026-12-06 — **Animaciones de Jim sentado (autor):** referencia `jim-sentado-taller-transparente.png` (brazos cruzados, mirando a la derecha). Dos idles (respira y parpadea; gira la cabeza hacia cámara aburrido y suspira) que alternan en `jim_idle.anim` (idle1 ×2 → idle2) y dos de habla (relajado, asiente y sonríe; explica descruzando los brazos y abriendo las manos) en `jim_habla.anim`. El NPC `Jim` de CasaJimInterior pasa del sprite quieto a un Animator con `Jim.controller` (estados `idle`/`talk`), sin direcciones de sprite, mismo tamaño y lugar.~~ ⚫ superado el mismo día:
- ~~2026-12-06 — **Jim mira a Cristian (autor):** el idle no queda fijo mirando a Frames (movimientos sutiles de cabeza: mira a Cristian, a la mesa, a Frames, se rasca la barba) y al hablar mira a Cristian. Cuadro clave común `jim_mira_cristian_00.png` (cabeza girada hacia la izquierda); `jim_idle.anim` = idle3 ×2 → idle4, `jim_habla.anim` = habla3 → habla4. En CasaJimInterior, Hablar con Jim lleva a Cristian al `Marker charla Jim`, a la izquierda de la mesa (antes tapaba a Jim), y el termo pasa a orden −73 (se dibujaba encima de Cristian).~~ *(superado el 2026-12-06: ver las líneas siguientes)*
- ~~2026-12-06 — **Jim charla con Frames entre línea y línea (autor: el idle anterior movía mucho la cabeza en loop):** `jim_idle` = mira a Cristian ~8 s → gira hacia Frames → charla sutil con Frames (idle_5/idle_6 ×3) → vuelve a mirar a Cristian (43 s, arranca y termina en el cuadro clave que mira a Cristian). Al hablar sigue mirando a Cristian (`jim_habla`). «Jim y Frames: Hablar» arranca con el giro `jim_gira_cristian` (Play custom de AC, espera y vuelve al idle).~~ *(superado el 2026-12-07: ver la línea de Jim en el estilo del juego)*
- 2026-12-06 — **Animaciones de Frames sentado (autor):** idle = charla sutil con Jim (idle_1/idle_2 ×4) y **cada ~45 s ceba un mate:** apoya el mate en la mesa, lo sostiene con una mano, agarra el termo de la mesa con la otra, le echa agua, devuelve el termo a su lugar y toma. El termo de la escena cuelga del sprite de Frames y su Animator lo apaga mientras lo tiene en la mano. Al hablar mira a Cristian (`frames_habla`). El hotspot de Frames lleva a Cristian a `Marker charla Jim`, el mismo lugar que para Jim. ~~Versión donde el mate quedaba flotando en el aire mientras cebaba~~ (autor: el mate no puede flotar).
- 2026-12-06 — **Ray (el perro de Jim) duerme y le tira un tarascón a una mosca (autor):** en CasaJimInterior Ray sigue acostado y dormido: mueve la cola sobre el piso y sueña con pequeños movimientos del cuerpo (idle1/idle2). Casi siempre está quieto, dormido; cada ~14 s mueve la cola (2026-12-06, autor: antes se movía todo el tiempo). Una mosquita vuela en loop cerca de su cabeza y ~~una vez por ciclo (~17 s)~~ **una vez por minuto** Ray levanta la cabeza, le tira un tarascón sin despertarse del todo y se vuelve a dormir. La mosca escapa justo cuando cierra la boca: nunca la atrapa.
- 2026-12-07 — **Jim en el estilo del juego (autor: el piloto con contorno y color plano no convencía; todos los personajes con el mismo estilo):** el diseño de Jim sentado sale de `JIM FULL BODY.png` (pelado, gorra blanca para atrás, barba canosa, remera blanca, pantalón claro) en gouache con línea fina, como el chofer y Cristian, con **ojos verdosos**. Modelo elegido: gpt-image-2 (comparado con Nano Banana Pro, Seedream 4 y Flux 2 Pro). ~~Piloto `jim_idle_estilo` con contorno de tinta y color plano~~ (2026-12-06, no convenció). Las animaciones de Jim se rehacen desde `jim_sentado_estilo_v1_ojos_verdes.png`.
- 2026-12-07 — **Animaciones de Jim en el estilo del juego (autor: que no se mueva todo el tiempo):** idle de 90 s casi siempre quieto mirando a Frames, con charla neutral (sin sonrisa); **sonríe cada 30 s** y **mira por la ventana cada 90 s**. Al empezar el ciclo mira a Cristian unos segundos y gira hacia Frames; al final vuelve a mirar a Cristian. Al hablar (`jim_habla_e`) y en el giro de «Jim y Frames: Hablar» (`jim_gira_cristian_e`) mira hacia la izquierda, donde Cristian se para en `Marker charla Jim`. Clips en `Characters/Jim/`: `jim_idle_e`, `jim_habla_e`, `jim_gira_cristian_e` (los viejos quedan para volver atrás).
- 2026-12-07 — **Jim y Frames saludan a Cristian apenas entra a lo de Jim (autor: «hola Cristian! ¿cómo va tu trabajo en Bahía Blanca?», un cruce básico):** la primera vez que entra, el OnStart de `CasaJimInterior` corre la cutscene «Jim y Frames: saludo» (las líneas de saludo que antes salían al hacer Hablar, más Frames preguntando por el trabajo de administrativo en Bahía Blanca) y prende `JimSaludado`. Si se entra con `JimSaludado` apagado desde Debug, también lo corre Hablar.
- 2026-12-07 — **Segunda salida al mapa del pueblo en la estación (autor):** el hotspot «ir al pueblo 2» (lado izquierdo de `EstacionFelipeSola`) hace lo mismo que «ir_al_pueblo»: Usar camina hasta el marker «Salida al pueblo 2» y abre el mapa. Es hijo de «ir_al_pueblo» y se prende y apaga con él (Also affect children). Mientras el chofer vigila desde el kiosco, la zona prohibida frena a Cristian antes de llegar, como corresponde.
- 2026-12-07 — **Traje roto de Cristian: solo rodilla derecha y omóplato derecho; sin codos (autor):** el saco tiene el tajo en el omóplato derecho y el pantalón en la rodilla derecha, nada más; los codos rotos que traía el prompt de las imágenes quietas («tear at anatomical LEFT elbow») se caen. Gesto de todos los sprites: **media sonrisa leve con la boca cerrada**, el mismo caminando y quieto (en la caminata hacia abajo y abajo-derecha iba sonriendo y al frenar quedaba serio). Referencias aprobadas: 1, 2, 3 y 4 de la hoja `Person in Suit.jpg` (frente, espalda, espalda caminando, frente caminando). Ficha de arte: `output/personajes/npc_tocho/model_sheet_traje_roto.md`. **Sin sangre** en el traje (antes decía «manchado de sangre»). Se rehacen las **8 caminatas**, sin espejos y sin patinar, partiendo de la model sheet aprobada (`cristian_model_sheet_v2a.png`, cara y gesto aprobados).
- 2026-12-04 — **En Felipe Solá nadie sabe que Cristian murió (autor):** el camillero es el que avisa a las familias y se olvida siempre. El chofer lo cuenta en la morgue al final de «Me parece que estoy perdido» (antes estaba en la opción «¿Por qué le dice fumón?», que se podía saltear), y Cristian: «(O sea que en casa nadie sabe que me morí. Mejor: una explicación menos.)». En el living, después de que Papá le pregunta por la oficina en Bahía, Cristian piensa: «(No sabe nada. El camillero cumplió: se olvidó de avisar.)». En el cementerio de Felipe Solá **no hay tumba de Tocho**; la lápida de ahí es la falsa de Axel. La nota vieja de `npc_juan_perez` (R21) que decía lo contrario quedó tachada.
- 2026-12-04 — **La servilleta en el bolsillo (autor):** Cristian despierta en la morgue con la servilleta del BAR 27 en el bolsillo (no en el cajón 37, que ahora trae MP3, billetera y mapa; imagen `cajon-interior-pertenencias-cristian-v3`). Al despertar se queja de la música, la servilleta entra al inventario con el destello de recoger y dice que J le dijo que además le daban un mapa y un MP3, que va a buscarlos e ir a Felipe Solá, y pregunta dónde guardan las cosas de los muertos (pista hacia la cajonera). Así el jugador sabe qué hacer desde el principio. Los seis pasos se leen al examinarla.
- 2026-12-03 — **Porro con encendedor (autor):** `Usar` el encendedor con el porro (en cualquier orden) → Cristian: «Una pitada. Por los viejos tiempos.» y suena el reggae (`porro_reggae_whistle`, 31 s) con un **filtro psicodélico de pantalla completa** mientras dura el tema: túnel que late (lente y viñeta), aberración cromática, colores que giran y sombras/luces en colores opuestos (prefab `Resources/Efectos/FiltroPsicodelico`, script `FiltroPsicodelico`, lista `Inventario/Fumar_porro`). No se apila y sigue entre escenas. El porro solo no se usa («Así no. Sin fuego, es papel enrollado con buenas intenciones.»); el encendedor solo: «Clic, clic. Fuego tengo. Me falta algo que prender.»; el encendedor con cualquier otra cosa (ítem u hotspot): «No me sirve quemado.».
- 2026-12-03 — **Arreglos del playtest de la demo (autor):** se mantiene que la nota final del órgano (el 8) salga probando o con la pista de Wipi, y que la rueda de la camioneta conteste siempre en inglés (es la cita de Lennon). La luz de la plataforma de la morgue **detecta la camilla y lee el chip de la ficha**, no el peso: el chofer y Cristian ya no hablan de peso, y el «con el cuerpo» queda como regla del chofer (Cristian se acuesta después de tocar READY). El chofer perdió al muerto y lo tiene que explicar **en la morgue** (no en Darregueira). `Mirar` el tanque de la ambulancia antes de que Papá preste la camioneta no habla de sacarle gasoil. Con la tele apagada, la salida de la charla con Papá es «Nada, pa. Seguí escuchando música real.». Papá sin argentinismos. El cartel de fin de la demo pausa el juego. Las sombras magenta eran casilleros de material vacíos en las mallas de `SombrasPersonaje`. Registro: `gdd/walkthroughs/playtest_demo_2026-12-03.md`.
- 2026-12-02 — **Minijuego del órgano (autor):** `Usar` el órgano abre el teclado en primer plano (`item_organo_iglesia`), 24 teclas numeradas con notas reales de órgano de tubos; arriba, el libro de partituras en grande, hojeable con flechas, que lee las imágenes de `StreamingAssets/Partituras` (se agregan copiándolas; `scripts/partituras_limpiar.py` les saca el cuadriculado pintado). La secuencia es **9 9 11 13 13 8**; si se equivoca, empieza de nuevo. Al acertar se abre el arco ciego, Cristian comenta y **termina la demo**. Sin pedal de fuelle. 🔴 Pendiente: cómo deduce el jugador el 8 que tapa la mancha.
- 2026-12-02 — **Palito es un ángel con alas negras (autor).** Pelo largo, bigote, gorro, anteojos de sol, remera de banda sin mangas, jean y borcegos. Referencia: `output/personajes/npc_palito/referencias/palito-angel-alas-negras-ref.png`. Por eso no olvidó la música: el Evento borró la memoria de los humanos y a él no lo alcanzó (autor, 2026-12-02).
- 2026-12-07 — **Las 16 animaciones nuevas de Cristian en Unity (autor: «que no resbale», «en las diagonales la cara mira hacia donde camina»):** 8 caminatas y 8 quietos v2 (MiniMax H3 Lite desde las imágenes quietas aprobadas; el quieto de frente es animado, 15 s a 12 fps). Clips en `Cristian2dPlayer/v2/` conectados a `CristianPlayer2D.controller`; los Talk_* usan el quieto de su dirección; los clips viejos quedan para volver atrás. Para que el pie apoyado no patine: **Settings Manager de AC** con `verticalReductionFactor` 0,2 (antes 0,15) y `rotationsAffectedByVerticalReduction` apagado (antes las caminatas de frente y espaldas cubrían de 20° a 160° de la pantalla); **cada ciclo remuestreado** para que el pie avance lo mismo que AC mueve al personaje (`scripts/sprites_v2.py`); **diagonales con el cuerpo girado ~20°**, no 45°; en las de abajo la **cabeza y la mirada van hacia el rumbo**, nunca a cámara. **Una sola paleta** para las 16 (`scripts/paleta_v2.py`, la del traje aprobado de `tocho_idle`): antes el traje cambiaba de tono al girar. Sombras: `ApoyosTocho` recalculado con las carpetas v2. Revisado en Play en los 9 escenarios: tamaño, pies sobre el piso, luz y sombra de contacto bien. Pendiente: en recorridos muy empinados hacia abajo en diagonal (55°–67° en pantalla) el pie todavía patina, porque las diagonales de abajo avanzan a ~30°.
- 2026-12-08 — **Caminatas en diagonal hacia arriba rehechas (autor: «tiene como un paso raro»).** UR sale de un video nuevo con zancada larga y los pies por carriles separados; **UL es su espejo**, con los tajos del saco devueltos al omóplato derecho (`scripts/espejar_diagonal.py`). Los estados Walk_UR/UL (y WalkJim_UR/UL) corren a **velocidad 0,62** en el Animator: con el anti-deslizamiento de AC, Cristian avanza más lento en esas diagonales sin patinar y el paso tiene el mismo ritmo que en las otras direcciones (~1,5 s por ciclo).
- 2026-12-08 — **Cristian: cabeza 15% más grande (autor: «la cabeza la veo muy chica»).** El diseño medía ~1/8 cabezas contando el pelo, con la cara (línea del pelo al mentón) en 8,5% del alto contra ~10% en un adulto. Se agrandó por programa (`scripts/cabeza_grande.py`, escala suave desde el cuello) en las 8 caminatas, las 8 quietas, Talk_D ~~y las 2 del taller de Jim~~: ~1/6,9 cabezas. Las proporciones del cuerpo no cambian. Pendiente: Empujar_Agarrar y Empujar_Todo (Morgue), de la serie vieja. ~~Imagen nueva que se genere de Cristian: pedir la cabeza a esta escala.~~ El ajuste corresponde a los sprites de Unity (aclaración del 17/12/2026).
- ~~2026-12-07 — **En el taller de Jim, Cristian da menos pasos en vertical (autor: «tiene que dar montones de pasos para llegar»):** el fondo de `CasaJimInterior` está visto desde ~28° (el resto, ~12°). Esa escena usa **reducción vertical 0,65** (override en su SceneSettings) y caminatas de frente y de espaldas **vistas desde 28°**, con zancada más larga en pantalla (estados `WalkJim_*`/`IdleJim_*`; las otras 6 direcciones reusan las normales). Las elige la ActionList `Cristian_AnimPorEscena`, que corre en el evento global «Scene/Change/After» y al empezar el juego.~~ ⚫ Descartado el 2026-12-08 (ver la línea siguiente).
- 2026-12-09 — **Axel / Kelin Duma (autor):** siempre fue un resentido, con hambre de fama y envidia;
  apostó a La Babosa y vio que nunca iba a llegar a nada por el pánico escénico de Cristian, y
  encontró el atajo. El disfraz es corte de pelo nuevo, lentes negros, maquillaje y ropa de escenario
  (sin peluca). **Fingió su muerte unos meses antes del Evento**; cómo la fingió, queda por inventar.
  La línea del clímax «Vos tocabas y la gente te miraba» se reemplaza (ver `npc_kelin_duma.md`).
- 2026-12-08 — **Se quitan las caminatas a 28° del taller de Jim (autor: «quedaron horribles»).** El taller usa las mismas animaciones y la misma reducción vertical que el resto de las escenas; se borraron los estados WalkJim_*/IdleJim_*, la lista `Cristian_AnimPorEscena` y su evento (`scripts/unity_eval/quitar_anim_jim.cs`). Vuelve a dar más pasos en vertical que en las otras escenas.
- 2026-12-07 — **El Debug cambia de escena por nombre, no por número (autor: el hito «López Lecube» llevaba al pasillo de Jim):** el perfil de build activo (`macOS - all scenes`) tiene su propia lista de escenas en otro orden, y el número de cada escena depende del perfil. Hitos (`scripts/unity_eval/debug_hitos.cs`) y botones de ESCENAS (`scripts/unity_eval/debug_escenas.cs`, una ActionList `Debug_Ir_<Escena>` por botón) van por nombre; se agregaron los botones de las dos escenas de la iglesia.
- 2026-12-07 — **Palito murió y nadie lo sabe (autor).** Sus alas negras no las vio nunca nadie: **solo Cristian las ve**. Tiene la **voz súper grave, rockera y rasposa**.
- 2026-12-02 — **Iglesia de López Lecube, interior (autor):** escena `IglesiaLopezLecubeInterior` con el fondo `iglesia-interior-01-arco-ciego-cerrado`; se entra por la puerta del exterior y `Ir` afuera vuelve a ella. Hotspots con textos: órgano (de fuelle, teclas numeradas), partitura del atril (*Por una cabeza* con el final tapado por cera), banco, lámpara y altar prendidos («o no estoy solo»), araña, vitrales (sin Santa Cecilia), arco ciego (siembra la entrada secreta), banderas, crucifijo, bancos. El minijuego del órgano queda para después.
- 2026-12-02 — **Iglesia de López Lecube, exterior (autor):** escena `IglesiaLopezLecubeExterior` con el fondo `iglesia-exterior-06-lateral-despues-de-la-lluvia` (noche, el farol de la puerta ilumina a Cristian). Se llega en la camioneta: tras «López Lecube, allá vamos.» el mapa grande muestra la púa viajando. Hotspots: iglesia (Mirar: «La increíble iglesia de López Lecube, en el medio de la nada.») y puerta (Usar camina a los escalones; el interior es lo próximo). Global nueva `EnLopezLecube`: el mapa grande pone la púa en López Lecube.
- 2026-12-02 — **Tanque de combustible de la camioneta (autor):** hotspot `tanque-combustible-camioneta` en el frente de la casa. `Mirar`: no tiene tapa, el papá le puso un trapo, «una especie de molotov gigante». El bidón con gasoil se usa con el tanque (o con la camioneta): Cristian camina hasta el tanque y carga (`CamionetaConGasoil`).
- 2026-12-02 — **Escala, luz y sombras de todas las escenas (autor pidió realismo):** la escala de Cristian es lineal con la perspectiva del fondo, medida contra puertas, sillas y bancos (living de los padres: 1,09 en la puerta del comedor → 2,0 adelante; pasillo de Jim: 0,99 → 1,80 junto a las sillas, frenada a 2,3 adelante para que entre en pantalla). Personajes, NPCs, muebles sueltos y objetos que se recogen llevan `SombrasPersonaje` (contacto + proyectada desde las luces con `ArrojaSombra`); la sombra se oculta sola cuando AC oculta el objeto. Las escenas de día de lo de Jim tienen «Sol» en vez de la contraluz de atardecer copiada. El fuego del living parpadea (Animator: luz, resplandor en el piso y fuerza de la sombra); los tubos de la morgue y la estación tartamudean. Post-proceso suave en todas: bloom en luces y viñeta (`Visuals/Iluminacion/PostProceso_ARG`).
- 2026-12-02 — **Inventario como flight case negro (autor):** vista desde arriba, con espuma
  negra, dos extremos fijos y un hueco repetible por ítem. Arte en
  [flight-case-negro](../output/inventario/flight-case-negro/).
  En Unity se usa la variante en perspectiva (`item_inventario_flight_case`): el estuche crece un hueco por
  ítem (los huecos vacíos se apagan) hasta 13; con más aparecen las flechas, que solo se ven cuando sirven.
  Al recoger un ítem ya no brilla ni titila en la barra: el estuche aparece grande en el centro con un hueco
  vacío al final, el ítem nuevo parpadea tres veces en ese hueco y queda, y el estuche se va (autor, 2026-12-02).
- 2026-12-02 — **El teléfono público se disca de verdad (autor):** `Usar` abre el teclado Entel
  (`item_telefono_publico`); los dígitos aparecen en la pantalla y DIAL llama. La estación (492012) suena dos veces y
  atiende el chofer; otro número da ocupado. Reemplaza el discado en un clic.
- 2026-12-02 — **Ajustes del tramo del gasoil (autor):** el teléfono público se puede usar apenas Cristian vio que
  el teléfono distrae al chofer (ya no hace falta leer el remito antes) y Cristian no dice el número al discar; la
  llamada se ve con una sola imagen (Cristian y el chofer) y, cuando Wipi toma el tubo, queda Wipi chiquito arriba a
  la izquierda mientras Cristian anda libre; `Examinar` el remito camina hasta el surtidor; `Usar` el tanque de la
  ambulancia la primera vez dice y dispara lo mismo que mirarlo; el bidón con bomba tiene su propia imagen y texto de
  `Examinar`; y en la casa de los padres, ir al comedor lo frena Papá: «Esperá un poco, que acaban de limpiar el piso
  y está mojado».
- 2026-12-02 — **Los destinos de los mapas dicen «Ir a <destino>» al pasar el mouse:** en el mapa del pueblo
  (y en las salidas con el verbo Ir) el hotspot se llama solo con el lugar («a lo de Jim», EN «Jim's place»),
  porque AC le antepone el verbo Ir / Go to; antes salía «Ir Ir a lo de Jim». En el mapa grande la frase de
  Cristian al abrirlo va en segundo plano, para que las etiquetas «Ir a López Lecube / Bahía Blanca / Felipe
  Solá» se vean de entrada (autor).
- 2026-12-02 — **Anotación roja en la servilleta del BAR 27:** le avisa a Cristian que el MP3
  modificado puede des-kelindumizar parlantes con música de verdad. Indica elegir la canción,
  presionar el botón del rayo y tocar el parlante objetivo. También indica que se pueden cargar
  archivos MP3 desde un pendrive USB. Le pide que riegue rock por donde
  pueda y cierra con una mano haciendo los cuernitos. Va debajo del PD, aparte de los seis pasos.
- 2026-12-02 — **El teléfono del kiosco suena con letras, no con subtítulo:** el «¡RIIIINNG!» se encimaba con los
  textos del chofer y de Cristian. Ahora son letras de historieta **RIIING!** que tiemblan saliendo de la puerta y
  de la ventana del kiosco, prendidas solo durante cada timbrazo (igual en inglés y en español).
- 2026-12-02 — **Ajustes de la tarde (autor):** el número equivocado solo da ocupado, sin pista; las teclas del
  teléfono no se resaltan; Wipi se ve en pantalla cuando habla durante la llamada; en el mapa grande, si Cristian no
  quiere o no puede ir a un destino lo dice sin cerrar el mapa; opción nueva con Jim y Frames: tienen las mismas
  zapatillas porque estaban dos por uno; y **todo destino que se habilita en un mapa se marca una sola vez con un
  círculo de grafiti** (lo de Jim en el mapa del pueblo, López Lecube y La Tapera en el mapa grande).
- 2026-12-01 — **Diálogo de Wipi en nube Brasa:** la nube se mantiene animada mientras habla,
  desprende volutas y se disuelve por completo en humo al terminar. El texto del diálogo se retira al
  iniciar el cierre. Ver [la ficha de Wipi](personajes/npc_wip.md#7-estados-y-assets).
- 2026-12-01 — **Las secciones 1 a 8 de esta biblia se llenan con lo aprobado**, y esta biblia manda
  sobre `idea_v06.md` y los walkthroughs (orden de autoridad al principio del archivo).
- 2026-12-01 — **El órgano de López Lecube abre la entrada secreta a La Tapera**; no es la puerta al
  BAR 27. `pz_el_portal` y `pz_la_tablilla`, descartados. La demo corta ahí.
- 2026-12-01 — **La morgue vigente es la de Unity:** cajón 37, chofer solo por el intercomunicador
  («voz de lata»), sin playón (`esc_playon_penna` descartado) y sin `pz_familia_avisada` (descartado).
- 2026-12-01 — **Lo de Jim pasa en `esc_casa_jim_interior`**: mesa de madera con la pata corta, la
  bomba como calza ~~y la billetera como reemplazo. `esc_pasillo_casa_jim`, descartado.~~ *(superado: la calza es el trozo de madera, ver abajo; el pasillo NO está descartado, ver 2026-12-07)*
- 2026-12-07 — **El pasillo de Jim (`esc_pasillo_casa_jim`, Unity `PasilloCasaJim`) está vigente** (autor): se entra desde `CasaJimExterior` por la reja lateral; ahí se recoge el trozo de madera vieja para la pata de la mesa de `CasaJimInterior` y hay un parlante de pie hackeable (`item_parlante2`, suena Kelin Duma hasta hackearlo). El «descartado» del 2026-12-01 fue un error de la auditoría de consistencia.
- 2026-12-01 — **La distribuidora es PampaPetrol** (ficticia), no YPF.
- 2026-12-01 — **El juego es bilingüe: inglés (por defecto) y español** (autor). Se elige en Menú → Options → Language. Con inglés, todo en inglés (verbos, carteles, ítems, hotspots, opciones y diálogos); con español, todo en español. Es el sistema de idiomas de Adventure Creator: el texto escrito en Unity es el *Original* (deshabilitado), y cada una de las 890 líneas tiene su versión *English* y *Español* en el Speech Manager; Settings Manager → idioma por defecto 1 (English). **Al agregar o cambiar texto en Unity hay que volver a correr Gather text y traducir las líneas nuevas**, o en inglés se ve el original en español. La ficha de la camilla dice **Juan Pérez**.
- 2026-12-01 — **PampaPetrol, no PetroPampa** (autor, mismo día): la distribuidora se llama PampaPetrol en los textos y en el remito. **La estación sigue siendo Isaura**, por decisión del autor.
- 2026-12-01 — El encabezado de las dos variantes del remito lleva el logo de **PampaPetrol**. La tercera línea manuscrita dice **ORDER ID 3421**.
- 2026-12-01 — Al sonar Kelin Duma salen rayos del parlante. Después de hackearlo, cuando suena música real, salen notas que bailan. El diseño está en `output/bandas/parlante/parlante.md`. **Cada parlante tiene su variante según hacia dónde sale el sonido** (morgue → derecha, casa de Papá → a los dos lados): viven en `output/items/item_sonido_animacion_kelin/` y `…_realmusic/` (`VARIANTES.md`), las genera `scripts/sonido_animaciones.py`.
- 2026-12-01 — **La tele de Papá larga rayitos de Kelin por los costados mientras está prendida**; al apagarla desaparecen (variante `kelin_tele`).
- 2026-12-01 — **Puertas: siempre el verbo Usar**, y Usar hace caminar a Cristian hasta la puerta. Agarrar y Empujar no se habilitan en puertas (autor).
- 2026-12-01 — **Al recoger un ítem** se muestra la barra de inventario, el ítem nuevo late y brilla (alterna con su versión «seleccionada», `scripts/inventario_seleccionado.py`) y suena un lick de guitarra (lo sintetiza `scripts/sfx_lick_rock.py`). Reemplaza al recuadro suelto «Recogido».
- 2026-12-01 — **Después de revisar el tanque de la ambulancia** (Mirar/Examinar o Usar el bidón), en este orden: Wipi le dice que Jim compra de todo por internet; se abre el mapa de Felipe Solá y lo de Jim titila hasta quedar habilitado; suena el ¡RIIING! y el chofer entra a atender. En Unity: Cutscene `Tanque: Wipi y mapa` de la estación (autor).
- 2026-12-01 — **La bomba de Jim, pista sutil:** Mirar y Examinar ya no dicen «esto es para la ambulancia»; describen que chupa por una manguera y larga por la otra, y guiñan al «no lo chupo ni muerto» del tanque (autor).
- 2026-12-01 — **El control remoto se desarma con Examinar**, no con el clic: se ve en grande, Cristian dice «Estas pilas me van a servir.», le saca las pilas y la imagen pasa al control sin pilas. El clic lo elige para usarlo (autor).
- 2026-12-01 — **Rayos de Kelin al doble de tamaño** que las notas de la música real (`ESCALA_KELIN` en `scripts/sonido_animaciones.py`) (autor).
- 2026-12-01 — **MP3: al pasar el mouse por el costado derecho**, a la altura del botón rojo, el cartel dice «Acá tiene un conector para cargarle música con un pendrive» (autor).
- ~~2026-12-01 — **La calza de la mesa de Jim es la billetera doblada arriba del trozo de madera** (`item_trozo_madera_vieja`, se recoge en el pasillo de Jim). Se combinan en el inventario («Billetera con madera») y eso se usa con la pata, la mesa o la bomba: «¡Oh! Si doblo la billetera arriba de la madera, tiene el mismo alto que la bomba. Queda perfecto.» La madera con cualquier otra cosa: «Mmm, no son del tamaño adecuado.» Cualquier otro objeto con la pata/mesa/bomba: «Necesitaría algo del tamaño justo si quiero dejar la mesa estable.»; después del canje, «La mesa ya está firme. Mejor no la toco más.» (autor).~~ *(superado el 2026-12-01: ver la línea siguiente)*
- 2026-12-01 — **La calza de la mesa de Jim es solo el trozo de madera vieja** (`item_trozo_madera_vieja`, del pasillo de Jim). La billetera ya no participa y la madera no se combina con nada; el ítem combinado se borró. Se usa la madera con la pata, la mesa o la bomba: «Este taco de madera tiene el mismo alto que la bomba. Queda perfecto.» Pista: Examinar la madera — «Un taco de madera vieja, bajito y macizo. Para sostener algo, viene justo.» (autor).
- 2026-12-01 — **Jim no deja tocar la estantería del taller:** son pendientes de clientes (autor).
- 2026-12-01 — **Pasillo de Jim:** se camina por el frente, alrededor de la mesa de carrete y un tramo del caminito del fondo; si sigue hacia atrás, Cristian dice «No hay nada interesante ahí atrás.» y vuelve (trigger `Fondo del pasillo`) (autor).
- 2026-12-01 — **Las frases esperan un clic o una tecla** (Espacio/Enter) para pasar a la siguiente, en todo el juego (Speech Manager: *Display subtitles forever*). El texto de Wipi tiene tamaño fijo (ya no se achica mientras aparece) y su globo va a la izquierda, sin tocarle la cabeza (`speechMenuPlacement` de WipiVoz en (-475, -100): a la izquierda y con la cola a la altura de la boca, medido con Wipi grande en la ventana Game maximizada) (autor).
- ~~2026-12-01 — **La animación idle de Cristian (de frente) va al triple de lento:** 18 s por ciclo en vez de 6 (velocidad 1/3 del estado `Idle_D` en el Animator) (autor).~~ ⚫ Superado el 2026-12-04.
- 2026-12-01 — **Rueda de verbos:** al pasar el puntero por un verbo, el cartel dice el verbo y el objeto («Mirar puerta» / «Look at door») (Cursor Manager: *Prefix cursor labels*) (autor).
- 2026-12-01 — **Pistas de Wipi en tres escalones:** «¿Estás seguro?» → pista sutil → pista explícita.
  Para que el juego no sople todo de entrada.
- 2026-12-01 — **El cierre de la demo es musical:** notas borradas que se deducen probando o con el MP3,
  la entrada secreta con luz cálida y «TO BE CONTINUED — #SAVETHEMUSIC» (en inglés en todos los idiomas).
  **Alternativa 1 aprobada:** Cristian acciona el fuelle con el pie mientras el jugador completa el
  remate. ⚫ La maceta sobre el pedal queda como diseño histórico.
- 2026-11-30 — **Pasaron 6 meses entre el Evento y la muerte de Cristian.**
- 2026-11-30 — **La prueba de Wipi es el chiste de la lamparita** (sin Charly García) y el tango es
  «uno sobre una carrera de caballos», para que se entiendan en cualquier país.
- 2026-11-29 — **Cristian tiene un solo tono de voz** en todo el juego.
- 2026-11-28 — **No hay llaves ni celular:** el cajón 37 trae MP3, billetera vacía, servilleta y mapa.
- 2026-11-14 — **La Babosa: Tocho (voz y ~~1ª~~ guitarra), Frames (~~2ª~~ guitarra), Jim (batería) y Axel
  (bajo).** *(guitarras invertidas el 2026-12-13: Frames es la 1ª y Cristian la 2ª)* Dos rescates: Frames y Jim. Maira, el bajista sin nombre y el quinto miembro, descartados.
- 2026-11-12 — **Rueda punk de 6 verbos** con `Choose Hotspot Then Interaction`. Supera R15–R17.
- ⚫ *Superadas por la rueda del 2026-11-12 (se conservan como historial):*
- ~~2026-08-27 (R15)~~ — **Barra de verbos con los 9 verbos de Thimbleweed Park**: Abrir, Cerrar, Dar,
  Coger, Mirar, Empujar, Tirar, Hablar con, Usar. Reemplaza el cursor contextual de R13. Ver el Sistema de interacción.
  - **Deroga** la regla "un hotspot = una acción", que era una restricción de R13.
  - **Cierra** el hallazgo H2 del debate de la morgue: con los verbos en pantalla, ningún puzzle puede
    fallar porque el jugador no sepa que un verbo existe.
- ~~2026-08-27 (R16)~~ — **La barra de verbos no es fija: cambia según la circunstancia.** Habilita el
  **modo instrumento** — la barra se convierte en el órgano o en la interfaz de ritmo —, que es la
  respuesta al bloqueante técnico del demo. Ver el Sistema de interacción.
- ~~2026-08-27 (R17)~~ — **`Golpear` es un verbo efímero que aparece solo en las gavetas de la morgue.**
  Se descarta `Tocar` como décimo verbo permanente. **El set base se queda en nueve** y no hace falta
  ningún verbo permanente nuevo: la tapera también es golpear, y el órgano se resuelve con `Usar`.
  - **Deroga** la ley propuesta de "los verbos se quitan, nunca se agregan"; la reemplazan las **dos
    leyes del verbo efímero** de el Sistema de interacción.
  - **Consecuencia:** el puzzle de la gaveta hueca **deja de ser tutorial de nada**. Ver sección Abiertas.

### Abiertas (pendientes de decidir con el usuario)
- [x] ⚫ *Obsoleta con la rueda de 6 verbos:* **¿`Golpear` sirve también en la puerta de la tapera?** Si sí, ahí **no puede ser efímero**:
      el puzzle de la tapera *es* darse cuenta de que la cuerda es un timbre para músicos, y un botón
      que aparece lo resuelve antes de empezar. Tendría que estar disponible desde antes de llegar.
      Ver el Sistema de interacción, ley 1.
- [ ] 🟡 **El detalle del menú del órgano** (y la interfaz de ritmo de la tapera, si sigue). Antes: **Las dos interfaces de ritmo y melodía**: cuántos golpes, con qué se golpea, cómo se muestra
      el patrón a imitar. R16 decidió *dónde* van (la barra se convierte en el instrumento); falta
      *cómo* son por dentro.
- [x] ⚫ *Obsoleta: la morgue de Unity no tiene gavetas.* **¿Sigue el puzzle de la gaveta hueca?** R17 le quitó su justificación: era el tutorial
      obligatorio de una mecánica posterior, y con un verbo efímero lo que enseña muere en esa
      habitación. Ahora se defiende solo como puzzle. **Es el mejor candidato de recorte** si se baja
      de 7 nodos. Ver `gdd/debates/2026-08-27_morgue_puzzles_v2_propuesta.md` H5.
- [x] **¿Caminar es clic sin verbo?** Sí, así está en Unity.
- [ ] 🔥 **Los cinco del BAR 27 son personas reales** con herederos que litigan por su imagen. Bloquea
      publicar la demo. Ver `npc_kurt.md` sección 9.
- [ ] 🔥 **La postura pública sobre la IA:** el arte de prototipo se hace con IA y el villano es un
      modelo de IA.
- [ ] 🔴 **Cómo se viaja al BAR 27** entre rescates (ya no es el órgano).
- [ ] 🔴 **Punto medio, clímax y qué se hace con el modelo al final.**
- [ ] 🟡 **El chiste de «Nirvana eran tres»** era de cuando faltaba la 2ª guitarra; ahora el que falta
      es el bajista.
- [x] **Por qué el hospital no le avisó a Papá:** resuelto el 2026-12-01 con una línea del chofer en la morgue (el camillero es el que avisa a las familias y se olvida siempre).
- [x] ~~🟡 **Axel en el clímax dice «Vos tocabas y la gente te miraba»** (`npc_kelin_duma.md`), y La Babosa
      nunca tocó en vivo: hay que ajustar la línea o aclarar que habla de los ensayos.~~ Resuelto el
      2026-12-09: línea nueva sobre el pánico escénico.
- [ ] 🔴 **Cómo pudo Palito intervenir en la Tierra estando muerto** (rescatar los instrumentos de La
      Babosa). Es una cuestión aparte de por qué el BAR 27 elige a Cristian, que sí quedó resuelta
      (autor, 2026-12-13).
- [ ] 🔴 **Cómo fingió Axel su muerte**, unos meses antes del Evento (autor, 2026-12-09: «en otro momento»).
