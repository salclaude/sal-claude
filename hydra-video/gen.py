"""Jana 20 video Hydra: python3 -I gen.py <nombor...>"""
import subprocess, sys, json, os, html, wave, shutil
import numpy as np
from concurrent.futures import ThreadPoolExecutor
ROOT=os.path.dirname(os.path.abspath(__file__)); SRC=ROOT+"/src"; SR=44100

# ---------- klip sumber ----------
def cover(zoom=1.0, fx=0.5, fy=0.5):
    return f"scale=w='ceil(max(1080/iw,1920/ih)*{zoom}*iw/2)*2':h=-2,crop=1080:1920:(iw-1080)*{fx}:(ih-1920)*{fy}"
def panel(crop):
    return (f"{crop},split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=34,eq=brightness=-0.08[bg];"
            f"[b]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2")
# tanda air TikTok akaun sendiri (kiri: 0-3s, kanan bawah: selepas)
LOGO="delogo=x=6:y=380:w=120:h=100:enable='lt(t,5.4)',delogo=x=368:y=640:w=92:h=96:enable='gt(t,2.2)',"
CLIP={ # nama: (fail, mula, penapis)
 "raw":("hydra_raw",0.0,cover(1.34,0.4,0.82)), "raw2":("hydra_raw",9.0,cover(1.34,0.4,0.82)),
 "bunga":("nak_hydra1",0.6,cover()), "tangan":("vid_5316",0.2,LOGO+cover()), "tangan2":("vid_5316",6.5,LOGO+cover()),
 "tiga":("p_6419",0.0,cover()), "buka":("p_6407",0.3,cover()), "tekstur":("p_6411",0.5,cover(1.0,0.5,0.5)),
 "tekstur2":("p_6411",12.0,cover(1.15,0.5,0.6)), "susun":("p_6391",0.0,cover()), "cahaya":("p_6384",0.0,cover()),
 "letak":("p_6383",0.2,cover()), "kotak":("p_6058",1.0,cover()), "kotak2":("p_7491",3.0,cover()),
 "pegang":("p_8946",2.5,cover()), "pegang2":("p_8946",7.0,cover()), "kotak3":("p_9014",2.0,cover()),
 "mami":("mami_raw",0.5,LOGO+cover()), "mami2":("mami_raw",7.5,LOGO+cover()),
 "mamipink":("nak_0b87",0.2,LOGO+cover()), "mamipink_v":("nak_0b87",5.5,LOGO+cover()), "mamipink2":("nak_0b87",9.5,LOGO+cover()),
 "kereta":("baru",0.0,"delogo=x=404:y=540:w=58:h=62,crop=464:752:0:0,"+cover()), "kereta2":("baru",3.4,"delogo=x=404:y=540:w=58:h=62,crop=464:752:0:0,"+cover()),
 "demo":("contoh",6.55,panel("crop=1080:960:0:340")), "demo2":("contoh",9.5,panel("crop=1080:960:0:340")),
 "uvsinar":("contoh",15.9,panel("crop=1080:920:0:360")), "tompok":("contoh",17.35,panel("crop=1080:920:0:360")),
 "melanin":("contoh",19.05,panel("crop=1080:920:0:360")),
 "kilang":("f_visit",0.0,panel("null")), "makmal":("f_equip",0.0,panel("null")), "mou":("f_sign",0.5,cover()),
}
# tetingkap bersih (saat) bagi petikan daripada video siap; diperlahankan jika perlu
WIN={"demo":2.35,"demo2":2.35,"uvsinar":1.35,"tompok":1.6,"melanin":2.1}
def run(a): subprocess.run(a,check=True)
def cut(name,dur,out):
    if os.path.exists(out): return
    enc=["-an","-r","30","-c:v","libx264","-crf","19","-preset","veryfast","-g","30","-pix_fmt","yuv420p","-t",f"{dur:.2f}",out]
    hold="tpad=stop_mode=clone:stop_duration=8,fps=30,setsar=1"
    if name=="bahan": # tiga panel: aloe vera, minyak zaitun, vitamin E
        fc=("[0:v]crop=720:426:0:470,scale=1080:640[a];[1:v]crop=720:426:0:440,scale=1080:640[b];"
            "[2:v]crop=480:284:48:0,scale=1080:640[c];[a][b][c]vstack=3,"+hold)
        run(["ffmpeg","-v","error","-y","-ss","0.8","-i",SRC+"/vis_3959.mp4","-ss","3.2","-i",SRC+"/vis_4004.mp4","-ss","6","-i",SRC+"/bahan_4035.mp4","-filter_complex",fc]+enc); return
    f,ss,vf=CLIP[name]
    w=WIN.get(name); slow=f"trim=duration={w},setpts={max(1,dur/w):.4f}*(PTS-STARTPTS)," if w else "setpts=PTS-STARTPTS,"
    # delogo guna masa asal klip, jadi potong selepas penapis
    run(["ffmpeg","-v","error","-y","-i",f"{SRC}/{f}.mp4","-filter_complex",f"[0:v]{vf},trim=start={ss},setpts=PTS-STARTPTS,{slow}{hold}"]+enc)

# ---------- audio ----------
def tone(f,d,a=0.4,dec=3.0):
    t=np.arange(int(d*SR))/SR
    return (np.sin(2*np.pi*f*t)+0.25*np.sin(4*np.pi*f*t)+0.08*np.sin(6*np.pi*f*t))*np.minimum(1,t/a if a>0 else 1)*np.exp(-t/dec)
def add(buf,x,at,g):
    i=int(at*SR); n=min(len(x),len(buf)-i)
    if n>0: buf[i:i+n]+=x[:n]*g
def audio(v,starts,total,out):
    rng=np.random.default_rng(v["n"]); buf=np.zeros(int(total*SR))
    key=[0,2,-3,5,-1][v["n"]%5]; bar=[2.4,2.2,2.6][v["n"]%3]
    chords=[[60,64,67,71],[57,60,64,67],[65,69,72,76],[62,65,69,72]]
    if v["n"]%2: chords=chords[2:]+chords[:2]
    hz=lambda m:440*2**((m+key-69)/12)
    mus=np.zeros_like(buf); k=0; t=0.0
    while t<total:
        c=chords[k%4]
        for m in c: add(mus,tone(hz(m-12),bar+0.6,0.7,4.0),t,0.035)
        order=[0,1,2,3,2,1] if v["n"]%4<2 else [0,2,1,3,1,2]
        for j,ix in enumerate(order): add(mus,tone(hz(c[ix]+12),1.2,0.005,0.35),t+j*bar/6,0.05)
        t+=bar;k+=1
    voice=np.zeros_like(buf); duck=np.ones_like(buf)
    for f,a,b,at in v.get("voice",[]):
        raw=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(a),"-t",str(b-a),"-i",f"{SRC}/{f}.mp4","-vn","-af","loudnorm=I=-15:TP=-1.5,afade=t=in:d=0.05","-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True,check=True).stdout,np.float32)
        add(voice,raw.astype(float),at,1.0)
        duck[int(max(0,at-0.2)*SR):int((at+b-a+0.2)*SR)]=0.28
    duck=np.convolve(duck,np.ones(4410)/4410,"same")
    buf=mus*duck*1.0+voice
    for i,s in enumerate(starts[1:],1):
        n=int(0.45*SR); x=rng.standard_normal(n); x=np.convolve(x,np.ones(12)/12,"same")-np.convolve(x,np.ones(60)/60,"same")
        add(buf,x*np.sin(np.linspace(0,np.pi,n))**2,max(0,s-0.22),0.10)          # whoosh lembut
        add(buf,tone(hz(88+[0,3,7][i%3]),0.9,0.003,0.22),s,0.07)                  # loceng halus
    for j,m in enumerate([76,79,83,88]): add(buf,tone(hz(m),1.4,0.003,0.45),starts[-1]+j*0.09,0.09)
    buf[:int(0.2*SR)]*=np.linspace(0,1,int(0.2*SR)); buf[-int(0.5*SR):]*=np.linspace(1,0,int(0.5*SR))
    buf=np.clip(buf,-0.98,0.98)
    with wave.open(out,"w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((buf*32767).astype(np.int16).tobytes())

# ---------- HTML ----------
def em(s):  # *perkataan* = italik emas
    p=html.escape(s).split("*"); return "".join(f"<em>{x}</em>" if i%2 else x for i,x in enumerate(p))
CSS="""
@font-face{font-family:M;font-weight:600;src:url(fonts/montserrat-latin-600-normal.woff2)}
@font-face{font-family:M;font-weight:700;src:url(fonts/montserrat-latin-700-normal.woff2)}
@font-face{font-family:M;font-weight:800;src:url(fonts/montserrat-latin-800-normal.woff2)}
@font-face{font-family:M;font-weight:800;font-style:italic;src:url(fonts/montserrat-latin-800-italic.woff2)}
@font-face{font-family:P;font-weight:700;font-style:italic;src:url(fonts/playfair-display-latin-700-italic.woff2)}
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;background:#17120d;font-family:M}
#root{position:relative;width:1080px;height:1920px;overflow:hidden}
.s,.s video,.full{position:absolute;left:0;top:0;width:1080px;height:1920px}
.shade{position:absolute;left:0;top:0;width:1080px;height:1920px;background:linear-gradient(180deg,rgba(15,10,5,.62) 0,rgba(15,10,5,.25) 32%,rgba(0,0,0,0) 45%,rgba(0,0,0,0) 62%,rgba(15,10,5,.5) 76%,rgba(15,10,5,.35) 100%)}
.top{position:absolute;left:90px;width:870px;top:230px;text-align:center;z-index:50}
.pill{display:inline-block;background:linear-gradient(180deg,#f7e3a6,#d6ad55);color:#241a0b;font-weight:800;font-style:italic;font-size:34px;padding:12px 30px;border-radius:40px;box-shadow:0 6px 20px rgba(0,0,0,.35);text-transform:uppercase}
.t1,.t2{font-weight:800;text-transform:uppercase;line-height:1.12;margin-top:12px;text-shadow:0 4px 18px rgba(0,0,0,.65),0 2px 3px rgba(0,0,0,.6)}
.t1{color:#fff;font-size:70px}.t2{color:#f3d384;font-size:76px}
.sub{position:absolute;left:110px;width:830px;bottom:480px;text-align:center;z-index:50}
.sub span{display:inline;background:rgba(20,14,8,.58);color:#fff;font-weight:700;font-size:44px;line-height:1.65;padding:8px 18px;border-radius:14px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.sub em{font-family:P;font-style:italic;color:#f7d98b;font-size:50px}
.tag{position:absolute;right:160px;bottom:430px;color:#fff;font-size:24px;font-weight:600;opacity:.85;text-shadow:0 1px 4px #000;z-index:50}
.lab{position:absolute;left:90px;width:870px;text-align:center;z-index:45}
.lab b{display:inline-block;background:rgba(255,250,240,.93);color:#3a2a10;font-size:42px;font-weight:800;padding:14px 32px;border-radius:40px;border:3px solid #d6ad55}
.lab i{display:block;margin-top:8px;color:#fff;font-size:34px;font-weight:700;font-style:normal;text-shadow:0 2px 8px #000,0 0 4px #000}
.cream{background:radial-gradient(circle at 50% 35%,#fffaf0,#ead9b8)}
.card{position:absolute;left:150px;width:780px;top:580px;height:700px;background:#fff;border:6px solid #d6ad55;border-radius:28px;overflow:hidden;box-shadow:0 30px 70px rgba(60,40,10,.35)}
.card img{width:100%;display:block}
.cta{position:absolute;left:110px;width:830px;top:1090px;text-align:center;z-index:50}
.btn{display:inline-block;background:#ffd21f;color:#1d1503;font-weight:800;font-size:56px;line-height:1.2;padding:28px 46px;border-radius:32px;box-shadow:0 14px 40px rgba(0,0,0,.45);text-transform:uppercase}
.why{margin-top:22px}.why span{background:rgba(20,14,8,.7);color:#fff;font-weight:700;font-size:40px;line-height:1.65;padding:8px 18px;border-radius:14px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.arrow{font-size:90px;color:#ffd21f;text-shadow:0 4px 14px #000;line-height:1;margin-top:14px}
"""
def diagram():  # ilustrasi asal: sinar UV -> melanin terkumpul -> jeragat
    rng=np.random.default_rng(7); o=['<svg viewBox="0 0 1080 1920" class="full">',
     '<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a1b0f"/><stop offset="0.27" stop-color="#553a22"/><stop offset="0.36" stop-color="#fbf1e3"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#bg)"/><circle cx="170" cy="700" r="85" fill="#f4b83a"/>',
     '<rect y="900" width="1080" height="170" fill="#f0c3a2"/><rect y="1070" width="1080" height="850" fill="#e7a98c"/>']
    for i in range(9): o.append(f'<ellipse cx="{60+i*125}" cy="955" rx="56" ry="32" fill="#f7d4b8"/><ellipse cx="{120+i*125}" cy="1025" rx="56" ry="32" fill="#f3cbae"/>')
    for i in range(5): o.append(f'<line class="ray" x1="{250+i*150}" y1="{600+i*18}" x2="{330+i*150}" y2="1070" stroke="#a46bd6" stroke-width="16" stroke-linecap="round" stroke-dasharray="46 30"/>')
    o.append('<path d="M540 1330 C500 1230 420 1200 400 1110 M540 1330 C545 1200 540 1150 545 1080 M540 1330 C600 1230 690 1220 700 1115" stroke="#7a4a2c" stroke-width="22" fill="none" stroke-linecap="round"/><circle cx="540" cy="1340" r="70" fill="#7a4a2c"/>')
    for i in range(70):
        x=540+rng.normal(0,95); y=1000+rng.normal(0,48); o.append(f'<circle class="dot" cx="{x:.0f}" cy="{y:.0f}" r="{rng.integers(8,17)}" fill="#6b3d22"/>')
    return "".join(o)+"</svg>"

def build(v):
    n=v["n"]; P=f"{ROOT}/proj"; sc=v["scenes"]; starts=[]; t=0
    for s in sc: starts.append(t); t+=s["d"]
    total=round(t,2); assert total<20,(n,total)
    body=[]; js=["const tl=gsap.timeline({paused:true});"]; X=0.28
    for i,(s,a) in enumerate(zip(sc,starts)):
        d=s["d"]; dd=min(d+X,total-a); k=s["k"]; w=f"w{i}"
        clip=f'data-start="{a:.2f}" data-duration="{dd:.2f}"'
        inner=""
        if k in CLIP or k=="bahan":
            fn=f"assets/{k}_{int(round((d+X)*100))}.mp4"; cut(k,d+X,f"{P}/{fn}")
            inner=f'<video id="v{i}" class="clip" muted playsinline src="{fn}" {clip} data-track-index="{i%2}"></video><div class="shade"></div>'
        elif k=="uv": inner=diagram()
        elif k.startswith("img:"):
            inner=f'<div class="full cream"></div><div class="shade"></div><div class="card"><img class="pan{i}" src="assets/{k[4:]}.jpg"></div>'
            js.append(f'tl.fromTo(".pan{i}",{{scale:1.0}},{{scale:1.07,duration:{dd},ease:"none"}},{a});')
        body.append(f'<div class="s" id="{w}" style="z-index:{i+1}">{inner}</div>')
        # peralihan lembut (dissolve + zoom halus)
        js.append(f'tl.set("#{w}",{{opacity:0}},0);tl.to("#{w}",{{opacity:1,duration:{X if i else 0.01}}},{a});')
        if i: js.append(f'tl.fromTo("#{w}",{{scale:1.07}},{{scale:1,duration:0.6,ease:"power2.out"}},{a});')
        if i<len(sc)-1: js.append(f'tl.set("#{w}",{{opacity:0}},{a+dd:.2f});')
        ov=lambda cls,idx,content,extra="": body.append(f'<div class="clip {cls}" id="{cls}{idx}" data-start="{a:.2f}" data-duration="{d:.2f}" data-track-index="{3+["top","sub","lab","tag","cta"].index(cls)}" {extra}>{content}</div>')
        if "h" in s:
            p,t1,t2=s["h"]
            ov("top",i,(f'<div class="pill">{em(p)}</div>' if p else "")+(f'<div class="t1">{em(t1)}</div>' if t1 else "")+(f'<div class="t2">{em(t2)}</div>' if t2 else ""),'style="z-index:50"')
            if a: js.append(f'tl.fromTo("#top{i}>*",{{y:36,opacity:0}},{{y:0,opacity:1,duration:0.4,stagger:0.08,ease:"back.out(1.5)"}},{a+0.05});')
        if "sub" in s: ov("sub",i,f"<span>{em(s['sub'])}</span>")
        if k=="bahan":
            labs=[("ALOE VERA","bantu lembapkan",520),("MINYAK ZAITUN","bantu lembutkan",1000),("VITAMIN E","antioksidan",1450)]
            body.append(f'<div class="clip full" data-start="{a:.2f}" data-duration="{d:.2f}" data-track-index="9" style="z-index:44">'+"".join(f'<div class="lab l{i}" style="top:{y}px"><b>{x}</b><i>{z}</i></div>' for x,z,y in labs)+'</div>')
            js.append(f'tl.fromTo(".l{i}",{{x:-60,opacity:0}},{{x:0,opacity:1,duration:0.4,stagger:0.35}},{a+0.1});')
        if k=="uv": ov("tag",i,"Ilustrasi")
        if k.startswith("img:") or k in("mou","kilang","makmal"): ov("tag",i,s.get("src",""))
        if k=="uv":
            js.append(f'tl.fromTo("#{w} .ray",{{strokeDashoffset:600}},{{strokeDashoffset:0,duration:{dd},ease:"none"}},{a});')
            js.append(f'tl.fromTo("#{w} .dot",{{opacity:0,scale:0,transformOrigin:"center"}},{{opacity:1,scale:1,duration:0.4,stagger:{(d-1.1)/70:.3f}}},{a+0.5});')
        if "cta" in s:
            ov("cta",i,f'<div class="btn">Tekan bakul<br>kuning sekarang</div><div class="arrow">&#8601;</div><div class="why"><span>{em(s["cta"])}</span></div>')
            js.append(f'tl.fromTo("#cta{i}>*",{{scale:0.6,opacity:0}},{{scale:1,opacity:1,duration:0.35,stagger:0.08,ease:"back.out(2)"}},{a+0.05});')
            js.append(f'tl.to("#cta{i} .btn",{{scale:1.06,duration:0.4,yoyo:true,repeat:3}},{a+0.8});')
    # sarikata suara (ikut masa sebenar)
    for j,(a,b,txt) in enumerate(v.get("cap",[])):
        body.append(f'<div class="clip sub" id="cap{j}" data-start="{a:.2f}" data-duration="{b-a:.2f}" data-track-index="10"><span>{em(txt)}</span></div>')
    audio(v,starts,total,f"{P}/assets/a{n}.wav")
    body.append(f'<audio id="au" class="clip" src="assets/a{n}.wav" data-start="0" data-duration="{total}" data-track-index="11" data-volume="1"></audio>')
    doc=(f'<!doctype html><html lang="ms"><head><meta charset="utf-8"><style>{CSS}</style><script src="gsap.min.js"></script></head><body>'
         f'<div id="root" data-composition-id="root" data-width="1080" data-height="1920" data-start="0" data-duration="{total}">{"".join(body)}</div>'
         f'<script>{"".join(js)}window.__timelines=window.__timelines||{{}};window.__timelines["root"]=tl;</script></body></html>')
    open(f"{P}/index.html","w").write(doc)
    return total
