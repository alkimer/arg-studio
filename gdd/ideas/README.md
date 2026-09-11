# gdd/ideas/ — Refinado de la idea (Nivel 0)

Espacio de **exploración**, no de canon. Aquí se piensa en voz alta; lo que se aprueba
sube a `gdd/historia_macro.md`.

## Convención

| Fichero | Qué es |
|---------|--------|
| `00_material_base.md` | Extracto en texto de `docs/original/`. Regenerable, no editar a mano. |
| `idea_vNN.md` | Versiones sucesivas de la idea. **La de número más alto es la vigente.** |
| `inbox.md` | Inventario de ideas sueltas sin evaluar. Se llena con `/idea <la idea>`. |

- Las versiones anteriores son **inmutables**: son el historial de por qué el juego es como es.
- Cada versión declara de qué versión deriva y qué cambió respecto a ella.
- Estado por bloque: 🟢 aprobado por el usuario · 🟡 propuesta sin aprobar · 🔴 vacío.
- **La versión vigente sí se puede corregir en el lugar** (no es inmutable hasta que la supere la
  siguiente). Si una sección suya se termina de llenar directo en `historia_macro.md` (como pasó
  con la Guía de arte, resuelta en R22 sin pasar por una `idea_v07.md`), actualizá también su fila
  en "Estado de los bloques" en el mismo commit — si no, la tabla resumen queda contradiciendo su
  propio cuerpo.

## Flujo

```
docs/original/  →  00_material_base.md  →  idea_v01 → v02 → …  →  gdd/historia_macro.md
  (inmutable)        (ingesta)              (rondas de diálogo)        (canon)
```

Se conduce con la skill `/paso0`. Nada de aquí es canon hasta que esté en `historia_macro.md`.
