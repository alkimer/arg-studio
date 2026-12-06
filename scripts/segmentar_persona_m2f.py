# Segmenta personas cuadro por cuadro con Mask2Former (transformers, sin código remoto) y guarda la probabilidad como PNG gris.
# Uso: <python con torch>=2.6> scripts/segmentar_persona_m2f.py carpeta_cuadros carpeta_salida [sufijos,separados,por,coma]
# Se usó el 2026-12-06 para recortar al chofer (va/vuelve): ver scripts/recorte_chofer_va_vuelve.py.
import sys, glob, os, numpy as np, torch
from PIL import Image
from transformers import AutoImageProcessor, Mask2FormerForUniversalSegmentation

src, dst = sys.argv[1], sys.argv[2]
os.makedirs(dst, exist_ok=True)
name = 'facebook/mask2former-swin-large-coco-panoptic'
proc = AutoImageProcessor.from_pretrained(name)
dev = 'mps' if torch.backends.mps.is_available() else 'cpu'
model = Mask2FormerForUniversalSegmentation.from_pretrained(name).to(dev).eval()
fs = sorted(glob.glob(src + '/*.png'))
if len(sys.argv) > 3:
    fs = [f for f in fs if any(f.endswith(x) for x in sys.argv[3].split(','))]
for f in fs:
    im = Image.open(f).convert('RGB')
    inp = proc(images=im, return_tensors='pt').to(dev)
    with torch.no_grad():
        out = model(**inp)
    cls = out.class_queries_logits[0].softmax(-1)[:, :-1].cpu()   # Q x C (sin "nada")
    mk = out.masks_queries_logits[0].sigmoid().cpu()              # Q x h x w
    w = cls[:, 0]                                                 # clase 0 = persona
    sel = w > 0.5
    p = (mk[sel] * w[sel, None, None]).max(0).values if sel.any() else torch.zeros(mk.shape[1:])
    p = torch.nn.functional.interpolate(p[None, None], size=im.size[::-1], mode='bilinear', align_corners=False)[0, 0].numpy()
    Image.fromarray((np.clip(p, 0, 1) * 255).astype('uint8')).save(dst + '/' + os.path.basename(f))
print(len(fs))
