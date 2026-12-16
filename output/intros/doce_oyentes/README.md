# Doce oyentes (`doce_oyentes`)

🟡 Intro en trabajo, creada el 2026-12-14 a partir de `v2`.

| | |
|---|---|
| **Se la nombra como** | «propuesta A», «intro doce oyentes» |
| **Blender** | `~/Documents/BlenderProjects/intros/doce_oyentes/` · vigente: el que marca `output/intros/intros.json` |
| **Escena del montaje** | `Edit` |
| **Exports** | `~/Documents/BlenderProjects/exports/doce_oyentes/` |
| **Scripts de montaje** | `output/intros/doce_oyentes/scripts/` |

Copia de INTRO VERSION 2 - parpadeos.blend (Intro V2): 0 rutas rotas

## Para qué es

Tráiler narrativo de 95 s con apertura en el intercomunicador.

## Decisiones

- 2026-12-14 · Corte 01. Primer montaje de 2280 cuadros a 24 fps. Medios de V2 en lectura, dos PNG del intercomunicador y capturas de las escenas de Unity CasaJimInterior e IglesiaLopezLecubeExterior en media/. Sin cambios en Unity ni generación externa.
- 2026-12-14 · Corte 02. Reduce el negro del piano a 12 cuadros. Agrega la entrada al bar, alterna encuadres, aclara el papel de la banda y acentúa la descarga. Comparar con el 01 en el visor.
- El texto sobre la banda sustituye provisoriamente la foto y la conversación «Why me?». Falta evaluar el parecido de Cristian entre planos, retocar defectos de los clips heredados y confirmar los derechos de música y material de terceros antes de publicar. No se agregó el antecedente de que un músico oyó un ensayo.

## 🟡 Propuesta para discutir · 2026-12-16

El autor vincula los doce oyentes con las cancelaciones por pánico escénico. Quiere explorar el reencuentro en Felipe Solá y el latiguillo «All green, bro». El corte 02 sigue vigente.

- 00:00–00:10 · Conservar la defensa de los doce oyentes. Reservar la identidad de uno para el final.
- 00:10–00:33 · Comprimir mañana, Evento, piano y cielo. Dejar que se entienda que Kelin monopoliza la música.
- 00:33–00:56 · En el Bar 27, hacer oír lo bien que sonaban. Cruzar cuatro giras y cero conciertos con la mano temblorosa de Cristian detrás del telón y una excusa. ~~Guardar para el final que tiene que tocar en vivo.~~
  - 📗 El Bar 27 exige desde el trato que La Babosa grabe un tema tocando en vivo, con público e instrumentos reales. Solo ese registro tiene el poder de devolverle al mundo la memoria musical cuando lo pasen por la radio. Un disco de estudio solo despierta a quien ya amaba ese tema.
  - 🟡 Cristian ofrece uno de sus discos. Al oír «en vivo», se apaga la música y escuchamos al público detrás del telón. Dejar abierta la pregunta de si se animará a salir. El corte 02 todavía omite esta condición.
- 00:56–01:09 · Regreso a la morgue, MP3, rayo y viaje a Felipe Solá.
- 01:09–01:21 · Casa de los padres. Wipi reclama que Cristian se mudó y lo dejó. Cristian levanta la maceta. «All green, bro». Mostrar una pista real en el globo de humo en el plano siguiente.
- 01:21–01:30 · Taller, iglesia y vuelta al diálogo. Probar que Wipi era uno de los doce oyentes. Es una idea nueva pendiente de aprobación, igual que la excusa concreta.
- 01:30–01:35 · Afiche.

## Edición

Blender es la referencia. El guion describe el corte 02. Los scripts documentan la construcción inicial y no leen los retoques manuales posteriores. Para editar, crear otra variante desde el registro. No volver a ejecutar montaje.py sobre una variante editada porque reconstruye el secuenciador entero. mezcla.py usa NumPy y FFmpeg, genera /tmp/doce.wav y conserva los originales. Ambos cortes usan la misma premezcla local media/doce.wav. Para modificarla, usar otro nombre y enlazarlo solo en la variante nueva.
