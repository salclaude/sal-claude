#!/usr/bin/env python3
"""Kawalan produksi CHARMS.

  studio.py new <projek>
  studio.py status <projek> <1-7|9>
  studio.py approve <projek> "<ayat kelulusan founder>"
  studio.py gate <projek>
  studio.py qc <video.mp4>
"""
import datetime, json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STAGES = ["Assets received", "Footage audit", "Transcription completed",
          "Storyboard awaiting approval", "Editing in progress", "Preview ready",
          "Founder revisions", "Approved", "Final rendering completed"]


def load(name):
    p = ROOT / "projects" / name / "status.json"
    if not p.exists():
        sys.exit(f"Projek tidak dijumpai: {name}")
    return p, json.loads(p.read_text())


def record(p, data, stage, note=""):
    data["stage"] = stage
    data["history"].append({"stage": stage, "note": note,
                            "time": datetime.datetime.now().isoformat(timespec="seconds")})
    p.write_text(json.dumps(data, indent=2, ensure_ascii=False))
    print(f"{stage:02d} - {STAGES[stage - 1]}")


def preview_of(p):
    f = p.parent / "preview" / "preview.mp4"
    if not f.exists():
        sys.exit("Belum ada preview/preview.mp4.")
    s = f.stat()
    return f"{s.st_size}-{s.st_mtime_ns}"


def new(name):
    if not re.fullmatch(r"[\w-]+", name):
        sys.exit("Nama projek: huruf, nombor, - atau _ sahaja.")
    d = ROOT / "projects" / name
    if d.exists():
        sys.exit("Projek sudah wujud.")
    for sub in ("media", "composition", "preview"):
        (d / sub).mkdir(parents=True)
    record(d / "status.json", {"history": []}, 1)


def status(name, n):
    n = int(n)
    if n not in (1, 2, 3, 4, 5, 6, 7, 9):
        sys.exit("Guna 'approve' untuk status 08.")
    if n == 9:
        gate(name)
    p, data = load(name)
    if n < 8:
        data.pop("approved", None)
    record(p, data, n)


def approve(name, words):
    p, data = load(name)
    if not words.strip():
        sys.exit("Ayat kelulusan founder diperlukan.")
    data["approved"] = preview_of(p)
    record(p, data, 8, words)


def gate(name):
    p, data = load(name)
    if data.get("approved") != preview_of(p):
        sys.exit("DIHALANG: preview semasa belum diluluskan.")
    print("Lulus: final render dibenarkan.")


def qc(video):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-of", "json", video],
                         capture_output=True, text=True, check=True).stdout
    s = {x["codec_type"]: x for x in json.loads(out)["streams"]}
    v, a = s.get("video", {}), s.get("audio", {})
    checks = {
        "1080x1920": (v.get("width"), v.get("height")) == (1080, 1920),
        "30 fps": v.get("avg_frame_rate") == "30/1",
        "H.264": v.get("codec_name") == "h264",
        "yuv420p": v.get("pix_fmt") == "yuv420p",
        "Audio AAC": a.get("codec_name") == "aac",
        "Tiada trek subtitle berasingan": "subtitle" not in s,
        "MP4": video.lower().endswith(".mp4"),
    }
    for k, ok in checks.items():
        print("OK   " if ok else "GAGAL", k)
    sys.exit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    cmds = {"new": new, "status": status, "approve": approve, "gate": gate, "qc": qc}
    if len(sys.argv) < 3 or sys.argv[1] not in cmds:
        sys.exit(__doc__)
    cmds[sys.argv[1]](*sys.argv[2:])
