"""CHARMS Hydra Fresh Tinted Moisturiser: gabung video 2 (Kak Sally) + video 3 (balang) + foto kotak + slide bahan.
Bersihkan tera air dahulu: bersih.py. Guna: python3 build.py <video2> <video3> <foto_kotak> <video_3_saiz> <folder_output> <folder_font_poppins>"""
import os, shutil, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps
V2, V3, BOX, V4, OUT, FD = map(Path, sys.argv[1:7])
HERE = Path(__file__).parent; OUT.mkdir(parents=True, exist_ok=True); OV = Path(tempfile.mkdtemp())
W, H = 1080, 1920
INK, RED, GOLD = "#1B1713", "#D6203A", "#B8924A"
def F(n, s):
    return ImageFont.truetype(str(next(FD.rglob(f"*{n}.ttf"))), s)
X, B, S = "800ExtraBold", "700Bold", "600SemiBold"

class Terapung:
    """Teks terapung: garis tepi putih + cahaya putih lembut di belakang (tiada kad)."""
    def __init__(self, im): self.d = ImageDraw.Draw(im); self.g = Image.new("L", (W, H)); self.gd = ImageDraw.Draw(self.g)
    def __getattr__(self, k): return getattr(self.d, k)
    def text(self, xy, t, font, fill, anchor):
        if fill == "white": return self.d.text(xy, t, font=font, fill=fill, anchor=anchor)
        st = max(5, round(font.size * 0.11))
        self.gd.text(xy, t, font=font, fill=255, anchor=anchor, stroke_width=st + 8, stroke_fill=255)
        self.d.text(xy, t, font=font, fill=fill, anchor=anchor, stroke_width=st, stroke_fill="white")
def card(y0, y1):
    im = Image.new("RGBA", (W, H)); d = Terapung(im); im.info["t"] = d; return im, d
def save(im, n):
    g = im.info["t"].g.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.8))
    bg = Image.new("RGBA", (W, H), (255, 255, 255, 0)); bg.putalpha(g)
    if n == "box": ImageDraw.Draw(g).rectangle((440, 1338, 860, 1392), fill=255); bg.putalpha(g.filter(ImageFilter.GaussianBlur(5)))
    p = OV / f"{n}.png"; Image.alpha_composite(bg, im).save(p); return p
def fit(d, t, n, s, w):
    while d.textlength(t, font=F(n, s)) > w: s -= 2
    return F(n, s)
def pill(d, x, y, t, s=32):
    f = F(X, s); w = d.textlength(t, font=f) + 48
    d.rounded_rectangle((x, y, x + w, y + s + 24), (s + 24) // 2, fill=RED)
    d.text((x + w / 2, y + (s + 24) / 2), t, font=f, fill="white", anchor="mm"); return w
def center(n, rows, y0=1290, y1=1650, tag=None):
    im, d = card(y0, y1); hs = [(F(k, s).size if 0 else s) * 1.28 for _, k, s, _ in rows]
    tot = sum(hs) + (76 if tag else 0); y = (y0 + y1 - tot) / 2
    if tag:
        w = d.textlength(tag, font=F(X, 32)) + 48; pill(d, (W - w) / 2, y - 2, tag); y += 76
    for (t, k, s, c), h in zip(rows, hs):
        d.text((W / 2, y + h / 2), t, font=fit(d, t, k, s, 900), fill=c, anchor="mm"); y += h
    return save(im, n)
def bahan(n, k, img, title, l1, l2):
    im, d = card(1290, 1650); r = 280; ss = 2
    ph = ImageOps.fit(Image.open(HERE / "bahan" / img).convert("RGB"), (r, r), Image.LANCZOS)
    m = Image.new("L", (r * ss, r * ss)); ImageDraw.Draw(m).ellipse((0, 0, r * ss - 1, r * ss - 1), fill=255); m = m.resize((r, r))
    x, y = 90, 1330; d.ellipse((x - 7, y - 7, x + r + 7, y + r + 7), fill=GOLD); im.paste(ph, (x, y), m)
    tx = 415; pill(d, tx, 1345, f"BAHAN {k}/3", 28)
    d.text((tx, 1457), title, font=fit(d, title, X, 64, 570), fill=INK, anchor="lm")
    d.line((tx, 1504, tx + 130, 1504), fill=GOLD, width=5)
    for j, t in enumerate((l1, l2)): d.text((tx, 1543 + j * 48), t, font=fit(d, t, B, 40, 590), fill=INK, anchor="lm")
    return save(im, n)
def punca(j, items):
    """Senarai punca jeragat: item masuk satu demi satu."""
    im, d = card(1150, 1650)
    d.text((W / 2, 1218), TAJUK, font=F(X, 58), fill=INK, anchor="mm")
    for q, t in enumerate(items[:j]):
        y = 1310 + q * 80; d.ellipse((112, y - 27, 166, y + 27), fill=RED)
        d.text((139, y), str(q + 1), font=F(X, 32), fill="white", anchor="mm")
        d.text((192, y), t, font=fit(d, t, X, 46, 800), fill=INK, anchor="lm")
    return save(im, f"p{j}")
# HOOK=0 (jeragat, asal) atau 1-5 (hidrasi): (hook), tajuk senarai, 4 isi, (ayat penutup senarai)
HOOKS = [
 (("Kulit mudah", "berjeragat?", "Mungkin ini puncanya"), "Antara punca jeragat:",
  ["Terdedah pada sinar UV", "Perubahan hormon, cth. hamil", "Skincare bahan berbahaya", "Kesan sampingan ubat tertentu"],
  ("Jangan skip", "sunscreen!", "Lindungi kulit dari UV setiap hari")),
 (("Muka berminyak", "tapi rasa kering?", "Mungkin kulit tengah dahaga"), "Tanda kulit dahaga:",
  ["Rasa tegang lepas cuci muka", "Kulit nampak kusam", "Makeup cepat pecah", "Berminyak tapi rasa kering"],
  ("Kulit perlukan", "hidrasi!", "Lembapkan muka setiap pagi")),
 (("Kenapa makeup", "cepat pecah?", "Cuba semak hidrasi kulit dulu"), "Sebelum makeup, buat ni:",
  ["Cuci muka dengan lembut", "Lembapkan kulit", "Pakai sunscreen", "Tunggu sampai menyerap"],
  ("Kulit lembap,", "makeup lebih kemas!", "Mulakan dengan base yang betul")),
 (("Sehari suntuk", "dalam aircond?", "Kulit pun boleh rasa dahaga"), "Kulit cepat kering sebab:",
  ["Lama dalam bilik aircond", "Cuci muka terlalu kerap", "Basuh muka guna air panas", "Selalu skip moisturiser"],
  ("Jangan skip", "moisturiser!", "Bantu kulit terasa lembap & selesa")),
 (("Malas pakai", "banyak lapis?", "Yang ni 3 dalam 1"), "Dalam satu sapuan:",
  ["Melembapkan kulit", "Tint nampak semula jadi", "Lindungan SPF50+ PA++++", "Siap dalam masa singkat"],
  ("Ringkaskan", "rutin pagi!", "Satu balang je untuk mula hari")),
 (("Hydra Fresh", "ni apa sebenarnya?", "Save video ni untuk rujukan"), "Kenali Hydra Fresh:",
  ["Moisturiser + tint", "SPF50+ PA++++", "Organic Aloe Vera", "Olive Oil & Vitamin E"],
  ("Protect, nourish", "& hydrate!", "Jom tengok bahan satu-satu")),
 # Visible light = ilmu umum sahaja; produk hanya didakwa SPF50+ PA++++ (UV) seperti pada kotak
 (("Sinar UV je ke", "yang gelapkan kulit?", "Visible light pun beri kesan"), "Kenali cahaya matahari:",
  ["UVA: kesan penuaan kulit", "UVB: kulit merah & terbakar", "Visible light: boleh gelapkan kulit", "UV masih ada walau mendung"],
  ("Lindungi kulit", "dari sinaran UV!", "SPF50+ PA++++ setiap hari")),
]
HK, TAJUK, P, MID = HOOKS[int(os.environ.get("HOOK", "0"))]
tiga = lambda n, t, a, b: center(n, [(t[0], X, a, INK), (t[1], X, b, RED), (t[2], B, 48, INK)])
C = [(0.0, 2.6, tiga("hook", HK, 76, 88), f"{HK[0]} {HK[1]}\n{HK[2]}")]  # (mula, tamat, png, teks VTT)
for j in range(4): C.append((2.6 + j * 0.9, 3.5 + j * 0.9 if j < 3 else 7.0, punca(j + 1, P), f"{TAJUK}\n{j+1}. {P[j]}"))
C += [
 (7.0, 9.2, tiga("uv", MID, 72, 84), f"{MID[0]} {MID[1]}\n{MID[2]}"),
 (9.2, 11.4, center("prod", [("Hydra Fresh Tinted Moisturiser", X, 60, INK), ("SPF50+ PA++++", X, 78, RED), ("Lembap + tint + lindungan UV", B, 46, INK)], tag="CHARMS"), "CHARMS Hydra Fresh Tinted Moisturiser\nSPF50+ PA++++\nLembap + tint + lindungan UV"),
 (11.4, 13.8, bahan("b1", 1, "aloe_vera.png", "Aloe Vera", "Bantu melembapkan &", "beri rasa segar pada kulit"), "BAHAN 1/3: Aloe Vera (organik)\nBantu melembapkan & beri rasa segar pada kulit"),
 (13.8, 16.2, bahan("b2", 2, "olive_oil.png", "Olive Oil", "Bantu kunci kelembapan,", "kulit terasa lembut"), "BAHAN 2/3: Olive Oil\nBantu kunci kelembapan, kulit terasa lembut"),
 (16.2, 18.6, bahan("b3", 3, "vitamin_e.png", "Vitamin E", "Antioksidan, bantu", "jaga kulit dari kekeringan"), "BAHAN 3/3: Vitamin E\nAntioksidan, bantu jaga kulit dari kekeringan"),
 (18.6, 20.8, center("box", [("Protect • Nourish • Hydrate", X, 56, INK), ("SPF50+ PA++++", X, 70, RED), ("Dermatologically Tested", B, 48, INK)], 1229, 1650), "Protect • Nourish • Hydrate\nSPF50+ PA++++\nDermatologically Tested"),
 (20.8, 23.4, center("saiz", [("Ada 3 saiz", X, 100, INK), ("Boleh pilih!", X, 92, RED)], 140, 440), "Ada 3 saiz\nBoleh pilih!"),
 (23.4, 26.0, center("cta", [("Nak cuba?", X, 72, INK), ("Tekan beg kuning!", X, 84, RED), ("Yang saya pegang: saiz 30g", B, 46, INK)]), "Nak cuba? Tekan beg kuning!\nYang saya pegang: saiz 30g")]
TOT = 26.0
# foto kotak -> latar penuh 9:16 (luruskan EXIF, crop)
bx = ImageOps.exif_transpose(Image.open(BOX)).convert("RGB")
ph = bx.resize((W, round(W * bx.height / bx.width)), Image.LANCZOS); mk = Image.new("L", ph.size, 255); md = ImageDraw.Draw(mk)
for q in range(160): md.line((0, ph.height - 1 - q, W, ph.height - 1 - q), fill=int(255 * q / 160)); md.line((0, q, W, q), fill=int(255 * q / 160))
bg = ph.crop((0, 0, W, 90)).filter(ImageFilter.GaussianBlur(30)).resize((W, H))  # sambung latar gelap asal ke atas
bg.paste(ph, (0, 434), mk)  # tulisan '5 G' pada kotak sampel duduk di belakang teks (produk dijual 30g)
bg.resize((W * 2, H * 2), Image.LANCZOS).save(OV / "bx.png")
G2 = "eq=brightness=0.035:contrast=1.04:saturation=1.03"; G3 = "eq=brightness=0.02:contrast=1.05:saturation=1.04"

SH = "unsharp=5:5:0.5"; V = f"scale={W}:{H}:flags=lanczos,setsar=1,fps=30"
# V2 dicermin balik supaya label CHARMS boleh dibaca. Segmen mula selepas 4.6s (tera air TikTok duduk di bawah kad).
fc = [f"[0:v]trim=4.6:13.8,setpts=PTS-STARTPTS,hflip,{V},{G2},{SH},format=yuv420p[a]",
      f"[1:v]split[x][y];[x]trim=5.4:14.8,setpts=PTS-STARTPTS,{V},{G3},{SH},format=yuv420p[b]",
      f"[y]trim=12.3:14.9,setpts=PTS-STARTPTS,{V},{G3},{SH},format=yuv420p[c]",
      f"[2:v]zoompan=z='1+0.07*on/66':x='iw/2-iw/zoom/2':y='ih*0.71-ih*0.71/zoom':d=1:s={W}x{H}:fps=30,trim=duration=2.2,eq=brightness=0.04,setsar=1,format=yuv420p[k]",
      f"[3:v]trim=2.6:5.3,setpts=PTS-STARTPTS,fps=30,scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},setsar=1,{SH},trim=duration=2.6,format=yuv420p[z]",
      "[a][b][k][z][c]concat=n=5:v=1:a=0[v0]"]
inp = ["-i", V2, "-i", V3, "-loop", "1", "-framerate", "30", "-t", "2.2", "-i", OV / "bx.png", "-i", V4, "-i", os.environ.get("MUZIK", V2)]; last = "v0"  # MUZIK=<fail> jika klip pembukaan ditukar
for q, (a, b, p, _) in enumerate(C):
    inp += ["-framerate", "30", "-i", p]; L = b - a
    anim = not p.name.startswith("p") or p.name in ("p1.png", "prod.png")
    fade = f",fade=in:st=0:d=0.2:alpha=1" if anim else ""
    y = f"'if(lt(t,{a}+0.3),70*pow(1-(t-{a})/0.3,2),0)'" if anim else "0"
    fc.append(f"[{q+5}:v]format=rgba,loop=-1:1,trim=duration={L:.3f}{fade},setpts=PTS+{a}/TB[o{q}];[{last}][o{q}]overlay=0:{y}:eof_action=pass:enable='gte(t,{a})*lt(t,{b})'[w{q}]"); last = f"w{q}"
fc.append(f"[{last}]format=yuv420p[v]")
# Muzik asal video 2, disambung pada titik ulangan (8.199s) supaya tak terputus
fc.append(f"[4:a]aresample=44100,aloop=loop=2:size=361590:start=198450,atrim=0:{TOT},afade=out:st={TOT-1}:d=1[au]")
N = os.environ.get("NAMA", "CHARMS_Tinted_Moisturiser_jeragat_bahan"); mp4 = OUT / f"{N}.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, inp), "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[au]", "-t", str(TOT),
  "-c:v", "libx264", "-crf", "23", "-preset", "faster", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(mp4)], check=True)
if os.environ.get("BUNYI") != "1":  # lalai: senyap (Kak Sally masukkan muzik/suara sendiri)
    t = OV / "senyap.mp4"; subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp4), "-map", "0:v", "-c", "copy", "-an", "-movflags", "+faststart", str(t)], check=True); shutil.move(t, mp4)
ts = lambda s: f"00:00:{s:06.3f}"
(OUT / f"{N}.vtt").write_text("WEBVTT\n\n" + "\n".join(f"{i}\n{ts(a)} --> {ts(b)}\n{t}\n" for i, (a, b, _, t) in enumerate(C, 1)), encoding="utf-8")
print(mp4)
