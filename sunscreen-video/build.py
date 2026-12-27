"""Video sunscreen tempat kerja panas (~24 s, senyap, 1080x1920).
Guna: python3 build.py <footage_kerja> <video_hydra_lama> <folder_font_Poppins>
Perlu: ffmpeg, Pillow. Hasil: output/DRAF_CHARMS_sunscreen_kerja_panas.mp4 + .vtt"""
import math, random, subprocess, sys, tempfile
from multiprocessing import Pool
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SRC, HYD, FONTS = map(Path, sys.argv[1:4])
HERE = Path(__file__).parent; OUT = HERE / "output"; NAME = "DRAF_CHARMS_sunscreen_kerja_panas"
W, H, FPS = 1080, 1920, 30
BLACK, WHITE, RED, GOLD, CREAM = "#161311", "#FFFFFF", "#E8263C", "#B8923F", "#FBF3E6"
F = lambda n, s: ImageFont.truetype(str(FONTS / f"Poppins-{n}.ttf"), s)
TMP = Path(tempfile.mkdtemp())

# --- garis masa (saat) ---
A, B, C, D, E = 5.2, 8.0, 6.0, 2.8, 2.6     # hook, ilustrasi, bahan, produk, CTA
FT0, SPEED = 3.9, 0.8                        # footage kerja mula 3.9 s, diperlahankan sedikit
tB, tC, tD, tE = A, A + B, A + B + C, A + B + C + D; TOT = tE + E

def fit(d, t, n, s, mw):
    f = F(n, s)
    while d.textlength(t, font=f) > mw: s -= 2; f = F(n, s)
    return f

def panel(img, box, r=44):
    sh = Image.new("RGBA", img.size); x0, y0, x1, y1 = box
    ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + 10, x1, y1 + 10), r, fill=(0, 0, 0, 110))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    ImageDraw.Draw(img).rounded_rectangle(box, r, fill=(255, 252, 246, 245), outline=GOLD, width=4)

def pill(d, cx, cy, t, s=30, fill=RED, anchor="c"):
    f = F("Bold", s); w = d.textlength(t, font=f) + s * 1.6; h = s * 1.75
    x = cx - w / 2 if anchor == "c" else cx
    d.rounded_rectangle((x, cy - h / 2, x + w, cy + h / 2), h / 2, fill=fill)
    d.text((x + w / 2, cy), t, font=f, fill=WHITE, anchor="mm")

DNA = "Ilmu  •  Integriti  •  Manfaat"
def card(name, lines, tag=None):
    """Kad teks bawah; turut menutup tera air TikTok dalam footage."""
    img = Image.new("RGBA", (W, H)); panel(img, (8, 1300, 1072, 1720)); d = ImageDraw.Draw(img)
    if tag: pill(d, W / 2, 1300, tag)
    hs = [s * 1.32 for _, _, s, _ in lines]; y = 1475 - sum(hs) / 2
    for (t, n, s, c), h in zip(lines, hs):
        d.text((W / 2, y + h / 2), t, font=fit(d, t, n, s, 900), fill=c, anchor="mm"); y += h
    d.line((390, 1650, 690, 1650), fill=GOLD, width=3)
    d.text((W / 2, 1684), "CHARMS  •  " + DNA, font=F("SemiBold", 28), fill="#7A5F25", anchor="mm")
    img.save(TMP / name); return TMP / name

def bahan(name, k, foto, nama, l1, l2):
    img = Image.new("RGBA", (W, H)); panel(img, (8, 1300, 1072, 1720)); d = ImageDraw.Draw(img)
    p = Image.open(HERE / "aset" / foto).convert("RGB").resize((320, 320), Image.LANCZOS)
    m = Image.new("L", (1320, 1320)); ImageDraw.Draw(m).ellipse((20, 20, 1300, 1300), fill=255)
    img.paste(p, (70, 1312), m.resize((320, 320), Image.LANCZOS))
    pill(d, 440, 1348, f"BAHAN {k}/3", 28, anchor="l")
    d.text((440, 1426), nama, font=fit(d, nama, "ExtraBold", 70, 530), fill=BLACK, anchor="lm")
    d.line((440, 1476, 740, 1476), fill=GOLD, width=4)
    for j, t in enumerate((l1, l2)): d.text((440, 1520 + 52 * j), t, font=fit(d, t, "SemiBold", 38, 530), fill=BLACK, anchor="lm")
    d.line((390, 1650, 690, 1650), fill=GOLD, width=3)
    d.text((W / 2, 1684), "CHARMS  •  " + DNA, font=F("SemiBold", 28), fill="#7A5F25", anchor="mm")
    img.save(TMP / name); return TMP / name

def top(name, l1, l2):
    img = Image.new("RGBA", (W, H)); panel(img, (90, 130, 990, 340), 36); d = ImageDraw.Draw(img)
    d.text((W / 2, 200), l1, font=fit(d, l1, "ExtraBold", 50, 830), fill=BLACK, anchor="mm")
    d.text((W / 2, 276), l2, font=fit(d, l2, "SemiBold", 40, 830), fill=RED, anchor="mm")
    img.save(TMP / name); return TMP / name

# --- ilustrasi kulit: kiri PAKAI, kanan TAK PAKAI ---
ease = lambda x: max(0, min(1, x)) ** 2 * (3 - 2 * max(0, min(1, x)))
mix = lambda a, b, k: tuple(round(p + (q - p) * k) for p, q in zip(a, b))
SY = 840                                    # permukaan kulit
KESAN = [(1.7, "Kering", "rasa tegang"), (2.9, "Kusam", "tak berseri"), (4.1, "Merah", "terbakar matahari"), (5.3, "Tompok gelap", "makin ketara")]
rng = random.Random(4)
CRACK = [(x, [(rng.uniform(-13, 13), k * 24) for k in range(5)]) for x in range(615, 1010, 66)]
SPOT = [(650, 925, 26), (745, 965, 34), (850, 920, 28), (945, 960, 32), (800, 1000, 20), (690, 1010, 18)]

def frame(i):
    t = i / FPS; S = 2
    im = Image.new("RGB", (W * S, H * S), CREAM); d = ImageDraw.Draw(im, "RGBA")
    X = lambda *v: tuple(q * S for q in v); f = lambda n, s: F(n, s * S)
    d.text(X(540, 165), "Kalau tak pakai", font=f("Bold", 62), fill=BLACK, anchor="mm")
    d.text(X(540, 252), "SUNSCREEN?", font=f("ExtraBold", 92), fill=RED, anchor="mm")
    # matahari
    sx, sy, r = 540, 425, 66
    for k in range(12):
        a = k * math.pi / 6 + t * .5; R = r + 40 + 6 * math.sin(t * 5 + k)
        d.line(X(sx + (r + 16) * math.cos(a), sy + (r + 16) * math.sin(a), sx + R * math.cos(a), sy + R * math.sin(a)), fill="#F5A623", width=9 * S)
    d.ellipse(X(sx - r, sy - r, sx + r, sy + r), fill="#FFC23C"); d.text(X(sx, sy), "UV", font=f("ExtraBold", 48), fill=WHITE, anchor="mm")
    # label
    for cx, s, c in ((290, "PAKAI", "#2E8B57"), (790, "TAK PAKAI", RED)):
        fo = f("ExtraBold", 38); w = d.textlength(s, font=fo) / 2 / S + 34
        d.rounded_rectangle(X(cx - w, 528, cx + w, 596), 34 * S, fill=c); d.text(X(cx, 562), s, font=fo, fill=WHITE, anchor="mm")
    p = [ease((t - k[0]) / .9) for k in KESAN]
    for x0, x1, bad in ((60, 520, 0), (560, 1020, 1)):
        top_, mid, low = (246, 208, 176), (240, 178, 150), (232, 146, 128)
        if bad:
            top_ = mix(mix(top_, (190, 164, 142), p[1]), (226, 122, 104), p[2] * .6); mid = mix(mid, (200, 142, 124), p[1])
        d.rounded_rectangle(X(x0, SY, x1, 1190), 30 * S, fill=low)
        wave = lambda y, am: [(x * S, (y + am * math.sin(x / 34)) * S) for x in range(x0, x1 + 1, 4)]
        for y, am, c in ((1100, 9, mid), (1012, 12, top_)):
            d.rounded_rectangle(X(x0, SY, x1, SY + 80), 30 * S, fill=c)
            d.polygon([(x0 * S, (SY + 40) * S), (x1 * S, (SY + 40) * S)] + list(reversed(wave(y, am))), fill=c)
        if bad:
            for (cx, cy, rr) in SPOT:
                q = rr * p[3]
                if q > 1: d.ellipse(X(cx - q * 1.25, cy - q * .75, cx + q * 1.25, cy + q * .75), fill=(122, 72, 44, 190))
            for cx, pts in CRACK:
                n = p[0] * 4; P = [(cx + dx, SY + dy) for dx, dy in pts[:int(n) + 1]]
                if len(P) > 1: d.line([(a * S, b * S) for a, b in P], fill=(120, 78, 58, 230), width=6 * S, joint="curve")
        else:
            q = ease((t - .3) / .7); xe = x0 + (x1 - x0) * q
            if q > .08: d.rounded_rectangle(X(x0 - 6, SY - 26, xe + 6, SY + 12), 19 * S, fill=(255, 226, 150, 240), outline=GOLD, width=4 * S)
            for k in range(4):                # titisan lembap
                cx, cy = 130 + k * 105, 925 + 12 * math.sin(t * 2.2 + k)
                d.ellipse(X(cx - 13, cy - 9, cx + 13, cy + 17), fill=(98, 178, 220, 220)); d.polygon(X(cx - 11, cy - 2, cx + 11, cy - 2, cx, cy - 27), fill=(98, 178, 220, 220))
        # sinar UV: kiri kebanyakan dipantul, kanan menembusi
        for k in range(5):
            u = (t * .85 + k * .2) % 1; bx = x0 + 60 + k * 85
            def ar(xa, ya, xb, yb, col, wd=9):
                d.line(X(xa, ya, xb, yb), fill=col, width=wd * S); a = math.atan2(yb - ya, xb - xa)
                d.polygon([((xb + 20 * math.cos(a + o)) * S, (yb + 20 * math.sin(a + o)) * S) for o in (0, 2.3, -2.3)], fill=col)
            if bad: y = 625 + u * 440; ar(bx, y, bx, y + 60, (232, 90, 30, round(235 * min(1, (1 - u) * 4, u * 8))))
            elif u < .5: y = 625 + u * 2 * 115; ar(bx, y, bx, y + 60, (232, 90, 30, 235))
            else:
                v = (u - .5) * 2; al = round(235 * (1 - v)); ar(bx + 40 * v, 795 - 110 * v, bx + 20 + 40 * v, 745 - 110 * v, (232, 90, 30, al))
                if k == 2: ar(bx, 865 + 50 * v, bx, 895 + 50 * v, (232, 90, 30, al // 2), 5)
    # 4 kesan
    for k, (st, a, b) in enumerate(KESAN):
        q = p[k]
        if q <= 0: continue
        x = 60 + (k % 2) * 490; y = 1230 + (k // 2) * 150 + 30 * (1 - q)
        al = round(255 * q)
        d.rounded_rectangle(X(x, y, x + 470, y + 130), 30 * S, fill=(255, 255, 255, al), outline=(232, 38, 60, al), width=4 * S)
        d.ellipse(X(x + 22, y + 35, x + 82, y + 95), fill=(232, 38, 60, al)); d.text(X(x + 52, y + 65), str(k + 1), font=f("ExtraBold", 36), fill=(255, 255, 255, al), anchor="mm")
        d.text(X(x + 102, y + 45), a, font=f("ExtraBold", 42), fill=(22, 19, 17, al), anchor="lm")
        d.text(X(x + 102, y + 93), b, font=f("SemiBold", 31), fill=(90, 75, 65, al), anchor="lm")
    d.text(X(540, 1570), "Kulit boleh jadi begini bila kerap terdedah UV. Ilustrasi sahaja.", font=f("SemiBold", 28), fill="#8A7660", anchor="mm")
    im.resize((W, H), Image.LANCZOS).save(TMP / f"il_{i:04d}.png", compress_level=1)

if __name__ == "__main__":
    with Pool() as p: p.map(frame, range(round(B * FPS)), chunksize=8)
    sc = [
        (0, 2.6, card("h1.png", [("Kerja dalam suasana panas?", "Bold", 58, BLACK), ("JANGAN MULA DULU!", "ExtraBold", 84, RED)]), "Kerja dalam suasana panas?\nJANGAN MULA DULU!"),
        (2.6, A, card("h2.png", [("Sebelum mula apa-apa,", "Bold", 54, BLACK), ("WAJIB SUNSCREEN!", "ExtraBold", 84, RED), ("supaya kulit tak mudah kering & kusam", "SemiBold", 42, BLACK)]), "Sebelum mula apa-apa, WAJIB SUNSCREEN!\nsupaya kulit tak mudah kering & kusam"),
        (tC, tC + 2, bahan("b1.png", 1, "aloe.png", "Aloe Vera", "Bantu melembapkan", "& beri rasa segar"), "BAHAN 1/3: Aloe Vera\nBantu melembapkan & beri rasa segar"),
        (tC + 2, tC + 4, bahan("b2.png", 2, "olive.png", "Olive Oil", "Bantu kunci kelembapan,", "kulit terasa lembut"), "BAHAN 2/3: Olive Oil\nBantu kunci kelembapan, kulit terasa lembut"),
        (tC + 4, tD, bahan("b3.png", 3, "vite.png", "Vitamin E", "Antioksidan, bantu jaga", "kulit dari kekeringan"), "BAHAN 3/3: Vitamin E\nAntioksidan, bantu jaga kulit dari kekeringan"),
        (tD, tE, top("p1.png", "Sapu cukup sebelum kerja", "Ulang setiap 2 jam bila di luar / berpeluh"), "CHARMS Hydra Fresh Tinted Moisturiser SPF50+ PA++++\nSapu cukup sebelum kerja. Ulang setiap 2 jam bila di luar / berpeluh"),
        (tE, TOT, top("p2.png", "Jaga kulit, baru mula kerja", DNA), "Jaga kulit, baru mula kerja\nIlmu • Integriti • Manfaat\nNak cuba? Tekan beg kuning!"),
    ]
    enh = f"scale={W}:{H}:flags=lanczos:force_original_aspect_ratio=increase,crop={W}:{H},unsharp=5:5:0.5,setsar=1,fps={FPS},format=yuv420p"
    n1 = lambda st, du, sp: f"trim={st}:{st + du * sp + .1},setpts=(PTS-STARTPTS)/{sp}"
    fc = [f"[0:v]split[f0][f1]", f"[f0]{n1(FT0, A, SPEED)},{enh},trim=duration={A}[s0]", f"[1:v]{enh}[s1]",
          f"[f1]{n1(FT0 + A * SPEED, C, SPEED)},{enh},trim=duration={C}[s2]", "[2:v]split[g0][g1]",
          f"[g0]{n1(13.3, D, .72)},{enh},trim=duration={D}[s3]", f"[g1]{n1(18.05, E, .92)},{enh},trim=duration={E}[s4]",
          "[s0][s1][s2][s3][s4]concat=n=5:v=1:a=0[v0]"]
    inp = ["-i", str(SRC), "-framerate", str(FPS), "-i", str(TMP / "il_%04d.png"), "-i", str(HYD)]
    for k, (a, b, png, _) in enumerate(sc):
        inp += ["-loop", "1", "-framerate", str(FPS), "-t", str(b - a), "-i", str(png)]
        fc.append(f"[{k+3}:v]format=rgba,fade=in:d=0.2:alpha=1,setpts=PTS+{a}/TB[o{k}]")
        fc.append(f"[v{k}][o{k}]overlay=0:'if(lt(t,{a}+0.25),(1-(t-{a})/0.25)*60,0)':eof_action=pass:enable='between(t,{a},{b}-0.001)'[v{k+1}]")
    mp4 = OUT / f"{NAME}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(fc), "-map", f"[v{len(sc)}]", "-an", "-c:v", "libx264", "-crf", "19", "-preset", "medium",
                    "-pix_fmt", "yuv420p", "-t", str(TOT), "-movflags", "+faststart", str(mp4)], check=True)
    cues = [(a, b, x) for a, b, _, x in sc]
    ks = [k[0] for k in KESAN] + [B]
    cues[2:2] = [(tB, tB + ks[0], "Kalau tak pakai SUNSCREEN?")] + [(tB + ks[j], tB + ks[j + 1], f"{j+1}. {KESAN[j][1]}: {KESAN[j][2]}") for j in range(4)]
    ts = lambda s: f"00:00:{s:06.3f}"
    mp4.with_suffix(".vtt").write_text("WEBVTT\n\n" + "\n".join(f"{i}\n{ts(a)} --> {ts(b)}\n{x}\n" for i, (a, b, x) in enumerate(cues, 1)), encoding="utf-8")
    print(mp4, TOT)
