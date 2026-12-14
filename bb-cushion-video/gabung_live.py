"""Gabung video ajak LIVE: footage acara (hook + voucher) -> footage kereta (borak + follow) -> gambar meja produk (stok).
Guna: python3 gabung_live.py <footage_acara> <footage_kereta> <gambar> <folder_output> <folder_font>"""
import subprocess, sys
from pathlib import Path
EV, CAR, IMG, OUTD, FONTD = sys.argv[1:6]
# guna semula fungsi teks dari live.py
src = Path(__file__).with_name("live.py").read_text(encoding="utf-8").split("waktu = f\"MALAM")[0]
sys.argv = ["live.py", EV, OUTD, FONTD]; os_env = __import__("os").environ; os_env["Y0"] = "90"
exec(src)

import os as _o
KERETA = _o.environ.get("KERETA") == "1"  # lalai: tanpa footage kereta
segs = [(EV, 0.0, 5.6)] + ([(CAR, 4.0, 5.0)] if KERETA else []) + [(IMG, 0, 2.6)]
T = [0.0]; [T.append(T[-1] + d) for _, _, d in segs]; TOT = T[-1]
if not KERETA: T.insert(1, T[1])  # T[1]=T[2]: tiada bahagian kereta
scenes = [
    (0.0, 2.8, txt_png("g1.png", [("JOM MASUK LIVE", "big"), ("MALAM NI!", "big"), ("Kak Sally tunggu anda", "acc")], y0=90, badge=True),
     ["[LIVE]", "JOM MASUK LIVE", "MALAM NI!", "Kak Sally tunggu anda"]),
    (2.8, T[1], pill_png("gpromo", "Masuk LIVE malam ni:", ["ADA VOUCHER", "FREE SHIPPING"]),
     ["Masuk LIVE malam ni:", "ADA VOUCHER", "FREE SHIPPING"]),
    (T[1], T[1] + 2.5, txt_png("g3.png", [("Kita borak pasal kulit", "main"), ("& BB Cushion CHARMS", "main"), ("Tanya apa je, Kak Sally jawab", "acc")], y0=150),
     ["Kita borak pasal kulit", "& BB Cushion CHARMS", "Tanya apa je, Kak Sally jawab"]),
    (T[1] + 2.5, T[2], txt_png("g4.png", [("Follow & tekan loceng", "main"), ("supaya tak terlepas", "main"), ("Jumpa dalam LIVE!", "acc")], y0=150, badge=True),
     ["Follow & tekan loceng", "supaya tak terlepas", "Jumpa dalam LIVE!"]),
    (T[2], TOT, txt_png("g5.png", [("Selagi stok masih ada", "main"), ("CEPAT GRAB!", "big"), ("Jumpa dalam LIVE malam ni", "acc")], y0=1380),
     ["Selagi stok masih ada", "CEPAT GRAB!", "Jumpa dalam LIVE malam ni"]),
]
# Tiada teks/VTT atas footage kereta (permintaan Kak Sally)
import os as _os
if _os.environ.get("TEKS_KERETA") != "1":
    scenes = [sc for k, sc in enumerate(scenes) if k not in (2, 3)]
inputs, fc, lab = [], [], []
for k, (s, st, d) in enumerate(segs):
    if s == IMG:
        inputs += ["-loop", "1", "-framerate", "30", "-t", str(d), "-i", s]
        fc.append(f"[{k}:v]scale={W*2}:{H*2},zoompan=z='1+0.06*on/{int(d*30)}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s={W}x{H}:fps=30,setsar=1,trim=duration={d}[s{k}]")
    else:
        inputs += ["-i", s]
        fc.append(f"[{k}:v]trim={st}:{st+d},setpts=PTS-STARTPTS,scale={W}:{H}:flags=lanczos,setsar=1,fps=30,format=yuv420p[s{k}]")
    lab.append(f"[s{k}]")
fc.append("".join(lab) + f"concat=n={len(segs)}:v=1:a=0[v0]"); last = "v0"; i = len(segs) - 1; n = 0
for a, b, ps, _ in scenes:
    for j, p in enumerate(ps if isinstance(ps, list) else [ps]):
        i += 1; n += 1; st = a + 0.35 * j
        inputs += ["-loop", "1", "-t", str(TOT), "-i", str(p)]
        fo = f",fade=out:st={b-0.25}:d=0.25:alpha=1" if b < TOT else ""
        fc.append(f"[{i}:v]format=rgba,fade=in:st={st}:d=0.3:alpha=1{fo}[o{n}]")
        xe = f"'if(lt(t,{st}+0.3),(1-(t-{st})/0.3)*{W},0)'" if j else "0"
        fc.append(f"[{last}][o{n}]overlay=x={xe}:y=0:enable='between(t,{st},{b})'[v{n}]"); last = f"v{n}"
fc.append(f"[{last}]format=yuv420p[out]")
NAME = "CHARMS_ajak_LIVE_gabung"; mp4 = Path(OUTD) / f"{NAME}.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc), "-map", "[out]", "-an",
                "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-t", str(TOT), "-movflags", "+faststart", str(mp4)], check=True)
ts = lambda s: f"00:00:{s:06.3f}"
(Path(OUTD) / f"{NAME}.vtt").write_text("WEBVTT\n\n" + "\n".join(f"{k}\n{ts(a)} --> {ts(b)}\n" + "\n".join(l) + "\n" for k, (a, b, _, l) in enumerate(scenes, 1)), encoding="utf-8")
print(mp4, TOT)
