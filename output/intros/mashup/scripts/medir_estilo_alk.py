"""Mide si una imagen tiene lo mínimo medible del estilo «cartoon flow alk» (21/12/2026).
Uso: /opt/anaconda3/bin/python3 scripts/medir_estilo_alk.py <imagen> [<imagen> ...]
Umbrales sacados de lo que Marco aprobó y rechazó (despertar v01/v02/v03, intercom duo v01 y v08, referencias).
Los números solo detectan lo que falta (luz dura cálida, bordes); el parecido de estilo y de cara se juzga mirando,
con la lista de GUIA.md, al lado de duo-seedream-5-pro-v01.jpg y despertar-seedream-5-pro-v03.jpg."""
import sys,cv2,numpy as np
U=dict(p95=(80,'luz clara fuerte (percentil 95 ≥ 80)'),clara=(10,'superficie clara ≥ 10 %'),calida=(10,'luz cálida: b* de las luces ≥ +10'),bordes=(4.5,'bordes duros ≥ 4,5 %'))
ok_total=True
for f in sys.argv[1:]:
    i=cv2.resize(cv2.imread(f),(1360,768));lab=cv2.cvtColor(i,cv2.COLOR_BGR2LAB).astype(float);L=lab[...,0]*100/255;b=lab[...,2]-128
    v=dict(p95=np.percentile(L,95),clara=100*(L>65).mean(),calida=b[L>np.percentile(L,90)].mean(),bordes=cv2.Canny(cv2.cvtColor(i,cv2.COLOR_BGR2GRAY),80,200).mean()/2.55)
    sat=cv2.cvtColor(i,cv2.COLOR_BGR2HSV)[...,1].mean()/2.55
    print(f'== {f}')
    for k,(u,t) in U.items():
        ok=v[k]>=u;ok_total&=ok;print(f"  {'✓' if ok else '✗'} {t}: {v[k]:.1f}")
    print(f'  · saturación media {sat:.0f} (aprobadas entre 40 y 70; la v02, apagada de más, dio 31)')
sys.exit(0 if ok_total else 1)
