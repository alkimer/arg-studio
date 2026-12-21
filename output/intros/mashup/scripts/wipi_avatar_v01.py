"""Wipi hablando, Kling Avatar Pro por AI/ML API (USD 0,112/s). Autorizado por Marco el 19/12/2026, UNA prueba de ~5 s.
Desde la raiz del repo: python3 output/intros/mashup/scripts/wipi_avatar_v01.py   (con trabajo.json existente solo consulta, no vuelve a pagar)"""
import base64,json,sys,time,urllib.error,urllib.request
from pathlib import Path
R=Path('output/intros/mashup/revisiones/wipi-v01');sys.path.insert(0,'scripts')
import aimlapi_video as v
J=R/'trabajo.json';OUT=R/'wipi-avatar-v01.mp4'
d=lambda f,m:f'data:{m};base64,'+base64.b64encode((R/f).read_bytes()).decode()
if not J.exists():
 try:r=v.pedir('POST',v.API,dict(model='klingai/avatar-pro',provider='kling',prompt=(R/'prompt.txt').read_text().strip(),image_url=d('wipi-base-v01.png','image/png'),audio_url=d('voz-confesion.mp3','audio/mpeg')))
 except urllib.error.HTTPError as e:sys.exit(f'RECHAZADO {e.code}: {e.read().decode()[:1500]}')
 J.write_text(json.dumps(r,indent=1));print('LANZADO',json.dumps(r)[:400],flush=True)
g=json.loads(J.read_text())['id'];t0=time.time()
while True:
 try:r=v.pedir('GET',f'{v.API}?generation_id={g}')
 except (urllib.error.URLError,TimeoutError) as e:print('consulta fallida',e,flush=True);r={}
 s=r.get('status')
 if s=='completed':break
 if s=='error':sys.exit('ERROR '+json.dumps(r)[:1500])
 if time.time()-t0>1800:sys.exit('sigue en curso tras 30 min, volver a correr para retomar')
 time.sleep(15)
(R/'resultado.json').write_text(json.dumps(r,indent=1));urllib.request.urlretrieve(r['video']['url'],OUT);print('LISTO',round(time.time()-t0),'s',OUT,r.get('meta'))
