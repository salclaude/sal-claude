"""Bina video CHARMS Hydrating BB Cushion: gabung video 1 + 2, teks gaya video 3,
slide bahan-bahan, dan fail VTT.  Guna: python3 build.py <video1> <video2> <folder_output> <folder_font>"""
import subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

V1, V2, OUT, FONTS = map(Path, sys.argv[1:5])
FLOAT = len(sys.argv) > 5 and sys.argv[5] == "terapung"  # teks bahan terapung, tanpa kad putih
OUT.mkdir(parents=True, exist_ok=True)
OV = OUT / "overlay"; OV.mkdir(exist_ok=True)
W, H = 1080, 1920
BOLD = str(FONTS / "Poppins-Bold.ttf"); XBOLD = str(FONTS / "Poppins-ExtraBold.ttf")
RED, WHITE, BROWN, PINK, GOLD = "#E8263C", "#FFFFFF", "#4A2E2A", "#F4B6C8", "#B8924A"
D1 = 11.4  # tempoh video 1; video 2 = 8.0 s
import os
# ---- Warna: WARNA=hitam-gold -> tulisan hitam + aksen emas; lalai: putih + merah (gaya video 3) ----
if os.environ.get("WARNA") == "hitam-gold":
    PRI, PRI_ST, ACC, ACC_ST, GLOW, STAR = "#111111", WHITE, "#9E7320", WHITE, (255, 255, 255, 235), "#D4A84B"
elif os.environ.get("WARNA") == "hitam-merah":
    PRI, PRI_ST, ACC, ACC_ST, GLOW, STAR = "#111111", WHITE, RED, WHITE, (255, 255, 255, 235), RED
elif os.environ.get("WARNA") == "hitam-putih":
    PRI, PRI_ST, ACC, ACC_ST, GLOW, STAR = "#111111", WHITE, WHITE, "#111111", (255, 255, 255, 235), WHITE
else:
    PRI, PRI_ST, ACC, ACC_ST, GLOW, STAR = WHITE, None, RED, WHITE, (0, 0, 0, 200), "#FFC83D"
# ---- 6 hook (babak 0-3.4 s), pilih dengan HOOK=1..6 ----
HOOKS = {
    1: (["Foundation cepat pecah", "& nampak kering? \u2753"], ["Save video ni untuk refer nanti!"]),
    2: (["Umur 30-an, makeup makin", "susah nampak smooth?"], ["Mungkin kulit perlukan hidrasi"]),
    3: (["Siap solek pagi", "dalam masa singkat?"], ["Satu cushion je cukup"]),
    4: (["Apa beza BB Cushion dengan", "foundation biasa?"], ["Jom kenal satu-satu"]),
    5: (["BB Cushion dengan", "8X Hyaluronic Acids?"], ["Save video ni untuk refer nanti!"]),
    6: (["Light Me Up atau", "Warm Me Up?"], ["Shade mana sesuai untuk anda?"]),
}
HOOK = int(os.environ.get("HOOK", "1"))

# ---- Babak teks atas (gaya video 3: putih tebal + baris merah) ----
# (mula, tamat, [baris putih], [baris merah])
TOP = [
    (0.0, 3.4, *HOOKS[HOOK]),
    (3.4, 5.6, ["Kenalkan CHARMS Hydrating", "BB Cushion Foundation"], ["Ringan • Lembap • SPF30"]),
    # Babak shade ikut video rujukan (video 3)
    (5.6, 7.2, ["BB Cushion kita ada 2 shades", "★ Light Me Up", "★ Warm Me Up"], []),
    (7.2, 9.3, ["This one shade Light Me Up", "Untuk skin tone:"], ["Cerah ke cerah sederhana/", "kuning langsat"]),
    (9.3, D1, ["This one shade Warm Me Up", "Untuk skin tone:"], ["Medium/ natural tone/", "sawo matang"]),
    (D1, D1 + 6.0, ["Apa bahan dalam", "BB Cushion ni?"], ["Jom tengok satu-satu \U0001F447"]),
    (D1 + 6.0, D1 + 8.0, ["Dah tahu shade mana sesuai?"], ["Tekan beg kuning", "sebelum sold out! \U0001F6D2"]),
]
# ---- Slide bahan-bahan (atas video 2, tutup teks 'NEW ARRIVALS 3 March') ----
SLIDES = [
    (D1 + 0.0, D1 + 2.0, "BAHAN 1/3", "8X Hyaluronic Acids", "Bantu kulit terasa lembap & selesa"),
    (D1 + 2.0, D1 + 4.0, "BAHAN 2/3", "Niacinamide", "Bantu kulit nampak lebih sekata"),
    (D1 + 4.0, D1 + 6.0, "BAHAN 3/3", "D-Panthenol", "Pro-Vitamin B5, bantu kulit rasa lembut"),
    (D1 + 6.0, D1 + 8.0, "CHARMS", "Hydrating BB Cushion", "SPF30 • Halal • Dermatologist Tested"),
]

def strip_emoji(s):  # Poppins tiada emoji/bintang: bintang dilukis sendiri, emoji dibuang dari video (kekal dalam VTT)
    return "".join(c for c in s if ord(c) < 0x2000 or c in "•").strip()

def star(d, cx, cy, r, fill):
    import math
    pts = [(cx + (r if i % 2 == 0 else r * .45) * math.sin(i * math.pi / 5),
            cy - (r if i % 2 == 0 else r * .45) * math.cos(i * math.pi / 5)) for i in range(10)]
    d.polygon(pts, fill=fill, outline="#C98A00")

def top_png(i, white, red):
    img = Image.new("RGBA", (W, H)); shadow = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(img); ds = ImageDraw.Draw(shadow)
    fw, fr = ImageFont.truetype(BOLD, 62), ImageFont.truetype(BOLD, 58)
    y = 230
    pst = 5 if PRI_ST else 0
    for txt, f, col, stroke, scol in [(t, fw, PRI, pst, PRI_ST) for t in white] + [(t, fr, ACC, 4, ACC_ST) for t in red]:
        has_star = txt.startswith("★"); txt = strip_emoji(txt)
        tw = d.textlength(txt, font=f) + (60 if has_star else 0)
        x = (W - tw) / 2 + (60 if has_star else 0)
        ds.text((x + 3, y + 4), txt, font=f, fill=GLOW, stroke_width=stroke + 3, stroke_fill=GLOW)
        d.text((x, y), txt, font=f, fill=col, stroke_width=stroke, stroke_fill=scol)
        if has_star: star(d, x - 34, y + 36, 24, STAR)
        y += f.size + 22
    out = Image.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(6)), img)
    p = OV / f"top{i}.png"; out.save(p); return p

CW, CH = 1010, 480
def base_png():
    img = Image.new("RGBA", (CW + 40, CH + 40)); sh = Image.new("RGBA", img.size)
    if FLOAT: p = OV / "card_base.png"; img.save(p); return p  # lutsinar: tiada kad
    ImageDraw.Draw(sh).rounded_rectangle((26, 30, CW + 20, CH + 24), 46, fill=(60, 30, 30, 110))
    img = Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)), img)
    ImageDraw.Draw(img).rounded_rectangle((20, 20, CW + 20, CH + 20), 44, fill=(255, 247, 249, 250), outline=PINK, width=6)
    p = OV / "card_base.png"; img.save(p); return p

def float_png(i, tag, title, sub):
    cw = CW
    img = Image.new("RGBA", (cw + 40, CH + 40)); sh = Image.new("RGBA", img.size)
    d, ds = ImageDraw.Draw(img), ImageDraw.Draw(sh); cx = (cw + 40) / 2
    ft, fT, fs = ImageFont.truetype(XBOLD, 42), ImageFont.truetype(XBOLD, 92), ImageFont.truetype(BOLD, 46)
    size = 92
    while d.textlength(title, font=fT) > cw - 40: size -= 4; fT = ImageFont.truetype(XBOLD, size)
    lines, cur = [], ""
    for w in sub.split():
        if d.textlength((cur + " " + w).strip(), font=fs) > cw - 20: lines.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    lines.append(cur)
    pst = 5 if PRI_ST else 0
    items = [(tag, ft, ACC, 4, ACC_ST, 80), (title, fT, PRI, pst, PRI_ST, 190)] + \
            [(ln, fs, ACC, 4, ACC_ST, 300 + k * 68) for k, ln in enumerate(lines)]
    for txt, f, col, st, scol, y in items:
        ds.text((cx + 3, y + 5), txt, font=f, fill=GLOW, anchor="mm", stroke_width=st + 4, stroke_fill=GLOW)
        d.text((cx, y), txt, font=f, fill=col, anchor="mm", stroke_width=st, stroke_fill=scol)
    out = Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(7)), img)
    p = OV / f"card{i}.png"; out.save(p); return p

def card_png(i, tag, title, sub):
    if FLOAT: return float_png(i, tag, title, sub)
    cw, ch = CW, CH
    img = Image.new("RGBA", (cw + 40, ch + 40)); d = ImageDraw.Draw(img)
    cx = (cw + 40) / 2
    ft, fT, fs = ImageFont.truetype(XBOLD, 34), ImageFont.truetype(XBOLD, 76), ImageFont.truetype(BOLD, 40)
    pw = d.textlength(tag, font=ft) + 64
    d.rounded_rectangle((cx - pw / 2, 70, cx + pw / 2, 132), 31, fill=RED)
    d.text((cx, 101), tag, font=ft, fill=WHITE, anchor="mm")
    size = 76
    while d.textlength(title, font=fT) > cw - 80: size -= 4; fT = ImageFont.truetype(XBOLD, size)
    d.text((cx, 235), title, font=fT, fill=BROWN, anchor="mm")
    d.line((cx - 90, 305, cx + 90, 305), fill=GOLD, width=5)
    lines, cur = [], ""
    for w in sub.split():
        if d.textlength((cur + " " + w).strip(), font=fs) > cw - 120: lines.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    lines.append(cur)
    for k, ln in enumerate(lines): d.text((cx, 365 + k * 54), ln, font=fs, fill=BROWN, anchor="mm")
    p = OV / f"card{i}.png"; img.save(p); return p

def mask_png():
    m = Image.new("L", (W, 1000), 255); d = ImageDraw.Draw(m)
    for y in range(860, 1000): d.line((0, y, W, y), fill=int(255 * (1000 - y) / 140))
    p = OV / "mask.png"; m.save(p); return p

tops = [(top_png(i, w, r), a, b) for i, (a, b, w, r) in enumerate(TOP)]
base = base_png()
cards = [(card_png(i, *s[2:]), s[0], s[1]) for i, s in enumerate(SLIDES)]

# ---- ffmpeg: skala, gabung, tindih overlay ----
inputs = ["-i", str(V1), "-i", str(V2)]
inputs += ["-loop", "1", "-t", "19.4", "-i", str(base)]
for p, _, _ in tops + cards: inputs += ["-loop", "1", "-t", "19.4", "-i", str(p)]
inputs += ["-loop", "1", "-t", "19.4", "-i", str(mask_png())]
MASK = 3 + len(tops) + len(cards)  # indeks input topeng gradient
fc = [f"[0:v]scale={W}:{H},setsar=1,fps=30,format=yuv420p[a]",
      # Video 2: buang tulisan 'NEW ARRIVALS 3 March' -> ambil bahagian atas bersih (y<445),
      # bahagian bawah diisi pantulan kabur footage yang sama (tiada tulisan langsung)
      f"[1:v]fps=30,tpad=stop_mode=clone:stop_duration=0.5,trim=duration=8.0,crop=480:445:0:0,scale={W}:1000:flags=lanczos,setsar=1,split[b1][b2]",
      f"[b2]split[b4][b5];[b5]vflip,crop={W}:{H - 1000}:0:0[b6];[b4][b6]vstack,boxblur=28:2,eq=brightness=0.03[bg]",
      f"[{MASK}:v]format=gray[mk];[b1][mk]alphamerge[b7]",
      "[bg][b7]overlay=0:0:shortest=1,format=yuv420p[b]",
      "[0:a]aresample=44100,aformat=channel_layouts=stereo[aa]",
      "[1:a]aresample=44100,aformat=channel_layouts=stereo,volume=2.2[ba]",
      "[a][aa][b][ba]concat=n=2:v=1:a=1[v0][aout]"]
last = "v0"
BX, BY = (W - CW - 40) // 2, 1060
fc.append(f"[{last}][2:v]overlay={BX}:{BY}:enable='gte(t,{D1})'[vb]"); last = "vb"
for k, (p, a, b) in enumerate(tops):
    n = 3 + k
    fc.append(f"[{n}:v]format=rgba,fade=in:st={a}:d=0.25:alpha=1[t{k}]")
    fc.append(f"[{last}][t{k}]overlay=0:0:enable='between(t,{a},{b - 0.001})'[v{k + 1}]"); last = f"v{k + 1}"
for k, (p, a, b) in enumerate(cards):
    n = 3 + len(tops) + k
    fc.append(f"[{n}:v]format=rgba,fade=in:st={a}:d=0.3:alpha=1[s{k}]")
    xexpr = f"if(lt(t-{a},0.3),{BX}+90*(1-(t-{a})/0.3),{BX})"  # slide masuk dari kanan dalam kad
    fc.append(f"[{last}][s{k}]overlay=x='{xexpr}':y={BY}:enable='between(t,{a},{b - 0.001})'[c{k}]"); last = f"c{k}"
fc.append(f"[{last}]format=yuv420p[vout]")
NAME = os.environ.get("NAMA") or ("CHARMS_BB_Cushion_terapung" if FLOAT else "CHARMS_BB_Cushion_gabung")
final = OUT / (NAME + ".mp4")
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "[aout]",
                "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-c:a", "aac", "-b:a", "160k",
                "-movflags", "+faststart", "-shortest", str(final)], check=True)

# ---- VTT ----
def ts(s): return f"{int(s // 3600):02d}:{int(s % 3600 // 60):02d}:{s % 60:06.3f}"
cues = []
for a, b, w, r in TOP[:5]: cues.append((a, b, "\n".join(w + r)))
for a, b, tag, title, sub in SLIDES[:3]: cues.append((a, b, f"{tag}: {title}\n{sub}"))
a, b, w, r = TOP[6]; cues.append((a, b, "\n".join(w + r) + "\nSPF30 • Halal • Dermatologist Tested"))
vtt = "WEBVTT\n\n" + "\n\n".join(f"{i + 1}\n{ts(a)} --> {ts(b)}\n{t}" for i, (a, b, t) in enumerate(cues)) + "\n"
(OUT / (NAME + ".vtt")).write_text(vtt, encoding="utf-8")
print(final)
