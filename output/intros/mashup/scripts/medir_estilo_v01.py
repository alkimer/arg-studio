"""Mide luces, bordes y zonas planas de una o mas imagenes contra el estilo cartoon flow alk."""
import sys, numpy as np
from PIL import Image
from skimage.color import rgb2lab
from scipy.ndimage import gaussian_filter, uniform_filter
for f in sys.argv[1:]:
    im=Image.open(f).convert('RGB'); im=im.resize((1260,round(1260*im.size[1]/im.size[0])),Image.LANCZOS)
    l=rgb2lab(np.asarray(im)/255.)[...,0]
    g=np.hypot(*np.gradient(gaussian_filter(l,.7))); v=uniform_filter(l**2,7)-uniform_filter(l,7)**2
    print(f.split('/')[-1],'| p95',round(np.percentile(l,95)),'| claro %',round(100*(l>65).mean()),'| bordes %',round(100*(g>6).mean(),1),'| plano %',round(100*(v<.5).mean()))
