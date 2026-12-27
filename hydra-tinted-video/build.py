"""CHARMS Hydra Tinted: video 3 saiz, tulisan gold + hitam, 18 s, 1080x1920, dengan .vtt sepadan.
Guna: python3 build.py <folder_frame_asal> <folder_frame_tajam> <folder_font> [saat_pratonton ...]
GAYA=slide: slide produk studio hitam + gold, susunan 5gm, 15gm, 30gm (juga eksport 3 slide PNG)."""
import math, os, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance, ImageChops

RAW, SR, FONTS = map(Path, sys.argv[1:4]); PREV = [float(x) for x in sys.argv[4:]]
D = Path(__file__).parent; OUT = D / "output"; NAMA = "CHARMS_Hydra_Tinted_3_saiz_gold_hitam"
W, H, FPS, DUR = 1080, 1920, 30, 18.0
SLIDE = os.environ.get("GAYA") == "slide"
TEMPOH = SLIDE and os.environ.get("TEMPOH") == "1"   # TEMPOH=1: papar tempoh penggunaan bawah saiz
AKH = "_tempoh" if TEMPOH else ""
if SLIDE: NAMA = "CHARMS_Hydra_Tinted_slide_5g_15g_30g" + AKH
F = lambda n, s: ImageFont.truetype(str(FONTS / f"Poppins-{n}.ttf"), s)
HITAM = (14, 11, 8, 255)

# ---- skrip: (mula, tamat, tajuk, saiz tajuk, baris 2, pil) ----
S = [
 (0.0, 3.5, ["Nak cuba Hydra Tinted?", "ADA 3 SAIZ!"], "Pilih ikut keperluan awak", None),
 (3.5, 7.0, ["30gm"], "2 – 3 bulan penggunaan", "Dah serasi & pakai hari-hari"),
 (7.0, 10.5, ["15gm"], "1 – 2 bulan penggunaan", "Muat dalam beg, senang bawa"),
 (10.5, 14.0, ["5gm"], "Cukup untuk 2 minggu", "Baru nak cuba? Mula di sini"),
 (14.0, 18.0, ["Pilih SAIZ AWAK!"], "Nak yang mana satu?", "Tekan beg kuning di bawah"),
]
if SLIDE:                                    # susun semula: 5gm, 15gm, 30gm
    S[1:4] = [(3.5*k, 3.5*k+3.5, *S[j][2:]) for k, j in ((1, 3), (2, 2), (3, 1))]
    S[1:4] = [(*x[:3], *(x[3:5] if TEMPOH else (None, None))) for x in S[1:4]]     # slide produk: gambar + label saiz sahaja
    S[0] = (0.0, 3.5, ["HYDRA TINTED", "ADA 3 SAIZ!"], "Yang mana sesuai untuk awak?", None)   # tajuk depan
LABEL = [("30gm", "2 – 3 bulan"), ("15gm", "1 – 2 bulan"), ("5gm", "2 minggu")]
if SLIDE and not TEMPOH: LABEL = [("30gm", ""), ("15gm", ""), ("5gm", "")]

def emas(w, h):
    k = [(0, (255, 240, 178)), (.42, (247, 205, 92)), (.55, (214, 156, 38)), (.75, (246, 200, 84)), (1, (255, 234, 160))]
    y = np.linspace(0, 1, max(h, 2)); a = np.stack([np.interp(y, [p for p, _ in k], [c[i] for _, c in k]) for i in range(3)], 1)
    return Image.fromarray(np.repeat(a[:, None], w, 1).astype("uint8")).convert("RGBA")

def bayang(im, r=14, dy=10, op=.6):
    a = Image.new("L", im.size); a.paste(im.getchannel("A"), (0, dy)); a = a.filter(ImageFilter.GaussianBlur(r)).point(lambda v: int(v * op))
    b = Image.new("RGBA", im.size, (0, 0, 0, 0)); b.putalpha(a); return Image.alpha_composite(b, im)

def teks(t, size, st=9, maxw=900):          # gold bergradien, garis tepi hitam
    f = F("ExtraBold", size)
    while f.getlength(t) > maxw: size -= 2; f = F("ExtraBold", size)
    w, h = int(f.getlength(t)) + 90, int(size * 1.3) + 70
    im = Image.new("RGBA", (w, h)); ImageDraw.Draw(im).text((w/2, h/2), t, font=f, anchor="mm", fill=HITAM, stroke_width=st, stroke_fill=HITAM)
    m = Image.new("L", (w, h)); ImageDraw.Draw(m).text((w/2, h/2), t, font=f, anchor="mm", fill=255)
    b = m.getbbox(); g = Image.new("RGBA", (w, h)); g.paste(emas(w, b[3]-b[1]), (0, b[1])); im.paste(g, (0, 0), m)
    return bayang(im)

def pil(t, size, gaya, pad=38):             # "hitam" = kotak hitam tulisan gold; "gold" = kotak gold tulisan hitam
    f = F("Bold", size); w, h = int(f.getlength(t)) + pad*2, int(size * 1.75); P = 30
    m = Image.new("L", (w*2, h*2)); ImageDraw.Draw(m).rounded_rectangle((0, 0, w*2-1, h*2-1), h, fill=255); m = m.resize((w, h), Image.LANCZOS)
    b = Image.new("RGBA", (w+P*2, h+P*2)); b.paste(emas(w, h), (P, P), m)
    if gaya == "hitam":
        k = 4; mi = m.resize((w-k*2, h-k*2), Image.LANCZOS); b.paste(Image.new("RGBA", mi.size, HITAM), (P+k, P+k), mi)
    ImageDraw.Draw(b).text((b.width/2, b.height/2), t, font=f, anchor="mm", fill=((255, 255, 255) if TEMPOH else (250, 212, 108)) if gaya == "hitam" else HITAM)
    return bayang(b, 10, 6, .55)

def bintang(r):
    n = r*2+1; y, x = np.mgrid[-r:r+1, -r:r+1] / r; a = np.clip(1 - (np.abs(x)**.5 + np.abs(y)**.5), 0, 1) ** .7
    g = np.exp(-(x*x+y*y)*9) * .35; im = Image.new("RGBA", (n, n), (255, 228, 150, 255)); im.putalpha(Image.fromarray((np.clip(a+g*(1-np.hypot(x, y)).clip(0), 0, 1)*255).astype("uint8"))); return im

def produk(n, w):
    im = Image.open(D / f"aset/{n}.png"); im = im.resize((w, round(im.height*w/im.width)), Image.LANCZOS)
    P = 70; c = Image.new("RGBA", (im.width+P*2, im.height+P*2)); c.paste(im, (P, P)); return bayang(c, 26, 26, .62)

clamp = lambda v: max(0., min(1., v))
smooth = lambda v: (lambda x: x*x*(3-2*x))(clamp(v))
def back(v): v = clamp(v) - 1; return 1 + 2.4*v**3 + 1.4*v**2

def letak(fr, im, cx, cy, sk=1., rot=0., al=1.):
    if al <= 0 or sk <= .02: return
    if rot: im = im.rotate(rot, Image.BICUBIC, expand=True)
    if abs(sk-1) > .001: im = im.resize((max(1, round(im.width*sk)), max(1, round(im.height*sk))), Image.BICUBIC)
    if al < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v*al)))
    fr.paste(im, (round(cx-im.width/2), round(cy-im.height/2)), im)

# gradien gelap supaya tulisan jelas
yy = np.linspace(0, 1, H); g = np.clip(1 - yy/.36, 0, 1)**1.1*.62 + np.clip((yy-.8)/.2, 0, 1)*.35
GELAP = Image.fromarray(np.repeat((g*255)[:, None], W, 1).astype("uint8")); HB = Image.new("RGB", (W, H), (12, 8, 4))

def footage(i):
    a = Image.open(RAW / f"a{i:03d}.png").convert("RGB").resize((1080, 1974), Image.LANCZOS)
    s = Image.open(SR / f"a{i:03d}.png").convert("RGB")
    return Image.blend(a, s, .62)            # gabung supaya huruf pada label kekal asal

OFF = 270                                    # turunkan footage: ruang tulisan atas, produk tak tertutup
sm = Image.new("L", (W, H), 0); sm.paste(255, (0, OFF+60, W, H)); sm = sm.filter(ImageFilter.GaussianBlur(28))
def hook(t):
    im = footage(min(121, 1 + int(t*FPS)))
    atas = Image.new("RGB", (W, H)); atas.paste(im.crop((0, 0, W, OFF+130)).transpose(Image.FLIP_TOP_BOTTOM), (0, -130+0)); atas.paste(im, (0, OFF))
    b = atas.resize((W//6, H//6), Image.BILINEAR).filter(ImageFilter.GaussianBlur(5)).resize((W, H), Image.BICUBIC)
    b.paste(atas, (0, 0), sm); return b
def latar(t):                                # footage sama, kabur + hangat, bergerak ulang-alik
    n = int((t-3.5)*FPS*.7) % 160; i = 85 + (n if n < 80 else 160-n)
    z = 1.12 + .05*math.sin(t*.7)
    im = Image.open(RAW / f"a{i:03d}.png").convert("RGB").resize((180, 329)).filter(ImageFilter.GaussianBlur(4.2))
    w, h = 180/z, 320/z; im = im.crop(((180-w)/2, (329-h)/2, (180+w)/2, (329+h)/2)).resize((W, H), Image.BICUBIC)
    return Image.blend(ImageEnhance.Color(im).enhance(1.3), Image.new("RGB", (W, H), (52, 30, 8)), .36)
gy, gx = np.mgrid[0:H:4, 0:W:4]; HALO = Image.fromarray((np.exp(-(((gx-540)/430)**2+((gy-1060)/480)**2)*1.3)*135).astype("uint8")).resize((W, H), Image.BICUBIC)
CAHAYA = Image.new("RGB", (W, H), (255, 214, 128))

T = [dict(h=[teks(x, z) for x, z in zip(s[2], ([122 if SLIDE else 82, 138] if i == 0 else [98 if SLIDE else 112] if i == 4 else [230 if SLIDE else 190]))],
          a=pil(s[3], 54 if TEMPOH and 0 < i < 4 else 50 if i else 48, "hitam") if s[3] else None, b=pil(s[4], 46 if i == 4 or TEMPOH else 42, "gold") if s[4] else None) for i, s in enumerate(S)]
BESAR = {"30gm": produk("30gm", 690), "15gm": produk("15gm", 600), "5gm": produk("5gm", 440)}
AKHIR = [(produk("30gm_rasmi" if SLIDE else "30gm", 350 if SLIDE else 330), 540, 835, 1088), *([(produk("15gm_rasmi", 290), 305, 1390, 1550), (produk("5gm_rasmi", 210), 770, 1385, 1550)] if SLIDE else
         [(produk("15gm", 290), 300, 1345, 1575), (produk("5gm", 205), 745, 1375, 1575)])]
LB = [pil(f"{a} · {b}" if b else a, 34 if b else 44, "hitam", 28 if b else 36) for a, b in LABEL]
STAR = {r: bintang(r) for r in (26, 40, 56)}
rng = np.random.default_rng(7); BT = [(rng.uniform(70, 940), rng.uniform(640, 1560), int(rng.choice([26, 40, 56])), rng.uniform(0, 6.28), rng.uniform(1.6, 2.8)) for _ in range(11)]

# ---- slide studio: latar hitam, cahaya gold, bingkai, podium ----
def studio(podium=True):
    y, x = np.mgrid[0:H:2, 0:W:2].astype(np.float32)
    g = np.exp(-(((x-540)/520)**2 + ((y-1010)/560)**2)*1.5)[..., None]; v = np.exp(-(((x-540)/900)**2 + ((y-300)/500)**2))[..., None]
    a = np.array([13, 10, 7]) + g*np.array([150, 98, 30]) + v*np.array([14, 9, 3]) + np.random.default_rng(1).normal(0, 1.2, g.shape)
    im = Image.fromarray(a.clip(0, 255).astype("uint8")).resize((W, H), Image.BICUBIC).convert("RGBA")
    L = Image.new("RGBA", (W*2, H*2)); d = ImageDraw.Draw(L)
    for k, w, c in ((44, 5, (236, 190, 84, 255)), (62, 2, (236, 190, 84, 150))): d.rounded_rectangle((k*2, k*2+80, W*2-k*2, H*2-k*2-20), 60-k//2, outline=c, width=w)
    if podium:
        def ell(cy, rx, ry, **q): d.ellipse(((540-rx)*2, (cy-ry)*2, (540+rx)*2, (cy+ry)*2), **q)
        for cy, rx, ry, dep in ((1530, 450, 118, 70), (1440, 385, 100, 70)):
            G = emas(rx*4, 10).resize((rx*4, (dep+ry)*2)); m = Image.new("L", L.size); dm = ImageDraw.Draw(m)
            dm.ellipse(((540-rx)*2, (cy+dep-ry)*2, (540+rx)*2, (cy+dep+ry)*2), fill=255); dm.rectangle(((540-rx)*2, cy*2, (540+rx)*2, (cy+dep)*2), fill=255)
            xs = np.linspace(-1, 1, L.width//4); sh = np.interp(np.abs(np.linspace(-W, W, L.width)/(rx*2)*1.0), [0, .3, .62, .8, 1], [.30, .16, .62, .22, .08])
            col = np.stack([sh*250, sh*196, sh*92], 1); side = Image.fromarray(np.repeat(col[None].clip(0, 255), L.height, 0).astype("uint8")).convert("RGBA")
            L.paste(side, (0, 0), m); ell(cy, rx, ry, fill=(30, 22, 12, 255), outline=(248, 208, 104, 255), width=7); ell(cy, rx-22, ry-8, outline=(236, 190, 84, 90), width=2)
    return Image.alpha_composite(im, L.resize((W, H), Image.LANCZOS)).convert("RGB")
if SLIDE:
    LEBAR = {"5gm": 560, "15gm": 740, "30gm": 750}; SB = {}
    for n, w in LEBAR.items():
        bg = studio(); im = Image.open(D/f"aset/{n}_rasmi.png"); im = im.resize((w, round(im.height*w/im.width)), Image.LANCZOS); by0 = 1470
        s = Image.new("L", (W, H)); ImageDraw.Draw(s).ellipse((540-w*.50, by0-95, 540+w*.50, by0+24), fill=215); bg.paste((4, 3, 2), (0, 0), s.filter(ImageFilter.GaussianBlur(17)))
        bg.paste(im, (540-w//2, by0-im.height), im); SB[n] = (bg, im.getchannel("A"), (540-w//2, by0-im.height))
    AKHIR_BG = studio(False)

def slide(n, u):                             # zum perlahan + kilat cahaya melintasi balang
    bg, al, pos = SB[n]; fr = bg.copy(); c = (u-.7)/.9
    if 0 < c < 1:
        w, h = al.size; y, x = np.mgrid[0:h, 0:w]; b = np.exp(-(((x + y*.45) - (-.2+1.9*c)*w)/(w*.07))**2)*95
        fr.paste((255, 246, 220), pos, ImageChops.multiply(al, Image.fromarray(b.astype("uint8"))))
    z = 1 + .035*smooth(u/3.5); w, h = W/z, H/z
    return fr.resize((W, H), Image.BICUBIC, box=((W-w)/2, 1180*(1-1/z), (W-w)/2+w, 1180*(1-1/z)+h))

def frame(t):
    i = next(k for k, s in enumerate(S) if t < s[1] or k == 4); a, b = S[i][:2]; u = t - a; keluar = 1 - smooth((t-(b-.22))/.22) if i < 4 else 1
    if t < 3.3: fr = hook(t)
    else:
        fr = latar(max(t, 3.5))
        if t < 3.7: fr = Image.blend(hook(t), fr, smooth((t-3.3)/.4))
    off = 0
    if SLIDE and t >= 3.5:                   # slide masuk dari kanan
        now = AKHIR_BG.copy() if i == 4 else slide(S[i][2][0], u); k = 1 - (1-clamp(u/.38))**3
        if k < 1:
            old = hook(t) if i == 1 else slide(S[i-1][2][0], u+3.5); fr = Image.new("RGB", (W, H)); dx = round(W*k); off = W-dx; fr.paste(old, (-dx, 0)); fr.paste(now, (W-dx, 0))
        else: fr = now
    elif SLIDE: fr = hook(t)
    if not (SLIDE and i): fr.paste(HB, (0, 0), GELAP)
    if i and not SLIDE: fr.paste(CAHAYA, (0, 0), HALO.point(lambda v: int(v*(.8+.2*math.sin(t*2)))))
    if 1 <= i <= 3 and not SLIDE:
        n = S[i][2][0]; k = back(u/.55); x = 540 + (1-k)*900 - (1-keluar)*900
        letak(fr, BESAR[n], x, 1120 + 12*math.sin(u*2.2), .97+.03*smooth(u/3.5), (1-k)*-14 + 1.6*math.sin(u*1.5))
    if i == 4:
        for j, (im, x, y, ly) in enumerate(AKHIR):
            k = back((u-.15-j*.22)/.45) if u > .15+j*.22 else 0; letak(fr, im, x, y + 7*math.sin(u*2.2+j), k)
            letak(fr, LB[j], x, ly, 1, 0, smooth((u-.45-j*.22)/.25))
    if i:
        for x, y, r, ph, sp in BT:
            v = max(0, math.sin(t*sp+ph))**2; letak(fr, STAR[r], x+off, y - 10*math.sin(t+ph), .4+.6*v, 0, v)
    hd = T[i]; al = keluar
    ys = [205 if SLIDE else 225, 350] if i == 0 else [(280 if TEMPOH else 350) if SLIDE else 285] if i < 4 else [240]
    for j, im in enumerate(hd["h"]):
        k = back((u+.12-j*.18)/.35) if i or (j and not SLIDE) else 1     # tajuk pertama terus nampak di frame 0
        letak(fr, im, 540+off, ys[j], .75+.25*k, 0, al*(smooth((u+.12-j*.18)/.2) if i or (j and not SLIDE) else 1))
    q = .4 if i == 0 else .22
    if hd["a"]: letak(fr, hd["a"], 540+off, (485 if i == 0 else (488 if TEMPOH else 474) if i < 4 else 372) + (0 if SLIDE and i == 0 else 26*(1-smooth((u-q)/.3))), 1, 0, al*(1 if SLIDE and i == 0 else smooth((u-q)/.3)))
    if hd["b"]:
        q = .5 if i < 4 else 1.1; p = 1 + (.035*max(0, math.sin((u-1.4)*5)) if i == 4 and u > 1.4 else 0)
        letak(fr, hd["b"], 540, ((602 if TEMPOH else 582) if i < 4 else 486) + 26*(1-smooth((u-q)/.3)), p, 0, al*smooth((u-q)/.3))
    if BAR: d = ImageDraw.Draw(fr); d.rectangle((0, H-10, W, H), fill=(14, 11, 8)); d.rectangle((0, H-10, W*(t+1/FPS)/DUR, H), fill=(246, 200, 84))
    return fr

BAR = True
def vtt():
    ts = lambda s: f"00:00:{s:06.3f}"; o = "WEBVTT\n"
    for n, (a, b, h, l2, p) in enumerate(S, 1):
        o += f"\n{n}\n{ts(a)} --> {ts(b)}\n" + "\n".join([*h, *(x for x in (l2, p) if x)]) + "\n"
    return o

OUT.mkdir(exist_ok=True)
if PREV:
    for t in PREV: frame(t).save(f"{sys.argv[2]}/../prev_{t:05.2f}.png")
    sys.exit()
(OUT / f"{NAMA}.vtt").write_text(vtt(), encoding="utf-8"); BAR = False; frame(16.6).save(OUT / (f"COVER_slide_5g_15g_30g{AKH}.png" if SLIDE else "COVER_Hydra_Tinted_3_saiz.png"))
if SLIDE:
    frame(0).save(OUT / "COVER_depan_tajuk.png")
    for k in (1, 2, 3): frame(3.5*k+2.6).save(OUT / f"SLIDE_{k}_{S[k][2][0]}{AKH}.png")
BAR = True
from multiprocessing import Pool
def by(n): return frame(n/FPS).tobytes()
if __name__ == "__main__":
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv",
        "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", str(OUT / f"{NAMA}.mp4")], stdin=subprocess.PIPE)
    with Pool(4) as po:
        for x in po.imap(by, range(int(DUR*FPS)), chunksize=4): p.stdin.write(x)
    p.stdin.close(); assert p.wait() == 0; print("siap")
