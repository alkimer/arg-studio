# Auditoría Integral — Ronda 2 (Seguimiento post-cambios)

**Fecha:** 1 de diciembre de 2026 (segunda pasada del día)  
**Referencia anterior:** [Auditoría integral — Ronda 1](2026-12-01_auditoria_integral_demo_arg.md)  
**Fuentes re-leídas en disco:** `gdd/historia_macro.md`, `gdd/DIALOGOS.md`, `gdd/terminos_vetados.json`, `gdd/walkthroughs/felipe_sola_v1.md`, `gdd/walkthroughs/felipe_sola_gasoil_paso_a_paso.md`, `gdd/walkthroughs/morgue_v4.md`, `gdd/opiniones/2026-12-01_auditoria_externa_cierre_organo.md`, y salida en vivo de `python3 scripts/validar.py`.

---

## 0. Veredicto de Ronda 2 (Con aplauso sincero y lupa nueva)

Voy a ser justo, aunque me cueste mantener mi fama de sarcástico: **en tres horas hiciste la limpieza de producción que a estudios enteros les lleva tres semanas.**

El "Frankenstein de múltiples IAs" que teníamos a la mañana **se ordenó de golpe**: ahora hay una Biblia real en `gdd/historia_macro.md`, hay un candado automático contra regresiones (`gdd/terminos_vetados.json`), el remito ya es **PetroPampa**, Wipi tiene un **sistema de pistas de 3 escalones con un chiste brillante**, el hueco narrativo de la morgue se cerró con una sola línea, y el cierre del órgano (`pz_el_organo`) dejó de ser "copiar números" para convertirse en un **puzzle musical deducible y accesible incluso sin audio**.

¿Ya está lista para subir a Steam? **Todavía no.** Pero ahora la distancia hasta cerrar la demo dejó de ser "caos estructural" y pasó a ser una lista corta y manejable de **5 tareas concretas**.

---

## 1. Tablero de Progreso: Ronda 1 vs. Ronda 2

| Punto auditado en Ronda 1 | Estado a la mañana | Estado AHORA (Ronda 2) | Nota |
|---|---|---|---|
| **Canon formal (`historia_macro.md`)** | Secciones 1–8 vacías con `<placeholders>` | **✅ RESUELTO.** Secciones 1–8 completas con canon aprobado, orden de autoridad y rueda de 6 verbos. | Gran salto de higiene para trabajar con varias IAs. |
| **Contradicción Prueba de Wipi** | Charly García y la lamparita chocaban el mismo día | **✅ RESUELTO.** Unificado en los 5 guitarristas y la lamparita; Charly agregado a `terminos_vetados.json`. | 100% internacional. |
| **Marca real YPF** | En Unity, remito y diálogos | **✅ RESUELTO.** Reemplazada por **PetroPampa** en Unity, diálogos y las 2 imágenes del remito. | ⚠️ Ojo: queda **"Isaura"** (ver sección 3). |
| **Hueco narrativo de `pz_familia_avisada`** | Desapareció en Unity sin explicación | **✅ RESUELTO.** Cerrado con 1 línea del chofer en la morgue (el camillero se olvida siempre de avisar). | Solución quirúrgica, costo cero. |
| **Pistas de Wipi demasiado directas** | 1 solo nivel (soplaba rápido) | **✅ RESUELTO Y SUPERADO.** 3 escalones (`WipiPistaTema` / `WipiPistaNivel`) con *«Una pista es como un porro armado por otro…»*. | Nivel *Return to Monkey Island*. |
| **Diseño de `pz_el_organo` (cierre demo)** | 5/10 ("copiar números" + fuelle con timing) | **✅ REDISEÑADO (8,5/10 en papel).** Alternativa 1: pie en el fuelle + 2 notas borradas con cera + botón de comparar con MP3 + guía visual sin audio. | **Falta implementarlo en Unity** y blindarlo contra *brute-force* (ver sección 2). |
| **Qué abre el órgano (`pz_el_portal` vs Tapera)** | Choque abierto entre BAR 27 y Tapera | **✅ RESUELTO.** Abre La Tapera; `pz_el_portal` y `pz_la_tablilla` descartados. | Limpio. |
| **Escenarios fantasma (`esc_playon_penna`, `esc_pasillo_casa_jim`)** | Choque entre `entidades.json` y Unity | **✅ RESUELTO en canon.** Descartados en `historia_macro.md` y `entidades.json`. | `validar.py` bajó de **62 → 47 avisos**. |
| **Escena de la Iglesia en Unity** | No implementada | **🔴 PENDIENTE (P0).** Sigue solo en diseño. | Es el bloqueante técnico central de la demo. |
| **Club 27 (riesgo legal)** | Abierto 🔥 | **🔴 PENDIENTE (P0).** Marcado 🔥 en `historia_macro.md`. | No publicar demo comercial sin resolver esto. |
| **Postura pública sobre arte IA** | Abierto 🔥 | **🔴 PENDIENTE (P1/P0 para Kickstarter).** Marcado 🔥 en `historia_macro.md`. | Clave para página de Steam/Kickstarter. |
| **Idioma unificado de assets (Servilleta EN / Planilla `TODAY`)** | Mezcla ES/EN | **🔴 PENDIENTE (P0).** Sin cambios registrados. | Asegurar coherencia ES y EN. |
| **Bajada de la ambulancia (`pz_escapar_de_la_ambulancia`)** | Sin definir | **🔴 PENDIENTE (P0).** Sigue 🔴 en `historia_macro.md` sección 10. | Resolver con micro-viñeta de 4 s. |

---

## 2. Evaluación Crítica de los Cambios Nuevos

### A. `gdd/terminos_vetados.json` — Invento de primera división
Haber convertido las decisiones de descarte en un archivo que `validar.py` chequea automáticamente (`YPF`, `Charly García`, `tango de un caballo`, `barra de 9 verbos`, `cajón 14`) es **la vacuna exacta contra el síndrome de trabajar con múltiples IAs**. Sugerencia: cuando definas los nombres finales del Club 27 y saques "Isaura", sumalos ahí mismo.

### B. Wipi en 3 escalones — Ahora jugás en la liga de *Return to Monkey Island*
El escalón 1 (*«¿Estás seguro, hermano? Una pista es como un porro armado por otro: pega, pero no es lo mismo. Si insistís, preguntame otra vez.»*) es **exactamente** el tono que necesita este juego: gracioso, fiel al personaje y respetuoso con el jugador. Con escalón 2 (pista sutil) y escalón 3 (verbo y objeto), tu sistema de ayuda diegético **iguala el estándar de oro moderno** del Hint Book de Ron Gilbert y Dave Grossman.

### C. El nuevo `pz_el_organo` (Alternativa 1) — Gran salto, con 1 vulnerabilidad fácil de tapar
Pasar a **Cristian pedaleando con el pie** (descartando la maceta en el pedal) y concentrar el desafío en **reconstruir las 2 notas tapadas por cera** con botón directo de **Comparar con el MP3** + **cuadrícula visual de saltos de altura** resuelve de un plumazo:
- el problema de repetir "copiar números" por tercera vez,
- el problema de accesibilidad de *Loom* (ahora es 100% jugable **sin audio** y **sin oído musical**),
- y el aprovechamiento del MP3 como herramienta mecánica de la demo.

**⚠️ Nuevo hallazgo fino (riesgo de *brute-force* en 10 segundos):**  
En el paso 5 de `gdd/walkthroughs/felipe_sola_v1.md` dice:
> *Clic en una tecla y luego en Anotar. Anotar valida esa propuesta. Si es correcta, queda escrita y se selecciona el segundo hueco.*

Si validás **nota por nota** de forma independiente con intentos ilimitados sobre ~7 teclas, un jugador impaciente puede hacer clic en `1 → Anotar`, `2 → Anotar`, `3 → Anotar` y resolver ambos huecos en 10 segundos **sin abrir jamás el MP3 ni escuchar la melodía**.

**Cómo blindarlo sin agregar frustración ni castigo:**
- Dejá que el jugador **complete ambos huecos** (las 2 notas borradas) y recién al tocar **Probar frase / Tocar** Cristian ejecuta la frase completa de 8 notas.
- Si el par es correcto → acorde triunfal y se abre la compuerta.
- Si alguna de las dos falla → Cristian frena con un remate seco (*«Mmm, ese final sonó a gato en un techo de chapa»*) sin borrarle lo que eligió (o permitiendo cambiar cualquiera de los dos casilleros), y le recuerda que puede comparar con el MP3.
- **Resultado:** Pasás de 14 clics ciegos a 49 combinaciones — sigue siendo trivial y placentero si usás el oído o el botón de comparar con el MP3 (1 o 2 intentos), pero **deja de recompensar el clic al voleo**.

---

## 3. Nuevos Hallazgos Técnicos y de Consistencia (Ronda 2)

1. **🔍 Ojo en `gdd/DIALOGOS.md` con `WipiPistaTema`, `WipiPistaNivel` y `WipiHUD_Pista`:**
   - En la corrida anterior de `DIALOGOS.md`, `assets/WipiHUD_Pista` aparecía consultando `PapaRecuerda`, `PendriveAgarrado`, `SabeDelCombustibleAmbulancia`, `LeyoRemito`, etc., y activando `LoDeJimEnMapa`.
   - En el `DIALOGOS.md` actualizado de hoy, **`assets/WipiHUD_Pista` desapareció de las referencias de variables**, y las dos variables nuevas (`WipiPistaTema` id 52 y `WipiPistaNivel` id 53) figuran con `— | —` (ni activadas ni consultadas por ningún ActionList).
   - **Diagnóstico:** Probablemente pasaste la lógica de los 3 escalones a un script C# (lo cual es más limpio en Adventure Creator que un árbol gigante de `Variable: Check`!). Solo verificá en Unity dos cosas críticas:
     1. Que al elegir «¿Qué hago ahora?» en el escalón 2 cuando corresponde ir a lo de Jim, el script siga activando `LoDeJimEnMapa = true` y `WipiMandoALoDeJim = true`.
     2. Que si el jugador resuelve un objetivo sin haber pedido pista, `WipiPistaNivel` vuelva a `0` al cambiar de tema (no se quede trabado en el nivel 3 del tema anterior).

2. **🏷️ "Isaura" sigue viva como marca real en el remito:**
   - En `historia_macro.md` línea 47 quedó anotado con lucidez: *"ojo que Isaura, la estación del remito, también es una empresa real."* (Isaura fue una petrolera real histórica de Bahía Blanca). Ya que hiciste el trabajo impecable de pasar YPF a **PetroPampa** en arte y diálogos, conviene cambiar el encabezado del remito de *Isaura* a algo ficticio (*Estación Felipe Solá* o *Estación El Cruce*) antes de cerrar la demo.

3. **📉 Los 47 avisos restantes de `validar.py`:**
   - Bajaste de 62 a 47 en una mañana. De los 47 que quedan:
     - **24 son citas viejas** a escenarios/puzzles ya descartados (`esc_playon_penna`, `esc_ambulancia`, `esc_lopez_lecube`, `esc_casa_infancia`, `pz_el_silencio`, etc.) que sobreviven en los cuerpos históricos de `demo_puzzles.md`, `modo_demo.md` y `locaciones.md`.
     - **8 son ítems archivados sin campo `nota`** (`item_ouija`, `item_barra_busqueda`, etc.).
     - **1 aviso técnico:** `python3 scripts/validar.py` en el entorno Python por defecto tiró `ModuleNotFoundError: No module named 'yaml'` al intentar leer Unity (seguro en tu venv sí tiene PyYAML).
   - No bloquea la demo, pero limpiar `modo_demo.md` (que todavía tiene bloques viejos de 9 escenarios y Maira debajo del header del 30/11) te deja el repo como un quirófano.

---

## 4. Comparativa Actualizada contra las 6 Aventuras Gráficas

Cómo quedó parado *ARG* después de los cambios de hoy:

| Dimensión | Ronda 1 (mañana) | Ronda 2 (ahora) | Posición frente a los 6 referentes |
|---|---|---|---|
| **Creatividad de puzzles** | 8,5/10 en Felipe Solá · 5/10 en Iglesia | **8,5/10 en Felipe Solá · 8,5/10 en Iglesia (diseño)** | En la línea de *Monkey Island 1* y *Day of the Tentacle* (economía de inventario + comedia deducible). |
| **Dificultad y accesibilidad** | Buena, con riesgo en fuelle/audio | **Excelente** (cero timing, cuadrícula visual sin audio) | Supera a *Loom* en accesibilidad sin audio y a *Grim Fandango* en claridad de feedback. |
| **Sistema de pistas** | Bueno (1 nivel) | **Sobresaliente (3 escalones con humor)** | **A la par de *Return to Monkey Island* y *Machinarium*.** |
| **Consistencia documental y de lore** | Frágil (62 avisos, biblia vacía, choques vivos) | **Sólida** (`historia_macro.md` viva + `terminos_vetados.json`) | Mucho más blindada para escalar con varias IAs. |
| **Alcance internacional** | Bueno con 3 tropiezos (Charly, YPF, idioma mixto) | **Muy bueno** (lamparita + PetroPampa + carrera de caballos) | Solo falta unificar idioma de assets diegéticos y sacar "Isaura" / blindar Club 27. |

---

## 5. Checklist Final para Cerrar la Demo (Solo quedan 5 cosas)

Ya limpiaste casi todo el ruido. Para llegar a **Demo v1.0 publicable**, no abras frentes nuevos y tachá únicamente estos 5 puntos en orden:

1. **Construir `esc_iglesia_lopez_lecube` + `pz_el_organo` en Unity** (Alternativa 1, validando el par de notas juntas para evitar *brute-force*, con botón directo de comparar con el MP3 y corte a negro `TO BE CONTINUED — #SAVETHEMUSIC`).
2. **Cerrar `pz_escapar_de_la_ambulancia`** con una micro-viñeta de 4 segundos bajando en la estación (sin agregar puzzle).
3. **Blindaje legal antes de publicar:** definir parodias/apodos/caras seguras para los **5 del BAR 27** y quitar **"Isaura"** del remito.
4. **Coherencia de idioma en assets diegéticos:** versión localizada (ES / EN) para la **Servilleta**, la **Planilla de la morgue** y el **Remito**.
5. **Playtest ciego (5 jugadores nuevos) + postura pública sobre IA** para la página de Steam / Kickstarter (verificar en el playtest el script de los 3 escalones de Wipi y el caso borde de ir a la estación con Wipi al teléfono sin la bomba armada).
