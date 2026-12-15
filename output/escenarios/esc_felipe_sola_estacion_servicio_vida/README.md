# Vida en la estación (EstacionFelipeSola) — 2026-12-15

Pedido del autor: (1) farol de pared y (3) tubo fluorescente con variaciones de brillo; (2) algo que se mueva, muy sutil, atrás de la ventana del kiosco.

Sin scripts propios: sprites recortados del fondo + Animator (patrón del cielo de la iglesia).

| Zona | Objeto en Unity | Qué hace | Bucle |
|---|---|---|---|
| 1 Farol | `_Lights/Luces_Personajes/Farol pared` (Animator) + hijos `Farol brillo` / `Farol baja` | respira ±10 % y titila 3 veces por vuelta; la Light2D sigue la curva (la luz sobre Cristian también cambia) | 23 s |
| 3 Tubo | `Tubo surtidores` (Animator) + `Tubo brillo` / `Tubo baja` | zumbido parejo; a los 9 s se corta y rearranca como un fluorescente viejo, y 2 parpadeos cortos más | 19 s |
| 2 Ventana | `Presencia ventana` (raíz, Animator, dentro de `Mascara vidrio ventana`) | sombra difusa de alguien que entra por la derecha, se queda, se corre y sale por la izquierda; después una pasada rápida más tenue | 41 s |

- Durante `Telefono: suena` la presencia se esconde mientras cruza la silueta del chofer (acciones 18 y 22), para que no haya dos figuras.
- Assets: `Assets/ARG2026/Efectos/EstacionFelipeSola/vida_*` (png, anim, controller).
- Regenerar: `python3 scripts/unity_eval/estacion_vida_gen.py` (sprites + `estacion_vida.cs` desde el `.tpl`) y correr el `.cs` con unity-cli. Es idempotente.
- Ajustes rápidos: intensidad de cada efecto = amplitudes en el `.tpl` (`curva(FAROL, 1, 0.55f…)` etc.); recorrido y opacidad de la presencia = lista `P` en `presencia()` del generador.
- Vista previa: `vista_previa_vida_estacion.mp4` (41 s, render desde Unity).
