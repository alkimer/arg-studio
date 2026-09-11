# Opinión externa · Google Gemini

> 🟡 **Opinión de una IA externa. No es canon.** No se incorpora a
> `gdd/` sin que el autor la apruebe explícitamente.

| | |
|---|---|
| **IA** | Google Gemini |
| **Modelo** | `gemini-3.6-flash` |
| **Fecha** | 2026-08-27 |
| **Contexto enviado** | gdd/demo_puzzles.md output/escenarios/esc_morgue_penna.md gdd/referencias/benchmark.md |

## Pregunta

Foco EXCLUSIVO en la escena 2 del demo, la Morgue del Penna (seccion 2 de demo_puzzles.md + el escenario esc_morgue_penna.md). Es la primera habitación jugable de verdad y carga 5 puzzles. Contestá estas 5 preguntas concretas, en orden, sin resumir lo que te mandé:

1) SECUENCIA Y CANDADOS: los 5 puzzles (leer la planilla, cambio de etiqueta, los zapatos, el silencio/cortar el térmico, ponerse frío) ¿tienen un orden forzado claro o el jugador puede quedarse trabado sin saber qué es lo próximo? Señalá específicamente qué acción NO tiene una pista visible en la habitación que la motive. En particular: ¿qué le dice al jugador que tiene que meterse en la gaveta refrigerada ANTES de que alguien lo toque? Si la pista llega después del problema, es adivinanza.

2) CORTAR EL TERMICO: la solución depende de dos efectos simultáneos (se apaga la refrigeración y se apaga la radio). ¿El jugador puede deducir el segundo efecto -el silencio como arma psicológica- con lo que ve en pantalla, o requiere saber ya que hace diez años que no para la música? ¿Cómo plantarías ese dato ANTES, en el bar del tutorial o en la propia morgue, sin que un NPC lo explique?

3) CONSISTENCIA / AGUJEROS DE FICCION: listá contradicciones concretas. Ejemplos a chequear: si cortó la refrigeración y hay emergencia real por cuerpos descongelándose, por qué el traslado del óbito sale igual a las 8:10 y por qué meterse en una gaveta que ya no enfría lo enfriaría; por qué el camillero no nota que el cuerpo de la camilla cambió de lugar o de ropa; un tipo con traje roto y zapatos de muerto pasa por óbito etiquetado.

4) DENSIDAD: el benchmark fija el demo en 6 escenarios y 12 puzzles, pero el documento tiene 9 escenarios y 20, y esta sola habitación tiene 5. ¿Cuál de los 5 puzzles de la morgue sacarías o fusionarías para que la primera habitación no agote al jugador, y por qué ese y no otro?

5) MAS DIVERTIDA: 3 propuestas concretas y accionables para subir el humor y el juego -no notas de tono generales-. Cada una tiene que ser algo que el jugador HACE o VE en esta habitación, con el objeto exacto de la escena con el que ocurre. Priorizá reactividad: qué pasa si el jugador intenta lo obvio y falla.

Sé duro. Si algo está bien resuelto decilo en una línea y seguí. No me des un resumen del documento.

## Respuesta

Acá tenés mi evaluación de la Morgue del Penna. Voy directo a los bifes.

---

### 1) SECUENCIA Y CANDADOS
El flujo general tiene sentido (`Leer planilla` $\rightarrow$ `Cambiar etiqueta` $\rightarrow$ `Zapatos`), pero la cadena se rompe feo al final.

**La falla grave:** `pz_ponerse_frio` es 100% una adivinanza. **No hay ninguna pista visible ni motivación previa en la sala que le indique al jugador que tiene que enfriarse.** 
Nadie entra a tocarle la piel a un cadáver antes de subirlo a una ambulancia. Si el jugador deduce solo *"tengo que meterme en un cajón congelador para estar frío por si alguien me toca"*, es porque leyó el guion, no porque el juego se lo pidió. 

Si la única forma de enterarse es recostarse en la camilla, que vuelva el camillero, le toque el brazo, diga *"che, este está tibio"* y falle el intento, estás rompiendo la regla de no adivinanza: la pista llega **después** del fracaso.

---

### 2) CORTAR EL TÉRMICO
Imposible de deducir en pantalla sólo con lo que hay en la morgue. El jugador ve una caja eléctrica y una ventana con luz. Deducir que apagar la luz le va a provocar un colapso psicológico al camillero *por el silencio* requiere que el jugador ya sepa que la música no para hace diez años.

**Cómo plantarlo antes sin exposición de NPC:**
* **En el Bar 27:** Un cartel pegado al lado de la radio/equipo del bar: *"PROHIBIDO EL SILENCIO — RESOLUCIÓN MUNICIPAL N° 402"*, o la radio del bar junta tierra con un candado físico en la perilla de apagado.
* **En la Morgue:** Que el camillero tenga pegado en el vidrio de su oficina un sticker o fotocopia tipo *"10 AÑOS SIN SILENCIO — LA MÚSICA ES VIDA"*. O mejor: si el jugador interactúa con la caja de luz por primera vez y la toca, el camillero grita alarmado desde la oficina solo por el pestañeo de la luz: *"¡Ojo con tocar eso que se me apaga la FM!"*.

---

### 3) CONSISTENCIA / AGUJEROS DE FICCIÓN
Tenés tres cortocircuitos narrativos graves en este cuarto:

1. **El térmico vs. la gaveta (el peor):** `pz_el_silencio` exige cortar el térmico. Si cortás el térmico, la refrigeración **se apaga**. ¿Cómo demonios `pz_ponerse_frio` te enfría el cuerpo en una gaveta que acabás de desenchufar? Es una contradicción física ridícula en el mismo cuarto.
2. **Emergencia vs. Salida 8:10:** Si hay una "emergencia real por cuerpos descongelándose" al cortar el térmico, el camillero tendría que estar corriendo a salvar el depósito o llamando a mantenimiento, no cargando tranquilamente un traslado de rutina a las 8:10. 
3. **El traje roto y el disfraz:** Tocho arranca con un traje de oficina destruido. Si se pone los zapatos de un muerto pero se tapa con una sábana, el camillero tendría que ser ciego para no ver que abajo de la sábana hay un tipo vestidito de traje y no un cadáver en bolas o con bata de hospital.

---

### 4) DENSIDAD
**Saco o fusiono `pz_ponerse_frio`.** Sin dudarlo.

**Por qué este y no otro:**
* Te elimina de un plumazo el agujero de ficción del térmico apagado.
* Elimina el puzzle sin pista previa (adivinanza).
* Reduce la carga de 5 a 4 puzzles en la primera habitación jugable, aflojando la asfixia del arranque.
* `Leer planilla` te da el objetivo. `Cambiar etiqueta` y `Zapatos` son el disfraz lógico. `Cortar térmico` es la distracción para ejecutar la fuga. `Ponerse frío` es un paso burocrático de más que fatiga al jugador antes de salir a la carretera.

---

### 5) MÁS DIVERTIDA (Reactividad y Humor)

1. **Objeto: `camilla con sábana` (Intentar esconderse antes de sacar al camillero)**
   * *Acción:* El jugador usa la sábana para hacerse el muerto antes de cortar el térmico.
   * *Reacción:* El camillero entra tarareando, va a la camilla, le apila encima a Tocho tres carpetas pesadas y un portapapeles en el estómago como si fuera una mesa ratona, y se vuelve a su oficina. Tocho se tiene que bajar con las carpetas encima haciendo ruido.

2. **Objeto: `cuerpo de Juan Pérez` (Sacarle los zapatos por la fuerza)**
   * *Acción:* Usar `AGARRAR` en los zapatos de Juan Pérez apenas arranca la escena.
   * *Reacción:* El cadáver tiene rigor mortis clavado. Tocho tira de los zapatos, la pierna muerta cede como un resorte y le pega una patada en la canilla a Tocho (con sonido de dibujo animado). Tocho comenta: *"Aviso previo antes de desvestir a un colega, anotado"*.

3. **Objeto: `gavetas metálicas` (Probar el verbo `TOCAR` con la radio prendida)**
   * *Acción:* Usar `TOCAR` sobre las gavetas metálicas mientras el camillero todavía tiene la radio prendida en la oficina.
   * *Reacción:* Tocho marca un ritmo de batería en el metal. Desde la ventana ámbar, el camillero pega un grito: *"¡Che, los de la camilla, cállense que me tapan el solo de guitarra!"*. Le enseña el verbo `TOCAR` al jugador respondiendo al entorno.
