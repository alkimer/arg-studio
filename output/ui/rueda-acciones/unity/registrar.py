import cv2, numpy as np, json, sys
D='/Users/marcoustarroz/PycharmProjects/arg-studio/output/ui/rueda-acciones/'
rueda=cv2.imread(D+'rueda-punk-sin-texto.png',cv2.IMREAD_UNCHANGED)
def gris(im):
    a=im[:,:,3:4].astype(float)/255; rgb=im[:,:,:3].astype(float)*a+128*(1-a)
    return cv2.cvtColor(rgb.astype(np.uint8),cv2.COLOR_BGR2GRAY)
sift=cv2.SIFT_create(8000)
kr,dr=sift.detectAndCompute(gris(rueda),None)
bf=cv2.BFMatcher()
res={}
for v in ['mirar','examinar','usar','empujar','hablar','agarrar']:
  for s in ['activo','inactivo']:
    im=cv2.imread(D+f'punk-estados/{v}-{s}.png',cv2.IMREAD_UNCHANGED)
    k,d=sift.detectAndCompute(gris(im),None)
    m=[a for a,b in bf.knnMatch(d,dr,k=2) if a.distance<0.75*b.distance]
    src=np.float32([k[x.queryIdx].pt for x in m]); dst=np.float32([kr[x.trainIdx].pt for x in m])
    M,inl=cv2.estimateAffinePartial2D(src,dst,method=cv2.RANSAC,ransacReprojThreshold=4)
    sc=np.hypot(M[0,0],M[1,0]); ang=np.degrees(np.arctan2(M[1,0],M[0,0]))
    res[f'{v}-{s}']=M.tolist()
    print(f'{v}-{s}: matches={len(m)} inliers={int(inl.sum())} escala={sc:.3f} rot={ang:.2f} t=({M[0,2]:.0f},{M[1,2]:.0f})')
json.dump(res,open('transform.json','w'))
