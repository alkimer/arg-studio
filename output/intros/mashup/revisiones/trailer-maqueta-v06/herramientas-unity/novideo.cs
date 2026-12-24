foreach(var v in UnityEngine.Object.FindObjectsByType<UnityEngine.Video.VideoPlayer>(UnityEngine.FindObjectsInactive.Include)){v.Stop(); v.targetCamera=null; v.enabled=false;}
AC.KickStarter.actionListManager.KillAllLists(); AC.KickStarter.dialog.KillDialog(true,true);
var c=UnityEngine.GameObject.FindFirstObjectByType<ARG.SwitchPowerHUD>(); string r="";
var x=c?c.transform:null; UnityEngine.Canvas cv=null; if(c){cv=c.GetComponentInParent<UnityEngine.Canvas>().rootCanvas; cv.enabled=false; r+=cv.name;}
return r;
