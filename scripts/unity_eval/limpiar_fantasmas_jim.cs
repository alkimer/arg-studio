// CasaJimInterior quedó guardada con 2 copias fantasma de su jerarquía (bug de recarga de dominio, ver memoria
// escenas-fantasma-recarga-dominio). Abre la escena aditiva, borra las raíces de las copias por su fileID local
// (lista COPIAS, calculada del YAML: juegos A y C, idénticos entre sí), pone la reducción vertical del taller en el
// SceneSettings original y guarda SOLO esta escena.
if (UnityEditor.EditorApplication.isPlaying) return "PLAYING";
var copias = new System.Collections.Generic.HashSet<ulong>(new ulong[]{ //COPIAS
2019507729UL, 1090955445UL, 269029973UL, 1194378212UL, 89626370UL, 2140475240UL, 1482901704UL, 1351547404UL, 1780938767UL, 410498149UL, 79947175UL, 724792863UL, 329380148UL, 1046232350UL, 1390734787UL, 1775843485UL, 1974302721UL, 784217537UL, 1633723833UL, 73204435UL, 73225755UL, 423511506UL, 131392766UL, 133987310UL, 813685525UL, 287810299UL, 1150024121UL, 1170555007UL, 476577109UL, 1324168182UL, 493414281UL, 749415567UL, 1582542592UL, 1035983600UL, 1074214334UL, 1741682856711183480UL, 5815634885041560127UL, 6530168121741168488UL
});
var path = "Assets/ARG2026/Scenes/CasaJimInterior.unity";
var sc = UnityEditor.SceneManagement.EditorSceneManager.OpenScene(path, UnityEditor.SceneManagement.OpenSceneMode.Additive);
var sb = new System.Text.StringBuilder(); int borradas = 0;
foreach (var r in sc.GetRootGameObjects()) {
  var id = UnityEditor.GlobalObjectId.GetGlobalObjectIdSlow(r).targetObjectId;
  if (copias.Contains(id)) { UnityEngine.Object.DestroyImmediate(r); borradas++; }
}
var raices = sc.GetRootGameObjects();
var nombres = new System.Collections.Generic.Dictionary<string,int>();
foreach (var r in raices) { nombres.TryGetValue(r.name, out var c); nombres[r.name] = c + 1; }
int dup = 0; foreach (var kv in nombres) if (kv.Value > 1) { dup++; sb.Append("DUP " + kv.Key + " x" + kv.Value + " "); }
AC.SceneSettings ss = null; int nss = 0;
foreach (var r in raices) foreach (var s in r.GetComponentsInChildren<AC.SceneSettings>(true)) { ss = s; nss++; }
string res = "borradas " + borradas + ", raíces " + raices.Length + ", SceneSettings " + nss + " " + sb;
if (dup == 0 && nss == 1 && borradas == 38) {
  ss.overrideVerticalReductionFactor = true; ss.verticalReductionFactor = 0.65f; UnityEditor.EditorUtility.SetDirty(ss);
  UnityEditor.SceneManagement.EditorSceneManager.MarkSceneDirty(sc);
  res += " guardada=" + UnityEditor.SceneManagement.EditorSceneManager.SaveScene(sc);
} else res += " NO SE GUARDA";
UnityEditor.SceneManagement.EditorSceneManager.CloseScene(sc, true);
return res;
