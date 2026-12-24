var p=AC.KickStarter.player; AC.Marker m=null; foreach(var x in UnityEngine.Object.FindObjectsByType<AC.Marker>(UnityEngine.FindObjectsInactive.Include)) if(x.name=="Marker2D: hackear parlante") m=x;
p.Halt(); p.Teleport(m.transform.position); p.SetLookDirection(UnityEngine.Vector3.left,true); return "ok "+AC.KickStarter.stateHandler.gameState;
