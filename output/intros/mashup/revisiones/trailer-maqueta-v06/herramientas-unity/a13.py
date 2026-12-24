from toma import *
play('CasaPadresCristianFrente'); carga('CasaJimInterior')
ev('AC.KickStarter.actionListManager.KillAllLists(); AC.KickStarter.dialog.KillDialog(true,true); return "";')
pts=[(-4.9,-1.7),(-4.6,-1.4),(-4.6,-1.1),(-4.3,-1.0),(-4.3,-0.8),(-4.9,-1.0)]
for i,(x,y) in enumerate(pts):
    ev(f'''var p=AC.KickStarter.player; p.lockScale=false; var d=new UnityEngine.Vector3({x}f,{y}f,0); var a=AC.KickStarter.navigationManager.navigationEngine.GetPointsArray(new UnityEngine.Vector3(-6.05f,-2.68f,0),d,p); p.Teleport(d); p.SetLookDirection(UnityEngine.Vector3.right,true); var s=""; foreach(var q in a) s+=q.ToString("F2")+" "; return "pedido {x},{y} camino "+s;''')
    time.sleep(1); foto(f'op{i}')
