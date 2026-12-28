"""Klip pegang botol (v5) + bahan 3D masuk berpusing & mengelilingi badan.
Guna: python3 masuk_muka.py <bingkai> <folder_font> <output> <sprite> <topeng.npy> [masa,masa,... untuk semak]"""
import os, sys, math
from pathlib import Path
SPD, MSK = Path(sys.argv[4]), sys.argv[5]; CEK = sys.argv[6] if len(sys.argv) > 6 else None
os.environ["GAYA"] = "terapung"; sys.argv = sys.argv[:4]
exec(Path(__file__).with_name("bina.py").read_text(encoding="utf-8").split("\nif CHECK:")[0])
A, B = "#FFFFFF", YEL; NF, NV, DUR = 452, 408, 452 / 30
GR = (1.16, 1.08, (.955, 1.0, 1.02)); MASK = np.load(MSK, mmap_mode="r")
NAMA = ["5X Ceramides", "Zinc PCA", "Betaine"]; TK = [5.3, 8.3, 11.3]; TM = [t - 2.95 for t in TK]; w = 2 * math.pi / 9
CUE = [(0, 2.35, [("Apa ada dalam", 74, A), ("cleanser ni?", 74, A), ("Jom kenal 3 bahan utama", 50, B)]),
       (2.8, 5.45, [("5X Ceramides", 88, A), ("NP  •  NS  •  AS  •  AP  •  EOP", 42, B), ("Bantu kekalkan kelembapan", 44, A), ("& sokong skin barrier", 44, A)]),
       (5.8, 8.45, [("Zinc PCA", 92, A), ("Bantu kawal minyak", 50, B), ("berlebihan", 50, B)]),
       (8.8, 11.45, [("Betaine", 92, A), ("Bantu kekalkan kelembapan", 50, B), ("semasa mencuci", 50, B)]),
       (11.8, 99, [("Nak cuba?", 84, A), ("Tekan beg kuning", 62, B)])]
PNG = [full_png(c[2]) for c in CUE]

import functools
@functools.lru_cache(400)
def spr(i, k):       # RGB (sudah didarab alpha) + alpha daripada latar hitam & putih
    b, wh = (cv2.imread(str(SPD / f"{i}_{k:03d}_{c}.png"))[:, :, ::-1].astype(np.float32) for c in "bw")
    return np.dstack([b, np.clip(255 - (wh - b).mean(2), 0, 255)])
def pill(t):
    f = F("SemiBold", 34); d = ImageDraw.Draw(Image.new("RGBA", (9, 9))); wd = int(d.textlength(t, font=f)) + 44; im = Image.new("RGBA", (wd, 60)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((1, 1, wd - 2, 58), 28, fill=(3, 42, 54, 190), outline=(200, 245, 245, 210), width=2); d.text((wd / 2, 31), t, font=f, fill="#F2FFFD", anchor="mm"); a = np.array(im).astype(np.float32); a[:, :, :3] *= a[:, :, 3:] / 255; return a
PIL = [pill(t) for t in NAMA]
def kecil(px):       # buih udara kecil
    s = px * 4; im = Image.new("RGBA", (s, s)); d = ImageDraw.Draw(im); d.ellipse((4, 4, s - 5, s - 5), fill=(225, 255, 255, 34), outline=(245, 255, 255, 215), width=max(5, s // 22)); d.ellipse((s * .24, s * .2, s * .42, s * .35), fill=(255, 255, 255, 235))
    a = np.array(im.resize((px, px), Image.LANCZOS)).astype(np.float32); a[:, :, :3] *= a[:, :, 3:] / 255; return a
rg = np.random.default_rng(4); KC = [(kecil(int(p)), x, y, v, q, z) for p, x, y, v, q, z in zip(rg.integers(14, 52, 34), rg.uniform(20, 1060, 34), rg.uniform(0, 2100, 34), rg.uniform(120, 260, 34), rg.uniform(0, 6, 34), rg.random(34) < .8)]

def tampal(im, sp, cx, cy, m=None, op=1.0):   # m = topeng badan (0-1): bahagian ini di hadapan sprite
    h, wd = sp.shape[:2]; x, y = int(round(cx - wd / 2)), int(round(cy - h / 2)); x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + wd, W), min(y + h, H)
    if x0 >= x1 or y0 >= y1 or op <= 0: return
    s = sp[y0 - y:y1 - y, x0 - x:x1 - x] * op
    if m is not None: s = s * (1 - m[y0:y1, x0:x1, None])
    r = im[y0:y1, x0:x1]; im[y0:y1, x0:x1] = np.clip(r * (1 - s[:, :, 3:] / 255) + s[:, :, :3], 0, 255).astype(np.uint8)
sm = lambda a, b, x: (lambda q: q * q * (3 - 2 * q))(min(max((x - a) / (b - a), 0), 1))

def bingkai(i):
    t = i / FPS; j = i if i < NV else 2 * NV - 2 - i      # hujung: main ke belakang (senyum)
    im = grade(cv2.imread(str(FR / "v5" / f"{j:04d}.jpg")), GR).copy()
    m = cv2.GaussianBlur(cv2.resize(MASK[j], (W, H), interpolation=cv2.INTER_CUBIC), (0, 0), 2).astype(np.float32) / 255; m = np.clip((m - .25) / .5, 0, 1)
    for sp, x, y, v, q, bel in KC: tampal(im, sp, x + math.sin(t * 2 + q) * 14, (y - t * v) % 2100 - 60, m, .85)
    L = []
    for n in range(3):
        u = (t - TM[n]) / 1.35
        if u <= 0: continue
        e = 1 - (1 - min(u, 1)) ** 3; o = sm(TK[n], TK[n] + .9, t); sx = 0 if n == 1 else 1; sy = 900 if n == 1 else -420; a = w * (t - TK[n]) * (1 if t > TK[n] else 0); z = math.cos(a)
        an = e * 3 * math.pi; sr = (1 - e) * 300
        fx, fy = 640 + sx * (1 - e) * 820 + math.sin(an) * sr, 1470 + (1 - e) * sy + math.cos(an) * sr + math.sin(t * 2) * 8
        ox, oy = 560 + math.sin(a) * 400, 960 + z * 430 + math.sin(t * 1.6 + n) * 12
        r = 235 * (1 - o) + (118 + 27 * z) * o; L.append((z if o > 0 else 2, n, fx * (1 - o) + ox * o, fy * (1 - o) + oy * o, r, o, int(((t * .8 + n + (1 - e) * 9) / (2 * math.pi) * 180) % 180)))
    for z, n, x, y, r, o, k in sorted(L):
        s = spr(n, k); d = int(r * 2 * 1.06); s = cv2.resize(s, (d, d), interpolation=cv2.INTER_AREA); f = sm(.25, .6, z); mm = m * (1 - f) if f < 1 else None
        tampal(im, s, x, y, mm); tampal(im, PIL[n], x, y + r + 40, mm, o)
    im = over(im, g)
    for (a, b, _), p in zip(CUE, PNG):
        if a <= t < b: im = over(im, p, (1 if a == 0 else ease((t - a) / .35)) * min(1, (b - t) / .25))
    return im

if CEK:
    Image.fromarray(np.hstack([cv2.resize(bingkai(int(float(t) * FPS)), (324, 576), interpolation=cv2.INTER_AREA) for t in CEK.split(",")])).save(OUT / "semak7.jpg"); sys.exit()
mp4 = OUT / "CHARMS_Ceramide_pegang_botol_bahan_masuk.mp4"
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-an", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-crf", "18", "-preset", "fast",
                      "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", str(mp4)], stdin=subprocess.PIPE)
for i in range(NF): p.stdin.write(bingkai(i).tobytes())
p.stdin.close(); assert p.wait() == 0
ts = lambda s: f"00:00:{s:06.3f}"
mp4.with_suffix(".vtt").write_text("WEBVTT\n\n" + "\n".join(f"{n}\n{ts(a)} --> {ts(min(b, DUR))}\n" + "\n".join(x[0] for x in L) + "\n" for n, (a, b, L) in enumerate(CUE, 1)), encoding="utf-8"); print(mp4)
