#!/usr/bin/env python3
"""20 video conversion Hydra Fresh Tinted Moisturiser (preview).
Guna: python3 templates/hydra_conversion.py [nombor video ...]   (kosong = semua)"""
import os, shutil, subprocess, sys, wave
from pathlib import Path
from html import escape
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
P = ROOT / "projects" / "hydra-conversion"
M, A, OUT, COMP = P / "media", P / "composition" / "assets", P / "preview", P / "composition"
for d in (A, OUT): d.mkdir(parents=True, exist_ok=True)


def ff(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, a)], check=True)


# Watermark TikTok akaun sendiri: kiri di awal klip, kanan bawah selepas 3.2 s
WM = ("delogo=x=4:y=382:w=100:h=82:enable='lt(t,3.4)',"
      "delogo=x=372:y=636:w=90:h=82:enable='gt(t,3.1)',")
FULL = "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,unsharp=5:5:0.6"
CARD = ("split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=36,"
        "eq=brightness=-0.12[bg];[b]scale=1080:-2:flags=lanczos,unsharp=5:5:0.5,format=yuva420p,"
        "geq=lum='p(X,Y)':cb='p(X,Y)':cr='p(X,Y)':a='255*clip(min(Y,H-1-Y)/90,0,1)'[fg];[bg][fg]overlay=0:(H-h)/2+40")


def clip(name, src, ss, dur, vf):
    """Potong klip. Watermark dibuang mengikut masa asal sebelum dipotong."""
    out = A / f"{name}.mp4"
    if not out.exists():
        ff("-i", M / src, "-vf", f"{vf},trim=start={ss}:duration={dur},setpts=PTS-STARTPTS,fps=30,"
           f"tpad=stop_mode=clone:stop_duration={dur},trim=duration={dur},format=yuv420p",
           "-an", "-c:v", "libx264", "-crf", 17, "-g", 15, out)
    return f"{name}.mp4"


# Footage mami dan produk: (fail, mula, penapis sebelum skala)
FOOT = {
    "demoA": ("raw_doc6091.mp4", 0.6, WM + "hflip,"), "demoB": ("raw_doc6091.mp4", 3.6, WM + "hflip,"),
    "demoC": ("raw_doc6091.mp4", 6.4, WM + "hflip,"), "demoD": ("raw_doc6091.mp4", 9.2, WM + "hflip,"),
    "holdA": ("raw_0b87.mp4", 0.4, WM + "hflip,"), "holdB": ("raw_0b87.mp4", 5.0, WM + "hflip,"),
    "holdC": ("raw_0b87.mp4", 10.0, WM + "hflip,"),
    "jarA": ("promo_5316.mp4", 0.2, WM), "jarB": ("promo_5316.mp4", 4.0, WM), "jarC": ("promo_5316.mp4", 7.4, WM),
    "jarD": ("promo_5316.mp4", 10.6, WM),
    "texA": ("raw_doc6174.mp4", 2.8, "crop=394:700:35:148,"), "texB": ("raw_doc6174.mp4", 8.0, "crop=394:700:35:148,"),
    "texC": ("raw_doc6174.mp4", 14.0, "crop=394:700:35:148,"),
    "sizeA": ("raw_hydra1.mp4", 0.0, ""), "sizeB": ("raw_hydra1.mp4", 1.2, ""),
}
# Sally sapu dalam kereta: potong bar hitam bawah dan watermark di kanan
CAR = "delogo=x=2:y=430:w=175:h=215:enable='lt(t,3.5)',crop=945:1680:0:0,"
FOOT["carA"] = ("car/sally_kereta.mov", 0.0, CAR)
FOOT["carB"] = ("car/sally_kereta.mov", 3.9, CAR)
# Rakaman produk tambahan untuk video 21-25
for key, src, ss in (("lidA", "IMG_6407.mov", 0.3), ("swirlA", "IMG_6411.mov", 1.0), ("swirlB", "IMG_6411.mov", 19.0),
                     ("handA", "p8946.mp4", 3.0), ("stackA", "IMG_6383.mov", 0.3), ("boxA", "p7491.mp4", 2.0),
                     ("trio", "IMG_6419.mov", 1.0), ("boxB", "p6058.mp4", 3.5), ("boxC", "p9014.mp4", 5.0),
                     ("stackB", "IMG_6391.mov", 0.5)):
    FOOT[key] = (f"car/{src}", ss, "")
FOOT["demoE"] = ("raw_doc6091.mp4", 1.8, WM + "hflip,")
FOOT["demoF"] = ("raw_doc6091.mp4", 5.0, WM + "hflip,")
FOOT["demoG"] = ("raw_doc6091.mp4", 8.0, WM + "hflip,")
# Visual kad: (fail, mula, crop)
CARDS = {
    "face": ("vs/-3616591219478952971.mp4", 0.0, "crop=720:660:0:190,"),
    "melano": ("vs/-3616591219478952971.mp4", 3.0, "crop=720:660:0:200,"),
    "compare": ("vs/-3616591219478952971.mp4", 5.9, "crop=720:690:0:50,"),
    "triggers": ("vs/-3616591219478952971.mp4", 7.9, "crop=720:690:0:60,"),
    "sunA": ("vs/-8417518025693944624.mp4", 0.0, "crop=720:680:0:340,"),
    "sunB": ("vs/2449742826282873479.mp4", 0.5, "crop=720:680:0:440,"),
    "olive": ("olive.mp4", 0.0, "crop=720:680:0:180,"), "oliveoil": ("olive.mp4", 7.6, "crop=720:680:0:430,"),
    "aloe": ("bahan_ig3976.mp4", 2.6, "crop=720:680:0:110,"),
    "vite": ("bahan_ig4035.mp4", 7.3, "crop=436:410:70:606,"),
}

F1 = "SPF50+ PA++++ bantu lindungi kulit daripada sinaran UV."
F2 = "Satu sapuan: moisturiser, sunscreen dan tint."
F3 = "Tint ringan bantu kulit nampak lebih sekata."
F4 = "Sapu setiap pagi sebelum keluar rumah."
F5 = "Ratakan nipis dari tengah muka ke luar."
F6 = "Lembapkan kulit dan lindungi, dalam satu langkah."
SCI = {
    "uv": "Sinaran UV boleh merangsang penghasilan melanin.",
    "dark": "Jeragat boleh nampak lebih gelap bila kerap terkena matahari.",
    "cloud": "Sinaran UV masih sampai ke kulit walaupun hari mendung.",
    "uvab": "UVA dikaitkan dengan penuaan, UVB pula dengan kulit terbakar.",
    "hyper": "Hiperpigmentasi berlaku bila melanin berkumpul di satu kawasan.",
    "trig": "Sinaran UV, radang dan hormon boleh mencetuskan pigmentasi.",
}
C1, C2, C3, C4, C5 = ("Lindungi kulit mula pagi ini.", "Tengok harga hari ini.", "Pilih saiz anda.",
                      "Senangkan rutin pagi anda.", "Cuba sendiri teksturnya.")
# (hook, visual hook, visual sains, fakta, demo, isi, visual produk, sebab CTA, suara mami)
V = [
    ("Jeragat nampak makin gelap?", "face", "melano", "dark", "demoA", F1, "jarA", C1, False),
    ("Satu balang, tiga fungsi!", "holdA", "triggers", "uv", "demoB", None, "sizeA", C3, True),
    ("Tompok gelap di pipi makin ketara?", "compare", "sunA", "hyper", "demoC", F1, "jarB", C2, False),
    ("Malas nak pakai banyak lapis?", "sizeA", "melano", "uv", "demoD", F2, "texA", C4, False),
    ("Kulit kerap terdedah kepada matahari?", "sunB", "triggers", "uvab", "demoA", F4, "jarC", C1, False),
    ("Pagi kelam-kabut nak bersiap?", "demoB", "sunA", "cloud", "demoC", None, "jarD", C4, True),
    ("Hari mendung, perlu ke sunscreen?", "jarB", "triggers", "cloud", "demoB", F1, "texB", C1, False),
    ("Bibit jeragat mula nampak?", "face", "compare", "trig", "demoD", F3, "sizeB", C2, False),
    ("Selalu lupa pakai sunscreen?", "holdB", "sunB", "uvab", "demoA", F2, "jarA", C4, False),
    ("Kerap memandu waktu tengah hari?", "carA", "melano", "dark", "carB", F4, "texC", C1, False),
    ("Nak solek ringkas untuk pergi kerja?", "demoC", "compare", "hyper", "demoA", None, "sizeA", C3, True),
    ("Tengok tekstur ni dulu!", "texA", "sunB", "uv", "demoB", F5, "holdC", C5, False),
    ("Kenapa jeragat susah nak disorok?", "compare", "triggers", "trig", "demoD", F3, "jarC", C2, False),
    ("Umur 30-an, dah mula jaga kulit?", "holdC", "compare", "hyper", "demoB", F6, "jarD", C1, False),
    ("Moisturiser dan sunscreen berasingan?", "texB", "sunA", "uvab", "demoC", None, "jarB", C3, True),
    ("Duduk tepi tingkap sepanjang hari?", "sunB", "compare", "cloud", "demoD", F6, "sizeB", C4, False),
    ("Nak kulit nampak segar tanpa solek tebal?", "demoD", "melano", "trig", "demoA", F3, "texC", C5, False),
    ("Muka berminyak tapi rasa kering?", "jarD", "melano", "dark", "demoB", F5, "holdA", C2, False),
    ("Pipi berjeragat, dah guna sunscreen?", "face", "sunA", "uv", "demoC", F4, "texA", C1, False),
    ("Sunscreen, moisturiser dan BB cream sekali?", "jarC", "sunB", "dark", "demoA", None, "holdB", C4, True),
    ("Jeragat makin ketara lepas berpanas?", "lidA", "melano", "dark", "carB", F1, "swirlB", C1, False),
    ("Nak tengok tekstur dia dekat-dekat?", "swirlA", "sunB", "uv", "demoE", F5, "trio", C5, False),
    ("Pagi sibuk, nak yang senang?", "handA", "triggers", "trig", "demoF", F2, "boxB", C4, False),
    ("Warna kulit nampak tak sekata?", "stackA", "compare", "hyper", "carA", F3, "boxC", C2, False),
    ("Dah sapu sunscreen pagi ni?", "boxA", "sunA", "cloud", "demoG", F4, "stackB", C1, False),
]
VOICE_SUBS = [(0.0, 1.7, "Dalam ni ada tiga function."), (1.8, 3.9, "Dalam ni ada moisturiser, sunscreen dan juga BB cream."),
              (4.0, 6.9, "Tak payah lagi nak beli asing-asing, jimat poket korang.")]
PAIN_TAG = {"face", "compare", "sunA", "sunB", "melano", "triggers"}


def audio_assets():
    sr = 44100
    def save(name, x):
        x = (np.clip(x, -1, 1) * 32767).astype(np.int16)
        with wave.open(str(A / name), "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(x.tobytes())
    t = np.arange(int(sr * 1.4)) / sr
    save("chime.wav", sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, a, d in
                          [(1318.5, .22, 3.5), (1975.5, .12, 5), (2637, .06, 7)]) * np.minimum(1, t * 200))
    n = np.random.default_rng(1).normal(0, 1, int(sr * .6))
    n = np.convolve(n, np.ones(24) / 24, "same")
    save("whoosh.wav", n * np.sin(np.linspace(0, np.pi, len(n))) ** 2 * .45)
    for name, src, ss, dur in (("suara.wav", "raw_0b87.mp4", 4.2, 6.9), ("cta.wav", "raw_copy698.mp4", 5.9, 1.38)):
        ff("-ss", ss, "-t", dur, "-i", M / src, "-vn", "-af",
           f"highpass=f=80,loudnorm=I=-15:TP=-1.5,afade=t=in:d=0.05,afade=t=out:st={dur - .15}:d=0.15", "-ar", 44100, A / name)
    for pkg, f in (("playfair-display", "playfair-display-latin-700-normal"), ("poppins", "poppins-latin-500-normal"),
                   ("poppins", "poppins-latin-600-normal")):
        shutil.copy(ROOT / f"node_modules/@fontsource/{pkg}/files/{f}.woff2", A)
    shutil.copy(ROOT / "node_modules/gsap/dist/gsap.min.js", A)


CSS = """
@font-face{font-family:PF;src:url(assets/playfair-display-latin-700-normal.woff2)}
@font-face{font-family:PO;font-weight:500;src:url(assets/poppins-latin-500-normal.woff2)}
@font-face{font-family:PO;font-weight:600;src:url(assets/poppins-latin-600-normal.woff2)}
body{margin:0;background:#FBF6EC}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#FBF6EC;color:#3A2A22;font-family:PO}
.full{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}
.cardv{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}
.o{position:absolute;inset:0;color:#fff;text-shadow:0 2px 4px rgba(30,18,10,.95),0 0 16px rgba(30,18,10,.85),0 0 40px rgba(30,18,10,.6)}
.box{position:absolute;left:60px;width:870px;text-align:center;box-sizing:border-box}
.bottom{bottom:500px}
.top{top:280px;height:265px;display:flex;flex-direction:column;justify-content:center}
h1{font:700 78px/1.16 PF;margin:0;text-wrap:balance}
h2{font:700 58px/1.22 PF;margin:0;text-wrap:balance}
p{font:600 40px/1.35 PO;margin:12px 0 0;color:#FFE9B8;text-wrap:balance}
.eyebrow{font:600 30px PO;letter-spacing:7px;color:#FFD98A;margin-bottom:14px}
.line{width:130px;height:3px;background:#FFD98A;margin:18px auto 0}
.note{position:absolute;left:60px;width:870px;top:1392px;text-align:center;font:500 28px PO}
.tag{position:absolute;left:60px;width:870px;top:1270px;text-align:center;font:700 66px PF}
.btn{display:inline-block;color:#FFD98A;font:600 50px PO;border-bottom:3px solid #FFD98A;padding-bottom:6px}
.sweep{position:absolute;top:0;left:0;width:260px;height:1920px;z-index:90;opacity:0;pointer-events:none;background:linear-gradient(100deg,transparent,rgba(255,226,160,.55),transparent)}
"""


def build(i, spec):
    hook, hv, sv, fact, demo, point, prod, why, voice = spec
    d = [3.0, 3.0, 6.9, 3.6, 3.0] if voice else [3.5, 3.5, 3.8, 4.0, 3.0]
    st = [round(sum(d[:k]), 2) for k in range(5)]
    total = round(sum(d), 2)
    els, js = [], []

    def length(k): return round(d[k] + (0.35 if k < 4 else 0), 2)

    def video(id, file, start, dur, cls, z, fade=True):
        els.append(f'<video id="{id}" class="clip {cls}" style="z-index:{z}" src="assets/{file}" data-start="{start}" data-duration="{dur}" muted playsinline></video>')
        if fade: js.append(f'tl.fromTo("#{id}",{{opacity:0}},{{opacity:1,duration:.3}},{start});')
        js.append(f'tl.fromTo("#{id}",{{scale:1}},{{scale:1.06,duration:{dur},ease:"none"}},{start});')

    def over(id, start, dur, z, html, anim=True):
        els.append(f'<div id="{id}" class="clip o" style="z-index:{z}" data-start="{start}" data-duration="{dur}">{html}</div>')
        if anim: js.append(f'tl.fromTo("#{id} .in",{{opacity:0,y:36}},{{opacity:1,y:0,duration:.45,stagger:.12,ease:"power3.out"}},{round(start + .12, 2)});')

    def bg(id, start, dur, z, fade=True):
        pass

    def foot(key, k):
        src, ss, vf = FOOT[key]
        n = length(k)
        return clip(f"{key}_{n}", src, ss, n, vf + FULL)

    def card(key, dur):
        src, ss, vf = CARDS[key]
        return clip(f"{key}_{dur}", src, ss, dur, vf + CARD)

    # 1 Hook
    head = f'<div class="eyebrow in">CHARMS</div><h1 class="in">{escape(hook)}</h1>'
    if hv in CARDS:
        bg("b1", 0, length(0), 10, fade=False); video("v1", card(hv, length(0)), 0, length(0), "cardv", 11, fade=False)
        over("o1", 0, length(0), 12, f'<div class="box top">{head}</div><div class="note">Ilustrasi pendidikan.</div>', anim=False)
    else:
        video("v1", foot(hv, 0), 0, length(0), "full", 11, fade=False)
        over("o1", 0, length(0), 12, f'<div class="box bottom">{head}</div>', anim=False)
    # 2 Sains
    bg("b2", st[1], length(1), 20); video("v2", card(sv, length(1)), st[1], length(1), "cardv", 21)
    over("o2", st[1], length(1), 22, f'<div class="box top"><h2 class="in">{escape(SCI[fact])}</h2><div class="line in"></div></div>'
         '<div class="note">Ilustrasi pendidikan. Produk ini bukan rawatan jeragat.</div>')
    # 3 Demo mami
    video("v3", foot(demo, 2), st[2], length(2), "full", 31)
    if voice:
        for j, (a, b, text) in enumerate(VOICE_SUBS):
            over(f"s{j}", round(st[2] + a, 2), round(b - a, 2), 32, f'<div class="box bottom"><h2 class="in">{escape(text)}</h2></div>')
        els.append(f'<audio id="vo" src="assets/suara.wav" data-start="{st[2]}" data-duration="6.9" data-volume="1"></audio>')
    else:
        over("o3", st[2], length(2), 32, f'<div class="box bottom"><div class="eyebrow in">DEMO SALLY</div><h2 class="in">{escape(point)}</h2></div>')
    # 4 Bahan: tiga visual bergilir, satu teks kekal
    part = round(d[3] / 3, 2)
    order = [("aloe", "Aloe Vera"), ("olive" if i % 2 else "oliveoil", "Olive Oil"), ("vite", "Vitamin E")]
    order = order[i % 3:] + order[:i % 3]
    bg("b4", st[3], length(3), 40)
    for j, (key, label) in enumerate(order):
        s = round(st[3] + j * part, 2)
        n = part if j < 2 else round(length(3) - 2 * part, 2)
        video(f"i{j}", card(key, n), s, n, "cardv", 41, fade=j == 0)
        over(f"t{j}", s, n, 43, f'<div class="tag in">{label}</div>')
    over("o4", st[3], length(3), 42, '<div class="box top"><div class="eyebrow in">BAHAN PILIHAN</div>'
         '<h2 class="in">Aloe Vera organik, olive oil dan vitamin E.</h2><p class="in">Bantu kulit terasa lembap dan lembut.</p></div>')
    # 5 CTA
    video("v5", foot(prod, 4), st[4], 3.0, "full", 51)
    over("o5", st[4], 3.0, 52, '<div class="box bottom"><h2 class="in">Hydra Fresh Tinted Moisturiser</h2>'
         f'<p class="in">{escape(why)}</p><div class="in" style="margin-top:20px"><span class="btn">Tekan beg kuning sekarang.</span></div></div>')
    if i % 3 == 0:
        els.append(f'<audio id="ct" src="assets/cta.wav" data-start="{round(st[4] + .4, 2)}" data-duration="1.38" data-volume="1"></audio>')

    # Transisi dan bunyi lembut
    for k in range(1, 5):
        els.append(f'<div id="w{k}" class="sweep"></div>')
        js.append(f'tl.fromTo("#w{k}",{{x:-320,opacity:1}},{{x:1140,duration:.5,ease:"sine.inOut",immediateRender:false}},{round(st[k] - .15, 2)});')
        js.append(f'tl.set("#w{k}",{{opacity:0}},{round(st[k] + .36, 2)});')
        els.append(f'<audio id="fx{k}" src="assets/whoosh.wav" data-start="{round(st[k] - .2, 2)}" data-duration="0.6" data-volume="0.35"></audio>')
    for j, s in enumerate((0, st[3], st[4])):
        els.append(f'<audio id="ch{j}" src="assets/chime.wav" data-start="{s}" data-duration="1.4" data-volume="0.4"></audio>')

    html = (f'<!doctype html><html><head><meta charset="utf-8"><script src="assets/gsap.min.js"></script><style>{CSS}</style></head><body>'
            f'<div id="root" data-composition-id="main" data-width="1080" data-height="1920" data-start="0" data-duration="{total}">'
            + "\n".join(els) + '</div><script>window.__timelines=window.__timelines||{};const tl=gsap.timeline({paused:true});\n'
            + "\n".join(js) + "\nwindow.__timelines.main=tl;</script></body></html>")
    folder = COMP / f"v{i:02d}"
    folder.mkdir(exist_ok=True)
    (folder / "index.html").write_text(html)
    shutil.copytree(A, folder / "assets", dirs_exist_ok=True,
                    copy_function=lambda a, b: os.path.exists(b) or os.link(a, b))
    return folder, total


# Maksimum 5 hashtag: 3 hashtag brand, 1 produk, 1 masalah kulit
TAGS = "#charmscosmeticskincare #charmslover #charmshalaljakim #hydrafreshtintedmoisturiserspf50"
PROBLEM = ("jeragat pigmentasi tompokgelap pigmentasi kulitterbakar pigmentasi sinaranuv jeragat penuaankulit jeragat "
           "pigmentasi pigmentasi jeragat pigmentasi kulitterbakar pigmentasi pigmentasi kulitberminyak jeragat jeragat "
           "jeragat kulitkusam pigmentasi warnakulittaksekata sinaranuv").split()


def captions():
    out = ["# Caption TikTok: CHARMS Hydra Fresh Tinted Moisturiser (objektif Conversion)\n"]
    for i, s in enumerate(V, 1):
        out.append(f"## Video {i:02d}\n\n{s[0]} 🌿\n\nHydra Fresh Tinted Moisturiser SPF50+ PA++++: "
                   f"moisturiser, sunscreen dan tint dalam satu.\n\n{s[7]} Tekan beg kuning sekarang. 🛒\n\n"
                   f"{TAGS} #{PROBLEM[i - 1]}\n")
    (OUT / "caption.md").write_text("\n".join(out))


if __name__ == "__main__":
    audio_assets(); captions()
    env = dict(os.environ, HYPERFRAMES_NO_TELEMETRY="1")
    for i in map(int, sys.argv[1:] or range(1, len(V) + 1)):
        folder, total = build(i, V[i - 1])
        dst = OUT / f"CHARMS_Hydra_{i:02d}.mp4"
        r = subprocess.run(["npx", "hyperframes", "render", str(folder), "--fps", "30", "--crf", "21", "-o", str(dst)],
                           cwd=ROOT, env=env, capture_output=True, text=True)
        if r.returncode:
            sys.exit(r.stdout[-3000:] + r.stderr[-3000:])
        print(f"{dst.name} {total}s {dst.stat().st_size / 1e6:.1f}MB", flush=True)
