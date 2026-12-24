var sb=new System.Text.StringBuilder(UnityEngine.Screen.width+"x"+UnityEngine.Screen.height+" pausa="+UnityEditor.EditorApplication.isPaused+" ts="+UnityEngine.Time.timeScale+"\n");
foreach(var c in UnityEngine.Object.FindObjectsByType<UnityEngine.Camera>(UnityEngine.FindObjectsInactive.Include)) sb.AppendLine(c.name+" act="+c.isActiveAndEnabled+" rect="+c.rect+" px="+c.pixelRect+" depth="+c.depth+" clear="+c.clearFlags+" mask="+c.cullingMask+" tt="+(c.targetTexture?c.targetTexture.name:"-")+" aspect="+c.aspect);
sb.AppendLine("fade="+AC.KickStarter.mainCamera.GetFadeAlpha());
var s=AC.KickStarter.settingsManager; sb.AppendLine("aspecto="+s.aspectRatioEnforcement+" "+s.wantedAspectRatio+" max="+s.maxAspectRatio);
foreach(var v in UnityEngine.Object.FindObjectsByType<UnityEngine.Video.VideoPlayer>(UnityEngine.FindObjectsInactive.Include)) sb.AppendLine("video "+v.name+" play="+v.isPlaying+" modo="+v.renderMode+" act="+v.isActiveAndEnabled);
return sb.ToString();
