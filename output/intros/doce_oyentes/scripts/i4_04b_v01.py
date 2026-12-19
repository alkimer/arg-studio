"""I4 · dibujos fijos v01. Uso: python3 i4_04b_v01.py 1|2|3  (cada llamada se cobra, ~USD 0,14)"""
import base64, json, pathlib, re, sys, urllib.request, urllib.error
R = pathlib.Path(__file__).resolve().parents[4]
I = R/'output/intros/doce_oyentes'; O = I/'arte/I4/v01'
B2 = I/'arte/C-CINE/01B-Cristian-44-B2-frente-tres-cuartos-perfil-v01.png'
BAR = O/'ref-bar-CLIP_3.png'
PUA = I/'arte/C-GIRA/instrumentos/01C-Pua-naranja-B-blanca-desgaste-leve-v05.png'
N1 = O/'04B-I4-1-Cristian-escucha-v01.png'
ESTILO = ("Hand painted adult animated film frame, semi-realistic cartoon with visible brushwork, natural film proportions, "
 "no enlarged head. Widescreen 16:9, full bleed. No text, no captions, no border, no watermark.")
P = {
'1': (N1, [B2, BAR], "Create ONE single film frame, not a character sheet. Image 1 is the approved model sheet of the man: keep exactly "
 "the same face, age 44, messy dark brown hair, heavy brows, stubble, black suit jacket, off-white shirt and loosened thin black tie. "
 "Image 2 shows ONLY the location and its light: a ruined bar at night, dark green peeling walls, one hanging lamp, worn wooden table with empty glasses. "
 "Do NOT include any of the people, the guitar or the neon sign from image 2. "
 "Shot: the reverse angle of image 2. Medium shot from across the table, seen from the chest up and slightly to the left of center, the man sits alone "
 "behind the table edge, face turned a little toward the right of frame, looking at someone just off camera on the right. He is listening to an offer, tired and "
 "distrustful, mouth closed, one brow slightly tense. His right forearm goes down below the table edge toward his jacket pocket, the hand is out of sight. "
 "A soft warm pool of light from the hanging lamp above lights his hair, brow and shoulders, deep teal shadows behind, out of focus empty bar shelves. "
 "Two empty glasses at the near edge of the table. " + ESTILO),
'2': (O/'04B-I4-2-Cristian-reconoce-v01.png', [N1, B2], "Edit image 1, the film frame. Keep the camera, framing, scale, background, table, glasses, clothes, hair, light and "
 "brushwork exactly the same, so both frames can be cut together as two poses of one shot. Change ONLY the acting: his fingers have just found something "
 "familiar in his jacket pocket. His eyes drop down toward the pocket, the distrust melts, the brows lift slightly at the inner ends, "
 "the lips part a few millimeters. A quiet restrained surprise, a memory coming back, no smile, no tears. Head tilted down only a few degrees. The hand stays hidden. "
 "Image 2 is the model sheet, use it only to keep his face identical. " + ESTILO),
'3': (O/'04B-I4-3-Pua-v01.png', [PUA, N1], "Create ONE film insert shot in the same scene and light as image 2. Extreme close-up at the side pocket of the man's black suit jacket: "
 "his adult LEFT hand, with the white shirt cuff showing at the wrist as in image 2, anatomically correct with one thumb and four fingers, draws an old guitar pick out of the pocket, held between thumb and index finger. "
 "The pick is exactly the one in image 1: orange, cream-white dripping letter B with two slug antennae and black outline, light wear. The B faces the camera, upright, "
 "readable and not covered by the fingers. The pick has real size, about three centimeters. Warm lamp light catches its edge, everything else falls into deep teal shadow. "
 "No face in frame. " + ESTILO)}
out, refs, prompt = P[sys.argv[1]]
if out.exists(): sys.exit(f'Ya existe {out.name}; crear otra versión')
key = re.search(r'^(?:export )?GEMINI_API_KEY=["\']?([^"\'\s]+)', (R/'.env').read_text(), re.M)[1]
parts = [{'text': prompt}] + [{'inlineData': {'mimeType': 'image/png', 'data': base64.b64encode(p.read_bytes()).decode()}} for p in refs]
body = {'contents': [{'role': 'user', 'parts': parts}], 'generationConfig': {'responseModalities': ['TEXT', 'IMAGE'], 'imageConfig': {'aspectRatio': '16:9', 'imageSize': '2K'}}}
q = urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/models/gemini-3-pro-image:generateContent', json.dumps(body).encode(), {'Content-Type': 'application/json', 'x-goog-api-key': key})
try: r = json.load(urllib.request.urlopen(q, timeout=300))
except urllib.error.HTTPError as e: sys.exit(f'HTTP {e.code}: {e.read().decode()[:800]}')
c = r.get('candidates', [{}])[0]
im = [p['inlineData'] for p in c.get('content', {}).get('parts', []) if 'inlineData' in p and not p.get('thought')]
if not im: sys.exit('Sin imagen: ' + json.dumps({'fin': c.get('finishReason'), 'r': r.get('promptFeedback')}))
raw = base64.b64decode(im[-1]['data'])
if raw[:4] != b'\x89PNG':
    import io; from PIL import Image; Image.open(io.BytesIO(raw)).save(out)
else: out.write_bytes(raw)
out.with_suffix('.prompt.txt').write_text(prompt)
print(out, r.get('usageMetadata', {}).get('promptTokenCount'), r.get('usageMetadata', {}).get('candidatesTokenCount'), 'id', r.get('responseId'))
