"""Tajuk depan untuk video 3D. python3 tajuk.py <masuk.mp4> <folder_font> <keluar.mp4>"""
import subprocess, sys, tempfile, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
src, ft, out = sys.argv[1:4]
BARIS = [("3 BAHAN", 128, "#FFE14A"), ("DALAM SATU CLEANSER", 74, "#FFFFFF")]
im = Image.new("RGBA", (1080, 1920)); sh = Image.new("RGBA", im.size); d, e = ImageDraw.Draw(im), ImageDraw.Draw(sh); y = 190
for t, sz, c in BARIS:
    f = ImageFont.truetype(f"{ft}/Poppins-Bold.ttf", sz)
    e.text((540, y + 4), t, font=f, fill=(0, 35, 45, 235), anchor="mm", stroke_width=7, stroke_fill=(0, 35, 45, 235))
    d.text((540, y), t, font=f, fill=c, anchor="mm"); y += 112
p = tempfile.mktemp(suffix=".png"); Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)), im).save(p)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-loop", "1", "-framerate", "30", "-t", "4", "-i", p, "-filter_complex",
    "[1]format=rgba,fade=out:st=3.2:d=0.4:alpha=1[t];[0]trim=start_frame=9,setpts=PTS-STARTPTS[v];[v][t]overlay=0:0:eof_action=pass,format=yuv420p", "-an", "-c:v", "libx264", "-crf", "17", "-preset", "medium",
    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", out], check=True); os.remove(p)
