var p=AC.KickStarter.player; p.charState=AC.CharState.Idle; p.ResetBaseClips(); p.SetLookDirection(UnityEngine.Vector3.left,true);
var a=p.spriteChild.GetComponent<UnityEngine.Animator>(); a.Rebind(); a.Update(0f);
var m=AC.PlayerMenus.GetMenuWithName("InventarioIcono"); if(m.RuntimeCanvas) m.RuntimeCanvas.enabled=false;
return p.charState+" canvas="+m.RuntimeCanvas;
