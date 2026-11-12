# Historia Macro — <Título provisional del juego>

> Estado: **parcial.** Las secciones 9 (Guía de arte) y 10 (Sistema de interacción) están
> completas y con decisiones aprobadas hasta R22 — son el contrato vigente para arte y para
> Adventure Creator. Las secciones 1 a 8 (pitch, tono, universo, protagonista, antagonista,
> reparto, arco, temas) siguen en placeholder —salvo el **tema central** de la sección 8, aprobado el
> 2026-10-06—: ese contenido vive hoy en
> `gdd/ideas/idea_v06.md` (vigente) y todavía no fue promovido a canon formal aquí. Este fichero
> lo rellena el `agente-orquestador` en diálogo con el usuario (Nivel 0). Es la única fuente de
> verdad del canon: si algo no está aquí escrito, no es canon.

## 1. Pitch
<Una frase: quién es el protagonista, qué quiere, qué se lo impide.>

## 2. Tono y género
- Género:
- Registro de humor:
- Referencias declaradas (juegos, cine, literatura):

## 3. Universo y época
- Lugar y época:
- Reglas del mundo (qué es posible aquí y qué no):
- Qué es "normal" para sus habitantes:

## 4. Protagonista
- Nombre / id:
- Deseo (qué persigue):
- Herida (qué le duele):
- Defecto (qué le complica la vida):
- Voz (cómo habla, latiguillos, qué nunca diría):
- Descripción visual:

## 5. Antagonista / fuerza opositora
- Nombre / id:
- Objetivo propio:
- Por qué es el espejo del protagonista:
- Descripción visual:

## 6. Reparto secundario

| id | Nombre | Función narrativa | Función de puzzle | Descripción visual |
|----|--------|-------------------|-------------------|--------------------|
| npc_ | | | | |

## 7. Arco principal (3 actos)
- **Detonante:**
- **Acto I:**
- **Punto medio (giro):**
- **Acto II:**
- **Clímax:**
- **Resolución:**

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
  - 🟡 El resto (visuales, sonoros, verbales) sigue en `gdd/ideas/idea_v06.md`.

## 9. Guía de arte (biblia visual)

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
- Nº de capítulos previstos:
- Nº aproximado de escenarios:
- Nº aproximado de puzzles:
- Duración objetivo de partida:
### Sistema de interacción: BARRA DE VERBOS · 9 verbos

🟢 **2026-11-12 — Decisión del autor: en Adventure Creator la interacción es `Choose Hotspot Then
Interaction`.** Primero se hace clic en el objeto y ahí aparece el menú con los verbos que ese objeto
acepta (menú `Interaction` de AC). Reemplaza la barra fija de abajo como forma de elegir el verbo. Lo
que sigue de esta sección (el set de verbos, `Usar` como combinación, los verbos efímeros) se conserva;
**la regla 1 ("los verbos están siempre en pantalla") queda superada**: ahora el jugador ve solo los
verbos que el hotspot acepta, y eso cambia las dos leyes del verbo efímero (un verbo que aparece en el
menú de un objeto ya avisa que ahí se puede hacer algo).

🟢 **2026-11-12 — La rueda de acciones (decisión del autor).** El menú que se abre al hacer clic en un
objeto es una **rueda punk de seis gajos** con una X central para cerrar (arte en
`output/ui/rueda-acciones/`). Los seis verbos, en sentido horario desde arriba: **Mirar, Examinar, Usar,
Empujar, Hablar, Agarrar**. Cada gajo tiene tres estados: crema (disponible), rojo (el mouse encima) y
gris (ese objeto no acepta el verbo). `Arrastrar` pasó a llamarse `Empujar`. Este set de seis reemplaza en
la práctica a los nueve de Thimbleweed de esta sección; falta decidir si `Abrir`, `Cerrar`, `Dar` y
`Tirar` vuelven en algún momento o se resuelven con estos seis.

🟢 **Decidido por el autor (R15).** Reemplaza la decisión R13 de cursor contextual.

| Verbo | Función principal |
|-------|-------------------|
| **Abrir** | Puertas, cajones, cajas, paquetes |
| **Cerrar** | Recipientes, accesos o elementos abiertos |
| **Dar** | Entrega un objeto del inventario a otro personaje |
| **Coger** | Recoge un objeto del escenario y lo suma al inventario |
| **Mirar** | Examina un objeto o personaje para obtener información |
| **Empujar** | Mueve objetos pesados o acciona mecanismos hacia adelante/abajo |
| **Tirar** | Arrastra objetos hacia uno o acciona palancas |
| **Hablar con** | Inicia conversaciones |
| **Usar** | Interactúa con mecanismos, o **combina** un objeto del inventario con otro del mapa |

Es el set de **Thimbleweed Park** (ver `gdd/referencias/benchmark.md`): un set probado, no un invento.
MI2 y DOTT usaban nueve; MI1 usaba doce.

**Reglas que se derivan:**

1. **Los verbos están siempre en pantalla.** Ningún puzzle puede fallar porque el jugador no sepa que
   un verbo existe: los nueve se leen desde el primer frame. **Esto anula el problema que R13 creía
   estar resolviendo**, y anula el hallazgo H2 del debate de la morgue.
2. **Muere la restricción "un hotspot = una acción"** que imponía R13. Un hotspot acepta los nueve
   verbos con nueve respuestas distintas, y **eso abarata el arte**: la pared de gavetas y las gavetas
   pueden ser un solo hotspot.
3. **Caminar es clic sin verbo** sobre el piso, como en Thimbleweed. No hay verbo `Ir a`. 🟡 *asumido,
   no dicho por el autor.*
4. **`Usar` es el verbo de combinación:** `Usar <item del inventario> con <objeto del mapa>`. Es el
   único de los nueve que toma dos objetos.
5. **Todo verbo necesita respuesta.** Nueve verbos por hotspot es nueve líneas de diálogo posibles;
   los clásicos las escriben. Presupuestar escritura, no solo arte.

#### Los verbos cambian según la circunstancia

🟢 **Decidido por el autor (R16 y R17).** La barra no es fija: hay **nueve verbos base siempre
presentes** y **verbos efímeros** que aparecen solo donde hacen falta.

🟢 **R17 — `Golpear` es efímero y aparece solo en las gavetas de la morgue.** Decisión del autor.
Se descarta `Tocar` como décimo verbo permanente.

**Consecuencia buena que esto trae:** **no hace falta ningún verbo permanente nuevo.** `pz_el_golpe_ritmico`
de la tapera también es golpear, así que `Golpear` tiene dos casas posibles; y el órgano se resuelve con
`Usar` sin quedar ambiguo, porque un órgano **es** un mecanismo y `Usar` es el verbo de mecanismos.
El set base se queda en nueve.

##### Las dos leyes del verbo efímero

Un verbo que aparece solo donde hace falta **es un cartel que dice "acá hay un puzzle"**. Eso no es
malo por sí mismo, pero hay que gastarlo donde no rompa nada. Dos reglas:

1. **Un verbo efímero solo es legal cuando lo que revela NO es la solución.** En las gavetas es legal:
   el puzzle es **cuál** gaveta está vacía, no **si** se puede golpear. El botón regala el "si" y el
   jugador todavía tiene que hacer el "cuál".
   - ⚠️ **Por eso mismo, `Golpear` efímero en la puerta de la tapera sería ilegal:** ahí el puzzle
     *es* darse cuenta de que la cuerda tensada es un timbre para músicos. Un botón que aparezca
     resuelve el puzzle antes de empezar. Si `Golpear` va a servir en los dos lugares, en la tapera
     tiene que estar disponible **desde antes de llegar**.
2. **Un verbo efímero nunca puede ser el único tutorial de una mecánica posterior.** Lo que se aprende
   con un verbo que después no existe, **muere en esa habitación**. Cualquier mecánica que se use más
   adelante tiene que enseñarse con los nueve base.

##### Apagado por estado — el uso gratis

Los nueve base pueden **apagarse en gris, nunca borrarse**: un verbo que desaparece hace dudar al
jugador de si perdió algo.

**Acostado en la camilla y tapado, la barra queda casi vacía.** No se puede Hablar, ni Coger, ni
caminar. **La interfaz dice que sos carga y no persona, sin una línea de diálogo.** Cuando entra el
camillero y el jugador está a ciegas bajo la sábana, lo único encendido es `Mirar`, y no hay nada que
mirar. Cuesta cero assets.

##### La barra se convierte en el instrumento

Al tocar un instrumento, **los verbos se reemplazan por el instrumento**: `Usar` el órgano cambia la
barra por sus teclas; `Golpear` la pared de gavetas la cambia por la interfaz de ritmo.

**Esto es Loom**, el único clásico que es *sobre* música: su interfaz entera es la rueca, sin verbos.
Y es la respuesta al bloqueante técnico del proyecto:

- **La barra ya es donde el jugador mira para saber qué puede hacer.** El instrumento aparece donde los
  ojos ya están: cero UI nueva, cero ventana modal tapando el arte.
- Es construible en Adventure Creator sin inventar un sistema.
- **Y es el tema del juego dicho por la interfaz:** mientras se toca música, los verbos de la vida
  normal no existen.

Hacen falta **dos modos**, no uno:

| Modo | Qué se ingresa | Se abre con | Puzzles |
|------|----------------|-------------|---------|
| **Ritmo** | cuándo golpear | `Golpear` | la gaveta hueca (en debate), `pz_el_golpe_ritmico` |
| **Melodía** | qué nota | `Usar` | `pz_la_tablilla`, `pz_el_portal` |

*(`pz_la_tablatura` no ejecuta nada: es lectura de notación, se resuelve con `Mirar`.)*

🟡 **Lo que falta:** cómo son esas dos interfaces por dentro — cuántos golpes, con qué se golpea, cómo
se muestra el patrón a imitar.

## 11. Glosario y nombres propios
| Término | Significado | Notas de uso |
|---------|-------------|--------------|

## 12. Decisiones
### Cerradas
- 2026-08-27 (R15) — **Barra de verbos con los 9 verbos de Thimbleweed Park**: Abrir, Cerrar, Dar,
  Coger, Mirar, Empujar, Tirar, Hablar con, Usar. Reemplaza el cursor contextual de R13. Ver el Sistema de interacción.
  - **Deroga** la regla "un hotspot = una acción", que era una restricción de R13.
  - **Cierra** el hallazgo H2 del debate de la morgue: con los verbos en pantalla, ningún puzzle puede
    fallar porque el jugador no sepa que un verbo existe.
- 2026-08-27 (R16) — **La barra de verbos no es fija: cambia según la circunstancia.** Habilita el
  **modo instrumento** — la barra se convierte en el órgano o en la interfaz de ritmo —, que es la
  respuesta al bloqueante técnico del demo. Ver el Sistema de interacción.
- 2026-08-27 (R17) — **`Golpear` es un verbo efímero que aparece solo en las gavetas de la morgue.**
  Se descarta `Tocar` como décimo verbo permanente. **El set base se queda en nueve** y no hace falta
  ningún verbo permanente nuevo: la tapera también es golpear, y el órgano se resuelve con `Usar`.
  - **Deroga** la ley propuesta de "los verbos se quitan, nunca se agregan"; la reemplazan las **dos
    leyes del verbo efímero** de el Sistema de interacción.
  - **Consecuencia:** el puzzle de la gaveta hueca **deja de ser tutorial de nada**. Ver sección Abiertas.
- <fecha> —

### Abiertas (pendientes de decidir con el usuario)
- [ ] 🟡 **¿`Golpear` sirve también en la puerta de la tapera?** Si sí, ahí **no puede ser efímero**:
      el puzzle de la tapera *es* darse cuenta de que la cuerda es un timbre para músicos, y un botón
      que aparece lo resuelve antes de empezar. Tendría que estar disponible desde antes de llegar.
      Ver el Sistema de interacción, ley 1.
- [ ] 🟡 **Las dos interfaces de ritmo y melodía**: cuántos golpes, con qué se golpea, cómo se muestra
      el patrón a imitar. R16 decidió *dónde* van (la barra se convierte en el instrumento); falta
      *cómo* son por dentro.
- [ ] 🟡 **¿Sigue el puzzle de la gaveta hueca?** R17 le quitó su justificación: era el tutorial
      obligatorio de una mecánica posterior, y con un verbo efímero lo que enseña muere en esa
      habitación. Ahora se defiende solo como puzzle. **Es el mejor candidato de recorte** si se baja
      de 7 nodos. Ver `gdd/debates/2026-08-27_morgue_puzzles_v2_propuesta.md` H5.
- [ ] 🟡 **¿Caminar es clic sin verbo?** Asumido de Thimbleweed, no decidido.
- [ ]
