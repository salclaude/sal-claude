"""Potong balang dari gambar rasmi. Guna: python3 potong_rasmi.py <asal.png> <tajam4x.png> <keluar.png>"""
import sys
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
a, s = Image.open(sys.argv[1]).convert("RGB"), Image.open(sys.argv[2]).convert("RGB"); a = a.resize(s.size, Image.LANCZOS)
im = Image.blend(a, s, .75)
m = Image.new("L", s.size); ImageDraw.Draw(m).rectangle((540, 1490, 790, 1530), fill=255)   # slogan kecil: guna piksel asal
im.paste(a, (0, 0), m.filter(ImageFilter.GaussianBlur(4)))
P = [(560,47),(700,50),(850,62),(960,78),(1060,93),(1120,97),(1148,112),(1160,140),(1162,250),(1163,370),(1180,420),(1189,460),(1185,500),(1172,533),(1176,546),(1163,640),(1138,770),(1108,900),(1083,985),(1060,1035),(1043,1072),(1000,1093),(900,1110),(760,1124),(600,1128),(450,1124),(320,1111),(220,1093),(187,1075),(167,1030),(142,960),(112,830),(82,690),(62,600),(54,543),(62,530),(49,490),(46,440),(57,400),(75,360),(78,200),(84,120),(107,94),(170,86),(300,67),(430,53)]
p = np.array(P, float); r = []
for i in range(len(p)):
    A, B, C, E = (p[(i+k) % len(p)] for k in (-1, 0, 1, 2))
    for t in np.linspace(0, 1, 10, endpoint=False): r.append(tuple(.5*(2*B+(C-A)*t+(2*A-5*B+4*C-E)*t*t+(3*B-A-3*C+E)*t**3) + (40, 720)))
m = Image.new("L", (s.width*2, s.height*2)); ImageDraw.Draw(m).polygon([(x*2, y*2) for x, y in r], fill=255)
im.putalpha(m.resize(s.size, Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.5))); im = im.crop(im.getchannel("A").getbbox()); im.save(sys.argv[3]); print(im.size)
