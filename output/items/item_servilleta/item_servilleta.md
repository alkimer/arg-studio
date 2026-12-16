# Servilleta del BAR 27 · las instrucciones de la misión 📗

> **Es el objeto que le dice a Cristian qué tiene que hacer en todo el juego.** Se la dejaron los del
> BAR 27, firmada por **J. J. J.** Es la prueba física de que el BAR 27 pasó de verdad.

## Las instrucciones (texto aprobado por el autor, 2026-12-16)

1. Buscá a Wipi en la casa de tus papás, en Felipe Solá. Sí, la planta. Es el único al que el Evento no
   le borró nada, y sabe cosas que te van a servir.
2. Conseguí los instrumentos y los amplificadores.
3. Reuní a tu vieja banda, La Babosa.
4. Graben una canción tocando en vivo.
5. Después rompé la antena que provocó el Evento, así no le vuelve a borrar la música a nadie.
6. Metete en la radio desde donde transmite Kelin Duma y pasá tu canción al aire, para que el mundo
   vuelva a escuchar música de verdad. (Y nosotros volvemos a cobrar.)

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

**Orden de los pasos 5 y 6 (autor, 2026-12-16):** primero se rompe la antena del Evento y después se pasa la
canción. ~~Antes era al revés, porque por una antena rota no se puede transmitir.~~ En IMPACTO FM hay
dos antenas: rompen la que montó Axel y la canción sale por la vieja, la de la FM del pueblo. Antes del cambio, el paso 4 era ~~«Graben una canción que valga la pena»~~.

## Cómo la consigue (autor, 2026-12-04)

- **La trae en el bolsillo al despertar en la morgue.** Después de «¿Qué pasó? ¿Qué es esa música
  exasperante? ¿Dónde estoy?», la servilleta entra al inventario con el destello de recoger y Cristian dice:
  «¿Y esto? La servilleta con las instrucciones... O sea que no lo soñé.» / «J me dijo que además me daban un mapa y un MP3... ¿Dónde estarán?» / «Los busco y me voy a Felipe Solá. ¿Dónde guardan las cosas de los muertos?»
- No la lee entera: los seis pasos se ven al examinarla desde el inventario.
- Por qué quedó con él: en la morgue le sacaron lo de valor y lo que abultaba; nadie revisó un papelito
  arrugado. Es la prueba física de que el BAR 27 pasó de verdad.
- El cajón 37 trae solo el MP3, la billetera vacía y el mapa (imagen `cajon-interior-pertenencias-cristian-v3`).
- ~~2026-11-28: salía del cajón 37 junto con los otros tres objetos y se leía ahí.~~ Reemplazado el 2026-12-04.

## En el juego (Unity)

| Qué | Dónde |
|---|---|
| Ítem | AC id 20, «Servilleta del BAR 27». Entra al inventario en el `Cutscene: OnStart` de la Morgue (una vez, local `IntroDicha`). |
| Ícono en el inventario | [servilleta-bar-27-inventario.png](servilleta-bar-27-inventario.png) (doblada, «BAR 27»), recortada a 512×512 en `ARG2026/Assets/ARG2026/Inventario/servilleta.png` (autor, 2026-12-04). Antes el ícono era la servilleta abierta con las instrucciones. |
| Imagen en pantalla | menú AC `Servilleta` (prefab `UI/Servilleta/ServilletaUI.prefab`). La imagen está **en inglés**: [servilleta-bar-27-instrucciones-en-v2.png](servilleta-bar-27-instrucciones-en-v2.png) (2026-12-16; editada sobre la anterior con su misma letra). ⚫ La v1 es `servilleta-bar-27-instrucciones-en.png`. La imagen de Unity no trae «Load MP3s via USB», ni antes ni ahora. |
| Al despertar | `Cutscene: OnStart` de la escena Morgue |
| Examinar desde el inventario | `ActionLists/Inventario/Examinar_servilleta.asset` |
| Ya leída | global `ServilletaLeida` (id 41) |
| Pasos cumplidos | globales `ServilletaPaso1`..`ServilletaPaso6` (ids 42–47). Cada uno tacha su renglón con el elemento `Tachado1`..`Tachado6`. |
| Paso 1 | se tacha al reencontrarse con Wipi en el living de sus padres (`Wipi: se da cuenta` en `CasaPadresCristianInterior`; corregido el 2026-11-30 para que no aparezca tachado apenas llega al pueblo) |
| Pasos 2 a 6 | todavía no los activa nada |

## Lo que dice Cristian al abrir el cajón 37

1. MP3: «¿Y este MP3? Parece modificado. Atrás tiene un sticker… Después lo leo bien.»
2. Billetera: «La billetera… vacía, salvo papeles viejos.»
3. Mapa: «Y el mapa de la zona. Me va a venir bien.»
4. ~~Servilleta: «¿Una servilleta del BAR 27 adentro del cajón del hospital?…»~~ (salió el 2026-12-04: ya la trae en el bolsillo)

Si se prueba una escena de Felipe Solá directamente, `Inventario/Inventario_reponer.asset` repone los
cuatro objetos (si Cristian no tiene la billetera).
