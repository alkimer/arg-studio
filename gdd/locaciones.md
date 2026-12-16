# Locaciones reales — catálogo y restricción

> **Restricción dura del proyecto.** El juego se ambienta en **Bahía Blanca y su zona de
> influencia** (provincia de Buenos Aires). Antes de inventar cualquier escenario hay que
> **buscar primero en este catálogo** y forzar el encaje si es razonable.
>
> Solo se inventa una locación cuando ninguna de estas sirve — y entonces **hay que decirlo
> explícitamente**, no colarla en silencio. El juego transcurre en **Argentina**, en esta geografía real, con los
> nombres que haga falta cambiar o no. *(Ya no existe "Peronia" como país ficticio: decisión del
> autor, 2026-10-07.)*

**Por qué:** son los lugares del autor. Un juego que retrata sitios que existen y que alguien
conoce de memoria tiene una textura que no se consigue inventando, y es lo que va a distinguir
a este proyecto de una aventura genérica.

## Catálogo

Los `id` son los que usarán Adventure Creator y los agentes de arte. `snake_case`, sin acentos.

### Bahía Blanca (ciudad)

| id | Lugar | Qué es | Candidato a |
|----|-------|--------|-------------|
| `esc_hospital_penna` | **Hospital Penna** | Hospital público de Bahía Blanca | 🟡 **La escena 1**: terapia intensiva donde despierta Tocho tras la reanimación, (⚫ antes también era donde trabajaba Maira de enfermera; Maira se descartó el 2026-11-14). Encaje directo con el material |
| `esc_teatro_municipal` | **Teatro Municipal** | Teatro de la ciudad | 🟡 Sala de recital · rescate de un miembro que hoy trabaja ahí · o el escenario del debut de Kelin |
| `esc_uns` | **Universidad Nacional del Sur** | Universidad de Bahía Blanca | ⚫ ~~Rescate del bajista programador~~ (el bajista pasó a ser Axel, 2026-11-14) · o donde se consigue el equipo técnico para intervenir la emisión |
| 🔴 | *(calle a definir por el autor)* | Calle del accidente del piano. **No hace falta que sea empinada** | 🟢 El piano **cae** desde un piso alto mientras la policía lo baja con grúa o aparejo. Sirve cualquier calle con un edificio de varias plantas |

### Zona de influencia

| id | Lugar | Qué es | Candidato a |
|----|-------|--------|-------------|
| `esc_la_tapera` | **La tapera** — cerca de **Pelicurá** | Lugar real donde todavía sobreviven discos de rock, instrumentos y revistas | 🟢 **El escondite de Palito.** Coincidencia total: el material ya llamaba "la tapera" al escondite, y el lugar existe y es exactamente eso |
| `esc_iglesia_lopez_lecube` | **Iglesia de López Lecube** | Iglesia icónica, erguida en medio de la nada, imponente | 🟡 **La puerta al BAR 27** — ver sección Hallazgos |
| `esc_la_sede` | **La Sede** — **Felipe Solá** | Club del pueblo: fichines, pooles, y a veces tocaba alguien | 🟢 *(R7)* Ahí está **`npc_el_cabeza`**, dueño y barman, la memoria del pueblo: es el que manda a Tocho al cementerio. 🟡 Candidata a **estudio de grabación** de LA CANCIÓN. 🟡 Tiene un **tablado al fondo** que El Cabeza usa para apilar sillas, sin saber para qué es |
| `esc_casa_infancia` | **Antigua casa del autor** — **Felipe Solá** | La casa donde nació el autor | 🟡 La vieja habitación en casa de los padres: la ropa, la guitarra, las letras, las direcciones. Aunque sea al pasar |
| `esc_sierra_ventana` | **Sierra de la Ventana** | Zona turística de sierras | 📗 Un **show chico de Kelin que no se transmite**, ensayo general de su debut mundial (que sale días después desde IMPACTO FM): La Babosa sube en su lugar y graba LA CANCIÓN (autor, 2026-12-16). ~~🟡 Sede del debut mundial~~ |
| `esc_casa_jim_exterior` | **Lo de Jim — exterior** — **Felipe Solá** | Frente y vereda de la casa, con el teléfono público | 🟢 Acceso al pasillo por la reja lateral abierta |
| `esc_pasillo_casa_jim` | **Lo de Jim — pasillo** — **Felipe Solá** | Pasillo detrás de la reja, con dos sillas y una mesa de carrete de madera (arte viejo) | 🟢 por ahora sin función: 📗 desde 2026-11-27 Jim y Frames toman mate **adentro de la casa**, en una mesa de madera con una pata corta (ya no hay mesa de carrete) |
| `esc_impacto_fm` | **IMPACTO FM** — **Felipe Solá** | Radio local | 🟢 **Decidido por el autor: es RADIO 1**, la radio maldita que emite las ondas de la amnesia. Aquí está el modelo de IA / Amnesia Soundwave |
| `esc_cementerio_felipe_sola` | **Cementerio de Felipe Solá** | Cementerio del pueblo | 🟢 **Decidido por el autor (R6):** aquí está la **lápida de Axel Kirchof**. Tocho la encuentra; ya lo creía muerto desde antes del Evento (autor, 2026-12-16). La tumba es **falsa**: Axel se borró a sí mismo con su propia máquina |

## Hallazgos al cruzar el catálogo con el guion

**1. El mapa deja de ser urbano y pasa a ser regional.** El material dice que al salir del
hospital *"se muestra el mapa de la ciudad"*. Pero si la casa de la infancia y la radio están en
Felipe Solá, y la tapera cerca de Pelicurá, el mapa del juego es **Bahía Blanca más su zona de
influencia**. Es mejor así: le da variedad visual real —ciudad, pueblo, campo, sierra, una
iglesia sola en la nada— en vez de tres barrios que se parecen.

**2. La iglesia de López Lecube resuelve una contradicción abierta.** `idea_v04.md` tiene sin
resolver **cómo se viaja al BAR 27 en cada visita**: el material solo propone un alucinógeno,
que repetido cada capítulo tiene coste de tono y de clasificación por edad. Una iglesia
imponente sola en medio del campo es una puerta al más allá que no necesita justificarse: se
explica sola en un plano general, es reutilizable, y visualmente vale por diez escenarios.

**3. La radio en Felipe Solá carga el final de significado.** La antena que le borró la memoria
al mundo está **en el pueblo donde nació el protagonista**. Empieza y termina en el mismo sitio,
y no hay que escribir ni una línea para que eso signifique algo.

**3 bis. Y el cementerio lo redobla (R6–R7).** La **lápida falsa de Axel** está en el cementerio del
mismo pueblo — y ahora con motivo: **Axel también nació en Felipe Solá** (R7), igual que Tocho.

Felipe Solá concentra **cuatro cosas** y ninguna es casualidad:

| Locación | Qué significa |
|----------|---------------|
| `esc_casa_infancia` | Donde Tocho vivió hasta los 18 |
| `esc_la_sede` | 🟡 Donde los dos empezaron a tocar, de pibes |
| `esc_cementerio_felipe_sola` | La tumba falsa de Axel, en el pueblo donde le corresponde estar |
| `esc_impacto_fm` | La antena y el modelo. **La máquina más poderosa del mundo está en un caserío porque el dueño es de ahí** |

Los dos salieron del mismo pueblo de nada y uno decidió quedarse con la música del planeta
**desde la FM de su propio pueblo**. Eso no es una coincidencia de guion: es el tema del juego
puesto en un mapa. Y de paso es eficientísimo de producir — un solo kit de arte de pueblo para
cuatro escenarios.

🟡 **Nota de mundo:** la amnesia borró la música, no a la gente. En Felipe Solá alguien puede
acordarse del *"hijo de los Kirchof"* y de que murió, sin tener idea de que tocaba la guitarra.
Fuente de información y buen NPC.

⚫ *Superado el 2026-12-16: primero el show chico de la sierra, después la radio.*
**4. Sierra de la Ventana + IMPACTO FM dan un clímax de dos frentes.** El debut mundial de Kelin
en la sierra ante una multitud, la máquina en la radio del pueblo. La operación coral estilo Los
Simuladores reparte a los cinco entre los dos sitios: unos en el escenario, otros en la antena.

## Conflictos con el material — a resolver

- [x] ✅ **La cuesta del piano — resuelto.** `Inicio.pdf` tenía el piano **rodando cuesta abajo**,
      y Bahía Blanca es plana. Decisión del autor: **se cambia la intro, la calle no es
      empinada** — no afecta a la historia. El piano **cae** desde un piso alto mientras la
      policía lo baja con grúa o aparejo. Coincide con la decisión de R1 (*"le cae un piano en la
      cabeza"*) y conserva lo único que importaba: lo mata un **piano confiscado**, que es el
      tecnicismo del que depende la jurisdicción del BAR 27.
- [ ] **Kelin Duma vive en Miami** (`CHARACTERS.docx`) pero la máquina está en Felipe Solá.
      ¿Aparece solo al final, en persona, para el debut? ¿O está presente por holograma o por
      pantalla hasta el clímax?
- [ ] **Qué locación es cada uno de los 2 rescates (Frames y Jim, 2026-11-14; antes eran 3).** Hay tres candidatas urbanas (Teatro
      Municipal, UNS, y una tercera a definir) para tres miembros.
- [ ] **Nombres en el juego.** ¿Se conservan los nombres reales (Hospital Penna, IMPACTO FM) o
      se deforman? Afecta a carteles, prensa y arte.
- [ ] **Locaciones que faltan por cubrir:** la oficina de Tocho, su casa de adulto, el cielo de
      las muertes prematuras (que es ficticio y no sale de este catálogo).

## Escenarios que no son locaciones reales

No salen del catálogo de Bahía Blanca porque no existen en el mundo real, pero **están en el
registro** (`gdd/entidades.json`) y por tanto en `gdd/RELACIONES.md`:

| id | Qué es |
|----|--------|
| `esc_bar_27` | El bar de los muertos a los 27, en el más allá. Hub de 4 estados |
| `esc_calle_cielo` | Calle principal del cielo de las muertes prematuras |
| `esc_ambulancia` | Interior del traslado de óbitos |
| `esc_morgue_penna` | Morgue del Penna. Es un interior del hospital real, no una locación propia |
| `esc_playon_penna` | Playón de servicio del Penna (R21). Es un exterior del hospital real, no una locación propia |
| `esc_lopez_lecube` | El camino y la parada de combustible. La **iglesia** sí es locación real |

## Lugares nombrados que no son escenario

- **Darregueira** — pueblo pasando Felipe Solá. 📗 *(autor, 2026-11-14)* Es el destino del traslado del
  cuerpo de Juan Pérez en la planilla de la morgue. La ambulancia para a mitad de camino, en Felipe
  Solá, a cargar combustible y descansar. No se visita.

## Referencias visuales

Para que el arte se parezca a los lugares de verdad y no a una versión genérica, las fotos de
referencia van en:

```
docs/referencias/locaciones/<id>/
```

`agente-escenarios` debe **mirar esa carpeta antes de escribir un prompt** de un `esc_*` que
esté en este catálogo, y usar las fotos como `--sref` o como descripción de la arquitectura
real: la fachada, el material, la escala, el entorno. Si la carpeta está vacía, decirlo en vez
de inventar el lugar.
