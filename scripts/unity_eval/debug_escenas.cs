// Regenera los botones de escenas del menú Debug (pestaña ESCENAS): una ActionList por escena, que cambia POR NOMBRE.
// Por número no sirve: el perfil de build activo (Assets/Settings/Build Profiles) tiene su propia lista y su propio
// orden, y el número de cada escena cambia según qué perfil esté activo (2026-12-07: «López Lecube» llevaba al pasillo).
// Correr con Unity fuera de Play, desde ~/UnityProjects/ARG2026:
//   unity command script eval --code "$(cat scripts/unity_eval/debug_escenas.cs)" --result-only
// Escena nueva = una línea más en «escenas».
if (UnityEditor.EditorApplication.isPlaying) return "PLAYING";
string dir="Assets/ARG2026/ActionLists/Debug";
var escenas=new (string escena,string etiqueta)[]{
 ("Morgue","> Morgue"),
 ("EstacionFelipeSola","> Estacion Felipe Sola"),
 ("CasaPadresCristianFrente","> Casa de los padres: frente"),
 ("CasaPadresCristianInterior","> Casa de los padres: interior"),
 ("CasaJimExterior","> Casa de Jim: exterior"),
 ("CasaJimInterior","> Casa de Jim: interior"),
 ("PasilloCasaJim","> Pasillo de la casa de Jim"),
 ("IglesiaLopezLecubeExterior","> Iglesia Lopez Lecube: frente"),
 ("IglesiaLopezLecubeInterior","> Iglesia Lopez Lecube: interior")};
var mm=AC.KickStarter.menuManager; var de=mm.menus.Find(x=>x.title=="DebugEscenas");
var rp=typeof(AC.MenuElement).GetField("relativePosition",System.Reflection.BindingFlags.NonPublic|System.Reflection.BindingFlags.Instance);
var sb=new System.Text.StringBuilder();
for(int i=0;i<escenas.Length;i++){
 var e=escenas[i]; string p=dir+"/Debug_Ir_"+e.escena+".asset";
 if(UnityEditor.AssetDatabase.LoadAssetAtPath<AC.ActionListAsset>(p)!=null) UnityEditor.AssetDatabase.DeleteAsset(p);
 var a=UnityEngine.ScriptableObject.CreateInstance<AC.ActionListAsset>(); a.actionListType=AC.ActionListType.RunInBackground; UnityEditor.AssetDatabase.CreateAsset(a,p);
 var off=AC.ActionMenuState.CreateNew_TurnOffMenu("DebugEscenas",false,false);
 var sw=UnityEngine.ScriptableObject.CreateInstance<AC.ActionScene>(); sw.chooseSceneBy=AC.ChooseSceneBy.Name; sw.sceneName=e.escena; sw.forceReload=true;
 off.endings=new System.Collections.Generic.List<AC.ActionEnd>{new AC.ActionEnd(1)}; sw.endings=new System.Collections.Generic.List<AC.ActionEnd>{new AC.ActionEnd(true)};
 foreach(var ac in new AC.Action[]{off,sw}){ ac.hideFlags=UnityEngine.HideFlags.HideInHierarchy; UnityEditor.AssetDatabase.AddObjectToAsset(ac,a); a.actions.Add(ac); }
 UnityEditor.EditorUtility.SetDirty(a);
 var b=(AC.MenuButton)de.elements.Find(x=>x.title=="Escena"+(i+1));
 if(b==null){ var b1=(AC.MenuButton)de.elements.Find(x=>x.title=="Escena1"); b=(AC.MenuButton)b1.DuplicateSelf(true,false); b.title="Escena"+(i+1); int id=0; foreach(var x in de.elements) id=UnityEngine.Mathf.Max(id,x.ID+1); b.ID=id; rp.SetValue(b,new UnityEngine.Vector2(2f,10f+7.5f*i)); b.hideFlags=UnityEngine.HideFlags.HideInHierarchy; UnityEditor.AssetDatabase.AddObjectToAsset(b,mm); de.elements.Add(b); }
 b.label=e.etiqueta; b.lineID=-1; b.buttonClickType=AC.AC_ButtonClickType.RunActionList; b.actionList=a; b.parameterID=-1;
 sb.AppendLine(b.title+" -> "+a.name);
}
UnityEditor.EditorUtility.SetDirty(mm);
UnityEditor.AssetDatabase.SaveAssets();
return sb.ToString();
