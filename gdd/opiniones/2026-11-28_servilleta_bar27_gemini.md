# Opinión externa · Google Gemini

> 🟡 **Opinión de una IA externa. No es canon.** No se incorpora a
> `gdd/` sin que el autor la apruebe explícitamente.

| | |
|---|---|
| **IA** | Google Gemini |
| **Modelo** | `gemini-4-argon` (modo profundo) |
| **Biblia** | sí (`.claude/gemini_biblia.md`) |
| **Fecha** | 2026-11-28 |
| **Contexto enviado** | /private/tmp/claude-501/-Users-marcoustarroz-PycharmProjects-arg-studio/33941187-fef6-49b3-b989-1459127aa992/scratchpad/servilleta_contexto.md gdd/walkthroughs/morgue_v4.md gdd/walkthroughs/felipe_sola_gasoil_paso_a_paso.md gdd/personajes/npc_wip.md |

## Pregunta

## ALCANCE DE ESTE ENCARGO
- **En alcance:** item_servilleta (alias item_servilleta_contrato), esc_morgue_penna (el despertar), esc_bar_27 (lo que se le promete a Cristian en la intro), y cómo la servilleta convive con npc_wip como sistema de pistas.
- **Fuera de alcance:** todo lo demás del juego; no rediseñes puzzles de la morgue ni de Felipe Solá.
- **Ya descartado, NO lo propongas:** npc_maira (el autor la sacó: la batería pasa a Jim); npc_albacea (rama vieja, incompatible); pz_cambio_de_etiqueta, pz_el_silencio, pz_los_zapatos, pz_ponerse_frio (puzzles de morgue rechazados en R14/R18); que la servilleta nombre a Palito o a López Lecube (el autor decidió el 2026-11-14 que nombre SOLO a Wipi: López Lecube lo revela Wipi en el juego).
- **Constitución que siempre aplica:** la Guía de arte y el Sistema de interacción de historia_macro.md, y las leyes de diseño — cero cronómetro, cero muertes, cero dead ends.

## La pregunta
El autor plantea: al despertar en la morgue, ¿cómo sabe Cristian qué tiene que hacer y adónde ir? Propone que los roqueros del BAR 27 le den una servilleta con los objetivos escritos, para ordenar los pasos del juego. El video de la intro ya promete «Mapa, MP3 e instrucciones incluidos», y el canon ya tiene item_servilleta, pero en Unity no existe.

Respondé concreto, en español rioplatense neutro (voseo sí, argentinismos no):
1. ¿Hace falta? ¿Qué agujero concreto deja hoy su ausencia (motivo del viaje a Felipe Solá, la casa de los padres, Wipi)?
2. ¿Qué tiene que decir? Tensión central: una lista de pasos completa (banda, canción, antena) le spoilea y le quita descubrimiento al jugador; una que solo nombra a Wipi puede quedar corta frente a «instrucciones incluidas». Proponé el TEXTO EXACTO de la servilleta (corto, con letra de roqueros borrachos, con humor ácido), en 2 versiones: (A) mínima fiel al canon (solo Wipi + la misión general); (B) lista numerada de 4-6 pasos donde los posteriores estén tachados, manchados o crípticos para no spoilear.
3. ¿Debe ser un "diario de misión" vivo (se actualiza o se tachan pasos a medida que se cumplen) o un papel fijo? ¿Cómo convive con las pistas contextuales de Wipi sin duplicarlas?
4. ¿Dónde aparece y qué dice Cristian al encontrarla (la línea pendiente)? Tené en cuenta que en Unity recupera sus cosas de un cajón de pertenencias, no se viste.
5. Riesgos: moon logic, contradicciones con el video, redundancia.

## Respuesta

Acá tenés mi diagnóstico y las propuestas concretas para implementar `item_servilleta` sin romper lo que ya está andando en Unity.

### 1. ¿Hace falta? El agujero actual
**Sí, es indispensable.** Hoy en Unity tenés un vacío de diseño grave en el primer acto:
* **En la morgue:** el jugador lee la planilla (*"Pérez, Juan — destino Darregueira"*) y deduce que tiene que colarse en esa ambulancia solo porque sabe por metajuego que su personaje es de Felipe Solá, pero **no tiene ningún objetivo de misión que lo mande ahí**. En la intro, Hendrix le dice que reúna a la banda y vaya a la radio de Kelin Duma, pero no le dice por dónde empezar.
* **Al llegar a Felipe Solá:** Cristian va a la casa de sus padres y le dice a Wipi: *"Tengo que recuperar a mi vieja banda. Y para eso necesito instrumentos"*. Sin la servilleta, Cristian no tiene forma de saber que su planta sobrevivió al Evento, que habla, ni que tiene la clave para encontrar los instrumentos en La Tapera.
* **La promesa rota:** el video de la intro ya renderizado promete *"Mapa, MP3 e instrucciones incluidos"*. Si el jugador abre el cajón y no hay instrucciones, parece un bug o un ítem olvidado.

---

### 2. ¿Qué tiene que decir? (Textos exactos)

La tensión entre spoiler y guía se resuelve recordando que **el video de la intro ya "spoileó" los grandes pasos** (Hendrix ya dijo: reunir banda, grabar canción, romper antena y pasar el tema). Lo que la intro *no* dijo es el paso 1: ir a Felipe Solá a buscar a Wipi.

Para que funcione en el menú `ItemGrande` (clic derecho en el inventario), el texto tiene que ser corto, visual y leerse de un vistazo.

#### Versión A: Mínima fiel al canon (Recomendada si queda como papel fijo)
> **BAR 27 — INSTRUCCIONES PARA NO VOLVER**
> 
> 1. Andá a lo de tus viejos en **Felipe Solá**.
> 2. Buscá a **Wipi** (sí, la planta). El Evento no le quemó la cabeza y sabe dónde quedaron los instrumentos.
> 3. Hacete caso a la planta, juntá a la banda y grabá LA CANCIÓN.
> 4. Rompé la antena de Kelin Duma.
> 
> *PD: Si fallás, te esperamos con un cubículo en el cielo de los oficinistas. — J, J & J*

#### Versión B: Lista con pasos manchados/crípticos (Recomendada si querés dar sensación de hoja de ruta sin detallar)
> **EL PLAN (NO PERDER)**
> 
> **1.** Ir a **Felipe Solá** (casa de tus papás).
> **2.** Hablar con **Wipi**. Es el único que se acuerda dónde está la tapera con los equipos.
> **3.** Juntar a La Babosa: ~~recuperar los inst~~ *(mancha de whisky)* ...despertar a los muertos vivos.
> **4.** Grabar algo que no dé vergüenza.
> **5.** Ir a IMPACTO FM y *[ilegible, quemado con un cigarrillo]* la antena de Kelin.
> 
> *Firmado: La Gerencia (BAR 27)*

---

### 3. ¿Diario vivo o papel fijo? Convivencia con Wipi

**Tiene que ser un papel fijo.** No hagas que se actualice ni se tache sola.
* **Por qué falla como diario vivo:** en el momento en que Cristian levanta a Wipi en el living (a los 10 minutos de juego), Wipi queda fijo abajo a la derecha en el HUD con la opción *"¿Qué hago ahora?"*. Si la servilleta también se actualiza con los objetivos del momento, tenés **dos sistemas de pistas compitiendo por lo mismo**. Además, que una servilleta de papel escrita por tres muertos se tache sola en el bolsillo mete una magia innecesaria y te obliga a programar estados gráficos distintos para el menú `ItemGrande`.
* **Cómo se reparten el trabajo:**
  * **La servilleta es el MACRO (el qué y el porqué):** es el puente entre el BAR 27 y el living de los padres. Guía al jugador durante toda la morgue (donde Wipi todavía no está) y, durante el resto del juego, sirve como recordatorio de los grandes hitos de la trama.
  * **Wipi es el MICRO (el cómo):** da la pista contextual del puzzle activo (*"Andá a ver a Jim por la bomba"*, *"Alguien tiene que seguir hablando con ese hombre al teléfono"*).

---

### 4. ¿Dónde aparece y qué dice Cristian?

Tenés una discrepancia entre `morgue_v4.md` (donde Cristian está desnudo, abre el cajón 14 y se viste) y lo que tenés **hoy en Unity** (cajonera de 50 cajones de donde recupera celular, billetera, llaves, porro, encendedor y Mapa, sin vestirse).

* **Dónde aparece en Unity:** metela directo en el mismo cajón de pertenencias junto con el Mapa y el MP3 (así cumplís literalmente la línea de Janis: *"Mapa, MP3 e instrucciones incluidos"*). Al abrir el cajón, entra al inventario titilando igual que el resto de los ítems.
* **Qué dice Cristian (la línea pendiente):** como en Unity no se viste, el misterio no es *"estaba en mi pantalón"*, sino *"¿cómo llegó una servilleta del más allá a un cajón precintado del hospital Penna?"*.
  * **Al recogerla del cajón (o primera vez que la examina):**
    > *«¿Una servilleta del BAR 27 adentro del cajón del hospital? O el camillero toma en los mismos bares que Hendrix… o no fue un sueño.»*
  * **Al hacer clic derecho (`Examinar` en el inventario, con `ItemGrande` abierto):**
    > *«Letra de médico borracho y olor a whisky barato. Dice que vaya a lo de mis papás en Felipe Solá y busque a Wipi… ¿A mi planta?»*
  * **Conexión con la planilla de la morgue:** asegurate de cablear la condición que ya tenías pensada en `morgue_v4`: si ya miró la servilleta y mira la planilla de traslados, Cristian ata los cabos en voz alta: *«Tengo que ir a Felipe Solá. Y el único que sale para ese lado es Juan Pérez.»*

---

### 5. Riesgos concretos a cuidar

1. **Contradicción con el video de la intro (Moon Logic de inventario):** Janis dice *"Mapa, MP3 e instrucciones incluidos"*. En tu documento de Felipe Solá dice que Cristian arranca con el MP3 y el Mapa, pero en el punteo de la morgue en Unity el MP3 no figura en el cajón. Asegurate de que **los tres ítems que nombra Janis** salgan de ese cajón en la morgue.
2. **El spoiler de "La Tapera":** el canon del 2026-11-14 dice que la servilleta menciona que Wipi es el único que puede ayudarlo a encontrar la tapera. Cuidado en Unity: en el living (`felipe_sola_gasoil_paso_a_paso.md`, paso 10 y correcciones del 27/11), la pregunta a Papá sobre el tango del caballo recién se habilita con la variable `WipiContoTapera`. Si la servilleta nombra "la tapera", que la nombre en minúscula y de pasada (*"dónde quedaron los instrumentos / la tapera"*), para que Cristian siga necesitando que Wipi le explique qué es y dónde queda (López Lecube).
3. **Saturación del inventario:** si el techo sigue siendo de 10 ítems y la servilleta queda fija todo el juego, te ocupa un slot permanente. Si en algún tramo de Felipe Solá o López Lecube el jugador junta más de 10 cosas, tenelo en cuenta (hoy en Felipe Solá llega a tener: llaves, MP3, mapa, celular, billetera/bomba, servilleta, bidón, pendrive, control/pilas = 9 ítems simultáneos; estás justo en el límite).
