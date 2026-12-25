import cv2, numpy as np, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from cfg import *
cv2.setNumThreads(1)
S=os.environ.get('SRC','/tmp/claude-0/s/822071359571/scratchpad/'); W,H=1080,1920
P=dict(skin='skinb_1',pod='pod_1',tang='tangerine_2',pro='probio_2'); 
import json
if os.path.exists(S+'picks.json'): P.update(json.load(open(S+'picks.json')))
rd=lambda n:cv2.imread(S+'g/'+n+'.png')
ease=lambda x:1-(1-min(max(x,0),1))**3
def smooth(x): x=min(max(x,0),1); return x*x*(3-2*x)
def up(n): return cv2.resize(rd(n),(1097,1920),interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
YY,XX=np.mgrid[0:H,0:W].astype(np.float32)
def shot(im,k,cx=.5,cy=.5,water=None,t=0):
    """zoom k; water=y mula (nisbah) -> riak air hidup"""
    h,w=im.shape[:2]; s=max(W/w,H/h)*k
    mx=(XX-W/2)/s+w*cx; my=(YY-H/2)/s+h*cy
    if water:
        d=np.clip((YY/H-water)/(1-water),0,1)
        mx=mx+d*7*np.sin(YY/(14+40*d)-t*5.5); my=my+d*5*np.sin(YY/(11+30*d)-t*4.5+XX/220)
    return cv2.remap(im,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
def over(bg,sp,cx,cy,sc=1,rot=0,al=1,blurx=0):
    """sp: BGRA float, tampal pada pusat (cx,cy)"""
    h,w=sp.shape[:2]; M=cv2.getRotationMatrix2D((w/2,h/2),rot,sc); 
    ex=[M@np.array(p) for p in((0,0,1),(w,0,1),(0,h,1),(w,h,1))]; ex=np.array(ex)+(cx-w/2,cy-h/2)
    x0,y0=np.floor(ex.min(0)).astype(int)-2-blurx; x1,y1=np.ceil(ex.max(0)).astype(int)+2+blurx
    x0,y0,x1,y1=max(x0,0),max(y0,0),min(x1,W),min(y1,H)
    if x1<=x0 or y1<=y0: return bg
    M[0,2]+=cx-w/2-x0; M[1,2]+=cy-h/2-y0
    q=cv2.warpAffine(sp,M,(x1-x0,y1-y0),flags=cv2.INTER_AREA if sc<.6 else cv2.INTER_LINEAR)
    if blurx>2: q=cv2.blur(q,(int(blurx)|1,1))
    a=q[...,3:]*al; r=bg[y0:y1,x0:x1]; r*=1-a; r+=q[...,:3]*al   # premultiplied
    return bg
def pre(bgra):
    f=bgra.astype(np.float32); f[...,3]/=255; f[...,:3]*=f[...,3:]; return f
BOT=pre(cv2.imread(S+'bottle.png',-1)); 
for k in range(1): BOT=cv2.resize(BOT,None,fx=.8,fy=.8,interpolation=cv2.INTER_AREA)
BH,BW=BOT.shape[:2]
def sphere(n):
    im=rd(n); g=cv2.GaussianBlur(cv2.cvtColor(im,6),(0,0),2)
    c=cv2.HoughCircles(g,cv2.HOUGH_GRADIENT,1,300,param1=60,param2=30,minRadius=300,maxRadius=375)
    x,y,r=c[0][0] if c is not None else (414,402,340)
    r-=5; Y,X=np.mgrid[0:832,0:832]; a=np.clip(r-np.hypot(X-x,Y-y),0,1.5)/1.5
    d=np.hypot(X-x,Y-y)/r; a=a*(.93+.07*np.clip((d-.6)/.3,0,1))
    o=np.dstack([im,(a*255)]); r=int(r)+3; x,y=int(x),int(y); pad=cv2.copyMakeBorder(o.astype(np.float32),60,60,60,60,cv2.BORDER_CONSTANT)
    return cv2.resize(pre(pad[y+60-r:y+60+r,x+60-r:x+60+r]),(680,680),interpolation=cv2.INTER_AREA)
ft=lambda n,s:ImageFont.truetype(S+f'fonts/Poppins-{n}.ttf',s)
GOLD=(255,214,120)
def text(lines,glow=(40,24,6),hh=None):
    """lines: (teks, font, saiz, warna) -> sprite; tengah"""
    h=hh or sum(int(l[2]*1.28) for l in lines)+80; im=Image.new('RGBA',(W,h)); sh=Image.new('RGBA',(W,h)); d=ImageDraw.Draw(im); e=ImageDraw.Draw(sh); y=40
    for tx,fn,s,c in lines:
        f=ft(fn,s); assert d.textlength(tx,font=f)<930,tx
        if c=='pill':
            w=d.textlength(tx,font=f)/2+44; hgt=s*.95
            d.rounded_rectangle((W/2-w,y+s*.64-hgt,W/2+w,y+s*.64+hgt),hgt,fill=(214,158,58,255)); e.rounded_rectangle((W/2-w,y+s*.64-hgt+6,W/2+w,y+s*.64+hgt+10),hgt,fill=glow+(170,)); d.text((W/2,y+s*.64),tx,font=f,fill=(38,22,6),anchor='mm')
        else:
            e.text((W/2,y+s*.64+4),tx,font=f,fill=glow+(255,),anchor='mm',stroke_width=7,stroke_fill=glow+(215,))
            d.text((W/2,y+s*.64),tx,font=f,fill=c,anchor='mm')
        y+=int(s*1.28)
    o=np.array(Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(11)),im)); return pre(o[...,[2,1,0,3]])
WH=(255,255,255)
TX=[text([('Kulit nampak kusam','Bold',74,WH),('walau dah guna serum?','Bold',74,WH),('Mungkin bukan salah kulit anda','SemiBold',46,GOLD)]),
 text([('Jangan pilih ikut trend.','Bold',72,WH),('Pilih ikut BAHAN.','ExtraBold',84,GOLD)]),
 text([('CHARMS','SemiBold',50,GOLD),('Intelligence Serum','ExtraBold',88,WH),('5 bahan utama dalam 1 botol','SemiBold',50,WH)]),
 text([('5 bahan. 1 serum.','ExtraBold',88,WH),('Ringkas untuk rutin harian','SemiBold',50,GOLD)]),
 text([('Kulit perlukan masa.','Bold',74,WH),('Konsisten + sunscreen','Bold',60,GOLD),('Hasil berbeza ikut kulit','SemiBold',46,WH)]),
 text([('Kenal bahan dulu,','Bold',72,WH),('baru pilih serum.','Bold',72,GOLD)])]
CTA=text([('','Bold',20,WH),('Tekan beg kuning sekarang','Bold',54,'pill'),('','Bold',34,WH),('Dermatologist Tested','SemiBold',42,WH)])
INGT=[('Niacinamide','Bantu kulit nampak lebih sekata','niac_1'),('Probiotik','Bantu sokong skin barrier',P['pro']),('Vitamin C','Bantu kulit nampak berseri','vitc_1'),('Ekstrak Tangerin','Sumber antioksidan semula jadi',P['tang']),('Prebiotik','Bantu keseimbangan kulit','prebio_1')]
ITX=[text([(f'BAHAN {i+1}/5','Bold',42,'pill'),('','Bold',22,WH),(a,'ExtraBold',100,WH),(b,'SemiBold',50,GOLD)]) for i,(a,b,_) in enumerate(INGT)]
rng=np.random.default_rng(5); DU=[(rng.uniform(0,W),rng.uniform(0,H),rng.uniform(2,7),rng.uniform(20,70),rng.uniform(0,6.3)) for _ in range(46)]
def dust(f,t,g=1):
    l=np.zeros((H//4,W//4,3),np.float32)
    for x,y,r,v,p in DU:
        yy=(y-v*t)%H; xx=x+22*np.sin(t*.9+p); a=(.45+.55*np.sin(t*2.6+p))*g
        if a>0: cv2.circle(l,(int(xx/4*8),int(yy/4*8)),int(r/4*8),(110*a,190*a,255*a),-1,cv2.LINE_AA,3)
    f+=cv2.resize(cv2.GaussianBlur(l,(0,0),1.3),(W,H)); return f
def title(f,sp,t,y,out=None):
    k=ease(t/.38); 
    return over(f,sp,W/2,y+(1-k)*46,1,0,smooth(t/.25)*(1 if out is None else 1-smooth((t-out)/.2)))
I={}
def L(k,fn):
    if k not in I: I[k]=fn()
    return I[k]
def s0(t): f=shot(L('skin',lambda:up(P['skin'])),1.02+.05*t,.5,.5+.012*t); f*=.93; return title(dust(f,t,.6),TX[0],t+.25,400)
def s1(t): f=shot(L('drop',lambda:up('drop_1')),1.04+.055*t,.5,.52,.72,t); f*=.95; return title(dust(f,t),TX[1],t,400)
def s2(t):
    im=L('ring',lambda:up('ring_1')); z=1.02+.03*t; f=shot(im,z,.5,.5,.74,t)
    keep=f.copy(); q=ease(t/.75); sc=.62+.02*t; by=1215; cy=by-BH*sc/2*(2*q-1) if q<1 else by-BH*sc/2
    cy=by+BH*sc/2-BH*sc*q+18*np.sin(t*2.4)*q*.4
    f=over(f,BOT,W/2,cy,sc)
    # bibir depan mangkuk cecair di hadapan botol
    s=1097/500*z*W/1097; cxr,cyr=W/2+(250-250)*s,H/2+(503-437.5)*s
    lip=cyr+34*s*np.sqrt(np.clip(1-((XX-cxr)/(196*s))**2,0,1)); m=np.clip((YY-lip)/10+.5,0,1)[...,None]*.93
    f=f*(1-m)+keep*m
    return title(dust(f,t),TX[2],t-.15,1555)
def bgI(): 
    b=cv2.GaussianBlur(up('bg_1'),(0,0),26); 
    return np.clip(b*np.array([.86,.98,1.14],np.float32)+10,0,255)
SLOT=[(215,1240,.44),(870,1010,.42),(200,850,.40),(880,1360,.45),(860,690,.34)]
def s3(t):
    T0=t+CUTS[3]; f=shot(L('bgi',bgI),1.08+.02*t,.5+.012*t,.5,None,t); f=dust(f,t)
    sph=L('sph',lambda:[sphere(x[2]) for x in INGT])
    for i,a in enumerate(ING):
        nx=ING[i+1] if i<4 else CLUSTER-.05; u=T0-a; o=T0-nx; d=1
        if u<0 or o>.45: continue
        k=ease(u/.42); ko=ease(o/.42) if o>0 else 0
        x=W/2+d*(1-k)*1080-d*ko*1080
        v=(980*3*(1-min(max(u/.42,0),1))**2/.42 if u<.42 else 0)+(1080*3*(1-o/.42)**2/.42 if 0<ko<1 else 0)
        bl=int(min(v/FPS*.55,90)); by=1010+14*np.sin(T0*2.2+i)
        f=over(f,sph[i],x,by,1.0+.05*min(u,1.1),-d*(1-k)*28+d*ko*18+2*np.sin(T0*1.7),1,bl)
        f=over(f,ITX[i],W/2+(1-k)*1080-ko*1080,400,1,0,1,0)
    c=T0-CLUSTER
    if c>0:
        k=ease(c/.5)
        for i in (4,2,1): 
            x,y,s=SLOT[i]; sd=1 if x>W/2 else -1; kk=ease((c-.05*i)/.45); f=over(f,sph[i],x+sd*(1-kk)*700,y+12*np.sin(T0*2+i),s,0,1,int((1-kk)*60))
        f=over(f,BOT,W/2,1080+(1-ease((c-.12)/.5))*1500,.68)
        for i in (0,3):
            x,y,s=SLOT[i]; sd=1 if x>W/2 else -1; kk=ease((c-.05*i)/.45); f=over(f,sph[i],x+sd*(1-kk)*700,y+12*np.sin(T0*2+i),s,0,1,int((1-kk)*60))
        f=title(f,TX[3],c-.1,340)
    return f
def s4(t):
    fr=cv2.imread(S+f'fr/{176+int(t*FPS):03d}.png').astype(np.float32)[187:848,0:372]
    f=cv2.resize(fr,(W,H),interpolation=cv2.INTER_LANCZOS4); f+=.7*(f-cv2.GaussianBlur(f,(0,0),3.5)); f*=np.array([.9,.99,1.05],np.float32); f=np.clip(f,0,255)
    return title(dust(f,t,.5),TX[4],t+.05,262)
PB=float(P.get('pod_y',1312)); 
def s5(t):
    im=L('pod',lambda:up(P['pod'])); f=shot(im,1.30+.012*t,.607,.45,.70,t); sc=.535+.008*t
    h=BH*sc; r=np.flipud(BOT).copy(); g=np.linspace(.42,0,BH,dtype=np.float32)[:,None,None]**1.2; g[int(BH*.55):]=0
    f=over(f,cv2.GaussianBlur(r*g,(0,0),5),W/2,PB+h/2-10,sc)
    sh=np.exp(-(((XX-W/2)/(BW*sc*.62))**2+((YY-PB)/20)**2)); f*=(1-.6*sh)[...,None]
    f=over(f,BOT,W/2,PB-h/2+(1-ease((t+.2)/.5))*-60,sc)
    # kilauan melintas botol
    u=(t-.5)/.6
    if 0<u<1:
        x0=W/2-BW*sc+2*BW*sc*u; gl=np.exp(-((XX-x0+(YY-PB+h/2)*.35)/38)**2); m=(np.abs(XX-W/2)<BW*sc*.46)&(YY<PB-8)&(YY>PB-h+10); f+=(gl*m*75)[...,None]
    f=title(dust(f,t),TX[5],t,300); p=1+.025*np.sin(t*7)
    return over(f,CTA,W/2,1545,p*(.9+.1*ease((t-.3)/.35)),0,smooth((t-.3)/.2))
HK=os.environ.get('HOOK','0')
HT={'1':[('Serum anda ada','Bold',78,WH),('5 bahan ni tak?','ExtraBold',92,GOLD),('Cuba semak label sekarang','SemiBold',48,WH)],
 '2':[('Beli serum','Bold',78,WH),('sebab viral?','ExtraBold',100,GOLD),('Baca ni dulu sebelum checkout','SemiBold',48,WH)],
 '3':[('Umur 30-an,','ExtraBold',92,GOLD),('kulit makin nampak kusam?','Bold',62,WH),('Kenal 5 bahan ni dulu','SemiBold',48,WH)]}
def h1(t):  # 5 buih bahan meluncur laju merentas skrin
    f=dust(shot(L('bgi',bgI),1.08+.02*t,.5,.5),t); sph=L('sph',lambda:[sphere(x[2]) for x in INGT])
    for i in range(5):
        x=W/2+560*(i+.15)-1130*t; f=over(f,sph[i],x,1060+(70 if i%2 else -50)+14*np.sin(t*3+i),.82,-t*10,1,12)
    return title(f,L('ht',lambda:text(HT['1'])),t+.25,400)
def h2(t):  # footage sebenar video 3 (tanda air di kiri dipotong keluar)
    fr=cv2.imread(S+f'fr/{12+int(t*FPS):03d}.png').astype(np.float32)[135:786,98:464]
    f=cv2.resize(fr,(W,H),interpolation=cv2.INTER_LANCZOS4); f+=.7*(f-cv2.GaussianBlur(f,(0,0),3.5)); f=np.clip(f*np.array([.9,.99,1.05],np.float32),0,255)
    return title(dust(f,t,.5),L('ht',lambda:text(HT['2'])),t+.25,1490)
def h3(t):
    f=shot(L('gel',lambda:up(P.get('gel','gel_1'))),1.06+.07*t,.5+.01*t,.5,.01,t*.5)*.88
    return title(dust(f,t,.7),L('ht',lambda:text(HT['3'])),t+.25,430)
s0={'0':s0,'1':h1,'2':h2,'3':h3}[HK]
SH=[s0,s1,s2,s3,s4,s5]
VG=(1-.22*np.clip(((XX-W/2)/760)**2+((YY-H/2)/1250)**2,0,1.2))[...,None]
def frame(n):
    t=n/FPS; i=max(j for j,c in enumerate(CUTS) if t>=c-1e-6); u=t-CUTS[i]; f=SH[i](u)
    if i and u<.2:
        a=smooth(u/.2); pv=SH[i-1](CUTS[i]-CUTS[i-1]+u) if i!=5 else SH[4](1.49); f=f*a+pv*(1-a); f+=np.array([70,120,165],np.float32)*np.sin(np.pi*u/.2)*.45
    f*=VG
    if t>T-.25: f*=1-.0*(t-T)
    return np.clip(f,0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='sheet':
        ts=[float(x) for x in sys.argv[2].split(',')]; cv2.imwrite(S+'q.png',cv2.hconcat([cv2.resize(frame(int(x*FPS)),(360,640),interpolation=cv2.INTER_AREA) for x in ts]))
    else:
        import subprocess
        k,N=int(sys.argv[1]),int(sys.argv[2]); n=int(T*FPS); a,b=n*k//N,n*(k+1)//N
        if HK!='0': k,a,b='h'+HK,0,n//4  # hanya segmen pertama berubah
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-threads','1',S+f'seg{k}.mp4'],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(frame(i).tobytes())
        p.stdin.close(); sys.exit(p.wait())
