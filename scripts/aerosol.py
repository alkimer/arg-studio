#!/usr/bin/env python3
"""Letras de aerosol escritas en el aire, trazo por trazo (idle_charly). No usa tipografías ni IA: cada letra es una lista
de trazos. Texto.cuadro(avance, se_va, edad) devuelve el RGBA de ese momento."""
import cv2
import numpy as np

# cada letra en una celda de 1 de alto (y hacia abajo); ancho propio; trazos en el orden en que se escriben
LETRAS = {
    "S": (.62, [[(.60, .12), (.40, .0), (.12, .08), (.06, .28), (.28, .45), (.52, .58), (.58, .82), (.34, 1.0), (.02, .90)]]),
    "A": (.70, [[(.0, 1.02), (.18, .5), (.36, -.02)], [(.36, -.02), (.52, .5), (.70, 1.0)], [(.10, .66), (.36, .62), (.64, .64)]]),
    "Y": (.66, [[(.0, .0), (.16, .25), (.32, .48)], [(.66, -.04), (.46, .32), (.16, 1.06)]]),
    "N": (.66, [[(.04, 1.0), (.05, .5), (.06, .0)], [(.06, .0), (.34, .5), (.62, 1.0)], [(.62, 1.0), (.64, .5), (.66, -.05)]]),
    "O": (.72, [[(.40, .0), (.12, .10), (.0, .48), (.12, .90), (.40, 1.0), (.66, .82), (.72, .42), (.60, .08), (.34, -.01)]]),
    "M": (.86, [[(.0, 1.0), (.05, .5), (.10, .0)], [(.10, .0), (.26, .36), (.42, .66)], [(.42, .66), (.58, .34), (.76, -.03)],
                [(.76, -.03), (.82, .5), (.86, 1.02)]]),
    "R": (.64, [[(.05, 1.02), (.06, .5), (.06, .0)], [(.06, .02), (.38, -.02), (.58, .18), (.44, .44), (.08, .52)], [(.22, .52), (.42, .76), (.64, 1.02)]]),
    "E": (.56, [[(.54, .0), (.28, .02), (.04, .02)], [(.04, .02), (.03, .5), (.04, 1.0)], [(.04, 1.0), (.30, 1.0), (.58, .97)], [(.05, .49), (.24, .49), (.46, .47)]]),
}


def curva(p, n=40):
    """Catmull-Rom por los puntos."""
    p = np.array(p, float)
    q = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    out = []
    for i in range(len(p) - 1):
        a, b, c, d = q[i:i + 4]
        t = np.linspace(0, 1, n, endpoint=False)[:, None]
        out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [p[-1:]])


class Texto:
    """lineas: [(palabra, x, y, ancho, alto, giro en grados)], en píxeles del lienzo."""

    def __init__(self, W, H, lineas, grosor=22, color=(214, 28, 34), semilla=1951):
        self.W, self.H, self.grosor, self.color = W, H, grosor, np.array(color, np.float32)
        rng = np.random.default_rng(semilla)
        self.palabras = []          # por palabra: puntos (x, y, corte de trazo)
        for pal, x, y, an, al, giro in lineas:
            total = sum(LETRAS[c][0] for c in pal) + .20 * (len(pal) - 1)
            e, cur, ps = an / total, 0., []
            for c in pal:
                w, tr = LETRAS[c]
                dy = rng.uniform(-.05, .05)
                for t in tr:
                    v = curva(t)
                    v = np.c_[(v[:, 0] + cur) * e, (v[:, 1] + dy) * al]
                    d = np.r_[0, np.cumsum(np.hypot(*np.diff(v, axis=0).T))]
                    s = np.arange(0, d[-1], 2.)
                    v = np.c_[np.interp(s, d, v[:, 0]), np.interp(s, d, v[:, 1])]
                    g = np.deg2rad(giro)
                    v = np.c_[x + v[:, 0] * np.cos(g) - v[:, 1] * np.sin(g), y + v[:, 0] * np.sin(g) + v[:, 1] * np.cos(g)]
                    ps.append(v)
                cur += w + .20
            self.palabras.append(ps)
        # salpicado: gotitas alrededor de cada punto, siempre las mismas; chorreaduras en el final de algunos trazos
        self.gotas, self.chorros = [], []
        for ps in self.palabras:
            n = sum(len(t) for t in ps)
            g, c, k = [], [], 0
            for t in ps:
                m = len(t) * 3
                i = rng.integers(0, len(t), m)
                off = rng.normal(0, grosor * .95, (m, 2))
                g.append(np.c_[(k + i) / n, t[i] + off, rng.uniform(.5, 2.0, m), rng.uniform(.25, .9, m)])
                if rng.random() < .55:
                    j = int(np.argmax(t[:, 1]))
                    c.append(((k + j) / n, *t[j], rng.uniform(1.6, 4.2) * grosor, rng.uniform(.16, .26) * grosor))
                k += len(t)
            self.gotas.append(np.vstack(g))
            self.chorros.append(c)
        f = sum(cv2.resize(rng.random((H // c + 1, W // c + 1)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC) * p
                for c, p in ((90, .5), (36, .3), (9, .2)))
        self.ruido = (f - f.min()) / (f.max() - f.min())

    def punta(self, i, av):
        ps = np.vstack(self.palabras[i])
        return ps[min(len(ps) - 1, int(av * len(ps)))]

    def cuadro(self, avance, se_va=0., edad=0.):
        """avance: lista 0..1 por palabra; se_va: 0..1 disolución; edad: segundos desde que empezó (chorrean de a poco)."""
        E = 2                                               # dibuja al doble para que el borde quede fino
        m = np.zeros((self.H * E, self.W * E), np.uint8)
        sal = np.zeros((self.H * E, self.W * E), np.float32)
        p = lambda v: (int(round(v[0] * E * 8)), int(round(v[1] * E * 8)))
        for ps, go, ch, av in zip(self.palabras, self.gotas, self.chorros, avance):
            if av <= 0:
                continue
            n = sum(len(t) for t in ps)
            hasta, k = int(av * n), 0
            for t in ps:
                q = t[:max(0, hasta - k)]
                if len(q) > 1:
                    cv2.polylines(m, [np.round(q * E * 8).astype(np.int32)], False, 255, int(self.grosor * E * .8), cv2.LINE_AA, 3)
                k += len(t)
            for c, x, y, r, a in go[go[:, 0] <= av]:
                cv2.circle(sal, p((x, y)), int(r * E * 8), float(a), -1, cv2.LINE_AA, 3)
            for c, x, y, largo, g in ch:
                q = np.clip((av - c) * 1.2 + edad * .35, 0, 1) if av > c else 0
                if q > 0:
                    fin = (x, y + largo * q)
                    cv2.line(m, p((x, y)), p(fin), 255, max(1, int(g * E)), cv2.LINE_AA, 3)
                    cv2.circle(m, p(fin), int(g * E * .75 * 8), 255, -1, cv2.LINE_AA, 3)
        m = m.astype(np.float32) / 255
        nucleo = cv2.GaussianBlur(m, (0, 0), self.grosor * E * .10)
        halo = cv2.GaussianBlur(m, (0, 0), self.grosor * E * .55)
        a = np.clip(np.maximum(nucleo * .97, sal) + halo * .38, 0, 1)
        a = cv2.resize(a, (self.W, self.H), interpolation=cv2.INTER_AREA)
        luz = cv2.resize(cv2.GaussianBlur(m, (0, 0), self.grosor * E * .28), (self.W, self.H), interpolation=cv2.INTER_AREA)
        if se_va > 0:                                       # se deshace en manchas y sube como polvo
            yy, xx = np.mgrid[0:self.H, 0:self.W].astype(np.float32)
            s = se_va ** 1.3
            mx = xx + (self.ruido - .5) * 120 * s
            my = yy + (30 + self.ruido * 90) * s
            a, luz = (cv2.remap(v, mx, my, cv2.INTER_LINEAR) for v in (a, luz))
            a = cv2.GaussianBlur(a, (0, 0), .3 + 5 * s) * np.clip((self.ruido - se_va * 1.35 + .35) / .35, 0, 1)
        rgb = self.color * (.80 + .28 * luz[..., None]) + 34 * np.clip(luz[..., None] - .6, 0, 1)
        return np.dstack([np.clip(rgb, 0, 255), a * 255]).astype(np.uint8)
