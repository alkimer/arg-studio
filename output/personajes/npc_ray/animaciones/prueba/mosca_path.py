"""Recorrido de la mosca alrededor de Ray, sincronizado con el ciclo de 25 s
(idle1 0-5, idle2 5-10, idle1 10-15, idle2 15-20, tarascón 20-25; mordisco a los ~21,6 s).
Unidades locales del sprite de Ray (PPU 100, pivote al centro)."""
import numpy as np
T = 90.0   # clip de 90 s = 60 s en juego (speed 1.5); tarascón 79-84, mordisco ~80,85
rng0 = np.random.default_rng(11)
W = [(0.0, -4.06, 4.13)]
t_ = 0.0
while t_ < 77.2:
    t_ += rng0.uniform(1.1, 1.8)
    W.append((round(t_, 2), rng0.uniform(-8.8, -1.6), rng0.uniform(-1.8, 4.6)))
snap = [(19.8, -7.7, -2.1), (20.6, -8.3, -1.4), (21.0, -8.2, 0.6), (21.35, -7.7, 2.5), (21.65, -7.15, 3.5),
        (21.9, -6.95, 3.85), (22.05, -7.6, 4.6), (22.25, -9.0, 6.0), (22.7, -10.0, 5.6), (23.2, -8.6, 4.4), (24.2, -5.6, 4.6)]
W += [(t0 + 59, x, y) for t0, x, y in snap]
W += [(85.6, -3.0, 2.8), (87.0, -2.2, 0.8), (88.5, -3.6, 3.0), (90.0, -4.06, 4.13)]
tw = np.array([w[0] for w in W]); xw = np.array([w[1] for w in W]); yw = np.array([w[2] for w in W])
from scipy.interpolate import CubicSpline
sx = CubicSpline(tw, xw, bc_type='periodic' if False else 'not-a-knot')
sy = CubicSpline(tw, yw)
t = np.round(np.arange(0, T + 1e-6, 0.1), 3)
rng = np.random.default_rng(7)
def zumbido(n, amp):
    z = np.cumsum(rng.normal(0, 1, n)); z -= np.linspace(z[0], z[-1], n); z = z / (np.abs(z).max() + 1e-6) * amp
    return z
# menos zumbido cerca del mordisco para que el encuentro con el hocico sea exacto
amort = np.clip(np.abs(t - 80.85) / 1.0, 0, 1)
x = sx(t) + zumbido(len(t), 0.35) * amort
y = sy(t) + zumbido(len(t), 0.35) * amort
x[-1], y[-1] = x[0], y[0]
vx = np.gradient(x); vy = np.gradient(y)
r = np.degrees(np.unwrap(np.arctan2(vy, vx))) - 90
r[-1] = r[0] + 360 * round((r[-1] - r[0]) / 360)  # mismo ángulo módulo 360
f = lambda a: ','.join(f'{v:.3f}f' for v in a)
print(f'var KT=new float[]{{{f(t)}}}; var KX=new float[]{{{f(x)}}}; var KY=new float[]{{{f(y)}}}; var KR=new float[]{{{f(r)}}};')
