"""Toma 17 v03 (22/12/2026, Marco: «falta la parte de donde caen los rayos y las notas»). El haz dorado con notas de
output/cinematicas/cin_morgue_despertar/efecto_haz.py (144 cuadros, dibujado, sin IA) sobre la placa tapada, recortado a
16:9 igual que los cuadros de Kling, y después el despertar de Kling 3 Pro desde su cuadro 40 (pasado su propio parpadeo).
Fundido de 6 cuadros entre los dos (misma imagen quieta: diferencia 2,7 de 255).
Uso: /opt/anaconda3/bin/python3 haz_sobre_kling_v01.py <kling.mp4> <salida.mp4>"""
import sys, subprocess, cv2, numpy as np
from pathlib import Path
EF = Path('/Users/marcoustarroz/PycharmProjects/arg-studio/output/cinematicas/cin_morgue_despertar/efecto_haz.py')
kl, out = sys.argv[1], sys.argv[2]
src = EF.read_text().split('# --- despertar v4')[0]
old = "    frames.append((np.clip(img, 0, 1) * 255).round().astype('u1'))"
assert old in src
src = src.replace(old, "    frames.append(cv2.resize((np.clip(img, 0, 1) * 255).round().astype('u1')[222:1653, 648:3192], (1920, 1080), interpolation=cv2.INTER_AREA))")
sys.argv = ['efecto_haz.py', kl, out]; g = {'__name__': 'haz'}; exec(compile(src, str(EF), 'exec'), g)
haz = g['frames']; DESDE, FUN = 40, 6
cap = cv2.VideoCapture(kl); k = []; i = 0
while True:
    ok, fr = cap.read()
    if not ok: break
    if i >= DESDE: k.append(fr)
    i += 1
for j in range(FUN):
    w = (j + 1) / (FUN + 1); a = haz[len(haz) - FUN + j].astype('f4'); b = k[j].astype('f4')
    haz[len(haz) - FUN + j] = (a * (1 - w) + b * w).round().astype('u1')
todo = haz + k[FUN:]
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1920x1080', '-r', '24', '-i', '-',
    '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-crf', '16', '-preset', 'slow', '-pix_fmt', 'yuv420p',
    '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-an', out], stdin=subprocess.PIPE)
for fr in todo: p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait(); print('haz', len(haz), 'kling', len(k) - FUN, 'total', len(todo), round(len(todo) / 24, 2), 's')
