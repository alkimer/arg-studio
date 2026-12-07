// CasaJimInterior quedó guardada con 2 copias fantasma de su jerarquía (bug de recarga de dominio, ver memoria
// escenas-fantasma-recarga-dominio). Abre la escena aditiva, borra las raíces de las copias por su fileID local
// (lista COPIAS, calculada del YAML: las dos primeras tandas de 19 raíces; la tercera es la original: sus fileIDs
// coinciden con los de las otras escenas, todas hechas de la misma plantilla), pone la reducción vertical del taller en el
// SceneSettings original y guarda SOLO esta escena.
if (UnityEditor.EditorApplication.isPlaying) return "PLAYING";
// Las copias son las primeras 38 raíces (2 tandas de 19, en el orden de SceneRoots del YAML); la original es la
// tercera: sus fileIDs coinciden con los de las otras escenas, todas hechas de la misma plantilla. Se verifica que
// el GameEngine que queda sea el de la original.
const ulong GAME_ENGINE_ORIGINAL = 1741682856711667800UL;
var path = "Assets/ARG2026/Scenes/CasaJimInterior.unity";
var sc = UnityEngine.SceneManagement.SceneManager.GetSceneByPath(path);
bool abierta = sc.IsValid() && sc.isLoaded;   // si ya está abierta, se trabaja sobre esa (abrirla de nuevo duplica)
if (!abierta) sc = UnityEditor.SceneManagement.EditorSceneManager.OpenScene(path, UnityEditor.SceneManagement.OpenSceneMode.Additive);
var sb = new System.Text.StringBuilder(); int borradas = 0;
var todas = sc.GetRootGameObjects();
if (todas.Length != 57 || UnityEditor.GlobalObjectId.GetGlobalObjectIdSlow(todas[54]).targetObjectId != GAME_ENGINE_ORIGINAL) return "no es el estado esperado: " + todas.Length + " raíces";
for (int i = 0; i < 38; i++) { UnityEngine.Object.DestroyImmediate(todas[i]); borradas++; }
var raices = sc.GetRootGameObjects();
var nombres = new System.Collections.Generic.Dictionary<string,int>();
foreach (var r in raices) { nombres.TryGetValue(r.name, out var c); nombres[r.name] = c + 1; }
int dup = 0; foreach (var kv in nombres) if (kv.Value > 1) { dup++; sb.Append("DUP " + kv.Key + " x" + kv.Value + " "); }
AC.SceneSettings ss = null; int nss = 0;
foreach (var r in raices) foreach (var s in r.GetComponentsInChildren<AC.SceneSettings>(true)) { ss = s; nss++; }
string res = "borradas " + borradas + ", raíces " + raices.Length + ", SceneSettings " + nss + " " + sb;
if (dup == 0 && nss == 1 && borradas == 38 && UnityEditor.GlobalObjectId.GetGlobalObjectIdSlow(ss.gameObject).targetObjectId == GAME_ENGINE_ORIGINAL) {
  ss.overrideVerticalReductionFactor = true; ss.verticalReductionFactor = 0.65f; UnityEditor.EditorUtility.SetDirty(ss);
  UnityEditor.SceneManagement.EditorSceneManager.MarkSceneDirty(sc);
  res += " guardada=" + UnityEditor.SceneManagement.EditorSceneManager.SaveScene(sc);
} else res += " NO SE GUARDA";
if (!abierta) UnityEditor.SceneManagement.EditorSceneManager.CloseScene(sc, true);
return res;
