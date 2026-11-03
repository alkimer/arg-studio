# Intro versión 2: placas sobre el reggaetón de Kelin Duma

| | |
|---|---|
| **Estado** | 🟡 **propuesto** |
| **Fecha** | 2026-11-02 |
| **Pedido del autor** | En `INTRO PARTE 1.blend`, la intro duplicada como "versión 2" (la versión 1 queda como estaba). Repensar el texto de inicio para que suene de fondo un reggaetón, la música de plástico de Kelin Duma: pegadizo, hueco, que repita siempre lo mismo. Se corta en seco en "Today, he's going to die." y arranca "Del olvido" de Guasones. El reggaetón se genera con Suno. |

## Prompt para Suno

**Style of Music:**

```
reggaeton, dembow beat, 94 bpm, glossy commercial radio production, heavy autotune male vocal, one simple looping synth pluck, booming 808, the same four chords over and over, extremely catchy shallow hook, repetitive, no melody development, no solos, polished and soulless, Spanglish
```

**Exclude Styles:** `rock, electric guitar, live drums, acoustic, jazz, orchestral, emotional ballad`

**Lyrics:**

```
[Intro]
(Kelin Duma!)
Eh, eh, eh
Yeah, yeah, yeah

[Chorus]
Baby, baby, dale, dale
Baby, baby, dale, dale
Tú y yo, yo y tú
Baby, baby, dale, dale

[Verse]
Like, like, like
Share, share, share
Baby, baby, everywhere
Like, like, like
Share, share, share
Baby, baby, everywhere

[Chorus]
Baby, baby, dale, dale
Baby, baby, dale, dale
Tú y yo, yo y tú
Baby, baby, dale, dale

[Bridge]
Kelin Duma, Kelin Duma
(Uh, uh) Kelin Duma

[Chorus]
Baby, baby, dale, dale
Baby, baby, dale, dale
Tú y yo, yo y tú
Baby, baby, dale, dale
```

Sin nombres de artistas en el estilo (Suno los bloquea, y la canción tiene que ser propia, sin samplear ni
copiar ninguna melodía existente).

## Placas v2 (inglés americano)

| # | Placa | Sobre la música |
|---|---|---|
| 1 | "This is music now." | arranca el tag "Kelin Duma!" |
| 2 | "It plays on every radio, every phone, every store. 24 hours a day." | estribillo |
| 3 | **KELIN DUMA** (glitch) | el beat del "Kelin Duma" |
| 4 | "Rock and roll. Punk. Tango. Grunge. All gone after the Event." | |
| 5 | "Almost everyone forgot they ever existed." | |
| 6 | "The Art Police make sure nobody remembers, seizing and destroying every guitar, piano and record." | |
| 7 | "Cristian used to sing in a rock band." + "He forgot that too." (entra en el golpe del último "Ke-lin Du-ma") | |
| 8 | "But today, he's going to die…" + "…and remember." (1,2 s después) | **el reggaetón se corta en seco** → silencio → "Del olvido" |

"Every morning at 7:30, he wakes up to this." se sacó (2026-11-02, autor): duraba mucho en pantalla.

Cambios contra la versión 1:
- La primera placa es un chiste sobre lo que está sonando, en vez de explicar.
- "No harmony, no melody, no poetry" sale, porque ahora se oye.
- "The only voice left in the world" pasa a la placa 2, en concreto.

## Montado (2026-11-02)

En `INTRO VERSION 2.blend` con `output/cinematicas/placas_v2_kelin_blender.py`. La canción es
`intro_media/intro-kelin-duma.mp3` (Suno, 96,8 bpm) desde el cuadro 0. Desde los 24,7 s va bajando hasta el silencio total a los 32 s (2026-11-02, autor; antes se cortaba en seco a los 30,83 s,
a mitad de "Ke-lin Du—"). "But today, he's going to die… …and remember." queda 4 s en silencio y Guasones entra a los 35 s.
El resto del montaje se corrió 36 cuadros. Export de prueba: `~/Downloads/ARG intro v2_EN_1min.mp4`.
Las placas en castellano de la versión 2 todavía no están.
