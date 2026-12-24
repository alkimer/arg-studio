from toma import *
play('CasaPadresCristianFrente'); carga('CasaJimInterior')
ev('AC.KickStarter.actionListManager.KillAllLists(); AC.KickStarter.dialog.KillDialog(true,true); AC.GlobalVariables.SetBooleanValue(25,false); return "";')
grabar('medio',330,'''marker("Marker charla Jim").transform.position=new UnityEngine.Vector3(-4.72f,-1.825f,0); UnityEngine.GameObject.Find("Mirar a Jim y Frames").transform.position=new UnityEngine.Vector3(1.5f,-1.825f,0);
AC.ActionList os=null; foreach(var q in UnityEngine.Object.FindObjectsByType<AC.ActionList>(UnityEngine.FindObjectsInactive.Include)) if(q.name=="Cutscene: OnStart") os=q; p.Teleport(marker("Default PlayerStart")?marker("Default PlayerStart").transform.position:new UnityEngine.Vector3(-6.05f,-2.68f,0)); p.SetLookDirection(UnityEngine.Vector3.right,true); pos=new UnityEngine.Vector2(1500,60);''',
'''if(n==0) os.Interact();
 if(n==125){ AC.KickStarter.actionListManager.KillAllLists(); AC.KickStarter.dialog.KillDialog(true,true); AC.GlobalVariables.SetBooleanValue(25,true); }
 if(n==130) foreach(var c in UnityEngine.Object.FindObjectsByType<AC.Conversation>(UnityEngine.FindObjectsInactive.Include)) if(c.name=="Jim y Frames: charla") c.Interact();
 if(n==185&&AC.KickStarter.playerInput.activeConversation) AC.KickStarter.playerInput.activeConversation.RunOption(0);''')
