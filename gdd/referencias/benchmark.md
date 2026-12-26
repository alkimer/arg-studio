# Benchmark de aventuras gráficas

Tabla comparada de juegos de referencia. **Este es el entregable**: sirve para calibrar el alcance
y la dificultad de La Babosa contra clásicos del género.

Fichas completas en esta misma carpeta. Las escribe `agente-referencias`.

**Marcas de confianza:** 🟢 dato con fuente · 🟡 recuento propio sobre una guía · 🟠 estimado ·
🔴 sin dato. **Un número sin marca no se usa para decidir nada.**

## Comparada

| Juego | Año | Escenarios | Puzzles | Puzzles/esc. | Prof. máx. cadena | Items | Verbos | Duración | Dead ends |
|-------|-----|-----------|---------|--------------|-------------------|-------|--------|----------|-----------|
| **Monkey Island 1** — *Part One* | 1990 | ≈20 🟡 | ≈26 🟡 | **1,3** 🟡 | 6, mayoría 2–3 🟡 | ≈20 🟡 | 12→9 🟢 | 1,5–2 h 🟠 | **0** 🟢 |
| **Day of the Tentacle** | 1993 | ≈48 (17 plantas) 🟡 | ≈48 🟡 | **1,0** /pantalla · 2,8 /planta 🟡 | **8–9** 🟡 | ≈60 (3 inventarios) 🟡 | 9 🟢 | 2–3 h con guía · ≈7 h a ciegas 🟢 | **0** 🟢 |
| **Full Throttle** | 1995 | ≈32 🟡 | ≈45 🟡 | **1,4** 🟡 | 7–8 🟡 | **23** 🟢 | **4** 🟢 | 2–4 h 🟠 | 0 🟡 |
| **Thimbleweed Park** | 2017 | 120 rooms 🟢 | ≈45 objetivos 🟡 | 0,4 🟠 | 🔴 (chart publicado borroneado) | 🔴 | 9 🟢 | ≈10 h casual · ≈20 h hard 🟠 | **0** 🟢 |
| **La Babosa — MODO DEMO** *(objetivo)* | 2026 | **6** 🟢 | **12** 🟠 | **2,0** 🟠 | **4** 🟠 | **10** 🟠 | **5** 🟠 | 20–30 min 🟠 | **0** — política |
| **La Babosa — juego completo** | — | 🔴 | 🔴 | 🔴 | 🔴 | 🔴 | 5 🟠 | 🔴 | **0** — política |

## Cómo se calibró el demo

**Densidad: 2,0 puzzles por escenario, el doble que los clásicos.** No es capricho: un demo no
tiene viaje ni exploración de relleno, y **tiene que impresionar en veinte minutos**. La referencia
suelta es 1,0–1,4, pero eso incluye pantallas de tránsito. Sin relleno, la densidad sube.

**12 puzzles.** Dos vías de cálculo que convergen: 6 escenarios × 2,0 = 12; y 20–30 minutos a
≈2 minutos por puzzle = 10–15. Menos de 10 se siente una demo técnica; más de 15 no entra en el
tiempo.

**Profundidad máxima 4, la mayoría 2–3.** Monkey Island llega a 6 y Day of the Tentacle a 8–9, pero
esas cadenas se sostienen porque hay horas de juego alrededor. **En un demo, una cadena de más de 4
pasos sin recompensa intermedia es donde el jugador cierra la ventana.**

**10 items como techo.** Full Throttle usa 23 en un juego entero y Monkey Island ≈20 en toda la
Parte Uno. Para veinte minutos, 10 ya es carga cognitiva alta.

**5 verbos, y esta es la decisión de producción más importante de la tabla.** Full Throttle
funcionó con **4** y es LucasArts. Cada verbo extra multiplica animaciones, respuestas de rechazo y
combinaciones que hay que escribir. Con presupuesto bajo, **9 verbos es un lujo que no se puede
pagar**: cada hotspot necesita respuesta para cada verbo o el juego se siente roto.

**Cero dead ends y cero muertes.** Los cuatro juegos de referencia lo cumplen, y en tres de ellos
es política explícita de estudio. No es una preferencia estética: es lo que separa una aventura
gráfica moderna de una de los 80.

## Datos de producción, para planificar

| Dato | Valor | Fuente |
|------|-------|--------|
| **Tiempo por fondo** | ≈**2 días** del boceto al arte final | Peter Chan en *Day of the Tentacle* 🟢 |
| **Presupuesto DOTT** | ≈US$600.000 (1993) | Wikipedia 🟢 |
| **Kickstarter de Thimbleweed Park** | **US$626.250** de 15.623 backers, meta US$375.000 | Wikipedia 🟢 |
| **Equipo de Thimbleweed Park** | Arranca con **2 personas**; ciclo de ≈2 años | Wikipedia 🟢 |

**La fila que importa para el fundraising:** Gilbert levantó **US$626 mil** empezando con dos
personas. Es el precedente directo de lo que este demo intenta hacer.

**Y la que importa para el calendario:** a 2 días por fondo, los 6 escenarios del demo son ≈12 días
de arte de fondo — antes de personajes, animación y programación.

## Lecturas de diseño acumuladas

- **Un cuarto de Full Throttle no es puzzle, es acción.** Eso explica a la vez su brevedad percibida
  y la crítica de "puzzles demasiado simples": la dificultad se mudó de la cabeza a las manos. Si
  La Babosa mete minijuegos musicales, hay que vigilar esa proporción.
- **Day of the Tentacle tiene 48 escenarios pero solo 17 plantas**, revestidas tres veces. Es el
  precedente exacto del BAR 27 con 4 estados: **un escenario repintado vale como varios**.
- **Monkey Island resuelve la mayoría de sus cadenas en 2–3 pasos** y guarda las largas para el
  final del tramo. La curva no es lineal: es corta-corta-corta-larga.
- **Thimbleweed Park promedia 0,4 puzzles por room** porque muchas rooms son ambiente. Un escenario
  sin puzzle no es un desperdicio: es respiro. Pero en un demo de 20 minutos no hay presupuesto para
  respiro.
