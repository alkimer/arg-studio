# Fuego del living — chispas y crepitar (2026-12-15)

Escena `CasaPadresCristianInterior`, chimenea del living (casa de los padres de Cristian, donde está Wipi).

- **Chispas:** `Fogon/Chispas`, sistema de partículas de Unity (sin scripts). Material `Efectos/CasaPadresCristianInterior/chispa.mat` con el shader `ARG/PolvoAditivo` (el de las motas de polvo; ya entra en el build). Goteo de ~5 por segundo más ráfagas de chisporroteo (a 1,2 / 3,9 / 5,6 s de un ciclo de 7,3 s, con probabilidad). Suben con turbulencia y se apagan al llegar al arco. Script idempotente: `scripts/unity_eval/fuego_chispas.cs`.
  - Trampa: con `Particles/Unlit` o `Sprite-Unlit-Default` el renderer 2D no dibujaba nada. Con `ARG/PolvoAditivo` sí.
- **Crepitar:** `Fogon/Sonido fuego`, AudioSource en loop + `AC.Sound` tipo SFX (relativeVolume 0,45; respeta el volumen de efectos), paneado 0,55 a la derecha. Clip `Audio/Ambiente/Living/fuego_living_crepitar_loop.wav` (26,9 s, streaming). Script: `scripts/unity_eval/fuego_sonido.cs`.
  - Fuente: ElevenLabs `eleven_text_to_sound_v3`, plan Starter (licencia comercial, LIC-009 en `gdd/licencias.json`). Prompt: «Small wood fire crackling in a living-room fireplace, close-mic, soft steady burn with occasional sharp pops and snaps, seamless loop». Cuatro tomas en `elevenlabs_starter/`; se usó la **2** (la más pareja), con 0,3 s recortados en cada punta, fundido de igual potencia de 2,5 s entre el final y el principio, pico a −3 dB. Costo: 4 × 8 créditos.
