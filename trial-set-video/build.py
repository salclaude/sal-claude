"""Bina 6 VTT CHARMS Skin Refining Set (La'Petite Edition): 5 hook + 1 Payday.
Guna: python3 build.py <video_kotak> <video_isi> <video_kotak_akhir> <folder_output> <folder_font_Poppins> [nombor...]
Video dihasilkan tanpa audio. Teks gaya label putih + kad senarai, slide masuk."""
import subprocess, sys, tempfile
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

V1, V2, V3, OUT, FONTS = map(Path, sys.argv[1:6]); ONLY = [int(x) for x in sys.argv[6:]]
W, H, FPS = 1080, 1920, 24  # klip asal 30fps dimainkan 24fps: slow 0.8x lancar, setiap frame asli
BLACK, WHITE, YEL = (17, 17, 17), (255, 255, 255), (255, 226, 31)
OUT.mkdir(parents=True, exist_ok=True)
F = lambda n, s: ImageFont.truetype(str(FONTS / f"Poppins-{n}.ttf"), s)

# (fail, hook, label kecil, ayat tengah, CTA). Awalan "*" = label kuning.
SET = "Set Asas Percubaan CHARMS"
VIDS = {
 1: ("hook1_takut_salah_beli", ["Nak cuba CHARMS,", "*takut tersalah beli?"], SET,
     ["Cuba set kecil dulu.", "*Selesa di kulit, baru sambung"], ["Mula dengan set ni dulu", "*Tekan beg kuning"]),
 2: ("hook2_tak_tahu_mula", ["Skincare banyak sangat,", "*nak mula dari mana?"], SET,
     ["Tak perlu rumit.", "*4 langkah, siap tersusun"], ["Mula yang asas dulu", "*Tekan beg kuning"]),
 3: ("hook3_umur_30an", ["Umur 30-an, baru nak", "*mula jaga kulit?"], "Tak lambat. Mula yang asas",
     ["Asas kulit setiap hari:", "*bersih, lembap, terlindung"], ["Konsisten itu kuncinya", "*Tekan beg kuning"]),
 4: ("hook4_travel", ["Malas bawa skincare", "*botol besar balik kampung?"], "Satu kotak ni je",
     ["Saiz kecil, senang bawa.", "*Rutin siang malam lengkap"], ["Masuk beg, terus jalan", "*Tekan beg kuning"]),
 5: ("hook5_jangan_beli_set_besar", ["Jangan beli set besar", "*kalau belum cuba ni!"], SET,
     ["Kenal kulit sendiri dulu,", "*baru pilih saiz besar"], ["Beli yang perlu dulu", "*Tekan beg kuning"]),
 6: ("payday_sales", ["GAJI DAH MASUK?", "*Jom reward diri sendiri!"], "Jom hargai diri kita sendiri",
     ["Banyak VOUCHER, boleh pilih!", "*FREE SHIPPING pun ada!"], ["PAYDAY SALE", "*Pilih voucher di beg kuning"]),
 # 7-11: hook daripada poster "5 Hook Yang Menjadi", disesuaikan untuk set trial
 7: ("terbukti1_harga", ["Weh, turun harga", "*pulak harini!"], "Ada voucher + free shipping",
     ["Banyak VOUCHER, boleh pilih!", "*+ FREE SHIPPING"], ["Pilih voucher yang anda nak", "*Tekan beg kuning"]),
 8: ("terbukti2_masalah_kulit", ["Umur 30-40an,", "malas nak bersiap,", "*tapi jeragat jelas nampak?"], "Mula dengan jaga asas",
     ["Jaga asas setiap hari:", "*bersih, lembap, SPF50+"], ["Konsisten itu kuncinya", "*Tekan beg kuning"]),
 9: ("terbukti3_soalan", ["Dah pakai krim siang,", "*perlu sunscreen lagi ke?"], "Jom tengok dalam set ni",
     ["Krim siang Hydra Fresh", "*dah ada SPF50+ PA++++"], ["Lembap + SPF, satu langkah", "*Tekan beg kuning"]),
 10: ("terbukti4_review_jujur", ["Lama I tangguh", "nak cuba set ni.", "*Akhirnya I beli."], SET,
     ["Kecil je, tapi lengkap.", "*4 langkah siang malam"], ["Nak cuba juga?", "*Tekan beg kuning"]),
 11: ("terbukti5_working_mom", ["Working mom,", "penat nak bersiap tapi", "*nak nampak presentable?"], "Rutin ringkas je",
     ["Pagi sibuk? 3 langkah je.", "*Krim siang ada tint + SPF50+"], ["Ringkas untuk hari sibuk", "*Tekan beg kuning"]),
}
ROWS = [("1. Cleanser", "bersihkan kulit"), ("2. Toner", "segarkan kulit"),
        ("3. Krim Siang", "lembap + SPF50+"), ("4. Krim Malam", "lembapkan kulit")]

# ---------- footage ----------
GRADE = "hqdn3d=1.5:1.5:4:4,scale=1080:1974:flags=lanczos,unsharp=7:7:0.9:5:5:0"
WARM = "colorbalance=rm=-.05:bm=.07:rh=-.04:bh=.05,eq=gamma=1.16:contrast=1.07:saturation=1.12"
COOL = "eq=gamma=1.08:contrast=1.08:saturation=1.15"
def load(src, vf):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-an", "-vf", vf + f",setpts=N/{FPS}/TB", "-r", str(FPS), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         check=True, stdout=subprocess.PIPE).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, 1974, 1080, 3)
def footage():
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(4) as ex:
        a, b1, b2, c = ex.map(lambda x: load(*x), [(V1, f"{GRADE},{WARM}"), (V2, f"trim=0:3.25,{GRADE},{COOL}"),
                                                  (V2, f"trim=4.3:6.7,{GRADE},{COOL}"), (V3, f"reverse,{GRADE},{WARM}")])
    PAD = 150; out = []
    for f in a:  # kotak diturunkan 150px supaya hook tak tutup logo; atas = pantulan latar yang dikaburkan
        top = Image.fromarray(f[:PAD][::-1]).filter(ImageFilter.GaussianBlur(14))
        g = np.concatenate([np.asarray(top), f])[:H].copy()
        seam = Image.fromarray(g[PAD - 40:PAD + 40]).filter(ImageFilter.GaussianBlur(10))
        m = (1 - np.abs(np.linspace(-1, 1, 80)))[:, None, None]
        g[PAD - 40:PAD + 40] = (np.asarray(seam) * m + g[PAD - 40:PAD + 40] * (1 - m)).astype(np.uint8)
        out.append(g)
    segs = [out, [f[54:] for f in b1], [f[54:] for f in b2], [f[54:] for f in c]]
    return segs

# ---------- sprite ----------
def shadowed(img, r=9, dy=6, a=95):
    p = 30; big = Image.new("RGBA", (img.width + 2 * p, img.height + 2 * p))
    s = Image.new("RGBA", big.size); s.paste((0, 0, 0, a), (p, p + dy), img.getchannel("A"))
    big = s.filter(ImageFilter.GaussianBlur(r)); big.alpha_composite(img, (p, p)); return big
def label(t, size=62, maxw=960):
    y = t.startswith("*"); t = t.lstrip("*"); f = F("Bold", size)
    while f.getlength(t) + 52 > maxw: size -= 2; f = F("Bold", size)
    w, h = int(f.getlength(t)) + 52, int(size * 1.48)
    im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 16, fill=YEL if y else WHITE)
    d.text((w / 2, h / 2), t, font=f, fill=BLACK, anchor="mm"); return shadowed(im)
CW, CH, RH = 860, 400, 88
TERAPUNG = {6}  # VTT dengan senarai lutsinar (tiada kad putih), tulisan terapung
FLOAT = False
def list_card(k):  # kad kosong + k baris
    im = Image.new("RGBA", (CW, CH)); d = ImageDraw.Draw(im)
    if not FLOAT:
        d.rounded_rectangle((8, 10, CW - 1, CH - 1), 18, fill=BLACK)
        d.rounded_rectangle((0, 0, CW - 10, CH - 12), 18, fill=(250, 250, 250), outline=BLACK, width=3)
    for i, (n, s) in enumerate(ROWS[:k]): row(d, i, n, s, 0)
    return im
def row(d, i, n, s, dx):
    y = 22 + i * RH + RH / 2
    if FLOAT:
        d.text((14 + dx, y), n, font=F("Bold", 60), fill=WHITE, anchor="lm", stroke_width=7, stroke_fill=BLACK)
        d.text((CW - 14 + dx, y), s, font=F("Bold", 42), fill=YEL, anchor="rm", stroke_width=6, stroke_fill=BLACK); return
    d.text((40 + dx, y), n, font=F("Bold", 50), fill=BLACK, anchor="lm")
    d.text((CW - 46 + dx, y), s, font=F("SemiBold", 38), fill=(80, 70, 0), anchor="rm")
def arrow():
    s = 4; im = Image.new("RGBA", (130 * s, 90 * s)); d = ImageDraw.Draw(im)
    pts = [((1-t)**2*8 + 2*t*(1-t)*85 + t*t*108, (1-t)**2*22 + 2*t*(1-t)*-8 + t*t*70) for t in np.linspace(0, 1, 40)]
    pts = [(x * s, (y + 4) * s) for x, y in pts]
    for col, w in ((BLACK + (255,), 15), (WHITE + (255,), 8)):
        d.line(pts, fill=col, width=w * s, joint="curve")
        d.line([(82 * s, 58 * s), (109 * s, 76 * s), (120 * s, 45 * s)], fill=col, width=w * s, joint="curve")
    return im.resize((130, 90), Image.LANCZOS)
ARROW = arrow()
def beg_arrow():  # anak panah ke bawah (arah beg kuning)
    im = Image.new("RGBA", (90, 90)); d = ImageDraw.Draw(im)
    d.polygon([(30, 6), (60, 6), (60, 42), (84, 42), (45, 84), (6, 42), (30, 42)], fill=YEL, outline=BLACK, width=5); return im
DOWN = beg_arrow()

ease = lambda x: 1 + 2.2 * (min(max(x, 0), 1) - 1) ** 3 + 1.2 * (min(max(x, 0), 1) - 1) ** 2  # easeOutBack lembut
def put(fr, sp, cx, cy, alpha=1.0):
    if alpha <= 0: return
    if alpha < 1: sp = sp.copy(); sp.putalpha(sp.getchannel("A").point(lambda v: int(v * alpha)))
    x, y = int(round(cx - sp.width / 2)), int(round(cy - sp.height / 2))
    sx, sy = max(0, -x), max(0, -y)
    if x >= W or y >= H or sx >= sp.width or sy >= sp.height: return
    fr.alpha_composite(sp, (x + sx, y + sy), (sx, sy))
def slide(fr, sp, cy, t, t0, t1, side):
    """Slide masuk dari sisi (0.38s), pudar keluar (0.18s)."""
    if not t0 <= t < t1: return
    e = ease((t - t0) / .38); put(fr, sp, W / 2 + side * (1 - e) * W, cy, min(1, (t1 - t) / .18))

def ts(s): return f"00:00:{s:06.3f}"
def build(k, segs):
    global FLOAT; FLOAT = k in TERAPUNG
    name, hook, small, mid, cta = VIDS[k]; name = f"CHARMS_TrialSet_{name}"
    D = [len(s) / FPS for s in segs]; A = np.cumsum([0] + D); TOT = A[-1]
    hs = 74 if k == 6 else 64 if len(hook) == 2 else 56
    H_ = [label(x, hs) for x in hook]; SM = label(small, 50); T_ = [label(x, 60) for x in ("Dalam satu kotak", "*ada 4 langkah")]
    M_ = [label(x, 76 if k in (6, 7) else 60) for x in mid]; C_ = [label(cta[0], 84 if k == 6 else 60), label(cta[1], 66)]
    out = OUT / f"{name}.mp4"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-an",
        "-vf", "format=yuv420p", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    n = 0
    for f in (f for s in segs for f in s):
        t = n / FPS; n += 1; fr = Image.fromarray(f).convert("RGBA")
        # Babak 1: hook (penuh sejak frame pertama supaya muka depan ada teks, baris 2 slide masuk)
        for i, sp in enumerate(H_):
            slide(fr, sp, (200, 304)[i] if len(H_) == 2 else 146 + i * 88, t, -1 if i == 0 else .15 + .3 * (i - 1), A[1], -1 if i % 2 == 0 else 1)
        slide(fr, SM, 1505, t, 1.1, A[1], -1)
        # Babak 2: senarai 4 langkah
        b = A[1]; slide(fr, T_[0], 200, t, b + .05, A[2], -1); slide(fr, T_[1], 298, t, b + .2, A[2], 1)
        if b + .3 <= t < A[3]:
            u = t - b - .3; done = 0; cur = None
            for i in range(4):
                r = u - .25 - i * .7
                if r >= .3: done = i + 1
                elif r >= 0: cur = (i, r)
            card = list_card(done)
            if cur:
                L = Image.new("RGBA", card.size); row(ImageDraw.Draw(L), cur[0], *ROWS[cur[0]], (1 - ease(cur[1] / .3)) * 260)
                clip = Image.new("L", card.size); ImageDraw.Draw(clip).rectangle((8, 8, CW - 18, CH - 20), fill=255)
                if FLOAT:  # baris baru slide + pudar masuk
                    L.putalpha(L.getchannel("A").point(lambda v: int(v * min(1, cur[1] / .2)))); card = Image.alpha_composite(card, L)
                else: card = Image.composite(Image.alpha_composite(card, L), card, clip)
            sp = shadowed(card, 10, 6, 150) if FLOAT else shadowed(card).rotate(1.6, expand=True, resample=Image.BICUBIC)
            z = ease(u / .32); 
            if z < 1.0 and u < .32: sp = sp.resize((max(2, int(sp.width * max(z, .05))), max(2, int(sp.height * max(z, .05)))))
            al = min(1, (A[3] - t) / .18); put(fr, sp, 520, 1395 + (7 * np.sin(u * 2.6) if FLOAT else 0), al)
            if u > .3 and not FLOAT:
                put(fr, ARROW, 235, 1155, al); L = Image.new("RGBA", (52, 52)); ImageDraw.Draw(L).ellipse((3, 3, 48, 48), fill=YEL, outline=BLACK, width=4)
                put(fr, L, 126, 1222, al)
        # Babak 3: ayat sebab
        c = A[2]; slide(fr, M_[0], 200, t, c + .05, A[3], -1); slide(fr, M_[1], 318 if k in (6, 7) else 298, t, c + .4, A[3], 1)
        # Babak 4: CTA
        e = A[3]; slide(fr, C_[0], 1345, t, e + .1, 99, -1); slide(fr, C_[1], 1462, t, e + .5, 99, 1)
        if t > e + .9: put(fr, DOWN, 250, 1572 + 10 * np.sin((t - e) * 7), min(1, (t - e - .9) / .2))
        p.stdin.write(fr.convert("RGB").tobytes())
        if n == int(2.5 * FPS): fr.convert("RGB").save(OUT / f"{name}_cover.jpg", quality=92)
    p.stdin.close(); assert p.wait() == 0
    c = lambda L: "\n".join(x.lstrip("*") for x in L)
    L0 = A[1] + .55  # baris senarai
    cues = [(0, 1.1, c(hook)), (1.1, A[1], c(hook) + "\n" + small)]
    cues += [(L0 + i * .7 if i else A[1], L0 + (i + 1) * .7 if i < 3 else A[2], f"{ROWS[i][0]}: {ROWS[i][1]}") for i in range(4)]
    cues += [(A[2], A[3], c(mid)), (A[3], TOT, c(cta))]
    (OUT / f"{name}.vtt").write_text("WEBVTT\n\n" + "\n".join(f"{i}\n{ts(a)} --> {ts(b)}\n{x}\n" for i, (a, b, x) in enumerate(cues, 1)), encoding="utf-8")
    print(out.name, round(TOT, 2), flush=True)

segs = footage(); print([len(s) for s in segs], flush=True)
import multiprocessing as mp, os  # render selari; footage dikongsi melalui fork
def job(k): build(k, segs)
with mp.get_context("fork").Pool(min(6, max(1, (os.cpu_count() or 2) // 2 + 1))) as pool:
    pool.map(job, [k for k in VIDS if not ONLY or k in ONLY], chunksize=1)
