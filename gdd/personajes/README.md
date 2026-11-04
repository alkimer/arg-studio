# Personajes — índice

Una ficha por personaje, formato en `_plantilla.md`. Los `id` son los que usarán Adventure
Creator y los agentes de arte: `snake_case`, sin acentos. **Un id, un asset.**

**Estados:** 🟢 activo (está en la historia) · 🟡 propuesto (sin aprobar) · 🔵 banco (creado pero
sin usar todavía) · ⚫ descartado (se conserva la ficha con el motivo).

## Reparto

| id | Nombre | Rol | Estado | Ficha |
|----|--------|-----|--------|-------|
| `npc_tocho` | Cristian "Tocho" | Protagonista | 🟢 | [ficha](npc_tocho.md) |
| `npc_kelin_duma` | Axel Kirchof / Kelin Duma | Antagonista | 🟢 | [ficha](npc_kelin_duma.md) |
| `npc_maira` | Maira Menduca | Batería · rescate 1 | 🟢 | [ficha](npc_maira.md) |
| `npc_bajista` | *(sin nombre)* | Bajo · rescate 2 | 🟡 | [ficha](npc_bajista.md) |
| `npc_quinto` | *(sin definir)* | 5º miembro · rescate 3 | 🔴 | [banco](banco.md) |
| `npc_palito` | Palito | Soporte clave — el REMEMORANTE | 🟢 | [ficha](npc_palito.md) |
| `npc_el_cabeza` | "El Cabeza" | Soporte — memoria de Felipe Solá, dueño de La Sede | 🟢 | [ficha](npc_el_cabeza.md) |
| `npc_kurt` | Kurt | Mentor — encarga la misión | 🟢 | [ficha](npc_kurt.md) |
| `npc_captador` | El captador del BAR 27 | Soporte cómico | 🟢 | [secundarios](secundarios.md) |
| — | Los otros cuatro del Club 27 | Sistema de ayuda | 🟢 | [secundarios](secundarios.md) |
| — | Policía del arte | Fuerza opositora | 🟢 | [secundarios](secundarios.md) |
| — | Cameos del cielo (Poe, Van Gogh, el Salón de los Decapitados…) | Color | 🟢 | [secundarios](secundarios.md) |
| — | Acompañante de Kelin | Color | 🟡 en revisión | [secundarios](secundarios.md) |
| `npc_wason` | Wason | 2º REMEMORANTE cumbiero | 🔵 | [banco](banco.md) |
| — | "La planta de faso" | Mejor amiga de Tocho | 🔵 (relación 🟢) | [banco](banco.md) |
| `npc_melo` | MELO | Interfaz del modelo — contingente | 🔵 | [banco](banco.md) |
| `npc_albacea` | El albacea | Del BAR 27 — descartado en R5 | ⚫ | [banco](banco.md) |

## Cómo se trabaja

1. **Se discute un personaje a la vez.** Las propuestas van marcadas 🟡 hasta que el autor las
   aprueba; entonces pasan a 📗.
2. **Nada se borra.** Un personaje descartado conserva su ficha con el motivo, para no volver a
   proponerlo dentro de seis meses.
3. **El banco existe a propósito.** Un personaje puede estar bien diseñado y todavía no tener
   sitio en la historia. Cuando haga falta un hueco, se mira ahí antes de inventar.
4. Al cerrar una ficha, el reparto se refleja en la versión vigente de `gdd/ideas/` y, cuando el
   Nivel 0 se promueva, en `gdd/historia_macro.md` sección 6.
