// Cutscene SOLO PARA GRABAR el reencuentro CORTO con Wipi (prueba de Marco, 23/12/2026): «recortale todo y dejá solo
// cuando ya Cristian está agachado al lado de Wipi y ella le dice "No hard feelings! All green bro!" y se abrazan».
// Es la v02 (scripts/unity_eval/cutscene_reencuentro_wipi_v02.cs: entrada, caminata, agacharse, levantar la vista) con
// una sola línea, y el video se recorta desde que Cristian queda en cuclillas. Cambios:
// · La línea usa WipiNoHardFeelings (scripts/unity_eval/importar_lipsync_wipi_v01.cs): lipsync cuadro a cuadro con la voz
//   y, al final, la cola del idle girado (cuadros 51-59, sin mover la boca), que termina justo antes del cuadro 0 del idle, el que trae el abrazo. Una sola
//   PlayCustom: sin cortes de pose entre «No hard feelings!» y «All green bro!».
// · En el abrazo Wipi pasa a WipiMacetaAbrazo (solo la maceta, tapada por la del abrazo) para que su sombra siga.
// · El abrazo arranca cuando el bucle en cuclillas de Cristian (128 cuadros, 5,33 s) vuelve a su cuadro 0, del que salió
//   el abrazo de Kling: 2,208 s escuchando + 3,125 s del clip de Wipi = 5,333 s. Marco (23/12): sacar la parte en que
//   se quedan mirando y Wipi mueve la boca sin hablar → la cola del idle quedó en sus 9 cuadros sin boca (51-59).
// · 23/12 (2), Marco: «luego de all green bro Wipi mueve la boca como que dice algo; que se abracen enseguida». La boca
//   se movía en los cuadros 3-11 del abrazo de Kling (ya pintados con la boca cerrada, output/intros/mashup/scripts/
//   boca_abrazo_v01.py). La cola del idle bajó a 3 cuadros (57-59) y la espera previa subió a 2,458 s: misma fase del bucle.
// Misma cutscene (mismo nombre) que la v02, para que la grabe scripts/unity_eval/grabar_reencuentro.cs; la v02 se rearma
// corriendo su propio script.
if (UnityEditor.EditorApplication.isPlaying) return "salir de Play primero";
var sc = UnityEngine.SceneManagement.SceneManager.GetActiveScene();
if (sc.name != "CasaPadresCristianInterior") return "la escena abierta es " + sc.name;
// x del marker = parada buscada + lo que AC frena antes (0,23 medido en la v01); SessionState "reencuentro_marker_x" lo pisa tras medir
float FX = UnityEditor.SessionState.GetFloat("reencuentro_marker_x", 1.7468f + 0.222f);
float FY = UnityEditor.SessionState.GetFloat("reencuentro_marker_y", -1.508f);
const string NOMBRE = "Reencuentro con Wipi: grabación intro";
AC.NPC wipi = null; AC.Marker mWipi = null, mPuerta = null; UnityEngine.Transform cuts = null;
foreach (var x in UnityEngine.Object.FindObjectsByType<AC.NPC>(UnityEngine.FindObjectsInactive.Include)) if (x.name == "Wipi") wipi = x;
foreach (var x in UnityEngine.Object.FindObjectsByType<AC.Marker>(UnityEngine.FindObjectsInactive.Include)) { if (x.name == "Marker Wipi") mWipi = x; if (x.name == "Marker puerta de calle") mPuerta = x; }
AC.Cutscene vieja = null;
foreach (var x in UnityEngine.Object.FindObjectsByType<AC.Cutscene>(UnityEngine.FindObjectsInactive.Include)) { if (x.name == NOMBRE) vieja = x; if (x.name == "Cutscene: OnStart") cuts = x.transform.parent; }
if (vieja != null) UnityEngine.Object.DestroyImmediate(vieja.gameObject);   // se rearma entera
var wipiSprite = wipi.transform.Find("sprite").gameObject;
System.Func<string, UnityEngine.Vector3, float, AC.Marker> NuevoMarker = (n, pos, rotZ) => {
  var ya = mWipi.transform.parent.Find(n);
  var g = ya != null ? ya.gameObject : UnityEngine.Object.Instantiate(mWipi.gameObject, mWipi.transform.parent); g.name = n;
  if (ya != null) { g.transform.position = pos; return g.GetComponent<AC.Marker>(); }
  g.transform.position = pos; g.transform.eulerAngles = new UnityEngine.Vector3(0, 0, rotZ);
  foreach (var cid in g.GetComponents<AC.ConstantID>()) { cid.constantID = 0; cid.AssignInitialValue(true); }
  return g.GetComponent<AC.Marker>(); };
var viejoW = mWipi.transform.parent.Find("Marker Wipi reencuentro"); if (viejoW != null) UnityEngine.Object.DestroyImmediate(viejoW.gameObject);
var mCris = NuevoMarker("Marker Cristian reencuentro", new UnityEngine.Vector3(FX, FY, 0f), 0f);
// AC no frena siempre en el mismo lugar (0,18 a 0,23 antes del marker): al girar a DR se lo deja en la posición exacta
// (el cambio de sprite tapa un ajuste de unos centímetros)
var mExacto = NuevoMarker("Marker Cristian reencuentro exacto", new UnityEngine.Vector3(1.7468f, -1.5128f, 0f), 0f);
var mEntrada = NuevoMarker("Marker entrada reencuentro", new UnityEngine.Vector3(-3.50f, -1.64f, 0f), 0f);
// sonido
var gsYa = cuts.Find("Sonido reencuentro (grabación)");
var gs = gsYa != null ? gsYa.gameObject : new UnityEngine.GameObject("Sonido reencuentro (grabación)"); gs.transform.SetParent(cuts, false);
var asrc = gs.GetComponent<UnityEngine.AudioSource>() ?? gs.AddComponent<UnityEngine.AudioSource>(); asrc.playOnAwake = false; asrc.spatialBlend = 0f;
var snd = gs.GetComponent<AC.Sound>() ?? gs.AddComponent<AC.Sound>(); snd.soundType = AC.SoundType.SFX;
if (gs.GetComponent<AC.ConstantID>() == null) gs.AddComponent<AC.ConstantID>().AssignInitialValue(true);
string V = "Assets/ARG2026/Audio/Voces/Reencuentro/";
UnityEditor.AssetDatabase.Refresh();
System.Func<string, UnityEngine.AudioClip> Clip = n => UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.AudioClip>(V + n + ".wav");
var acc = new System.Collections.Generic.List<AC.Action>();
System.Action<AC.Action, bool> A = (a, esperar) => { a.willWait = esperar; acc.Add(a); };
System.Func<float, AC.ActionPause> Esperar = t => { var a = UnityEngine.ScriptableObject.CreateInstance<AC.ActionPause>(); a.timeToPause = t; return a; };
System.Func<bool, string, AC.ActionCharAnim> Anim = (jugador, clip) => {
  var a = UnityEngine.ScriptableObject.CreateInstance<AC.ActionCharAnim>();
  a.isPlayer = jugador; if (!jugador) a.animChar = wipi;
  a.method = AC.ActionCharAnim.AnimMethodChar.PlayCustom; a.clip2D = clip; a.includeDirection = false; a.layerInt = 0; a.fadeTime = 0f; a.idleAfter = false; return a; };
System.Func<string, AC.ActionSound> Sonar = n => {
  var a = UnityEngine.ScriptableObject.CreateInstance<AC.ActionSound>(); a.soundObject = snd; a.audioClip = Clip(n);
  a.soundAction = AC.ActionSound.SoundAction.Play; a.loop = false; return a; };
System.Func<AC.FadeType, bool, float, AC.ActionFade> Fundido = (tipo, instant, t) => {
  var a = UnityEngine.ScriptableObject.CreateInstance<AC.ActionFade>(); a.fadeType = tipo; a.isInstant = instant; a.fadeSpeed = t; return a; };
System.Func<AC.ActionCharFaceDirection.Direction, AC.ActionCharFaceDirection> Mirar = d => {
  var a = UnityEngine.ScriptableObject.CreateInstance<AC.ActionCharFaceDirection>(); a.isPlayer = true; a.direction = d; a.isInstant = true; return a; };
System.Func<UnityEngine.GameObject, AC.Marker, bool, AC.ActionTeleport> Llevar = (ob, m, jugador) => {
  var a = UnityEngine.ScriptableObject.CreateInstance<AC.ActionTeleport>(); a.isPlayer = jugador; a.obToMove = ob; a.teleporter = m; a.snapCamera = true; return a; };
// Línea: arranca la voz y mueve la boca solo en los tramos con habla (silencedetect a -40 dB, pausas de 0,15 s o más)
System.Action<string, string, float, float[]> Linea = (quien, voz, dur, tramos) => {
  bool cris = quien == "Cristian"; float t = 0f;
  A(Sonar(voz), false);
  for (int k = 0; k < tramos.Length; k += 2) {
    if (tramos[k] > t) A(Esperar(tramos[k] - t), true);
    A(Anim(cris, cris ? "CuclillasHabla_DR" : "WipiGiradaIzqHabla"), false);
    A(Esperar(tramos[k + 1] - tramos[k]), true);
    A(Anim(cris, cris ? "Cuclillas_DR" : "WipiGiradaIzqIdle"), false);
    t = tramos[k + 1]; }
  if (dur > t) A(Esperar(dur - t), true); };
// 1. escena armada a oscuras: Wipi en su lugar, Cristian un paso adentro de la puerta
A(Fundido(AC.FadeType.fadeOut, true, 0f), true);
A(Anim(false, "WipiGiradaIzqIdle"), false);
A(Llevar(null, mEntrada, true), true);
A(Mirar(AC.ActionCharFaceDirection.Direction.Right), true);
var escala = UnityEngine.ScriptableObject.CreateInstance<AC.ActionCharRender>(); escala.isPlayer = true;
escala.renderLock_scale = AC.RenderLock.Set; escala.scale = 145;
A(escala, true);
A(Esperar(0.4f), true);
A(Fundido(AC.FadeType.fadeIn, false, 0.8f), true);
// 2. camina por el piso hasta la izquierda de Wipi y se agacha mirando a la derecha
var ir = UnityEngine.ScriptableObject.CreateInstance<AC.ActionCharPathFind>();
ir.isPlayer = true; ir.marker = mCris; ir.speed = AC.PathSpeed.Walk; ir.pathFind = true; ir.faceAfter = false;
A(ir, true);
A(Mirar(AC.ActionCharFaceDirection.Direction.DownRight), true);
var exacto = Llevar(null, mExacto, true); exacto.snapCamera = false;
A(exacto, true);
A(Esperar(0.3f), true);
A(Anim(true, "Agacharse_DR"), false);
A(Esperar(121f / 24f), true);    // 5,04 s: termina mirando al piso
A(Anim(true, "CuclillasMira_DR"), false);
A(Esperar(41f / 24f), true);     // levanta la cabeza hacia Wipi
A(Anim(true, "Cuclillas_DR"), false);
// 3. lo mira, ella le habla (lipsync + cola del idle) y se abrazan
A(Esperar(128f / 24f - 69f / 24f), true);   // 2,458 + 2,875 = 5,333 s: el abrazo cae en el cuadro 0 del bucle en cuclillas
A(Sonar("wipi-2-no-hard-feelings-v01"), false);
A(Anim(false, "WipiNoHardFeelings"), false);
A(Esperar(69f / 24f), true);     // 66 cuadros de habla + 3 de idle (57-59): el abrazo sale 0,3 s después de la voz
A(Anim(true, "Abrazo_DR"), false);
// Wipi no se oculta (SombrasPersonaje apagaría su sombra): pasa a ser solo su maceta, detrás de la que dibuja el abrazo
// y moviéndose con ella (scripts/unity_eval/importar_maceta_abrazo_v01.cs); queda a la vista solo la sombra
A(Anim(false, "WipiMacetaAbrazo"), false);
A(Esperar(121f / 24f), true);
A(Esperar(1.2f), true);
var g = new UnityEngine.GameObject(NOMBRE); g.transform.SetParent(cuts, false);
var c = g.AddComponent<AC.Cutscene>(); c.actionListType = AC.ActionListType.PauseGameplay;
for (int i = 0; i < acc.Count; i++) { acc[i].isEnabled = true; acc[i].id = i; acc[i].endings = new System.Collections.Generic.List<AC.ActionEnd> { new AC.ActionEnd() }; }
c.actions = acc;
UnityEditor.SceneManagement.EditorSceneManager.MarkSceneDirty(sc);
var sb = new System.Text.StringBuilder("sin guardar; acciones=" + acc.Count + "\n");
foreach (var n in new[]{"wipi-2-no-hard-feelings-v01"}) sb.Append(n + (Clip(n) ? " ok " + Clip(n).length.ToString("F2") : " FALTA") + "\n");
return sb.ToString();
