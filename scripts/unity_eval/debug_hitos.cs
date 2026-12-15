// Regenera las ActionLists de los HITOS del menú Debug (Assets/ARG2026/ActionLists/Debug/Debug_Hito_*.asset).
// Correr con Unity fuera de Play, desde ~/UnityProjects/ARG2026:
//   unity command script eval --code "$(cat scripts/unity_eval/debug_hitos.cs)" --result-only
// Si cambia el recorrido (variables o ítems que se ganan antes de cada hito), editar los arreglos H*/I* y volver a correr.
// La escena va POR NOMBRE: el perfil de build activo tiene su propio orden y el número cambia (2026-12-07).
// H1..H4: globales Boolean que quedan en true en cada hito (acumulativas). I*: ítems del inventario.
if (UnityEditor.EditorApplication.isPlaying) return "PLAYING";
string dir="Assets/ARG2026/ActionLists/Debug";
System.Func<string,System.Collections.Generic.List<AC.Action>,AC.ActionListAsset> mk=(name,acts)=>{
 string p=dir+"/"+name+".asset"; if(UnityEditor.AssetDatabase.LoadAssetAtPath<AC.ActionListAsset>(p)!=null) UnityEditor.AssetDatabase.DeleteAsset(p);
 var a=UnityEngine.ScriptableObject.CreateInstance<AC.ActionListAsset>(); a.actionListType=AC.ActionListType.RunInBackground; UnityEditor.AssetDatabase.CreateAsset(a,p);
 for(int i=0;i<acts.Count;i++){ var ac=acts[i]; ac.hideFlags=UnityEngine.HideFlags.HideInHierarchy; if(ac.endings==null||ac.endings.Count==0) ac.endings=new System.Collections.Generic.List<AC.ActionEnd>{ i==acts.Count-1? new AC.ActionEnd(true): new AC.ActionEnd(i+1)}; UnityEditor.AssetDatabase.AddObjectToAsset(ac,a); a.actions.Add(ac);} UnityEditor.EditorUtility.SetDirty(a); return a; };
// reset: Motor > Fin de juego > Resetear datos (borra variables, inventario y lo que AC recuerda de cada escena)
var rs=UnityEngine.ScriptableObject.CreateInstance<AC.ActionEndGame>(); rs.endGameType=AC.ActionEndGame.AC_EndGameType.ResetData; rs.endings=new System.Collections.Generic.List<AC.ActionEnd>();
var reset=mk("Debug_ResetDatos",new System.Collections.Generic.List<AC.Action>{rs});
int[] H1={3,5,6,7,8,41,48};
int[] H2={12,13,15,16,18,19,20,22,23,28,29,30,31,40,42};
int[] H3={24,32,33,38,49,21,37,25,26,27,64};   // 64 VioLlegadaEstacion: ya llegó a la estación
int[] H4={34};
int[] H5={35,55,56,57,58};   // camioneta cargada, marcas del mapa vistas, en López Lecube (WipiEnTelefono 34 ya volvió a false)
int[] I1={9,5,20,3}; int[] I2={10,14,17,12,13}; int[] I3={10,14,12,18};
var hitos=new (string nombre,string escena,int[][] vars,int[] items,bool hud,bool llamada)[]{
 ("Debug_Hito_InicioFelipeSola","CasaPadresCristianFrente",new[]{H1},I1,false,false),
 ("Debug_Hito_BuscarGasoil","CasaPadresCristianFrente",new[]{H1,H2},Concat(I1,I2),true,false),
 ("Debug_Hito_DistraerChoferEstacion","CasaJimExterior",new[]{H1,H2,H3},Concat(I1,I3),true,false),
 ("Debug_Hito_SacarGasoil","EstacionFelipeSola",new[]{H1,H2,H3,H4},Concat(I1,I3),false,true),
 ("Debug_Hito_LopezLecube","IglesiaLopezLecubeExterior",new[]{H1,H2,H3,H5},Concat(I1,new[]{10,14,12}),true,false)};
var sb=new System.Text.StringBuilder();
foreach(var h in hitos){
 var L=new System.Collections.Generic.List<AC.Action>();
 foreach(var m in new[]{"DebugEscenas","DebugInventario","DebugVariables","DebugHitos"}) L.Add(AC.ActionMenuState.CreateNew_TurnOffMenu(m,false,false));
 var run=AC.ActionRunActionList.CreateNew(reset); run.willWait=true; L.Add(run);
 foreach(var grupo in h.vars) foreach(var v in grupo) L.Add(AC.ActionVarSet.CreateNew_Global(v,true));
 foreach(var it in h.items) L.Add(AC.ActionInventorySet.CreateNew_Add(it));
 var hud=h.hud? AC.ActionMenuState.CreateNew_TurnOnMenu("WipiHUD",true,false): AC.ActionMenuState.CreateNew_TurnOffMenu("WipiHUD",false,false); if(h.hud) hud.changeType=AC.ActionMenuState.MenuChangeType.TurnOnMenu; L.Add(hud);
 var ll=h.llamada? AC.ActionMenuState.CreateNew_TurnOnMenu("LlamadaWipi",true,false): AC.ActionMenuState.CreateNew_TurnOffMenu("LlamadaWipi",false,false); if(h.llamada) ll.changeType=AC.ActionMenuState.MenuChangeType.TurnOnMenu; L.Add(ll);
 var sw=UnityEngine.ScriptableObject.CreateInstance<AC.ActionScene>(); sw.chooseSceneBy=AC.ChooseSceneBy.Name; sw.sceneName=h.escena; sw.forceReload=true; L.Add(sw);
 mk(h.nombre,L); sb.AppendLine(h.nombre+" acciones="+L.Count);
}
// botones del menú DebugHitos: los assets se recrean (GUID nuevo), así que se vuelven a enganchar acá
var mm=AC.KickStarter.menuManager; var dh=mm.menus.Find(x=>x.title=="DebugHitos");
var rp=typeof(AC.MenuElement).GetField("relativePosition",System.Reflection.BindingFlags.NonPublic|System.Reflection.BindingFlags.Instance);
string[] etiquetas={"> 1. Inicio en Felipe Solá (frente de la casa)","> 2. Buscar gasoil (Papá prestó la camioneta)","> 3. DISTRAER CHOFER ESTACIÓN (teléfono de lo de Jim)","> 4. Sacar gasoil (Wipi al teléfono, en la estación)","> 5. López Lecube (frente de la iglesia, camioneta cargada)"};
for(int i=0;i<hitos.Length;i++){
 var b=(AC.MenuButton)dh.elements.Find(x=>x.title=="Hito"+(i+1));
 if(b==null){ var b1=(AC.MenuButton)dh.elements.Find(x=>x.title=="Hito1"); b=(AC.MenuButton)b1.DuplicateSelf(true,false); b.title="Hito"+(i+1); int id=0; foreach(var e in dh.elements) id=UnityEngine.Mathf.Max(id,e.ID+1); b.ID=id; rp.SetValue(b,new UnityEngine.Vector2(2f,10f+7.5f*i)); b.hideFlags=UnityEngine.HideFlags.HideInHierarchy; UnityEditor.AssetDatabase.AddObjectToAsset(b,mm); dh.elements.Add(b); }
 b.label=etiquetas[i]; b.lineID=-1; b.buttonClickType=AC.AC_ButtonClickType.RunActionList;
 b.actionList=UnityEditor.AssetDatabase.LoadAssetAtPath<AC.ActionListAsset>(dir+"/"+hitos[i].nombre+".asset");
 sb.AppendLine(b.title+" -> "+(b.actionList?b.actionList.name:"NULL"));
}
UnityEditor.EditorUtility.SetDirty(mm);
UnityEditor.AssetDatabase.SaveAssets();
return sb.ToString();
int[] Concat(int[] a,int[] b){ var r=new int[a.Length+b.Length]; a.CopyTo(r,0); b.CopyTo(r,a.Length); return r; }
