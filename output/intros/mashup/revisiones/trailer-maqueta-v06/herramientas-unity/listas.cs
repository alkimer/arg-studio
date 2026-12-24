var sb=new System.Text.StringBuilder();
foreach(var a in AC.KickStarter.actionListManager.ActiveLists) sb.AppendLine((a.actionList?a.actionList.name:"?")+" asset="+(a.actionListAsset?a.actionListAsset.name:""));
var sp=AC.KickStarter.dialog.GetLatestSpeech(); sb.AppendLine("habla="+(sp!=null?sp.log.fullText:"-"));
foreach(var m in AC.PlayerMenus.GetMenus()) if(m.IsOn()) sb.AppendLine("menu "+m.title);
sb.AppendLine("idioma="+AC.Options.GetLanguage()+" x="+1);
foreach(var h in UnityEngine.Object.FindObjectsByType<AC.Hotspot>(UnityEngine.FindObjectsInactive.Include)) sb.AppendLine("hs "+h.name+" on="+h.IsOn());
return sb.ToString();
