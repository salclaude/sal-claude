"""Tulisan untuk video bahan masuk satu demi satu. python3 masuk.py <masuk.mp4> <folder_font> <keluar.mp4>  (+ .vtt)"""
import subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
src, ft, out = sys.argv[1:4]; K, P = "#FFE14A", "#FFFFFF"
# (mula, tamat, [(teks, saiz, warna, jenis)])
CUE = [(0, 2.8, [("APA ADA", 124, K, "Bold"), ("DALAM CLEANSER NI?", 76, P, "Bold")]),
       (3.3, 6.4, [("5X Ceramides", 104, P, "ExtraBold"), ("NP  •  NS  •  AS  •  AP  •  EOP", 44, K, "Bold"), ("Bantu kekalkan kelembapan", 50, P, "SemiBold"), ("& sokong skin barrier", 50, P, "SemiBold")]),
       (7.1, 9.9, [("Zinc PCA", 110, P, "ExtraBold"), ("Bantu kawal minyak", 52, K, "SemiBold"), ("berlebihan", 52, K, "SemiBold")]),
       (10.6, 13.4, [("Betaine", 110, P, "ExtraBold"), ("Bantu kekalkan kelembapan", 52, K, "SemiBold"), ("semasa mencuci", 52, K, "SemiBold")]),
       (14.0, 17.6, [("Nak cuba?", 112, P, "ExtraBold"), ("Tekan beg kuning", 70, K, "Bold")])]
tmp = Path(tempfile.mkdtemp()); inp, fc, last = [], [], "[0]"
for n, (a, b, L) in enumerate(CUE):
    im = Image.new("RGBA", (1080, 1920)); sh = Image.new("RGBA", im.size); d, e = ImageDraw.Draw(im), ImageDraw.Draw(sh); y = 130
    for t, s, c, w in L:
        f = ImageFont.truetype(f"{ft}/Poppins-{w}.ttf", s)
        e.text((540, y + 4), t, font=f, fill=(0, 35, 45, 235), anchor="ma", stroke_width=6, stroke_fill=(0, 35, 45, 235)); d.text((540, y), t, font=f, fill=c, anchor="ma"); y += int(s * 1.3)
    Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)), im).save(tmp / f"{n}.png")
    inp += ["-loop", "1", "-framerate", "30", "-t", "18", "-i", str(tmp / f"{n}.png")]; fi = "" if a == 0 else f"fade=in:st={a}:d=0.3:alpha=1,"
    fc.append(f"[{n + 1}]format=rgba,{fi}fade=out:st={b - .3 if b < 17 else 30}:d=0.3:alpha=1[t{n}];{last}[t{n}]overlay=0:'if(gt({a},0),40*pow(max(0,1-(t-{a})/0.4),3),0)':enable='between(t,{a},{b})':shortest=0:eof_action=pass[v{n}]"); last = f"[v{n}]"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, *inp, "-filter_complex", ";".join(fc) + f";{last}format=yuv420p[v]", "-map", "[v]", "-an", "-t", sys.argv[4] if len(sys.argv) > 4 else "17.6", "-c:v", "libx264", "-crf", "17", "-preset", "medium",
    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", out], check=True)
ts = lambda s: f"00:00:{s:06.3f}"
Path(out).with_suffix(".vtt").write_text("WEBVTT\n\n" + "\n".join(f"{i}\n{ts(a)} --> {ts(b)}\n" + "\n".join(x[0] for x in L) + "\n" for i, (a, b, L) in enumerate(CUE, 1)), encoding="utf-8")
