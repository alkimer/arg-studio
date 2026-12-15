# Cielo vivo — CasaPadresCristianFrente (2026-12-15)

Pedido del autor: que las nubes se muevan un poco y que algún pájaro lejano pase volando, medio al azar.

Sin scripts propios (sprites + Animator), mismo patrón que el cielo de la iglesia:

| Orden (Default) | Objeto (`Cielo vivo/…`) | Qué es |
|---|---|---|
| −9 | `Cielo base` | el fondo original completo, quieto |
| −8 | `Cielo pintado` | el cielo pintado (sin árboles, periódico) que corre a la izquierda; 150 s por vuelta; se funde hacia abajo |
| −7 | `Horizonte` | nubes naranjas del horizonte armadas con parches reales (ramas rellenadas por difusión), al 60 % sobre el horizonte quieto; 200 s |
| −6 | `Nubecitas horizonte` (4) | nubes chicas (2 gris pizarra con borde naranja, 2 anaranjadas) que cruzan el horizonte a 2–3 px/s por detrás de los árboles; bucle de 300 s |
| −5 / −4 | `Nubes altas` / `Nubes bajas` | vetas que pasan; 160 s / 95 s |
| −3 | `Pajaros` (10) | 4 pasadas en 97 s |
| −1 | `Copas` (7 piezas, una por árbol del fondo) | vaivén de 1–2 px con ráfagas suaves; bucle de 60 s; los troncos quedan quietos |
| 0 | `_SetGeometry/frente-casa-sin-camioneta-con-sombra` | **usa `frente_sin_cielo.png`**: el fondo sin cielo y sin las copas (las copas las ponen las piezas) |
| 5 | `Bichitos farol` (7) | puntitos de luz cálida de 3 px que revolotean alrededor del farol de la entrada; 30 s |

- La cámara ve solo y≈70–880 del fondo; el cielo abierto está casi todo en y 72–115, por eso los pájaros vuelan ahí.
- Para volver al fondo original: poner de nuevo `frente-casa-sin-camioneta-con-sombra.png` en el fondo y borrar `Cielo vivo`.
- Regenerar / ajustar: `python3 scripts/unity_eval/casa_padres_cielo_gen.py` (máscara, nubes, pájaros, lista `pasadas`) y correr `scripts/unity_eval/casa_padres_cielo.cs` con unity-cli. Idempotente.
- Vista previa: `vista_previa_cielo_vivo.mp4` (97 s, render desde Unity).

- 2026-12-15 (2.ª vuelta): el autor no veía moverse las nubes (las vetas solas eran demasiado tenues sobre el cielo quieto) → se agregó `Cielo pintado` y se aceleraron las vetas.
- 2026-12-15 (3.ª vuelta): horizonte que corre, vaivén de los árboles del fondo y bichitos en el farol de la entrada.
- 2026-12-15 (4.ª vuelta): manchas negras que corrían con el cielo en el borde de arriba (hojas y bordes de la casa que la máscara tomaba por cielo) → la placa usa solo píxeles de cielo limpios (sin oscuros ni naranja, máscara achicada 2 px) y rellena por difusión. Se agregaron las nubecitas del horizonte.
