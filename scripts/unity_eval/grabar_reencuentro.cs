// En Play en CasaPadresCristianInterior: graba la cutscene «Reencuentro con Wipi: grabación intro» cuadro a cuadro a 24 fps
// exactos (Time.captureFramerate + pausa y Step por cuadro), con la cámara del juego, en JPG 3840x2160. Escribe datos.csv
// con el cuadro en que arranca cada voz (para mezclar el audio aparte) y el sprite de Cristian y de Wipi en cada cuadro.
// Antes de arrancar: corta las ActionLists que dejó el OnStart, apaga los Triggers de AC (solo en este Play) y pone a
// v02: Wipi a escala 1 (el parche de 1,038 de la v01 sobraba: la Wipi girada mide 359 px, la del juego 360).
// Carpeta en SessionState "grabar_dir".
if (!UnityEditor.EditorApplication.isPlaying) return "no está en Play";
if (UnityEditor.SessionState.GetString("grabar_estado", "") == "grabando") return "grabando…";
AC.Cutscene cs = null; AC.NPC wipi = null; AC.Sound snd = null;
foreach (var x in UnityEngine.Object.FindObjectsByType<AC.Cutscene>(UnityEngine.FindObjectsInactive.Include)) if (x.name == "Reencuentro con Wipi: grabación intro") cs = x;
foreach (var x in UnityEngine.Object.FindObjectsByType<AC.NPC>(UnityEngine.FindObjectsInactive.Include)) if (x.name == "Wipi") wipi = x;
foreach (var x in UnityEngine.Object.FindObjectsByType<AC.Sound>(UnityEngine.FindObjectsInactive.Include)) if (x.name == "Sonido reencuentro (grabación)") snd = x;
if (cs == null || wipi == null || snd == null) return "falta la cutscene, Wipi o el sonido";
string dir = UnityEditor.SessionState.GetString("grabar_dir", "/tmp/reencuentro");
System.IO.Directory.CreateDirectory(dir);
foreach (var f in System.IO.Directory.GetFiles(dir, "f*.jpg")) System.IO.File.Delete(f);
AC.KickStarter.actionListManager.KillAllLists();
foreach (var t in UnityEngine.Object.FindObjectsByType<AC.AC_Trigger>(UnityEngine.FindObjectsInactive.Exclude)) t.enabled = false;
wipi.transform.localScale = UnityEngine.Vector3.one;   // v02: sin parche, la Wipi girada mide lo mismo que la del juego
UnityEngine.AudioListener.volume = 0f;
var p = AC.KickStarter.player;
var cam = AC.KickStarter.mainCamera.Camera;
int W = 3840, H = 2160;
var rt = new UnityEngine.RenderTexture(W, H, 24);
var tex = new UnityEngine.Texture2D(W, H, UnityEngine.TextureFormat.RGB24, false);
var srC = p.spriteChild.GetComponent<UnityEngine.SpriteRenderer>();
var srW = wipi.transform.Find("sprite").GetComponent<UnityEngine.SpriteRenderer>();
var src = snd.GetComponent<UnityEngine.AudioSource>();
var ci = System.Globalization.CultureInfo.InvariantCulture;
var csv = new System.Text.StringBuilder("i,t,voz,cris_x,cris_y,cris_sprite,wipi_sprite,wipi_visible\n");
int i = 0, fin = -1, ultimoCuadro = -1; float t0 = 0; string ultimaVoz = ""; bool arranco = false;
UnityEngine.Time.captureFramerate = 24;
UnityEditor.SessionState.SetString("grabar_estado", "grabando");
cs.Interact();
UnityEditor.EditorApplication.isPaused = true;
UnityEditor.EditorApplication.CallbackFunction cb = null;
cb = () => {
  if (!UnityEditor.EditorApplication.isPlaying) { UnityEditor.EditorApplication.update -= cb; UnityEditor.SessionState.SetString("grabar_estado", ""); return; }
  if (!UnityEditor.EditorApplication.isPaused) return;   // esperar a que el Step termine el cuadro
  if (UnityEngine.Time.frameCount == ultimoCuadro) return;   // el Step todavía no corrió
  ultimoCuadro = UnityEngine.Time.frameCount;
  if (i == 0) t0 = UnityEngine.Time.time;
  bool corre = AC.KickStarter.actionListManager.IsListRunning(cs);
  if (corre) arranco = true;
  var prev = cam.targetTexture; cam.targetTexture = rt; cam.Render(); cam.targetTexture = prev;
  UnityEngine.RenderTexture.active = rt; tex.ReadPixels(new UnityEngine.Rect(0, 0, W, H), 0, 0); tex.Apply(); UnityEngine.RenderTexture.active = null;
  System.IO.File.WriteAllBytes(dir + "/f" + i.ToString("0000") + ".jpg", tex.EncodeToJPG(95));
  string voz = "";
  if (src.isPlaying && src.clip != null && src.clip.name != ultimaVoz) { voz = src.clip.name; ultimaVoz = voz; }
  if (!src.isPlaying) ultimaVoz = "";
  csv.Append(string.Format(ci, "{0},{1:F4},{2},{3:F3},{4:F3},{5},{6},{7}\n", i, UnityEngine.Time.time - t0, voz, p.transform.position.x, p.transform.position.y,
    srC.sprite ? srC.sprite.name : "", srW.sprite ? srW.sprite.name : "", srW.enabled ? 1 : 0));
  i++;
  if (arranco && !corre && fin < 0) fin = i + 12;
  if ((fin > 0 && i >= fin) || i > 2400) {
    UnityEditor.EditorApplication.update -= cb;
    System.IO.File.WriteAllText(dir + "/datos.csv", csv.ToString());
    UnityEngine.Time.captureFramerate = 0; UnityEngine.AudioListener.volume = 1f;
    UnityEditor.EditorApplication.isPaused = false;
    UnityEditor.SessionState.SetString("grabar_estado", "listo " + i);
    return;
  }
  UnityEditor.EditorApplication.Step();
};
UnityEditor.EditorApplication.update += cb;
return "grabando en " + dir;
