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

## Edición

Blender es la referencia. El guion describe el corte 02. Los scripts documentan la construcción inicial y no leen los retoques manuales posteriores. Para editar, crear otra variante desde el registro. No volver a ejecutar montaje.py sobre una variante editada porque reconstruye el secuenciador entero. mezcla.py usa NumPy y FFmpeg, genera /tmp/doce.wav y conserva los originales. Ambos cortes usan la misma premezcla local media/doce.wav. Para modificarla, usar otro nombre y enlazarlo solo en la variante nueva.
