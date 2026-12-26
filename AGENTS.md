# Instrucciones para cualquier IA que trabaje en este repo

Este proyecto (La Babosa: save the music) lo trabajan varias IA. Las reglas están en **`CLAUDE.md`**: leelo
entero antes de tocar nada. Lo mínimo:

1. **La biblia es `gdd/historia_macro.md`.** Si algo no está ahí, no es canon.
2. **Si dos fuentes chocan, manda Unity** (leído en `gdd/DIALOGOS.md`, que se genera desde las
   escenas), después `historia_macro.md`, después el paso a paso del tramo. `gdd/ideas/`,
   `gdd/debates/`, `gdd/opiniones/` y los walkthroughs marcados ⚫ SUPERADO son historial.
3. **`gdd/terminos_vetados.json`** lista lo que el autor sacó del juego (YPF, Charly García, la barra
   de 9 verbos…). No lo vuelvas a usar.
4. **Nada entra al canon sin aprobación explícita del autor.** Tus propuestas van a `gdd/opiniones/`
   o `gdd/debates/`, marcadas 🟡.
5. **Después de tocar `gdd/`, corré `python3 scripts/validar.py`** y no dejes avisos nuevos.
6. Si encontrás una contradicción, **avisala**; no elijas un lado por tu cuenta.
7. **Intros:** hay varias en paralelo (V2, social media…). Antes de tocar una, leé
   `output/intros/README.md` y buscala en `output/intros/intros.json` (`python3 scripts/intro.py info "<nombre>"`):
   ahí están su .blend vigente, sus docs y su carpeta de exports. No mezcles archivos entre intros.
