# Morgue: la charla con el chofer por el intercomunicador — propuesta 🟡

> 🟡 **PROPUESTA, no canon.** Pedido del autor (2026-10-29). El texto está implementado en Unity para
> probarlo jugando, pero no entra a `entidades.json` ni al walkthrough hasta que el autor lo apruebe.
>
> **Qué cambia respecto de `gdd/walkthroughs/morgue_v4.md`:** el chofer explica la placa **por el
> intercomunicador**, desde afuera, en vez de en persona en el playón. La placa de peso es **la plataforma**
> junto al portón, y el aviso es **el detector de carga**: la caja con la luz roja que se pone en verde.
> Cuando está en verde el chofer abre el portón, se lleva la camilla y no ve a nadie.

## Lo que respeta del canon

- 📗 `npc_chofer_ambulancia`: no lleva pasajeros (reglamento, seguro); está **peleado con el camillero**; el
  smartwatch le avisa; no le mira la cara a nadie.
- 📗 El camillero: **existe solo en boca del chofer** (no es personaje: se borró del registro el 2026-11-03). Acá está encerrado en el baño fumando.
- 🟢 **El destino es López Lecube** (el autor, 2026-10-27), con **Juan Pérez**.
- 📗 Tocho en la morgue habla en **registro oficinista**: de usted, con muletillas ("en principio", "a
  título informativo"). El chofer es el ácido; Cristian es el cortés que pregunta lo que no debe.

## Cómo se juega

1. **Usar** el intercomunicador: primer plano con dos botones.
2. **Botón azul (READY):** no se usa todavía. Cristian: *"¿READY? Yo nunca estuve ready para nada. Mejor
   no lo toco."* — un guiño al defecto de Tocho (nunca subió a tocar).
3. **Botón amarillo (HABLAR):** zumbido de línea abierta y arranca la charla.
4. Cuando el chofer explica el sistema (opción **"¿Cómo que no ve nunca a nadie?"**), se habilita
   **Arrastrar** en la camilla derecha.
5. **Arrastrar** la camilla: Cristian la lleva hasta la plataforma. El detector se pone **verde** con un
   ruido de activación.

## El diálogo

### Apertura (la primera vez)

> **CHOFER:** ¿Qué querés ahora, fumanchero? Si es por el ambientador de pino de la ambulancia, ya te
> dije: era decorativo. No se fuma.
> **CRISTIAN:** Eh… buenas. No, en principio no soy el que fuma.
> **CHOFER:** ¿Y quién sos? El camillero habla como si tuviera algodón en la boca. Vos hablás como si
> tuvieras una planilla de Excel.

### Apertura (las siguientes)

> **CHOFER:** ¿Otra vez vos? Mirá que esto es un intercomunicador, no una línea de autoayuda.

### Opciones

**1 · "¿Con quién tengo el gusto?"** *(se va al elegirla)*
> **CHOFER:** Con el chofer de la ambulancia. Treinta años al volante, cero quejas de los pasajeros.
> **CRISTIAN:** Eso habla muy bien de usted.
> **CHOFER:** Habla muy bien de los pasajeros. Están todos muertos.

**2 · "Me parece que estoy perdido."** *(se va al elegirla; abre las opciones 3 a 6)*
> **CRISTIAN:** Mire, le soy sincero: me parece que estoy perdido. Me desperté acá abajo y no sé muy bien
> cómo se sale.
> **CHOFER:** ¿Perdido? ¿En la morgue? Flaco, acá abajo el que se perdió ya lo encontraron.
> **CHOFER:** La salida es por la oficina de la izquierda. Pasás la puerta y subís.
> **CRISTIAN:** La puerta de la izquierda está cerrada con llave.
> **CHOFER:** Obvio. La llave la tiene el camillero. Y el camillero debe estar encerrado en el baño,
> fumándose hasta las cortinas.
> **CHOFER:** Sale cuando se le termina el porro o el turno. Lo que pase primero. Spoiler: ninguno de los
> dos.

**3 · "¿Y usted adónde va?"** *(se va al elegirla)*
> **CHOFER:** ¿Y yo qué sé? Eso está en la planilla. Me entero cuando paso a buscar el cuerpo.

*2026-11-12 (autor): el chofer no dice el destino ni el nombre del cuerpo. López Lecube lo descubre Cristian
leyendo la planilla (`pz_leer_la_planilla`); si lo dice el chofer, la planilla pierde su razón de ser. Versión
anterior: "A López Lecube. Llevo a Juan Pérez, el de la camilla de al lado." + "¿Al lado de qué?" / "Al lado de
donde sea que estés vos. Yo no veo nada. No veo nunca a nadie. Es el sistema."*

**4 · "¿No me podría llevar?"** *(queda; la segunda vez escala)*
> **CRISTIAN:** ¿Y no me podría llevar? Aunque sea hasta la ruta. Yo, en principio, no molesto.
> **CHOFER:** No. Yo llevo muertos. Exclusivamente. Es el reglamento, es el seguro y es mi salud mental.
> **CHOFER:** Los vivos hablan. Piden música. Quieren parar a hacer pis en cada estación de servicio.
> **CRISTIAN:** ¿Y si le digo que técnicamente estuve muerto?
> **CHOFER:** Técnicamente yo estuve casado. Tampoco cuenta.

*La segunda vez y las siguientes:*
> **CRISTIAN:** Le vuelvo a preguntar, a título informativo nomás… ¿me lleva?
> **CHOFER:** Y yo te vuelvo a contestar, a título de NO.

**5 · "¿Cómo que no ve nunca a nadie?"** *(se va al elegirla; **habilita Arrastrar en la camilla**)*
> **CHOFER:** Con el camillero estamos peleados. Desde el asado de fin de año. No preguntes.
> **CHOFER:** Así que armé un sistema. Él deja la camilla arriba de la plataforma, la que está al lado del
> portón.
> **CHOFER:** El detector de carga, la caja de la luz roja, siente el peso y se pone en verde. Me vibra el
> reloj.
> **CHOFER:** Yo abro el portón, me llevo la camilla adonde corresponde, y no nos vemos la cara. Ni él a mí
> ni yo a él.
> **CRISTIAN:** Muy… eficiente. ¿Y si la camilla la pusiera ahí alguien que no es el camillero?
> **CHOFER:** El detector no pregunta quién la puso. Por eso lo quiero más que a mi familia.

**6 · "¿Por qué le dice fumanchero?"** *(se va al elegirla)*
> **CHOFER:** Porque se fumó el ambientador de pino de la ambulancia. Dijo que era orgánico.
> **CHOFER:** Después se fumó el manual del desfibrilador. Dijo que tenía buena data.
> **CRISTIAN:** ¿Y qué tal pegaba?
> **CHOFER:** Según él, se le reinició el corazón.

**7 · "¿Usted escucha esta radio?"** *(se va al elegirla)*
> **CRISTIAN:** Disculpe la pregunta: ¿usted escucha esta radio? La que suena acá abajo.
> **CHOFER:** La que suena en todos lados. La elige el algoritmo, así que debe estar bien.
> **CRISTIAN:** Suena como un jingle de seguros cantado por una tostadora.
> **CHOFER:** Ahora que lo decís… antes había otra cosa. Con guitarras. Gente transpirada. No me acuerdo
> bien.
> **CHOFER:** Debe ser la edad.

**8 · "Bueno, lo dejo trabajar."** *(cierra la charla)*
> **CRISTIAN:** Bueno, no le quito más tiempo. Lo dejo trabajar.
> **CHOFER:** No me dejás trabajar: me dejás esperando, que es distinto. Cuando se ponga verde la luz, voy.

## Abierto

1. 🟡 **El camillero sigue sin nombre** (canon): el chofer le dice *fumanchero*.
2. 🟡 **La opción 7** planta el tema central —la música desapareció y nadie se acuerda bien— en boca de
   alguien que no sabe lo que perdió. Si es demasiado temprano, se saca sin tocar el puzzle.
3. 🟡 **Qué pasa después de la luz verde** (apretar HABLAR de nuevo, esconderse en la camilla, el chofer
   abre el portón) queda para el próximo pedido.
