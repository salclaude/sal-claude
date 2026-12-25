import sys,subprocess
from comp import *
T=14.4; CUTS=[0,3.2,5.6,9.4,11.4]
SER=pre(cv2.imread(S+'serum.png',-1)); JAR=pre(cv2.imread(S+'jar.png',-1)); sH,sW=SER.shape[:2]; jH,jW=JAR.shape[:2]
def mf(s,w=800,it=False):
    f=ImageFont.truetype(S+('fonts/Montserrat-Italic.ttf' if it else 'fonts/Montserrat.ttf'),s); f.set_variation_by_axes([w]); return f
def fin(im,sh,b=9): o=np.array(Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(b)),im)); return pre(o[...,[2,1,0,3]])
def grad(w,h,a=(255,240,190),b=(222,170,70)):
    g=np.linspace(0,1,h)[:,None,None]; return Image.fromarray(np.broadcast_to((np.array(a)*(1-g)+np.array(b)*g),(h,w,3)).astype(np.uint8).copy()).convert('RGBA')
def head(tag,white,gold,s=104,s2=None):
    im=Image.new('RGBA',(W,470)); sh=Image.new('RGBA',(W,470)); d=ImageDraw.Draw(im); e=ImageDraw.Draw(sh); f=mf(40,800,True); w=d.textlength(tag,font=f)/2+34
    P=[(W/2-w+12,30),(W/2+w+12,30),(W/2+w-12,104),(W/2-w-12,104)]; m=Image.new('L',im.size,0); ImageDraw.Draw(m).polygon(P,fill=255); g=Image.new('RGBA',im.size); g.paste(grad(W,76),(0,29)); im.paste(g,(0,0),m); e.polygon([(x,y+6) for x,y in P],fill=(20,0,5,170))
    d.text((W/2,67),tag,font=f,fill=(50,20,10),anchor='mm'); y=185
    for tx,z,gd in ((white,s,0),(gold,s2 or s,1)):
        f=mf(z,900); 
        while d.textlength(tx,font=f)>960: z-=3; f=mf(z,900)
        e.text((W/2,y+7),tx,font=f,fill=(20,0,5,255),anchor='mm',stroke_width=6,stroke_fill=(20,0,5,200))
        if gd:
            m=Image.new('L',im.size,0); ImageDraw.Draw(m).text((W/2,y),tx,font=f,fill=255,anchor='mm'); g=Image.new('RGBA',im.size); g.paste(grad(W,int(z*.9)),(0,int(y-z*.45))); im.paste(g,(0,0),m)
        else: d.text((W/2,y),tx,font=f,fill=WH,anchor='mm')
        y+=int((s2 or s)*1.08)
    return fin(im,sh)
def bar(lines):
    """[(teks, saiz, latar, warna)] kad bertindih"""
    h=sum(int(z*2.1)+14 for _,z,_,_ in lines)+50; im=Image.new('RGBA',(W,h)); sh=Image.new('RGBA',(W,h)); d=ImageDraw.Draw(im); e=ImageDraw.Draw(sh); y=20
    for tx,z,bg,c in lines:
        f=mf(z,800); hh=int(z*2.1); w=d.textlength(tx,font=f)/2+36; assert w<530,tx
        if bg: d.rounded_rectangle((W/2-w,y,W/2+w,y+hh),18,fill=bg); e.rounded_rectangle((W/2-w,y+7,W/2+w,y+hh+7),18,fill=(20,0,5,170))
        else: e.text((W/2,y+hh/2+3),tx,font=f,fill=(20,0,5,255),anchor='mm',stroke_width=5,stroke_fill=(20,0,5,210))
        d.text((W/2,y+hh/2),tx,font=f,fill=c,anchor='mm'); y+=hh+14
    return fin(im,sh)
CR=(255,250,238); BU=(122,14,44); DK=(60,20,15); YE=(255,214,40)
def shd(sp):  # bayang lembut di belakang produk terapung
    a=cv2.copyMakeBorder(sp[...,3],60,60,60,60,cv2.BORDER_CONSTANT); a=cv2.GaussianBlur(a,(0,0),22)*.55; o=np.zeros(a.shape+(4,),np.float32); o[...,3]=a; return o
SS,JS=shd(SER),shd(JAR)
def fl(f,sp,sd,x,y,sc,t,ph=0,rot=0,fromx=0,t0=0,amp=16):
    """slide masuk dari sisi, kemudian terapung"""
    u=(t-t0)/.55
    if u<=0: return f
    b=1+1.9*(min(u,1)-1)**3+.9*(min(u,1)-1)**2  # ease-out-back (lajak sedikit)
    X=x+(1-b)*fromx; bl=int(min(abs(fromx)*max(0,1-u)**2*.10,80)); Y=y+amp*np.sin(t*2.3+ph); r=rot+1.6*np.sin(t*1.7+ph)
    f=over(f,sd,X+14,Y+30,sc,r,1); return over(f,sp,X,Y,sc,r,1,bl)
def bgk(k,n,dim=1): return L(k,lambda:up(n)*dim)
def rays(f,t,cx,cy,g=.35):  # cahaya emas lembut di belakang produk
    a=np.arctan2(YY-cy,XX-cx); r=np.hypot(XX-cx,YY-cy); f+=((.55+.45*np.sin(a*12+t*.8))*np.exp(-(r/520)**2)*(1-np.exp(-(r/170)**2))*g)[...,None]*np.array([70,150,225],np.float32); return f
X={}
def LT(k,fn):
    if k not in X: X[k]=fn()
    return X[k]
def pop(f,sp,t,y): return over(f,sp,W/2,y,.82+.18*ease(t/.3),0,smooth(t/.16))
def a0(t):
    f=shot(bgk('silk','silk_1',.72),1.05+.03*t,.5+.012*t,.5); f=rays(f,t,W/2,1000)
    f=fl(f,SER,SS,330,1005,.54,t,0,-5,-900,-.3); f=fl(f,SER,SS,610,985,.54,t,1.1,3,1000,.15); f=fl(f,JAR,JS,800,1270,.49,t,2.2,0,1000,.7)
    f=dust(f,t); f=over(f,LT('h0',lambda:head('PROMO INTELLIGENCE SERUM','BELI 2 SERUM','PERCUMA NIGHT SPA',112,88)),W/2,400,1)
    return pop(f,LT('b0',lambda:bar([('BELI 2 INTELLIGENCE SERUM',40,CR,DK),('PERCUMA 1 ADVANCE NIGHT SPA 5g',38,BU,WH)])),t-1.05,1620) if t>1.05 else f
def a1(t):
    f=shot(bgk('silk','silk_1',.72),1.22+.03*t,.42+.02*t,.45); f=rays(f,t,W/2,1010,.6)
    f=fl(f,JAR,JS,W/2+30,1010,.80+.015*t,t,0,0,1100,.02,22); f=dust(f,t); f=pop(f,LT('h1',lambda:head('HADIAH PERCUMA','ADVANCE','NIGHT SPA 5g',112)),t-.05,400)
    return pop(f,LT('b1',lambda:bar([('Percuma bila beli 2 Intelligence Serum',38,CR,DK)])),t-.55,1545) if t>.55 else f
P5=[(200,775,.36),(885,800,.38),(180,1125,.36),(900,1190,.38),(200,1475,.36)]
def a2(t):
    f=shot(L('bgi',bgI),1.08+.02*t,.5+.01*t,.5); sph=L('sph',lambda:[sphere(x[2]) for x in INGT])
    f=fl(f,SER,SS,W/2,1050,.60,t,0,0,1000,.02)
    for i,(x,y,s) in enumerate(P5):
        q=t-.4-.45*i
        if q>0:
            sd=1 if x>W/2 else -1; k=ease(q/.45); f=over(f,sph[i],x+sd*(1-k)*600,y+13*np.sin(t*2+i),s,0,1,int((1-k)*60)); f=over(f,LT(f'n{i}',lambda i=i:bar([(('Niacinamide','Probiotik','Vitamin C','Tangerin','Prebiotik')[i],31,None,WH)])),x+sd*(1-k)*600,y+s*340+34+13*np.sin(t*2+i),1,0,k)
    f=dust(f,t); f=pop(f,LT('h2',lambda:head('INTELLIGENCE SERUM','5 BAHAN UTAMA','DALAM 1 BOTOL',88)),t-.05,380)
    return f
def a3(t):
    fr=cv2.imread(S+f'fr/{212+int(t*FPS):03d}.png').astype(np.float32)[110:771,0:372]
    f=cv2.resize(fr,(W,H),interpolation=cv2.INTER_LANCZOS4); f+=.7*(f-cv2.GaussianBlur(f,(0,0),3.5)); f=np.clip(f*np.array([.9,.99,1.05],np.float32),0,255)
    f=dust(f,t,.5); f=pop(f,LT('h3',lambda:head('KENAPA BELI 2?','1 PAKAI','1 SIMPAN',84)),t-.05,300)
    return pop(f,LT('b3',lambda:bar([('Sapu serum selepas essence',38,CR,DK),('Hasil berbeza, perlu konsisten',34,CR,DK)])),t-.45,1540) if t>.45 else f
def a4(t):
    f=shot(bgk('red','red_1'),1.03+.012*t,.5,.5); f=rays(f,t,W/2,1000,.4)
    f=fl(f,SER,SS,385,1035,.49,t,0,-3,-900,.0,12); f=fl(f,SER,SS,615,1020,.49,t,1.1,3,900,.15,12); f=fl(f,JAR,JS,765,1290,.40,t,2.2,0,900,.4,12)
    f=dust(f,t); f=pop(f,LT('h4',lambda:head('SEMENTARA STOK MASIH ADA','BELI 2 SERUM','PERCUMA NIGHT SPA',84,68)),t-.05,420)
    if t>.7: f=over(f,LT('b4',lambda:bar([('TEKAN BEG KUNING SEKARANG',44,YE,DK)])),W/2,1570,(.85+.15*ease((t-.7)/.3))*(1+.025*np.sin(t*7)),0,smooth((t-.7)/.16))
    return f
SH=[a0,a1,a2,a3,a4]
def frame(n):
    t=n/FPS; i=max(j for j,c in enumerate(CUTS) if t>=c-1e-6); u=t-CUTS[i]; f=SH[i](u)
    if i and u<.18:
        a=smooth(u/.18); f=f*a+SH[i-1](CUTS[i]-CUTS[i-1]+u)*(1-a); f+=np.array([90,140,175],np.float32)*np.sin(np.pi*u/.18)*.45
    return np.clip(f*VG,0,255).astype(np.uint8)
if sys.argv[1]=='sheet': cv2.imwrite(S+'q.png',cv2.hconcat([cv2.resize(frame(int(float(x)*FPS)),(320,569),interpolation=cv2.INTER_AREA) for x in sys.argv[2].split(',')]))
else:
    k,N=int(sys.argv[1]),int(sys.argv[2]); n=int(T*FPS); a,b=n*k//N,n*(k+1)//N
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-threads','1',S+f'segp{k}.mp4'],stdin=subprocess.PIPE)
    for i in range(a,b): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); sys.exit(p.wait())
