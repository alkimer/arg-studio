# Flow · Intercomunicador, toma 1 (v02, 21/12/2026)

Dos clips, uno por persona que habla. Los dos arrancan del **mismo cuadro entero** (`1-cuadro-inicial-*.png`, la v08 aprobada).
Claude Code toma la mitad izquierda del clip de Cristian y la derecha del clip del chofer, las une por la pared y pone el sonido.

| Clip | Imagen inicial | Pedido | Qué tiene que pasar |
|------|----------------|--------|---------------------|
| Cristian | `1-cuadro-inicial-grande-2720x1530.png` | `2-clip-cristian.txt` | escucha ~4 s con la boca cerrada, después contesta |
| Chofer | la misma | `3-clip-chofer.txt` | habla de entrada, después baja la vista y espera |

- Formato 16:9, 8 s, modo de video desde un cuadro inicial (Frames to Video).
- Si ese modo no acepta las etiquetas `@Cristian` / `@Driver`, borrá la `@` y dejá el nombre: la descripción de izquierda y derecha alcanza.
- Generá 2 a 4 versiones de cada uno y elegí la mejor por la boca de quien habla y la quietud del otro.
- Lo que no importa: que el que calla se mueva un poco o que se le escape una palabra, porque de ese lado no se usa.
- Lo que sí importa: cámara quieta, que la pared y el intercomunicador no se deformen y que el dibujo siga igual.
- Las voces de Flow se pasan después al timbre aprobado (Cristian con Seed-VC; el chofer con el filtro de intercomunicador), sin tocar la boca.
