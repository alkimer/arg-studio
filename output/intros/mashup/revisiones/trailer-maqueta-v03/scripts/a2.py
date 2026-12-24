from toma import *
def hito(n):
    ev('AC.AdvGame.RunActionListAsset(UnityEditor.AssetDatabase.LoadAssetAtPath<AC.ActionListAsset>("Assets/ARG2026/ActionLists/Debug/Debug_Hito_'+n+'.asset")); return "hito";'); time.sleep(8)
    ev('AC.Options.SetLanguage(1); return "";',True)
if __name__=='__main__':
    play('CasaPadresCristianFrente'); hito('LopezLecube'); ev(open(S+'diag.cs').read()); ev(open(S+'listas.cs').read())
    grabar('church',130,'p.Teleport(marker("Default PlayerStart").transform.position); p.SetLookDirection(UnityEngine.Vector3.right,true);',
     '''pos=UnityEngine.Vector2.Lerp(new UnityEngine.Vector2(1150,200),pant(hs("puerta_iglesia").GetIconPosition()),suave(n,0,14)); if(n==17) AC.KickStarter.playerInteraction.UseHotspot(hs("puerta_iglesia"),0);''')
    hito('BuscarGasoil'); ev(open(S+'diag.cs').read())
    ev('AC.GlobalVariables.GetVariable(25).BooleanValue=true; return "JimSaludado";',True); carga('CasaJimInterior'); ev(open(S+'diag.cs').read()); ev(open(S+'listas.cs').read()); foto('jim')
