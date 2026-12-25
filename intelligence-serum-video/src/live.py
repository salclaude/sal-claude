import sys,subprocess
from comp import *
T=11.0; CUTS=[0,2.6,5.0,8.2]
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
def live(txt='LIVE',z=70):
    im=Image.new('RGBA',(W,190)); d=ImageDraw.Draw(im); f=mf(z,900); w=d.textlength(txt,font=f)/2+75
    sh=Image.new('RGBA',im.size); ImageDraw.Draw(sh).rounded_rectangle((W/2-w,38,W/2+w,162),62,fill=(20,0,5,190))
    d.rounded_rectangle((W/2-w,30,W/2+w,154),62,fill=(238,29,60),outline=WH,width=5); d.ellipse((W/2-w+34,74,W/2-w+70,110),fill=WH); d.text((W/2+26,92),txt,font=f,fill=WH,anchor='mm'); return fin(im,sh)
def pul(f,t,y,s=1): return over(f,LT('lv',live),W/2,y,s*(1+.04*np.sin(t*6)),0,smooth(t/.15))
def a0(t):
    f=shot(bgk('silk','silk_1',.72),1.05+.03*t,.5+.012*t,.5); f=rays(f,t,W/2,1000,.5)
    f=fl(f,SER,SS,330,1040,.54,t,0,-5,-900,-.3); f=fl(f,SER,SS,610,1020,.54,t,1.1,3,1000,.1); f=fl(f,JAR,JS,800,1300,.49,t,2.2,0,1000,.45); f=dust(f,t)
    f=over(f,LT('h0',lambda:head('MAK-MAK, JANGAN SCROLL DULU','JOM MASUK','LIVE SAYA',116)),W/2,480,1); return pul(f,t+.3,190)
def a1(t):
    f=shot(bgk('silk','silk_1',.72),1.22+.03*t,.42+.02*t,.45); f=rays(f,t,W/2,1010,.6)
    f=fl(f,SER,SS,300,1020,.46,t,0,-5,-900,.0); f=fl(f,SER,SS,520,1005,.46,t,1.1,3,-900,.12); f=fl(f,JAR,JS,725,1160,.56,t,2.2,0,1000,.25); f=dust(f,t)
    f=pop(f,LT('h1',lambda:head('PROMO SERUM','BELI 2 SERUM','PERCUMA NIGHT SPA 5g',112,80)),t-.05,420)
    return pop(f,LT('b1',lambda:bar([('Sementara stok masih ada',38,CR,DK)])),t-.55,1545) if t>.55 else f
def a2(t):
    f=shot(L('bgi',bgI),1.08+.02*t,.5+.01*t,.5); f=fl(f,SER,SS,W/2,1290,.42,t,0,0,1000,.02,10)
    for i,q in enumerate(('Kulit kering, sesuai ke?','Kulit kusam, nak mula macam mana?','Serum ni sapu bila?')):
        u=t-.25-.5*i
        if u>0: k=ease(u/.35); f=over(f,LT(f'q{i}',lambda q=q:bar([(q,40,CR,DK)])),W/2+(1 if i%2 else -1)*(1-k)*900,690+118*i+7*np.sin(t*2+i),1,0,k)
    f=dust(f,t); return pop(f,LT('h2',lambda:head('ADA SOALAN PASAL KULIT?','TANYA SAYA','DALAM LIVE',104)),t-.05,380)
def a3(t):
    f=shot(bgk('red','red_1'),1.03+.012*t,.5,.5); f=rays(f,t,W/2,1000,.4)
    f=fl(f,SER,SS,385,1100,.47,t,0,-3,-900,.0,12); f=fl(f,SER,SS,615,1085,.47,t,1.1,3,900,.15,12); f=fl(f,JAR,JS,765,1330,.38,t,2.2,0,900,.3,12)
    f=dust(f,t); f=pop(f,LT('h3',lambda:head('SAYA TUNGGU MAK-MAK','JUMPA DALAM','LIVE',104,130)),t-.05,500); f=pul(f,t,205)
    if t>.5: f=over(f,LT('b3',lambda:bar([('TEKAN GAMBAR PROFIL SAYA',44,YE,DK)])),W/2,1570,(.85+.15*ease((t-.5)/.3))*(1+.025*np.sin(t*7)),0,smooth((t-.5)/.16))
    return f
SH=[a0,a1,a2,a3]
def frame(n):
    t=n/FPS; i=max(j for j,c in enumerate(CUTS) if t>=c-1e-6); u=t-CUTS[i]; f=SH[i](u)
    if i and u<.18:
        a=smooth(u/.18); f=f*a+SH[i-1](CUTS[i]-CUTS[i-1]+u)*(1-a); f+=np.array([90,140,175],np.float32)*np.sin(np.pi*u/.18)*.45
    return np.clip(f*VG,0,255).astype(np.uint8)
if sys.argv[1]=='sheet': cv2.imwrite(S+'ql.png',cv2.hconcat([cv2.resize(frame(int(float(x)*FPS)),(320,569),interpolation=cv2.INTER_AREA) for x in sys.argv[2].split(',')]))
else:
    k,N=int(sys.argv[1]),int(sys.argv[2]); n=int(T*FPS); a,b=n*k//N,n*(k+1)//N
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-threads','1',S+f'segl{k}.mp4'],stdin=subprocess.PIPE)
    for i in range(a,b): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); sys.exit(p.wait())
