"""6 video hook (gaya terapung): hook & klip pembuka berlainan, badan video sama.
Guna: python3 hook6.py <folder_bingkai> <folder_font_Poppins> <folder_output> [semak]"""
import os, sys
from pathlib import Path
os.environ["GAYA"] = "terapung"; SEMAK = "semak" in sys.argv; sys.argv = sys.argv[:4]
exec(Path(__file__).with_name("bina.py").read_text(encoding="utf-8").split("\nmp4 = OUT")[0])

A, B = "#FFFFFF", YEL
# (nama fail, [baris putih], baris kuning, tulisan di bawah?, gamma)
HOOK = {
    "h1": ("hook1_baca_bahan", ["Selalu baca bahan", "pada cleanser anda?"], "Jom kenal 3 bahan ni", 0, 1.08),
    "h2": ("hook2_5_ceramide", ["5 jenis Ceramide", "dalam satu cleanser?"], "Save video ni untuk refer nanti", 0, 1.08),
    "h3": ("hook3_berminyak_kering", ["Muka berminyak, tapi", "kulit terasa kering?"], "Jom semak bahan cleanser anda", 0, 1.08),
    "h4": ("hook4_kulit_sensitif", ["Kulit sensitif, susah", "nak cari cleanser?"], "Yang ni lulus patch test 21 hari", 0, 1.08),
    "h5": ("hook5_bukan_sekadar_bersih", ["Cuci muka bukan", "sekadar nak bersih"], "Kelembapan pun kena jaga", 0, 1.08),
    "h6": ("hook6_zinc_pca", ["Kulit berminyak?", "Kenal Zinc PCA"], "Bantu kawal minyak berlebihan", 0, 1.08),
}
# selang-seli: hook 2, 4, 6 guna klip tudung kuning (v5) untuk hook, manfaat & CTA
GRADE["v5"] = (1.16, 1.08, (.955, 1.0, 1.02))
V5 = {"h2": ((85, 96), (285, 78)), "h4": ((230, 96), (85, 78)), "h6": ((0, 80), (285, 78))}
def low_png(w, y_):
    im = Image.new("RGBA", (W, H)); sh = Image.new("RGBA", (W, H)); d, ds = ImageDraw.Draw(im), ImageDraw.Draw(sh); y = 1230
    for t, s, c, wt in [(t, 84, A, "ExtraBold") for t in w] + [(y_, 52, B, "SemiBold")]:
        f = F(wt, s)
        while d.textlength(t, font=f) > W - 110: s -= 2; f = F(wt, s)
        ds.text((W / 2, y + 4), t, font=f, fill=(0, 0, 0, 255), anchor="ma", stroke_width=7, stroke_fill=(0, 0, 0, 255))
        d.text((W / 2, y), t, font=f, fill=c, anchor="ma"); y += int(s * 1.3)
    return np.array(Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)), im))

HP = {}
for k, (_, w, y_, low, gm) in HOOK.items():
    GRADE[k] = (gm, 1.04); HP[k] = low_png(w, y_) if low else full_png([(t, 74, A) for t in w] + [(y_, 50, B)])
def guna(k):      # tetapkan sumber klip untuk video ini
    ALIAS.clear()
    if k in V5: (a, n), (b, m) = V5[k]; ALIAS.update({k: ("v5", a, n), "manfaat": ("v5", b, m), "cta": ("v5", 363, 45)})
def hframe(k, i): return over(over(foot(k, i), gb if HOOK[k][3] else g), HP[k])

if SEMAK:
    th = []
    for k in V5:
        guna(k); th += [cv2.resize(x, (432, 768), interpolation=cv2.INTER_AREA) for x in (hframe(k, 40), frame("manfaat", 40, 90), frame("cta", 40, 81))]
    Image.fromarray(np.hstack(th)).save(OUT / "semak6.jpg"); sys.exit()

def enc(p):
    return subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-an",
        "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-crf", "18", "-preset", "fast", "-video_track_timescale", "15360",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", str(p)], stdin=subprocess.PIPE)
def done(p): p.stdin.close(); assert p.wait() == 0

X, NH = 7, 96; body = ORDER[1:]
PILIH = os.environ.get("HOOK", "").split() or list(HOOK)     # contoh: HOOK="h2 h4 h6"
def badan(tmp):                                             # bermula selepas crossfade hook
    p = enc(tmp); prev = None
    for name, d in body:
        n = round(d * FPS)
        for i in range(n):
            if prev is None and i < X: continue
            fr = frame(name, i, n); assert fr is not None, (name, i)
            if prev is not None and i < X: a = (i + 1) / (X + 1); fr = cv2.addWeighted(prev, 1 - a, fr, a, 0)
            p.stdin.write(fr.tobytes())
        prev = fr
    done(p)
siap = {}
ts = lambda s: f"00:00:{s:06.3f}"
for k in PILIH:
    nm, w, y_, *_ = HOOK[k]; guna(k); kunci = str(ALIAS.get("manfaat"))
    if kunci not in siap: siap[kunci] = OUT / f"_badan{k}.mp4"; badan(siap[kunci])
    tmp = siap[kunci]
    hp = OUT / f"_{k}.mp4"; p = enc(hp)
    for i in range(NH): fr = hframe(k, i); p.stdin.write(fr.tobytes())
    for i in range(X): a = (i + 1) / (X + 1); p.stdin.write(cv2.addWeighted(fr, 1 - a, frame("intro", i, 0), a, 0).tobytes())
    done(p); out = OUT / f"CHARMS_Ceramide_{nm}"; lst = OUT / "_l.txt"; lst.write_text(f"file '{hp.name}'\nfile '{tmp.name}'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-i", str(lst), "-c", "copy", "-movflags", "+faststart", f"{out}.mp4"], check=True)
    cues = [(3.2, w + [y_])]
    for name, d in body:
        if name in FULL: L = [x[0] for x in FULL[name]]
        elif name == "bukti": L = [BUKTI[0], " • ".join(BUKTI[1]), BUKTI[2]]
        else: a, b, c = SLIDE[name]; L = [a + (f" ({', '.join(c)})" if c else ""), " ".join(b)]
        cues.append((d, L))
    t = 0; v = ["WEBVTT\n"]
    for j, (d, L) in enumerate(cues, 1): v.append(f"{j}\n{ts(t)} --> {ts(t + d)}\n" + "\n".join(L) + "\n"); t += d
    Path(f"{out}.vtt").write_text("\n".join(v), encoding="utf-8"); hp.unlink(); lst.unlink(); print(out)
[q.unlink() for q in siap.values()]
