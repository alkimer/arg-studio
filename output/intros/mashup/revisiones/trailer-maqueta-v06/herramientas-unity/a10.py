from toma import *
carga('CasaJimInterior')
ev('AC.KickStarter.actionListManager.KillAllLists(); AC.KickStarter.dialog.KillDialog(true,true); var c=AC.KickStarter.playerInput.activeConversation; if(c) AC.KickStarter.playerInput.EndConversation(); return AC.KickStarter.stateHandler.gameState.ToString();')
grabar('jim',430,'''var jim=UnityEngine.GameObject.Find("Jim")?UnityEngine.GameObject.Find("Jim").GetComponentInChildren<UnityEngine.Animator>():null; foreach(var q in UnityEngine.Object.FindObjectsByType<AC.NPC>(UnityEngine.FindObjectsInactive.Include)) if(q.name=="Jim") jim=q.GetComponentInChildren<UnityEngine.Animator>();
AC.ActionList sal=null; foreach(var q in UnityEngine.Object.FindObjectsByType<AC.ActionList>(UnityEngine.FindObjectsInactive.Include)) if(q.name=="Jim y Frames: saludo") sal=q;
var A0=new UnityEngine.Vector3(-6.05f,-2.68f,0); var A1=marker("Marker charla Jim").transform.position; p.Teleport(A0); p.SetLookDirection(UnityEngine.Vector3.right,true); jim.Play("idle",0,8.5f/135f);
UnityEngine.Vector2 op=new UnityEngine.Vector2(300,430); bool lle=false,abierta=false; int na=-1,ne=-1,nl=-1,nr=-1; string ult=""; UnityEngine.Vector2 ini=new UnityEngine.Vector2(1000,300);''',
'''if(na<0) pos=ini;
 if(n==2) p.MoveAlongPoints(new UnityEngine.Vector3[]{A1},false);
 if(n==10) jim.Play("jim_gira_cristian",0,0);
 if(n>12 && !lle && !p.IsMovingAlongPath()){ lle=true; nl=n; p.SetLookDirection(UnityEngine.Vector3.right,false); sb.AppendLine("#llega "+n+" "+p.transform.position); }
 if(nr<0 && n==44){ nr=n; sal.Interact(1,true); }
 if(nr>0 && n==nr+66){ sal.Kill(); AC.KickStarter.actionListManager.KillAllLists(); AC.KickStarter.dialog.KillDialog(true,true); }
 if(nr>0 && n==nr+70){ abierta=true; jim.Play("idle",0,0); foreach(var c in UnityEngine.Object.FindObjectsByType<AC.Conversation>(UnityEngine.FindObjectsInactive.Include)) if(c.name=="Jim y Frames: charla") c.Interact(); }
 var con=AC.KickStarter.playerInput.activeConversation;
 if(abierta && con!=null && na<0){ na=n; foreach(var m in AC.PlayerMenus.GetMenus()) if(m.IsOn()) foreach(var e in m.elements) if(e is AC.MenuDialogList){ var r=m.GetRectAbsolute(e.GetSlotRectRelative(0)); op=new UnityEngine.Vector2(r.x+r.width*0.22f,1080-(r.y+r.height*0.5f)); ini=pos; sb.AppendLine("#op "+n+" "+op+" slots="+e.GetNumSlots()); } }
 if(na>=0) pos=UnityEngine.Vector2.Lerp(ini,op,suave(n,na+4,na+20));
 if(na>=0 && n==na+46 && con!=null){ con.RunOption(0); ne=n; jim.Play("idle",0,0); }
 var sp0=AC.KickStarter.dialog.GetLatestSpeech(); string tx=sp0!=null?sp0.log.fullText:"";
 if(tx!=ult){ ult=tx; nl=n; sb.AppendLine("#habla "+n+" "+tx); }
 if(ne>0 && tx!="" && n==nl+84 && !tx.StartsWith("La Babosa?")) AC.KickStarter.dialog.KillDialog(true,true);''')
