import subprocess,sys,time,os,json,shutil
# S = carpeta temporal de PNG y CSV (variable ARG_TOMA). Los .cs de esta carpeta se copian ahí al importar.
S=os.environ.get('ARG_TOMA','/tmp/arg-tomas').rstrip('/')+'/'
_H=os.path.dirname(os.path.abspath(__file__)); os.makedirs(S+'ray',exist_ok=True)
for _f in os.listdir(_H):
    if _f.endswith('.cs'): open(S+_f,'w').write(open(os.path.join(_H,_f)).read().replace('@TOMAS@/',S))
    elif _f=='run.sh': shutil.copy(os.path.join(_H,_f),S+_f)
def ev(code,q=False):
    open(S+'_t.cs','w').write(code)
    r=subprocess.run([S+'run.sh',S+'_t.cs'],capture_output=True,text=True).stdout.strip()
    if not q: print(r[:9000])
    return r
def play(scene):
    if 'playing=True' in ev(open(S+'estado.cs').read(),True): ev(open(S+'stop.cs').read()); time.sleep(7)
    ev(open(S+'gv8.cs').read()); ev(open(S+'play.cs').read().replace('Morgue.unity',scene+'.unity'))
    for i in range(25):
        time.sleep(3)
        if 'escena=' in ev(open(S+'info.cs').read(),True): break
    time.sleep(3)
    ev('AC.Options.SetLanguage(1); return "ingles";',True)
def carga(scene):
    ev('UnityEditor.SceneManagement.EditorSceneManager.LoadSceneInPlayMode("Assets/ARG2026/Scenes/'+scene+'.unity",new UnityEngine.SceneManagement.LoadSceneParameters(UnityEngine.SceneManagement.LoadSceneMode.Single)); return "carga";',True); time.sleep(6)
def foto(n='foto'):
    ev(f'UnityEngine.ScreenCapture.CaptureScreenshot("{S}{n}.png"); return "";',True); time.sleep(2)
def grabar(nombre,frames,init='',cuadro='',pre=6):
    d=S+'t_'+nombre+'/'; shutil.rmtree(d,ignore_errors=True); os.mkdir(d)
    ev('''var dir="'''+d+'''"; UnityEngine.Vector2 pos=new UnityEngine.Vector2(1500,150); var ci=System.Globalization.CultureInfo.InvariantCulture;
var pw=UnityEngine.Object.FindFirstObjectByType<ARG.SwitchPowerHUD>(); if(pw) pw.GetComponentInParent<UnityEngine.Canvas>().rootCanvas.enabled=false;
System.Func<string,AC.Marker> marker=nm=>{foreach(var x in UnityEngine.Object.FindObjectsByType<AC.Marker>(UnityEngine.FindObjectsInactive.Include)) if(x.name==nm) return x; return null;};
System.Func<string,AC.Hotspot> hs=nm=>{foreach(var x in UnityEngine.Object.FindObjectsByType<AC.Hotspot>(UnityEngine.FindObjectsInactive.Include)) if(x.name==nm) return x; return null;};
System.Func<UnityEngine.Vector3,UnityEngine.Vector2> pant=w=>{var q=UnityEngine.Camera.main.WorldToScreenPoint(w); return new UnityEngine.Vector2(q.x,q.y);};
System.Func<int,int,int,float> suave=(n0,a,b)=>{float k=UnityEngine.Mathf.Clamp01((n0-a)/(float)(b-a)); return k*k*(3-2*k);};
var p=AC.KickStarter.player; p.lockScale=false; // la cinematica del reencuentro la deja fija en 145 si se corta
var previos=new System.Collections.Generic.List<AC.PlayerInput.InputMouseDelegate>(AC.PlayerInput.InputMousePositionDelegates);
AC.PlayerInput.InputMousePositionDelegates.Clear(); AC.PlayerInput.InputMousePositionDelegates.Add((locked)=>pos);
'''+init+'''
UnityEngine.Time.captureFramerate=24; var sb=new System.Text.StringBuilder("n,t,sprite,x,y,escala,esperada,cx,cy,estado,texto\\n");
int n=-'''+str(pre)+''',ultimo=-1,fin='''+str(frames)+'''; UnityEditor.EditorApplication.CallbackFunction f=null;
f=()=>{ if(!UnityEditor.EditorApplication.isPlaying){UnityEditor.EditorApplication.update-=f;return;}
 if(UnityEngine.Time.frameCount==ultimo) return; ultimo=UnityEngine.Time.frameCount;
 try{ p=AC.KickStarter.player;
 '''+cuadro+'''
 if(n>=0){ var sm=AC.KickStarter.sceneSettings.sortingMap; var sp=AC.KickStarter.dialog.GetLatestSpeech();
  sb.AppendLine(string.Format(ci,"{0},{1:F4},{2},{3:F3},{4:F3},{5:F4},{6:F4},{7:F0},{8:F0},{9},{10}",n,UnityEngine.Time.time,p.spriteChild.GetComponent<UnityEngine.SpriteRenderer>().sprite.name,p.transform.position.x,p.transform.position.y,p.transform.localScale.y,sm.GetScale(p.transform.position)/100f,pos.x,pos.y,AC.KickStarter.stateHandler.gameState,sp!=null?sp.log.fullText.Replace(",",";"):""));
  UnityEngine.ScreenCapture.CaptureScreenshot(dir+n.ToString("0000")+".png"); }
 n++; }catch(System.Exception e){sb.AppendLine("ERROR "+e); n=fin+1;}
 if(n>=fin){ UnityEditor.EditorApplication.update-=f; UnityEngine.Time.captureFramerate=0; AC.PlayerInput.InputMousePositionDelegates.Clear(); foreach(var d in previos) AC.PlayerInput.InputMousePositionDelegates.Add(d); System.IO.File.WriteAllText(dir+"datos.csv",sb.ToString()); } };
UnityEditor.EditorApplication.update+=f; return "grabando";''')
    for i in range(100):
        time.sleep(2)
        if os.path.exists(d+'datos.csv'): break
    time.sleep(1.5); informe(nombre)
def informe(nombre,k=12):
    d=S+'t_'+nombre+'/'; L=[l.split(',') for l in open(d+'datos.csv').read().splitlines()[1:]]
    for l in L:
        if l[0].startswith('ERROR'): print(l)
    L=[l for l in L if len(l)>9 and l[0][0]!='#']
    print(nombre,len(L),'desvio max escala',max(abs(float(l[5])-float(l[6])) for l in L),'escala',L[0][5],L[-1][5],'pos',L[0][3:5],L[-1][3:5])
    N=len(L); ks=[int(i*(N-1)/(k-1)) for i in range(k)]
    open(S+'l2.txt','w').write(''.join(f"file '{d}{i:04d}.png'\n" for i in ks))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',S+'l2.txt','-vf','scale=640:-1,tile=3x4','-frames:v','1',S+'h_'+nombre+'.png'])
