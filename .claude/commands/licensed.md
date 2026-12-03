---
description: Registrar un sonido, imagen, fuente o música bajada de internet (autor, licencia, atribución) para los créditos del juego, o listar lo registrado
argument-hint: [qué bajaste y de dónde (link), o vacío para listar / revisar]
allowed-tools: Bash(date:*), Bash(ls:*), Bash(find:*), Bash(shasum:*), Bash(python3:*), Read, Edit, Write, Grep, Glob, WebFetch, WebSearch, Agent
---

# /licensed — registro de licencias de assets de terceros

Registro: **`gdd/licencias.json`** (array `assets`). Es la lista que se usa al publicar el juego
para armar los créditos y cumplir las licencias. **Si no está acá, al publicar nos olvidamos.**

## Con argumentos → registrar

El autor dice: **$ARGUMENTS**

1. **Fecha real** con `date +%F`. Nunca inventada.
2. **Ir a la fuente.** Abrí el link (WebFetch, o el agente `web-fetch` si no tenés WebFetch) y leé
   de la página misma — no de memoria:
   - **título** del asset tal como figura en el sitio,
   - **autor** (nombre o usuario, y link a su perfil),
   - **licencia exacta** con su versión (`CC0`, `CC BY 4.0`, `CC BY-NC 3.0`, licencia propia del
     sitio como Pixabay License / Freesound / Unity Asset Store EULA, etc.) y link al texto,
   - **texto de atribución que pide el autor o el sitio**, si lo da (copialo literal).
   Si el autor no dio link, preguntá de dónde salió en una línea. Si la página no se puede leer
   (login, Cloudflare), decilo y pedile al autor que pegue autor y licencia; **no completes con
   suposiciones** — dejá el campo en `null` y `estado: "falta_dato"`.
3. **Archivo local.** Si el autor dice dónde lo guardó, anotá la ruta. Si no, buscalo en
   `~/Downloads` por nombre/fecha (`find ~/Downloads -newer … -iname …`) y en `ARG2026/Assets`.
   Anotá también `shasum -a 256` del archivo: así se lo reconoce aunque lo renombren.
4. **Evaluar la licencia para un juego que se vende** (el juego se publica comercialmente y se
   financia con fundraising). Poné `uso_comercial` y, si hace falta, una `alerta`:
   - **CC0 / dominio público** → ok, atribución no obligatoria (igual la ponemos en créditos).
   - **CC BY / BY-SA** → ok **con atribución obligatoria**. BY-SA: anotá que la obra derivada
     comparte licencia (afecta solo a ese asset modificado).
   - **NC (no comercial)** → 🔴 **no sirve para el juego que se vende.** Avisalo claro y sugerí
     buscar reemplazo; se registra igual con `estado: "reemplazar"`.
   - **ND (sin derivadas)** → 🟠 no se puede editar/recortar/remezclar; avisar si el plan es tocarlo.
   - **Licencia del sitio** (Pixabay, Freesound "Attribution", Asset Store, itch, Kenney, etc.) →
     resumí en una línea qué permite y qué exige.
   - **Música con derechos de un artista real** (temas de bandas): no es un asset "bajado con
     licencia libre"; registralo con `estado: "requiere_permiso"` y avisá que hace falta permiso
     del titular/sello.
   - **Generado por IA** (Higgsfield, ElevenLabs, Midjourney…): registrar herramienta, plan y los
     términos del plan sobre uso comercial (los planes free suelen no darlo).
5. **Escribir la entrada** al final de `assets` en `gdd/licencias.json`, con el siguiente id
   correlativo (`LIC-001`, `LIC-002`…). JSON válido, UTF-8, `ensure_ascii` falso:

   ```json
   {
     "id": "LIC-001",
     "fecha": "2026-12-03",
     "tipo": "sonido | imagen | musica | fuente | textura | modelo3d | video | otro",
     "titulo": "Door creak 03",
     "autor": "nombre_usuario",
     "autor_url": "https://…",
     "fuente": "Freesound",
     "url": "https://… (la página del asset, no el link de descarga)",
     "licencia": "CC BY 4.0",
     "licencia_url": "https://creativecommons.org/licenses/by/4.0/",
     "atribucion_obligatoria": true,
     "uso_comercial": true,
     "texto_creditos": "\"Door creak 03\" by nombre_usuario (freesound.org), CC BY 4.0",
     "archivo_original": "~/Downloads/…",
     "sha256": "…",
     "usado_en": ["ruta en ARG2026/Assets o escena/hotspot, si ya se sabe"],
     "modificado": false,
     "estado": "ok | falta_dato | reemplazar | requiere_permiso | descartado",
     "alerta": null,
     "nota": "lo que diga el autor: para qué lo bajó"
   }
   ```

   `texto_creditos` va listo para pegar en la pantalla de créditos: si el autor/sitio pidió un
   texto, ese; si no, `"Título" by Autor (sitio), Licencia`. En inglés, como el resto de los
   textos para afuera.
   Si el mismo asset ya está registrado (misma `url` o mismo `sha256`), **no dupliques**:
   actualizá `usado_en` / `archivo_original`.
6. **Validá** con `python3 -c "import json;json.load(open('gdd/licencias.json'))"`.
7. **Respondé corto**: id, título — autor — licencia, y la alerta si hay. Si estabas en otra
   cosa, seguí con ella.

Si el autor pasa **varios links de una**, registrá todos en la misma pasada y respondé con una
tabla de una línea por asset.

Si después se modifica el archivo (recorte, pitch, recolor), poné `modificado: true` y anotá qué
en `nota`: algunas licencias (CC BY) piden indicar que hubo cambios.

## Sin argumentos → listar y revisar

1. Leé `gdd/licencias.json`.
2. Mostrá una tabla: id · tipo · título · autor · licencia · estado.
3. Debajo, **lo que hay que resolver antes de publicar**: entradas con `estado` distinto de `ok`
   o `descartado`, alertas NC/ND, campos en `null`, y `usado_en` vacío (¿se usa o se puede borrar?).
4. Si el autor pide **"armá los créditos"**: generá el bloque de atribuciones (agrupado por tipo,
   en inglés, solo `estado: "ok"`) en `docs/CREDITOS_TERCEROS.md` para revisarlo. No lo metas en
   Unity sin que lo pida.
