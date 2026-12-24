var sb=new System.Text.StringBuilder();
var c=AC.KickStarter.sceneSettings.cutsceneOnStart; sb.AppendLine("onstart="+(c?c.name:"-")+" n="+(c?c.actions.Count:0));
if(c) for(int i=0;i<c.actions.Count;i++){var a=c.actions[i]; var s=a.GetType().Name; foreach(var n in new[]{"messageText","variableID","invID","boolValue","isPlayer"}){var f=a.GetType().GetField(n); if(f!=null) s+=" "+n+"="+f.GetValue(a);} s+=" run="+a.isRunning+" end="; foreach(var e in a.endings) s+=e.resultAction+":"+e.skipAction+" "; sb.AppendLine(i+" "+s);}
for(int l=0;l<AC.KickStarter.speechManager.Languages.Count;l++) sb.AppendLine("lang "+l+" "+AC.KickStarter.speechManager.Languages[l].name);
var m=UnityEngine.InputSystem.Mouse.current; sb.AppendLine("mouse="+(m!=null?m.position.ReadValue().ToString():"null")+" runInBg="+UnityEngine.Application.runInBackground+" cursor="+AC.KickStarter.cursorManager.cursorRendering+" bg="+UnityEngine.InputSystem.InputSystem.settings.backgroundBehavior+" ed="+UnityEngine.InputSystem.InputSystem.settings.editorInputBehaviorInPlayMode);
foreach(var p in UnityEngine.Object.FindObjectsByType<ARG.ParlanteHackeable>(UnityEngine.FindObjectsInactive.Include)) sb.AppendLine("parlante "+p.name+" centro="+p.Centro);
foreach(var a in ARG.ReproductorMP3.Instancia.Artistas) sb.AppendLine("artista "+a.Nombre+" "+a.Canciones.Count);
return sb.ToString();
