# Debate · escena morgue

| | |
|---|---|
| **Fecha** | 2026-08-27 |
| **Autor** | `agente-puzzles` |
| **Crítico** | Gemini `gemini-3.6-flash` con el rol `critico-puzzles` |
| **Contexto** | `gdd/demo_puzzles.md` · `output/escenarios/esc_morgue_penna.md` · `gdd/referencias/benchmark.md` |

> 🟡 Registro de debate. **Nada de esto está aplicado.** Los ✅ son propuestas que esperan la
> aprobación del autor humano.

## Lo que las dos partes defienden

Material blindado: el crítico lo puso en su lista de defensa y el autor no lo discutió.

- **`pz_cambio_de_etiqueta`.** Una sola acción mecánica que resuelve identidad, motivación, humor
  negro y el espejo con la tumba falsa de Axel. Si se toca, se cae la coartada de Cristian para
  todo el demo.
- **El reloj sin timer real.** 8:00 fijas y salida 8:10 sin cronómetro corriendo. Urgencia sentida
  sin ansiedad en la primera habitación jugable.
- **El descubrimiento opcional de `TOCAR` sobre las gavetas.** Revelación orgánica del quinto verbo,
  no bloquea a quien no la encuentra, prepara los puzzles rítmicos posteriores.
- **`pz_ponerse_frio` vive en la morgue, no en la ambulancia.** El crítico quería mudarlo; el autor
  lo rechazó y el argumento no tuvo respuesta: en la ambulancia el problema llega tarde y el beat
  pierde el suspenso. El defecto del puzzle era la falta de pista (H2), no su ubicación.

## Resoluciones

| # | Hallazgo | Postura del crítico | Postura del autor | Resolución |
|---|----------|--------------------|-------------------|------------|
| H1 | Paradoja física: cortar el térmico apaga la gaveta donde hay que enfriarse 🔴 | Circuito independiente para las gavetas, o eliminar el enfriarse | **Contrapropone:** dos llaves rotuladas en la caja. `SALA FRÍA` precintada con faja de mantenimiento (el precinto *es* la pista de que las gavetas siguen frías); `OFICINA` alimenta radio, tele y luz. No rearma desde la morgue: hay que ir al tablero general dos pisos arriba, y por eso el camillero se va del edificio | ✅ aplicar la contrapropuesta — resuelve la paradoja sin perder el motivo de salida. **Arrastra H4:** se cae "los cuerpos se descongelan" como motivo |
| H2 | `pz_ponerse_frio` no tiene motivación previa; se resuelve por prueba y error 🔴 | Pista en la planilla o en diálogo del camillero | **Acepta.** Dos vías redundantes: MIRAR el cuerpo de Juan Pérez → *"Está helado. Yo no."*; y un renglón de protocolo en la planilla: *"Verificación táctil de temperatura previo al embarque."* Rechaza la vía del camillero: monologar reglas es la exposición que el documento presume no tener. Suma intento fallido no bloqueante: acostarse tibio devuelve *"Tibio. Un muerto tibio es un problema de otro, pero el otro soy yo."* | ✅ aplicar |
| H3 | Densidad: 5 puzzles en la primera habitación; el demo escala a 20 contra los 12 del benchmark 🟠 | Bajar a 3: zapatos como pick-up y `ponerse_frio` a la ambulancia | **Contrapropone la mitad.** El +67% ya está marcado con ⚠️ en el propio documento y es decisión de presupuesto, no de esta escena; la morgue es el escenario **más barato** del demo (un fondo, dos variantes de luz, ningún NPC en cuadro) y recortarla no ahorra días de arte. Pero acepta que **`pz_los_zapatos` no es un puzzle, es inflación de recuento**: lo absorbe en `pz_cambio_de_etiqueta`. Morgue → 4 puzzles, demo → 19 | ✅ aplicar la absorción de los zapatos · ⚖️ **el tamaño del demo (19 vs 12) lo decide el autor humano** |
| H4 | `pz_el_silencio` depende de un dato del mundo que se explica recién en la ambulancia 🟠 | *Moon logic*; plantar el dato con una línea de Tocho | **Rechaza la etiqueta, acepta el arreglo.** No es moon logic: el jugador baja la palanca por el motivo obvio y correcto. Lo arbitrario es la *intensidad* de la reacción, no la causa: es un problema de lectura, no de fair play. Y **la línea propuesta no la puede decir Tocho**, que no sabe nada de estos diez años: lo volvería narrador omnisciente. Versión observacional: MIRAR la ventana → *"Radio, tele y el tipo tarareando. Los tres a la vez. A las ocho de la mañana. En una morgue."* Más medio segundo de silencio antes de que el tipo salga corriendo | ✅ aplicar el arreglo del autor · la etiqueta "moon logic" queda ❌ rechazada |
| H5 | Sobrecarga de hotspots y riesgo de pixel hunting 🟡 | Sacar el estante de efectos personales; sub-zoom obligatorio al escritorio | **Acepta con recorte.** Estante fuera de la tabla: los zapatos van en los pies de Juan Pérez, hotspot que el jugador ya usa. El cuadro baja de 10 elementos a 8, de los cuales solo **6 son hotspots clickeables**. Rechaza el sub-zoom obligatorio: reloj y planilla van a pase de pintura legible en el plano general, y la variante de detalle 4:3 —ya escrita— se promueve a default **solo si** el primer lote no se lee | ✅ aplicar · sub-zoom obligatorio ❌ rechazado (gasto adelantado) |
| H6 | **La escena no tiene salida diseñada** 🔴 *(hallazgo del autor; el crítico no lo vio)* | — | `esc_morgue_penna` atribuye el portón a **`pz_el_traslado`, un puzzle que no existe** en `demo_puzzles.md`. Ninguno de los 5 puzzles es "irse". Peor: la escena necesita que alguien cargue el cuerpo, y el puzzle estrella consiste en vaciar el edificio de la única persona que iba a hacerlo. **Caso de fallo:** el jugador cambió la etiqueta, se calzó, se enfrió, está quieto en la camilla, el camillero está dos pisos arriba, y no pasa nada. Se congela literal y figuradamente | ⚖️ **decide el autor humano.** Tres salidas posibles: (a) el camillero vuelve y la ventana de acción es el rato que está afuera; (b) el traslado lo hace un segundo camillero que entra de la cochería por el portón; (c) existe un `pz_el_traslado` real. Es una decisión de diseño, no una corrección |
| H7 | **No hay orden forzado y la amenaza blanda es decorativa** 🟠 *(hallazgo del autor)* | — | Nada impide cambiar la etiqueta, robarle los zapatos al muerto y meterse en una gaveta **con el camillero mirando por la ventana**. **Caso de fallo:** un jugador resuelve la habitación entera sin tocar la caja de térmicos y la escena que se vende como "escapar sin que te vean" transcurre delante del testigo. Si se gatea en silencio, el jugador no puede leer que el gate existe. Solución: los hotspots de la mitad derecha devuelven rechazo mientras `var_camillero_presente == true` — *"No con ese tipo mirando"* — y la mirada de Tocho va a la ventana | ✅ aplicar — convierte una restricción invisible en la pista que dice qué resolver primero |

## Lo que el crítico no pudo evaluar

1. La interfaz técnica del verbo `TOCAR` sobre las gavetas: no está especificado si abre un panel, suena un audio automático o pide un item.
2. La carga de items inicial de Cristian en la morgue, necesaria para verificar el techo de 10 items del benchmark.

## Aplicado

*(vacío — esperando aprobación del autor humano)*
