"""G4 v02. Igual que v01 con la tele apagada, para empatar con B10. G3 v01 no cambia. Sin costo.
Desde la intro: /opt/anaconda3/bin/python3 scripts/g4_05_v02.py"""
import numpy as np
import g3g4_05_v01 as a
from pathlib import Path
OUT=Path('revisiones/05-G4-v02')
OUT.mkdir(exist_ok=True)
g3=a.cuadros(a.OUT/'05-G3-Frente-v01.mp4');b=a.toma('G4-living-toma2-tele-apagada-4K.mp4',a.F4,330,185,2940,470,215,2800);m=a.sonido()
a.write(OUT/'05-G4-Living-v02.mp4',b,m[96000:])
q=a.cuadros(a.B10);p=a.cuadros(a.G2);ap=a.read(a.G2)[:192*2000][-72*2000:];aq=a.read(a.B10)[:216*2000];aq=np.vstack([aq,np.zeros((216*2000-len(aq),2),np.float32)])
a.write(OUT/'05-G3-G4-con-contexto-v02.mp4',p[-72:]+g3+b+q,np.vstack([ap,m,aq]))
