"""Video CHARMS Hydra Fresh: tema tekstur (16 s, 1080x1920, senyap, tulisan hitam + merah).
Guna: python3 tekstur.py <folder_klip> <folder_output> <folder_font>
Klip: 6411.mov 6407.mov 6383.mov 6419.mov 6391.mov (IMG_xxxx.MOV dari Drive)"""
import subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SRC, OUT, FONTS = map(Path, sys.argv[1:4]); OUT.mkdir(parents=True, exist_ok=True)
NAME = "CHARMS_Hydra_tekstur"; W, H, Y0 = 1080, 1920, 170
TMP = Path(tempfile.mkdtemp())
BLACK, WHITE, RED = "#111111", "#FFFFFF", "#E8263C"; GLOW = (255, 255, 255, 235)
F = lambda n, s: ImageFont.truetype(str(FONTS / f"Poppins-{n}.ttf"), s)

# klip, mula dalam klip, tempoh, anjak ke bawah (ruang teks), teks
SCENES = [
    ("6411.mov", 0.3, 3.0, 0, [("Tengok tekstur", "big"), ("Hydra Fresh ni!", "big"), ("Berkrim & lembut", "acc")]),
    ("6407.mov", 0.8, 3.0, 60, [("CHARMS Hydra Fresh", "main"), ("Tinted Moisturiser", "main"), ("SPF50+ PA++++", "acc")]),
    ("6411.mov", 12.0, 3.0, 0, [("Ada Aloe Vera,", "main"), ("Olive Oil & Vitamin E", "main"), ("Bantu kulit terasa lembap", "acc")]),
    ("6383.mov", 1.8, 2.5, 230, [("Pelembap, tint & SPF50+", "big"), ("Semua dalam satu balang", "acc")]),
    ("6419.mov", 4.4, 2.2, 130, [("Ada 3 saiz", "big"), ("Pilih ikut keperluan anda", "acc")]),
    ("6391.mov", 1.0, 2.3, 230, [("Nak cuba?", "big"), ("Tekan beg kuning!", "acc")]),
]

def txt_png(k, lines):
    img, sh = Image.new("RGBA", (W, H)), Image.new("RGBA", (W, H)); d, ds = ImageDraw.Draw(img), ImageDraw.Draw(sh); y = Y0
    for t, kind in lines:
        n, s = {"big": ("ExtraBold", 84), "main": ("Bold", 70), "acc": ("Bold", 64)}[kind]
        while d.textlength(t, font=F(n, s)) > W - 160: s -= 2
        f = F(n, s)
        ds.text((W / 2 + 3, y + 4), t, font=f, fill=GLOW, anchor="mt", stroke_width=9, stroke_fill=GLOW)
        d.text((W / 2, y), t, font=f, fill=RED if kind == "acc" else BLACK, anchor="mt", stroke_width=6, stroke_fill=WHITE)
        y += s + 24
    p = TMP / f"s{k}.png"; Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)), img).save(p); return p

inputs, fc, cues, t = [], [], [], 0.0
for k, (clip, st, dur, dy, lines) in enumerate(SCENES):
    inputs += ["-ss", str(st), "-t", str(dur), "-i", str(SRC / clip), "-loop", "1", "-framerate", "30", "-t", str(dur), "-i", str(txt_png(k, lines))]
    v = f"[{2*k}:v]fps=30,scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},setsar=1"
    if dy:  # dinding latar dipantul + kabur di atas supaya teks tak tutup produk
        v += (f",split[a{k}][b{k}];[a{k}]crop={W}:{dy}:0:0,vflip,gblur=sigma=14[t{k}];"
              f"[b{k}]crop={W}:{H-dy}:0:0[m{k}];[t{k}][m{k}]vstack")
    fc.append(f"{v},trim=duration={dur},setpts=PTS-STARTPTS[v{k}]")
    fc.append(f"[{2*k+1}:v]format=rgba,fade=in:st=0:d=0.25:alpha=1[o{k}];[v{k}][o{k}]overlay=0:0:shortest=1,format=yuv420p[c{k}]")
    cues.append((t, t + dur, [l for l, _ in lines])); t += dur
fc.append("".join(f"[c{k}]" for k in range(len(SCENES))) + f"concat=n={len(SCENES)}:v=1:a=0[out]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc), "-map", "[out]", "-an", "-c:v", "libx264",
                "-crf", "18", "-preset", "medium", "-movflags", "+faststart", str(OUT / f"{NAME}.mp4")], check=True)
ts = lambda s: f"00:00:{s:06.3f}"
(OUT / f"{NAME}.vtt").write_text("WEBVTT\n\n" + "\n".join(f"{i}\n{ts(a)} --> {ts(b)}\n" + "\n".join(l) + "\n" for i, (a, b, l) in enumerate(cues, 1)), encoding="utf-8")
