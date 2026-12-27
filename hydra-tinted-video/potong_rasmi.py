"""Potong balang dari gambar rasmi. Guna: python3 potong_rasmi.py <asal.png> <tajam4x.png> <keluar.png> <5gm|15gm|30gm>"""
import sys
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
DATA = {   # (offset, kotak slogan, garis tepi balang)
 "30gm": ((40, 720), (540, 1490, 790, 1530), [(560,47),(700,50),(850,62),(960,78),(1060,93),(1120,97),(1148,112),(1160,140),(1162,250),(1163,370),(1180,420),(1189,460),(1185,500),(1172,533),(1176,546),(1163,640),(1138,770),(1108,900),(1083,985),(1060,1035),(1043,1072),(1000,1093),(900,1110),(760,1124),(600,1128),(450,1124),(320,1111),(220,1093),(187,1075),(167,1030),(142,960),(112,830),(82,690),(62,600),(54,543),(62,530),(49,490),(46,440),(57,400),(75,360),(78,200),(84,120),(107,94),(170,86),(300,67),(430,53)]),
 "15gm": ((0, 0), (870, 948, 1105, 980), [(1000,56),(1150,59),(1290,67),(1420,78),(1600,102),(1700,125),(1780,150),(1828,175),(1846,210),(1850,300),(1853,450),(1857,570),(1878,620),(1888,690),(1884,750),(1868,795),(1848,806),(1849,850),(1843,960),(1822,1070),(1790,1180),(1752,1270),(1715,1320),(1670,1338),(1500,1338),(1200,1333),(900,1330),(600,1324),(290,1317),(245,1300),(212,1262),(170,1165),(130,1060),(102,960),(84,870),(79,803),(70,770),(59,725),(62,660),(78,590),(90,520),(91,400),(92,280),(98,205),(120,172),(160,150),(240,122),(380,100),(520,83),(700,67),(850,59)]),
 "5gm": ((0, 0), (520, 935, 930, 985), [(720,77),(850,80),(1000,92),(1150,108),(1290,122),(1335,135),(1354,160),(1358,250),(1361,400),(1364,600),(1382,640),(1381,720),(1370,830),(1345,950),(1310,1070),(1270,1190),(1238,1250),(1200,1277),(1100,1300),(950,1315),(780,1319),(600,1312),(430,1298),(300,1278),(230,1260),(200,1195),(165,1090),(130,970),(104,850),(90,740),(84,660),(86,628),(96,606),(92,500),(92,350),(96,220),(102,140),(180,122),(300,104),(450,88),(590,79)]),
}
OFF, SLOGAN, P = DATA[sys.argv[4]]
a, s = Image.open(sys.argv[1]).convert("RGB"), Image.open(sys.argv[2]).convert("RGB"); a = a.resize(s.size, Image.LANCZOS)
im = Image.blend(a, s, .75)
m = Image.new("L", s.size); ImageDraw.Draw(m).rectangle(SLOGAN, fill=255)   # slogan kecil: guna piksel asal
im.paste(a, (0, 0), m.filter(ImageFilter.GaussianBlur(4)))
p = np.array(P, float); r = []
for i in range(len(p)):
    A, B, C, E = (p[(i+k) % len(p)] for k in (-1, 0, 1, 2))
    for t in np.linspace(0, 1, 10, endpoint=False): r.append(tuple(.5*(2*B+(C-A)*t+(2*A-5*B+4*C-E)*t*t+(3*B-A-3*C+E)*t**3) + OFF))
m = Image.new("L", (s.width*2, s.height*2)); ImageDraw.Draw(m).polygon([(x*2, y*2) for x, y in r], fill=255)
im.putalpha(m.resize(s.size, Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.5))); im = im.crop(im.getchannel("A").getbbox()); 
if sys.argv[4] != "30gm":                     # balang putih atas latar gelap: beri isi padu + rona hangat
    al = im.getchannel("A"); x = np.abs(np.linspace(-1, 1, im.width)); sh = (1 - .30*x**3.2)[None, :, None] * np.array([.985, .955, .915])
    im = Image.fromarray((np.asarray(im.convert("RGB"), float) * sh).clip(0, 255).astype("uint8")); im.putalpha(al)
im.save(sys.argv[3]); print(im.size)
