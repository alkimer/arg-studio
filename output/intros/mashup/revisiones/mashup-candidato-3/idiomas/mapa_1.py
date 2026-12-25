from textos_1 import title,packets,run,cv,np,sp,Path,tempfile
for lang,old,new in [('EN','-v03','-v04'),('ES','-v05','-v06')]:
 src='MASHUP-CANDIDATO-3-'+lang+old+'.mp4';out='MASHUP-CANDIDATO-3-'+lang+new+'.mp4'
 with tempfile.TemporaryDirectory() as temp:
  T=Path(temp)
  cuts=[0,1842,1954,3424]
  run('-i',src,'-map','0:v','-c','copy','-f','segment','-segment_frames',','.join(map(str,cuts[1:-1])),'-reset_timestamps','1','-segment_format_options','video_track_timescale=24000',T/'s%d.mp4')
  label='REAL WORLD LOCATIONS' if lang=='EN' else 'LOCACIONES REALES'
  col,alpha,shade=title([(label,79)])
  def shift(x):
   return cv.warpAffine(x,np.float32([[1,0,-24],[0,1,104]]),(1920,1080))
  alpha=shift(alpha)
  mul=cv.cvtColor(np.uint8((1-shift(shade))*(255-alpha)),cv.COLOR_GRAY2BGR)
  add=cv.multiply(shift(col),cv.cvtColor(alpha,cv.COLOR_GRAY2BGR),scale=1/255)
  cap=cv.VideoCapture(str(T/'s1.mp4'))
  clean=cv.VideoCapture('../../trailer-maqueta-v02/capturas/map.mp4')
  enc=sp.Popen(['ffmpeg','-v','error','-n','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-video_track_timescale','24000',T/'a1.mp4'],stdin=sp.PIPE)
  for n in range(112):
   ok,frame=cap.read();assert ok
   if n<54:
    ok,f=clean.read();assert ok
    frame[887:988,55:625]=f[887:988,55:625]
    frame=cv.add(cv.multiply(frame,mul,scale=1/255),add)
   enc.stdin.write(frame)
  enc.stdin.close();assert enc.wait()==0
  (T/'list').write_text(''.join("file %s%d.mp4\nduration %.9f\n"%('a' if j%2 else 's',j,(b-a)/24) for j,(a,b) in enumerate(zip(cuts,cuts[1:]))))
  run('-f','concat','-safe','0','-i',T/'list','-i',src,'-map','0:v','-map','1:a','-c','copy','-bsf:v','setts=pts=round((PTS-STARTPTS)/1000)*1000:dts=round((DTS-STARTDTS)/1000)*1000-2000:duration=1000','-video_track_timescale','24000','-metadata','title=MASHUP - CANDIDATO 3 · '+lang+' · Estilo 1','-metadata:s:a:0','language=eng','-movflags','+faststart',out)
  assert packets(src,'a')==packets(out,'a')
  a,b=[sorted(packets(x,'v'),key=lambda s:int(s.split(b',')[0])) for x in (src,out)]
  assert len(a)==len(b)==3424
  assert all(int(row.split(b',')[0])==i*1000 for i,row in enumerate(b))
  for j in [0,2]:assert a[cuts[j]:cuts[j+1]]==b[cuts[j]:cuts[j+1]]
  print('OK',out,flush=True)
