from toma import *
r=ev('var sb=new System.Text.StringBuilder(); foreach(var h in UnityEngine.Object.FindObjectsByType<AC.Hotspot>(UnityEngine.FindObjectsInactive.Include)) if(h.name=="Jim") foreach(var b in h.useButtons) sb.AppendLine("icon="+b.iconID+" dis="+b.isDisabled+" "+AC.KickStarter.cursorManager.GetLabelFromID(b.iconID,0)+" "+(b.interaction?b.interaction.name:"-")); return sb.ToString();')
grabar('taller3',330,'','''if(n==5) foreach(var h in UnityEngine.Object.FindObjectsByType<AC.Hotspot>(UnityEngine.FindObjectsInactive.Include)) if(h.name=="Jim") foreach(var b in h.useButtons) if(b.interaction&&b.interaction.name=="Jim y Frames: Hablar"){ AC.KickStarter.playerInteraction.UseHotspot(h,b.iconID); break; }
 if(n==260) AC.KickStarter.dialog.KillDialog(true,true);''')
