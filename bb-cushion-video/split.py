"""Draf 2 video ~15 s berasingan (senyap, tulisan hitam + merah):
  A = shade (video 1 + slide shade kecil + CTA swatch)
  B = bahan-bahan (pembuka video 1 + 3 bahan atas video 2 + slide ringkasan)
Guna: python3 split.py <video1> <video2> <folder_output> <folder_font>"""
import math, os, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

V1, V2, OUT, FONTS = map(Path, sys.argv[1:5])
OV = OUT / "overlay_split"; OV.mkdir(parents=True, exist_ok=True)
W, H = 1080, 1920
F = lambda name, size: ImageFont.truetype(str(FONTS / f"Poppins-{name}.ttf"), size)
BLACK, WHITE, RED, GOLDL = "#111111", "#FFFFFF", "#E8263C", "#E2B867"
GLOW = (255, 255, 255, 235)
# Warna aksen: WARNA=hitam-merah (lalai) atau hitam-putih
PUTIH = os.environ.get("WARNA") == "hitam-putih"
ACC, ACC_ST = (WHITE, BLACK) if PUTIH else (RED, WHITE)
# Hook: HOOK="baris1|baris2" dan HOOK_ACC="baris merah/putih"; ONLY=A atau B; NAMA=nama fail
ONLY = os.environ.get("ONLY")
HOOK = os.environ["HOOK"].split("|") if os.environ.get("HOOK") else None
HOOK_ACC = [os.environ["HOOK_ACC"]] if os.environ.get("HOOK_ACC") else None
SHADES = [("LIGHT ME UP", "#E5C7AB"), ("WARM ME UP", "#CCA884")]

def save(img, name): p = OV / name; img.save(p); return p

def star(d, cx, cy, r):
    pts = [(cx + (r if i % 2 == 0 else r * .45) * math.sin(i * math.pi / 5),
            cy - (r if i % 2 == 0 else r * .45) * math.cos(i * math.pi / 5)) for i in range(10)]
    d.polygon(pts, fill=ACC, outline=ACC_ST)

def top_png(name, main, accent, y=230):
    """Teks atas gaya video 3: hitam bergaris putih + baris merah bergaris putih."""
    img, sh = Image.new("RGBA", (W, H)), Image.new("RGBA", (W, H)); d, ds = ImageDraw.Draw(img), ImageDraw.Draw(sh)
    for txt, f, col in [(t, F("Bold", 62), BLACK) for t in main] + [(t, F("Bold", 58), ACC) for t in accent]:
        st = txt.startswith("★"); txt = txt.lstrip("★ ")
        tw = d.textlength(txt, font=f) + (60 if st else 0); x = (W - tw) / 2 + (60 if st else 0)
        ds.text((x + 3, y + 4), txt, font=f, fill=GLOW, stroke_width=8, stroke_fill=GLOW)
        main_line = f.size == 62
        d.text((x, y), txt, font=f, fill=col, stroke_width=5 if main_line else 4, stroke_fill=WHITE if main_line else ACC_ST)
        if st: star(d, x - 34, y + 36, 24)
        y += f.size + 22
    return save(Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)), img), name)

def float_png(name, tag, title, sub):
    """Teks bahan terapung (tanpa kad) untuk bahagian bawah video 2."""
    cw, ch = 1050, 520
    img, sh = Image.new("RGBA", (cw, ch)), Image.new("RGBA", (cw, ch)); d, ds = ImageDraw.Draw(img), ImageDraw.Draw(sh)
    fT, size = F("ExtraBold", 92), 92
    while d.textlength(title, font=fT) > cw - 40: size -= 4; fT = F("ExtraBold", size)
    for txt, f, col, y in [(tag, F("ExtraBold", 42), ACC, 80), (title, fT, BLACK, 190), (sub, F("Bold", 46), ACC, 300)]:
        ds.text((cw / 2 + 3, y + 5), txt, font=f, fill=GLOW, anchor="mm", stroke_width=9, stroke_fill=GLOW)
        d.text((cw / 2, y), txt, font=f, fill=col, anchor="mm", stroke_width=5 if y == 190 else 4, stroke_fill=WHITE if y == 190 else ACC_ST)
    return save(Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(7)), img), name)

def brown_bg(w, h, cy=None):
    img = Image.new("RGB", (w, h)); px = img.load(); cy = h / 2 if cy is None else cy
    for y in range(0, h, 2):
        for x in range(0, w, 2):
            t = max(0.0, 1 - math.hypot((x - w / 2) / (w * .65), (y - cy) / (h * .47)))
            c = tuple(int(a + (b - a) * t) for a, b in zip((0x1E, 0x15, 0x0F), (0x62, 0x4C, 0x2C)))
            for dx in (0, 1):
                for dy in (0, 1):
                    if x + dx < w and y + dy < h: px[x + dx, y + dy] = c
    return img

def gold_pill(img, text, cx, y, size=48):
    d = ImageDraw.Draw(img); fi = F("ExtraBoldItalic", size); ph = int(size * 2)
    pw = d.textlength(text, font=fi) + size * 1.6
    pill = Image.new("RGBA", (int(pw), ph)); pd = ImageDraw.Draw(pill)
    for yy in range(ph):
        k = yy / (ph - 1); pd.line((0, yy, pw, yy), fill=tuple(int(a + (b - a) * k) for a, b in zip((0xF6, 0xDC, 0x9C), (0xC8, 0x95, 0x48))))
    m = Image.new("L", pill.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, pw - 1, ph - 1), size // 2, fill=255)
    img.paste(pill, (int(cx - pw / 2), y), m)
    d.text((cx, y + ph / 2), text, font=fi, fill="#1E140B", anchor="mm")

def shade_card(k):
    """Slide shade KECIL (kad) untuk ditindih atas video 1."""
    cw, ch = 520, 600
    card = brown_bg(cw, ch).convert("RGBA")
    m = Image.new("L", (cw, ch), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, cw - 1, ch - 1), 40, fill=255)
    out = Image.new("RGBA", (cw + 40, ch + 40)); sh = Image.new("RGBA", out.size)
    ImageDraw.Draw(sh).rounded_rectangle((24, 30, cw + 16, ch + 26), 42, fill=(0, 0, 0, 120))
    out = Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)), out)
    out.paste(card, (20, 20), m); d = ImageDraw.Draw(out)
    d.rounded_rectangle((20, 20, cw + 19, ch + 19), 40, outline="#CFA776", width=5)
    cx = (cw + 40) / 2; name, col = SHADES[k]
    gold_pill(out, f"SHADE {k + 1}/2", cx, 52, 30)
    r = 160; cy = 315
    d.ellipse((cx - r - 8, cy - r - 8, cx + r + 8, cy + r + 8), fill="#CFA776")
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    d.text((cx + 3, 545 + 4), name, font=F("ExtraBold", 54), fill="#120C07", anchor="mm")
    d.text((cx, 545), name, font=F("ExtraBold", 54), fill=GOLDL, anchor="mm")
    return save(out, f"card_shade{k + 1}.png")

def summary_slide():
    """Slide penuh ringkasan bahan (gaya coklat-emas macam slide shade)."""
    img = brown_bg(W, H, 980); d = ImageDraw.Draw(img)
    gold_pill(img, "BAHAN UTAMA", W / 2, 300)
    fT = F("ExtraBold", 120)
    w1, w2 = d.textlength("SATU ", font=fT), d.textlength("CUSHION", font=fT); x0 = (W - w1 - w2) / 2
    d.text((x0 + 5, 500 + 7), "SATU CUSHION", font=fT, fill="#120C07", anchor="lm")
    d.text((x0, 500), "SATU ", font=fT, fill=WHITE, anchor="lm"); d.text((x0 + w1, 500), "CUSHION", font=fT, fill=GOLDL, anchor="lm")
    rows = [("8X Hyaluronic Acids", "Kulit terasa lembap & selesa"), ("Niacinamide", "Kulit nampak lebih sekata"),
            ("D-Panthenol", "Pro-Vitamin B5, rasa lembut")]
    for i, (nm, ds) in enumerate(rows):
        y = 760 + i * 230
        d.ellipse((120, y - 58, 236, y + 58), fill="#CFA776"); d.ellipse((128, y - 50, 228, y + 50), fill="#3A2A1A")
        d.text((178, y), str(i + 1), font=F("ExtraBold", 62), fill=GOLDL, anchor="mm")
        d.text((280, y - 26), nm, font=F("ExtraBold", 58), fill=WHITE, anchor="lm")
        d.text((280, y + 40), ds, font=F("Bold", 38), fill=GOLDL, anchor="lm")
    d.text((W / 2, 1490), "SPF30 • Halal • Dermatologist Tested", font=F("Bold", 42), fill=WHITE, anchor="mm")
    d.text((W / 2, 1570), "Hydrating BB Cushion SPF30", font=F("BoldItalic", 50), fill=WHITE, anchor="mm")
    fc = F("ExtraBold", 50); pw = d.textlength("TEKAN BEG KUNING", font=fc) + 100
    d.rounded_rectangle((W / 2 - pw / 2, 1680, W / 2 + pw / 2, 1790), 55, fill=RED)
    d.text((W / 2, 1735), "TEKAN BEG KUNING", font=fc, fill=WHITE, anchor="mm")
    return save(img, "slide_bahan.png")

def mask():
    m = Image.new("L", (W, 1000), 255); d = ImageDraw.Draw(m)
    for y in range(860, 1000): d.line((0, y, W, y), fill=int(255 * (1000 - y) / 140))
    return save(m, "mask.png")

def v2_layout(src, start, dur, mk, out):
    """Video 2 tanpa tulisan 'NEW ARRIVALS': bahagian atas bersih + pantulan kabur di bawah."""
    return [f"[{src}:v]trim=start={start}:end={min(start + dur, 7.9)},setpts=PTS-STARTPTS,fps=30,"
            f"tpad=stop_mode=clone:stop_duration=1,trim=duration={dur},crop=480:445:0:0,scale={W}:1000:flags=lanczos,setsar=1,split[{out}1][{out}2]",
            f"[{out}2]split[{out}4][{out}5];[{out}5]vflip,crop={W}:{H - 1000}:0:0[{out}6];[{out}4][{out}6]vstack,boxblur=28:2,eq=brightness=0.03[{out}bg]",
            f"[{mk}:v]format=gray,trim=duration={dur}[{out}mk];[{out}1][{out}mk]alphamerge[{out}7]",
            f"[{out}bg][{out}7]overlay=0:0:shortest=1,format=yuv420p[{out}]"]

def render(name, segs_fc, seg_labels, total, overlays, cues, extra_inputs):
    """overlays: (png, mula, tamat, x, y, animasi)."""
    inputs = ["-i", str(V1), "-i", str(V2)] + extra_inputs
    base = len(inputs) // 2 if False else None
    n0 = sum(1 for a in inputs if a == "-i")
    for p, *_ in overlays: inputs += ["-loop", "1", "-t", str(total), "-i", str(p)]
    fc = list(segs_fc) + ["".join(f"[{l}]" for l in seg_labels) + f"concat=n={len(seg_labels)}:v=1:a=0[v0]"]
    last = "v0"
    for k, (p, a, b, x, y, anim) in enumerate(overlays):
        fc.append(f"[{n0 + k}:v]format=rgba,fade=in:st={a}:d=0.3:alpha=1[o{k}]")
        if anim == "naik": y = f"if(lt(t-{a},0.3),{y}+80*(1-(t-{a})/0.3),{y})"
        elif anim == "kanan": x = f"if(lt(t-{a},0.3),{x}+90*(1-(t-{a})/0.3),{x})"
        fc.append(f"[{last}][o{k}]overlay=x='{x}':y='{y}':enable='between(t,{a},{b - 0.001})'[w{k}]"); last = f"w{k}"
    fc.append(f"[{last}]format=yuv420p[vout]")
    mp4 = OUT / f"{name}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc), "-map", "[vout]", "-an",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-movflags", "+faststart", "-t", str(total), str(mp4)], check=True)
    ts = lambda s: f"{int(s // 3600):02d}:{int(s % 3600 // 60):02d}:{s % 60:06.3f}"
    vtt = OUT / f"{name}.vtt"
    vtt.write_text("WEBVTT\n\n" + "\n\n".join(f"{i + 1}\n{ts(a)} --> {ts(b)}\n{t}" for i, (a, b, t) in enumerate(cues)) + "\n", encoding="utf-8")
    tmp = OUT / f"{name}_s.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp4), "-i", str(vtt), "-map", "0:v", "-map", "1", "-c:v", "copy",
                    "-c:s", "mov_text", "-metadata:s:s:0", "language=msa", "-movflags", "+faststart", str(tmp)], check=True)
    tmp.replace(mp4); print(mp4)

MK = mask()
CX = (W - 560) // 2  # kedudukan kad shade kecil

# ================= VIDEO A: SHADE (14.9 s) =================
if ONLY in (None, "A"):
  A_top = [
      (0.0, 3.4, HOOK or ["Foundation cepat pecah", "& nampak kering?"], HOOK_ACC or ["Save video ni untuk refer nanti!"]),
      (3.4, 5.6, ["Kenalkan CHARMS Hydrating", "BB Cushion Foundation"], ["Ringan • Lembap • SPF30"]),
      (5.6, 7.2, ["BB Cushion kita ada 2 shades", "★ Light Me Up", "★ Warm Me Up"], []),
      (7.2, 9.3, ["This one shade Light Me Up", "Untuk skin tone:"], ["Cerah ke cerah sederhana/", "kuning langsat"]),
      (9.3, 11.4, ["This one shade Warm Me Up", "Untuk skin tone:"], ["Kulit medium:", "tak cerah, tak gelap"]),
      (11.4, 14.9, ["Dah tahu shade mana sesuai?"], ["Tekan beg kuning", "sebelum sold out!"]),
  ]
  ov = [(top_png(f"a_top{i}.png", m, r), a, b, 0, 0, "") for i, (a, b, m, r) in enumerate(A_top)]
  ov += [(shade_card(0), 7.2, 9.3, CX, 1230, "naik"), (shade_card(1), 9.3, 11.4, CX, 1230, "naik")]
  ov += [(float_png("a_cta.png", "CHARMS", "Hydrating BB Cushion", "SPF30 • Halal • Dermatologist Tested"), 11.4, 14.9, 15, 1060, "kanan")]
  segs = [f"[0:v]scale={W}:{H},setsar=1,fps=30,trim=duration=11.4,format=yuv420p[sa]"] + v2_layout(1, 4.4, 3.5, 2, "sb")
  cuesA = [(a, b, "\n".join([x.lstrip("★ ") if False else x for x in m] + r)) for a, b, m, r in A_top[:3]]
  cuesA += [(7.2, 9.3, "This one shade Light Me Up\nUntuk skin tone:\nCerah ke cerah sederhana/ kuning langsat\n[SHADE 1/2: LIGHT ME UP]"),
            (9.3, 11.4, "This one shade Warm Me Up\nUntuk skin tone:\nKulit medium: tak cerah, tak gelap\n[SHADE 2/2: WARM ME UP]"),
            (11.4, 14.9, "Dah tahu shade mana sesuai?\nTekan beg kuning sebelum sold out! 🛒\nSPF30 • Halal • Dermatologist Tested")]
  render(os.environ.get("NAMA", "DRAF_A_shade_15s"), segs, ["sa", "sb"], 14.9, ov, cuesA, ["-loop", "1", "-t", "15", "-i", str(MK)])

# ================= VIDEO B: BAHAN-BAHAN (15 s) =================
if ONLY in (None, "B"):
  B_top = [
      (0.0, 4.0, HOOK or ["Apa sebenarnya ada dalam", "BB Cushion ni?"], HOOK_ACC or ["Jom tengok bahan-bahannya"]),
      (4.0, 10.0, ["3 bahan utama dalam", "Hydrating BB Cushion"], []),
      (10.0, 12.0, ["Tekstur ringan,", "mudah diratakan"], ["Liputan boleh dibina"]),
  ]
  B_ing = [(4.0, 6.0, "BAHAN 1/3", "8X Hyaluronic Acids", "Bantu kulit terasa lembap & selesa"),
           (6.0, 8.0, "BAHAN 2/3", "Niacinamide", "Bantu kulit nampak lebih sekata"),
           (8.0, 10.0, "BAHAN 3/3", "D-Panthenol", "Pro-Vitamin B5, bantu kulit rasa lembut"),
           (10.0, 12.0, "CHARMS", "Hydrating BB Cushion", "SPF30 • Halal • Dermatologist Tested")]
  ov = [(top_png(f"b_top{i}.png", m, r), a, b, 0, 0, "") for i, (a, b, m, r) in enumerate(B_top)]
  ov += [(float_png(f"b_ing{i}.png", t, n, s), a, b, 15, 1060, "kanan") for i, (a, b, t, n, s) in enumerate(B_ing)]
  SL = summary_slide()
  segs = [f"[0:v]scale={W}:{H},setsar=1,fps=30,trim=duration=4.0,format=yuv420p[sa]"] + v2_layout(1, 0, 8.0, 2, "sb") + \
         [f"[3:v]scale=1188:2112,zoompan=z='1+0.05*on/90':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s={W}x{H}:fps=30,setsar=1,fade=in:st=0:d=0.3,format=yuv420p[sc]"]
  cuesB = [(a, b, "\n".join(m + r)) for a, b, m, r in B_top[:1]]
  cuesB += [(a, b, f"{t}: {n}\n{s}") for a, b, t, n, s in B_ing[:3]]
  cuesB += [(10.0, 12.0, "Tekstur ringan, mudah diratakan\nLiputan boleh dibina\nSPF30 • Halal • Dermatologist Tested"),
            (12.0, 15.0, "BAHAN UTAMA, SATU CUSHION\n1. 8X Hyaluronic Acids\n2. Niacinamide\n3. D-Panthenol\nTekan beg kuning 🛒")]
  VB = os.environ.get("VB")  # footage baru untuk Video B (Kak Sally tepuk cushion dalam kereta)
  if VB:
      # Muka di separuh bawah frame -> semua teks di bahagian atas (siling kereta)
      B_top = [(0.0, 3.5, HOOK or ["Apa sebenarnya ada dalam", "BB Cushion ni?"], HOOK_ACC or ["Jom tengok bahan-bahannya"]),
               (9.5, 12.0, ["Tekstur ringan,", "mudah diratakan"], ["Liputan boleh dibina"])]
      B_ing = [(3.5, 5.5, "BAHAN 1/3", "8X Hyaluronic Acids", "Bantu kulit terasa lembap & selesa"),
               (5.5, 7.5, "BAHAN 2/3", "Niacinamide", "Bantu kulit nampak lebih sekata"),
               (7.5, 9.5, "BAHAN 3/3", "D-Panthenol", "Pro-Vitamin B5, bantu kulit rasa lembut")]
      ov = [(top_png(f"b_top{i}.png", m, r), a, b, 0, 0, "") for i, (a, b, m, r) in enumerate(B_top)]
      ov += [(float_png(f"b_ing{i}.png", t, n, s), a, b, 15, 110, "kanan") for i, (a, b, t, n, s) in enumerate(B_ing)]
      segs = [f"[4:v]scale={W}:{H}:flags=lanczos,setsar=1,fps=30,trim=duration=12.0,setpts=PTS-STARTPTS,format=yuv420p[sa]",
              f"[3:v]scale=1188:2112,zoompan=z='1+0.05*on/90':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s={W}x{H}:fps=30,setsar=1,fade=in:st=0:d=0.3,format=yuv420p[sc]"]
      cuesB = [(a, b, "\n".join(m + r)) for a, b, m, r in B_top[:1]]
      cuesB += [(a, b, f"{t}: {n}\n{s}") for a, b, t, n, s in B_ing]
      cuesB += [(9.5, 12.0, "Tekstur ringan, mudah diratakan\nLiputan boleh dibina"),
                (12.0, 15.0, "BAHAN UTAMA, SATU CUSHION\n1. 8X Hyaluronic Acids\n2. Niacinamide\n3. D-Panthenol\nSPF30 • Halal • Dermatologist Tested\nTekan beg kuning 🛒")]
      render(os.environ.get("NAMA", "DRAF_B_bahan_15s"), segs, ["sa", "sc"], 15.0, ov, cuesB,
             ["-loop", "1", "-t", "15", "-i", str(MK), "-loop", "1", "-framerate", "30", "-t", "3", "-i", str(SL), "-i", VB])
  else:
      render(os.environ.get("NAMA", "DRAF_B_bahan_15s"), segs, ["sa", "sb", "sc"], 15.0, ov, cuesB,
             ["-loop", "1", "-t", "15", "-i", str(MK), "-loop", "1", "-framerate", "30", "-t", "3", "-i", str(SL)])
