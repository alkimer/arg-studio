from toma import *
play('CasaPadresCristianFrente')
ev(open(S+'listas.cs').read())
grabar('house',150,'p.Teleport(marker("Default PlayerStart").transform.position); p.SetLookDirection(UnityEngine.Vector3.right,true); pos=pant(new UnityEngine.Vector3(1.5f,-3.3f,0));',
 '''pos=UnityEngine.Vector2.Lerp(new UnityEngine.Vector2(1250,220),pant(hs("puerta").GetIconPosition()),suave(n,0,16)); if(n==20) AC.KickStarter.playerInteraction.UseHotspot(hs("puerta"),0);''')
