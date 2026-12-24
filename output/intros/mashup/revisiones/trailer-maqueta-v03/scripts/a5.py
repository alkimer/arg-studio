from toma import *
from a2 import hito
hito('DistraerChoferEstacion'); carga('CasaJimExterior')
ev('AC.KickStarter.actionListManager.KillAllLists(); AC.PlayerMenus.GetMenuWithName("Telefono").TurnOff(false); return "";')
grabar('dial',130,'''p.Teleport(marker("Frente telefono").transform.position); p.SetLookDirection(UnityEngine.Vector3.right,true);
UnityEngine.Vector2 ini=new UnityEngine.Vector2(1000,300), a4=ini,a7=ini,a2=ini; int na=-1;
System.Func<string,UnityEngine.Vector2> tec=nm=>{ var m=AC.PlayerMenus.GetMenuWithName("Telefono"); foreach(var b in m.RuntimeCanvas.GetComponentsInChildren<UnityEngine.UI.Button>(true)) if(b.name==nm||b.name=="Tecla"+nm.Substring(6)){ var r=(UnityEngine.RectTransform)b.transform; var w=r.TransformPoint(r.rect.center); var cam=m.RuntimeCanvas.rootCanvas.worldCamera; var q=UnityEngine.RectTransformUtility.WorldToScreenPoint(m.RuntimeCanvas.rootCanvas.renderMode==UnityEngine.RenderMode.ScreenSpaceOverlay?null:(cam?cam:UnityEngine.Camera.main),w); return q;} string s=""; foreach(var b in m.RuntimeCanvas.GetComponentsInChildren<UnityEngine.UI.Button>(true)) s+=b.name+" "; throw new System.Exception(s); };
System.Action<string> marca=d=>AC.AdvGame.RunActionListAsset(UnityEditor.AssetDatabase.LoadAssetAtPath<AC.ActionListAsset>(UnityEditor.AssetDatabase.GUIDToAssetPath(UnityEditor.AssetDatabase.FindAssets("Telefono_Tecla_"+d+" t:ActionListAsset")[0])));''',
'''if(n==0) AC.KickStarter.playerInteraction.UseHotspot(hs("telefono_publico"),0);
 var mt=AC.PlayerMenus.GetMenuWithName("Telefono");
 if(na<0 && mt.IsOn() && mt.RuntimeCanvas){ na=n; a4=tec("Tecla_4");a7=tec("Tecla_7");a2=tec("Tecla_2"); sb.AppendLine("#menu "+n+" "+a4+a7+a2); }
 if(na>=0){ int k=n-na; if(k<=30) pos=UnityEngine.Vector2.Lerp(ini,a4,suave(k,8,24)); else if(k<=52) pos=UnityEngine.Vector2.Lerp(a4,a7,suave(k,34,46)); else pos=UnityEngine.Vector2.Lerp(a7,a2,suave(k,56,70));
  if(k==27) marca("4"); if(k==49) marca("7"); if(k==73) marca("2"); }''')
ev(open(S+'info.cs').read().split('var sm=')[0]+'return sb.ToString();')
ev('AC.KickStarter.actionListManager.KillAllLists(); AC.PlayerMenus.GetMenuWithName("Telefono").TurnOff(false); return "";'); hito('SacarGasoil'); ev('return ""+AC.GlobalVariables.GetVariable(34).BooleanValue;'); carga('CasaJimExterior')
grabar('call',110,'''p.Teleport(marker("Frente telefono").transform.position); p.SetLookDirection(UnityEngine.Vector3.right,true); pos=new UnityEngine.Vector2(1000,120); var ll=AC.PlayerMenus.GetMenuWithName("LlamadaWipi"); var rt=ll.rectTransform; rt.localScale=UnityEngine.Vector3.one*2.4f; rt.anchoredPosition=new UnityEngine.Vector2(90,-190);''','')
