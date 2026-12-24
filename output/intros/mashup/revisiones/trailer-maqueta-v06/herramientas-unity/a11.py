from toma import *
play('CasaPadresCristianFrente')
for nm,fr in (('taller1',150),('taller2',90)):
    if nm=='taller2': ev('AC.KickStarter.actionListManager.KillAllLists(); AC.KickStarter.dialog.KillDialog(true,true); AC.GlobalVariables.SetBooleanValue(25,true); return "";')
    grabar(nm,fr,'','''if(n==0) UnityEditor.SceneManagement.EditorSceneManager.LoadSceneInPlayMode("Assets/ARG2026/Scenes/CasaJimInterior.unity",new UnityEngine.SceneManagement.LoadSceneParameters(UnityEngine.SceneManagement.LoadSceneMode.Single));''')
ev('foreach(var h in UnityEngine.Object.FindObjectsByType<AC.Hotspot>(UnityEngine.FindObjectsInactive.Include)) if(h.name=="moto_jim") AC.KickStarter.player.Teleport(h.walkToMarker.transform.position); return "";')
grabar('taller3',200,'','if(n==5) AC.KickStarter.playerInteraction.UseHotspot(hs("Jim"),0);')
