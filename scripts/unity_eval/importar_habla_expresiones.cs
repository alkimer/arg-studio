// 2026-12-21: Talk_D con expresiones de AC. Clips 0-3: neutral, desconcertado, fastidiado, pensativo; 4-5: los sonrientes
// de antes (Contento). HablaAlAzar.grupos elige el grupo según la expresión de Cristian. Además prende las expresiones
// en el prefab del jugador. Idempotente.
// Importa los clips cortos de hablar de Cristian y arma el estado Talk_<D> como Blend Tree 1D
// (parámetro HablaVariante, umbrales 0, 1, 2…) con el comportamiento HablaAlAzar, que elige un clip al azar
// cada vez que termina el anterior. AC sigue pidiendo Talk_<D> por nombre; no se agregan estados ni transiciones.
// Las llamadas van al final: Habla("DL", new[]{"cris2_talk_DL_a_cab115", ...}, new[]{n, ...}, new[]{px, ...}, new[]{py, ...}, fps).
if (UnityEditor.EditorApplication.isPlaying) return "salir de Play primero";
var sb = new System.Text.StringBuilder();
string raiz = "Assets/ARG2026/Characters/Tocho/Sprites/Animaciones_v2/";
string clips = "Assets/ARG2026/Cristian2dPlayer/v2/";
var ctrl = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEditor.Animations.AnimatorController>("Assets/ARG2026/Cristian2dPlayer/CristianPlayer2D.controller");
const string PARAM = "HablaVariante";
if (!System.Linq.Enumerable.Any(ctrl.parameters, p => p.name == PARAM)) ctrl.AddParameter(PARAM, UnityEngine.AnimatorControllerParameterType.Float);
UnityEditor.AssetDatabase.Refresh();

System.Func<string, int, float, float, float, UnityEngine.AnimationClip> Clip = (nombre, n, px, py, fps) => {
  UnityEditor.AssetDatabase.StartAssetEditing();
  try {
    for (int k = 0; k < n; k++) {
      string ruta = raiz + nombre + "/" + nombre + "_" + k.ToString("00") + ".png";
      var ti = (UnityEditor.TextureImporter)UnityEditor.AssetImporter.GetAtPath(ruta);
      if (ti == null) { sb.Append("falta " + ruta + "\n"); continue; }
      ti.textureType = UnityEditor.TextureImporterType.Sprite;
      ti.spriteImportMode = UnityEditor.SpriteImportMode.Single;
      ti.spritePixelsPerUnit = 100;
      ti.mipmapEnabled = false;
      ti.alphaIsTransparency = true;
      ti.filterMode = UnityEngine.FilterMode.Bilinear;
      ti.maxTextureSize = 2048;
      ti.textureCompression = UnityEditor.TextureImporterCompression.CompressedHQ;
      var st = new UnityEditor.TextureImporterSettings(); ti.ReadTextureSettings(st);
      st.spriteAlignment = (int)UnityEngine.SpriteAlignment.Custom; st.spritePivot = new UnityEngine.Vector2(px, py);
      st.spriteMeshType = UnityEngine.SpriteMeshType.FullRect;
      ti.SetTextureSettings(st);
      ti.SaveAndReimport();
    }
  } finally { UnityEditor.AssetDatabase.StopAssetEditing(); }
  var keys = new UnityEditor.ObjectReferenceKeyframe[n + 1];
  for (int k = 0; k < n; k++) keys[k] = new UnityEditor.ObjectReferenceKeyframe { time = k / fps, value = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.Sprite>(raiz + nombre + "/" + nombre + "_" + k.ToString("00") + ".png") };
  keys[n] = new UnityEditor.ObjectReferenceKeyframe { time = n / fps, value = keys[n - 1].value };   // sostiene el último cuadro su tiempo completo
  string rclip = clips + nombre.Replace("cris2_talk", "Talk").Replace("_cab115", "") + ".anim";
  var clip = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.AnimationClip>(rclip);
  if (clip == null) { clip = new UnityEngine.AnimationClip(); UnityEditor.AssetDatabase.CreateAsset(clip, rclip); }
  clip.ClearCurves(); clip.frameRate = fps;
  UnityEditor.AnimationUtility.SetObjectReferenceCurve(clip, UnityEditor.EditorCurveBinding.PPtrCurve("", typeof(UnityEngine.SpriteRenderer), "m_Sprite"), keys);
  var cs = UnityEditor.AnimationUtility.GetAnimationClipSettings(clip); cs.loopTime = true; UnityEditor.AnimationUtility.SetAnimationClipSettings(clip, cs);
  UnityEditor.EditorUtility.SetDirty(clip);
  sb.Append(nombre + ": " + n + " cuadros, " + rclip + " (" + clip.length.ToString("F2") + " s)\n");
  return clip;
};

System.Action<string, string[], int[], float[], float[], float> Habla = (dir, nombres, ns, pxs, pys, fps) => {
  string estado = "Talk_" + dir;
  UnityEditor.Animations.AnimatorState st = null;
  foreach (var capa in ctrl.layers) foreach (var cs2 in capa.stateMachine.states) if (cs2.state.name == estado) st = cs2.state;
  if (st == null) { sb.Append("no está el estado " + estado + "\n"); return; }
  string rArbol = clips + estado + "_azar.asset";
  UnityEditor.AssetDatabase.DeleteAsset(rArbol);
  foreach (var b in st.behaviours) if (b is HablaAlAzar) UnityEngine.Object.DestroyImmediate(b, true);
  if (nombres.Length == 1) {   // un solo clip: se repite en bucle, sin Blend Tree ni sorteo
    st.motion = Clip(nombres[0], ns[0], pxs[0], pys[0], fps); st.speed = 1f;
    sb.Append(estado + ": un clip en bucle\n");
    return;
  }
  var arbol = new UnityEditor.Animations.BlendTree { name = estado + " al azar", blendType = UnityEditor.Animations.BlendTreeType.Simple1D, blendParameter = PARAM, useAutomaticThresholds = false };
  UnityEditor.AssetDatabase.CreateAsset(arbol, rArbol);
  for (int i = 0; i < nombres.Length; i++) arbol.AddChild(Clip(nombres[i], ns[i], pxs[i], pys[i], fps), i);
  st.motion = arbol;
  st.speed = 1f;
  var h = st.AddStateMachineBehaviour<HablaAlAzar>();
  h.parametro = PARAM; h.cantidad = nombres.Length;
  UnityEditor.EditorUtility.SetDirty(arbol);
  sb.Append(estado + ": Blend Tree con " + nombres.Length + " clips + HablaAlAzar\n");
};

// <<LLAMADAS>>
Habla("D", new[]{"cris2_talk_D_neutral_cab115", "cris2_talk_D_desconcertado_cab115", "cris2_talk_D_fastidiado_cab115", "cris2_talk_D_pensativo_cab115", "cris2_talk_D_cab115", "cris2_talk_D_b_cab115"}, new[]{77, 77, 77, 77, 36, 47}, new[]{0.49731f, 0.5f, 0.49731f, 0.49597f, 0.49605f, 0.49866f}, new[]{0.00341f, 0.00341f, 0.00597f, 0.00342f, 0.00512f, 0.00342f}, 12f);
const string GRUPOS = "Neutral:0|Desconcertado:1|Fastidiado:2|Pensativo:3|Contento:4,5";
foreach (var capa in ctrl.layers) foreach (var cs3 in capa.stateMachine.states) if (cs3.state.name == "Talk_D")
  foreach (var b in cs3.state.behaviours) if (b is HablaAlAzar hz) { hz.grupos = GRUPOS; UnityEditor.EditorUtility.SetDirty(hz); }
UnityEditor.EditorUtility.SetDirty(ctrl);
// expresiones en el prefab de Cristian (mismo orden que GRUPOS: Neutral es la de ID 0)
string rp = "Assets/ARG2026/Cristian2dPlayer/CristianPlayer2D.prefab";
var raizP = UnityEditor.PrefabUtility.LoadPrefabContents(rp);
var pj = raizP.GetComponent<AC.Player>();
pj.useExpressions = true;
foreach (var nom in new[]{"Neutral", "Desconcertado", "Fastidiado", "Pensativo", "Contento"}) {
  bool hay = false; foreach (var ex in pj.expressions) if (ex.label == nom) hay = true;
  if (hay) continue;
  var ids = new System.Collections.Generic.List<int>(); foreach (var ex in pj.expressions) ids.Add(ex.ID);
  var nueva = new AC.Expression(ids.ToArray()); nueva.label = nom; pj.expressions.Add(nueva);
}
string lista = ""; foreach (var ex in pj.expressions) lista += ex.ID + "=" + ex.label + " ";
UnityEditor.PrefabUtility.SaveAsPrefabAsset(raizP, rp);
UnityEditor.PrefabUtility.UnloadPrefabContents(raizP);
UnityEditor.AssetDatabase.SaveAssets();
sb.Append("expresiones: " + lista + "\n");
return sb.ToString();
