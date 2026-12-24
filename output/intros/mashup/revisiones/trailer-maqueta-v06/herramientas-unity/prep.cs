var asm=typeof(UnityEditor.Editor).Assembly; var t=asm.GetType("UnityEditor.GameView");
foreach(var o in UnityEngine.Resources.FindObjectsOfTypeAll(t)){ t.GetProperty("selectedSizeIndex",(System.Reflection.BindingFlags)62).SetValue(o,8); ((UnityEditor.EditorWindow)o).Repaint(); }
AC.KickStarter.actionListManager.KillAllLists(); AC.KickStarter.dialog.KillDialog(true,true);
AC.Options.SetLanguage(1);
AC.GlobalVariables.GetVariable(1).BooleanValue=true;
AC.KickStarter.stateHandler.EnforceCutsceneMode=false;
AC.KickStarter.runtimeInventory.Add(9,1,false,-1);
AC.Marker m=null; foreach(var x in UnityEngine.Object.FindObjectsByType<AC.Marker>(UnityEngine.FindObjectsInactive.Include)) if(x.name=="Marker2D: hackear parlante") m=x;
var p=AC.KickStarter.player; p.Halt(); p.Teleport(m.transform.position); p.SetLookDirection(UnityEngine.Vector3.left,true);
return "ok";
