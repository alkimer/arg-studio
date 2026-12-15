"""Limpia el borde de los sprites de Cristian recortados del fondo verde, sin cambiar medida ni pivote: saca los pelitos
sueltos, el filete verde amarillento y la escalerita. Si se regenera una animacion, correrlo de nuevo (no repite los hechos).
Axl y Kurt no pasan por aca: sus scripts usan recortar_limpio antes de sumar el humo."""
import numpy as np, cv2
from scipy import ndimage as N

def limpiar_borde(a, isla=90, anillo=5):
    a = a.copy(); al = a[..., 3]
    if not (al > 128).any(): return a
    # 1. pelitos sueltos: manchas chicas separadas de la figura
    lab, n = N.label(al > 40, np.ones((3, 3)))
    if n > 1:
        t = np.bincount(lab.ravel()); chico = t < isla; chico[0] = False
        al[chico[lab]] = 0
    al[al <= 40] = 0
    fig = al > 128
    prof = cv2.distanceTransform(fig.astype(np.uint8), cv2.DIST_L2, 5)
    rgb = a[..., :3].astype(np.float32)
    # 2. tinte: en el borde, el verde (o el violeta) de mas respecto del color de adentro se corrige; el brillo queda
    tinte = rgb[..., 1] - (rgb[..., 0] + rgb[..., 2]) / 2
    dentro = (prof > anillo).astype(np.float32)
    k = (0, 0); s = 4.0
    peso = cv2.GaussianBlur(dentro, k, s); ref = cv2.GaussianBlur(tinte * dentro, k, s) / np.maximum(peso, 1e-4)
    ref = np.where(peso > .004, ref, np.minimum(tinte, 0))
    borde = (al > 0) & (prof <= anillo)
    f = np.clip((anillo + 1 - prof) / 2, 0, 1)
    d = tinte - ref
    tol = np.where(rgb.mean(-1) < 75, 2, 14)   # sobre el traje y el pelo, el filete violeta se nota; en la piel es rubor
    corr = np.where(d > 2, d - 2, np.where(d < -tol, d + tol, 0)) * f * borde
    rgb[..., 1] -= corr * .75; rgb[..., 0] += corr * .25; rgb[..., 2] += corr * .25
    # 3. escalerita: contorno suavizado, apenas hacia adentro
    sv = cv2.GaussianBlur(al.astype(np.float32) / 255, (0, 0), .9)
    nuevo = np.clip((sv - .30) / .45, 0, 1)
    nuevo = np.where(prof > 3, al / 255., nuevo)
    # color para los pixeles nuevos del borde: el del pixel de figura mas cercano
    idx = N.distance_transform_edt(~(al > 128), return_distances=False, return_indices=True)
    fuera = al <= 128
    rgb[fuera] = rgb[idx[0][fuera], idx[1][fuera]]
    out = np.dstack([np.clip(rgb, 0, 255), nuevo * 255]).round().astype(np.uint8)
    out[out[..., 3] < 6] = 0
    return out


def recortar_limpio(rgb):
    from sprites_sacar_mp3 import recortar
    return limpiar_borde(recortar(rgb), isla=30)


# --- uso directo: python limpiar_bordes.py → limpia cada PNG una sola vez (queda marcado adentro) y lo copia al repo ---
HECHO = "bordes_limpios"


def _uno(par):
    from PIL import Image
    from PIL.PngImagePlugin import PngInfo
    import shutil
    uni, repo = par
    im = Image.open(uni)
    if HECHO in im.info:
        return 0
    out = limpiar_borde(np.array(im.convert("RGBA")))
    m = PngInfo(); m.add_text(HECHO, "1")
    Image.fromarray(out).save(uni, pnginfo=m, optimize=True)
    if repo:
        shutil.copy(uni, repo)
    return 1


def main():
    from pathlib import Path
    from multiprocessing import Pool
    from sprites_v2 import SALIDA, UNITY
    pares = []
    for d in sorted(UNITY.glob("*_cab115")):
        for p in sorted(d.glob("*.png")):
            r = SALIDA / d.name / p.name
            pares.append((p, r if r.exists() else None))
    pares += [(p, None) for p in sorted((UNITY.parent / "Animaciones" / "tocho_empujar_camilla").glob("*.png"))]
    with Pool() as pool:
        print(sum(pool.imap_unordered(_uno, pares, 8)), "limpiados de", len(pares))


if __name__ == "__main__":
    main()
