from toma import *
ev('return ""+UnityEngine.GameObject.Find("Marker charla Jim").transform.eulerAngles;')
ev('AC.KickStarter.actionListManager.KillAllLists(); AC.KickStarter.dialog.KillDialog(true,true); return "";')
ev('var c=AC.KickStarter.playerInput.activeConversation; if(c) AC.KickStarter.playerInput.EndConversation(); return AC.KickStarter.stateHandler.gameState.ToString();')
grabar('jim',340,'''p.Teleport(marker("Salida a la vereda").transform.position); p.SetLookDirection(UnityEngine.Vector3.right,true);
UnityEngine.Vector2 op=new UnityEngine.Vector2(300,430); bool abierta=false; int na=-1,ne=-1,nj=-1; string ult=""; UnityEngine.Vector2 ini=new UnityEngine.Vector2(1000,300);''',
'''if(n<16) pos=UnityEngine.Vector2.Lerp(ini,pant(hs("Jim").GetIconPosition()),suave(n,0,13));
 if(n==16){ var d=marker("Marker charla Jim").transform.position; p.MoveAlongPoints(AC.KickStarter.navigationManager.navigationEngine.GetPointsArray(p.transform.position,d,p),false); }
 if(n>30 && !abierta && !p.IsMovingAlongPath()){ abierta=true; p.SetLookDirection(UnityEngine.Vector3.right,false); foreach(var c in UnityEngine.Object.FindObjectsByType<AC.Conversation>(UnityEngine.FindObjectsInactive.Include)) if(c.name=="Jim y Frames: charla") c.Interact(); }
 var con=AC.KickStarter.playerInput.activeConversation;
 if(con!=null && na<0){ na=n; foreach(var m in AC.PlayerMenus.GetMenus()) if(m.IsOn()) foreach(var e in m.elements) if(e is AC.MenuDialogList){ var r=m.GetRectAbsolute(e.GetSlotRectRelative(0)); op=new UnityEngine.Vector2(r.x+r.width*0.22f,1080-(r.y+r.height*0.5f)); ini=pos; sb.AppendLine("#op "+op+" slots="+e.GetNumSlots()); } }
 if(na>=0) pos=UnityEngine.Vector2.Lerp(ini,op,suave(n,na+4,na+20));
 if(na>=0 && n==na+54 && con!=null){ con.RunOption(0); ne=n; }
 var sp0=AC.KickStarter.dialog.GetLatestSpeech(); string tx=sp0!=null?sp0.log.fullText:"";
 if(ne>0 && tx!=ult){ ult=tx; nj=n; sb.AppendLine("#habla "+n+" "+tx); }
 if(ne>0 && nj>0 && n==nj+84 && !tx.StartsWith("La Babosa?")) AC.KickStarter.dialog.KillDialog(true,true);''')
