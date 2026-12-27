"""Ambil label sebenar dari gambar_produk.jpg: tajamkan, luruskan & buka lengkung silinder -> label.jpg
Guna: python3 label.py <realesr-general-x4v3.pth>"""
import sys, cv2, numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent)); from tajam import net
D = Path(__file__).parent
c = cv2.imread(str(D.parent / "gambar_produk.jpg"))[340:1160, 310:720]
hi = cv2.addWeighted(net(sys.argv[1])(c), .8, cv2.resize(c, None, fx=4, fy=4, interpolation=cv2.INTER_CUBIC), .2, 0)
k = 4 / 2.4; TL, TR, BR, BL = [np.array(p) * k for p in ((190, 801), (632, 708), (843, 1521), (352, 1622))]
W, H, TH, BT, BB = 900, 1634, np.radians(62), 62 * k, 50 * k
u, v = np.meshgrid(np.linspace(0, 1, W), np.linspace(0, 1, H)); ph = (2 * u - 1) * TH
s = (np.sin(ph) / np.sin(TH) + 1) / 2; bow = (np.cos(ph) - np.cos(TH)) / (1 - np.cos(TH))
top = TL + (TR - TL) * s[..., None]; bot = BL + (BR - BL) * s[..., None]
ax = (BL + BR - TL - TR) / 2; ax /= np.linalg.norm(ax)
top = top - ax * (bow * BT)[..., None]; bot = bot - ax * (bow * BB)[..., None]
p = (top + (bot - top) * v[..., None]).astype(np.float32)
o = cv2.remap(hi, p[..., 0], p[..., 1], cv2.INTER_CUBIC)
cv2.imwrite(str(D / "label.jpg"), o, [cv2.IMWRITE_JPEG_QUALITY, 94])

# ---- taip semula tulisan kecil tepat ikut label (penajaman mengherotkan huruf kecil) ----
from PIL import Image, ImageDraw, ImageFont
FT = sys.argv[2]
def F(w, s):
    f = ImageFont.truetype(f"{FT}/Montserrat.ttf", s); f.set_variation_by_axes([w]); return f
gray = cv2.cvtColor(np.clip(o, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)
bg = np.zeros((H, W, 3), np.float32); t = np.clip((v - .3) / .68, 0, 1)[..., None]; t = t * t * (3 - 2 * t)
bg[:] = np.array([62, 233, 243], np.float32) * (1 - t) + np.array([216, 246, 250], np.float32) * t     # kuning -> krem (BGR)
pm = np.zeros((H, W), np.float32); pm[80:1530, 236:686] = 1; pm = cv2.GaussianBlur(pm, (0, 0), 5)[..., None]
bg = bg * (1 - pm) + np.array([251, 251, 251], np.float32) * pm
ink = np.zeros((H, W), np.float32)                      # tulisan besar kekal dari gambar sebenar
for x0, y0, x1, y1 in ((250, 100, 662, 192), (262, 600, 672, 904), (258, 948, 678, 976), (272, 1425, 668, 1492)):
    ink[y0:y1, x0:x1] = np.clip((178 - gray[y0:y1, x0:x1]) / 85, 0, 1)
ink[90:122, 655:690] = 0
o = (bg * (1 - ink[..., None]) + np.array([28, 35, 43], np.float32) * ink[..., None]).astype(np.uint8)
SS = 3; im = Image.fromarray(o[:, :, ::-1]).resize((W * SS, H * SS), Image.LANCZOS); d = ImageDraw.Draw(im); INK = "#2b231c"
def T(x, y, t, w, s, x1=None, anchor="ls"):   # x1: regangkan jarak huruf supaya tepat lebar asal
    f = F(w, round(s * SS)); n = sum(d.textlength(ch, font=f) for ch in t); g = ((x1 - x) * SS - n) / (len(t) - 1) if x1 else 0; q = x * SS
    for ch in t: d.text((q, y * SS), ch, font=f, fill=INK, anchor=anchor); q += d.textlength(ch, font=f) + g
T(272, 215, "REFINING SKIN TEXTURE", 500, 21, 650); T(660, 114, "TM", 600, 11)
T(272, 1038, "SKIN REFINING", 700, 40, 608)
T(272, 1106, "infused with 5X Ceramide,", 500, 29, 672); T(272, 1146, "Zinc PCA and Betaine", 500, 29, 603)
for y, t, x1 in ((1214, "DEEP CLEANSE", 553), (1260, "SEBUM CONTROL", 590), (1306, "REMOVE IMPURITIES", 650)):
    d.ellipse([(274) * SS, (y - 16) * SS, 286 * SS, (y - 4) * SS], fill=INK); T(300, y, t, 700, 29, x1)
br = Image.new("RGB", im.size); bd = ImageDraw.Draw(br)      # bingkai gangsa berkilat
for y in range(H * SS):
    t = .5 + .5 * np.sin(y / (H * SS) * 9 + 1); bd.line([(0, y), (W * SS, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip((92, 66, 24), (190, 150, 62))))
mk = Image.new("L", im.size); ImageDraw.Draw(mk).rectangle([204 * SS, 44 * SS, 716 * SS, 1576 * SS], outline=255, width=8 * SS); im.paste(br, mask=mk)
cx, cy = 468 * SS, 403 * SS                                  # meterai Dermatologically Tested
for r, w in ((78, 3), (47, 2)): d.ellipse([cx - r * SS, cy - r * SS, cx + r * SS, cy + r * SS], outline=INK, width=w * SS, fill="#fbfbf6" if r == 78 else "#cfe06a")
def arc(t, r, mid, step, flip=False):
    f = F(700, 17 * SS)
    for i, ch in enumerate(t):
        a = mid + (i - (len(t) - 1) / 2) * step * (-1 if flip else 1); g = Image.new("L", (40 * SS, 40 * SS)); ImageDraw.Draw(g).text((20 * SS, 20 * SS), ch, font=f, fill=255, anchor="mm")
        g = g.rotate(-(a + (180 if flip else 0)), resample=Image.BICUBIC); x = cx + r * SS * np.sin(np.radians(a)); y = cy - r * SS * np.cos(np.radians(a)); im.paste(INK, (round(x - 20 * SS), round(y - 20 * SS)), g)
arc("DERMATOLOGICALLY", 62, 0, 13); arc("TESTED", 62, 180, 14, True)
pts = [(cx, cy - 34 * SS)] + [(cx + 23 * SS * np.cos(a), cy + (9 + 23 * np.sin(a)) * SS) for a in np.linspace(-.45, np.pi + .45, 40)]
d.polygon(pts, fill=INK); d.line([(cx - 11 * SS, cy + 9 * SS), (cx - 3 * SS, cy + 18 * SS), (cx + 13 * SS, cy - 2 * SS)], fill="#cfe06a", width=5 * SS)
im.resize((W, H), Image.LANCZOS).save(D / "label.jpg", quality=95)
