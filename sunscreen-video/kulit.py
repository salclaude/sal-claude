"""Jana 4 tekstur close-up kulit (ilustrasi komputer, bukan foto orang sebenar): kering, kusam, merah, tompok.
Guna: python3 kulit.py   (perlu numpy, scipy, Pillow)"""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G, zoom
from scipy.spatial import cKDTree
N = 600; OUT = Path(__file__).parent / "aset"
yy, xx = np.mgrid[0:N, 0:N].astype(float)

def noise(r, s):
    n = G(r.standard_normal((N, N)), s); return (n - n.mean()) / n.std()
def cells(r, step, warp=5):
    g = np.arange(-step, N + step, step); p = np.stack(np.meshgrid(g, g), -1).reshape(-1, 2) + r.uniform(-.48, .48, (len(g) ** 2, 2)) * step
    q = np.stack([xx + warp * noise(r, 7), yy + warp * noise(r, 7)], -1).reshape(-1, 2)
    d, i = cKDTree(p).query(q, k=2); return (d[:, 1] - d[:, 0]).reshape(N, N) / step, i[:, 0].reshape(N, N)
def light(h, k): gy, gx = np.gradient(h); return np.clip(-(gx + gy) * k, -1, 1)
def mix(a, c, m): return a + (np.array(c, float) - a) * np.clip(m, 0, 1)[..., None]

def make(name, seed):
    r = np.random.default_rng(seed); f, _ = cells(r, 24); furrow = np.exp(-(f / .13) ** 2)
    h = -furrow * 1.0 + .12 * noise(r, 2) + .25 * noise(r, 14)
    img = np.ones((N, N, 3)) * (214, 164, 132)
    img = mix(img, (196, 132, 104), .12 + .1 * noise(r, 30))
    dark, rel = .20, 2.0
    if name == "kering":
        f2, cid = cells(r, 92, 9); crack = np.exp(-(f2 / .045) ** 2); rim = np.exp(-((f2 - .13) / .07) ** 2)
        h = G(h, .6) - 2.2 * G(crack, 1.5) + .9 * rim; img = mix(img, (205, 165, 140), .5)
        flake = rim * np.clip(.55 + .5 * noise(r, 9), 0, 1); img = mix(img, (246, 234, 222), flake * .85)
        img = mix(img, (140, 78, 60), crack * .75); rel = 2.6
    if name == "kusam":
        img = mix(img, (158, 140, 124), .72 + .1 * noise(r, 40)); img = mix(img, (118, 100, 88), .16 * np.clip(noise(r, 22), 0, 2)); dark, rel = .16, 1.0
    if name == "merah":
        img = mix(img, (222, 84, 72), .62 + .14 * noise(r, 38)); img = mix(img, (200, 48, 48), .2 * np.clip(noise(r, 10), 0, 2))
    if name == "tompok":
        m = np.zeros((N, N)); wob = 16 * noise(r, 13) + 6 * noise(r, 4)
        for cx, cy, R in ((190, 210, 88), (400, 170, 58), (370, 385, 100), (160, 430, 50), (285, 300, 26), (500, 300, 36), (290, 500, 34)):
            m = np.maximum(m, 1 / (1 + np.exp((np.hypot(xx - cx, (yy - cy) * 1.15) + wob - R) / 6)))
        img = mix(img, (124, 74, 46), m * (.74 + .1 * noise(r, 6)))
    img *= (1 - dark * furrow + .16 * light(G(h, 1.3), rel))[..., None]
    img *= (1.07 - .22 * (np.hypot(xx - N * .4, yy - N * .35) / N))[..., None]
    if name != "kusam": img += (26 * np.exp(-(np.hypot(xx - 210, yy - 170) / 170) ** 2))[..., None]
    Image.fromarray(np.clip(img, 0, 255).astype("uint8")).save(OUT / f"kulit_{name}.png")
for k, n in enumerate(("kering", "kusam", "merah", "tompok")): make(n, k + 11)
