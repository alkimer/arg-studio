# Doce oyentes (`doce_oyentes`)

🟡 Intro en trabajo, creada el 2026-12-14 a partir de `v2`.

**Retomar producción** · [Tablero para Marco](seguimiento/Doce-Oyentes-Tablero-de-produccion-v01.html) · [Estado para edición](seguimiento/Doce-Oyentes-Tablero-de-produccion-v01.md). Para retomar leer el encabezado del tablero hasta «Tareas». Abrir solo los documentos que requiera el paso. El resto de esta ficha conserva antecedentes.

| | |
|---|---|
| **Se la nombra como** | «12 oyentes», «intro 12 oyentes», «propuesta A», «intro doce oyentes» |
| **Blender** | `~/Documents/BlenderProjects/intros/doce_oyentes/` · vigente: el que marca `output/intros/intros.json` |
| **Escena del montaje** | `Edit` |
| **Exports** | `~/Documents/BlenderProjects/exports/doce_oyentes/` |
| **Scripts de montaje** | `output/intros/doce_oyentes/scripts/` |

Copia de INTRO VERSION 2 - parpadeos.blend (Intro V2): 0 rutas rotas

## Para qué es

Tráiler narrativo de 110 s con apertura en el intercomunicador.

## Maqueta 06 · 16 de diciembre de 2026

[Revisión en MP4](revisiones/Doce-Oyentes-Maqueta-06.mp4) · 2:11 · 3144 cuadros a 24 fps, 1080p. Montaje de prueba independiente sobre 05b con [maqueta06.py](scripts/maqueta06.py). El registro de Blender sigue en 05b. Las indicaciones en castellano son para revisión interna. Las voces del saludo y de la pregunta se tomaron del CLIP-1.2 como referencia. Falta confirmar continuidad vocal de Janis.

## 🟡 Propuesta 07 · producción desde cero · 17/12/2026

[Plan completo](plan_produccion_07.md) · [PDF](Doce-Oyentes-07-Plan.pdf) · [Planilla de los 27 planos](Doce-Oyentes-07-Planos.csv)

El autor pidió rehacer todos los videos y todas las grabaciones de juego. La maqueta 06 de 2:11 queda como referencia. Se propone un corte de 1:50 con imágenes nuevas. El montaje vigente en Blender sigue siendo 05b.

**Material del paso 01A** · [Propuesta de caras de Cristian v01](arte/C-CINE/01-Propuesta-de-caras-de-Cristian-v01.md) · [Comparativa A, B y C](arte/C-CINE/01-Propuesta-de-caras-de-Cristian-v01.png). La comparativa usa fotogramas existentes, sin gasto de créditos.

[Guion y antecedentes del montaje](guion.md)

## ⚫ Plan anterior de producción

[Plan de producción del corte 06](plan_produccion_06.md). Cuatro planos nuevos, dos reservas, siete fragmentos de gameplay y composición en Blender. Partir de la variante 05b.

## Decisiones

- 2026-12-14 · Corte 01. Primer montaje de 2280 cuadros a 24 fps. Medios de V2 en lectura, dos PNG del intercomunicador y capturas de las escenas de Unity CasaJimInterior e IglesiaLopezLecubeExterior en media/. Sin cambios en Unity ni generación externa.
- 2026-12-14 · Corte 02. Reduce el negro del piano a 12 cuadros. Agrega la entrada al bar, alterna encuadres, aclara el papel de la banda y acentúa la descarga. Comparar con el 01 en el visor.
- El texto sobre la banda sustituye provisoriamente la foto y la conversación «Why me?». Falta evaluar el parecido de Cristian entre planos, retocar defectos de los clips heredados y confirmar los derechos de música y material de terceros antes de publicar. No se agregó el antecedente de que un músico oyó un ensayo.

## Corte 05b · 2026-12-16

Decisión del autor. Quitar SKIP AD porque distrae del accidente. La canción de Kelin sigue igual hasta el golpe. Se descarta la frase sobre no poder sacárselo de la cabeza porque resulta demasiado ingeniosa para su música de plástico. Mantener la letra simple y repetitiva. La variante 05b es copia del 05 con una sola tira de texto retirada por quitar_skip_05b.py. No reconstruir desde montaje05.py sin aplicar este cambio.

## Corte 05 · 2026-12-16

El autor eligió Andre «teasing B» como voz de Wipi. El corte 05 integra en Blender las correcciones del Evento y Janis de la revisión 04 y reutiliza la toma B sin alterar su velocidad ni tono. El original está en `output/personajes/npc_wip/voz_pruebas/Wipi-Andre-teasing-B.mp3` y la copia del montaje en `media/corte05/`. El identificador, la dirección y el historial quedan en `output/audio/voces.json`. Sin generación adicional.

La premezcla se construyó con `mezcla05.py` usando la carpeta media/corte03 para Jim y la ruta de destino del WAV como segundo argumento. El proyecto usa media/corte05/mezcla05.wav. El script montaje05.py documenta la construcción inicial y borra el secuenciador si se vuelve a ejecutar. Para editar después, crear una variante desde el registro.

## Revisión 04 · Evento y Janis · 2026-12-16

MP4 de revisión aparte. El registro quedó entonces en 03 porque Blender estaba desconectado. El archivo 03 se conserva. La revisión 04 se editó con FFmpeg desde el máster 03 y la nueva mezcla. Se sacó «Except for this guy» porque la toma del televisor dejaba ambiguo quién recordaba la música. El Evento precede al plano de Kelin y Cristian. Se recuperó la interpretación que eligió el autor con los primeros 92 cuadros de CLIP-M2_3D_1080p.mp4. La condición del vivo con público se lee en una placa antes de Janis.

Los scripts mezcla04.py (argumentos media/corte03 y ruta WAV de salida) y revision04.py (WAV y salida MP4) producen la revisión. El script montaje04.py queda preparado para una futura variante 04 en Blender con media/corte04/mezcla04.wav. Está sin ejecutar y requiere comparar la composición con la revisión antes de darla por válida.

## Corte 03 · 2026-12-16

El autor aprobó el remate de Wipi como uno de los doce, las cuatro giras sin conciertos, la excusa del tsunami en La Pampa, hasta 110 segundos y generación paga. La variante 03 conserva las anteriores. En la edición de revisión, el flashback es gráfico y Wipi usa sus animaciones idle y smoking. Quedan pendientes la sincronización de bocas y el gesto de llevarse la maceta. El miedo escénico se sugiere mediante las cancelaciones.

### Reparto y costos

Ver `output/audio/voces.json` para las voces, los identificadores, la dirección y las tomas. La voz de Janis del 03 quedó como antecedente. Para las otras voces se mantiene el registro. No mezclar las pruebas anteriores con André. Los tres pares de tomas están en media/corte03. Cada nombre terminado en 0 corresponde a la primera toma y en 1 a la segunda. Se usaron wip1, jim0 y bar0. Conservar el silencio antes de la confesión.

- ElevenLabs v4, dos tomas por voz. Wipi 277 créditos, Jim 75, Janis Joplin 188. Total informado de 540 créditos, equivalente tarifario de USD 0,108. Ninguna imagen ni video generado por IA en este corte.
- Comparación al 16 de diciembre. [Google](https://ai.google.dev/gemini-api/docs/pricing) ofrecía Flash TTS 3.8 a USD 0,00225 por 10 s de salida en promoción hasta el 31 de diciembre, sin acceso configurado en el .env local. [AI/ML API](https://aimlapi.com/providers/elevenlabs) mostraba Eleven v3 Alpha a USD 234 por millón de tokens. No se verificó una oferta de v4 equivalente con estos IDs de voz. Se eligió ElevenLabs directo por continuidad de identificador, actuación y marcas de tiempo.
- Los scripts preparar03.py, mezcla03.py y montaje03.py describen la construcción de la variante. La premezcla usa los MP3 completos. El render se hace desde el registro de intros. No ejecutar el script de reconstrucción sobre cambios manuales.

## ⚫ Boceto anterior al corte 03 · superado

El autor vincula los doce oyentes con las cancelaciones por pánico escénico. Quiere explorar el reencuentro en Felipe Solá y el latiguillo «All green, bro». En ese momento estaba vigente el corte 02.

- 00:00–00:10 · Conservar la defensa de los doce oyentes. Reservar la identidad de uno para el final.
- 00:10–00:33 · Comprimir mañana, Evento, piano y cielo. Dejar que se entienda que Kelin monopoliza la música.
- 00:33–00:56 · En el Bar 27, hacer oír lo bien que sonaban. Cruzar cuatro giras y cero conciertos con la mano temblorosa de Cristian detrás del telón y una excusa. ~~Guardar para el final que tiene que tocar en vivo.~~
  - 📗 El Bar 27 exige desde el trato que La Babosa grabe un tema tocando en vivo, con público e instrumentos reales. Solo ese registro tiene el poder de devolverle al mundo la memoria musical cuando lo pasen por la radio. Un disco de estudio solo despierta a quien ya amaba ese tema.
  - 🟡 Cristian ofrece uno de sus discos. Al oír «en vivo», se apaga la música y escuchamos al público detrás del telón. Dejar abierta la pregunta de si se animará a salir. El corte 02 todavía omite esta condición.
- 00:56–01:09 · Regreso a la morgue, MP3, rayo y viaje a Felipe Solá.
- 01:09–01:21 · Casa de los padres. Wipi reclama que Cristian se mudó y lo dejó. Cristian levanta la maceta. «All green, bro». Mostrar una pista real en el globo de humo en el plano siguiente.
- 01:21–01:30 · Taller, iglesia y vuelta al diálogo. Probar que Wipi era uno de los doce oyentes. Es una idea nueva pendiente de aprobación, igual que la excusa concreta.
- 01:30–01:35 · Afiche.

## Edición de los cortes 01 y 02

Blender es la referencia. El guion conserva el corte 02 como antecedente. Los scripts documentan la construcción inicial y no leen los retoques manuales posteriores. Para editar, crear otra variante desde el registro. No volver a ejecutar montaje.py sobre una variante editada porque reconstruye el secuenciador entero. mezcla.py usa NumPy y FFmpeg, genera /tmp/doce.wav y conserva los originales. Ambos cortes usan la misma premezcla local media/doce.wav. Para modificarla, usar otro nombre y enlazarlo solo en la variante nueva.
