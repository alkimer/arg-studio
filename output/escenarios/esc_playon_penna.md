# `esc_playon_penna` — Playón de servicio del Hospital Penna

| | |
|---|---|
| **Estado** | 📗 **aprobado** (R21) · locación real |
| **Puzzles** | `pz_la_placa` |
| **Personajes** | `npc_tocho` · `npc_chofer_ambulancia` |
| **Conecta con** | `esc_morgue_penna` (puerta de servicio) · `esc_ambulancia` (salida) |
| **Diseño** | `gdd/walkthroughs/morgue_v4.md` |

> **Primer exterior del juego.** La primera vez que el jugador ve el mundo de arriba después de haber
> muerto: sale de un sótano con fluorescente frío a las ocho de la mañana. **El contraste de luz entre
> los dos escenarios es el momento, no el decorado.**

🔴 **No generar este escenario antes de tener la semilla de estilo de la morgue**, o los dos primeros
escenarios del juego no van a parecer del mismo juego.

## Las tres capas

| Capa | Qué | Se puede prescindir |
|------|-----|---------------------|
| **1 · Fondo base** | el playón: muros, hormigón, la rampa, la puerta de servicio, luz, profundidad | ❌ no |
| **2 · Assets obligatorios** | la ambulancia | ❌ no |
| **3 · Decorativos** | lo que dice que el chofer espera acá todos los días | ✅ **sí** |

---

# 1 · FONDO BASE

## Prompt vigente — v3 · 2026-09-09

> ✍️ **Escrito por el autor sobre el render, no redactado por un agente.** Es el prompt **exacto** con
> el que salió el fondo del playón. Se transcribe **tal cual**, con sus erratas y su puntuación: es lo
> que lo hace reproducible junto al `--profile`.
>
> **Sigue la misma sintaxis que la v6 de la morgue** —frases cortas separadas por punto, plano por
> plano— y comparte con ella el `--profile 5klhcy6`. **Ese perfil es lo que hace que los dos primeros
> escenarios del juego parezcan del mismo juego**, y reemplaza a la semilla de estilo que este archivo
> venía esperando.

### 1.a · Prompt del autor — el que se generó

> 🔴 **Última revisión: se le agregó `--sref`.** El cuerpo del prompt no cambió ni una palabra respecto
> de la primera pasada; lo único que entró es la referencia de estilo. Ver *Los tres parámetros* abajo.

```
Ambulance parking yard behind an public hospital, exterior, early morning. Hand painted 2D game
background, wide establishing shot, eye level raised 15 degrees. Left wall: heavy boxy industrial
service door standing wide open, cold teal fluorescent light spilling from dark basement beyond,
short concrete loading ramp at threshold. Center: old boxy ambulance van backed in rear first with
red medical cross painted on the right side, both rear doors swung open showing some details of its
interior. Stained concrete walls, cracked pavement, rusted downpipe, you can see the city
downhills.open sky, distant rooftops. Low raking dawn sun from right, hard glaring light, long
graphic shadows across ground. Harsh saturated orange sky,. Clear walkable ground across lower
third. Three depth planes, muted gouache texture, soft outlines. --chaos 5 --ar 16:9 --sref
https://s.mj.run/QmCG63hvKM4 --profile 5klhcy6 --v 8.2
```

**En español — para leer y discutir, no para generar:**

```
Playón de estacionamiento de ambulancias detrás de un hospital público, exterior, temprano a la
mañana. Fondo de videojuego 2D pintado a mano, plano general amplio, altura de los ojos elevada 15
grados. Pared izquierda: puerta de servicio industrial pesada y cuadrada abierta de par en par, luz
fluorescente verde azulada fría derramándose desde el sótano oscuro del fondo, rampa corta de
hormigón en el umbral. Centro: ambulancia furgón vieja y cuadrada estacionada de culata, marcha
atrás, con una cruz roja de medicina pintada en el lado derecho, las dos puertas traseras abiertas
mostrando algunos detalles de su interior. Paredes de hormigón manchado, pavimento agrietado, caño
de desagüe oxidado, se ve la ciudad cuesta abajo. Cielo abierto, techos lejanos. Sol rasante del
amanecer desde la derecha, luz dura y encandilante, sombras largas y gráficas cruzando el suelo.
Cielo naranja saturado y violento. Suelo caminable despejado en todo el tercio inferior. Tres planos
de profundidad, textura de gouache apagada, contornos suaves.
```

### Las tres decisiones de composición que trae la v3

| Decisión | Por qué |
|---|---|
| **La puerta de servicio pasa a la IZQUIERDA** | Continuidad de recorrido: de la morgue se sale por el portón del **extremo derecho**, así que al llegar al playón esa puerta queda a la izquierda. La v2 la tenía a la derecha |
| **La puerta va ABIERTA, con el fluorescente frío derramándose** | Es la puerta que Tocho **acaba de abrir para salir**. Y hace dos trabajos de arte: ancla la continuidad con la morgue —es la misma luz vista desde afuera— y le pone al playón **su única mancha fría** contra el naranja rasante |
| **El sol rasante pasa a la DERECHA** | La v2 lo tenía a la izquierda, escrito cuando la puerta estaba de ese lado. Con la puerta a la izquierda, luz de la izquierda la deja **a contraluz y la puerta se lee como una mancha negra** — y es el hotspot de vuelta a la morgue |

📌 **Lo que la v3 conserva del canon sin discusión:** la **rampa de hormigón** —sin ella la camilla no
sube y el final del escenario no se puede animar—, el tercio inferior libre, los tres planos y la luz
rasante con sombras largas que distingue este escenario de la morgue de un vistazo.

### 🔴 Los tres parámetros que el prompt no explica solo

| Parámetro | Qué es y por qué importa |
|---|---|
| **`--sref https://s.mj.run/QmCG63hvKM4`** | **La referencia de estilo, escrita como flag.** Es el mecanismo que hace que este escenario **pertenezca** al anterior: transfiere pincel, materia, color y luz sin copiar objetos. 🔴 **Si esa URL se cae, el prompt deja de reproducir su render** |
| **`--profile 5klhcy6`** | El mismo perfil que la v6 de la morgue. Es lo que sostiene la consistencia entre los dos primeros escenarios del juego, y **reemplaza a la semilla de estilo** que este archivo venía esperando |
| **`--chaos 5`** | La morgue fue con **15**. La Guía de arte pedía 8 fijo para todo prompt: **el chaos pasó a ser por escenario**, y este exterior quiere menos ruido que el sótano |

📌 **Y `--sref` contesta una pregunta que la ficha de la morgue tenía abierta en 🟡.** Ahí decía: *"a
verificar si `--sref <url>` sigue funcionando como flag escrito en V8.2, o si quedó solo como adjunto
de interfaz"*. **Funciona escrito.** Eso significa que la herencia de estilo de la capa 2 **sí se puede
versionar en el prompt** en vez de depender de un adjunto que el archivo no puede guardar — que era el
agujero de trazabilidad más grande que tenían las dos fichas.

⚠️ **`--sref` y `--profile` hacen cosas distintas y conviene no confundirlas:** el perfil es el gusto
general de la cuenta; el `--sref` es **esta imagen concreta**. Los dos juntos son lo que ata el playón
a la morgue.

### 🔴 Tres cosas de la v3 que chocan con este mismo archivo

**No las toqué en el prompt: son decisión del autor.** Quedan acá para no perder los motivos.

1. **La ambulancia está pintada en el fondo.** El bloque *Por qué el fondo NO lleva la ambulancia* la
   tenía en capa 2 con `--no ambulance, van, car`, porque **se va al final de la escena** y un objeto
   que cambia de estado no puede estar en el fondo. Con la v3 hay que **recortarla del render** o
   aceptar que `pz_el_traslado` pierda su animación de salida. Es el mismo choque que las camillas en
   la v6 de la morgue.
2. **`--profile 5klhcy6` contra la regla de personalización.** La ficha de la morgue tenía
   *"Personalización 🔴 apagada"* con el motivo escrito: encendida, **el mismo prompt le da distinto a
   dos cuentas y distinto a la misma cuenta en tres meses.** La decisión del autor la da vuelta: el
   perfil pasa a ser **el mecanismo de consistencia** entre escenarios. ⚠️ **El costo sigue existiendo:**
   el `5klhcy6` hay que anotarlo como parte del canon visual, porque **sin ese perfil ninguno de los dos
   prompts reproduce su render.**
3. **`you can see the city downhills`.** Las locaciones de este juego son lugares reales y **el Hospital
   Penna está en Bahía Blanca, que es plana.** Una vista de la ciudad cuesta abajo es un paisaje que no
   existe ahí. Si el render igual quedó bien, es una licencia — pero es una licencia, no la locación.

📌 **Las erratas del prompt —`an public hospital`, `downhills.open sky`, `orange sky,.`— se dejan tal
cual.** Corregirlas es cambiar el prompt, y con `--profile` y `--chaos 5` de por medio, el que
reproduce el render aprobado es este, con erratas y todo. Si alguna vez se limpian, va como **v4** con
un render nuevo al lado.

## Qué decidió la v2 · 2026-08-31 — 🟡 superada por la v3

> 🟢 **La paleta quedó decidida.** El autor resolvió el 2026-08-31 que **el juego va siempre en color
> saturado y no hay paleta base apagada.** El A/B que tenía la v1 está resuelto por decisión: gana la
> saturada, y **el candidato saturado que este archivo ya tenía escrito es la base de esta v2.**
>
> 🔴 **Y este escenario es el que más riesgo corre con esa decisión.** Ver la advertencia de abajo:
> el playón tiene un trabajo dramático que un amanecer bonito le arruina.

### 1.a · Exploración

```
Service yard behind an old Argentine public hospital basement, early morning,
hand-painted 2D adventure game background, thick irregular dark ink outlines, flat
colour, two-tone shading, exaggerated forced perspective, wide angle lens distortion,
no straight lines, stained concrete, low raking dawn light from the left, long
graphic shadows, fiery orange dawn sky, deep violet shadows, saturated vibrant bold
colours, charcoal ink and dirty bone and rust palette, empty ground
across the lower third
--ar 16:9 --stylize 180 --chaos 8 --v 8.2 --no text, watermark, ui, faces, crowd, traffic, vehicles, melted, drooping, photo, realistic
```

### 1.b · Fondo base completo

```
Service yard behind the basement of an old Argentine public hospital, early morning,
hand-painted 2D adventure game background, wide establishing shot, eye level raised 15
degrees, thick irregular dark ink outlines, flat colour with two-tone shading, dry brush
texture, exaggerated forced perspective, wide angle lens distortion, no straight lines
anywhere, walls leaning inward, massive foreground shrinking rapidly to a small
background, bold graphic silhouettes, hard edged triangular shadows, solid heavy volumes,
a short concrete loading ramp rising on the left, a heavy wide service door into the
building on the right, stained concrete walls, rusted downpipe, weeds through cracked
pavement, fiery orange dawn sky, deep violet shadows, toxic green weeds, saturated
vibrant bold colours, high contrast stylised gradients, low raking light from the left,
long graphic shadows, charcoal ink and dirty bone and rust accents, empty walkable ground
across the lower third, three depth planes, tall dark wall framing the foreground
--ar 16:9 --stylize 180 --chaos 8 --v 8.2 --no text, lettering, signage, watermark, signature, ui, faces, crowd, people, traffic, ambulance, van, car, melted, drooping, photo, realistic
```

### 🔴 El riesgo que la decisión de paleta le crea a ESTE escenario

**Esta advertencia era importante cuando la saturación era una opción. Ahora que es la regla, es
crítica.**

El playón tiene un trabajo dramático concreto: **es la primera bocanada de aire después de morir.** Si
sale demasiado hermoso, el contraste con la morgue se vuelve *"salí de un sótano y el mundo es lindo"* —
y **el mundo no es lindo, es un mundo al que le sacaron la música.**

**Lo que buscás no es "amanecer bonito": es "amanecer que no te alegra".** Naranja fuerte y frío al mismo
tiempo, hormigón manchado, sin nada verde vivo salvo la maleza que nadie corta.

⚠️ **Antes, la paleta apagada te protegía de este error sola.** Ya no. **Ahora el freno tiene que estar
en el prompt y en el criterio de aceptación del render:**

| Se acepta | Se descarta |
|---|---|
| Naranja saturado **y duro**, de sol rasante que encandila | Naranja **cálido y suave**, de postal |
| Violeta profundo en las sombras | Violeta lavanda, decorativo |
| Verde tóxico **solo en la maleza que nadie corta** | Verde vivo, de jardín cuidado |
| Hormigón manchado, herrumbre | Superficies limpias |

**El test:** si el render da ganas de vivir ahí, está mal. Tiene que dar ganas de irse.

### ~~1.c · A/B de paleta~~ — 🟢 resuelto por decisión

Ya no se genera. La observación que lo motivaba sigue siendo cierta y ahora se cumple sola: **son las
ocho de la mañana y hay un amanecer**, así que este escenario es el que mejor sostiene la saturación de
todo el tutorial — en la morgue no hay ni ventana.

📌 Y del método sobrevive lo mismo que en la morgue: **repetir la `--seed` no aísla una variable.** La
seed reproduce la misma imagen solo con el prompt idéntico. Para comparar de verdad se edita el render
elegido con el edit model de V8.2, o se pasa como `--sref`.


### Por qué el fondo NO lleva la ambulancia

`--no ambulance, van, car` es deliberado, por el mismo motivo que las camillas en la morgue: **la
ambulancia se va al final de la escena**, y un objeto que cambia de estado no puede estar pintado en el
fondo. Va en la **capa 2**.

Y hay un segundo motivo: **`--no traffic` evita que MJ ponga dos vehículos.** Con dos ambulancias en
cuadro el jugador no sabe cuál es la suya.

### 🔴 La rampa: sin esto el puzzle es imposible

**La camilla tiene que subir a la ambulancia.** Si el playón se dibuja como un patio plano, **el final
del escenario no se puede animar**: no hay por dónde entra la camilla. No lo pedía ningún documento
antes de esta ficha.

| Opción | Ventaja |
|--------|---------|
| **Rampa de hormigón** 🟡 *recomendada* | Se lee de un vistazo, deja la ambulancia entera en cuadro —que es el objetivo del jugador— y da una **diagonal fuerte**, que en un playón vacío es lo único que lo salva de ser un rectángulo |
| **Muelle a la altura de la caja** | Más industrial, y explica mejor por qué el playón existe |

### La luz es el puzzle de este escenario

La Guía de arte pide *una fuente direccional dominante por escenario, recortada en masas gráficas de luz y sombra.*

- **La morgue:** fluorescente **desde arriba**, frío, sin dirección clara, sombras cortas y duras.
- **El playón:** sol **rasante desde un lado**, a las ocho, **sombras largas**.

**Las dos imágenes tienen que verse distintas de lejos, con los ojos entrecerrados.** Si las dos quedan
grises y planas, el momento de salir se pierde — y es la única recompensa emocional del tutorial.

⚠️ **Pero lo que cambia entre los dos escenarios es la LUZ, no el mundo.** La paleta ahora es saturada
en los dos —lo decidió el autor el 2026-08-31— así que **la saturación ya no distingue el sótano del
exterior: los distingue la dirección y la dureza de la luz.** El mundo de arriba no es más lindo, es el
mismo mundo con otra luz. Los acentos siguen siendo de **óxido** `#C65A32` —herrumbre, no calidez,
y sobrevive porque es color de material— porque la Guía de arte reserva el **rojo saturado de rock** para
la música humana, y acá todavía no hay ninguna.

### Lo que MJ va a errar

| Va a errar | Arreglo |
|-----------|---------|
| **Va a meter un vehículo** aunque esté en `--no` | Descartar el render o recortarlo: la ambulancia es capa 2 |
| **La rampa va a quedar decorativa** — sin llegar a ninguna altura útil | Es lo único que hay que rehacer si sale mal |
| **Va a poner carteles con letras inventadas** | `--no signage` y pase de pintura si hace falta un cartel |
| **El tercio inferior no va a quedar libre** | Recortar y repintar el suelo |

---

# 2 · ASSETS OBLIGATORIOS

| # | Asset | Verbo · puzzle | Estados | Origen |
|---|-------|----------------|---------|--------|
| a | **Ambulancia de traslado** | `Mirar` · destino de `pz_el_traslado` | puertas de atrás **abiertas** · cerradas · vacía y con la camilla dentro | MJ aislado |

### 🔴 Sangrado atmosférico — el paso que hace que las capas pertenezcan

**Los assets se generan aislados sobre gris plano, así que salen con sombras neutras** — grises o
negras. Al componerlos sobre el fondo **se ven pegoteados**, y no por el recorte: por el color de la
sombra.

La Guía de arte (R22) lo resuelve con una regla de pintura: **el color del ambiente tiñe las sombras de los objetos.**

| Mal | Bien |
|-----|------|
| El lado oscuro de la camilla es **gris o negro** | El lado oscuro va hacia el **tono dominante de la habitación** |

**Paso obligatorio antes de dar un asset por hecho:** recolorear su lado en sombra hacia el color
dominante del fondo. **Nunca a negro ni a marrón.**

📌 Y por eso el prompt de cada asset dice `--sref <fondo aprobado>` **y además** nombra la dirección de
luz del fondo: son las dos mitades del mismo problema. El `--sref` da el estilo; el sangrado da la
pertenencia.

### 2.a · La ambulancia

```
single boxy old Argentine ambulance van, three quarter rear view with both rear doors
open, hand-painted 2D game asset, thick irregular dark ink outline, flat colour with
two-tone shading, dirty bone white body with rust accents and deep violet shadows, saturated, low
raking light from the left, plain flat mid grey background --ar 3:2 --style raw
--stylize 180 --chaos 8 --v 8.2 --sref <URL DEL FONDO APROBADO>
--no shadow, background scenery, street, road, buildings, text, lettering, logos, watermark, people
```

🔴 **El único requisito de proporción del escenario: que una camilla entre por las puertas de atrás.**
Es fácil de errar dibujando una ambulancia demasiado chica y caricaturesca — la deformación que pide la Guía de arte
tiene que respetar esa escala jugable.

📌 `--no logos, lettering`: una ambulancia real lleva cruces, números y el nombre del hospital. **Todo
eso se pinta**, o MJ inventa un idioma.

---

# 3 · ELEMENTOS DECORATIVOS — prescindibles

| Elemento | Qué aporta | Riesgo |
|----------|-----------|--------|
| **Colillas de cigarrillo** donde está parado el chofer | Gratis, y dice que espera ahí **todos los días** | Ninguno |
| **Contenedor de residuos patológicos** | Dice "hospital" sin un cartel | Bajo |
| **Malezas entre las grietas del hormigón** | Nadie mantiene esto | Ninguno — ya está en el base |
| **Bidones y una manguera enrollada** | Relleno de esquina con textura | Bajo |
| **Antenas de transmisión en el horizonte** 🟡 | **La primera vez que el jugador ve las antenas del Evento.** Baratísimo y planta el mundo entero | ⚖️ **Decisión abierta:** es un elemento narrativo nuevo en un escenario tutorial. Hay que decidir si el demo quiere mostrarlas tan temprano |

```
set of hand-painted 2D game props for a hospital service yard, isolated on a plain flat
mid grey background: a battered clinical waste bin on wheels, two plastic jerrycans, a
coiled hose, thick irregular dark ink outlines, flat colour with two-tone shading,
charcoal ink and rust palette, saturated bold colours, low raking light from the left --ar 3:2 --style raw
--stylize 180 --chaos 8 --v 8.2 --sref <URL DEL FONDO APROBADO>
--no shadow, ground, wall, text, watermark, people
```

**Variante con antenas**, si se aprueba: agregar al fondo base `distant broadcast antennas on the
skyline`.

---

# Verificación final

| # | Elemento | Capa | ¿Está? |
|---|----------|------|--------|
| 1 | Ambulancia con las **puertas de atrás abiertas** | 2.a | ⏳ |
| 2 | 🔴 **Rampa o muelle de carga** a la altura de la caja | 1 | ⏳ |
| 3 | Puerta de servicio, **del ancho de una camilla** | 1 | ⏳ |
| 4 | **Sitio despejado para el chofer**, que se lea contra el fondo | 1 | ⏳ |
| 5 | **Suelo libre y transitable en el tercio inferior** | 1 | ⏳ |
| — | **Un solo vehículo en cuadro** | 1 + 2.a | ⏳ |
| — | **Luz rasante y sombras largas**, distinta de la morgue | 1 | ⏳ |

## Notas de producción

- **El chofer no necesita walk cycle.** Está de pie fumando junto a la ambulancia, y todo lo que hace del
  lado de adentro pasa **con el jugador tapado por la sábana, a ciegas**. Le alcanzan una pose de pie y
  una de hablar.
- **Escala:** adulto de pie al 42-48% de la altura útil (la Guía de arte).
- **Dos personajes en cuadro a la vez** —Tocho y el chofer—, así que el fondo detrás del punto de
  conversación tiene que estar tranquilo. La Guía de arte pide *"detalle medio concentrado alrededor de hotspots,
  fondos y suelo respiran"*: acá el que respira es el centro.

## Versiones anteriores

### v2 · 2026-08-31 — 🟡 **superada por la v3**

**Qué sobrevivió, y es la mitad del archivo:** la advertencia de que **el amanecer no puede quedar
lindo** con su tabla de aceptación, la rampa como requisito de puzzle, la doctrina de la luz rasante
contra el fluorescente de la morgue, y la tabla de lo que MJ va a errar. **Todo eso aplica a la v3.**

**Por qué se reemplazó — tres cosas:**

1. **La puerta estaba del lado equivocado.** La v2 la ponía a la derecha; de la morgue se sale por el
   portón del extremo derecho, así que al llegar al playón tiene que estar a la izquierda. Era un
   error de continuidad de recorrido, no de arte.
2. **Le faltaba que la puerta estuviera abierta.** Tocho **acaba de abrirla para salir**, y con el
   fluorescente frío derramándose se gana el ancla de continuidad más barata del tutorial.
3. **La sintaxis.** La v2 era una tirada larga de comas, como toda la generación anterior de prompts
   del repo. La v3 está escrita en frases cortas plano por plano, igual que la v6 de la morgue, y con
   el mismo `--profile`.

### v1 · 2026-08-28 — 🟡 **superada**

**Por qué se reemplazó — la paleta:** el 2026-08-31 el autor cerró la contradicción que la Guía de arte
tenía abierta: **el juego va siempre en color saturado, sin paleta base apagada.** La v1 estaba escrita
sobre la paleta apagada (`petrol blue`) y proponía un **A/B para decidirla**, que la decisión volvió
innecesario. El candidato saturado que la propia v1 tenía escrito pasó a ser la base de la v2.

**Tres cosas más que se corrigieron en el mismo salto:**

1. **`--no soft gradients` y `--no photographic perspective`.** Midjourney toma cada palabra del `--no`
   por separado, así que dejaban sueltos **`gradients`** y **`perspective`** — y la Guía de arte **exige**
   perspectiva forzada de ojo de pez y gradientes muy estilizados. Reemplazados por `photo, realistic`.
2. **Ningún prompt pineaba `--v`.** El default de la cuenta es V8.1, así que lo que salía de esta versión
   no era del modelo que decía la biblia. Ahora todos llevan `--v 8.2`.
3. **Los prompts de la capa 2 no llevaban `--chaos 8`**, que la Guía de arte manda para todo prompt.

**Imágenes que salieron de esta versión:** ninguna. El escenario nunca se generó.

⚠️ **Pendiente, NO resuelto acá:** los prompts de la capa 2 siguen con `--style raw` y el fondo no lo
lleva. Es la decisión 2 de `gdd/debates/2026-08-31_version_midjourney_propuesta.md` y **necesita al autor.**

<details>
<summary>Prompt del fondo base de la v1, completo</summary>

```
Service yard behind the basement of an old Argentine public hospital, early morning,
hand-painted 2D adventure game background, wide establishing shot, eye level raised 15
degrees, thick irregular dark ink outlines, flat colour with two-tone shading, dry brush
texture, exaggerated forced perspective, wide angle lens distortion, no straight lines
anywhere, walls leaning inward, massive foreground shrinking rapidly to a small
background, bold graphic silhouettes, hard edged triangular shadows, solid heavy volumes, a short
concrete loading ramp rising on the left, a heavy wide service door into the building on
the right, stained concrete walls, rusted downpipe, weeds through cracked pavement, low
raking dawn light from the left, long graphic shadows, charcoal ink, petrol blue and
dirty bone palette with rust accents, empty walkable ground across the lower third,
three depth planes, tall dark wall framing the foreground
--ar 16:9 --stylize 180 --chaos 8 --no text, lettering, signage, watermark, signature, ui, faces, crowd, people, traffic, ambulance, van, car, melted, drooping, soft gradients, photographic perspective
```

</details>
