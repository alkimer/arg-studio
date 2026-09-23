from pathlib import Path
import subprocess
import json
import numpy as np

ROOT = Path(__file__).resolve().parent
VIDEO = next(ROOT.glob('tocho-sidewalk 7.30.26*PM.mp4'))
OUT = ROOT / 'loop_analysis'
OUT.mkdir(exist_ok=True)
w,h=192,296
raw = subprocess.check_output(['ffmpeg','-v','error','-i',str(VIDEO),'-vf',f'scale={w}:{h}','-f','rawvideo','-pix_fmt','rgb24','pipe:1'])
frames=np.frombuffer(raw,np.uint8).reshape(-1,h,w,3).astype(np.float32)/255
n=len(frames)
mask=~((frames[:,:,:,1]>frames[:,:,:,0]*1.18)&(frames[:,:,:,1]>frames[:,:,:,2]*1.3)&(frames[:,:,:,1]>.4))
mask[:,282:,150:]=False
clean=np.where(mask[:,:,:,None],frames,.45)
weights=np.ones((h,w),np.float32)
weights[:70]=.8
weights[70:155]=1
weights[155:]=1.7
dist=np.zeros((n,n))
sil=np.zeros((n,n))
for i in range(n):
    union=mask[i]|mask
    denom=np.maximum(1,(union*weights).sum(axis=(1,2)))
    dist[i]=(np.abs(clean-clean[i]).mean(axis=3)*union*weights).sum(axis=(1,2))/denom
    sil[i]=((mask!=mask[i])*weights).sum(axis=(1,2))/denom
score=dist+.12*sil
velocity=clean[2:]-clean[:-2]
candidates=[]
for i in range(2,n-2):
    for j in range(i+24,n-2):
        window=float(sum(score[i+d,j+d] for d in range(-2,3))/5)
        a=velocity[i-1].ravel();b=velocity[j-1].ravel()
        cosine=float(np.dot(a,b)/(np.linalg.norm(a)*np.linalg.norm(b)+1e-9))
        rank=window+.012*(1-cosine)
        candidates.append({'start':i+1,'matching':j+1,'end_inclusive':j,'length':j-i,'seconds':(j-i)/24,'pose_error':float(score[i,j]),'window_error':window,'velocity_cosine':cosine,'rank':rank,'actual_seam_error':float(score[j-1,i]),'ordinary_pre_end_error':float(score[j-1,j])})
candidates.sort(key=lambda c:c['rank'])
diverse=[]
for c in candidates:
    if all(abs(c['start']-d['start'])>4 or abs(c['matching']-d['matching'])>4 for d in diverse):diverse.append(c)
    if len(diverse)==12:break
best_pose=min(candidates,key=lambda c:c['pose_error'])
result={'video':str(VIDEO),'fps':24,'frames':n,'frame_numbers':'Blender timeline, 1-based; matching frame excluded from loop','best_pose':best_pose,'candidates':diverse,'current_range_comparison':next(c for c in candidates if c['start']==26 and c['matching']==93)}
(OUT/'scores.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
