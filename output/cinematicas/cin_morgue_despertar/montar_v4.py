# Montaje v4 de cin_morgue_despertar (2026-12-21). Marco: «se ve como en baja resolución, se nota el cambio cuando
# empieza el gameplay». Fondo = placas 4K del juego (nítidas); del crudo IA solo se toma lo que se mueve
# (Cristian y la sábana), con máscara por diferencia contra las placas. Salida 3840x2160.
# Uso: python3 montar_v4.py <crudo.mp4> <salida.mp4>
import sys, subprocess, cv2, numpy as np
R = '/Users/marcoustarroz/PycharmProjects/arg-studio/output/cinematicas/cin_morgue_despertar/'
src, out = sys.argv[1], sys.argv[2]
X0, Y0, W, H = 648, 134, 2544, 1908                 # recorte 4:3 en 4K
vac = cv2.imread(R + 'placas/p_vacia_4k.png'); fin = cv2.imread(R + 'placas/p_fin_cristian_4k.png')
ini = vac.copy(); ini[Y0:Y0+H, X0:X0+W] = cv2.imread(R + 'placas/p_inicio_tapado_4x3.png')
I43 = ini[Y0:Y0+H, X0:X0+W].astype('f4'); F43 = fin[Y0:Y0+H, X0:X0+W].astype('f4'); V43 = vac[Y0:Y0+H, X0:X0+W].astype('f4')
# el fondo nunca sale de la placa final (tiene a Cristian parado): placa vacía, y la camilla tapada solo donde la inicial difiere
cuerpo = cv2.GaussianBlur((np.abs(I43 - V43).mean(2) > 6).astype('f4'), (0, 0), 6)
# zona donde puede haber movimiento: camilla derecha + pasillo (en coords 4:3 de 2544x1908)
zona = np.zeros((H, W), 'f4'); zona[300:1650, 900:2000] = 1; zona = cv2.GaussianBlur(zona, (0, 0), 40)
cap = cv2.VideoCapture(src); crudo = []
while True:
    ok, f = cap.read()
    if not ok: break
    crudo.append(f)
N = len(crudo)
# corrección de color global del crudo contra la placa inicial (fuera de la zona)
c0 = cv2.resize(crudo[0], (W, H), interpolation=cv2.INTER_CUBIC).astype('f4')
fuera = zona < 0.05
gan = (I43[fuera].mean(0) + 1) / (c0[fuera].mean(0) + 1)
print('ganancia color', gan)
def peso(g, P):                                    # 0 = igual a la placa, 1 = distinto
    d = np.abs(cv2.GaussianBlur(g, (0, 0), 3) - cv2.GaussianBlur(P, (0, 0), 3)).mean(2)
    return np.clip((d - 10) / 14, 0, 1)
frames = []
for i, f in enumerate(crudo):
    g = cv2.resize(f, (W, H), interpolation=cv2.INTER_LANCZOS4).astype('f4') * gan
    g = cv2.addWeighted(g, 1.6, cv2.GaussianBlur(g, (0, 0), 2.2), -0.6, 0)   # un poco de nitidez
    di, dv = peso(g, I43), peso(g, V43)
    m = np.minimum(di, dv)                             # se mueve = distinto de las dos placas
    m = cv2.dilate(m, np.ones((25, 25), np.uint8)); m = cv2.GaussianBlur(m, (0, 0), 6) * zona
    usaI = (cv2.GaussianBlur((di < dv).astype('f4'), (0, 0), 8) * cuerpo)[..., None]
    P = I43 * usaI + V43 * (1 - usaI)
    o = g * m[..., None] + P * (1 - m[..., None])
    frames.append(o)
seq = [ini] * 12
for i, o in enumerate(frames):
    a = min(1, (i + 1) / 6)
    if i < 6: o = o * a + I43 * (1 - a)
    b = max(0, (i - (N - 9)) / 8); o = o * (1 - b) + F43 * b
    full = vac.copy(); full[Y0:Y0+H, X0:X0+W] = o.round().clip(0, 255).astype('u1'); seq.append(full)
seq += [fin] * 4
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '3840x2160', '-r', '24', '-i', '-',
    '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-crf', '18', '-preset', 'slow', '-pix_fmt', 'yuv420p',
    '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-an', out], stdin=subprocess.PIPE)
for f in seq: p.stdin.write(f.tobytes())
p.stdin.close(); p.wait(); print('cuadros', len(seq))
