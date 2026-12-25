import sys,subprocess
from comp import *
V=sys.argv[1]; D,N,OUT={'s':('fs',850,'Sally'),'b':('fb',448,'Botol')}[V]
LG=pre(cv2.imread(S+'logos.png',-1)); K=1080/464
if V=='s':
    SP=[sphere(x[2]) for x in INGT]; NM=['Niacinamide','Probiotik','Vitamin C','Tangerin','Prebiotik']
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
    return np.clip(f,0,255).astype(np.uint8)
if sys.argv[2]=='sheet': cv2.imwrite(S+f'q{V}.png',cv2.hconcat([cv2.resize(fr(int(float(x)*30)),(360,640),interpolation=cv2.INTER_AREA) for x in sys.argv[3].split(',')]))
else:
    k,M=int(sys.argv[2]),int(sys.argv[3]); cv2.setNumThreads(1); p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','fast','-crf','19','-pix_fmt','yuv420p','-threads','1',S+f'sg{V}{k}.mp4'],stdin=subprocess.PIPE)
    for n in range(N*k//M,N*(k+1)//M): p.stdin.write(fr(n).tobytes())
    p.stdin.close(); sys.exit(p.wait())
