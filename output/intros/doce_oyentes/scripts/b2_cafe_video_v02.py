"""B2 · animacion v02 del dibujo del cafe. SE COBRA, ~USD 0,28 por llamada (Gemini Omni 1.2 Flash, Google directo). Sin reintentos."""
import base64,io,json,pathlib,re,sys,urllib.request,urllib.error
from PIL import Image
R=pathlib.Path(__file__).resolve().parents[4];I=R/'output/intros/doce_oyentes';O=I/'revisiones/04B-B2-v02'
out=O/'B2-cafe-original-v02.mp4'
if out.exists() or (O/'respuesta.json').exists():sys.exit('Ya hay una toma v02; crear otra version')
O.mkdir(exist_ok=True)
prompt=("Use the attached illustration as the precise FIRST FRAME of a four-second 16:9 hand-painted cinematic animated shot. LOCKED CAMERA, no drift, no zoom, no cut, no change of style. "
"Preserve exactly this tired middle-aged man's illustrated face, messy dark hair, stubble, black suit, off-white shirt, loose black tie, the chipped mug, the kitchen, the light and the visible brushwork. "
"Acting, deadpan and drained: he keeps his eyes on the television at left the whole time. First second: one slow heavy blink, he does not react to what he sees. "
"Then he raises the mug the short distance to his lips and takes one small joyless sip, the hand and the mug moving together as one solid object, same grip, same five fingers. "
"By second three he lowers the mug back to where it started, his shoulders sink a little in a quiet sigh through the nose, eyelids half closed, resigned. Hold with subtle breathing until the end. "
"Thin steam rises gently from the mug. The other forearm stays resting on the table. "
"The television does not move and its screen stays a plain, empty, evenly lit pale blue surface for the whole shot: no picture, no flicker, no text. Nothing ever passes in front of the screen. "
"Natural restrained motion, no talking, no smile, no head turn toward camera. No new people, hands, objects, titles, lettering or logos. Only soft quiet room tone, no music, no voice.")
(O/'prompt.txt').write_text(prompt)
b=io.BytesIO();Image.open(I/'arte/B2/v02/04B-B2-Cristian-cafe-v02.png').convert('RGB').resize((1920,1080),Image.LANCZOS).save(b,'PNG')
fmt={'type':'video','aspect_ratio':'16:9','resolution':'720p','duration':'4s'}
body={'model':'gemini-omni-1.2-flash','input':[{'type':'image','data':base64.b64encode(b.getvalue()).decode(),'mime_type':'image/png'},{'type':'text','text':prompt}],'response_format':fmt}
key=re.search(r'^(?:export )?GEMINI_API_KEY=["\']?([^"\'\s]+)',(R/'.env').read_text(),re.M)[1]
H={'Content-Type':'application/json','x-goog-api-key':key}
q=urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/interactions',json.dumps(body).encode(),H)
try:raw=urllib.request.urlopen(q,timeout=560).read()
except urllib.error.HTTPError as e:sys.exit(f'HTTP {e.code}: {e.read().decode()[:1200]}')
(O/'respuesta.json').write_bytes(raw);r=json.loads(raw)
v=[c for s in r.get('steps',[]) if s.get('type')=='model_output' for c in s.get('content',[]) if c.get('type')=='video']
if not v:sys.exit('Sin video: '+json.dumps({k:x for k,x in r.items() if k!='steps'})[:900])
if v[-1].get('data'):out.write_bytes(base64.b64decode(v[-1]['data']))
else:out.write_bytes(urllib.request.urlopen(urllib.request.Request(v[-1]['uri'],headers={'x-goog-api-key':key}),timeout=300).read())
(O/'trabajo.json').write_text(json.dumps({**{k:r.get(k) for k in ('id','status','model','usage','created','updated')},'formato':fmt},indent=2))
(O/'respuesta.json').unlink()  # ya extraida: video + trabajo.json
print(out,r.get('id'),json.dumps(r.get('usage')))
