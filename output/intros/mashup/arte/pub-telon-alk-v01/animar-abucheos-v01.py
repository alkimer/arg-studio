import numpy as np,cv2 as c,math,subprocess,os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
from math import sin,cos,pi
a=c.imread('pub-telon-alk-v14.png')[:940].copy()
H,W=a.shape[:2]
def mask(pts):
 m=np.zeros((H,W),np.uint8)
 c.fillPoly(m,[np.array(pts)],255)
 return m
def part(m):
 x,y,w,h=c.boundingRect(m)
 return np.dstack([a,m])[y:y+h,x:x+w].copy(),x,y
cup=mask([(587,432),(602,422),(622,403),(635,401),(649,419),(653,439),(618,451),(605,458)])
obj=part(cup)
arm=mask([(1096,604),(1050,628),(1032,597),(1006,574),(974,552),(956,546),(941,555),(934,571),(927,573),(923,565),(934,538),(919,525),(916,515),(922,506),(921,496),(928,485),(935,475),(947,470),(967,476),(985,490),(1000,498),(1023,504),(1063,532),(1090,551),(1112,581)])
hand=part(arm)
erase=arm|cup
c.line(erase,(544,486),(602,447),255,13)
# Rebuild hidden curtain from vertically displaced folds.
for x in range(914,1117):
 ys=np.where(arm[:,x])[0]
 if len(ys):
  top=max(460,ys.min()-4)
  for y in range(top,min(610,ys.max()+4)):
   a[y,x]=a[450-(y-top)//2,x]*.83

a[580:633,1050:1114]=[24,22,19]
a=c.inpaint(a,c.dilate(erase & (np.indices(erase.shape)[1]<800).astype('uint8')*255,np.ones((5,5),np.uint8)),5,c.INPAINT_TELEA)
for x in range(536,662):
 for y in range(390,494):
  m=min(1,(x-536)/12,(662-x)/10,(y-390)/12,(494-y)/12)
  f=(y-390)/104
  a[y,x]=a[y,x]*(1-m)+m*(a[390,x]*(1-f)+a[494,x]*f)
# Independent cutouts, with overlaps along dark clothing.
groups=[]
def take(pts,cx,cy,angle,amp,speed):
 m=mask(pts)
 layer=part(m)
 if cx==971:
  b,x,y=layer
  m2=b[:80,1040-x:1120-x]
  m2[m2[:,:,2]>m2[:,:,0]*1.5,:3]=[27,23,20]
 groups.append((layer,cx,cy,angle,amp,speed))
 edge=c.dilate(m,np.ones((6,6),np.uint8))-c.erode(m,np.ones((65,65),np.uint8))
 a[:]=c.inpaint(a,edge,6,c.INPAINT_TELEA)
 if cx==1550:a[562:711,1400:1450]=a[562:711,1350:1400]*.65
take([(0,940),(0,685),(66,654),(128,631),(133,593),(110,532),(136,467),(172,428),(223,393),(291,374),(350,389),(382,416),(365,466),(393,491),(412,531),(436,526),(479,559),(493,617),(548,699),(583,806),(612,940)],296,818,4.3,12,1.4)
take([(1672,940),(1340,940),(1367,842),(1452,760),(1464,719),(1428,700),(1410,666),(1404,634),(1395,625),(1412,603),(1418,572),(1441,541),(1440,502),(1497,453),(1567,422),(1635,431),(1672,473)],1550,812,4,13,1.17)
take([(696,940),(747,827),(838,763),(820,713),(801,661),(813,617),(849,588),(901,570),(953,588),(996,638),(1038,640),(1102,572),(1175,594),(1201,701),(1242,940)],971,906,2.6,10,1.7)
def draw(im,o,pivot,ang,dx,dy,scale=1):
 b,x,y=o
 h,w=b.shape[:2]
 M=c.getRotationMatrix2D((float(pivot[0]-x),float(pivot[1]-y)),ang,scale)
 M[:,2]+=[x+dx,y+dy]
 rect=c.transform(np.float32([[[0,0],[0,h],[w,h],[w,0]]]),M)[0]
 l,u=np.maximum(0,np.floor(rect.min(0)).astype(int)-1)
 r,v=np.minimum([W,H],np.ceil(rect.max(0)).astype(int)+1)
 if r<=l or v<=u:return
 M[:,2]-=[l,u]
 z=c.warpAffine(b,M,(r-l,v-u))
 alpha=z[:,:,3:]/255.
 im[u:v,l:r]=(im[u:v,l:r]*(1-alpha)+z[:,:,:3]*alpha).astype(np.uint8)
def beer(g):
 b=np.zeros((160,66,4),np.uint8)
 def poly(coords,col):c.fillPoly(b,[np.array(coords)],(*col,255))
 poly([(22,4),(44,4),(44,14),(42,16),(45,51),(57,70),(57,148),(52,155),(14,155),(9,148),(9,70),(21,51),(24,16),(22,14)],(10,13,12))
 poly([(25,7),(40,7),(39,17),(42,53),(53,72),(53,148),(14,148),(14,72),(25,51)],(25,54,43) if g else (16,39,74))
 poly([(14,76),(16,69),(27,53),(29,21),(30,62),(22,78),(21,139),(14,142)],(48,103,150))
 poly([(14,88),(53,88),(53,125),(14,125)],(76,116,151))
 poly([(26,90),(51,90),(51,122),(30,122)],(45,76,107))
 c.circle(b,(33,106),10,(25,36,100,255),-1)
 for p,q in [((25,9),(41,9)),((15,72),(25,55)),((15,87),(15,116)),((18,146),(32,146))]:c.line(b,p,q,(155,214,251,255),2)
 return b,-33,-80
bottles=[beer(0),beer(1)]
proc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1672x940','-r','24','-i','-','-vf','scale=1920:1080:flags=lanczos','-pix_fmt','yuv420p','-c:v','libx264','-crf','15','-preset','fast','-movflags','+faststart','pub-abucheos-v01-mudo.mp4'],stdin=subprocess.PIPE)
Y,X=np.mgrid[0:940,0:1672].astype('float32')
areas=[np.exp(-((X-x)/w)**2-((Y-y)/155)**2) for x,y,w in [(54,504,73),(475,556,73),(574,603,60),(660,600,76),(785,626,61),(1220,657,87),(1323,596,69),(1415,574,57)]]
rng=np.random.default_rng(73)
dust=rng.uniform([90,100],[700,470],(85,2))
for frame in range(96):
 t=frame/24
 dx=X.copy();dy=Y.copy()
 for i,f in enumerate(areas):
  q=t*(6+i*.7)+i*4
  dx+=f*(10*sin(q)+5*sin(2.6*t+i))
  dy+=f*(13*sin(q+.7)+5*cos(q*2))
 im=c.remap(a,dx,dy,c.INTER_LINEAR,borderMode=c.BORDER_REFLECT)
 for i,(start,duration,x0,y0,x1,top,spin) in enumerate([(0,.59,619,431,780,42,245),(.35,1.12,395,689,984,314,-483),(1.18,1.03,1454,720,735,392,560),(2.19,.95,684,728,1180,316,-457),(2.92,1.02,1271,743,823,366,515)]):
  u=(t-start)/duration
  if not 0<=u<=1.26:continue
  b=min(1,u)
  x=x0+(x1-x0)*b
  y=y0+(563-y0)*b-4*top*b*(1-b)
  if u>1:
   h=(u-1)*4
   x+=(x1-x0)*.08*h
   y+=40*h-47*sin(pi*h)
  if i==0:draw(im,obj,(619,431),spin*u,x-619,y-431,1-.48*b)
  else:draw(im,bottles[i%2],(0,0),spin*u,x,y,.97-.65*b)
 for i,(o,x,y,rot,amp,s) in reversed(list(enumerate(groups))):
  q=2*pi*s*t+i*.8
  r=rot*(.65*sin(q)+.35*sin(q*.43))
  hy=amp*(sin(q+.5)+.32*sin(2*q))
  hx=amp*.5*sin(q*.57)
  if i==2:draw(im,hand,(1080,598),r+11*sin(t*9)+5*sin(t*5),hx,hy+11)
  draw(im,o,(x,y),r,hx,hy)
 for j,(x,y) in enumerate(dust):
  u,v=int(x+t*(4+j%6)),int(y+sin(t+j)*4+t*4)
  if abs(v-.45*u-75)<74:im[v,u]=np.minimum(255,im[v,u].astype(int)+45)
 z=1.035+t*.009
 mat=c.getRotationMatrix2D((837,460),.08*sin(t*5),z)
 mat[:,2]+=[3*sin(t*4),3*cos(t*5)]
 im=c.warpAffine(im,mat,(W,H))
 if frame in [0,21,49,79]:c.imwrite('/tmp/pubcheck%d.jpg'%frame,c.resize(im,(720,405)))
 proc.stdin.write(im.tobytes())
proc.stdin.close()
assert proc.wait()==0
