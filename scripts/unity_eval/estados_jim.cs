// ⚫ SUPERADO 2026-12-08: el autor descartó las caminatas del taller de Jim; lo deshace quitar_anim_jim.cs. No correr.
// Estados del Animator de Cristian para el taller de Jim (cámara a ~28°): WalkJim_<dir> e IdleJim_<dir>.
// AC los usa cuando la ActionList Cristian_AnimPorEscena pone «WalkJim»/«IdleJim» como animaciones estándar.
// D y U los conecta unity_v2_import.py (walk_D28, idle_D28, walk_U28, idle_U28); el resto reusa Walk_<dir>/Idle_<dir>.
if (UnityEditor.EditorApplication.isPlaying) return "PLAYING";
var ctrl = UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEditor.Animations.AnimatorController>("Assets/ARG2026/Cristian2dPlayer/CristianPlayer2D.controller");
var sm = ctrl.layers[0].stateMachine;
System.Func<string, UnityEditor.Animations.AnimatorState> buscar = n => { foreach (var s in sm.states) if (s.state.name == n) return s.state; return null; };
var sb = new System.Text.StringBuilder();
string[] dirs = { "D", "DR", "R", "UR", "U", "UL", "L", "DL" };
int fila = 0;
foreach (var tipo in new[] { "Walk", "Idle" }) {
  int col = 0;
  foreach (var d in dirs) {
    string n = tipo + "Jim_" + d;
    var st = buscar(n);
    if (st == null) { st = sm.AddState(n, new UnityEngine.Vector3(900 + 220 * col, 600 + 70 * fila, 0)); sb.Append("+"); }
    if (d != "D" && d != "U" || st.motion == null) st.motion = buscar(tipo + "_" + d).motion;
    st.speed = 1; st.writeDefaultValues = buscar(tipo + "_" + d).writeDefaultValues;
    sb.Append(n + "→" + (st.motion ? st.motion.name : "null") + " ");
    col++;
  }
  fila++;
}
UnityEditor.EditorUtility.SetDirty(ctrl); UnityEditor.AssetDatabase.SaveAssets();
return sb.ToString();
