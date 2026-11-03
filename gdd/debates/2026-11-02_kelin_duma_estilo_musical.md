# Estilo musical de Kelin Duma y la canción "Intro"

| | |
|---|---|
| **Estado** | 🟡 **propuesto** |
| **Fecha** | 2026-11-02 |
| **Pedido del autor** | Kelin Duma va a tener varias canciones a lo largo del juego, generadas con IA (Suno). Definir un estilo musical coherente para todas: reggaetón o pop malo, en el registro de Bad Bunny y Madonna. La primera es "Intro", la del video de la intro (versión 2): pegadiza, hueca, grasa, berreta. |
| **Relacionado** | `gdd/personajes/npc_kelin_duma.md` · `gdd/debates/2026-11-02_intro_v2_reggaeton.md` |

## La regla de fondo

En la ficción, las canciones de Kelin las compone **el modelo de IA de la deep web**, no él
(`npc_kelin_duma.md` sección 4). Por eso el chiste del estilo es que **todas son la misma canción**:
mismo loop de acordes, mismo tag, las mismas cinco palabras en otro orden. El jugador lo tiene que
notar a la tercera canción sin que nadie lo diga.

El blanco es **el arribismo y la música hecha en serie**, no el reggaetón ni el pop como géneros
(`npc_kelin_duma.md` sección 9). Las referencias (Bad Bunny, Madonna, Lali) son de registro y **no
se nombran nunca en Suno**: no copiamos melodías, voces ni letras de nadie.

## Biblia de estilo (vale para todas las canciones)

| | |
|---|---|
| **Dos modos** | **Reggaetón-pop** (dembow, 92-100 bpm) y **dance-pop de estadio** (118-124 bpm, four on the floor). Nada más. |
| **Armonía** | El mismo loop de cuatro acordes en menor (i-VI-III-VII, por ejemplo La menor, Fa, Do, Sol) en **todas** las canciones. Nunca modula, nunca hay puente armónico. |
| **Voz** | Masculina, con autotune exagerado, susurrada y "sexy" en las estrofas, gritada en el estribillo. Siempre con una segunda voz robótica que dobla las últimas palabras. |
| **Firma** | Todas empiezan con el tag susurrado y con eco: **"¡Ke-lin Du-ma!"**. Puede volver a aparecer en el medio. |
| **Letra** | Spanglish. Frases de 2 a 5 palabras repetidas. Vocabulario de app y de boliche: *baby, dale, like, share, everywhere, tú y yo, fuego, VIP, toda la noche*. Kelin habla de sí mismo en tercera persona. **Cero contenido**: nunca cuenta una historia ni dice algo triste. |
| **Producción** | Brillante, comprimida, sin aire: 808 enorme, pluck de sintetizador, palmas, risers y un drop. Suena a publicidad de gaseosa. |
| **Prohibido** | Guitarras, batería tocada, solos, instrumentos acústicos, melancolía, cambios de tono, letras con sentido. Lo que tiene alma es la música que se perdió. |

**Estilo base de Suno** (se pega en todas, y se le agrega la parte variable de cada canción):

```
glossy commercial pop production, heavy autotune male vocal, robotic double vocal on line endings, whispered producer tag, same four minor chords looping, one simple synth pluck, booming 808, claps, risers, extremely catchy shallow hook, repetitive, no melody development, no solos, polished and soulless, Spanglish
```

**Exclude Styles** (en todas): `rock, electric guitar, live drums, acoustic, jazz, orchestral, folk, emotional ballad, key change`

## Canción 1: "Intro"

Va de fondo de las placas de la versión 2 de la intro y **se corta en seco** cuando aparece "Today,
he's going to die.". Modo reggaetón a **96 bpm: un compás dura 2,5 s, y 14 compases son 35 s
justos**.

### Cuánto dura y qué pasa en cada segundo

| Seg. | Compás | Canta | Placa en pantalla |
|---|---|---|---|
| 0,0-2,5 | 1 | *(susurro con eco)* "¡Ke-lin Du-ma!" | 1 · "This is music now." (0,5-4,8) |
| 2,5-5,0 | 2 | "Eh, eh, eh… yeah, yeah, yeah" | |
| 5,0-7,5 | 3 | "Baby, baby, dale, dale" | 2 · "It plays on every radio, every phone, every store. 24 hours a day." (5,0-9,8) |
| 7,5-10,0 | 4 | "Baby, baby, dale, dale" | |
| 10,0-12,5 | 5 | "Ke-lin Du-ma, Ke-lin Du-ma" | 3 · **KELIN DUMA** con glitch (10,0-12,4) |
| 12,5-15,0 | 6 | "Like, like, like" | 4 · "Rock and roll. / Punk. / Tango. / Grunge. / All gone after the Event." **Una palabra por tiempo** (12,5 · 13,1 · 13,8 · 14,4 · 15,0) |
| 15,0-17,5 | 7 | "Share, share, share" | |
| 17,5-20,0 | 8 | "Tú y yo, yo y tú" | 5 · "Almost everyone forgot they ever existed." (17,5-19,9) |
| 20,0-22,5 | 9 | "Baby, baby, everywhere" | 6 · "The Art Police make sure nobody remembers, seizing and destroying every guitar, piano and record." (20,0-24,9) |
| 22,5-25,0 | 10 | "Like, like, like… share, share, share" | |
| 25,0-27,5 | 11 | "Baby, baby, dale, dale" | 7 · "Cristian used to sing in a rock band. He forgot too." (25,0-29,9) |
| 27,5-30,0 | 12 | "Baby, baby, dale, dale" | |
| 30,0-32,5 | 13 | "Tú y yo, yo y tú" | 8 · "Every morning at 7:30, he wakes up to this." (30,0-34,9) |
| 32,5-35,0 | 14 | "Ke-lin Du-ma… Ke-lin Du—" | |
| **35,0** | — | **corte en seco, a mitad del nombre** | 9 · **"Today, he's going to die."** en silencio (35,0-38,0) |
| 38,0 | — | entra "Del olvido" de Guasones | #SAVETHEMUSIC |

El corte cae en "Du—": a Kelin le cortan el nombre en la cara. Las placas cambian siempre en el
primer tiempo de un compás.

📌 **Suno no respeta segundos.** Va a devolver un tema de 2-3 minutos. La estructura de la letra está
pensada para que tenga todas las piezas (tag, estribillo, "Kelin Duma", like/share, tú y yo); en
Blender elijo las tomas, las ajusto al compás y armo estos 35 s exactos.

### Prompt para Suno

**Title:** `Intro`

**Style of Music:**

```
reggaeton, dembow beat, 96 bpm, glossy commercial pop production, heavy autotune male vocal, robotic double vocal on line endings, whispered producer tag with echo, same four minor chords looping, one simple synth pluck, booming 808, claps, extremely catchy shallow hook, repetitive, no melody development, no solos, polished and soulless, Spanglish
```

**Exclude Styles:** `rock, electric guitar, live drums, acoustic, jazz, orchestral, folk, emotional ballad, key change`

**Lyrics:**

```
[Intro: whispered producer tag, echo]
¡Ke-lin Du-ma!
Eh, eh, eh… yeah, yeah, yeah

[Chorus]
Baby, baby, dale, dale
Baby, baby, dale, dale
Ke-lin Du-ma, Ke-lin Du-ma
Baby, baby, dale, dale

[Verse]
Like, like, like
Share, share, share
Tú y yo, yo y tú
Baby, baby, everywhere
Like, like, like
Share, share, share
Tú y yo, yo y tú
Baby, baby, everywhere

[Chorus]
Baby, baby, dale, dale
Baby, baby, dale, dale
Ke-lin Du-ma, Ke-lin Du-ma
Baby, baby, dale, dale

[Bridge: robotic voice]
Kelin Duma no compite
Kelin Duma es la lista

[Chorus]
Baby, baby, dale, dale
Baby, baby, dale, dale
Ke-lin Du-ma, Ke-lin Du-ma
Baby, baby, dale, dale

[Outro: whispered]
¡Ke-lin Du-ma!
```

El puente usa la línea de muestra de `npc_kelin_duma.md` sección 3 ("Kelin Duma no compite. Kelin
Duma **es** la lista."). No entra en los 35 s de la intro, pero deja el tema completo para usar en
el juego (la TV, la radio, garchify).
