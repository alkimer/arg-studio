// En Play: recorre escenas (SessionState "tour_escenas", separadas por coma). En cada una: corta las cinemáticas,
// captura a Cristian quieto y caminando (con pathfinding) hacia dos Markers de la escena, con la cámara del juego.
// Llamar en bucle hasta "FIN". Carpeta en "tour_dir".
if (!UnityEditor.EditorApplication.isPlaying) return "no está en Play";
if (UnityEditor.SessionState.GetString("tour_estado", "") == "grabando") return "grabando…";
var lista = new System.Collections.Generic.List<string>(UnityEditor.SessionState.GetString("tour_escenas", "").Split(new[]{','}, System.StringSplitOptions.RemoveEmptyEntries));
if (lista.Count == 0) return "FIN";
string esc = lista[0];
var activa = UnityEngine.SceneManagement.SceneManager.GetActiveScene().name;
if (activa != esc) {
  if (UnityEditor.SessionState.GetString("tour_cargando", "") == esc) return "cargando " + esc + " (activa " + activa + ")";
  UnityEditor.SessionState.SetString("tour_cargando", esc);
  AC.KickStarter.actionListManager.KillAllLists();
  UnityEngine.SceneManagement.SceneManager.LoadScene(esc);
  return "cambio a " + esc;
}
lista.RemoveAt(0); UnityEditor.SessionState.SetString("tour_escenas", string.Join(",", lista));
UnityEditor.SessionState.SetString("tour_cargando", "");
string dir = UnityEditor.SessionState.GetString("tour_dir", "/tmp") + "/" + esc; System.IO.Directory.CreateDirectory(dir);
var p = AC.KickStarter.player;
var cam = AC.KickStarter.mainCamera.Camera;
int W = 2560, H = 1440;
var rt = new UnityEngine.RenderTexture(W, H, 24); var tex = new UnityEngine.Texture2D(W, H, UnityEngine.TextureFormat.RGB24, false);
var sr = p.spriteChild.GetComponent<UnityEngine.SpriteRenderer>();
var markers = UnityEngine.Object.FindObjectsByType<AC.Marker>();
var destinos = new System.Collections.Generic.List<UnityEngine.Vector3>();
var orden = new System.Collections.Generic.List<AC.Marker>(markers);
orden.Sort((a, b) => -UnityEngine.Vector2.Distance(a.transform.position, p.transform.position).CompareTo(UnityEngine.Vector2.Distance(b.transform.position, p.transform.position)));
foreach (var m in orden) if (destinos.Count < 2 && m.gameObject.scene.name == esc) destinos.Add(m.transform.position);
var info = new System.Text.StringBuilder();
info.Append("escena " + esc + " pos " + p.transform.position.ToString("F2") + " escalaSprite " + p.spriteChild.localScale.x.ToString("F3") + " markers " + markers.Length + "\n");
int i = 0, fase = 0, espera = 0; float t0 = 0;
UnityEditor.SessionState.SetString("tour_estado", "grabando");
UnityEditor.EditorApplication.CallbackFunction cb = null;
System.Action<string> Foto = (n) => {
  var prev = cam.targetTexture; var rect0 = cam.rect; cam.targetTexture = rt; cam.rect = new UnityEngine.Rect(0, 0, 1, 1); cam.Render();
  var sp = cam.WorldToViewportPoint(p.transform.position); var tope = cam.WorldToViewportPoint(sr.bounds.max);
  cam.targetTexture = prev; cam.rect = rect0;
  UnityEngine.RenderTexture.active = rt; tex.ReadPixels(new UnityEngine.Rect(0, 0, W, H), 0, 0); tex.Apply(); UnityEngine.RenderTexture.active = null;
  System.IO.File.WriteAllBytes(dir + "/" + n + ".png", tex.EncodeToPNG());
  info.Append("foto " + n + " pies " + (sp.x * W).ToString("F0") + " " + ((1 - sp.y) * H).ToString("F0") + " cabeza " + ((1 - tope.y) * H).ToString("F0") + " sprite " + (sr.sprite ? sr.sprite.name : "") + "\n");
};
cb = () => {
  if (!UnityEditor.EditorApplication.isPlaying) { UnityEditor.EditorApplication.update -= cb; UnityEditor.SessionState.SetString("tour_estado", ""); return; }
  AC.KickStarter.actionListManager.KillAllLists();
  AC.KickStarter.stateHandler.EnforceCutsceneMode = false;
  espera++;
  if (fase == 0) { if (espera < 40) return; Foto("quieto"); info.Append("quieto sprite " + (sr.sprite ? sr.sprite.name : "") + "\n"); fase = 1; espera = 0; return; }
  int d = (fase - 1) / 2;
  if (d >= destinos.Count) { System.IO.File.WriteAllText(dir + "/info.txt", info.ToString()); UnityEditor.EditorApplication.update -= cb; UnityEditor.SessionState.SetString("tour_estado", ""); return; }
  if ((fase - 1) % 2 == 0) { p.MoveToPoint(destinos[d], true); t0 = UnityEngine.Time.time; fase++; i = 0; return; }
  if (espera % 8 == 0 && i < 30) { Foto("d" + d + "_" + i.ToString("00")); info.Append("d" + d + "_" + i.ToString("00") + " " + (sr.sprite ? sr.sprite.name : "") + " esc " + p.spriteChild.localScale.x.ToString("F3") + "\n"); i++; }
  if (UnityEngine.Time.time - t0 > 0.6f && !p.IsMovingAlongPath() || UnityEngine.Time.time - t0 > 7f) { Foto("d" + d + "_fin"); fase++; espera = 0; }
};
UnityEditor.EditorApplication.update += cb;
return "graba " + esc + " destinos " + destinos.Count + " (quedan " + lista.Count + ")";
