from toma import *
grabar('call',110,'''p.Teleport(marker("Default PlayerStart").transform.position); p.SetLookDirection(UnityEngine.Vector3.right,true); pos=new UnityEngine.Vector2(1000,60);
foreach(UnityEngine.Transform t in AC.PlayerMenus.GetMenuWithName("LlamadaWipi").RuntimeCanvas.transform) if(t.name=="Marco"){ t.localScale=UnityEngine.Vector3.one*2.2f; t.localPosition=new UnityEngine.Vector3(-860,350,0); }''','')
# morgue: intercomunicador
play('CasaPadresCristianFrente'); ev(open(S+'recarga.cs').read()); time.sleep(7)
for f in ('novideo','prep','novideo','pose'): ev(open(S+f+'.cs').read(),True)
grabar('wheel',150,'''p.Teleport(new UnityEngine.Vector3(6.0f,-1.9f,0)); p.SetLookDirection(UnityEngine.Vector3.right,true); UnityEngine.Vector2 ini=new UnityEngine.Vector2(1050,300), us=ini; int nr=-1;''',
'''var h=hs("intercomunicador"); UnityEngine.Vector2 hp=pant(h.GetIconPosition());
 if(n<30) pos=UnityEngine.Vector2.Lerp(ini,hp,suave(n,12,28));
 if(n==33){ foreach(var m in AC.PlayerMenus.GetMenus()) sb.AppendLine("#m "+m.title+" "+m.appearType+" "+m.IsOn()); AC.KickStarter.playerInteraction.SetActiveHotspot(h); AC.KickStarter.playerMenus.EnableInteractionMenus(h); }
 if(n==40){ foreach(var m in AC.PlayerMenus.GetMenus()) if(m.IsOn()){ sb.AppendLine("#on "+m.title); if(m.RuntimeCanvas&&m.appearType==AC.AppearType.OnInteraction) foreach(var t in m.RuntimeCanvas.GetComponentsInChildren<UnityEngine.UI.Selectable>(true)) sb.AppendLine("#b "+t.name+" "+UnityEngine.RectTransformUtility.WorldToScreenPoint(m.RuntimeCanvas.rootCanvas.renderMode==UnityEngine.RenderMode.ScreenSpaceOverlay?null:UnityEngine.Camera.main,t.transform.position)); } }''',pre=12)
