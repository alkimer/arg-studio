"""Dibujo base de Wipi para B10: maceta entera, mismo lugar del living que en el plano general. Guarda tambien el fondo vacio.
Desde la raiz: /opt/anaconda3/bin/python3 output/intros/mashup/scripts/wipi_base_v02.py"""
import sys,os,cv2,numpy as np
RA=os.getcwd();sys.path.insert(0,'output/intros/doce_oyentes/scripts')
import b10_04c_v01 as b
os.chdir(RA);O='output/intros/mashup/revisiones/wipi-v02/'
X0,Y0,W0=838,499,690
def base(con=True):
 d,k=b.fondo(X0,Y0,W0,4)
 if con:f,a=b.wipi(100);b.put.ax,b.put.ay,b.put.foot=962,1012,115;b.put(d,f,a,945,312*k,(1185-X0)*k,(872-Y0)*k,b.WT,rim=.4)
 v=1-.25*(((b.X-960)/(1920*.72))**2+((b.Y-540)/(1080*.8))**2);return np.clip(d*v[...,None],0,255).astype(np.uint8)
if __name__=='__main__':cv2.imwrite(O+'wipi-base-v02.png',base());cv2.imwrite(O+'fondo-vacio-v02.png',base(False))
