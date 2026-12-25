"""CHARMS Hydra Fresh Tinted Moisturiser: gabung video 2 (Kak Sally) + video 3 (balang) + foto kotak + slide bahan.
Guna: python3 build.py <video2> <video3> <foto_kotak> <folder_output> <folder_font_poppins>"""
import subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps
V2, V3, BOX, OUT, FD = map(Path, sys.argv[1:6])
HERE = Path(__file__).parent; OUT.mkdir(parents=True, exist_ok=True); OV = Path(tempfile.mkdtemp())
W, H = 1080, 1920
INK, RED, GOLD, CREAM, LEMON = "#1B1713", "#D6203A", "#B8924A", (255, 252, 243, 255), "#F3E45C"
def F(n, s):
    return ImageFont.truetype(str(next(FD.rglob(f"*{n}.ttf"))), s)
X, B, S = "800ExtraBold", "700Bold", "600SemiBold"
CX0, CX1 = 50, 1030  # tepi kad

def card(y0, y1):
    sh = Image.new("RGBA", (W, H)); ImageDraw.Draw(sh).rounded_rectangle((CX0, y0 + 12, CX1, y1 + 14), 48, fill=(30, 20, 10, 120))
    im = sh.filter(ImageFilter.GaussianBlur(16)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((CX0, y0, CX1, y1), 48, fill=CREAM)
    d.rounded_rectangle((CX0 + 14, y0 + 14, CX1 - 14, y1 - 14), 36, outline=GOLD, width=3)
    return im, d
def save(im, n): p = OV / f"{n}.png"; im.save(p); return p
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
    for j, t in enumerate((l1, l2)): d.text((tx, 1543 + j * 48), t, font=fit(d, t, S, 37, 570), fill=INK, anchor="lm")
    return save(im, n)
def punca(j, items):
    """Senarai punca jeragat: item masuk satu demi satu."""
    im, d = card(1150, 1650)
    d.text((W / 2, 1218), "Antara punca jeragat:", font=F(X, 50), fill=INK, anchor="mm")
    for q, t in enumerate(items[:j]):
        y = 1310 + q * 80; d.ellipse((112, y - 27, 166, y + 27), fill=RED)
        d.text((139, y), str(q + 1), font=F(X, 32), fill="white", anchor="mm")
        d.text((192, y), t, font=fit(d, t, B, 42, 780), fill=INK, anchor="lm")
    return save(im, f"p{j}")
P = ["Terdedah pada sinar UV", "Perubahan hormon, cth. hamil", "Skincare bahan berbahaya", "Kesan sampingan ubat tertentu"]
C = [  # (mula, tamat, png, teks VTT)
 (0.0, 2.6, center("hook", [("Kulit mudah", X, 76, INK), ("berjeragat?", X, 88, RED), ("Mungkin ini puncanya", S, 44, INK)]), "Kulit mudah berjeragat?\nMungkin ini puncanya")]
for j in range(4): C.append((2.6 + j * 0.9, 3.5 + j * 0.9 if j < 3 else 7.0, punca(j + 1, P), f"Antara punca jeragat:\n{j+1}. {P[j]}"))
C += [
 (7.0, 9.2, center("uv", [("Jangan skip", X, 72, INK), ("sunscreen!", X, 84, RED), ("Lindungi kulit dari UV setiap hari", S, 44, INK)]), "Jangan skip sunscreen!\nLindungi kulit dari UV setiap hari"),
 (9.2, 11.4, center("prod", [("Hydra Fresh Tinted Moisturiser", X, 60, INK), ("SPF50+ PA++++", X, 78, RED), ("Lembap + tint + lindungan UV", S, 42, INK)], tag="CHARMS"), "CHARMS Hydra Fresh Tinted Moisturiser\nSPF50+ PA++++\nLembap + tint + lindungan UV"),
 (11.4, 13.8, bahan("b1", 1, "aloe_vera.png", "Aloe Vera", "Bantu melembapkan &", "beri rasa segar pada kulit"), "BAHAN 1/3: Aloe Vera (organik)\nBantu melembapkan & beri rasa segar pada kulit"),
 (13.8, 16.2, bahan("b2", 2, "olive_oil.png", "Olive Oil", "Bantu kunci kelembapan,", "kulit terasa lembut"), "BAHAN 2/3: Olive Oil\nBantu kunci kelembapan, kulit terasa lembut"),
 (16.2, 18.6, bahan("b3", 3, "vitamin_e.png", "Vitamin E", "Antioksidan, bantu", "jaga kulit dari kekeringan"), "BAHAN 3/3: Vitamin E\nAntioksidan, bantu jaga kulit dari kekeringan"),
 (18.6, 20.8, center("box", [("Protect • Nourish • Hydrate", X, 56, INK), ("SPF50+ PA++++", X, 70, RED), ("Dermatologically Tested", S, 44, INK)], 1370, 1650), "Protect • Nourish • Hydrate\nSPF50+ PA++++\nDermatologically Tested"),
 (20.8, 23.4, center("cta", [("Nak cuba?", X, 72, INK), ("Tekan beg kuning!", X, 84, RED), ("Saiz 5g, senang bawa ke mana-mana", S, 42, INK)]), "Nak cuba? Tekan beg kuning!\nSaiz 5g, senang bawa ke mana-mana")]
TOT = 23.4
# foto kotak -> latar penuh 9:16 (luruskan EXIF, crop)
bx = ImageOps.exif_transpose(Image.open(BOX)).convert("RGB")
bg = ImageOps.fit(bx, (W, H)).filter(ImageFilter.GaussianBlur(60))
ph = bx.resize((W, round(W * bx.height / bx.width)), Image.LANCZOS); mk = Image.new("L", ph.size, 255); md = ImageDraw.Draw(mk)
for q in range(160): md.line((0, ph.height - 1 - q, W, ph.height - 1 - q), fill=int(255 * q / 160)); md.line((0, q, W, q), fill=int(255 * q / 160))
bg.paste(ph, (0, 60), mk); bg.resize((W * 2, H * 2), Image.LANCZOS).save(OV / "bx.png")
G2 = "eq=brightness=0.035:contrast=1.04:saturation=1.03"; G3 = "eq=brightness=0.02:contrast=1.05:saturation=1.04"
DL = "delogo=x=424:y=716:w=114:h=96"; SH = "unsharp=5:5:0.5"; V = f"scale={W}:{H}:flags=lanczos,setsar=1,fps=30"
# V2 dicermin balik supaya label CHARMS boleh dibaca. Segmen mula selepas 4.6s (tera air TikTok duduk di bawah kad).
fc = [f"[0:v]trim=4.6:13.8,setpts=PTS-STARTPTS,{DL},hflip,{V},{G2},{SH},format=yuv420p[a]",
      f"[1:v]split[x][y];[x]trim=5.4:14.8,setpts=PTS-STARTPTS,{DL},{V},{G3},{SH},format=yuv420p[b]",
      f"[y]trim=12.3:14.9,setpts=PTS-STARTPTS,{DL},{V},{G3},{SH},format=yuv420p[c]",
      f"[2:v]zoompan=z='1+0.07*on/66':x='iw/2-iw/zoom/2':y='ih*0.4-ih*0.4/zoom':d=1:s={W}x{H}:fps=30,trim=duration=2.2,eq=brightness=0.04,setsar=1,format=yuv420p[k]",
      "[a][b][k][c]concat=n=4:v=1:a=0[v0]"]
inp = ["-i", V2, "-i", V3, "-loop", "1", "-framerate", "30", "-t", "2.2", "-i", OV / "bx.png"]; last = "v0"
for q, (a, b, p, _) in enumerate(C):
    inp += ["-framerate", "30", "-i", p]; L = b - a
    anim = not p.name.startswith("p") or p.name in ("p1.png", "prod.png")
    fade = f",fade=in:st=0:d=0.2:alpha=1" if anim else ""
    y = f"'if(lt(t,{a}+0.3),70*pow(1-(t-{a})/0.3,2),0)'" if anim else "0"
    fc.append(f"[{q+3}:v]format=rgba,loop=-1:1,trim=duration={L:.3f}{fade},setpts=PTS+{a}/TB[o{q}];[{last}][o{q}]overlay=0:{y}:eof_action=pass:enable='gte(t,{a})*lt(t,{b})'[w{q}]"); last = f"w{q}"
fc.append(f"[{last}]format=yuv420p[v]")
# Muzik asal video 2, disambung pada titik ulangan (8.22s) supaya tak terputus
fc.append(f"[0:a]asplit[m][n];[m]atrim=0:13.6,asetpts=PTS-STARTPTS[m1];[n]atrim=5.33:15,asetpts=PTS-STARTPTS,apad[n1];[m1][n1]acrossfade=d=0.05,atrim=0:{TOT},afade=out:st={TOT-1}:d=1[au]")
N = "CHARMS_Tinted_Moisturiser_jeragat_bahan"; mp4 = OUT / f"{N}.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, inp), "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[au]", "-t", str(TOT),
  "-c:v", "libx264", "-crf", "19", "-preset", "faster", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(mp4)], check=True)
ts = lambda s: f"00:00:{s:06.3f}"
(OUT / f"{N}.vtt").write_text("WEBVTT\n\n" + "\n".join(f"{i}\n{ts(a)} --> {ts(b)}\n{t}\n" for i, (a, b, _, t) in enumerate(C, 1)), encoding="utf-8")
print(mp4)
