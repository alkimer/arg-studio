# Opinión externa · Google Gemini

> 🟡 **Opinión de una IA externa. No es canon.** No se incorpora a
> `gdd/` sin que el autor la apruebe explícitamente.

| | |
|---|---|
| **IA** | Google Gemini |
| **Modelo** | `gemini-4-argon` (modo profundo) |
| **Biblia** | sí (`.claude/gemini_biblia.md`) |
| **Fecha** | 2026-11-27 |
| **Contexto enviado** | scripts/dialogos.py gdd/saberes.json gdd/DIALOGOS.md gdd/walkthroughs/felipe_sola_gasoil_paso_a_paso.md |

## Pregunta

## ALCANCE DE ESTE ENCARGO
- **En alcance:** la herramienta de control de diálogos (scripts/dialogos.py, gdd/saberes.json, gdd/DIALOGOS.md generado) y los diálogos ya implementados en Unity del tramo Felipe Solá → gasoil: esc_felipe_sola_estacion_servicio, esc_casa_padres_cristian (frente e interior), lo de Jim (exterior, interior, teléfono público), y la morgue solo como datos ya cargados. NPCs: papá, Wipi, Jim y Frames, el chofer.
- **Fuera de alcance:** todo lo demás del juego; no rediseñes puzzles ni reescribas diálogos.
- **Ya descartado, NO lo propongas:** item_llaves_camioncito (el papá dice que tiene la llave puesta; el permiso es la variable PapaPrestoCamioncito); item_mp4 (es el mismo aparato que item_mp3); pz_el_muerto_que_habla (se eligió la llamada falsa); esc_lopez_lecube como parada de la ambulancia (ahora es destino del viaje en la camioneta); escribir scripts C# de juego (regla: todo con Adventure Creator / ActionLists; la herramienta es Python de análisis, fuera del juego); un registro central de diálogos como fuente de verdad que se vuelca a Unity (pospuesto: costo de sincronizar dos fuentes).
- **Constitución que siempre aplica:** la Guía de arte y el Sistema de interacción de historia_macro.md, y las leyes de diseño — cero cronómetro, cero muertes, cero dead ends.

## Contexto
Bug real que motivó esto: Cristian podía preguntarle al papá "¿Te acordás de un tango de un caballo?" antes de que Wipi le contara del tango. Construimos:
- dialogos.py lee las escenas de Unity (YAML) y, por análisis de caminos sobre las ActionLists de Adventure Creator (Variable: Check, Inventory: Check, Dialogue: Toggle option, Start conversation, encadenado de conversaciones), calcula cuándo aparece cada opción y qué activa.
- saberes.json: cada "saber" = variable global + expresiones regulares que lo delatan + variables que lo implican (tambien_vale) + listas exentas con motivo. Si una opción o una línea de Cristian menciona el saber por un camino donde la variable no está garantizada, avisa.
- Hoy: 0 avisos.

## Preguntas (respondé cada una por separado, concreto, citando nombres de conversación/lista/variable de DIALOGOS.md)
1. ¿Qué clases de inconsistencia de diálogo NO detecta este enfoque? Pensá en: hotspots que se prenden/apagan (el validador asume que toda interacción de hotspot es siempre alcanzable), condiciones heredadas entre escenas, saberes que se pierden u opciones que deberían APAGARSE después de usarse (preguntar dos veces algo ya respondido), NPCs que dicen cosas que ellos no deberían saber, y falsos negativos de las regex. Ordená por riesgo real para este juego.
2. Mirando DIALOGOS.md y el paso a paso del walkthrough: ¿qué saberes concretos FALTAN registrar en saberes.json (variable existente o nueva Sabe<Algo>, y palabras regex)? ¿Alguna de las regex actuales es demasiado ancha o demasiado angosta?
3. ¿Ves en DIALOGOS.md alguna inconsistencia de orden ya presente que el validador no marcó? (Ej.: una opción visible siempre que menciona algo que se descubre después.)
4. Si tuvieras que agregar UNA sola validación más al script, ¿cuál darías más valor por costo? Describí la regla con precisión implementable.

## Respuesta

Acá tenés el diagnóstico sobre la herramienta y los datos actuales de `DIALOGOS.md` y `saberes.json`.

### 1. Clases de inconsistencia que NO detecta este enfoque (ordenadas por riesgo real)

1. **Opciones que se prenden/apagan por estado y quedan "pegadas" (Riesgo Crítico - Ya pasa en el juego):**
   El script analiza qué lista *prende* una opción (`ActionDialogOption`), pero AC guarda el booleano `isOn` de forma persistente en la partida. Si la lista `Jim y Frames: Hablar` prende la opción 3 cuando `SabeDelCombustibleAmbulancia` es verdadero, esa opción queda prendida para siempre a menos que alguien la apague explícitamente al cambiar el estado (por ejemplo, al conseguir la bomba con `BombaDeJimCambiada`). Además, `condiciones_de_opcion()` asume que si `o.is_on` es `True` en el editor, la condición de visibilidad es `[()]` (siempre), **ignorando por completo `o.apagada_por`**. Por eso el validador cree que `…YPF.` en `Llamada: quién` está siempre disponible, cuando en realidad `Telefono publico: Usar` la apaga si no leíste el remito.
2. **Opciones agotadas que no se apagan o estados que se pisan al re-preguntar (Riesgo Alto):**
   El script no distingue preguntas de "una sola vez" de preguntas repetibles. En `Wipi: charla`, la opción 1 («¿Dónde dijiste que consigo instrumentos?») está `siempre` activa; el jugador puede pedirle que le explique toda la historia de la tapera diez veces seguidas. Peor aún: en `CasaPadresCristianInterior / Papá: charla`, una vez que `PapaPrestoCamioncito = sí`, la opción 2 («Pa, ¿me prestás la camioneta?») sigue visible porque `NecesitaTransporte` sigue siendo verdadero.
3. **Líneas de NPCs que asumen conocimientos o presencia de otros personajes (Riesgo Medio-Alto):**
   `validar_saberes` filtra explícitamente con `if a["_clase"] != "ActionSpeech" or not a.get("isPlayer"): continue`. Si el Papá, Jim o el globo de humo de Wipi (`WipiHUD_Hablar`) meten un bocadillo mencionando la tapera, el remito o el tango en una rama donde Cristian todavía no desbloqueó ese saber, el script lo ignora porque no habla `isPlayer`.
4. **Hotspots apagados / Condiciones heredadas por escena (Riesgo Medio - Falso Positivo):**
   El script asume que toda `Lista` de tipo `Interaction` tiene base de entrada `[()]`. No sabe que el hotspot `Remito` o `Chofer` en `EstacionFelipeSola` recién se prenden en el `Cutscene: OnStart` cuando `PapaPrestoCamioncito` es verdadero (Seteo 2), ni sabe que a `CasaJimInterior` solo se puede entrar si `LoDeJimEnMapa` es verdadero. Hoy lo estás atajando a mano con el bloque `exentas` en `saberes.json` (como `Billetera calza: Mirar`). No rompe el juego, pero te obliga a mantener exenciones manuales.
5. **Falsos negativos de Regex por elisión o pronombres (Riesgo Bajo-Medio):**
   Las regex cazan sustantivos duros, pero no referencias contextuales. En `EstacionFelipeSola / Chofer: charla`, la opción 2 dice «¿No me vendés un poco del de la ambulancia?». No menciona la palabra "gasoil" ni "dos mil litros", así que ninguna regex la agarra, pero semánticamente presupone saber qué combustible usa la ambulancia y que tiene el tanque lleno.

---

### 2. Saberes que FALTAN en `saberes.json` y ajuste de Regex

**Saberes que faltan registrar:**

* **Falta de gasoil en la camioneta (El disparador del Seteo 2):**
  * **Variable:** `PapaPrestoCamioncito` (o una nueva `SabeFaltaGasoil`).
  * **Palabras (regex):** `\bgasoil\b`
  * **Por qué:** Cristian no tiene por qué pedir ni buscar gasoil (ni en la estación ni en el bidón) hasta que el papá le presta la camioneta y le aclara que anda a gasoil y está seca. (Dejar exenta la lista donde el papá se lo dice: `Opción: camioneta`).
* **El pendrive de tangos en el cajón:**
  * **Variable:** Nueva variable `SabeDelPendrive` (activada en `Opción: tango del caballo` cuando Wipi tira el dato de que el papá guardaba un pendrive en el cajón) o condicionar el hotspot del cajón.
  * **Palabras (regex):** `\bpendrive\b`
  * **Por qué:** En `DIALOGOS.md` se ve que `PendriveAgarrado` solo se lee y escribe en `Cajón: Usar`. Nada garantiza en los datos que Cristian no vaya directo al cajón a sacar el pendrive apenas entra al living, antes de hablar con Wipi y con el papá.
* **La distribuidora YPF (del remito):**
  * **Variable:** `LeyoRemito` (ya existe, agregar al saber de `NumeroEstacion` o unificarlos).
  * **Palabras (regex):** `\bypf\b`, `\bdespacho\b`
  * **Por qué:** `NumeroEstacion` hoy solo busca `3421` y `492012`. En la llamada (`Llamada: quién` y `Llamada: final`), Cristian dice «…YPF.» y «Le paso con Despacho.», que son datos exclusivos del remito/charla del reclamo.

**Regex actuales demasiado anchas o angostas:**

* **Demasiado angosta:** En `SabeDelCombustibleAmbulancia`, tenés `"dos mil litros"` y `"2000 litros"`. Si en algún texto de Unity quedó escrito con punto de mil (`2.000 litros`, como está escrito en el mismo walkthrough), la regex no lo matchea. Cambiala a `"(dos mil|2\\.?000) litros"`.
* **Demasiado ancha:** En `WipiContoTapera`, la regex `"\\borgano"` (sin `\b` al final) matchea "órgano", "órganos", "organizar", "organización". Cerrala en `"\\borganos?\\b"`.

---

### 3. Inconsistencias de orden YA presentes en `DIALOGOS.md`

Sí, hay dos muy claras en la tabla generada:

1. **En `EstacionFelipeSola` → `Chofer: charla`:**
   * **Opción 1:** «Necesito gasoil.» → Aparece: `siempre` | Al elegirla: `SabeDelCombustibleAmbulancia = sí`.
   * **Opción 2:** «¿No me vendés un poco del de la ambulancia?» → Aparece: `siempre`.
   * **El fallo:** La opción 2 está visible `siempre` desde el primer momento en que hablás con el chofer, **antes** de elegir la opción 1 (donde el chofer te explica que no hay gasoil en los surtidores porque lo último se lo cargó a la ambulancia) o de mirar el tanque. La opción 2 debería arrancar apagada y prenderse solo cuando `SabeDelCombustibleAmbulancia` es verdadero.
2. **En `CasaJimInterior` → `Jim y Frames: charla`:**
   * **Opción 2:** «¿Eso de abajo de la pata es una bomba?» → Aparece: `de arranque; se apaga en Jim y Frames: Hablar`.
   * **Opción 3:** «Jim, necesito esa bomba.» → Aparece: `NO BombaDeJimCambiada y SabeDelCombustibleAmbulancia (lo prende Jim y Frames: Hablar); se apaga en Jim y Frames: Hablar`.
   * **El fallo:** Si el jugador va a la estación primero, activa `SabeDelCombustibleAmbulancia` y después entra por primera vez a lo de Jim, `Jim y Frames: Hablar` le prende la opción 3 («Jim, necesito esa bomba») al mismo tiempo que está visible la opción 2 («¿Eso de abajo de la pata es una bomba?»). Cristian le pide "esa bomba" mientras en el mismo menú pregunta si lo que está abajo de la pata es una bomba. Además, cuando el jugador elige la opción 3 y luego cambia la billetera por la bomba (`BombaDeJimCambiada = sí` en `Calza: cambiar por la billetera`), **esa lista de la calza no apaga la opción 3**. Si el jugador no vuelve a disparar la rama de `Jim y Frames: Hablar` que la apaga, o si esa rama está mal cerrada, la opción queda colgada.

---

### 4. UNA sola validación nueva de máximo valor por costo

**Regla: Detección de "Opciones zombies y huérfanas de apagado" (Corregir el cálculo de `apagada_por` y auditar ciclos de vida de opciones).**

Hoy el mayor hueco de `dialogos.py` es que ignora `o.apagada_por` en la lógica booleana (`condiciones_de_opcion`). Con menos de 25 líneas de código en `dialogos.py` resolvés tres problemas de un tiro:

**Especificación implementable:**
1. **Corregir `condiciones_de_opcion(o: Opcion)`:**
   Si `o.is_on` es `True`, pero `o.apagada_por` no está vacío, las condiciones de visibilidad **no son `[()]`**. Son la negación de las condiciones bajo las cuales la misma lista de arranque de la conversación (ej. `Telefono publico: Usar` o `Jim y Frames: Hablar`) ejecuta el `ActionDialogOption ( Off )`. Es decir: si la lista que hace `ActionConversation` hacia `C` apaga la opción `o` bajo la condición `X`, entonces `o` solo es visible bajo `¬X`. (Con esto, el validador de saberes pasa a chequear automáticamente `Llamada: quién` → `…YPF.`).
2. **Aviso de "Opción de estado que nunca se apaga":**
   Para toda opción `o` cuyo texto o cuyos efectos dependan de que una variable de objetivo `V` aún no esté cumplida (detectable automáticamente: la lista `o.lista` setea `V = sí`, o `o.prendida_por` tiene la condición `NO V`), emitir un `⚠️ Aviso` en `validar(P)` si:
   * `o` **no se apaga a sí misma** dentro de `o.lista` (`ActionDialogOption: Off`), **Y**
   * ninguna de las listas que escriben `V = sí` (en `escriben[V]`) ni la lista que inicia la conversación tienen un `ActionDialogOption: Off` hacia `o` cuando `V` es verdadero.

**Qué te caza esto gratis hoy mismo en tu proyecto:**
* Te avisa que en `Papá: charla`, la opción 2 («Pa, ¿me prestás la camioneta?») setea `PapaPrestoCamioncito = sí` (bajo `NO PapaPrestoCamioncito`), pero ni la opción ni `Papá: Hablar` la apagan jamás cuando `PapaPrestoCamioncito` pasa a ser `sí`.
* Te avisa que en `Wipi: charla`, la opción 1 («¿Dónde dijiste que consigo instrumentos?») setea `WipiContoTapera = sí`, pero nunca se apaga ni cambia.
* Te avisa en `Chofer: charla` que «Necesito gasoil» setea `SabeDelCombustibleAmbulancia = sí` y tampoco se apaga ni muta.
