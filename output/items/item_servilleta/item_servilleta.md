# Servilleta del BAR 27 · las instrucciones de la misión 📗

> **Es el objeto que le dice a Cristian qué tiene que hacer en todo el juego.** Se la dejaron los del
> BAR 27, firmada por **J. J. J.** Es la prueba física de que el BAR 27 pasó de verdad.

## Las instrucciones (texto aprobado por el autor, 2026-11-28)

1. Buscá a Wipi en la casa de tus papás, en Felipe Solá. Sí, la planta. Es el único al que el Evento no
   le borró nada, y sabe cosas que te van a servir.
2. Conseguí los instrumentos y los amplificadores.
3. Reuní a tu vieja banda, La Babosa.
4. Graben una canción que valga la pena.
5. Metete en la radio desde donde transmite Kelin Duma y pasá tu canción al aire, para que el mundo
   vuelva a escuchar música de verdad. (Y nosotros volvemos a cobrar.)
6. Después rompé la antena que provocó el Evento, así no le vuelve a borrar la música a nadie.

PD: No la pierdas, que no tenemos otra servilleta. — J. J. J.

**El orden de los pasos 5 y 6 es deliberado.** Primero se transmite y después se rompe la antena, porque
por una antena rota no se puede transmitir.

## Cómo la consigue (autor, 2026-11-28)

- **Al despertar en la morgue, Cristian no tiene nada en el inventario.**
- La servilleta sale de **su cajón de pertenencias, el 37 de la cajonera de la morgue**, junto con el
  MP3, la billetera vacía y el mapa de los alrededores. Los cuatro objetos entran juntos al inventario.
  No hay llaves ni celular.
- Al abrir el cajón, cada objeto se muestra en grande y Cristian lo comenta. Al final, la servilleta se
  abre en pantalla y Cristian lee las seis instrucciones en voz alta, una por una.

## En el juego (Unity)

| Qué | Dónde |
|---|---|
| Ítem | AC id 20, «Servilleta del BAR 27». No arranca en el inventario. |
| Imagen en pantalla | menú AC `Servilleta` (prefab `UI/Servilleta/ServilletaUI.prefab`). La imagen está **en inglés**: [servilleta-bar-27-instrucciones-en.png](servilleta-bar-27-instrucciones-en.png). |
| Lectura en la morgue | `ActionLists/Morgue/Cajonera_Abrir.asset`, rama del cajón 37 |
| Examinar desde el inventario | `ActionLists/Inventario/Examinar_servilleta.asset` |
| Ya leída | global `ServilletaLeida` (id 41) |
| Pasos cumplidos | globales `ServilletaPaso1`..`ServilletaPaso6` (ids 42–47). Cada uno tacha su renglón con el elemento `Tachado1`..`Tachado6`. |
| Paso 1 | se tacha al llegar a Felipe Solá, en el OnStart de las seis escenas del pueblo |
| Pasos 2 a 6 | todavía no los activa nada |

## Lo que dice Cristian al abrir el cajón 37

1. MP3: «¿Y este MP3? Parece que lo modificaron. Tiene unas indicaciones en letra chica… Después lo leo con detenimiento.»
2. Billetera: «La billetera… mm, vacía.»
3. Mapa: «Y el mapa de los alrededores. Lo voy a necesitar.»
4. Servilleta: «Estas son las instrucciones que me dejaron los del BAR 27.», y lee los seis pasos y la PD.

Si se prueba una escena de Felipe Solá directamente, `Inventario/Inventario_reponer.asset` repone los
cuatro objetos (si Cristian no tiene la servilleta).
