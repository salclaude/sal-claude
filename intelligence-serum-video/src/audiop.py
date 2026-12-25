import numpy as np, wave
from scipy.signal import butter,sosfilt
S='/tmp/claude-0/s/822071359571/scratchpad/'; R=44100; T=14.4; n=int(R*T); t=np.arange(n)/R
rng=np.random.default_rng(3); L=np.zeros(n); Rr=np.zeros(n)
def add(x,at,g=1,pan=0):
    i=int(at*R); m=min(len(x),n-i)
    if m>0: L[i:i+m]+=x[:m]*g*(1-max(0,pan)); Rr[i:i+m]+=x[:m]*g*(1+min(0,pan))
f=lambda m:440*2**((m-69)/12)
# 96 bpm, warm pads + pluck
beat=60/104; bar=4*beat
ch=[(50,57,62,66,69),(47,54,59,62,66),(43,50,55,59,66),(45,52,57,61,64)]
for b in range(int(T/bar)+1):
    c=ch[b%4]; d=bar+.8; tt=np.arange(int(d*R))/R
    env=np.minimum(tt/.7,1)*np.minimum((d-tt)/.8,1)
    for k,m in enumerate(c):
        x=sum(np.sin(2*np.pi*f(m)*h*(1+e)*tt+k)/h**1.8 for h in(1,2,3) for e in(-.0015,.0015))
        add(x*env,b*bar,.028 if k else .05,(-.4,.4)[k%2])
    for s in range(8):
        m=c[(0,2,3,4,3,2,4,3)[s]]+12; tt=np.arange(int(1.2*R))/R
        x=(np.sin(2*np.pi*f(m)*tt)+.35*np.sin(4*np.pi*f(m)*tt))*np.exp(-tt*4.5)*np.minimum(tt/.004,1)
        add(x,b*bar+s*beat/2,.075,.5*np.sin(s)); add(x,b*bar+s*beat/2+beat*.75,.025,-.5*np.sin(s))
for q in range(int(T/beat)):
    if q*beat<0 : continue
    tt=np.arange(int(.3*R))/R
    if q%2==0: add(np.sin(2*np.pi*(48*tt+4*(1-np.exp(-tt*30))))*np.exp(-tt*12),q*beat,.28)
    h=rng.normal(size=int(.06*R))*np.exp(-np.arange(int(.06*R))/R*70); add(sosfilt(butter(2,7000,'hp',fs=R,output='sos'),h),q*beat+beat/2,.035,.3)
def drop(at,g=.3,b=900):
    tt=np.arange(int(.35*R))/R; add(np.sin(2*np.pi*(b*tt+b*1.1*tt**2*3))*np.exp(-tt*16),at,g)
def whoosh(at,d=.5,g=.5,pan=0):
    m=int(d*R); x=rng.normal(size=m); w=np.hanning(m)**1.5
    y=np.zeros(m)
    for i in range(8):
        a,b=i*m//8,(i+1)*m//8; lo=300+1800*np.sin(np.pi*(i+.5)/8); y+=sosfilt(butter(2,[lo,lo*2.5],'bp',fs=R,output='sos'),x)*np.exp(-((np.arange(m)-(a+b)/2)/(m/9))**2)
    add(y*w,at-d*.45,g,pan)
def chime(at,g=.07):
    tt=np.arange(int(1.4*R))/R
    for k,m in enumerate((86,90,93,98)): add(np.sin(2*np.pi*f(m)*tt)*np.exp(-tt*4),at+k*.05,g,(-.4,.4)[k%2])
CUTS=[0,3.2,5.6,9.4,11.4,11.4]; ING=[.1,.35,.9,6.0,6.45,6.9,7.35,7.8]
chime(1.15,.08)
for c in CUTS[1:]: whoosh(c,.5,.55)
for i,a in enumerate(ING): whoosh(a+.12,.4,.6,(.5,-.5)[i%2]); drop(a+.32,.22,800+90*i)
chime(CUTS[1]+.3); chime(CUTS[5]+.7)
x=np.stack([L,Rr],1); fo=np.minimum(1,np.minimum(t/.05,(T-t)/.9))[:,None]; x=np.tanh(x*1.3)*fo; x*=.8/abs(x).max()
w=wave.open(S+'ap.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((x*32767).astype('<i2').tobytes())
