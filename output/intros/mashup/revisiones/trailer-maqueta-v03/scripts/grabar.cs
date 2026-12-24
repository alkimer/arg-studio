var dir="/private/tmp/claude-501/s/068165016731/scratchpad/ray/";
var R=ARG.ReproductorMP3.Instancia; var BF=(System.Reflection.BindingFlags)62; var RT=typeof(ARG.ReproductorMP3);
ARG.Cancion tema=null; foreach(var a in R.Artistas) if(a.Nombre=="[MGO]") tema=a.Canciones[0];
RT.GetProperty("Actual").GetSetMethod(true).Invoke(R,new object[]{tema});
ARG.ParlanteHackeable par=null; foreach(var x in ARG.ParlanteHackeable.Todos) if(x.name.StartsWith("Parlante1")) par=x;
var cam=UnityEngine.Camera.main;
var destino=new UnityEngine.Vector2(cam.WorldToScreenPoint(par.Centro).x,cam.WorldToScreenPoint(par.Centro).y);
var desde=new UnityEngine.Vector2(1180,330); var pos=desde;
var previos=new System.Collections.Generic.List<AC.PlayerInput.InputMouseDelegate>(AC.PlayerInput.InputMousePositionDelegates);
AC.PlayerInput.InputMousePositionDelegates.Clear(); AC.PlayerInput.InputMousePositionDelegates.Add((locked)=>pos);
foreach(var nm in new[]{"Amplificador","InventarioIcono","InGame"}) {var mm=AC.PlayerMenus.GetMenuWithName(nm); mm.isLocked=true; mm.TurnOff(false);}
UnityEngine.Time.captureFramerate=24;
var sb=new System.Text.StringBuilder("n,t,sprite,x,y,escala,esperada,ortho,camx,camy,cursorx,cursory,hack,estado\n");
int n=-60; int ultimo=-1; int fin=230;
UnityEditor.EditorApplication.CallbackFunction f=null;
f=()=>{
 if(!UnityEditor.EditorApplication.isPlaying){UnityEditor.EditorApplication.update-=f;return;}
 if(UnityEngine.Time.frameCount==ultimo) return; ultimo=UnityEngine.Time.frameCount;
 try{
  if(n==-8) R.EmpezarHackeo("CHOOSE SPEAKER TO HACK");
  if(n==60) foreach(var nm in new[]{"Amplificador","InventarioIcono","InGame"}) AC.PlayerMenus.GetMenuWithName(nm).isLocked=false;
  var wp=UnityEngine.Camera.main.WorldToScreenPoint(par.Centro); destino=new UnityEngine.Vector2(wp.x,wp.y);
  float k=UnityEngine.Mathf.Clamp01((n-4)/20f); k=k*k*(3-2*k); pos=UnityEngine.Vector2.Lerp(desde,destino,k);
  if(n==32){ RT.GetProperty("Hackeando").GetSetMethod(true).Invoke(R,new object[]{false}); RT.GetMethod("OcultarAviso",BF).Invoke(R,null); R.StartCoroutine((System.Collections.IEnumerator)RT.GetMethod("Rayo",BF).Invoke(R,new object[]{par})); }
  if(n>=0){
   var p=AC.KickStarter.player; var sm=AC.KickStarter.sceneSettings.sortingMap; var c=UnityEngine.Camera.main; var ci=System.Globalization.CultureInfo.InvariantCulture;
   sb.AppendLine(string.Format(ci,"{0},{1:F4},{2},{3:F3},{4:F3},{5:F4},{6:F4},{7:F3},{8:F3},{9:F3},{10:F0},{11:F0},{12},{13}",n,UnityEngine.Time.time,p.spriteChild.GetComponent<UnityEngine.SpriteRenderer>().sprite.name,p.transform.position.x,p.transform.position.y,p.transform.localScale.y,sm.GetScale(p.transform.position)/100f,c.orthographicSize,c.transform.position.x,c.transform.position.y,pos.x,pos.y,par.EstaHackeado,AC.KickStarter.stateHandler.gameState));
   UnityEngine.ScreenCapture.CaptureScreenshot(dir+n.ToString("0000")+".png");
  }
  n++;
 }catch(System.Exception e){sb.AppendLine("ERROR "+e); n=fin+1;}
 if(n>fin){ UnityEditor.EditorApplication.update-=f; UnityEngine.Time.captureFramerate=0; AC.PlayerInput.InputMousePositionDelegates.Clear(); foreach(var d in previos) AC.PlayerInput.InputMousePositionDelegates.Add(d); System.IO.File.WriteAllText(dir+"datos.csv",sb.ToString()); }
};
UnityEditor.EditorApplication.update+=f;
return "destino="+destino+" tema="+tema.Ruta;
