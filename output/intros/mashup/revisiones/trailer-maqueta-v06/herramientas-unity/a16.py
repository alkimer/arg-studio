from toma import *
play('CasaPadresCristianFrente'); carga('CasaJimInterior')
ev('AC.KickStarter.actionListManager.KillAllLists(); AC.KickStarter.dialog.KillDialog(true,true); AC.GlobalVariables.SetBooleanValue(25,false); return "";')
grabar('jim6',420,'''AC.ActionList os=null; UnityEngine.Animator jim=null; foreach(var q in UnityEngine.Object.FindObjectsByType<AC.ActionList>(UnityEngine.FindObjectsInactive.Include)) if(q.name=="Cutscene: OnStart") os=q; foreach(var q in UnityEngine.Object.FindObjectsByType<AC.NPC>(UnityEngine.FindObjectsInactive.Include)) if(q.name=="Jim") jim=q.GetComponentInChildren<UnityEngine.Animator>();
p.Teleport(new UnityEngine.Vector3(-6.05f,-2.68f,0)); p.SetLookDirection(UnityEngine.Vector3.right,true); jim.Play("idle",0,8.5f/135f);
UnityEngine.Vector2 ini=new UnityEngine.Vector2(1000,300),op=ini; int nh=-1,na=-1,ne=-1,nl=-1; string ult="";''',
'''if(na<0) pos=ini; if(n==0) os.Interact();
 var sp0=AC.KickStarter.dialog.GetLatestSpeech(); string tx=sp0!=null?sp0.log.fullText:""; if(tx!=ult){ ult=tx; nl=n; if(nh<0) nh=n; sb.AppendLine("#habla "+n+" "+tx.Replace(",",";")); }
 if(nh>0&&n==nh+62){ AC.KickStarter.actionListManager.KillAllLists(); AC.KickStarter.dialog.KillDialog(true,true); AC.GlobalVariables.SetBooleanValue(25,true); }
 if(nh>0&&n==nh+66){ jim.Play("idle",0,0); foreach(var c in UnityEngine.Object.FindObjectsByType<AC.Conversation>(UnityEngine.FindObjectsInactive.Include)) if(c.name=="Jim y Frames: charla") c.Interact(); }
 var con=AC.KickStarter.playerInput.activeConversation;
 if(con!=null&&na<0){ na=n; foreach(var m in AC.PlayerMenus.GetMenus()) if(m.IsOn()) foreach(var e in m.elements) if(e is AC.MenuDialogList){ var r=m.GetRectAbsolute(e.GetSlotRectRelative(0)); op=new UnityEngine.Vector2(r.x+r.width*0.22f,1080-(r.y+r.height*0.5f)); sb.AppendLine("#op "+n); } }
 if(na>=0) pos=UnityEngine.Vector2.Lerp(ini,op,suave(n,na+4,na+20));
 if(na>=0&&n==na+54&&con!=null){ con.RunOption(0); ne=n; jim.Play("idle",0,0); }
 if(ne>0&&tx!=""&&n==nl+84&&!tx.StartsWith("La Babosa?")) AC.KickStarter.dialog.KillDialog(true,true);''')
ev('AC.KickStarter.actionListManager.KillAllLists(); AC.KickStarter.dialog.KillDialog(true,true); var c=AC.KickStarter.playerInput.activeConversation; if(c) AC.KickStarter.playerInput.EndConversation(); AC.KickStarter.player.Teleport(new UnityEngine.Vector3(4f,-2.2f,0)); return "";')
time.sleep(1)
grabar('moto6',220,'','if(n==5) AC.KickStarter.playerInteraction.UseHotspot(hs("Frames"),1);')
