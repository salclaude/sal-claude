"""Buang tera air TikTok (akaun sendiri) pada bahagian kanan-bawah footage, piksel logo sahaja (inpaint).
Guna: python3 bersih.py <keluaran_folder> <video>...   (perlu opencv; footage 540x960, logo selepas ~4.6 s)"""
import subprocess, sys
from pathlib import Path
import cv2, numpy as np
X, Y, WW, HH = 420, 712, 120, 108; W, H = 540, 960; FPS = 30
def baca(v):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", v, "-an", "-vf", f"fps={FPS}", "-pix_fmt", "bgr24", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.uint8).reshape(-1, H, W, 3).copy()
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); F = {}; low = []
for v in sys.argv[2:]:
    F[v] = baca(v); low.append(F[v][int(4.8 * FPS):, Y:Y+HH, X:X+WW])
# logo = piksel yang sentiasa cerah dalam semua klip
L = np.concatenate([np.percentile(a, 4, axis=0)[None] for a in low]).min(0).max(-1)
m = (L > 105).astype(np.uint8) * 255
m = cv2.dilate(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 3))), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
cv2.imwrite(str(out / "mask.png"), m)
for v, a in F.items():
    for i in range(int(4.55 * FPS), len(a)):
        p = a[i, Y-10:Y+HH+10, X-10:]; mm = np.zeros(p.shape[:2], np.uint8); mm[10:10+HH, 10:10+WW] = m
        a[i, Y-10:Y+HH+10, X-10:] = cv2.inpaint(p.copy(), mm, 3, cv2.INPAINT_TELEA)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", v, "-map", "0:v", "-map", "1:a",
      "-c:v", "libx264", "-crf", "8", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", str(out / (Path(v).stem + ".mp4"))], input=a.tobytes(), check=True)
