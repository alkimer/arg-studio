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

**Anotación manuscrita en rojo, debajo del PD (autor, 2026-12-02).**

> IMPORTANT!! Your MP3 player is more powerful than you think.
>
> It can Deskelindumize speakers with real music.
>
> Just pick a song, press the lightning button, then tap the target speaker.
>
> Load MP3s via USB. Spread rock everywhere you can!

La anotación le avisa a Cristian que puede usar su MP3 modificado para des-kelindumizar
parlantes con música de verdad. La secuencia es elegir una canción, presionar el botón del
rayo y tocar el parlante objetivo. También le dice que puede cargar archivos MP3 desde
un pendrive USB. Cierra invitándolo a regar rock por donde pueda, con
una mano haciendo los cuernitos dibujada en rojo. Se lee aparte de los seis pasos numerados.

**El orden de los pasos 5 y 6 es deliberado.** Primero se transmite y después se rompe la antena, porque
por una antena rota no se puede transmitir.

## Cómo la consigue (autor, 2026-11-28)

- **Al despertar en la morgue, Cristian no tiene nada en el inventario.**
- La servilleta sale de **su cajón de pertenencias, el 37 de la cajonera de la morgue**, junto con el
  MP3, la billetera vacía y el mapa de los alrededores. Los cuatro objetos entran juntos al inventario.
  No hay llaves ni celular.
- Al abrir el cajón, cada objeto se muestra en grande y Cristian lo comenta brevemente. Al final, la servilleta se
  abre en pantalla (el jugador lee los seis pasos en la imagen) y Cristian reacciona en dos líneas cortas sin recitarla entera.

## En el juego (Unity)

| Qué | Dónde |
|---|---|
| Ítem | AC id 20, «Servilleta del BAR 27». No arranca en el inventario. |
| Imagen en pantalla | menú AC `Servilleta` (prefab `UI/Servilleta/ServilletaUI.prefab`). La imagen está **en inglés**: [servilleta-bar-27-instrucciones-en.png](servilleta-bar-27-instrucciones-en.png). |
| Lectura en la morgue | `ActionLists/Morgue/Cajonera_Abrir.asset`, rama del cajón 37 |
| Examinar desde el inventario | `ActionLists/Inventario/Examinar_servilleta.asset` |
| Ya leída | global `ServilletaLeida` (id 41) |
| Pasos cumplidos | globales `ServilletaPaso1`..`ServilletaPaso6` (ids 42–47). Cada uno tacha su renglón con el elemento `Tachado1`..`Tachado6`. |
| Paso 1 | se tacha al reencontrarse con Wipi en el living de sus padres (`Wipi: se da cuenta` en `CasaPadresCristianInterior`; corregido el 2026-11-30 para que no aparezca tachado apenas llega al pueblo) |
| Pasos 2 a 6 | todavía no los activa nada |

## Lo que dice Cristian al abrir el cajón 37

1. MP3: «¿Y este MP3? Parece modificado. Atrás tiene un sticker… Después lo leo bien.»
2. Billetera: «La billetera… vacía, salvo papeles viejos.»
3. Mapa: «Y el mapa de la zona. Me va a venir bien.»
4. Servilleta: «¿Una servilleta del BAR 27 adentro del cajón del hospital? Bueno… parece que no fue un sueño.» / «Paso uno: ir a Felipe Solá y hablar con Wipi, mi planta.»

Si se prueba una escena de Felipe Solá directamente, `Inventario/Inventario_reponer.asset` repone los
cuatro objetos (si Cristian no tiene la servilleta).
