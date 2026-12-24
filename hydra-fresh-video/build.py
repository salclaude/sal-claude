"""VTT jualan CHARMS Hydra Fresh Tinted Moisturiser 5g (~21 s, senyap).
Teks & kad gambar bahan masuk secara slide atas footage produk.
Guna: python3 build.py <footage> <folder_output> <folder_font_Poppins> [hook 1-5] [terapung]
terapung = gambar bahan tanpa kad (latar lutsinar) + 3 lencana (Halal, Dermatologist Tested, UTHM) sebaris di bawah ayat."""
import math, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

SRC, OUT, FONTS = map(Path, sys.argv[1:4]); BAHAN = Path(__file__).parent / "bahan"
NAME = "CHARMS_Hydra_Fresh_5g"
W, H, FPS, SLOW, DUR = 1080, 1920, 30, 1.2, 20.9
BLACK, WHITE, RED, GOLD, CREAM = "#111111", "#FFFFFF", "#E8263C", "#C89548", "#FFFBF2"
F = lambda n, s: ImageFont.truetype(str(FONTS / f"Poppins-{n}.ttf"), s)
IN, OUTT = 0.38, 0.22          # tempoh slide masuk / keluar
SAFE = 60                      # jidar kiri/kanan

def shadow(img, pad=30, op=95):
    big = Image.new("RGBA", (img.width + 2 * pad, img.height + 2 * pad))
    sh = big.copy(); sh.paste((40, 28, 0, op), (pad, pad + 8), img.getchannel("A"))
    big = sh.filter(ImageFilter.GaussianBlur(11)); big.alpha_composite(img, (pad, pad)); return big

def plate(text, kind):
    """Satu baris ayat atas plat: hitam atas putih, atau putih atas merah."""
    size, weight = {"big": (92, "ExtraBold"), "main": (64, "Bold"), "acc": (54, "Bold")}[kind]
    f = F(weight, size)
    while f.getlength(text) > W - 2 * SAFE - 64: size -= 2; f = F(weight, size)
    w, h = int(f.getlength(text)) + 64, int(size * 1.42)
    im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 22, fill=RED if kind == "acc" else WHITE)
    d.text((w / 2, h / 2 + 2), text, font=f, fill=WHITE if kind == "acc" else BLACK, anchor="mm")
    return shadow(im)

def card(no, img, title, lines):
    """Kad bahan: gambar di kiri, nama + manfaat di kanan."""
    w, h, p = 940, 370, 26; im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 44, fill=CREAM, outline=GOLD, width=5)
    s = h - 2 * p; ph = ImageOps.fit(Image.open(BAHAN / img).convert("RGB"), (s, s), Image.LANCZOS)
    m = Image.new("L", (s * 2, s * 2)); ImageDraw.Draw(m).rounded_rectangle((0, 0, s * 2 - 1, s * 2 - 1), 60, fill=255)
    im.paste(ph, (p, p), m.resize((s, s))); x = p + s + 34; room = w - x - 30
    tag = f"BAHAN {no}/4"; ft = F("ExtraBold", 32); tw = ft.getlength(tag) + 40
    d.rounded_rectangle((x, 44, x + tw, 98), 27, fill=RED); d.text((x + tw / 2, 72), tag, font=ft, fill=WHITE, anchor="mm")
    size = 72
    while F("ExtraBold", size).getlength(title) > room: size -= 2
    d.text((x, 158), title, font=F("ExtraBold", size), fill=BLACK, anchor="lm")
    d.rounded_rectangle((x, 208, x + 110, 214), 3, fill=GOLD)
    for i, t in enumerate(lines): d.text((x, 256 + i * 52), t, font=F("SemiBold", 38), fill="#4A3820", anchor="lm")
    return shadow(im)

def halo(im, r=5, op=255):
    """Garis putih nipis keliling objek supaya jelas atas latar kuning."""
    p = r + 4; big = Image.new("RGBA", (im.width + 2 * p, im.height + 2 * p)); big.alpha_composite(im, (p, p))
    a = big.getchannel("A").filter(ImageFilter.MaxFilter(2 * r + 1)).filter(ImageFilter.GaussianBlur(1.2)).point(lambda v: v * op // 255)
    out = Image.new("RGBA", big.size, (255, 255, 255, 0)); out.putalpha(a); out.alpha_composite(big); return out

def fit(im, w, h):
    k = min(w / im.width, h / im.height); return im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)

def float_img(img):
    return shadow(halo(fit(Image.open(BAHAN / img.replace(".jpg", "_potong.png")).convert("RGBA"), 410, 360), 4), op=130)

def float_txt(no, title, lines):
    """Teks bahan terapung tanpa kad: hitam & merah bergaris putih."""
    im = Image.new("RGBA", (570, 330)); d = ImageDraw.Draw(im); size = 80
    while F("ExtraBold", size).getlength(title) > 530: size -= 2
    kw = dict(anchor="lm", stroke_fill=WHITE)
    d.text((14, 40), f"BAHAN {no}/4", font=F("ExtraBold", 40), fill=RED, stroke_width=7, **kw)
    d.text((14, 122), title, font=F("ExtraBold", size), fill=BLACK, stroke_width=9, **kw)
    for i, t in enumerate(lines): d.text((14, 208 + i * 58), t, font=F("Bold", 45), fill=BLACK, stroke_width=7, **kw)
    return shadow(im)

def button(text):
    f = F("ExtraBold", 60); w, h = int(f.getlength(text)) + 120, 130; im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 65, fill=RED, outline=WHITE, width=7)
    d.text((w / 2, h / 2 + 2), text, font=f, fill=WHITE, anchor="mm"); return shadow(im)

SCENES = [  # (mula, tamat, [(teks, gaya)...]) ikut formula content CHARMS
    (0.0, 2.8, [("Pagi kalut,", "big"), ("masih pakai 3 produk?", "main"), ("Tengok balang kecil ni", "acc")]),
    (2.8, 5.4, [("Pelembap. Sunscreen. Tint.", "main"), ("Selalu ada satu yang tertinggal", "acc")]),
    (5.4, 8.0, [("3 DALAM 1", "big"), ("Hydra Fresh Tinted Moisturiser", "main"), ("SPF50+ PA++++  •  5g", "acc")]),
    (8.0, 15.6, [("Apa ada dalam ni?", "main")]),
    (15.6, 18.0, [("Terasa lembap. Ada SPF50+.", "main"), ("Nampak lebih sekata.", "main"), ("Halal  •  Dermatologically Tested", "acc")]),
    (18.0, DUR, [("Satu balang,", "big"), ("siap untuk keluar rumah", "main"), ("Saiz 5g, senang dibawa", "acc")]),
]
HOOKS = {  # no: (nama fail, hook, masalah/ilmu, penutup); hook 1 = SCENES asal
    2: ("hook2_spf_makeup", [("SPF dalam makeup,", "big"), ("cukup ke?", "big"), ("Jom faham bab ni dulu", "acc")],
        [("Foundation ber-SPF15", "main"), ("bukan pengganti sunscreen", "acc")],
        [("Protect dulu,", "big"), ("baru fikir yang lain", "main"), ("Mula dengan saiz 5g", "acc")]),
    3: ("hook3_kecil_spf50", [("Sekecil ni,", "big"), ("ada SPF50+?", "big"), ("Tengok apa ada di dalam", "acc")],
        [("Muat dalam handbag", "main"), ("Senang sapu semula di luar", "acc")],
        [("Kecil saiznya,", "big"), ("mudah dibawa ke mana-mana", "main"), ("Hydra Fresh 5g", "acc")]),
    4: ("hook4_natural", [("Nak nampak natural", "main"), ("tanpa makeup tebal?", "main"), ("Cuba tengok tekstur ni", "acc")],
        [("Tint nipis semula jadi", "main"), ("Kulit masih nampak macam kulit", "acc")],
        [("Ringkas.", "big"), ("Nampak kemas & natural", "main"), ("Hydra Fresh 5g", "acc")]),
    5: ("hook5_mula_mana", [("Banyak sangat skincare,", "main"), ("nak mula dari mana?", "main"), ("Mula dengan yang penting dulu", "acc")],
        [("Tak perlu beli semua", "main"), ("Langkah pertama: PROTECT", "acc")],
        [("Mula dengan satu.", "big"), ("Ringkas untuk setiap pagi", "main"), ("Cuba saiz 5g dulu", "acc")]),
}
HK = int(sys.argv[4]) if len(sys.argv) > 4 else 1
if HK in HOOKS:
    NAME += "_" + HOOKS[HK][0]
    for i, k in ((0, 1), (1, 2), (-1, 3)): SCENES[i] = (*SCENES[i][:2], HOOKS[HK][k])
TERAPUNG = "terapung" in sys.argv[4:]
if TERAPUNG: NAME += "_terapung"
LOGO = ["halal.png", "dermatologist_tested.png", "uthm.png"]
CARDS = [
    (8.0, 9.9, "aloe.jpg", "Aloe Vera", ["Bantu kulit terasa", "lembap & segar"]),
    (9.9, 11.8, "olive.jpg", "Olive Oil", ["Bantu kulit terasa", "lembut & selesa"]),
    (11.8, 13.7, "vitamin_e.jpg", "Vitamin E", ["Antioksidan untuk", "menyokong kulit"]),
    (13.7, 15.6, "iron_oxide.jpg", "Iron Oxides", ["Sokong perlindungan", "cahaya tampak"]),
]
CTA = "TEKAN BEG KUNING"

sprites = []  # (imej, mula, tamat, x, y, arah)
for a, b, lines in SCENES:
    y = 170
    for i, (t, k) in enumerate(lines):
        im = plate(t, k); sprites.append((im, a + (0 if a == 0 and i == 0 else 0.05) + 0.16 * i, b, (W - im.width) // 2, y - 30, -1 if i % 2 else 1))
        y += im.height - 60 + 14
    if TERAPUNG:  # lencana kecil sebaris, ikut kedudukan ayat setiap babak
        ims = [fit(Image.open(BAHAN.parent / "logo" / f).convert("RGBA"), 240, 116) for f in LOGO]
        lx = (W - sum(i.width for i in ims) - 18 * (len(ims) - 1)) // 2
        for i, im in enumerate(ims):
            sprites.append((shadow(im, op=110), a + 0.35 + 0.1 * i, b, lx - 30, y - 30 + 8, 1, 4)); lx += im.width + 18
for n, (a, b, img, t, l) in enumerate(CARDS, 1):
    if TERAPUNG:
        im = float_img(img); sprites.append((im, a + 0.05, b, 255 - im.width // 2, 1340 - im.height // 2, -1, 9))
        im = float_txt(n, t, l); sprites.append((im, a + 0.17, b, 470, 1340 - im.height // 2, 1, 0)); continue
    im = card(n, img, t, l); sprites.append((im, a + 0.05, b, (W - im.width) // 2, 1170 - 30, 1))
im = button(CTA); sprites.append((im, 18.6, DUR, (W - im.width) // 2, 1300 - 30, 1))

def xpos(t, a, b, x, w, side):
    """Slide masuk (ease-out) dari sisi, keluar ke sisi bertentangan; babak akhir kekal."""
    if t < a + IN: k = 1 - max(0, (t - a) / IN); return x + side * (W - x if side > 0 else x + w) * k ** 3
    if b < DUR and t > b - OUTT: return x - side * (x + w if side > 0 else W - x) * ((t - b + OUTT) / OUTT) ** 2
    return x

def main():
    OUT.mkdir(parents=True, exist_ok=True); mp4, vtt = OUT / f"{NAME}.mp4", OUT / f"{NAME}.vtt"
    ts = lambda s: f"00:00:{s:06.3f}"; cues = []
    for a, b, lines in SCENES:
        txt = "\n".join(t for t, _ in lines)
        if a == CARDS[0][0]:
            cues += [(c, e, (txt + "\n" if n == 1 else "") + f"BAHAN {n}/4: {t}\n{' '.join(l)}") for n, (c, e, _, t, l) in enumerate(CARDS, 1)]
        else: cues.append((a, b, txt + (f"\n{CTA.capitalize()} 🛒" if b == DUR else "")))
    vtt.write_text("WEBVTT\n\n" + "\n\n".join(f"{i}\n{ts(a)} --> {ts(b)}\n{t}" for i, (a, b, t) in enumerate(cues, 1)).replace("&", "&amp;") + "\n", encoding="utf-8")
    dec = subprocess.Popen(["ffmpeg", "-v", "quiet", "-i", str(SRC), "-an", "-vf", f"setpts={SLOW}*PTS,fps={FPS},scale={W}:{H}:flags=lanczos,setsar=1",
                            "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-i", str(vtt), "-map", "0:v", "-map", "1", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
                            "-c:s", "mov_text", "-metadata:s:s:0", "language=msa", "-movflags", "+faststart", str(mp4)], stdin=subprocess.PIPE)
    last = None
    for n in range(round(DUR * FPS)):
        raw = dec.stdout.read(W * H * 3); last = raw if len(raw) == W * H * 3 else last
        t = n / FPS; fr = Image.frombytes("RGB", (W, H), last)
        for i, (im, a, b, x, y, side, *bob) in enumerate(sprites):
            if a <= t < b or (t >= a and b == DUR):
                y += round(bob[0] * math.sin(2.4 * t + i)) if bob else 0  # terapung naik turun perlahan
                fr.paste(im, (int(xpos(t, a, b, x, im.width, side)), y), im)
        enc.stdin.write(fr.tobytes())
    enc.stdin.close(); dec.stdout.close(); dec.terminate()
    if enc.wait(): sys.exit("ffmpeg gagal")
    print(mp4)

main()
