# gdd/referencias/

Análisis de aventuras gráficas clásicas, para calibrar el alcance y la dificultad de ARG.

| Fichero | Qué es |
|---------|--------|
| `benchmark.md` | **La tabla comparada. Es el entregable.** Incluye siempre las filas de La Babosa al final |
| `<juego_id>.md` | Una ficha por juego, con esquema fijo. Las escribe `agente-referencias` |

**Material de partida** (guías, PDFs, transcripciones descargadas a mano) va en
`docs/referencias/juegos/<juego_id>/`. El agente lo usa cuando no hay red.

## Reglas

- **Esquema fijo, sin excepciones.** El valor está en poder comparar un juego con otro; una ficha
  con formato propio no se puede comparar y no sirve.
- **Ningún número sin marca de confianza:** 🟢 con fuente · 🟡 recuento propio · 🟠 estimado ·
  🔴 sin dato. **"Sin dato" es una respuesta válida; una estimación disfrazada de dato, no.**
- **No se guardan guiones completos.** Métricas y tres o cuatro citas cortas. Es más útil para
  diseñar y evita el problema de derechos.
- Cada ficha termina en **"Qué robarle a este juego"**: 3–5 mecanismos concretos y transferibles.
  Es lo único que va a leer el diseñador de puzzles con prisa.

## Cómo se usa

```
usá agente-referencias para analizar Monkey Island 1, la parte de los tres desafíos
```

Requiere salida a internet para el modo A. Ver `gdd/referencias/COMO_EJECUTAR.md`.
