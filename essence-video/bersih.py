"""Langkah 1: bersihkan & cantikkan footage (resolusi asal).
Guna: python3 bersih.py <video1> <video2> <folder_kerja>
Video 1: flip (tulisan botol boleh dibaca), buang tanda TikTok, cahaya & kulit dilembutkan sedikit.
Video 2: buang tanda TikTok sahaja."""
import subprocess, sys
import cv2, numpy as np
from concurrent.futures import ProcessPoolExecutor
V1, V2, OUT = sys.argv[1:4]
W, H = 464, 848

def read(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vf", "fps=30", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE, check=True).stdout
    return np.frombuffer(r, np.uint8).reshape(-1, H, W, 3)

def box_mask(F, box, thr):
    """Topeng glif daripada piksel yang kekal terang sepanjang masa."""
    x0, y0, x1, y1 = box; m = np.zeros((H, W), np.uint8)
    mn = F[:, y0:y1, x0:x1].min(0).max(2)
    m[y0:y1, x0:x1] = (mn > thr) * 255
    return cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))

def beauty(im):
    lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(np.float32); L, a, b = cv2.split(lab)
    ycc = cv2.cvtColor(im, cv2.COLOR_BGR2YCrCb)
    skin = cv2.inRange(ycc, (70, 134, 80), (255, 172, 128))
    skin = cv2.morphologyEx(skin, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    s = cv2.GaussianBlur(skin, (0, 0), 3).astype(np.float32) / 255
    # kesan hijau filter pada kening: neutralkan hanya di kawasan muka
    face = cv2.GaussianBlur(cv2.morphologyEx(skin, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (61, 61))), (0, 0), 6).astype(np.float32) / 255
    a = a + face * np.clip(131 - a, 0, 14)
    # angkat bayang + kontras lembut
    n = L / 255; n = np.power(n, 0.80); n = n + 0.07 * np.sin((n - .5) * 2 * np.pi) * .5; L = np.clip(n * 255, 0, 255)
    a = 128 + (a - 128) * 1.08 + s * 1.0; b = 128 + (b - 128) * 1.08 + 2.0
    o = cv2.cvtColor(np.clip(cv2.merge([L, a, b]), 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)
    sm = cv2.bilateralFilter(o, 9, 22, 5).astype(np.float32); o = o.astype(np.float32)
    k = (s * .45)[..., None]; o = o * (1 - k) + sm * k
    glow = cv2.GaussianBlur(o, (0, 0), 14); o = 255 - (255 - o) * (255 - glow * .10) / 255
    return np.clip(o, 0, 255).astype(np.uint8)

def one(a):
    im, m, v = a
    if m is not None: im = cv2.inpaint(im, m, 4, cv2.INPAINT_TELEA)
    return beauty(im)[:, ::-1] if v == 1 else im

def write(F, p):
    w = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "8", "-pix_fmt", "yuv444p", p], stdin=subprocess.PIPE)
    for f in F: w.stdin.write(np.ascontiguousarray(f).tobytes())
    w.stdin.close(); w.wait()

if __name__ == "__main__":
    cv2.setNumThreads(1)
    for v, p in ((1, V1), (2, V2)):
        F = read(p); LB, RB = (3, 380, 100, 464), (376, 636, 464, 716)
        c = (F[:, 380:462, 5:100].min(3) > 215).sum((1, 2)); d = (F[:, 636:716, 376:464].min(3) > 215).sum((1, 2))
        # titik tukar kiri -> kanan
        sw = next(i for i in range(60, 160) if d[i:i + 8].min() > 200)
        # logo kiri: gabungan bingkai video 2 (latar gelap, glif jelas) – kedudukan sama bagi semua klip TikTok ini
        G = F if v == 2 else read(V2)
        ml = box_mask(G[3:85], LB, 120); mr = box_mask(F[sw + 3:], RB, 120)
        print("video", v, "bingkai", len(F), "tukar", sw, "topeng", (ml > 0).sum(), (mr > 0).sum())
        both = cv2.bitwise_or(ml, mr)
        jobs = [(f, ml if i < sw - 8 else both if i < sw + 2 else mr, v) for i, f in enumerate(F)]
        with ProcessPoolExecutor(4) as ex: R = list(ex.map(one, jobs, chunksize=16))
        write(R, f"{OUT}/c{v}.mp4")
