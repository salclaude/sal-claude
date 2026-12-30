"""CHARMS Hydra Fresh Tinted Moisturiser: video 1 (Kak Sal) gaya Year End Sale video 2 (merah-emas). Senyap + VTT.
Guna: python3 build.py <video1> <video2> <folder_output> <folder_font_Montserrat>
Perlu: ffmpeg, pillow, numpy, opencv-python-headless"""
import math, random, subprocess, sys, tempfile
from multiprocessing import Pool
from pathlib import Path
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

cv2.setNumThreads(0)   # elak sangkut bila fork
V1, V2, OUT, FONTS = map(Path, sys.argv[1:5])
W, H, FPS, N = 1080, 1920, 30, 448
NAME = "CHARMS_Tinted_Moisturiser_YES"
YEL, GOLD1, GOLD2, MAROON, RED, WHITE = (255, 214, 64), (252, 232, 170), (214, 160, 52), (74, 6, 18), (226, 28, 52), (255, 255, 255)
SHIFT = 165            # footage diturunkan supaya tajuk tidak menutup muka
T_OFFER, T_CTA = 9.76, 12.35

def font(size, wt=900, it=False):
    f = ImageFont.truetype(str(next(FONTS.glob("Montserrat-Italic*" if it else "Montserrat[[%]*"))), size)
    f.set_variation_by_axes([wt]); return f

def shadowed(img, blur=9, dy=7, op=.6):
    a = img.getchannel("A").filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * op))
    sh = Image.new("RGBA", img.size); sh.paste((25, 0, 5, 255), (0, dy), a)
    return Image.alpha_composite(sh, img)

def grad(w, h, a, b):
    k = np.linspace(0, 1, w)[None, :, None] * .7 + np.linspace(0, 1, h)[:, None, None] * .3
    return Image.fromarray((np.array(a) * (1 - k) + np.array(b) * k).astype("uint8"), "RGB")

def big(txt, size, col=YEL, maxw=980):
    while font(size).getlength(txt) > maxw - 40: size -= 4
    f = font(size); w = int(f.getlength(txt)) + 70; h = int(size * 1.35) + 30
    im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im)
    d.text((w / 2, h / 2 + 5), txt, font=f, fill=MAROON, anchor="mm", stroke_width=13, stroke_fill=MAROON)
    d.text((w / 2, h / 2), txt, font=f, fill=col, anchor="mm", stroke_width=9, stroke_fill=MAROON)
    d.text((w / 2, h / 2), txt, font=f, fill=col, anchor="mm")
    return shadowed(im)

def pill(txt, size, slant=14, tick=False):
    f = font(size, 800, True); tk = int(size * 1.15) if tick else 0
    w = int(f.getlength(txt)) + int(size * 1.3) + tk; h = int(size * 1.7); p = 24
    m = Image.new("L", (w + 2 * p, h + 2 * p)); md = ImageDraw.Draw(m)
    md.polygon([(p + slant, p), (p + w, p), (p + w - slant, p + h), (p, p + h)], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(4)).point(lambda v: max(0, min(255, (v - 118) * 25)))
    im = Image.new("RGBA", m.size); im.paste(grad(*m.size, GOLD1, GOLD2), (0, 0), m); d = ImageDraw.Draw(im)
    if tick:
        cx, cy, r = p + size * .95, p + h / 2, size * .46
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=MAROON)
        d.line([(cx - r * .45, cy), (cx - r * .1, cy + r * .38), (cx + r * .5, cy - r * .38)], fill=YEL, width=7, joint="curve")
    d.text((p + tk + (w - tk) / 2, p + h / 2), txt, font=f, fill=MAROON, anchor="mm")
    return shadowed(im)

def button(txt):
    f = font(64); w, h, p = int(f.getlength(txt)) + 110, 132, 24
    im = Image.new("RGBA", (w + 2 * p, h + 2 * p)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((p, p, p + w, p + h), 38, fill=YEL, outline=MAROON, width=7)
    d.text((p + w / 2, p + h / 2), txt, font=f, fill=MAROON, anchor="mm"); return shadowed(im)

def arrow():
    im = Image.new("RGBA", (130, 140)); d = ImageDraw.Draw(im)
    d.polygon([(45, 15), (85, 15), (85, 65), (115, 65), (65, 120), (15, 65), (45, 65)], fill=YEL, outline=MAROON, width=6)
    return shadowed(im)

def caption(lines):
    """Sarikata: putih, perkataan penting emas (antara *...*)."""
    f, fb = font(50, 700), font(50, 800); im = Image.new("RGBA", (W, 74 * len(lines) + 40)); d = ImageDraw.Draw(im)
    for i, ln in enumerate(lines):
        parts = [(t, k % 2) for k, t in enumerate(ln.split("*")) if t]
        x = (W - sum((fb if g else f).getlength(t) for t, g in parts)) / 2
        for t, g in parts:
            ff = fb if g else f
            d.text((x, 20 + i * 74), t, font=ff, fill=(255, 226, 120) if g else WHITE, stroke_width=3, stroke_fill=(50, 5, 15)); x += ff.getlength(t)
    return shadowed(im, 10, 4, .9)

def rays(cx, cy, R, n=20, op=80):
    im = Image.new("L", (W, H)); d = ImageDraw.Draw(im)
    for i in range(n):
        a, b = 2 * math.pi * i / n, 2 * math.pi * (i + .45) / n
        d.polygon([(cx, cy), (cx + R * math.cos(a), cy + R * math.sin(a)), (cx + R * math.cos(b), cy + R * math.sin(b))], fill=op)
    yy, xx = np.mgrid[:H, :W]; fall = np.clip(1 - np.hypot(xx - cx, yy - cy) / R, 0, 1)
    out = Image.new("RGBA", (W, H), (244, 190, 80, 0)); out.putalpha(Image.fromarray((np.array(im) * fall).astype("uint8"))); return out

# (mula, tamat, sarikata pada skrin) ikut pertuturan asal dalam video 1
CUES = [(0.0, 2.35, ["Hai korang!", "Ada *harga promo* tau"]), (2.35, 4.2, ["Kalau tak *checkout*,", "rugi sangat!"]),
        (4.2, 5.9, ["Krim ni ada *3 fungsi*"]), (5.9, 8.0, ["*Moisturiser, sunscreen*", "dan juga *BB cream*"]),
        (8.0, 9.76, ["Tak payah dah nak", "beli *asing-asing*"]), (9.76, 11.4, ["*Jimat* poket korang!"]),
        (11.4, 13.55, ["Cepat tengok kat", "*beg kuning*"]), (13.55, 14.93, ["*Cepat checkout!*"])]

def out_back(p): p = min(max(p, 0), 1); return 1 + 2.4 * (p - 1) ** 3 + 1.4 * (p - 1) ** 2

def put(base, im, cx, cy, t, a, b, pop=True):
    """Tampal im berpusat (cx,cy) dengan animasi pop masuk & fade keluar."""
    if not a <= t < b: return
    p = (t - a) / .28; op = min(1, p * 2 + .15) * min(1, (b - t) / .12)
    s = .55 + .45 * out_back(p) if pop else 1
    if abs(s - 1) > .003: im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.BICUBIC)
    if op < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * op)))
    base.paste(im, (int(cx - im.width / 2), int(cy - im.height / 2)), im)

def confetti(img, t, t0, seed):
    if not t0 <= t < t0 + 1.9: return
    r = random.Random(seed); d = ImageDraw.Draw(img, "RGBA"); q = t - t0
    for _ in range(46):
        x0, vx, vy, s, ph, c = r.uniform(80, 1000), r.uniform(-170, 170), r.uniform(-80, 420), r.uniform(8, 14), r.uniform(0, 6), r.choice([YEL, WHITE, RED])
        x, y = x0 + vx * q, 60 + (vy + 80) * .7 + vy * q + 330 * q * q; a = ph + q * 6; w, h = s * 1.3, s * abs(math.cos(a * 1.3)) + 2
        if 250 < x < 960 and 480 < y < 1450: continue   # jangan tutup muka / produk
        pts = [(x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a)) for u, v in ((-w, -h), (w, -h), (w, h), (-w, h))]
        d.polygon(pts, fill=c + (int(235 * min(1, (1.9 - q) / .5)),))

def prepare():
    """Footage 30fps -> buang watermark akaun sendiri (dua kedudukan) dengan inpaint."""
    tmp = Path(tempfile.mkdtemp()) / "v.mkv"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(V1), "-an", "-vf", "fps=30", "-c:v", "ffv1", str(tmp)], check=True)
    c, F = cv2.VideoCapture(str(tmp)), []
    while True:
        ok, f = c.read()
        if not ok: break
        F.append(f)
    g = np.array(F).min(3); SW = 102; masks = []
    for (y0, y1, x0, x1), (a, b) in (((375, 475, 0, 110), (0, SW)), ((625, 725, 364, 464), (SW, len(F)))):
        m = np.zeros(g.shape[1:], "uint8"); m[y0:y1, x0:x1] = (np.percentile(g[a + 5:b - 5, y0:y1, x0:x1], 10, axis=0) > 150) * 255
        masks.append(cv2.dilate(m, np.ones((13, 13), "uint8")))
    return [cv2.inpaint(f, masks[i >= SW], 4, cv2.INPAINT_TELEA) for i, f in enumerate(F)]

def assets():
    c = cv2.VideoCapture(str(V2)); c.set(cv2.CAP_PROP_POS_MSEC, 8000); fr = c.read()[1]
    poster = Image.fromarray(cv2.cvtColor(fr[521:1294, 111:970], cv2.COLOR_BGR2RGB)).resize((930, 837), Image.LANCZOS)
    m = Image.new("L", poster.size); ImageDraw.Draw(m).rounded_rectangle((3, 3, 926, 833), 40, fill=255); poster.putalpha(m)
    ImageDraw.Draw(poster).rounded_rectangle((3, 3, 926, 833), 40, outline=YEL, width=8)
    yy, xx = np.mgrid[:H, :W]; k = np.clip(1 - np.hypot((xx - 540) / 800, (yy - 820) / 1150), 0, 1)[..., None]
    bg = Image.fromarray((np.array([48, 2, 12]) * (1 - k) + np.array([134, 12, 30]) * k).astype("uint8"), "RGB")
    r = rays(540, 340, 640, op=150); bg.paste(r, (0, 0), r)
    sh = np.zeros((H, W, 4), "uint8"); sh[..., :3] = (52, 4, 14)   # gelap atas & bawah supaya teks mudah dibaca
    y = np.arange(H); sh[..., 3] = (np.clip(1 - y / 560, 0, 1) ** .8 * 225 + np.clip((y - 1330) / 590, 0, 1) * 170).clip(0, 255)[:, None]
    note = Image.new("RGBA", (W, 60)); ImageDraw.Draw(note).text((540, 30), "Percuma: Hydra Fresh Tinted Moisturiser 5gm", font=font(35, 700), fill=GOLD1, anchor="mm")
    return dict(bg=bg, sh=Image.fromarray(sh, "RGBA"), rays=rays(540, 300, 520), poster=poster, note=note,
                yes=pill("YEAR END SALE", 52), promo=big("HARGA PROMO!", 128), k1=pill("SATU KRIM", 52), f3=big("3 FUNGSI!", 150),
                b=[pill(s, 47, tick=True) for s in ("MOISTURISER", "SUNSCREEN SPF50+ PA++++", "BB CREAM")],
                beli=big("BELI 2", 150, WHITE), per=pill("PERCUMA 1", 74), stok=big("SEMENTARA STOK ADA!", 66, WHITE), btn=button("TEKAN BEG KUNING"), arr=arrow(),
                caps=[caption(c[2]) for c in CUES])

def init(frames, ast): global F, A; F, A = frames, ast; cv2.setNumThreads(1)

def frame(i):
    t = i / FPS; X = A
    if T_OFFER <= t < T_CTA:
        img = X["bg"].copy(); z = 1 + .02 * (t - T_OFFER)
        confetti(img, t, T_OFFER + .25, 3)
        put(img, X["beli"], 540, 235, t, T_OFFER + .05, 99); put(img, X["per"], 540, 375, t, T_OFFER + .25, 99)
        p = X["poster"].resize((int(930 * z), int(837 * z)), Image.BILINEAR); put(img, p, 540, 890, t, T_OFFER + .1, 99)
        put(img, X["note"], 540, 1365, t, T_OFFER + .4, 99, False)
    else:
        f = cv2.flip(F[min(i, len(F) - 1)], 1)            # betulkan label produk yang terbalik (kamera depan)
        a, b, z0, z1 = next(s for s in ((0, 2.35, 1.0, 1.05), (2.35, 4.2, 1.05, 1.08), (4.2, 5.9, 1.0, 1.05), (5.9, T_OFFER, 1.02, 1.07), (T_CTA, 99, 1.0, 1.05)) if s[0] <= t < s[1])
        z = z0 + (z1 - z0) * min(1, (t - a) / min(b - a, 2.6)); s = W / 464 * z
        M = np.float32([[s, 0, 540 - 232 * s], [0, s, SHIFT - (z - 1) * 700]])
        f = cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT)
        f = cv2.addWeighted(f, 1.45, cv2.GaussianBlur(f, (0, 0), 2.6), -.45, 0).astype(np.float32)
        f = (f / 255) ** .95; f = f + .07 * (f - .5) * (1 - np.abs(2 * f - 1)); f *= np.float32([.985, 1, 1.02])
        img = Image.fromarray(cv2.cvtColor((f.clip(0, 1) * 255).astype("uint8"), cv2.COLOR_BGR2RGB)); img.paste(X["sh"], (0, 0), X["sh"])
        if t < 2.35 or 4.2 <= t < 5.9: img.paste(X["rays"], (0, 0), X["rays"])
        confetti(img, t, .15, 1); confetti(img, t, T_CTA + .3, 2)
        put(img, X["yes"], 540, 205, t, -.3, 2.35); put(img, X["promo"], 540, 335, t, -.1, 2.35)
        put(img, X["k1"], 540, 205, t, 4.25, 5.95); put(img, X["f3"], 540, 345, t, 4.75, 5.95)
        for k, st in enumerate((6.3, 7.05, 7.6)): put(img, X["b"][k], 540, 185 + 108 * k, t, st, T_OFFER)
        put(img, X["stok"], 540, 195, t, T_CTA + .05, 99); pul = 1 + .025 * math.sin((t - T_CTA) * 9)
        bt = X["btn"]; put(img, bt.resize((int(bt.width * pul), int(bt.height * pul)), Image.BICUBIC), 540, 325, t, T_CTA + .3, 99)
        for x in (135, 945): put(img, X["arr"], x, 455 + 14 * math.sin((t - T_CTA) * 9), t, T_CTA + .5, 99)
    for (a, b, _), c in zip(CUES, X["caps"]): put(img, c, 540, 1525, t, a - (.3 if a == 0 else 0), b, False)
    w = next((1 - (t - c) / .15 for c in (T_OFFER, T_CTA) if 0 <= t - c < .15), 0)   # kilat putih antara babak
    if w: img = Image.blend(img, Image.new("RGB", (W, H), (255, 244, 225)), .6 * w)
    return img.tobytes()

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True); F0, A0 = prepare(), assets(); mp4, vtt = OUT / f"{NAME}.mp4", OUT / f"{NAME}.vtt"
    ts = lambda s: f"00:00:{s:06.3f}"
    EXTRA = {0: "YEAR END SALE: HARGA PROMO!", 2: "SATU KRIM, 3 FUNGSI!", 3: "MOISTURISER • SUNSCREEN SPF50+ PA++++ • BB CREAM", 5: "BELI 2 PERCUMA 1 (percuma saiz 5gm)", 7: "SEMENTARA STOK ADA! TEKAN BEG KUNING"}
    vtt.write_text("WEBVTT\n\n" + "\n\n".join(f"{i + 1}\n{ts(a)} --> {ts(b)}\n" + "\n".join(l).replace("*", "") + (f"\n[{EXTRA[i]}]" if i in EXTRA else "") for i, (a, b, l) in enumerate(CUES)) + "\n", encoding="utf-8")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-an", "-vf", "scale=out_color_matrix=bt709:out_range=tv",
                          "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", str(mp4)], stdin=subprocess.PIPE)
    with Pool(4, init, (F0, A0)) as pool:
        for b in pool.imap(frame, range(N), chunksize=4): p.stdin.write(b)
    p.stdin.close(); assert p.wait() == 0
    print(mp4)
