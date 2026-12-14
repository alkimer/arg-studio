// LlamadaIntercomunicadorUI: la imagen fija bajo el video pasa a ser la pose neutra (nadie aprieta), que es
// el primer cuadro del video. Así no salta al abrir el menú, mientras el video arranca (2026-12-14).
if (UnityEditor.EditorApplication.isPlaying) return "salir de Play primero";
string ruta = "Assets/ARG2026/Scenes/Visuals/Morgue/llamada-intercomunicador-neutra.png";
UnityEditor.AssetDatabase.ImportAsset(ruta, UnityEditor.ImportAssetOptions.ForceUpdate);
var ti = (UnityEditor.TextureImporter)UnityEditor.AssetImporter.GetAtPath(ruta);
var ori = (UnityEditor.TextureImporter)UnityEditor.AssetImporter.GetAtPath("Assets/ARG2026/Scenes/Visuals/Morgue/llamada-intercomunicador-pantalla-dividida.png");
ti.textureType = UnityEditor.TextureImporterType.Sprite; ti.spriteImportMode = UnityEditor.SpriteImportMode.Single;
ti.mipmapEnabled = false; ti.maxTextureSize = ori.maxTextureSize; ti.textureCompression = UnityEditor.TextureImporterCompression.CompressedHQ;
ti.SaveAndReimport();
var sp = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.Sprite>(ruta);
string pref = "Assets/ARG2026/UI/LlamadaIntercomunicadorUI.prefab";
var raiz = UnityEditor.PrefabUtility.LoadPrefabContents(pref);
string r = "";
foreach (var img in raiz.GetComponentsInChildren<UnityEngine.UI.Image>(true)) if (img.name == "Imagen") { img.sprite = sp; r = "ok " + sp.name + " max=" + ti.maxTextureSize; }
UnityEditor.PrefabUtility.SaveAsPrefabAsset(raiz, pref);
UnityEditor.PrefabUtility.UnloadPrefabContents(raiz);
return r;
