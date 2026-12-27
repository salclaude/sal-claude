"""Langkah 2: susun bingkai tajam + teks + slide bahan -> MP4 (tanpa audio) + VTT.
Guna: python3 bina.py <folder_bingkai> <folder_font_Poppins> <folder_output> [semak]"""
import os, subprocess, sys
from pathlib import Path
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FR, FT, OUT = map(Path, sys.argv[1:4]); CHECK = len(sys.argv) > 4
W, H, FPS, WIN = 1080, 1920, 30, 1250
CREAM, INK, GOLD, YEL, GREY = "#FFFBEF", "#2E2A22", "#A67C1E", "#F6DE5B", "#6B6455"
FLOAT = os.environ.get("GAYA") == "terapung"   # tiada panel putih, tulisan terapung atas klip
NAME = "CHARMS_Ceramide_Cleanser_bahan" + ("_terapung" if FLOAT else "")
F = lambda w, s: ImageFont.truetype(str(FT / f"Poppins-{w}.ttf"), s)

# teks penuh skrin: [(teks, saiz, warna)]
FULL = {
    "hook": [("Lepas cuci muka,", 72, "#FFFFFF"), ("kulit terasa ketat?", 72, "#FFFFFF"), ("Cuba semak bahan cleanser anda", 48, YEL)],
    "intro": [("CHARMS Ceramide Hybrid", 66, "#FFFFFF"), ("Gentle Cleanser", 66, "#FFFFFF"), ("Jom kenal bahan di dalamnya", 48, YEL)],
    "manfaat": [("Bukan sekadar bersih", 70, "#FFFFFF"), ("Kulit rasa selesa,", 50, YEL), ("kelembapan terjaga", 50, YEL)],
    "cta": [("Nak cuba?", 84, "#FFFFFF"), ("Tekan beg kuning", 62, YEL)],
}
# slide bahan: tajuk, manfaat, cip
SLIDE = {
    "b1": ("5X Ceramides", ["Bantu kekalkan kelembapan", "& sokong skin barrier"], ["NP", "NS", "AS", "AP", "EOP"]),
    "b2": ("Betaine", ["Bantu kekalkan kelembapan", "semasa mencuci"], None),
    "b3": ("Zinc PCA", ["Bantu kawal minyak", "berlebihan"], None),
    "b4": ("Glycerin", ["Bantu tarik & simpan", "kelembapan pada kulit"], None),
    "b5": ("Hydrogenated Lecithin", ["Bantu kulit terasa lembut", "& selesa"], None),
}
ORDER = [("hook", 3.2), ("intro", 2.6), ("b1", 4.0), ("b2", 2.8), ("b3", 2.8), ("b4", 2.8), ("b5", 2.8), ("manfaat", 3.0), ("bukti", 3.4), ("cta", 2.7)]
# (kecerahan gamma, tepuan) ikut klip supaya gelap/terang sekata
GRADE = {"hook": (1.08, 1.03), "intro": (1.12, 1.05), "b1": (1.25, 1.05), "b2": (1.25, 1.05), "b3": (1.28, 1.05),
         "b4": (1.28, 1.05), "b5": (1.12, 1.05), "manfaat": (1.08, 1.03), "cta": (1.08, 1.03)}

BUKTI = ("Lembut untuk kulit", ["Sulfate free", "Fragrance free", "Colourant free"], "Dermatologically Tested")   # ikut tulisan pada kotak
PHOTO = cv2.cvtColor(cv2.imread(str(Path(__file__).with_name("gambar_produk.jpg"))), cv2.COLOR_BGR2RGB)

def full_png(lines):
    im = Image.new("RGBA", (W, H)); sh = Image.new("RGBA", (W, H)); d, ds = ImageDraw.Draw(im), ImageDraw.Draw(sh)
    y = 125
    for t, s, c in lines:
        f = F("Bold" if s > 55 else "SemiBold", s)
        while d.textlength(t, font=f) > W - 120: s -= 2; f = F("Bold", s)
        ds.text((W / 2, y + 4), t, font=f, fill=(0, 0, 0, 210), anchor="ma", stroke_width=4, stroke_fill=(0, 0, 0, 210))
        d.text((W / 2, y), t, font=f, fill=c, anchor="ma"); y += int(s * 1.32)
    return np.array(Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)), im))

def panel_base(k):
    im = Image.new("RGBA", (W, H)); sh = Image.new("RGBA", (W, H))
    ImageDraw.Draw(sh).rounded_rectangle((0, WIN - 76, W, H + 60), 56, fill=(30, 20, 0, 120))
    im = Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)), im); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, WIN - 60, W, H + 60), 56, fill=CREAM)
    n = 5 if k is not None else 0; x = W / 2 - (n * 16 + 40 + (n - 1) * 18) / 2          # titik kemajuan
    for i in range(n):
        w = 56 if i == k else 16
        d.rounded_rectangle((x, 1664, x + w, 1680), 8, fill=GOLD if i == k else "#E6DBB8"); x += w + 18
    d.text((W / 2, 1712), "CHARMS Ceramide Hybrid Gentle Cleanser", font=F("Medium", 30), fill=GREY, anchor="ma")
    return np.array(im)

def slide_png(k, title, ben, chips):
    im = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(im); tag = f"BAHAN {k + 1}/5"; f = F("Bold", 34)
    w = d.textlength(tag, font=f) + 60
    d.rounded_rectangle((W / 2 - w / 2, 1222, W / 2 + w / 2, 1282), 30, fill=YEL)
    d.text((W / 2, 1253), tag, font=f, fill=INK, anchor="mm")
    s = 92
    while d.textlength(title, font=F("ExtraBold", s)) > W - 130: s -= 2
    d.text((W / 2, 1352), title, font=F("ExtraBold", s), fill=INK, anchor="mm"); y = 1430
    if chips:
        f = F("Bold", 36); ws = [d.textlength(c, font=f) + 50 for c in chips]; x = W / 2 - (sum(ws) + 16 * 4) / 2
        for c, cw in zip(chips, ws):
            d.rounded_rectangle((x, 1420, x + cw, 1480), 30, outline=GOLD, width=3, fill="#FFFFFF")
            d.text((x + cw / 2, 1451), c, font=f, fill=GOLD, anchor="mm"); x += cw + 16
        y = 1502
    else:
        d.rounded_rectangle((W / 2 - 50, 1424, W / 2 + 50, 1430), 3, fill=GOLD); y = 1462
    for t in ben: d.text((W / 2, y), t, font=F("SemiBold", 46), fill=INK, anchor="ma"); y += 60
    return np.array(im)

def bukti_png():
    im = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(im); title, items, foot_ = BUKTI
    d.text((W / 2, 1282), title, font=F("ExtraBold", 80), fill=INK, anchor="mm")
    f = F("SemiBold", 48); x = 330
    for i, t in enumerate(items):
        y = 1376 + i * 72; d.ellipse((x - 24, y - 24, x + 24, y + 24), fill=YEL)
        d.line([(x - 11, y), (x - 3, y + 9), (x + 12, y - 9)], fill=INK, width=6, joint="curve")
        d.text((x + 50, y + 2), t, font=f, fill=INK, anchor="lm")
    d.text((W / 2, 1612), foot_, font=F("Bold", 40), fill=GOLD, anchor="mm")
    return np.array(im)

def photo(t):   # zum perlahan pada gambar produk
    n = PHOTO.shape[0]; z = 1.0 + .06 * t / 3.4; ch = n / z; cw = ch * W / WIN; x, y = (n - cw) * .62, (n - ch) * .6
    im = cv2.warpAffine(PHOTO, np.float32([[WIN / ch, 0, -x * WIN / ch], [0, WIN / ch, -y * WIN / ch]]), (W, WIN), flags=cv2.INTER_CUBIC)
    return np.vstack([im, np.full((H - WIN, W, 3), 255, np.uint8)])

def over(bg, rgba, op=1.0, dx=0):
    if op <= 0: return bg
    ys = np.where(rgba[:, :, 3].any(1))[0]; a, b = ys[0], ys[-1] + 1; r = rgba[a:b]
    if dx: r = np.roll(r, dx, 1); r[:, :dx] = 0
    al = r[:, :, 3:].astype(np.float32) / 255 * op; o = bg.copy()
    o[a:b] = (bg[a:b] * (1 - al) + r[:, :, :3] * al + .5).astype(np.uint8); return o

ease = lambda x: 1 - (1 - min(max(x, 0), 1)) ** 3
g = np.zeros((H, W, 4), np.uint8); g[:, :, 3] = (np.clip(1 - np.arange(H) / 620, 0, 1) * (80 if FLOAT else 150)).astype(np.uint8)[:, None]  # gelap lembut di atas
TXT = {k: full_png(v) for k, v in FULL.items()}
BASE = [panel_base(i) for i in range(5)]
BPNG, BBASE = bukti_png(), panel_base(None)
SL = {k: slide_png(i, *v) for i, (k, v) in enumerate(SLIDE.items())}

def extend(top, low=None):   # penuhkan skrin: sambung ke bawah, baki diisi pantulan kabur
    im = top if low is None else np.vstack([top, low]); h = im.shape[0]
    if h >= H: return im[:H]
    ref = cv2.GaussianBlur(im[2 * h - H:][::-1], (0, 0), 45)
    return np.vstack([im, ref])

gb = np.zeros((H, W, 4), np.uint8); gy = np.clip((np.arange(H) - 960) / 330, 0, 1)
gb[:, :, 3] = (gy * gy * (3 - 2 * gy) * 80).astype(np.uint8)[:, None]   # gelap lembut di bawah tulisan

def float_png(tag, title, ben, chips=None, checks=None):
    im = Image.new("RGBA", (W, H)); sh = Image.new("RGBA", (W, H)); d, ds = ImageDraw.Draw(im), ImageDraw.Draw(sh)
    def T(x, y, t, f, c, a):
        ds.text((x, y + 4), t, font=f, fill=(0, 0, 0, 255), anchor=a, stroke_width=7, stroke_fill=(0, 0, 0, 255)); d.text((x, y), t, font=f, fill=c, anchor=a)
    s = 100
    while d.textlength(title, font=F("ExtraBold", s)) > W - 110: s -= 2
    if tag: T(W / 2, 1222, tag, F("Bold", 40), YEL, "mm")
    T(W / 2, 1306, title, F("ExtraBold", s), "#FFFFFF", "mm"); y = 1396
    if chips: T(W / 2, 1404, "  •  ".join(chips), F("Bold", 44), YEL, "mm"); y = 1450
    for t in checks or []:
        x = 330; y0 = y + 4; d.ellipse((x - 24, y0 - 24, x + 24, y0 + 24), fill=YEL)
        d.line([(x - 11, y0), (x - 3, y0 + 9), (x + 12, y0 - 9)], fill=INK, width=6, joint="curve")
        T(x + 50, y0 + 2, t, F("SemiBold", 48), "#FFFFFF", "lm"); y += 72
    for t in ben: T(W / 2, y, t, F("SemiBold", 50), YEL if checks else "#FFFFFF", "ma"); y += 66
    return np.array(Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)), im))

if FLOAT:
    SL = {k: float_png(f"BAHAN {i + 1}/5", *v) for i, (k, v) in enumerate(SLIDE.items())}
    BPNG = float_png(None, BUKTI[0], [BUKTI[2]], checks=BUKTI[1])

ALIAS = {}   # nama babak -> (folder bingkai, bingkai mula, bilangan)

def foot(name, i):
    if name in ALIAS:
        d, a, n = ALIAS[name]; i = i % (2 * n - 2); i = a + (i if i < n else 2 * n - 2 - i)
        return grade(cv2.imread(str(FR / d / f"{i:04d}.jpg")), GRADE[d])
    n = len(list((FR / name).glob("*.jpg")))      # klip pendek: main ke belakang selepas tamat
    if i >= n: i = max(2 * n - 2 - i, 0)
    im = cv2.imread(str(FR / name / f"{i:04d}.jpg"))
    if im is None: return None
    if FLOAT and im.shape[0] < H:
        low = None if name[0] == "h" else cv2.imread(str(FR / f"{name}_bawah" / f"{i:04d}.jpg"))   # klip hook sudah penuh
        if low is None and name[0] != "h": return None
        im = extend(im, low)
    return grade(im, GRADE[name])

def grade(im, gs):
    if im is None: return None
    gm, sat = gs[:2]
    if len(gs) > 2: im = np.clip(im * np.array(gs[2]), 0, 255).astype(np.uint8)   # imbangan warna BGR
    im = cv2.LUT(im, (np.linspace(0, 1, 256) ** (1 / gm) * 255).astype(np.uint8))
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); hsv[:, :, 1] = np.clip(hsv[:, :, 1] * sat, 0, 255); im = cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB)
    if im.shape[0] < H: im = np.vstack([im, np.full((H - im.shape[0], W, 3), 255, np.uint8)])
    return im

def frame(name, i, n):
    if name == "bukti":
        t = i / FPS; e = ease((t - .05) / .4); return over(over(extend(photo(t)[:WIN]), gb) if FLOAT else over(photo(t), BBASE), BPNG, e, int((1 - e) * 260))
    im = foot(name, i)
    if im is None: return None
    t = i / FPS
    if name in FULL:
        im = over(im, g); return over(im, TXT[name], ease(t / .35) if name != "hook" else 1)  # hook terus nampak (thumbnail)
    k = int(name[1]) - 1; im = over(im, gb if FLOAT else BASE[k]); e = ease((t - .05) / .4)
    return over(im, SL[name], e, int((1 - e) * 260))

OUT.mkdir(parents=True, exist_ok=True)
if CHECK:
    th = []
    for n, d in ORDER:
        idx = [40] if n == "bukti" else sorted(int(p.stem) for p in (FR / n).glob("*.jpg")); idx = [i for i in idx if not (FLOAT and n in SLIDE) or (FR / f"{n}_bawah" / f"{i:04d}.jpg").exists()]; idx = [i for i in idx if i >= 15] or idx
        if idx: th.append(cv2.resize(frame(n, idx[len(idx) // 2], 0), (432, 768), interpolation=cv2.INTER_AREA))
    while len(th) % 5: th.append(np.zeros((768, 432, 3), np.uint8))
    Image.fromarray(np.vstack([np.hstack(th[i:i + 5]) for i in range(0, len(th), 5)])).save(OUT / "semak.jpg"); sys.exit()

mp4 = OUT / f"{NAME}.mp4"
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-an",
                      "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-crf", "18", "-preset", "fast",
                      "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", str(mp4)], stdin=subprocess.PIPE)
prev = None; X = 7
for name, d in ORDER:
    n = round(d * FPS)
    for i in range(n):
        fr = frame(name, i, n); assert fr is not None, (name, i)
        if prev is not None and i < X: a = (i + 1) / (X + 1); fr = cv2.addWeighted(prev, 1 - a, fr, a, 0)   # crossfade pendek
        p.stdin.write(fr.tobytes())
    prev = fr
p.stdin.close(); assert p.wait() == 0
ts = lambda s: f"00:00:{s:06.3f}"; t = 0; v = ["WEBVTT\n"]
for j, (name, d) in enumerate(ORDER, 1):
    if name in FULL: L = [x[0] for x in FULL[name]]
    elif name == "bukti": L = [BUKTI[0], " • ".join(BUKTI[1]), BUKTI[2]]
    else:
        a, b, c = SLIDE[name]; L = [a + (f" ({', '.join(c)})" if c else ""), " ".join(b)]
    v.append(f"{j}\n{ts(t)} --> {ts(t + d)}\n" + "\n".join(L) + "\n"); t += d
(OUT / f"{NAME}.vtt").write_text("\n".join(v), encoding="utf-8"); print(mp4, round(t, 2))
