"""Buang tera air TikTok (akaun sendiri) pada footage, piksel logo sahaja (inpaint).
Guna: python3 bersih.py <keluaran_folder> <video>...   (perlu opencv; footage 540x960)"""
import subprocess, sys
from pathlib import Path
import cv2, numpy as np
W, H = 540, 960; FPS = 30
# (x, y, lebar, tinggi, saat mula, saat tamat): logo di kiri dahulu, kemudian kanan-bawah
KAWASAN = [(0, 428, 118, 104, 0, 3.8), (420, 712, 120, 108, 3.2, 99)]
def baca(v):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", v, "-an", "-vf", f"fps={FPS}", "-pix_fmt", "bgr24", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.uint8).reshape(-1, H, W, 3).copy()
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
F = {v: baca(v) for v in sys.argv[2:]}; MASK = []
for X, Y, WW, HH, t0, t1 in KAWASAN:
    # logo = piksel yang sentiasa cerah dalam semua klip
    low = [np.percentile(a[int((t0 + .3) * FPS):int((t1 - .4) * FPS), Y:Y+HH, X:X+WW], 4, axis=0) for a in F.values()]
    L = np.min(low, axis=0).max(-1)
    m = cv2.morphologyEx((L > 105).astype(np.uint8) * 255, cv2.MORPH_CLOSE, np.ones((3, 3)))
    M = np.zeros((H, W), np.uint8); M[Y:Y+HH, X:X+WW] = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))); MASK.append(M)
cv2.imwrite(str(out / "mask.png"), np.maximum(*MASK))
for v, a in F.items():
    for (X, Y, WW, HH, t0, t1), M in zip(KAWASAN, MASK):
        r = np.s_[Y-10:Y+HH+10, max(0, X-10):min(W, X+WW+10)]
        for i in range(int(t0 * FPS), min(len(a), int(t1 * FPS))): a[i][r] = cv2.inpaint(a[i][r].copy(), M[r], 3, cv2.INPAINT_TELEA)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", v, "-map", "0:v", "-map", "1:a",
      "-c:v", "libx264", "-crf", "8", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", str(out / (Path(v).stem + ".mp4"))], input=a.tobytes(), check=True)
