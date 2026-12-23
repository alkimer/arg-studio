// Cutscene SOLO PARA GRABAR el reencuentro con Wipi de la intro Mashup (22/12/2026) en CasaPadresCristianInterior.
// No la llama nada del juego y no toca la charla de Wipi. La dispara scripts/unity_eval/grabar_reencuentro.cs en Play.
// Wipi se corre 1,36 a la izquierda (Marker Wipi reencuentro): a su derecha el fondo termina y Cristian agachado quedaba
// cortado. Cristian entra por la puerta de calle, camina hasta su derecha, se agacha y hablan con las voces de
// arte/reencuentro-wipi-juego-v01/voces (Wipi: la de Flow aislada). El abrazo lo dibuja Cristian (Abrazo_DL) y
// mientras dura se oculta solo el sprite de Wipi. Las esperas van por tiempo de juego (Engine: Wait con la duración de
// cada voz), no "esperar a que termine el sonido": la grabación corre con Time.captureFramerate y el audio se mezcla aparte.
if (UnityEditor.EditorApplication.isPlaying) return "salir de Play primero";
var sc = UnityEngine.SceneManagement.SceneManager.GetActiveScene();
if (sc.name != "CasaPadresCristianInterior") return "la escena abierta es " + sc.name;
if (sc.isDirty) return "la escena tiene cambios sin guardar del autor";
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
// Cristian frena 0,23 antes del marker (queda en 2,998 / -1,391): Wipi va 1,2265 a su izquierda y 0,018 más arriba
var mWipiR = NuevoMarker("Marker Wipi reencuentro", new UnityEngine.Vector3(1.7715f, -1.373f, 0f), 0f);
var mCris = NuevoMarker("Marker Cristian reencuentro", new UnityEngine.Vector3(2.0f + 1.2265f, -1.369f - 0.018f, 0f), 0f);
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
    A(Anim(cris, cris ? "CuclillasHabla_DL" : "WipiGiradaHabla"), false);
    A(Esperar(tramos[k + 1] - tramos[k]), true);
    A(Anim(cris, cris ? "Cuclillas_DL" : "WipiGiradaIdle"), false);
    t = tramos[k + 1]; }
  if (dur > t) A(Esperar(dur - t), true); };
// 1. escena armada a oscuras
A(Fundido(AC.FadeType.fadeOut, true, 0f), true);
A(Llevar(wipi.gameObject, mWipiR, false), true);
A(Anim(false, "WipiGiradaIdle"), false);
A(Llevar(null, mPuerta, true), true);
A(Mirar(AC.ActionCharFaceDirection.Direction.Right), true);
A(Esperar(0.4f), true);
A(Fundido(AC.FadeType.fadeIn, false, 0.8f), true);
// 2. entra y se agacha a la derecha de Wipi
var ir = UnityEngine.ScriptableObject.CreateInstance<AC.ActionCharPathFind>();
ir.isPlayer = true; ir.marker = mCris; ir.speed = AC.PathSpeed.Walk; ir.pathFind = false; ir.faceAfter = false;
A(ir, true);
A(Mirar(AC.ActionCharFaceDirection.Direction.DownLeft), true);
A(Esperar(0.3f), true);
A(Anim(true, "Agacharse_DL"), false);
A(Esperar(4.0f), true);          // la agachada se asienta hacia el cuadro 96
A(Anim(true, "Cuclillas_DL"), false);
A(Esperar(0.6f), true);
// 3. la charla
Linea("Wipi", "wipi-1-te-fuiste-v01", 8.95f, new[]{0.585f, 1.961f, 2.746f, 4.070f, 4.776f, 6.596f, 7.628f, 8.669f});
A(Esperar(0.5f), true);
Linea("Cristian", "cristian-sorry-v01", 2.55f, new[]{0f, 2.55f});
A(Esperar(0.6f), true);
Linea("Wipi", "wipi-2-no-hard-feelings-v01", 2.72f, new[]{0f, 1.152f, 1.382f, 2.569f});
A(Esperar(0.5f), true);
Linea("Wipi", "wipi-3-me-voy-con-vos-v01", 2.9f, new[]{0.690f, 1.309f, 1.568f, 2.535f});
A(Esperar(0.4f), true);
// 4. el abrazo
A(Anim(true, "Abrazo_DL"), false);
var ocultar = UnityEngine.ScriptableObject.CreateInstance<AC.ActionVisible>(); ocultar.obToAffect = wipiSprite; ocultar.visState = AC.VisState.Invisible; ocultar.affectChildren = false;
A(ocultar, true);
A(Esperar(5.2f), true);
A(Esperar(1.0f), true);
var g = new UnityEngine.GameObject(NOMBRE); g.transform.SetParent(cuts, false);
var c = g.AddComponent<AC.Cutscene>(); c.actionListType = AC.ActionListType.PauseGameplay;
for (int i = 0; i < acc.Count; i++) { acc[i].isEnabled = true; acc[i].id = i; acc[i].endings = new System.Collections.Generic.List<AC.ActionEnd> { new AC.ActionEnd() }; }
c.actions = acc;
UnityEditor.SceneManagement.EditorSceneManager.MarkSceneDirty(sc);
bool ok = UnityEditor.SceneManagement.EditorSceneManager.SaveScene(sc);
var sb = new System.Text.StringBuilder("guardada=" + ok + " acciones=" + acc.Count + "\n");
foreach (var n in new[]{"wipi-1-te-fuiste-v01","cristian-sorry-v01","wipi-2-no-hard-feelings-v01","wipi-3-me-voy-con-vos-v01"}) sb.Append(n + (Clip(n) ? " ok " + Clip(n).length.ToString("F2") : " FALTA") + "\n");
return sb.ToString();
