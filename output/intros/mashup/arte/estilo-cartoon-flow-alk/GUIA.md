# Estilo «cartoon flow alk»

Nombre puesto por Marco el 20/12/2026. ✅ Marco aprobó el estilo con el despertar v03 (21/12/2026); ver «Aprobado por Marco». El resto es lectura de Claude Code.

Referencias en `referencias/`, elegidas por Marco. Ampliaciones en `ampliaciones.jpg`.

## Aprobado por Marco: lo que busca siempre (21/12/2026)

Ejemplos aprobados, para poner al lado antes de entregar: `../intercom-v02/duo-seedream-5-pro-v01.jpg` (la que más le gusta) y `../despertar-v01/despertar-seedream-5-pro-v03.jpg`. Rechazados, con el motivo: despertar v01 (saturado, turquesa, de dibujo animado: la guía de estilo fue el intercom v08) y despertar v02 (fiel al duo pero chata: sin luz cálida dura ni contorno).

**Lista antes de mostrarle una imagen.** Mirarla al lado de los dos aprobados y contestar cada punto:

1. **Luz cálida dura que entra de un lado** (sol bajo, durazno o crema), cortada en franjas o parches de borde neto, con sombras largas.
2. **Contra sombras frías** gris azuladas o verdosas. El contraste cálido contra frío es lo que más se nota.
3. **Contorno fino oscuro que recorta la figura**, sin ser un contorno parejo de historieta.
4. **Filo de luz roto** en pelo, oreja, nariz o mano.
5. **Proporciones creíbles, no caricatura.** Cara con planos y pocas líneas finas, barba corta, pelo oscuro en masa. Cristian con la cara de cine aprobada.
6. **Manchas planas y pincel seco** en ropa y telas; nada de pintura digital lisa ni desenfoque general.
7. **Fondo cargado y gastado** (cables, papeles, grietas, objetos) y figura tranquila.
8. **Paleta corta y apagada**, un solo acento de color. Ni neón ni todo gris.

Y los números mínimos: `/opt/anaconda3/bin/python3 scripts/medir_estilo_alk.py <imagen>` (luz clara, superficie clara, luz cálida, bordes). Los números solo avisan lo que falta; el parecido se juzga mirando.

**Cómo pedirlo (Seedream 5.0 Pro):** como guía de estilo, `duo-seedream-5-pro-v01.jpg` más dos referencias de `referencias/` (piano y bolsa); el cuadro original solo para la composición; la cara de cine solo para quién es. Prompt de partida: `../despertar-v01/prompt-seedream-5-pro-v03.txt`.

## De dónde sale

Los cuadros de partida son de Midjourney V8.2 con la imagen de estilo y el perfil de Marco (`output/cinematicas/cin_intro/panel-4-v2.png`, `panel-5-v2.png`, prompts en `output/cinematicas/cin_intro/storyboard/`). Flow solo los animó. El estilo nace en el cuadro quieto, no en el prompt del video.

## Va

1. **Manchas planas.** Cada cosa se arma con pocas manchas angulosas de color casi parejo, dos o tres valores por objeto.
2. **Negros que se comen la forma.** Traje, pelo y rincones se funden en una sola masa azul negra o verde negra, sin dibujo adentro.
3. **Una luz fuerte y clara.** Crema o durazno, muy clara, en parches grandes de borde cortado.
4. **Filo de luz roto.** Línea fina y brillante en pelo, hombro, nariz y mano, que aparece y se corta.
5. **Cara en sombra, con muy poco detalle.** Una mancha marrón cálida, ojos y boca apenas insinuados.
6. **Pelo en masa.** Silueta oscura con mechones sueltos solo en el borde.
7. **Pincel seco y rayones.** Bordes rasgados, tablas, grietas, trazos que se pasan de la forma.
8. **Líneas finas enredadas.** Cables, telarañas, hilos, papeles, escombros.
9. **Detalle en el fondo, calma en la figura.**
10. **Cámara con actitud.** Desde abajo, gran angular, horizonte torcido, nada derecho.
11. **Paleta corta.** Sombras gris azuladas o verdosas contra crema y ocre, con un solo acento rojo o naranja.

## No va

- Contorno parejo de historieta alrededor de todo.
- Pelo dibujado mechón por mechón.
- Pestañas, arrugas, poros, barba punto por punto, brillos en la piel.
- Piel con degradé suave o muchas manchitas.
- Grano de papel uniforme sobre toda la imagen.
- Escena toda oscura, sin una luz clara.
- Encuadre recto y simétrico, objetos limpios y nuevos.
- Animé, 3D, foto.

## Medido

| | Referencias | Dibujos del intercomunicador v01 |
|---|---|---|
| Luces más claras (percentil 95, de 0 a 100) | 76 a 87 | 34 a 35 |
| Superficie clara (más de 65) | 8 a 17 % | 0 % |
| Bordes duros | 7 a 12 % | 4 % |
| Zonas planas | 24 a 39 % | 14 a 18 % |

Las referencias son capturas comprimidas, así que los números orientan, no son exactos.

## Uso

- La hoja de Cristian aprobada sirve para la cara, no para el acabado. Tiene pelo mechón por mechón, barba punto por punto y grano de papel.
- Frases que aparecen en los prompts de origen: `Hand painted 2D game cinematic frame`, `muted gouache texture`, `soft outlines`, `long graphic shadows`, `low raking light`, `fisheye distortion`, `No straight lines`.
- Para animar en Flow: `Animate this exact painting. Keep the exact look of the start frame; never photoreal, never 3D.`
- Una sola persona que habla por clip.

## Sin Midjourney

Seedream 5.0 Pro (`bytedance/seedream-5-0-pro`, AI/ML API, unos USD 0,09 a 2720×1536) fue el más cercano de cuatro modelos probados el 20/12/2026. Sirven como referencia `panel-4-v2.png` y `panel-5-v2.png`. Con las hojas de personaje el pincel sale más liso. El tamaño va en `image_size` con `width` y `height`.

**Referencia generada que más le gustó a Marco (20/12/2026):** `output/intros/mashup/arte/intercom-v02/duo-seedream-5-pro-v01.jpg`. Vale por el estilo y las caras. La escena no, porque el lado del chofer parecía un pasillo interior.
