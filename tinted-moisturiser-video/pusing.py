"""Contoh: 3 bahan berpusing mengelilingi Kak Sally (lalu belakang kepala & depan badan), kemudian ditunjuk satu-satu.
Guna: python3 pusing.py <video_kereta_bersih> <video_siap_untuk_babak_akhir> <modnet.onnx> <folder_font> <keluaran.mp4>
Perlu: opencv, onnxruntime, numpy, pillow. Keluaran senyap."""
import math, subprocess, sys
from pathlib import Path
import cv2, numpy as np, onnxruntime as ort
from concurrent.futures import ThreadPoolExecutor
CAR, AKHIR, NET, FONT, OUTF = sys.argv[1:6]; HERE = Path(__file__).parent
sys.argv = ["build.py", "x", "x", "x", "x", str(Path(OUTF).parent), FONT]
exec((HERE / "build.py").read_text(encoding="utf-8").split("# HOOK=0")[0].replace("__file__", "str(HERE / 'build.py')"))
FPS = 30; T_ORBIT = 4.2; T_SHOW = 3.0; TK = T_ORBIT + 3 * T_SHOW  # 13.2 s (orbit, kemudian 3 babak bahan)
R0 = 320  # jejari sumber cakera

def cakera(n):
    im = ImageOps.fit(Image.open(HERE / "bahan" / n).convert("RGB"), (R0 * 2, R0 * 2), Image.LANCZOS)
    o = Image.new("RGBA", (R0 * 2 + 60,) * 2); m = Image.new("L", (R0 * 2,) * 2); ImageDraw.Draw(m).ellipse((2, 2, R0 * 2 - 3, R0 * 2 - 3), fill=255)
    d = ImageDraw.Draw(o); c = R0 + 30; d.ellipse((c - R0 - 22, c - R0 - 22, c + R0 + 22, c + R0 + 22), fill="white")
    d.ellipse((c - R0 - 12, c - R0 - 12, c + R0 + 12, c + R0 + 12), fill=GOLD); o.paste(im, (30, 30), m)
    a = np.asarray(o).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; return a[..., [2, 1, 0, 3]]
def png(p): a = np.asarray(Image.open(p)).astype(np.float32); a = a[..., [2, 1, 0, 3]].copy(); a[..., :3] *= a[..., 3:] / 255; return a
def tindih(f, a, x, y, k=1.0):
    """Tindih RGBA premultiplied pada (x, y) kiri-atas."""
    h, w = a.shape[:2]; x, y = int(round(x)), int(round(y)); x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    s = a[y0 - y:y1 - y, x0 - x:x1 - x] * k; r = f[y0:y1, x0:x1]; r *= 1 - s[..., 3:] / 255; r += s[..., :3]
def lukis(f, a, x, y, r, putar=0.0):
    """Lukis cakera berjejari r; putar = sudut pusingan syiling (radian)."""
    s = r / (R0 + 30); c = max(0.04, abs(math.cos(putar))); n = a.shape[0]
    b = cv2.resize(a, (max(2, int(n * s * c)), max(2, int(n * s))), interpolation=cv2.INTER_AREA)
    sh = np.zeros_like(b); sh[..., 3] = b[..., 3]; p = 24
    sh = cv2.GaussianBlur(cv2.copyMakeBorder(sh, p, p, p, p, cv2.BORDER_CONSTANT), (0, 0), 9)
    tindih(f, sh, x - b.shape[1] / 2 - p, y - b.shape[0] / 2 - p + 10, 0.45); tindih(f, b, x - b.shape[1] / 2, y - b.shape[0] / 2)
halus = lambda u: (lambda v: v * v * (3 - 2 * v))(min(1.0, max(0.0, u)))

DISK = [cakera(n) for n in ("aloe_vera_hd.png", "olive_oil.png", "vitamin_e_hd.png")]
def kad(n, k, title, l1, l2):
    im, d = card(0, 0); tx = 495; pill(d, tx, 1290, f"BAHAN {k}/3", 30)
    d.text((tx, 1412), title, font=fit(d, title, X, 76, 470), fill=INK, anchor="lm"); d.line((tx, 1470, tx + 150, 1470), fill=GOLD, width=6)
    for j, t in enumerate((l1, l2)): d.text((tx, 1516 + j * 56), t, font=fit(d, t, B, 42, 470), fill=INK, anchor="lm")
    return png(save(im, n))
TEKS = [kad("k1", 1, "Aloe Vera", "Bantu melembapkan &", "beri rasa segar"), kad("k2", 2, "Olive Oil", "Bantu kunci kelembapan,", "kulit terasa lembut"),
        kad("k3", 3, "Vitamin E", "Antioksidan, bantu jaga", "kulit dari kekeringan")]
HOOKP = png(center("h", [("3 bahan dalam", X, 80, INK), ("satu balang!", X, 100, RED), ("Jom tengok satu-satu", B, 50, INK)], 1370, 1700))

w, h = 540, 960
raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", "0.3", "-t", str(TK + .2), "-i", CAR, "-vf", f"hflip,fps={FPS}", "-pix_fmt", "bgr24", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
V = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3); N = min(len(V), int(round(TK * FPS)))
opt = ort.SessionOptions(); opt.intra_op_num_threads = 1; NN = ort.InferenceSession(NET, opt); IN = NN.get_inputs()[0].name
def matte(f):
    x = cv2.resize(f, (384, 672), interpolation=cv2.INTER_AREA)[..., ::-1].astype(np.float32).transpose(2, 0, 1)[None] / 127.5 - 1
    return cv2.resize(NN.run(None, {IN: x})[0][0, 0], (w, h))
ex = ThreadPoolExecutor(4); A = list(ex.map(matte, V[:N])); A = [np.mean(A[max(0, i - 1):i + 2], axis=0) for i in range(N)]

CXO, CYO, RX, RY = 540, 790, 410, 440
HX, HY, HR = 262, 1430, 205  # kedudukan bahan yang ditunjuk
def orbit(i, t):
    th = 2 * math.pi * (0.40 * t if t < T_ORBIT else 0.40 * T_ORBIT + 0.20 * (t - T_ORBIT)) + i * 2 * math.pi / 3
    z = math.sin(th); return CXO + RX * math.cos(th), CYO + RY * z, 88 + 26 * z, z
def bingkai(q):
    t = q / FPS; f = cv2.resize(V[q], (W, H), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    f = f * 1.03 + 4; f = np.clip(f + 0.35 * (f - cv2.GaussianBlur(f, (0, 0), 2)), 0, 255); org = f.copy()
    muncul = halus(t / 0.5); L = []
    # semasa satu bahan ditunjuk, bahan lain dan cincin menghilang supaya fokus satu-satu
    fokus = max([0.0] + [min(halus((t - T_ORBIT - i * T_SHOW) / 0.4), 1 - halus((t - T_ORBIT - (i + 1) * T_SHOW + 0.05) / 0.4)) if i < 2 else halus((t - T_ORBIT - 2 * T_SHOW) / 0.4) for i in range(3)])
    lain = muncul * (1 - fokus)
    for i in range(3):
        x, y, r, z = orbit(i, t); a = T_ORBIT + i * T_SHOW; b = a + T_SHOW
        u = min(halus((t - a) / 0.6), 1 - halus((t - b + 0.05) / 0.5)); L.append((i, x, y, r * (muncul if u > 0 else lain), z, u, t - a))
    # cincin orbit + cakera di belakang, kemudian orang, kemudian cakera depan
    def cincin(depan):
        o = np.zeros((H, W, 4), np.float32); ang = (0, 180) if depan else (180, 360)
        cv2.ellipse(o, (CXO, CYO), (RX, RY), 0, *ang, (190 * .75, 225 * .75, 255 * .75, 190), 4, cv2.LINE_AA); tindih(f, o, 0, 0, 0.75 * lain)
    cincin(False)
    for i, x, y, r, z, u, dt in sorted(L, key=lambda v: v[4]):
        if z < 0.6 and u <= 0 and r > 6: lukis(f, DISK[i], x, y, r)
    al = cv2.resize(A[q], (W, H), interpolation=cv2.INTER_CUBIC)[..., None].clip(0, 1); f[:] = org * al + f * (1 - al)
    cincin(True)
    for i, x, y, r, z, u, dt in sorted(L, key=lambda v: v[4]):
        if z > 0.3 and u <= 0 and r > 6:  # lembut: dari belakang bahu/balang ke depan badan
            g = f.copy(); lukis(g, DISK[i], x, y, r); k = halus((z - 0.3) / 0.3); f[:] = g * k + f * (1 - k)
    if t < T_ORBIT: k = min(1, t / 0.3, (T_ORBIT - t) / 0.2); tindih(f, HOOKP, 0, 0, max(0, k))
    for i, x, y, r, z, u, dt in sorted(L, key=lambda v: v[5]):
        if u > 0:  # keluar dari orbit sambil berpusing seperti syiling, lalu kembali
            e = halus(dt / 1.2) * 2 * math.pi if dt < 2 else 0.0
            cx, cy, rr = x + (HX - x) * u, y + (HY - y) * u, r + (HR - r) * u; lukis(f, DISK[i], cx, cy, rr, e)
            o = np.zeros((H, W, 4), np.float32); kk = halus((dt - 0.7) / 0.4) * u  # gelang emas berpusing
            for v in range(12): cv2.ellipse(o, (int(cx), int(cy)), (int(rr) + 6,) * 2, dt * 70 + v * 30, 0, 17, (74, 146, 184, 255), 6, cv2.LINE_AA)
            if kk > 0: tindih(f, o, 0, 0, kk)
            s = max(0, min(1, (dt - 0.45) / 0.3, (T_SHOW - 0.1 - dt) / 0.2)); 
            if s > 0: tindih(f, TEKS[i], 40 * (1 - halus((dt - 0.45) / 0.35)), 0, s)
    return f.clip(0, 255).astype(np.uint8).tobytes()
tmp = OV / "kereta.mp4"
P = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-pix_fmt", "yuv420p", str(tmp)], stdin=subprocess.PIPE)
for s in range(0, N, 12):
    for b in ex.map(bingkai, range(s, min(N, s + 12))): P.stdin.write(b)
P.stdin.close(); assert P.wait() == 0
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp), "-i", AKHIR, "-filter_complex",
  "[0:v]fps=30,setsar=1[a];[1:v]split[p][q];[p]trim=9.2:11.4,setpts=PTS-STARTPTS,fps=30,setsar=1[b];[q]trim=20.8:26,setpts=PTS-STARTPTS,fps=30,setsar=1[c];[a][b][c]concat=n=3:v=1:a=0,format=yuv420p[v]",
  "-map", "[v]", "-an", "-c:v", "libx264", "-crf", "21", "-preset", "faster", "-movflags", "+faststart", OUTF], check=True)
print(OUTF, N)
