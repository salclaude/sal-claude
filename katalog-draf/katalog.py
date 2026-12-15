"""Draf katalog produk CHARMS: halaman 1080x1920 + video slideshow. Tiada harga/offer."""
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter

D = Path(__file__).parent
OUT = D / "out"; OUT.mkdir(exist_ok=True)
F = D / "fonts"
W, H = 1080, 1920
CREAM, GOLD, DARK, SOFT = "#F3ECE2", "#B8924A", "#2B211C", "#7A6A5E"

def pf(size, wght=700):
    f = ImageFont.truetype(str(F / "Playfair.ttf"), size)
    try: f.set_variation_by_axes([wght])
    except Exception: pass
    return f
def pop(size, w="Regular"): return ImageFont.truetype(str(F / f"Poppins-{w}.ttf"), size)

def ctext(d, y, s, font, fill, spacing=0):
    if spacing:
        widths = [d.textlength(c, font=font) for c in s]
        tw = sum(widths) + spacing * (len(s) - 1); x = (W - tw) / 2
        for c, cw in zip(s, widths): d.text((x, y), c, font=font, fill=fill); x += cw + spacing
    else:
        d.text(((W - d.textlength(s, font=font)) / 2, y), s, font=font, fill=fill)

def rounded(img, r):
    m = Image.new("L", img.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, *img.size], r, fill=255)
    img.putalpha(m); return img

def header(d, page, total):
    ctext(d, 90, "CHARMS", pf(64, 700), GOLD, spacing=10)
    ctext(d, 170, "RAISE YOUR LIFE", pop(22, "Medium"), SOFT, spacing=6)
    d.line([(W/2 - 60, 220), (W/2 + 60, 220)], fill=GOLD, width=2)
    if page:
        ctext(d, 1808, f"KATALOG PRODUK  •  {page:02d} / {total:02d}", pop(24, "Medium"), SOFT, spacing=3)

def photo(base, src, box, focus=(0.5, 0.5)):
    x0, y0, x1, y1 = box
    im = ImageOps.fit(Image.open(src).convert("RGB"), (x1 - x0, y1 - y0), Image.LANCZOS, centering=focus)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([x0 + 8, y0 + 18, x1 + 8, y1 + 18], 40, fill=(80, 60, 40, 70))
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
    base.alpha_composite(rounded(im.convert("RGBA"), 40), (x0, y0))
    ImageDraw.Draw(base).rounded_rectangle([x0 - 14, y0 - 14, x1 + 14, y1 + 14], 52, outline=GOLD, width=3)

def page_product(n, total, src, cat, name, info, focus=(0.5, 0.5)):
    im = Image.new("RGBA", (W, H), CREAM); d = ImageDraw.Draw(im)
    header(d, n, total)
    photo(im, src, (130, 300, 950, 1300), focus)
    d = ImageDraw.Draw(im)
    ctext(d, 1370, cat, pop(26, "SemiBold"), GOLD, spacing=5)
    y = 1415
    for line in name:
        ctext(d, y, line, pf(74, 700), DARK); y += 92
    d.line([(W/2 - 40, y + 20), (W/2 + 40, y + 20)], fill=GOLD, width=2)
    if info: ctext(d, y + 45, info, pop(32, "Medium"), SOFT)
    return im

def page_cover(src, total):
    im = Image.new("RGBA", (W, H), CREAM); d = ImageDraw.Draw(im)
    header(d, 0, total)
    photo(im, src, (130, 300, 950, 1340), (0.5, 0.55))
    d = ImageDraw.Draw(im)
    ctext(d, 1410, "KATALOG", pop(30, "SemiBold"), GOLD, spacing=14)
    ctext(d, 1455, "Koleksi Produk", pf(84, 700), DARK)
    ctext(d, 1560, "CHARMS", pf(84, 700), DARK)
    ctext(d, 1700, "Skincare  •  Color Cosmetic", pop(30, "Medium"), SOFT)
    return im

def page_end(src, total):
    im = Image.new("RGBA", (W, H), CREAM); d = ImageDraw.Draw(im)
    header(d, 0, total)
    photo(im, src, (130, 300, 950, 1300), (0.5, 0.6))
    d = ImageDraw.Draw(im)
    ctext(d, 1380, "Pilih ikut keperluan", pf(70, 700), DARK)
    ctext(d, 1470, "kulit anda", pf(70, 700), DARK)
    d.line([(W/2 - 40, 1590), (W/2 + 40, 1590)], fill=GOLD, width=2)
    ctext(d, 1625, "Tekan beg kuning untuk lihat koleksi penuh", pop(30, "Medium"), SOFT)
    return im

PAGES = [
    ("D", "p_bb.png", "COLOR COSMETIC", ["Hydrating", "BB Cushion"], "SPF30  •  Light Me Up  •  Warm Me Up", (0.5, 0.5)),
    ("D", "p_hydra.png", "COLOR COSMETIC", ["Hydra Fresh", "Tinted Moisturiser"], "SPF50+  PA++++", (0.5, 0.55)),
    ("D", "p_serum.png", "SKINCARE", ["Intelligence", "Serum"], "", (0.6, 0.45)),
    ("D", "p_cleanser.png", "SKINCARE", ["Cleanser &", "Brightening Toner"], "", (0.5, 0.3)),
]
total = len(PAGES)
pages = [page_cover(D / "p_semua.png", total)]
for i, (_, src, cat, name, info, foc) in enumerate(PAGES, 1):
    pages.append(page_product(i, total, D / src, cat, name, info, foc))
pages.append(page_end(D / "p_semua2.png", total))

files = []
for i, p in enumerate(pages):
    f = OUT / f"katalog_{i:02d}.png"; p.convert("RGB").save(f); files.append(f)

# Video slideshow: 2.5 s setiap halaman, zoom perlahan + crossfade 0.4 s
DUR, XF = 2.5, 0.4
inp, flt = [], []
for i, f in enumerate(files):
    inp += ["-i", str(f)]
    flt.append(f"[{i}:v]scale=1188:2112,zoompan=z='min(zoom+0.0006,1.06)':d={int(DUR*30)}:x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':s={W}x{H}:fps=30,format=yuv420p,setsar=1[v{i}]")
prev = "v0"; off = DUR - XF
for i in range(1, len(files)):
    flt.append(f"[{prev}][v{i}]xfade=transition=slideleft:duration={XF}:offset={off:.2f}[x{i}]")
    prev = f"x{i}"; off += DUR - XF
subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(flt), "-map", f"[{prev}]",
                "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                str(OUT / "DRAF_Katalog_CHARMS.mp4")], check=True)
print("siap", len(files), "halaman")
