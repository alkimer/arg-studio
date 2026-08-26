# Cómo ejecutar `agente-referencias` en otra PC con salida a internet

En esta máquina la investigación web está bloqueada por tres capas independientes:

| Capa | Dónde | Estado |
|------|-------|--------|
| `WebSearch` denegado | `~/.claude/settings.json` → `permissions.deny: ["WebSearch"]` | Config de usuario |
| `WebFetch` por dominio | `.claude/settings.json` del proyecto | Ya resuelto, ver abajo |
| Proxy corporativo | `~/.claude/apple/dangerous_allowed_domains.csv` | Solo 3 dominios internos |

**La buena noticia: ninguna de las dos capas que bloquean viaja con el repositorio.**
El `deny` de `WebSearch` está en `~/.claude/settings.json`, que es de esta máquina. Y
`~/.claude/apple/` es la instalación gestionada de acá. En una PC personal, ninguna de las dos
existe: `WebSearch` y `WebFetch` funcionan por defecto.

Lo que **sí** viaja es el agente y los permisos de dominio, porque están dentro del repo.

---

## Paso 1 — subir el repo desde esta máquina

```bash
git add -A
git commit -m "Agente de referencias + benchmark de aventuras gráficas"
git push origin main
```

> ⚠️ **Antes de pushear, verificá si `github.com/alkimer/arg-studio` es público o privado.**
> El repo contiene la biblia completa del juego: la historia, el giro final, los personajes y las
> pistas. Si es público, todo eso queda indexado. Si no estás seguro, revisalo primero.

## Paso 2 — en la otra PC

```bash
git clone https://github.com/alkimer/arg-studio.git
cd arg-studio
claude
```

Claude Code detecta `.claude/agents/` automáticamente: el agente ya está disponible, sin instalar
nada más.

**Verificá la red antes de arrancar**, para no descubrir a mitad del análisis que no sale:

```bash
curl -s -o /dev/null -w "%{http_code}\n" https://en.wikipedia.org
```

Tiene que devolver `200`. Si devuelve `000`, esa PC también está detrás de un proxy.

## Paso 3 — ejecutarlo

En el prompt de Claude Code, en lenguaje natural:

```
usá agente-referencias para analizar The Secret of Monkey Island,
en particular la Parte Uno: los tres desafíos
```

O varios de una:

```
usá agente-referencias para analizar los primeros cuatro juegos
de la cola sugerida, uno por ficha
```

**Qué esperar:** una ficha por juego en `gdd/referencias/<juego_id>.md` con el esquema fijo, y la
fila correspondiente actualizada en `gdd/referencias/benchmark.md`.

**Si querés menos interrupciones de permisos**, arrancá con:

```bash
claude --permission-mode acceptEdits
```

Los dominios de investigación ya están pre-aprobados en `.claude/settings.json` del proyecto, así
que no debería pedirte permiso por cada fetch.

## Paso 4 — traer los resultados de vuelta

Desde la otra PC:

```bash
git add gdd/referencias/
git commit -m "Fichas de referencia: <juegos analizados>"
git push origin main
```

Y acá:

```bash
git pull origin main
```

---

## Modo B — sin internet, en esta máquina

El agente también trabaja sin red. Vos descargás el material con el navegador —que **no** está
sandboxeado, el sandbox limita a Claude Code, no a Safari— y lo guardás en:

```
docs/referencias/juegos/<juego_id>/
```

Guías, PDFs, transcripciones, capturas de puzzle dependency charts. Después:

```
usá agente-referencias en modo B para analizar Day of the Tentacle
con el material de docs/referencias/juegos/day_of_the_tentacle/
```

El agente tiene instrucción de **declarar que está en modo B** y de listar qué datos le faltan por
no tener red, en vez de rellenarlos.

## Fuente mejor que las guías: los propios juegos

Si tenés los juegos en GOG o Steam, los archivos SCUMM contienen **los diálogos y los scripts
originales**, con todas las ramas — incluidas las que nunca viste jugando. Se extraen localmente
con las herramientas de ScummVM (`descumm`, `scummvm --dump-scripts`). No es el resumen de un fan:
es el árbol de diálogo real. Cero red y datos exactos.

Si vas por ese camino, dejá los volcados en `docs/referencias/juegos/<juego_id>/scripts/` y decíselo
al agente.

## La regla que hace útil a este agente

**No inventa cifras.** Cada número lleva marca de confianza:

🟢 dato con fuente · 🟡 recuento propio sobre una guía · 🟠 estimado · 🔴 sin dato

**"Sin dato" es una respuesta correcta.** Una estimación disfrazada de dato no lo es, porque un
número inventado se ve igual que uno real y después se usa para decidir producción.
