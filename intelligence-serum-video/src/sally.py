import sys,subprocess
from comp import *
V=sys.argv[1]; D,N,OUT={'s':('fs',850,'Sally'),'b':('fb',448,'Botol')}[V]
T_=N/30; LG=pre(cv2.imread(S+'logos.png',-1)); K=1080/464
from ayat import Y,CTA
SP=[sphere(x[2]) for x in INGT]
if V=='s':
    NM=['Niacinamide','Probiotik','Vitamin C','Tangerin','Prebiotik']
    def lab(t):
        im=Image.new('RGBA',(260,60)); sh=im.copy(); f=ft('SemiBold',22)
        ImageDraw.Draw(sh).text((130,32),t,font=f,fill=(20,8,0,255),anchor='mm',stroke_width=4,stroke_fill=(20,8,0,230)); ImageDraw.Draw(im).text((130,30),t,font=f,fill=(255,236,190),anchor='mm')
        return pre(np.array(Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(4)),im))[...,[2,1,0,3]])
    LB=[lab(x) for x in NM]
    e=[]
    for i in range(1,N+1):
        r=cv2.imread(S+f'ma/{i:04d}.png',0)[285:325].mean(0)>128; z=np.flatnonzero(r[60:200]); e.append(60+z[0] if len(z) else 120)
    e=np.array(e,float); p=np.pad(e,20,'edge'); e=np.array([np.median(p[i:i+41]) for i in range(N)]); p=np.pad(e,60,'edge'); k=np.exp(-.5*(np.arange(-60,61)/18)**2); HX=np.convolve(p,k/k.sum(),'valid')+66
ET=[0,1,2,2.8,11.3,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29]; EX=[551,680,568,1200,1200,608,625,642,636,727,739,756,784,636,670,653,642,568,551,597,597,597]  # tepi kiri botol
def panel(tag,a,b,i):
    im=Image.new('RGBA',(860,330)); sh=im.copy(); d=ImageDraw.Draw(im); e=ImageDraw.Draw(sh)
    cx=430 if i is None else 520; mw=790 if i is None else 610
    f=ft('Bold',32 if i is None else 40); w=d.textlength(tag,font=f)/2+26; h=26 if i is None else 32; e.rounded_rectangle((cx-w,70-h,cx+w,70+h),h,fill=(30,6,10,190)); d.rounded_rectangle((cx-w,64-h,cx+w,64+h),h,fill=(232,186,92,255)); d.text((cx,65),tag,font=f,fill=(50,16,10),anchor='mm')
    for tx,y,c,fn in((a,150,WH,'Bold'),(b,232,GOLD,'ExtraBold')):
        z=70; f=ft(fn,z)
        while d.textlength(tx,font=f)>mw: z-=2; f=ft(fn,z)
        e.text((cx,y+5),tx,font=f,fill=(30,6,10,255),anchor='mm',stroke_width=9,stroke_fill=(30,6,10,235)); d.text((cx,y),tx,font=f,fill=c,anchor='mm',stroke_width=4,stroke_fill=(62,12,26,255))
    o=pre(np.array(Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)),im))[...,[2,1,0,3]])
    if i is not None:
        k=cv2.resize(SP[i],(178,178),interpolation=cv2.INTER_AREA); al=k[...,3:]; q=o[68:246,28:206]; q*=1-al; q+=k
    return o
PN=[(a,b,panel(*c)) for a,b,*c in Y[V]]
def btn():
    im=Image.new('RGBA',(700,130)); d=ImageDraw.Draw(im); d.rounded_rectangle((20,22,680,118),48,fill=(0,0,0,110)); d.rounded_rectangle((20,14,680,110),48,fill=(255,214,40,255)); d.text((350,63),'TEKAN BEG KUNING SEKARANG',font=ft('Bold',38),fill=(60,20,15),anchor='mm'); return pre(np.array(im)[...,[2,1,0,3]])
BT=btn()
def fr(n):
    f=cv2.resize(cv2.imread(S+f'{D}/{n+1:04d}.png'),(W,1974),interpolation=cv2.INTER_LANCZOS4)[27:1947].astype(np.float32); f+=.5*(f-cv2.GaussianBlur(f,(0,0),3)); f=np.clip(f,0,255); t=n/30
    if V=='s':
        m=cv2.resize(cv2.imread(S+f'ma/{n+1:04d}.png',0),(W,1974),interpolation=cv2.INTER_CUBIC)[27:1947].astype(np.float32)/255; m=np.clip(m*1.6-.1,0,1)[...,None]
        cx=max(HX[n]*K,410); ed=np.interp(t,ET,EX); cy=362*K-27; L_=[]
        for i in range(5):
            u=(t-.25-.18*i)/.5
            if u<=0: continue
            a=2*np.pi*(t/7+i/5)+.6; k=ease(min(u,1)); z=np.sin(a); L_.append((z,i,cx+(300+(1-k)*500)*np.cos(a),cy+318*z,(.108+.018*z)*(.4+.6*k)))
        L_.sort(); src=f.copy(); done=False
        for z,i,x,y,s in L_:
            if z>0 and not done: f=f*(1-m)+src*m; done=True
            al=1-smooth((z+.45)/.2)*smooth((x-ed+75)/50); f=over(f,SP[i],x,y,s,7*np.sin(t*2+i),al); f=over(f,LB[i],x,y+s*340+17,1,0,al)
        if not done: f=f*(1-m)+src*m
    for j,(y0,y1) in enumerate(((0,166),(166,270),(270,480))):
        u=(t-.15-.2*j)/.45
        if u>0: k=ease(min(u,1)); f=over(f,LG[y0:y1],105-(1-k)*260,165+(y0+y1)/2,1,0,1)
    for a,b,p in PN:
        if a<=t<b: k=ease(min((t-a)/.3,1)); f=over(f,p,625+(1-k)*500,300+9*np.sin(t*2.4),1,.7*np.sin(t*1.6),smooth((t-a)/.15)*(1-smooth((t-b+.12)/.12) if b<T_ else 1))
    u=t-CTA[V]
    if u>0: f=over(f,BT,470,1500 if V=='s' else 1565,(.85+.15*ease(min(u/.3,1)))*(1+.02*np.sin(t*7)),0,smooth(u/.15))
    return np.clip(f,0,255).astype(np.uint8)
if sys.argv[2]=='sheet': cv2.imwrite(S+f'q{V}.png',cv2.hconcat([cv2.resize(fr(int(float(x)*30)),(360,640),interpolation=cv2.INTER_AREA) for x in sys.argv[3].split(',')]))
else:
    k,M=int(sys.argv[2]),int(sys.argv[3]); cv2.setNumThreads(1); p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','fast','-crf','19','-pix_fmt','yuv420p','-threads','1',S+f'sg{V}{k}.mp4'],stdin=subprocess.PIPE)
    for n in range(N*k//M,N*(k+1)//M): p.stdin.write(fr(n).tobytes())
    p.stdin.close(); sys.exit(p.wait())
