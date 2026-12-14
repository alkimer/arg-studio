// Wipi de espaldas hablando por el teléfono público de lo de Jim (2026-12-14).
// 1. Importa la hoja wipi_telefono_sheet.png (de scripts/sprites_wipi_telefono.py) como Multiple, con el
//    mismo PPU (191) y la compresión del idle de Wipi, y arma wipi_telefono.anim (24 fps, loop).
// 2. Crea WipiTelefono.controller con un solo estado (Wipi.controller también lo usa la casa de los padres:
//    no se toca).
// 3. En CasaJimExterior (Wipi pasa a la capa Personajes, orden −223, encima de las dos cabinas) (abierta ADITIVA, no pisa la escena del autor): «wipi-repisa» pasa a usar ese
//    controller, y se agrega «cabina sin tubo», hija de «Wipi (teléfono)», encima de la cabina: como el
//    Object: Visibility de Wipi lleva affect children, el tubo desaparece del aparato cuando Wipi está.
if (UnityEditor.EditorApplication.isPlaying) return "salir de Play primero";
var sb = new System.Text.StringBuilder();
string hoja = "Assets/ARG2026/Characters/Wipi/Sprites/wipi_telefono_sheet.png";
string rclip = "Assets/ARG2026/Characters/Wipi/Animaciones/wipi_telefono.anim";
string rctrl = "Assets/ARG2026/Characters/Wipi/Animaciones/WipiTelefono.controller";
string cabSin = "Assets/ARG2026/Scenes/Visuals/CasaJimExterior/telefono-publico-entel-cabina-atardecer-sin-tubo.png";
string escena = "Assets/ARG2026/Scenes/CasaJimExterior.unity";
const int N = 146, COLS = 16, CW = 468, CH = 388, H = 3880;
const float PX = 0.4081197f, PY = 0.0360825f, FPS = 24f;

UnityEditor.AssetDatabase.Refresh();
var ti = (UnityEditor.TextureImporter)UnityEditor.AssetImporter.GetAtPath(hoja);
if (ti == null) return "falta " + hoja;
ti.textureType = UnityEditor.TextureImporterType.Sprite;
ti.spriteImportMode = UnityEditor.SpriteImportMode.Multiple;
ti.spritePixelsPerUnit = 191;
ti.mipmapEnabled = false;
ti.alphaIsTransparency = true;
ti.filterMode = UnityEngine.FilterMode.Bilinear;
ti.maxTextureSize = 8192;
ti.textureCompression = UnityEditor.TextureImporterCompression.CompressedHQ;
var st = new UnityEditor.TextureImporterSettings(); ti.ReadTextureSettings(st);
st.spriteMeshType = UnityEngine.SpriteMeshType.FullRect; ti.SetTextureSettings(st);
var metas = new UnityEditor.SpriteMetaData[N];
for (int i = 0; i < N; i++) {
  int x = (i % COLS) * CW, y = H - (i / COLS) * CH - CH;
  metas[i] = new UnityEditor.SpriteMetaData { name = "wipi_telefono_" + i.ToString("000"), rect = new UnityEngine.Rect(x, y, CW, CH),
    alignment = (int)UnityEngine.SpriteAlignment.Custom, pivot = new UnityEngine.Vector2(PX, PY) };
}
#pragma warning disable 618
ti.spritesheet = metas;
#pragma warning restore 618
ti.SaveAndReimport();

var sprites = new System.Collections.Generic.Dictionary<string, UnityEngine.Sprite>();
foreach (var o in UnityEditor.AssetDatabase.LoadAllAssetsAtPath(hoja)) if (o is UnityEngine.Sprite s) sprites[s.name] = s;
var keys = new UnityEditor.ObjectReferenceKeyframe[N + 1];
for (int i = 0; i < N; i++) keys[i] = new UnityEditor.ObjectReferenceKeyframe { time = i / FPS, value = sprites["wipi_telefono_" + i.ToString("000")] };
keys[N] = new UnityEditor.ObjectReferenceKeyframe { time = N / FPS, value = keys[N - 1].value };
var clip = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.AnimationClip>(rclip);
if (clip == null) { clip = new UnityEngine.AnimationClip(); UnityEditor.AssetDatabase.CreateAsset(clip, rclip); }
clip.ClearCurves(); clip.frameRate = FPS;
UnityEditor.AnimationUtility.SetObjectReferenceCurve(clip, UnityEditor.EditorCurveBinding.PPtrCurve("", typeof(UnityEngine.SpriteRenderer), "m_Sprite"), keys);
var cs = UnityEditor.AnimationUtility.GetAnimationClipSettings(clip); cs.loopTime = true; UnityEditor.AnimationUtility.SetAnimationClipSettings(clip, cs);
UnityEditor.EditorUtility.SetDirty(clip);
sb.Append("clip " + clip.length.ToString("F2") + " s, " + sprites.Count + " sprites\n");

var ctrl = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEditor.Animations.AnimatorController>(rctrl);
if (ctrl == null) ctrl = UnityEditor.Animations.AnimatorController.CreateAnimatorControllerAtPathWithClip(rctrl, clip);
else ctrl.layers[0].stateMachine.defaultState.motion = clip;
ctrl.layers[0].stateMachine.defaultState.name = "wipi_telefono";
UnityEditor.EditorUtility.SetDirty(ctrl);

// Cabina sin tubo: mismas opciones que la cabina original
var tiC = (UnityEditor.TextureImporter)UnityEditor.AssetImporter.GetAtPath(cabSin);
var tiO = (UnityEditor.TextureImporter)UnityEditor.AssetImporter.GetAtPath("Assets/ARG2026/Scenes/Visuals/CasaJimExterior/telefono-publico-entel-cabina-atardecer.png");
var stO = new UnityEditor.TextureImporterSettings(); tiO.ReadTextureSettings(stO);
tiC.SetTextureSettings(stO);
tiC.textureType = UnityEditor.TextureImporterType.Sprite; tiC.spriteImportMode = UnityEditor.SpriteImportMode.Single;
tiC.maxTextureSize = tiO.maxTextureSize; tiC.textureCompression = UnityEditor.TextureImporterCompression.CompressedHQ;
tiC.SaveAndReimport();
var spCab = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.Sprite>(cabSin);
UnityEditor.AssetDatabase.SaveAssets();

// Escena
var sc = UnityEngine.SceneManagement.SceneManager.GetSceneByPath(escena);
bool yaAbierta = sc.isLoaded;
if (yaAbierta && sc.isDirty) return sb + "CasaJimExterior está abierta con cambios sin guardar: no la toco";
if (!yaAbierta) sc = UnityEditor.SceneManagement.EditorSceneManager.OpenScene(escena, UnityEditor.SceneManagement.OpenSceneMode.Additive);
UnityEngine.Transform wipiTel = null, repisa = null, cabina = null;
foreach (var raiz in sc.GetRootGameObjects())
  foreach (var t in raiz.GetComponentsInChildren<UnityEngine.Transform>(true)) {
    if (t.name == "Wipi (teléfono)") wipiTel = t;
    if (t.name == "wipi-repisa") repisa = t;
    if (t.name == "telefono-publico-entel-cabina-completa") cabina = t;
  }
if (wipiTel == null || repisa == null || cabina == null) return sb + "no encontré los objetos";
var an = repisa.GetComponent<UnityEngine.Animator>(); an.runtimeAnimatorController = ctrl;
var srW = repisa.GetComponent<UnityEngine.SpriteRenderer>();
srW.sprite = sprites["wipi_telefono_000"];
// Wipi estaba en la capa Default, que se dibuja debajo de Personajes (la de la cabina): no se veía.
srW.sortingLayerName = "Personajes"; srW.sortingOrder = -223;
var viejo = wipiTel.Find("cabina sin tubo"); if (viejo != null) UnityEngine.Object.DestroyImmediate(viejo.gameObject);
var go = new UnityEngine.GameObject("cabina sin tubo");
go.transform.SetParent(wipiTel, false);
go.transform.position = cabina.position; go.transform.rotation = cabina.rotation;
var ls = cabina.lossyScale; var ps = wipiTel.lossyScale;
go.transform.localScale = new UnityEngine.Vector3(ls.x / ps.x, ls.y / ps.y, 1);
var srO = cabina.GetComponent<UnityEngine.SpriteRenderer>();
var sr = go.AddComponent<UnityEngine.SpriteRenderer>();
sr.sprite = spCab; sr.sharedMaterial = srO.sharedMaterial; sr.color = srO.color;
sr.sortingLayerID = srO.sortingLayerID; sr.sortingOrder = srO.sortingOrder + 1;
sr.enabled = repisa.GetComponent<UnityEngine.SpriteRenderer>().enabled;
sb.Append("cabina sin tubo en " + go.transform.position + " orden " + sr.sortingOrder + " visible " + sr.enabled + "\n");
UnityEditor.SceneManagement.EditorSceneManager.MarkSceneDirty(sc);
UnityEditor.SceneManagement.EditorSceneManager.SaveScene(sc);
if (!yaAbierta) UnityEditor.SceneManagement.EditorSceneManager.CloseScene(sc, true);
sb.Append("escena guardada\n");
return sb.ToString();
