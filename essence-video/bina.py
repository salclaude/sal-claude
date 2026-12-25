"""Langkah 3: gabung video 1-4 + slide bahan + teks + bunyi (1080x1920, 30fps).
Guna: python3 bina.py <folder_kerja> <video3> <video4> <folder_output>"""
import html, json, os, re, subprocess, sys, wave
from concurrent.futures import ProcessPoolExecutor
import cv2, numpy as np
WK, V3, V4, OUT = sys.argv[1:5]
W, H, FPS = 1080, 1920, 30
NAME = "CHARMS_Hydrating_Essence_gabung"
# id, tempoh, [(sumber, mula, tempoh)], zum mula->akhir, pusat (x,y 0-1)
C1, C2, C5 = f"{WK}/c1.mp4", f"{WK}/c2.mp4", f"{WK}/c5.mp4"
SC = [
 ("A", 3.0, [(C1, 0.0, 3.0)], (1.06, 1.12), (.45, .53)),
 ("B", 2.8, [(f"{WK}/slowB.mp4", 0.0, 2.8)], (1.08, 1.16), (.42, .60)),
 ("C", 2.6, [(V4, 0.1, 2.6)], (1.04, 1.14), (.52, .50)),
 ("D", 2.6, [(C2, 12.35, 2.55)], (1.03, 1.09), (.5, .45)),
 ("E", 2.0, [(V3, 5.5, 2.0)], (1.04, 1.10), (.45, .55)),
 ("F", 2.6, [(V4, 2.6, 2.6)], (1.0, 1.1), None),
 ("G", 2.6, [(C2, 3.9, 2.6)], (1.0, 1.1), None),
 ("H", 2.6, None, (1.0, 1.1), None),
 ("I", 2.8, [(C1, 9.0, 1.4), (C1, 13.5, 1.4)], (1.05, 1.11), (.5, .62)),
 ("J", 3.6, [(V3, 0.0, 1.9), (V3, 13.85, 1.05)], (1.03, 1.08), (.5, .5)),
]
# masa masuk setiap elemen teks (saat dalam babak)
EL = {"A": (.0, .25), "B": (.1, .35, 1.2), "C": (.15, .7, .3), "D": (.1, .35), "E": (.1, .5), "F": (.2, .35, .65), "G": (.2, .35, .65), "H": (.2, .35, .65), "I": (.1, .45), "J": (.1, .5, .8, 1.2)}
VT = {"A": "Kulit rasa dehidrasi?\nAPA LANGKAH YANG KURANG?", "B": "Muka berminyak, tapi kulit rasa ketat & kering?\nMungkin kulit anda perlukan air, bukan minyak.", "C": "HIDRASI DULU.\nBila kulit cukup lembap, ia terasa lebih selesa & anjal.",
 "D": "Kenalkan\nCONCENTRATED HYDRATING ESSENCE", "E": "APA ADA DALAM NI?\nJom baca kotaknya sama-sama", "F": "BAHAN 1/3: 2% Nano Hyaluronic Acid\nBantu kulit terasa lembap lebih lama", "G": "BAHAN 2/3: D-Panthenol (Vitamin B5)\nBantu kulit terasa tenang & lembut",
 "H": "BAHAN 3/3: LEANOR™ (Ekstrak Buluh)\nKaya silika, bantu kulit nampak licin & anjal", "I": "Ringan, tak melekit\nPakai selepas cuci muka, urut lembut sampai meresap", "J": "Sedia untuk kulit lembap?\n100% Vegan • Plant Based\nTEKAN BEG KUNING. Selagi stok masih ada"}
# 6 versi hook + gaya tulisan sendiri (hook.json, grafik.js). "0" = versi utama emas
HD = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "hook.json"), encoding="utf-8"))
A0, VT0 = SC[0], dict(VT)
OPEN = {"1": ([(C1, 0.0, 3.0)], (1.06, 1.12), (.45, .53), "A"), "2": ([(C5, 0.0, 3.0)], (1.03, 1.09), (.5, .5), "A"),
    "3": ([(C1, 1.2, 3.0)], (1.12, 1.20), (.35, .5), "A"), "4": ([(V4, 2.2, 3.0)], (1.12, 1.24), (.52, .45), "A"),
    "5": ([(V3, 0.0, 1.9), (V3, 13.85, 1.05)], (1.02, 1.08), (.5, .35), "J"), "6": ([(C2, 5.0, 3.0)], (1.04, 1.12), (.5, .4), "D")}
# hook 2 guna footage video 5 untuk semua babak Kak Sally (B & I juga)
B0, I0 = SC[1], SC[8]
B5 = ("B", 2.8, [(C5, 5.4, 2.8)], (1.05, 1.11), (.5, .5)); I5 = ("I", 2.8, [(C5, 11.4, 2.8)], (1.03, 1.09), (.5, .5))
VERS = os.environ.get("VERSI", "0,1,2,3,4,5,6").split(",")
HK = "0"; GA = "A"; CV = (8, 2.7)
def use(h):
    global HK, NAME, GA, CV
    HK = h; GA = "A"; CV = (8, 2.7); SC[0] = A0; SC[1], SC[8] = (B5, I5) if h == "2" else (B0, I0); VT.clear(); VT.update(VT0); NAME = "CHARMS_Hydrating_Essence_gabung"
    if h == "0": return
    d = HD[h]; NAME = f"CHARMS_Hydrating_Essence_{d['nama']}"; src, z, c, GA = OPEN[h]; SC[0] = ("A", 3.0, src, z, c)
    pl = lambda x: html.unescape(re.sub(r"<[^>]+>", "", x.replace("<br>", " ")))
    VT["A"] = d["sc"] + "\n" + " ".join(d["ti"]).upper(); VT["B"] = pl(d["b"][0]) + " " + pl(d["b"][1]) + "\n" + pl(d["b"][2])
    if h in "456": CV = (0, 1.0)
T0 = [0.0]
for s in SC: T0.append(round(T0[-1] + s[1], 3))
TOT = T0[-1]; X = .24  # tempoh transisi
ease = lambda x: 1 - (1 - min(max(x, 0), 1)) ** 3
cache = {}

def slow(src, st, d, f, out):  # gerak perlahan licin (interpolasi bingkai)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(st), "-t", str(d), "-i", src, "-vf", f"setpts={f}*PTS,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1,tpad=stop_mode=clone:stop_duration=1", "-an", "-crf", "8", out], check=True)

def clip(src, st, d):
    k = (src, st, d)
    if k not in cache:
        crop = "crop=700:1244:10:18," if src == V4 else ""
        w, h = (700, 1244) if src == V4 else (464, 848)
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(st), "-i", src, "-t", str(d), "-vf", f"fps=30,{crop}scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE, check=True).stdout
        cache[k] = np.frombuffer(r, np.uint8).reshape(-1, h, w, 3)
    return cache[k]

def png(p):
    if p not in cache:
        im = cv2.imread(f"{WK}/g/{p}.png", cv2.IMREAD_UNCHANGED)
        if im.shape[2] == 4 and p not in ("slide", "buluh"):
            ys, xs = np.where(im[..., 3] > 0); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
            cache[p] = (im[y0:y1, x0:x1].astype(np.float32), x0, y0)
        else: cache[p] = im[..., :3]
    return cache[p]

def view(im, z, c, w, h, sharp=.55):
    """Zum licin (subpiksel) + tajamkan selepas naik taraf."""
    ih, iw = im.shape[:2]; s = max(w / iw, h / ih) * z
    cx = np.clip(c[0] * iw, w / 2 / s, iw - w / 2 / s); cy = np.clip(c[1] * ih, h / 2 / s, ih - h / 2 / s)
    o = cv2.warpAffine(im, np.float32([[s, 0, w / 2 - cx * s], [0, s, h / 2 - cy * s]]), (w, h), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT)
    return cv2.addWeighted(o, 1 + sharp, cv2.GaussianBlur(o, (0, 0), 2.6), -sharp, 0) if sharp else o

def grade(im, k):
    if k in "DEGJ":  # footage produk: lebih cerah, hangat, kontras lembut
        x = np.arange(256) / 255; g = {"D": .74, "G": .74, "E": .60, "J": .64}[k]; y = x ** g; y = y + .035 * np.sin((y - .5) * 2 * np.pi)
        lut = lambda m: np.clip(y * 255 * m, 0, 255).astype(np.uint8)
        im = cv2.merge([cv2.LUT(im[..., 0], lut(.965)), cv2.LUT(im[..., 1], lut(1.0)), cv2.LUT(im[..., 2], lut(1.03))])
    return im

yy = np.linspace(0, 1, H, dtype=np.float32)[:, None]; xx = np.linspace(-1, 1, W, dtype=np.float32)[None]
TOPG = np.clip(1 - yy / .36, 0, 1) ** .8 * .48; BOTG = np.clip((yy - .52) / .2, 0, 1) * .5
VIG = np.clip((xx ** 2 * .5 + ((yy - .5) * 2) ** 2 * .5) - .45, 0, 1) * .35
def shade(k):
    key = (k, HK if k in "ABI" else 0)
    if key not in cache.setdefault("sh", {}):
        a = 1 - (1 - TOPG * (1.6 if (k == "A" and HK in ("4", "6")) or (HK == "2" and k in "ABI") else 1)) * (1 - VIG) * (1 - (BOTG if k in "BCDEJ" else 0))
        cache["sh"][key] = (1 - np.clip(a, 0, .75))[..., None].repeat(3, 2)
    return cache["sh"][key]

ARCH = np.zeros((H, W), np.uint8)
cv2.rectangle(ARCH, (210, 580), (869, 959), 255, -1); cv2.circle(ARCH, (540, 580), 330, 255, -1, cv2.LINE_AA)
AW = (ARCH[250:960, 210:870].astype(np.float32) / 255)[..., None]
rng = np.random.default_rng(5); PT = rng.random((26, 5))
def bokeh(o, t, a):
    lay = np.zeros((H // 4, W // 4), np.float32)
    for x, y, r, v, p in PT:
        cy = ((y - t * (.02 + .04 * v)) % 1.1 - .05) * H / 4
        cv2.circle(lay, (int((x + .01 * np.sin(t * 1.5 + p * 6)) * W / 4 * 16), int(cy * 16)), int((2 + r * 6) * 16), float(.35 + .65 * abs(np.sin(t * 1.6 + p * 9))), -1, cv2.LINE_AA, 4)
    lay = cv2.resize(cv2.GaussianBlur(lay, (0, 0), 1.2), (W, H))[..., None] * a
    return o + (np.float32([150, 215, 255]) - o) * lay

def base(i, t):
    k, d, src, z, c = SC[i]; p = np.clip(t / d, 0, 1); zz = z[0] + (z[1] - z[0]) * p
    if src is None: im = png("buluh")
    else:
        q = p * sum(s[2] for s in src)
        for s, st, dd in src:
            if q < dd or (s, st, dd) == src[-1]: break
            q -= dd
        F = clip(s, st, dd); im = F[min(max(int(q * 30 + 1e-4), 0), len(F) - 1)]
    if c:
        return grade(view(im, zz, c, W, H, .35 if src[0][0] == V4 else .6), GA if k == "A" else k).astype(np.float32) * shade(k)
    cc, ez = {"F": ((.50, .53), 1.25), "G": ((.50, .40), 1.12), "H": ((.5, .45), 1.0)}[k]
    w = grade(view(im, zz * ez, cc, 660, 710, .4 if k != "H" else 0), k).astype(np.float32)
    o = png("slide").astype(np.float32); o = bokeh(o, T0[i] + t, .5)
    o[250:960, 210:870] = o[250:960, 210:870] * (1 - AW) + w * AW
    return o

def texts(o, i, t):
    k, d = SC[i][:2]
    for j, st in enumerate(EL[k]):
        if i == 0 and j == 0: a = 1; e = 1  # hook terus nampak pada bingkai pertama
        else: e = ease((t - st) / .4); a = min(max((t - st) / .28, 0), 1)
        if i < len(SC) - 1: a *= min(max((d - t) / .15, 0), 1)
        if a <= 0: continue
        P, x, y = png(f"{'t' + HK + '/' if HK != '0' else ''}{k}{j}"); dy = (1 - e) * 46; s = .94 + .06 * e
        if k == "J" and j == 2: s *= 1 + .035 * max(0, np.sin((t - .8) * 2 * np.pi * 1.1)) ; dy = (1 - e) * 46
        h, w = P.shape[:2]; pad = 12
        M = np.float32([[s, 0, pad + w * (1 - s) / 2], [0, s, pad + h * (1 - s) / 2 + dy % 1]])
        A = P[..., 3:] / 255; pm = np.dstack([P[..., :3] * A, A])
        pm = cv2.warpAffine(pm, M, (w + 2 * pad, h + 2 * pad), flags=cv2.INTER_LINEAR)
        # kilau emas menyapu tajuk
        if (k in "ACDE" and j == (0 if k in "CE" else 1)) or (k in "FGH" and j == 1):
            sw = (t - st - .45) / .8
            if 0 < sw < 1:
                gx = np.arange(w + 2 * pad)[None] - np.arange(h + 2 * pad)[:, None] * .4
                g = np.exp(-((gx - (sw * (w + 400) - 200)) / 55) ** 2)[..., None] * (.3 if k in "FGH" else .75)
                pm[..., :3] += (pm[..., 3:] * 255 - pm[..., :3]) * g * (pm[..., :3].max(2, keepdims=True) > 90 * pm[..., 3:])
        x0, y0 = x - pad, y - pad + int(dy); x1, y1 = x0 + pm.shape[1], y0 + pm.shape[0]
        cx0, cy0, cx1, cy1 = max(x0, 0), max(y0, 0), min(x1, W), min(y1, H)
        q = pm[cy0 - y0:cy1 - y0, cx0 - x0:cx1 - x0] * a
        o[cy0:cy1, cx0:cx1] = o[cy0:cy1, cx0:cx1] * (1 - q[..., 3:]) + q[..., :3]
    return o

BS = 108  # logo kecil kiri atas; tambah "halal" di sini bila sijil + fail logo rasmi untuk Essence ada
def badges(o):
    for b, nm in enumerate(("uthm", "dermatologist")):
        if nm not in cache:
            im = cv2.imread(f"{WK}/g/badge_{nm}.png", cv2.IMREAD_UNCHANGED).astype(np.float32); a = im[..., 3:] / 255
            cache[nm] = cv2.resize(np.dstack([im[..., :3] * a, a]), (BS, BS), interpolation=cv2.INTER_AREA)
        q = cache[nm]; x, y = 70 + b * (BS + 12), 128
        o[y:y + BS, x:x + BS] = o[y:y + BS, x:x + BS] * (1 - q[..., 3:]) + q[..., :3]
    return o

def scene(n):
    t = n / FPS; i = max(j for j in range(len(SC)) if T0[j] <= t + 1e-6); return i, t - T0[i]

def back(i, u):
    o = base(i, u)
    if i and u < X:   # larut + kilatan hangat halus
        m = ease(u / X); o = base(i - 1, SC[i - 1][1]) * (1 - m) + o * m; o = o + (255 - o) * .16 * np.sin(np.pi * u / X) * np.float32([.8, .93, 1])
    return o

def frames(n):
    """Latar dikira sekali dan dikongsi semua versi, kecuali babak hook."""
    i, u = scene(n); sh = None
    for h in VERS:
        use(h); mine = (0, 1, 8) if h == "2" else (0,)
        if i in mine or (u < X and i - 1 in mine): o = back(i, u)
        else:
            if sh is None: sh = back(i, u)
            o = sh.copy()
        yield h, np.clip(badges(texts(o, i, u)), 0, 255).astype(np.uint8)

def chunk(a):
    k, n0, n1 = a; cv2.setNumThreads(1); w = {}
    for h in VERS: w[h] = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-threads", "1", f"{WK}/v{h}_{k:02d}.mp4"], stdin=subprocess.PIPE)
    for n in range(n0, n1):
        for h, f in frames(n): w[h].stdin.write(f.tobytes())
    for p in w.values(): p.stdin.close(); assert p.wait() == 0
    return k

def sound():
    SR = 44100; m = np.zeros(int(SR * TOT), np.float64); r = np.random.default_rng(3); tt = lambda d: np.arange(int(d * SR)) / SR
    def add(t, x, g): i = int(t * SR); x = x[:len(m) - i]; m[i:i + len(x)] += x * g
    def whoosh(d=.5):
        t = tt(d); n = r.standard_normal(len(t)); return np.convolve(n, np.hanning(30) / 15, "same") * np.sin(np.pi * t / d) ** 2
    hit = lambda: np.sin(2 * np.pi * (52 * tt(.6) + 5 * (1 - np.exp(-tt(.6) * 16)))) * np.exp(-tt(.6) * 7)
    def drip(f=900): t = tt(.16); return np.sin(2 * np.pi * np.cumsum(f + 900 * (t / .16) ** 2) / SR) * np.exp(-t * 28)
    def bell(f): t = tt(1.1); return (np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 6)) * np.exp(-t * 4.5)
    def shim():
        o = np.zeros(int(1.4 * SR))
        for i, f in enumerate((2093, 2637, 3136, 3951)): b = bell(f)[:int(1.1 * SR)]; o[int(i * .06 * SR):][:len(b)] += b * .3
        return o
    add(0, hit(), .7); add(0, whoosh(.6), .35); add(.7, shim(), .22)
    for k, a in zip(SC[1:], T0[1:]): add(a - .12, whoosh(.45), .32)
    T = dict(zip([s[0] for s in SC], T0))
    for a in (T["B"] + .35, T["B"] + 1.2, T["C"] + .7, T["C"] + 1.2): add(a, drip(), .3)
    add(T["D"] + .5, shim(), .26)
    for i, k in enumerate("FGH"): add(T[k] + .35, drip(800 + 150 * i), .32); add(T[k] + .45, bell((1047, 1319, 1568)[i]), .2)
    add(T["I"] + .45, shim(), .16); add(T["J"] + .8, bell(2093)[:int(.13 * SR)], .24); add(T["J"] + .93, bell(2637), .24); add(T["J"] + 2.2, bell(1568), .16); add(T["J"] + 2.2, bell(2093), .12)
    m = np.tanh(m) ; m *= .7 / abs(m).max(); m[-int(.25 * SR):] *= np.linspace(1, 0, int(.25 * SR))
    with wave.open(f"{WK}/sfx.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.stack([m, m], 1) * 32767).astype("<i2").tobytes())

if __name__ == "__main__":
    if not os.path.exists(f"{WK}/slowB.mp4"): slow(C1, 4.95, 1.65, 1.75, f"{WK}/slowB.mp4")
    if len(sys.argv) > 5:  # pratonton: masa dipisah koma -> pv_<versi>_<i>.png
        for i, t in enumerate(sys.argv[5].split(",")):
            for h, f in frames(int(float(t) * 30)): cv2.imwrite(f"{WK}/pv_{h}_{i}.png", cv2.resize(f, (360, 640), interpolation=cv2.INTER_AREA))
        sys.exit()
    N = round(TOT * FPS); step = 34
    with ProcessPoolExecutor(4) as ex: ks = list(ex.map(chunk, [(k, a, min(a + step, N)) for k, a in enumerate(range(0, N, step))]))
    sound(); ts = lambda s: f"00:00:{s:06.3f}"
    for h in VERS:
        use(h); D = OUT if h == "0" else f"{OUT}/hook"; os.makedirs(D, exist_ok=True)
        open(f"{WK}/list{h}.txt", "w").write("".join(f"file 'v{h}_{k:02d}.mp4'\n" for k in ks))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-i", f"{WK}/list{h}.txt", "-i", f"{WK}/sfx.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-t", f"{TOT}", "-movflags", "+faststart", f"{D}/{NAME}.mp4"], check=True)
        open(f"{D}/{NAME}.vtt", "w", encoding="utf-8").write("WEBVTT\n\n" + "\n".join(f"{i+1}\n{ts(T0[i])} --> {ts(T0[i+1])}\n{VT[s[0]]}\n" for i, s in enumerate(SC)))
        P, x, y = png("cover" if h == "0" else f"h{h}cover"); c = base(*CV); hh, ww = P.shape[:2]; a = P[..., 3:] / 255
        c[y:y+hh, x:x+ww] = c[y:y+hh, x:x+ww] * (1 - a) + P[..., :3] * a
        cv2.imwrite(f"{D}/cover.jpg" if h == "0" else f"{D}/{NAME}_cover.jpg", c.clip(0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 93])
    print("siap", TOT)
