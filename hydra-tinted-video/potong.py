"""Potong 3 balang dari frame video 1 yang sudah ditajamkan 4x. Guna: python3 potong.py <frame017.png> <frame060.png> <folder_aset>"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

F17, F60, OUT = sys.argv[1:4]
POLY = {
 "30gm": (F60, (560, 320, 1660, 1700), [(540,68),(640,80),(740,112),(820,157),(880,212),(930,292),(958,372),(985,432),(1007,490),(1017,550),(1013,620),(993,690),(962,745),(935,785),(937,870),(925,955),(905,1070),(868,1160),(815,1213),(740,1262),(640,1298),(530,1311),(420,1302),(320,1274),(240,1234),(180,1178),(147,1110),(125,1030),(103,950),(95,870),(96,780),(110,715),(97,660),(77,590),(69,510),(75,440),(97,370),(142,302),(202,237),(242,187),(312,127),(400,90),(470,72)]),
 "15gm": (F17, (40, 1880, 820, 3040), [(390,64),(470,70),(550,102),(610,157),(650,222),(680,287),(694,360),(691,440),(688,530),(692,600),(688,695),(640,762),(560,824),(470,862),(390,874),(310,862),(220,824),(140,762),(92,695),(82,600),(84,530),(92,475),(72,400),(64,340),(76,260),(112,189),(172,122),(238,83),(310,67)]),
 "5gm": (F60, (700, 2080, 1380, 3100), [(300,74),(390,84),(470,117),(530,172),(573,250),(595,350),(590,430),(576,490),(558,550),(543,605),(516,660),(460,712),(400,738),(340,749),(280,745),(210,713),(150,660),(112,600),(94,545),(84,480),(70,420),(67,340),(82,260),(117,187),(170,127),(230,90)]),
}
def spline(p, n=14):
    p = np.array(p, float); r = []
    for i in range(len(p)):
        a, b, c, d = (p[(i + k) % len(p)] for k in (-1, 0, 1, 2))
        for t in np.linspace(0, 1, n, endpoint=False):
            r.append(.5 * (2*b + (c-a)*t + (2*a-5*b+4*c-d)*t*t + (3*b-a-3*c+d)*t**3))
    return [tuple(q) for q in r]

for nama, (f, box, poly) in POLY.items():
    im = Image.open(f).convert("RGB").crop(box)
    if nama == "15gm":  # ibu jari menutup kiri penutup: isi dengan pantulan sebelah kanan (balang simetri)
        cx = 390; m = Image.new("L", im.size); ImageDraw.Draw(m).rectangle((0, 618, cx - 8, im.height), fill=255)
        flip = Image.new("RGB", im.size); flip.paste(im.transpose(Image.FLIP_LEFT_RIGHT), (2 * cx - im.width, 0))
        im.paste(flip, (0, 0), m.filter(ImageFilter.GaussianBlur(8)))
    m = Image.new("L", (im.width * 3, im.height * 3)); ImageDraw.Draw(m).polygon([(x*3, y*3) for x, y in spline(poly)], fill=255)
    m = m.resize(im.size, Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.6))
    a = np.asarray(im, np.float32) / 255
    a = np.clip(a * [1.05, 1.05, 1.06], 0, 1); a = a ** .92           # cahaya studio lembut, warna krim kekal
    a = np.clip((a - .5) * 1.08 + .515, 0, 1)
    im = Image.fromarray((a * 255).astype("uint8")).filter(ImageFilter.UnsharpMask(3, 60, 2)); im = ImageEnhance.Color(im).enhance(1.06)
    im.putalpha(m); im = im.crop(m.getbbox()); im.save(f"{OUT}/{nama}.png"); print(nama, im.size)
