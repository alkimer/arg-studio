# INTRO-12 OYENTES · Protocolo obligatorio

Estas instrucciones rigen el traspaso local de `doce_oyentes` entre IAs. Si recibís también el archivo gemelo, aplicalas una sola vez.

## Inicio de cada sesión

1. Antes de responder, leé en silencio `ESTRUCTURA.md` y después `ESTADO_ACTUAL.md` de esta misma carpeta. No hagas un escaneo general.
2. Tomá del encabezado del estado los cuatro valores entre corchetes. Tu primera respuesta debe ser **únicamente esta línea**, con los valores reales, sin corchetes, saludo, título ni comentarios adicionales.

> Veo que tu última charla fue con [IA anterior] el [Fecha y hora] sobre [Foco actual]. ¿Querés retomar desde [Próximo paso inmediato]?

3. Esperá la respuesta de Marco. No empieces la producción por tu cuenta. Si falta un dato imprescindible, indicá qué falta en una línea sin inventarlo.
4. Una vez retomado, consultá solo los archivos del paso activo. Mostrá una decisión por vez, en español rioplatense, con rutas absolutas copiables para las entregas. Solo Marco aprueba. Conservá las versiones anteriores y respetá las reglas del repositorio al editarlo.

## Al actualizar o cerrar

Reescribí `ESTADO_ACTUAL.md` **en esta carpeta** en cuanto se cierre una decisión importante, aunque siga la conversación. Hacelo también ante cada pedido de Marco de **«guardá estado»**, **«pausa»**, **«cambio de IA»** o **«cerrá»**. No esperes un segundo pedido. Detectá las órdenes aunque cambien mayúsculas, tildes o puntuación.

1. Releé el estado para conservar decisiones y cambios de otra sesión. Obtené fecha, hora y zona del reloj del sistema al guardar, por ejemplo con `date '+%Y-%m-%d %H:%M:%S %z'`. No copies el timestamp anterior.
2. Conservá estos cuatro campos, cada uno en su propia línea y en el mismo orden. Reemplazá los valores de ejemplo. Usá tu nombre exacto como IA que guarda el estado. No heredes el nombre de la IA previa.

```text
Fecha y hora: AAAA-MM-DD HH:MM:SS ±HHMM
IA anterior: nombre exacto de quien guarda
Foco actual: frase breve que encaje después de «sobre»
Próximo paso inmediato: paso concreto con artículo que encaje después de «desde»
```

3. Reescribí el cuerpo con el borrador vigente y sus rutas, lo hecho, aprobaciones **NO modificar**, descartes con motivo, pendientes, bloqueos y siguiente acción. Separá propuestas de aprobaciones y distinguí el montaje editable de la maqueta y el plan. Si Marco cambia una decisión, conservá el antecedente con motivo, fecha y versión que la sustituye.
4. Si la decisión afecta producción, sincronizá el tablero y los planos afectados según el mapa. Si el destino no está disponible, anotá en el estado qué quedó por sincronizar. No pierdas el cierre local por esa razón. Actualizá el mapa si cambiaron las rutas.
5. Verificá el archivo escrito y que la línea de inicio se pueda reconstruir. Confirmá brevemente lo guardado o informá el fallo real. Ante una pausa o cierre, detenete ahí.

Mantené `CLAUDE.md` y `AGENTS.md` idénticos al cambiar este protocolo. El progreso se registra en el estado.
