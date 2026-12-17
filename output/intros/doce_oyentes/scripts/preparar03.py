"""Preparar medios locales de corte 03 a partir de sprites y fondos existentes."""
import subprocess as sp
from pathlib import Path
import json, shutil
out=Path('/tmp/d03')
out.mkdir(exist_ok=True)
art=Path(__file__).resolve().parents[3]
unity=Path.home()/'UnityProjects/ARG2026/Assets/ARG2026/Scenes/Visuals'
living=unity/'CasaPadresCristianInterior/casa-padres-cristian-living.png'
front=unity/'CasaPadresCristianFrente/casa-padres-cristian-frente.png'
for src,name in [(front,'casa'),(living,'living'),(art/'personajes/npc_jim/jim-sentado-taller-transparente.png','jim'),(art/'personajes/npc_tocho/idle_v2/cris_idle_L.png','cris'),(art/'items/item_la_babosa_banda/La_babosa__rock_entre_ruinas.png','disco')]:
    shutil.copyfile(src,out/(name+'.png'))
def encode(src,filters,name,length):
    sp.run(['ffmpeg','-v','error','-y','-i',str(src),'-vf',filters,'-frames:v',str(length),'-r','24','-c:v','qtrle','-pix_fmt','argb',str(out/(name+'.mov'))],check=True)
for action in ['idle','smoking']:
    path=art/'personajes/npc_wip/animaciones'/('wipi_'+action)
    data=json.loads((path/'frames.json').read_text())
    count=len(data['frames'])
    assert all(f['x']==i%16*468 and f['y']==3072-i//16*384 for i,f in enumerate(data['frames']))
    encode(path/f'wipi_{action}_sheet.png','untile=16x9,setpts=N/(24*TB),fps=24','wipi_'+action,count)
