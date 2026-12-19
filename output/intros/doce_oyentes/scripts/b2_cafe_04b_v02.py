"""B2 · dibujo fijo v02, Cristian con el cafe. Cada llamada se cobra, ~USD 0,14 (Gemini 3 Pro Image, Google directo)."""
import base64,io,json,pathlib,re,sys,urllib.request,urllib.error
from PIL import Image
R=pathlib.Path(__file__).resolve().parents[4];I=R/'output/intros/doce_oyentes';O=I/'arte/B2/v02'
out=O/'04B-B2-Cristian-cafe-v02.png'
refs=[I/'arte/C-CINE/01B-Cristian-44-B2-frente-tres-cuartos-perfil-v01.png',O/'ref-cocina-intro-2.5.png']
prompt=("Create ONE single film frame, not a character sheet. Image 1 is the approved model sheet of the man: keep exactly the same face, age 44, "
"messy dark brown hair, heavy brows, stubble, black suit jacket, off-white shirt and loosened thin black tie. He wears NO glasses. "
"Image 2 shows ONLY the location, its light and the television: a small dark apartment kitchen early in the morning, teal shadows, a counter and a flat TV. "
"Do NOT copy the person, the plaid shirt, the glasses or the spoon from image 2. "
"Shot: medium shot, eye level, locked camera. On the right third of the frame the man sits slumped at the kitchen table, dressed for work, seen in three-quarter view "
"facing left toward the television. One adult hand, anatomically correct with one thumb and four fingers, holds a plain chipped ceramic coffee mug just below his mouth, "
"about to take a sip he does not really want, a thin wisp of steam rising. The face is fully visible above the mug. Acting: bored, drained, resigned, eyelids half closed, "
"eyes fixed on the TV screen, shoulders dropped, his other forearm resting on the table. Deadpan comedy, no sadness, no tears. "
"On the left, in the middle ground on the counter, the flat TV is switched on and turned toward the camera, its whole screen and all four corners visible and unobstructed, "
"about one third of the frame width. The screen shows ONLY a plain, empty, evenly lit pale blue surface: no picture, no person, no text, no logo. "
"The cold blue light of the screen falls on his face and the mug, a weak warm morning light from a window behind him rims his hair and shoulder. "
"Keep the lower left area below the TV dark, simple and uncluttered, a plain counter front in shadow. "
"Hand painted adult animated film frame, semi-realistic cartoon with visible brushwork, natural film proportions, no enlarged head, same painterly finish as both images. "
"Widescreen 16:9, full bleed. No text anywhere, no captions, no border, no watermark.")
if out.exists():sys.exit(f'Ya existe {out.name}; crear otra version')
key=re.search(r'^(?:export )?GEMINI_API_KEY=["\']?([^"\'\s]+)',(R/'.env').read_text(),re.M)[1]
parts=[{'text':prompt}]+[{'inlineData':{'mimeType':'image/png','data':base64.b64encode(p.read_bytes()).decode()}} for p in refs]
body={'contents':[{'role':'user','parts':parts}],'generationConfig':{'responseModalities':['TEXT','IMAGE'],'imageConfig':{'aspectRatio':'16:9','imageSize':'2K'}}}
q=urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/models/gemini-3-pro-image:generateContent',json.dumps(body).encode(),{'Content-Type':'application/json','x-goog-api-key':key})
try:r=json.load(urllib.request.urlopen(q,timeout=300))
except urllib.error.HTTPError as e:sys.exit(f'HTTP {e.code}: {e.read().decode()[:800]}')
c=r.get('candidates',[{}])[0]
im=[p['inlineData'] for p in c.get('content',{}).get('parts',[]) if 'inlineData' in p and not p.get('thought')]
if not im:sys.exit('Sin imagen: '+json.dumps({'fin':c.get('finishReason'),'r':r.get('promptFeedback')}))
Image.open(io.BytesIO(base64.b64decode(im[-1]['data']))).save(out)
out.with_suffix('.prompt.txt').write_text(prompt)
print(out,Image.open(out).size,r.get('usageMetadata'),'id',r.get('responseId'))
