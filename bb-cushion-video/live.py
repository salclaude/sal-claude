"""Video ajak masuk LIVE (~12 s, senyap, tulisan hitam + merah, teks di atas).
Guna: python3 live.py <footage> <folder_output> <folder_font> [nama]
Masa LIVE pilihan: LIVE_MASA="9 MALAM" (kosong = tiada masa)."""
import os, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SRC, OUT, FONTS = map(Path, sys.argv[1:4]); NAME = sys.argv[4] if len(sys.argv) > 4 else "CHARMS_ajak_LIVE"
OV = OUT / "overlay_live"; OV.mkdir(parents=True, exist_ok=True)
W, H = 1080, 1920
DUR = float(os.environ.get("DUR", "12"))
PRODUK = os.environ.get("PRODUK", "& BB Cushion CHARMS")
Y0 = int(os.environ.get("Y0", "150"))
F = lambda n, s: ImageFont.truetype(str(FONTS / f"Poppins-{n}.ttf"), s)
BLACK, WHITE, RED = "#111111", "#FFFFFF", "#E8263C"; GLOW = (255, 255, 255, 235)
MASA = os.environ.get("LIVE_MASA", "").strip()

def txt_png(name, lines, y0=None, badge=False):
    img, sh = Image.new("RGBA", (W, H)), Image.new("RGBA", (W, H)); d, ds = ImageDraw.Draw(img), ImageDraw.Draw(sh)
    y = Y0 if y0 is None else y0
    if badge:  # lencana LIVE merah berdenyut (titik putih)
        f = F("ExtraBold", 64); tw = d.textlength("LIVE", font=f); bw, bh = tw + 150, 110; x = (W - bw) / 2
        d.rounded_rectangle((x, y, x + bw, y + bh), 28, fill=RED, outline=WHITE, width=6)
        d.ellipse((x + 40, y + bh / 2 - 20, x + 80, y + bh / 2 + 20), fill=WHITE)
        d.text((x + 105, y + bh / 2), "LIVE", font=f, fill=WHITE, anchor="lm"); y += bh + 40
    for t, kind in lines:
        f = F("ExtraBold", 84) if kind == "big" else F("Bold", 62) if kind == "main" else F("Bold", 56)
        col, st, sw = (BLACK, WHITE, 6) if kind in ("big", "main") else (RED, WHITE, 4)
        while d.textlength(t, font=f) > W - 80: f = F(f.path.split("-")[-1][:-4], f.size - 4)
        ds.text((W / 2 + 3, y + 4), t, font=f, fill=GLOW, anchor="mt", stroke_width=9, stroke_fill=GLOW)
        d.text((W / 2, y), t, font=f, fill=col, anchor="mt", stroke_width=sw, stroke_fill=st)
        y += f.size + 24
    p = OV / name; Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)), img).save(p); return p

def pill_png(name, head, pills):
    """Slide promo: tajuk hitam + pil merah bergaris putih (setiap pil PNG sendiri supaya masuk berselang)."""
    out = []
    img, sh = Image.new("RGBA", (W, H)), Image.new("RGBA", (W, H)); d, ds = ImageDraw.Draw(img), ImageDraw.Draw(sh)
    f = F("Bold", 62); y = Y0
    ds.text((W / 2 + 3, y + 4), head, font=f, fill=GLOW, anchor="mt", stroke_width=9, stroke_fill=GLOW)
    d.text((W / 2, y), head, font=f, fill=BLACK, anchor="mt", stroke_width=6, stroke_fill=WHITE)
    p0 = OV / f"{name}_0.png"; Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)), img).save(p0); out.append(p0)
    y += 110
    for k, t in enumerate(pills, 1):
        img = Image.new("RGBA", (W, H)); sh = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(img)
        f = F("ExtraBold", 78); tw = d.textlength(t, font=f); bw, bh = tw + 120, 140; x = (W - bw) / 2
        ImageDraw.Draw(sh).rounded_rectangle((x + 6, y + 10, x + bw + 6, y + bh + 10), 70, fill=(0, 0, 0, 110))
        d.rounded_rectangle((x, y, x + bw, y + bh), 70, fill=RED, outline=WHITE, width=8)
        d.text((W / 2, y + bh / 2), t, font=f, fill=WHITE, anchor="mm")
        pk = OV / f"{name}_{k}.png"; Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)), img).save(pk); out.append(pk)
        y += bh + 30
    return out

waktu = f"MALAM NI, {MASA}!" if MASA else "MALAM NI!"
T1, T2, T3 = (round(DUR * k / 4, 2) for k in (1, 2, 3))
scenes = [
    (0.0, T1, txt_png("s1.png", [("JOM MASUK LIVE", "big"), (waktu, "big"), ("Kak Sally tunggu anda 🤍".replace(" 🤍", ""), "acc")], badge=True),
     ["[LIVE]", "JOM MASUK LIVE", waktu, "Kak Sally tunggu anda"]),
    (T1, T2, pill_png("promo", "Masuk LIVE malam ni:", ["ADA VOUCHER", "FREE SHIPPING"]),
     ["Masuk LIVE malam ni:", "ADA VOUCHER", "FREE SHIPPING"]),
    (T2, T3, txt_png("s2.png", [("Kita borak pasal kulit", "main"), (PRODUK, "main"), ("Tanya apa je, Kak Sally jawab", "acc")]),
     ["Kita borak pasal kulit", PRODUK, "Tanya apa je, Kak Sally jawab"]),
    (T3, DUR, txt_png("s3.png", [("Follow & tekan loceng", "main"), ("supaya tak terlepas", "main"), ("Jumpa dalam LIVE!", "acc")], badge=True),
     ["Follow & tekan loceng", "supaya tak terlepas", "Jumpa dalam LIVE!"]),
]

# Slide penutup gambar (pilihan): IMG=<gambar>, IMG_DUR=2.5
IMG = os.environ.get("IMG"); ID = float(os.environ.get("IMG_DUR", "2.5"))
if IMG:
    endp = txt_png("end.png", [("Selagi stok masih ada", "main"), ("CEPAT GRAB!", "big"), ("Jumpa dalam LIVE malam ni", "acc")], y0=1380)
    scenes.append((DUR, DUR + ID, endp, ["Selagi stok masih ada", "CEPAT GRAB!", "Jumpa dalam LIVE malam ni"]))
TOT = DUR + (ID if IMG else 0)

fc = [f"[0:v]trim=0:{DUR},setpts=PTS-STARTPTS,scale={W}:{H}:flags=lanczos,setsar=1,fps=30[v0]"]
inputs = ["-i", str(SRC)]; last = "v0"
i = 0
for a, b, ps, _ in (scenes[:-1] if IMG else scenes):
    for j, p in enumerate(ps if isinstance(ps, list) else [ps]):
        i += 1; st = a + 0.35 * j
        inputs += ["-loop", "1", "-t", str(DUR), "-i", str(p)]
        fc.append(f"[{i}:v]format=rgba,fade=in:st={st}:d=0.3:alpha=1,fade=out:st={b-0.25}:d=0.25:alpha=1[o{i}]")
        # pil masuk dari kanan
        xe = f"'if(lt(t,{st}+0.3),(1-(t-{st})/0.3)*{W},0)'" if j else "0"
        fc.append(f"[{last}][o{i}]overlay=x={xe}:y=0:enable='between(t,{st},{b})'[v{i}]"); last = f"v{i}"
if IMG:
    n = i + 1; inputs += ["-loop", "1", "-framerate", "30", "-t", str(ID), "-i", IMG]
    fc.append(f"[{n}:v]scale={W*2}:{H*2},zoompan=z='1+0.06*on/{int(ID*30)}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s={W}x{H}:fps=30,setsar=1,trim=duration={ID}[im]")
    fc.append(f"[{last}][im]concat=n=2:v=1:a=0[cat]"); last = "cat"
    n += 1; inputs += ["-loop", "1", "-t", str(TOT), "-i", str(endp)]
    fc.append(f"[{n}:v]format=rgba,fade=in:st={DUR+0.2}:d=0.3:alpha=1[oe]")
    fc.append(f"[{last}][oe]overlay=0:0:enable='gte(t,{DUR})'[ve]"); last = "ve"
fc.append(f"[{last}]format=yuv420p[out]")
mp4 = OUT / f"{NAME}.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc), "-map", "[out]", "-an",
                "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-t", str(TOT), "-movflags", "+faststart", str(mp4)], check=True)
ts = lambda s: f"00:00:{s:06.3f}"
vtt = "WEBVTT\n\n" + "\n".join(f"{i}\n{ts(a)} --> {ts(b)}\n" + "\n".join(l) + "\n" for i, (a, b, _, l) in enumerate(scenes, 1))
(OUT / f"{NAME}.vtt").write_text(vtt, encoding="utf-8")
print(mp4)
