"""Langkah 1: buang watermark, flip video 1 (tulisan terbalik), tajamkan (Real-ESRGAN general x4v3) -> bingkai JPG.
Guna: python3 tajam.py <folder v1..v4.mp4> <realesr-general-x4v3.pth> <folder_bingkai> [bahagian jumlah_bahagian]"""
import sys, cv2, numpy as np
from pathlib import Path

# (nama, video, mula, tempoh, crop_y, crop_h) -- crop dalam piksel asal 464x848
SEGS = [("hook", 1, 10.0, 3.2, 0, 848), ("intro", 2, 5.6, 2.6, 0, 848),
        ("b1", 3, 8.0, 4.0, 150, 537), ("b2", 3, 5.0, 2.8, 150, 537),
        ("b3", 4, 6.6, 2.8, 170, 537), ("b4", 4, 9.4, 2.8, 170, 537), ("b5", 2, 11.5, 2.8, 150, 537),
        ("manfaat", 1, 24.0, 3.0, 0, 848), ("cta", 1, 27.2, 1.5, 0, 848)]
# klip pembuka untuk 6 hook (crop 698 = produk dinaikkan, tulisan di bawah)
HOOK6 = [("h1", 1, 12.6, 3.2, 0, 848), ("h2", 1, 15.8, 3.2, 0, 848), ("h3", 1, 20.0, 3.2, 0, 848),
         ("h4", 3, 11.7, 3.2, 150, 698), ("h5", 1, 6.4, 3.2, 0, 848), ("h6", 4, 11.7, 3.2, 150, 698)]
V5_TUKAR = 67      # v5: watermark di kiri sebelum bingkai ini, kemudian di kanan
X0, Y0, X1, Y1 = 370, 625, 464, 725     # kawasan watermark kanan
FPS = 30

def frames(p, a, n):
    c = cv2.VideoCapture(str(p)); c.set(cv2.CAP_PROP_POS_FRAMES, round(a * FPS))
    for _ in range(n):
        ok, f = c.read()
        if not ok: break
        yield f

def wm_mask(src):
    """Watermark tidak bergerak: piksel yang sentiasa cerah dalam semua klip = watermark."""
    lo = None
    for v, a in ((4, 4.6), (3, 4.6), (2, 4.6), (1, 10)):
        for k, f in enumerate(frames(src / f"v{v}.mp4", a, 280)):
            if k % 7: continue
            m = f[Y0:Y1, X0:X1].max(2); lo = m if lo is None else np.minimum(lo, m)
    bg = cv2.medianBlur(lo, 41)
    m = ((lo.astype(int) - bg) > 22).astype(np.uint8) * 255
    m[:11] = 0; m[:71, :40] = 0          # buang bintik luar logo
    full = np.zeros((848, 464), np.uint8)
    full[Y0:Y1, X0:X1] = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
    return full

def wm_mask_kiri():
    """Kedudukan kiri watermark (awal klip v5): kawasan tetap, diukur pada klip 464x848."""
    m = np.zeros((848, 464), np.uint8)
    cv2.fillPoly(m, [np.array([[31, 385], [40, 385], [48, 392], [48, 402], [42, 403], [41, 415], [34, 422], [24, 422], [18, 415], [18, 405], [24, 398], [31, 397]])], 255)
    m[425:441, 6:58] = 255; m[445:459, 6:95] = 255
    return m

def clean(f, m): return cv2.inpaint(f, m, 4, cv2.INPAINT_TELEA)

def net(path):
    import torch, torch.nn as nn, torch.nn.functional as F
    class SR(nn.Module):
        def __init__(s, nf=64, nc=32):
            super().__init__(); b = [nn.Conv2d(3, nf, 3, 1, 1), nn.PReLU(nf)]
            for _ in range(nc): b += [nn.Conv2d(nf, nf, 3, 1, 1), nn.PReLU(nf)]
            s.body = nn.ModuleList(b + [nn.Conv2d(nf, 48, 3, 1, 1)])
        def forward(s, x):
            o = x.bfloat16().to(memory_format=torch.channels_last)
            for l in s.body: o = l(o)
            return F.pixel_shuffle(o.float(), 4) + F.interpolate(x, scale_factor=4, mode="nearest")
    n = SR(); n.load_state_dict(torch.load(path, map_location="cpu", weights_only=True)["params"]); n.eval().to(torch.bfloat16).to(memory_format=torch.channels_last)
    def run(a):
        t = torch.from_numpy(a[:, :, ::-1].copy()).permute(2, 0, 1)[None].float() / 255
        with torch.inference_mode(): o = n(t)
        return (o[0].permute(1, 2, 0).clamp(0, 1).numpy()[:, :, ::-1] * 255).astype(np.uint8)
    return run

if __name__ == "__main__":
    BAWAH = "bawah" in sys.argv; sys.argv = [x for x in sys.argv if x != "bawah"]
    V5 = "v5" in sys.argv; sys.argv = [x for x in sys.argv if x != "v5"]
    if "hook6" in sys.argv: SEGS = HOOK6; sys.argv.remove("hook6")
    src, out = Path(sys.argv[1]), Path(sys.argv[3]); part, tot = (int(x) for x in (sys.argv[4:6] or (0, 1)))
    if tot > 1: import torch; torch.set_num_threads(1); cv2.setNumThreads(1)
    m = wm_mask(src); up = net(sys.argv[2]); i = 0
    if BAWAH:   # gaya terapung: hanya bahagian bawah klip bahan (yang tadinya di belakang panel)
        SEGS = [(n + "_bawah", v, a, d, cy + ch - 40, 848 - cy - ch + 40) for n, v, a, d, cy, ch in SEGS if ch != 848]
    if V5:      # klip tudung kuning (v5): bingkai penuh, dibaca berurutan
        ml = wm_mask_kiri(); (out / "v5").mkdir(parents=True, exist_ok=True)
        for k, f in enumerate(frames(src / "v5.mp4", 0, 408)):
            p = out / "v5" / f"{k:04d}.jpg"
            if p.exists() or not (k < 80 or 85 <= k < 181 or k >= 230): continue
            f = clean(f, ml if k < V5_TUKAR else m if k > V5_TUKAR else cv2.max(m, ml))[:, ::-1].copy()
            cv2.imwrite(str(p), cv2.addWeighted(cv2.resize(up(f), (1080, 1920), interpolation=cv2.INTER_AREA), .6, cv2.resize(f, (1080, 1920), interpolation=cv2.INTER_LANCZOS4), .4, 0), [cv2.IMWRITE_JPEG_QUALITY, 96])
        sys.exit()
    for name, v, a, d, cy, ch in SEGS:
        (out / name).mkdir(parents=True, exist_ok=True)
        # muka: campuran lebih lembut supaya kulit kekal semula jadi
        w = 0.6 if v == 1 else 0.8
        for k, f in enumerate(frames(src / f"v{v}.mp4", a, round(d * FPS))):
            i += 1; p = out / name / f"{k:04d}.jpg"
            if i % tot != part or p.exists(): continue
            f = clean(f, m)[cy:cy + ch]
            if v == 1: f = f[:, ::-1].copy()
            size = (1080, 1920 if ch == 848 else round(ch * 1250 / 537))
            hi = cv2.resize(up(f), size, interpolation=cv2.INTER_AREA)
            lo = cv2.resize(f, size, interpolation=cv2.INTER_LANCZOS4)
            res = cv2.addWeighted(hi, w, lo, 1 - w, 0)
            if BAWAH: res = res[round(40 * 1250 / 537):]     # buang pertindihan
            cv2.imwrite(str(p), res, [cv2.IMWRITE_JPEG_QUALITY, 96])
