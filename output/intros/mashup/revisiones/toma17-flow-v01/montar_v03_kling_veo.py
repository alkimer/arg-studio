"""Toma 17 v03 (22/12/2026): Kling despertar con la sábana nueva (toma17-kling3pro-v02-sabana.mp4) hasta el cuadro 161,
fundido de 4 cuadros a Veo 3.1 (levantarse-v01/levantarse-veo31-v01.mp4, arranca en el cuadro 158), y los últimos 10
cuadros de Veo fundidos a la placa exacta del juego (+4 cuadros de placa). Después: haz_sobre_kling_v01.py."""
import cv2, numpy as np, subprocess
def leer(p):
    v = cv2.VideoCapture(p); F = []
    while True:
        ok, f = v.read()
        if not ok: break
        F.append(f)
    return F
K = leer('toma17-kling3pro-v02-sabana.mp4'); V = leer('levantarse-v01/levantarse-veo31-v01.mp4')
pl = cv2.imread('toma17-final-cristian-parado-16x9.png').astype('f4'); X, N = 4, 10
a = K[:158]
for j in range(X):
    w = (j + 1) / (X + 1); a.append((K[158 + j].astype('f4') * (1 - w) + V[j].astype('f4') * w).round().astype('u1'))
b = V[X:]
for j in range(N):
    w = (j + 1) / N; i = len(b) - N + j; b[i] = (b[i].astype('f4') * (1 - w) + pl * w).round().astype('u1')
t = a + b + [pl.astype('u1')] * 4
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1920x1080', '-r', '24', '-i', '-',
    '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-pix_fmt', 'yuv420p', 'toma17-kling-veo-v03.mp4'], stdin=subprocess.PIPE)
for f in t: p.stdin.write(f.tobytes())
p.stdin.close(); p.wait()
r = lambda f: cv2.resize(f, (192, 108)).astype(float)
d = [np.abs(r(t[i]) - r(t[i - 1])).mean() for i in range(1, len(t))]
print('cuadros', len(t), 'saltos 154-166', [round(x, 2) for x in d[153:166]], 'max final', round(max(d[-20:]), 2))
