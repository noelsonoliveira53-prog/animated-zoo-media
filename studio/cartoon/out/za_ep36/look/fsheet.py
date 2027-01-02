"""fsheet.py <video> <prefix> <fractions comma> [cols=4] [w=480] [rows per piece=5]: frames of every non-intro shot at those fractions of the shot (plus 1 s before the end of each question), tiled; time label bottom-left"""
import json, sys, subprocess, os
v, pre, fr = sys.argv[1], sys.argv[2], [float(x) for x in sys.argv[3].split(",")]; cols = int(sys.argv[4]) if len(sys.argv) > 4 else 4; w = int(sys.argv[5]) if len(sys.argv) > 5 else 480; rp = int(sys.argv[6]) if len(sys.argv) > 6 else 5
t = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "za_ep36_timing.json"))); T = []
for k, s in enumerate(t["shots"]):
    intro = (s["tag"] or "").startswith("INTRO"); d = s["t1"] - s["t0"]
    if intro: T.append(s["t0"] + d * .5); continue
    T += [s["t0"] + d * f for f in fr]
    if s["q"]: T.append(s["t1"] - 1.0)
T.append(t["total"] - .1); T = sorted(set(round(x, 2) for x in T)); h = round(w * 9 / 16 / 2) * 2; n = 0
import tempfile
tmp = tempfile.mkdtemp()
for a in range(0, len(T), cols * rp):
    part = T[a:a + cols * rp]; ins = []; fc = ""
    for k, x in enumerate(part):      # one frame at a time (twenty 4K AV1 decoders at once ran out of memory)
        f = os.path.join(tmp, f"{a + k}.jpg"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(x), "-i", v, "-vf", f"scale={w}:{h}", "-frames:v", "1", "-q:v", "3", f], check=True)
        ins += ["-i", f]; fc += f"[{k}:v]drawtext=text='{x}':x=6:y=h-30:fontsize=22:fontcolor=white:box=1:boxcolor=black@0.6[s{k}];"
    lay = "|".join(f"{(k % cols) * w}_{(k // cols) * h}" for k in range(len(part)))
    fc += "".join(f"[s{k}]" for k in range(len(part))) + f"xstack=inputs={len(part)}:layout={lay}:fill=white[v]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex", fc, "-map", "[v]", "-frames:v", "1", "-q:v", "3", f"{pre}{n}.jpg"], check=True); n += 1
print(len(T), "frames", n, "sheets")
