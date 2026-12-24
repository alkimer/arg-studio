// Importa cris2_talk_R/L/DR_cab115 (scripts/habla_perfil.py) y los pone en Talk_R, Talk_L y Talk_DR, que mostraban el Idle.
// Copia la importación y el pivote del sprite quieto de cada dirección. No toca otros estados.
if (UnityEditor.EditorApplication.isPlaying) return "salir de Play primero";
var sb = new System.Text.StringBuilder(); string raiz = "Assets/ARG2026/Characters/Tocho/Sprites/Animaciones_v2/", clips = "Assets/ARG2026/Cristian2dPlayer/v2/";
var ctrl = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEditor.Animations.AnimatorController>("Assets/ARG2026/Cristian2dPlayer/CristianPlayer2D.controller");
string[] seq = "00,10,20,30,10,00,21,31,11,01,11,31,22,12,02,22,02,02,12,32,21,11,01,21,31,10,00,20,30,20,13,03,13,33,23,00,20,30,10,30,21,11,01,01,11,22,32,02,21,11,31,21,10,00,00".Split(',');
UnityEditor.AssetDatabase.Refresh();
foreach (var d in new[]{"R","L","DR"}) {
  UnityEditor.Animations.AnimatorState st = null; foreach (var c in ctrl.layers[0].stateMachine.states) if (c.state.name == "Talk_" + d) st = c.state;
  if (st == null) return "falta Talk_" + d;
  string nom = "cris2_talk_" + d + "_cab115", idle = raiz + "cris2_idle_" + d + "_cab115/cris2_idle_" + d + "_cab115_00.png";
  var ref0 = (UnityEditor.TextureImporter)UnityEditor.AssetImporter.GetAtPath(idle); var rs = new UnityEditor.TextureImporterSettings(); ref0.ReadTextureSettings(rs);
  foreach (var k in new System.Collections.Generic.HashSet<string>(seq)) {
    var ti = (UnityEditor.TextureImporter)UnityEditor.AssetImporter.GetAtPath(raiz + nom + "/" + nom + "_" + k + ".png"); if (ti == null) return "falta " + nom + "_" + k;
    ti.SetTextureSettings(rs); ti.maxTextureSize = ref0.maxTextureSize; ti.textureCompression = ref0.textureCompression; ti.spritePixelsPerUnit = ref0.spritePixelsPerUnit; ti.SaveAndReimport(); }
  var keys = new UnityEditor.ObjectReferenceKeyframe[seq.Length + 1];
  for (int i = 0; i < seq.Length; i++) keys[i] = new UnityEditor.ObjectReferenceKeyframe { time = i / 12f, value = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.Sprite>(raiz + nom + "/" + nom + "_" + seq[i] + ".png") };
  keys[seq.Length] = new UnityEditor.ObjectReferenceKeyframe { time = seq.Length / 12f, value = keys[seq.Length - 1].value };
  string rc = clips + "Talk_" + d + ".anim"; var clip = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.AnimationClip>(rc);
  if (clip == null) { clip = new UnityEngine.AnimationClip(); UnityEditor.AssetDatabase.CreateAsset(clip, rc); }
  clip.ClearCurves(); clip.frameRate = 12;
  UnityEditor.AnimationUtility.SetObjectReferenceCurve(clip, UnityEditor.EditorCurveBinding.PPtrCurve("", typeof(UnityEngine.SpriteRenderer), "m_Sprite"), keys);
  var cs = UnityEditor.AnimationUtility.GetAnimationClipSettings(clip); cs.loopTime = true; UnityEditor.AnimationUtility.SetAnimationClipSettings(clip, cs); UnityEditor.EditorUtility.SetDirty(clip);
  var idleS = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.Sprite>(idle); var s0 = (UnityEngine.Sprite)keys[0].value;
  sb.AppendLine("Talk_" + d + ": " + (st.motion ? st.motion.name : "-") + " -> " + clip.name + " " + clip.length.ToString("F2") + " s, pivote " + idleS.pivot + " / " + s0.pivot + ", tamaño " + idleS.rect.size + " / " + s0.rect.size);
  st.motion = clip;
}
UnityEditor.EditorUtility.SetDirty(ctrl); UnityEditor.AssetDatabase.SaveAssets(); return sb.ToString();
