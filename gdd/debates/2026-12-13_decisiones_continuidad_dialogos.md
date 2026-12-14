# Decisiones de continuidad y diálogos de La Babosa

Conversación con Marco del 13 de diciembre de 2026. Registro para la próxima edición de Unity y del GDD. El estado de cada punto indica qué aprobó Marco en la conversación.

Fuente de la discusión: [Auditoría de la demo](../opiniones/2026-12-12_auditoria_y_trailer.md).

## 1. Motivación del BAR 27 y situación de Palito

**Aprobado.** El BAR 27 llama a Cristian porque tenía una buena banda de rock capaz de grabar la canción que el mundo necesita para recuperar la memoria. Llevar esta motivación al capítulo del trato en `historia_macro.md` y tenerla presente al escribir el diálogo del BAR 27.

**Pendiente.** Cómo pudo Palito intervenir en la Tierra estando muerto. Su capacidad de rescatar instrumentos y la razón por la que el BAR 27 elige a Cristian son cuestiones separadas. La conversación solo resolvió la segunda.

## 2. Formación y charla en el taller

**Aprobado.** La Babosa tenía cuatro integrantes.

| Integrante | Instrumento o función |
|---|---|
| Frames | Primera guitarra |
| Cristian | Voz y segunda guitarra |
| Jim | Batería |
| Axel, nombre provisional | Bajo |

Actualizar el reparto en `historia_macro.md` y las fichas que todavía invierten las guitarras. En `CasaJimInterior`, opción «La Babosa», sustituir la pregunta inicial de Cristian por «¿Se acuerdan de La Babosa? Ensayábamos acá».

## 3. Wipi y el Evento

**Aprobado.** En `CasaPadresCristianInterior`, reemplazar «Soy el único al que no tocó el Evento, man» por «En esta casa fui el único que se acordaba de la música. Casi pierdo la cordura escuchando a Kelin las 24 horas del día». Conservar la mención posterior de Palito y de los otros que conservaron la memoria. Alinear la descripción de Wipi en el GDD con el alcance de la frase.

## 4. Reacciones al traje roto

**Aprobado.** Sustituir las tres menciones a las manchas de sangre.

| Escena | Personaje | Línea |
|---|---|---|
| `CasaPadresCristianInterior` | Wipi | «¿Y ese traje todo roto, hermano? ¿De dónde venís?» |
| `CasaJimInterior` | Frames | «Disculpame la consulta… ¿venís de trabajar o te echaron de un auto?» |
| `EstacionFelipeSola` | Chofer | «¿Con el traje así buscás ambulancia? Llegaste tarde. Ahora estoy en el surtidor». |

En el taller se conserva la réplica de Cristian «Tuve un entredicho con un piano en Bahía. Nada grave».

## 5. Revelación del título del tango

**Aprobado.** En `CasaPadresCristianFrente`, al arrancar la camioneta, conservar el intercambio actual si Papá ya le dijo a Cristian que el tango es *Por una cabeza*. La condición debe comprobar que Cristian oyó el título de Papá. Recuperar la memoria y prestar la camioneta pueden ocurrir sin esa charla.

Si el jugador se salta la pregunta a Papá, usar el siguiente intercambio.

> **Cristian** — ¿Te acordás qué dijo Palito?  
> **Wipi** — Un tango sobre una carrera de caballos. Ojalá esté escrito en algún lado.

En ese recorrido, la partitura de la iglesia revela el título. Probar ambos recorridos y confirmar que se puede llegar al órgano sin tener que regresar al pueblo.

## 6. Pregunta al chofer en la morgue

**Aprobado.** En la conversación «Chofer» de `Morgue`, cambiar la opción «¿Cómo que no ve nunca a nadie?» por «¿Y cómo hacen para sacar a los muertos de acá?». Revisar que la frase que pronuncia Cristian coincida con la opción. Mantener la explicación del chofer y las pistas de la plataforma.

## 7. Canción y antena

**Cerrado sin cambios.** Se conserva la misión vigente. Quedaron descartadas tanto la explicación nueva sobre qué le pasa a la memoria al cortar la señal como la línea que la explicaba en el BAR 27.

## Verificación al implementar

Actualizar los textos localizados junto con sus originales. Probar ambas rutas del tango, la conversación de la morgue y las tres reacciones al traje en Unity. Luego correr `python3 scripts/validar.py` para regenerar el mapa de diálogos y revisar los avisos de saberes.
