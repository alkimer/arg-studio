# Plantilla de ficha de personaje

> Copia este fichero como `gdd/personajes/<id>.md`. Formato narrativo del autor + las secciones
> 6–10, añadidas para que sirva también a producción (puzzles, sprites, arte).
>
> **Marca la procedencia de cada dato:** 📗 sale de `docs/original/` o de una decisión ya cerrada ·
> 🟡 propuesta sin aprobar · 🔴 vacío. Nunca dejes un dato sin marca: es la diferencia entre
> canon y ocurrencia.

---

# `<id>` — <Nombre>

| | |
|---|---|
| **id** | `npc_x` — `snake_case`, sin acentos. Es el id que usarán Adventure Creator y los agentes de arte |
| **Estado** | 🟢 activo · 🟡 propuesto · 🔵 banco (creado, sin usar en la historia) · ⚫ descartado |
| **Rol** | Protagonista · deuteragonista · antagonista · soporte · guardián de puzzle |
| **Aparece en** | Locaciones de `gdd/locaciones.md` donde se le encuentra |

## 1. Perfil conceptual

- **Logline:** el concepto en una sola oración.
- **Rol narrativo:**
- **Arquetipo y subversión:** su rol clásico y el giro que lo hace único.

## 2. Psicología y motivación

- **Motivación principal:** qué quiere conseguir.
- **Conflicto interno / defecto:** su falla trágica o cómica.
- **Filosofía / visión del mundo:**
- **Miedos y deseos:** qué evita a toda costa, qué lo mueve a actuar.

## 3. Diseño de voz y diálogo

- **Registro y vocabulario:**
- **Ritmo de habla:**
- **Subtexto y tono:**
- **Actitud hacia el protagonista:** cómo cambia del primer contacto a la confianza.
- ➕ **Tres líneas de muestra:** líneas reales, no descripciones. Es la única forma de comprobar
  que dos personajes no suenan igual.
- ➕ **Qué nunca diría:** el límite que mantiene la voz coherente.
- ➕ **Línea de rechazo:** lo que dice cuando le muestras un item que no le sirve. En un Point &
  Click se oye cien veces: es donde más se nota la personalidad.

## 4. Trasfondo

- **Origen y pasado:**
- **Secretos / información clave:** qué sabe que nadie más sabe, y bajo qué condición lo suelta.
- **Relaciones:** con otros personajes, con nombre y con signo (aliado, deuda, rencor).

## 5. Expresión visual y comportamiento

- **Rasgo físico distintivo:** silueta, objeto característico, vestimenta.
- **Lenguaje corporal y postura:** cómo está en reposo (*idle*).
- **Tics / gestos característicos:**

## ➕ 6. Función en el juego

Sin esto, `agente-puzzles` no puede diseñar nada.

- **Qué bloquea:** el obstáculo que representa para el jugador.
- **Qué entrega:** items, información o acceso, y a cambio de qué.
- **Habilidad que aporta:** si es miembro de La Babosa, la habilidad de su vida actual que se usa
  en el rescate siguiente y en el asalto final.
- **Qué le devuelve la memoria:** el objeto o la canción concreta, y por qué esa y no otra.

## ➕ 7. Estados y assets

Cada estado es un set de sprites y un árbol de diálogo distintos. Aquí se decide el presupuesto.

| Estado | Cuándo | Qué cambia visualmente | Qué cambia en diálogo |
|--------|--------|------------------------|-----------------------|
| | | | |

- **Sprites necesarios:** ¿camina (walk cycle) o es un NPC fijo?
- **Hoja de expresiones:** sí / no, y cuáles.
- **Referencia canónica:** `--cref <URL>` · `--cw <valor>` — el ancla de consistencia entre imágenes.

## ➕ 8. Anti-referencias

Qué **no** es, para que no derive ni al escribirlo ni al dibujarlo.

## ➕ 9. Sensibilidad y humor

Solo si el personaje se apoya en una caricatura. Dónde apunta el chiste, si se ríe **con** o **de**
él, y qué es intocable. Se escribe una vez para no rediscutirlo en cada diálogo.

## ➕ 10. Procedencia y decisiones

- **Del material original:** qué sale de `docs/original/`, citado.
- **Decisiones cerradas:** con la ronda en que se cerraron.
- **Abierto:** lo que falta decidir.
