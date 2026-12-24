from toma import *
ev('AC.KickStarter.playerMenus.CloseInteractionMenus(); return "";')

grabar('wheel',130,'''p.Teleport(new UnityEngine.Vector3(7.1f,-1.9f,0)); p.SetLookDirection(UnityEngine.Vector3.right,true); UnityEngine.Vector2 ini=new UnityEngine.Vector2(1050,250), us=ini; bool ok=false;''',
'''var h=hs("intercomunicador"); UnityEngine.Vector2 hp=pant(h.GetIconPosition());
 if(n<30) pos=UnityEngine.Vector2.Lerp(ini,hp,suave(n,4,18));
 if(n==23){ AC.KickStarter.playerInteraction.SetActiveHotspot(h); AC.KickStarter.playerMenus.EnableInteractionMenus(h); }
 var mr=AC.PlayerMenus.GetMenuWithName("RuedaAcciones");
 if(n==30&&mr.IsOn()) foreach(var t in mr.RuntimeCanvas.GetComponentsInChildren<UnityEngine.UI.Selectable>(true)) if(t.name=="Usar"){ var im=(UnityEngine.RectTransform)t.transform; us=UnityEngine.RectTransformUtility.WorldToScreenPoint(mr.RuntimeCanvas.rootCanvas.renderMode==UnityEngine.RenderMode.ScreenSpaceOverlay?null:UnityEngine.Camera.main,im.position); ini=pos; ok=true; sb.AppendLine("#usar "+us); }
 if(ok&&n>30&&n<62) pos=UnityEngine.Vector2.Lerp(ini,us,suave(n,32,42));
 if(n==60){ AC.KickStarter.playerMenus.CloseInteractionMenus(); AC.KickStarter.playerInteraction.UseHotspot(h,0); }''',pre=70)
