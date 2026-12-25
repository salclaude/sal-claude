import cv2, numpy as np
S='/tmp/claude-0/s/822071359571/scratchpad/'
im=cv2.imread(S+'fr/379.png').astype(np.float32)
P=np.array([(83.5,243),(87,237),(93,234.5),(101,228.5),(150,220),(215,211),(250,207.5),(275,207),(283,209),(288,214),(292,226),
(303.5,285),(323,385),(329.5,421),(338.5,460),(393.5,745),(399,778),(394,786),(386,794),(372,799),(330,811),(265,829),(212,840.5),(200,837.5),(184.5,824),(182,812),(178.5,800),(171.5,765),(121.5,480),(118.5,461),(111.5,421),(107,400),(88.5,282)],np.float32)
W,H=640,1900
src=np.array([(81,236),(289,203.5),(401.5,803),(184,844)],np.float32)
dst=np.array([(20,20),(W-20,20),(W-20,H-20),(20,H-20)],np.float32)
M=cv2.getPerspectiveTransform(src,dst)
o=cv2.warpPerspective(im,M,(W,H),flags=cv2.INTER_LANCZOS4)
o=np.clip(o,0,255)
# denoise + sharpen for enlargement
o8=cv2.bilateralFilter(o.astype(np.uint8),9,14,7).astype(np.float32)
o8=np.clip(o8+1.1*(o8-cv2.GaussianBlur(o8,(0,0),4)),0,255)
p=cv2.perspectiveTransform(P[None],M)
A=np.zeros((H*2,W*2),np.uint8); cv2.fillPoly(A,[np.round(p[0]*2).astype(int)],255)
A=cv2.GaussianBlur(A,(0,0),3.5); A=cv2.resize(A,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
A=np.clip((A-.35)/.4,0,1)
# grade: body to clean warm white, base to neutral-gold glass
seam=cv2.perspectiveTransform(np.array([[(119,460),(330,424),(182,812),(395,765)]],np.float32),M)[0]; print(seam)
yy=np.arange(H)[:,None]
body=np.clip((yy-(seam[:2,1].mean()+6))/8,0,1)*np.ones((1,W))
g=o8/255; lum=g@np.array([.114,.587,.299],np.float32)
ybase=seam[2:,1].mean()
base=np.clip((yy-ybase+4)/14,0,1)*np.ones((1,W))
# body curve
ln=np.clip((lum-.13)/(.66-.13),0,1)**.92
tint=np.array([.955,.98,1.0],np.float32)
b=ln[...,None]*tint*.985
g=g*(1-body[...,None])+b*body[...,None]
bs=np.clip((lum-.18)*1.7+.12,0,1)[...,None]*np.array([.62,.86,1.05],np.float32)
g=g*(1-base[...,None])+bs*base[...,None]
cap=1-body
c=np.clip((g-.04)*1.18,0,1); g=g*(1-cap[...,None])+c*cap[...,None]
# cylinder-ish shading on body
x=np.linspace(-1,1,W)[None]; sh=1-.13*np.abs(x)**3-.05*(x>0)*x
g*= (1-body+body*sh)[...,None]
out=np.dstack([np.clip(g*255,0,255),A*255]).astype(np.uint8)
cv2.imwrite(S+'bottle.png',out)
bg=np.full((H,W,3),(60,90,60),np.float32); v=out[...,:3]*A[...,None]+bg*(1-A[...,None])
cv2.imwrite(S+'q.png',v)
