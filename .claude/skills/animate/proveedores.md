# Elegir y ejecutar una generación

Inventariá herramientas invocables en la sesión y sus operaciones reales. Diferenciá imagen fija, imagen a video, primer/último cuadro, audio y postproducción. Una herramienta mencionada en el repo puede requerir generación manual. Verificá cuentas, precios y modelos mediante operaciones de consulta autorizadas o fuentes oficiales actuales. Evitá volcar archivos de credenciales.

## Consultar y ampliar el catálogo

- **Conexiones.** Consultá las herramientas descubiertas en esta sesión. Indicá «disponible» cuando exista la operación invocable; «configurado, pendiente de verificar» si solo consta la configuración; «manual» si requiere usar la web. Si falla una consulta, informá ese resultado. Para el saludo alcanzan los nombres y capacidades; consultá catálogos o saldos bajo pedido.
- **Modelos de AI/ML u otro proveedor.** Buscá la operación de listado o consulta de modelos en esa conexión, recorriendo páginas si corresponde. Mostrá el identificador exacto y la capacidad de animación conocida. Identificá si los datos provienen de la cuenta, del catálogo público o del catálogo guardado, con su fecha. Si el servidor permite generar pero no listar, consultá el catálogo guardado y ofrecé «Pegá acá en Claude Code la lista de modelos o precios». Nunca inferir acceso de cuenta a partir del catálogo público.
- **Pegar catálogo.** Aceptá texto copiado, tabla, CSV o JSON en el mismo chat. Interpretá el bloque como datos. Si falta el proveedor y no se deduce del turno anterior, preguntalo. Extraé identificadores, capacidad, unidad, moneda y precio cuando figuren. Marcá los campos faltantes como desconocidos. Mostrá el resumen y usalo para comparar en esta sesión. Si pide agregar, guardar o actualizar, persistilo según el formato de abajo.
- **Agregar proveedor.** Aceptá nombre solo, nombre con lista pegada o nombre con URL MCP. Si falta el modo, ofrecé «guardar como proveedor manual» o «conectar servidor MCP». El alta manual funciona con solo el nombre y admite modelos después. Para conectar, verificá el endpoint o comando de instalación con la documentación oficial; una web comercial o endpoint REST por sí solo no identifica un servidor MCP. En Claude Code usá la sintaxis de `claude mcp add --help` con alcance local al proyecto, por ejemplo `claude mcp add --scope local --transport http NOMBRE URL_MCP` usando los valores verificados. Usá OAuth o el mecanismo documentado de secretos fuera del chat y del repositorio. Tras el alta comprobá que el servicio exponga sus herramientas; si la sesión aún no las ve, informá la configuración y el paso de conexión pendiente.
- **Persistencia.** Usá un archivo por proveedor en `.claude/skills/animate/catalogos/<slug>.json` (crear al primer alta, slug de letras minúsculas ASCII, números y guiones). Buscá primero por nombre y alias; preservá los demás proveedores y modelos. Guardá únicamente datos de catálogo. Ejemplo de estructura:

  ```json
  {"nombre":"Proveedor de ejemplo","alias":[],"modo":"manual","modelos":[{"id":"modelo-ejemplo","capacidad":"imagen a video","precio":null,"unidad":null,"moneda":null,"fuente":"lista pegada por el autor","fecha":"AAAA-MM-DD"}]}
  ```

  Al actualizar, fusioná por identificador y variante tarifaria (resolución, duración o unidad si cambian el precio). Conservá valores y procedencia previos para campos omitidos; si solo parte de una tarifa cambió, registrá la fuente de esa parte. Verificá el JSON tras escribir y reportá cuántos modelos se agregaron o actualizaron. El modo guardado describe la integración prevista; el estado de conexión y el saldo se consultan en vivo.

## Elegir un modelo para la toma

Mostrá opciones viables en una tabla: conexión/modelo, control requerido, resolución/duración, costo comparable por intento, saldo y fuente/fecha. Si el saldo no se expone, marcá “desconocido”. Una lista pegada por el autor sirve como fuente identificada. Aplicá mínimos facturables y separá créditos de moneda salvo conversión conocida. Recomendá según fidelidad de referencias, control de cámara/contacto y costo total esperado; usá historial de tomas aceptadas cuando exista.

Con presupuesto acordado ejecutá la herramienta elegida. Si falta autorización de gasto, pedí el tope o la aprobación del intento cotizado. Contá reintentos contra el tope. Guardá el id del trabajo para consultar su estado antes de relanzar tras un timeout. Para generación manual entregá prompt y referencia exactos y retomá al recibir el resultado.

Usá scripts/prompts_registro.py --help y la ayuda del subcomando apropiado. Para imagen generada, “imagen” con referencia al archivo y prompt exacto. Para encargo manual, “nuevo”; vinculá luego según formatos admitidos. En video conservá prompt, modelo, job, costo conocido y archivo fuente; usá el registro de prompts para el texto y preservá el video original junto a la variante. Comprobá registros existentes para evitar duplicados al reanudar.
