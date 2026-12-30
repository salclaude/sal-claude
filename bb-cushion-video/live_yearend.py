"""Video ajak masuk LIVE Year End Sale (14 s, senyap): hook -> 4 slide gambar terapung satu-satu -> CTA. Turut hasilkan VTT.
Guna: python3 live_yearend.py <footage 1080x1920> <folder_output> <folder_font>
Pilihan: LIVE_MASA="MALAM NI, 9 MALAM" (kosong = tiada masa). Gambar slide: aset_yearend/*.jpg (800x540)."""
import math, os, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SRC, OUT, FONTS = map(Path, sys.argv[1:4]); ASET = Path(__file__).with_name("aset_yearend")
NAME, W, H, FPS = "CHARMS_ajak_LIVE_year_end", 1080, 1920, 30
BLACK, WHITE, RED, GOLD, CREAM = "#111111", "#FFFFFF", "#E8263C", "#C99A3B", "#FFF9EC"
MASA = os.environ.get("LIVE_MASA", "").strip()
F = lambda n, s: ImageFont.truetype(str(FONTS / f"Poppins-{n}.ttf"), s)
A, SD, C = 3.0, 1.9, 3.4   # hook, setiap slide, CTA
SLIDES = [("1_bb_cushion.jpg", "Hydrating BB Cushion"), ("2_hydra_fresh.jpg", "Hydra Fresh Tinted Moisturiser"),
          ("3_cleanser.jpg", "Ceramide Hybrid Gentle Cleanser"), ("4_set.jpg", "& skincare CHARMS yang lain")]
B = A + SD * len(SLIDES); TOT = B + C
FOOT = [(0.0, A, 0.0), (B, TOT, 5.2)]   # (mula, tamat, masa mula dalam footage)

def fit(d, t, n, s, mw):
    while d.textlength(t, font=F(n, s)) > mw: s -= 2
    return F(n, s)

def header(big, acc):
    """Panel atas legap: menutup teks lama yang terbakar dalam footage (y < 505)."""
    im = Image.new("RGBA", (W, 560)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((-20, -60, W + 20, 528), 60, fill=GOLD); d.rounded_rectangle((-20, -60, W + 20, 516), 56, fill=CREAM)
    x = (W - 270) / 2
    d.rounded_rectangle((x, 110, x + 270, 200), 24, fill=RED); d.ellipse((x + 34, 138, x + 68, 172), fill=WHITE)
    d.text((x + 90, 156), "LIVE", font=F("ExtraBold", 56), fill=WHITE, anchor="lm")
    d.text((W / 2, 292), big, font=fit(d, big, "ExtraBold", 112, W - 110), fill=BLACK, anchor="mm")
    d.text((W / 2, 416), acc, font=fit(d, acc, "Bold", 64, W - 110), fill=RED, anchor="mm")
    return im

def pill(t):
    s = 64; f = F("ExtraBold", s); bw = int(f.getlength(t)) + 110; im = Image.new("RGBA", (bw + 40, 180)); sh = im.copy()
    ImageDraw.Draw(sh).rounded_rectangle((24, 30, bw + 24, 160), 65, fill=(0, 0, 0, 130)); im = sh.filter(ImageFilter.GaussianBlur(8))
    d = ImageDraw.Draw(im); d.rounded_rectangle((20, 18, bw + 20, 148), 65, fill=RED, outline=WHITE, width=7)
    d.text((bw / 2 + 20, 82), t, font=f, fill=WHITE, anchor="mm"); return im

def card(img, label):
    cw, ch, m = 860, 730, 50
    sh = Image.new("RGBA", (cw + 2 * m, ch + 2 * m)); ImageDraw.Draw(sh).rounded_rectangle((m + 6, m + 16, m + cw + 6, m + ch + 16), 50, fill=(0, 0, 0, 150))
    im = sh.filter(ImageFilter.GaussianBlur(16)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((m, m, m + cw, m + ch), 50, fill=WHITE, outline=GOLD, width=6)
    mk = Image.new("L", (800, 540), 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, 799, 539), 32, fill=255)
    im.paste(Image.open(ASET / img).convert("RGB"), (m + 30, m + 30), mk)
    d.text((m + cw / 2, m + 648), label, font=fit(d, label, "Bold", 54, cw - 70), fill=BLACK, anchor="mm")
    return im

def put(fr, im, cx, cy, scale=1.0, rot=0.0, alpha=1.0):
    if rot: im = im.rotate(rot, Image.BICUBIC, expand=True)
    if scale != 1: im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.BICUBIC)
    if alpha < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * alpha)))
    fr.paste(im, (round(cx - im.width / 2), round(cy - im.height / 2)), im)

def back(x):  # ease-out dengan lantunan
    x = min(1, max(0, x)) - 1; return 1 + 2.7 * x ** 3 + 1.7 * x ** 2

T1, T2, T3 = ("YEAR END SALE", "Jom masuk LIVE" + (f" {MASA}!" if MASA else "!")), ("YEAR END SALE", "Jom intai satu-satu"), ("JOM MASUK LIVE", "Selagi stok masih ada")
CTA = "Tekan gambar profil"
H1, H2, H3 = header(*T1), header(*T2), header(*T3)
P1, P3 = pill("Kak Sally tunggu anda"), pill(CTA)
cards = [card(*s) for s in SLIDES]
bg = Image.open(ASET / "latar_meja.jpg").convert("RGB").resize((W, H)).filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * .72))

def reader(st, dur):
    return subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(st), "-t", str(dur + .2), "-i", str(SRC), "-vf", f"fps={FPS},scale={W}:{H}",
                             "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
rd = [reader(s, b - a) for a, b, s in FOOT]; OUT.mkdir(parents=True, exist_ok=True); mp4 = OUT / f"{NAME}.mp4"
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-an",
                        "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(mp4)], stdin=subprocess.PIPE)
for n in range(round(TOT * FPS)):
    t = n / FPS
    if A <= t < B - 1e-6: fr = bg.copy()
    else:
        buf = rd[0 if t < A else 1].stdout.read(W * H * 3)
        if len(buf) < W * H * 3: sys.exit(f"Footage terlalu pendek pada t={t:.2f}")
        fr = Image.frombytes("RGB", (W, H), buf)
    if t < A:
        fr.paste(H1, (0, 0), H1); put(fr, P1, 500, 1500 + 8 * math.sin(t * 4), back((t - .5) / .4) if t > .52 else .01)
    elif t < B - 1e-6:
        fr.paste(H2, (0, 0), H2)
        for k, c in enumerate(cards):
            u = t - (A + k * SD)
            if not 0 <= u < SD + .3 or (k == len(cards) - 1 and u >= SD): continue
            e = back(u / .45); o = max(0, (u - SD) / .3) if k < len(cards) - 1 else 0   # masuk dari kanan, keluar ke kiri
            put(fr, c, W / 2 + (1 - e) * W - o * o * 1100, 1070 + 16 * math.sin(u * 3.3), .97 + .03 * min(1, u / SD), 1.6 * math.sin(u * 2.6 + k))
        d = ImageDraw.Draw(fr)
        for k in range(len(cards)):
            on = k == int((t - A) / SD); x = W / 2 + (k - 1.5) * 52; r = 13 if on else 9
            d.ellipse((x - r, 1530 - r, x + r, 1530 + r), fill=RED if on else WHITE)
    else:
        u = t - B; fr.paste(H3, (0, 0), H3); put(fr, P3, 500, 1500, (back((u - .2) / .4) if u > .22 else .01) * (1 + .03 * math.sin(u * 6)))
    enc.stdin.write(fr.tobytes())
enc.stdin.close()
if enc.wait(): sys.exit("ffmpeg gagal")
for r in rd: r.stdout.close(); r.wait()

ts = lambda s: f"00:00:{s:06.3f}"
cues = [(0, A, ["[LIVE]", *T1, "Kak Sally tunggu anda"])] + [(A + k * SD, A + (k + 1) * SD, [*T2, s[1]]) for k, s in enumerate(SLIDES)] + [(B, TOT, ["[LIVE]", *T3, CTA])]
(OUT / f"{NAME}.vtt").write_text("WEBVTT\n\n" + "\n".join(f"{i}\n{ts(a)} --> {ts(b)}\n" + "\n".join(l) + "\n" for i, (a, b, l) in enumerate(cues, 1)), encoding="utf-8")
print(mp4, TOT)
