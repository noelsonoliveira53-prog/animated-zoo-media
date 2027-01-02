"""A 2D compilation of The Animated Zoo from episodes that are already public (90-day plan; docs/DAILY_RUN.md, daily run step 3d).

  python3 studio/compile2d.py co_ep01 [--plan]      -> /root/compile/<id>/<id>.mp4 (3840x2160 AV1, the size it was rendered at)

studio/compilations/<id>.json lists the episodes in order. The new opening and the bridges are one-shot lines in studio/cartoon/episodes/<id>.py, rendered first with
`python3 toon.py <id>` (shot 0 = opening, shot k = the bridge before story k+1). Each story is cut on its own shot times (out/<ep>/<ep>_timing.json): its main intro and
its goodbye / like-and-subscribe / closing intro are left out, the compilation has the main intro once after the opening and once at the very end, and the last story
keeps its goodbye. Picture: whole 10-second groups are copied untouched, only the pieces between a cut and the next key frame are encoded again (same AV1 settings).
Sound: cut on the same frames, 8 ms fades at each cut, one AAC encode. The finished file (hundreds of MB) is NOT committed: this script and the json rebuild it."""
import json, math, os, subprocess, sys
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE); FPS = 24; KEY = 240
AV1 = ["-c:v", "libsvtav1", "-preset", "9", "-b:v", "2150k", "-svtav1-params", "tune=0", "-g", str(KEY), "-pix_fmt", "yuv420p10le"]


def run(*a): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *map(str, a)], check=True)
def nframes(p): return int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip().strip(","))
def timing(i): return json.load(open(os.path.join(HERE, "cartoon", "out", i, i + "_timing.json")))
def fr(t): return math.ceil(t * FPS - 1e-6)      # the first frame that already shows the shot starting at t (round() let one frame of the old shot through)


def segments(cid):
    c = json.load(open(os.path.join(HERE, "compilations", cid + ".json"))); segs = []; bt = timing(cid)["shots"]; bf = os.path.join(HERE, "cartoon", "out", cid, cid + ".mp4"); nb = nframes(bf)
    def bridge(k): segs.append((f"bridge {k}", bf, fr(bt[k]["t0"]), fr(bt[k + 1]["t0"]) if k + 1 < len(bt) else nb, False))
    bridge(0)
    for k, e in enumerate(c["episodes"]):
        S = timing(e)["shots"]; src = os.path.join(REPO, "cartoon", e + ".mp4"); I = [n for n, s in enumerate(S) if (s["place"] or "").startswith("intro_")]
        first = [n for n in I if n < len(S) // 2]; close = min(n for n in I if n >= len(S) // 2); a, b = S[first[0]]["t0"], S[first[-1] + 1]["t0"]
        if k == 0: segs.append(("main intro", src, fr(a), fr(b), True))
        else: bridge(k)
        bye = min([n for n in range(close - 4, close) if "goodbye" in (S[n]["tag"] or "")])
        end = nframes(src) if k == len(c["episodes"]) - 1 else fr(S[bye]["t0"])
        segs.append((f"{e} hook", src, 0, fr(a), True)); segs.append((f"{e} story", src, fr(b), end, True))
    return c, segs


def main():
    cid = sys.argv[1]; c, segs = segments(cid); t = 0; chapters = []
    for name, src, a, b, _ in segs:
        print(f"{t / FPS:8.2f}  {(b - a) / FPS:7.2f} s  {name}  [{a / FPS:.2f}-{b / FPS:.2f}]"); chapters.append((round(t / FPS, 2), name)); t += b - a
    print("TOTAL", round(t / FPS, 1), "s =", round(t / FPS / 60, 2), "min")
    if "--plan" in sys.argv: return
    out = os.path.join("/root/compile", cid); os.makedirs(out, exist_ok=True); lst = []; snd = []; n = 0
    for name, src, a, b, copy in segs:
        k1, k2 = -(-a // KEY) * KEY, b // KEY * KEY
        if copy and k2 > k1: parts = [(a, k1, False), (k1, k2, True), (k2, b, False)]
        else: parts = [(a, b, False)]
        for x, y, cp in parts:
            if y <= x: continue
            p = os.path.join(out, f"p{n:03d}.mp4"); n += 1
            if not (os.path.exists(p) and nframes(p) == y - x):
                if cp: run("-ss", x / FPS, "-i", src, "-t", (y - x) / FPS - .01, "-map", "0:v", "-c", "copy", "-video_track_timescale", 12288, p)
                else: run("-ss", x / FPS, "-i", src, "-map", "0:v", "-frames:v", y - x, *AV1, "-video_track_timescale", 12288, p)
            got = nframes(p)
            if got != y - x: sys.exit(f"{name} {x}-{y}: {got} frames, {y - x} expected")
            lst.append(f"file '{p}'"); print("ok", os.path.basename(p), name, y - x, "copied" if cp else "encoded", flush=True)
        w = os.path.join(out, "s.wav"); run("-i", src, "-ss", a / FPS, "-t", (b - a) / FPS, "-vn", "-ac", 1, "-ar", 48000, w)
        s, _ = sf.read(w, dtype="float32"); L = (b - a) * 2000; s = np.pad(s, (0, max(0, L - len(s))))[:L]; f = np.linspace(0, 1, 384, dtype=np.float32); s[:384] *= f; s[-384:] *= f[::-1]; snd.append(s)
    open(os.path.join(out, "list.txt"), "w").write("\n".join(lst)); wav = os.path.join(out, "sound.wav"); sf.write(wav, np.concatenate(snd), 48000)
    final = os.path.join(out, cid + ".mp4")
    run("-f", "concat", "-safe", 0, "-i", os.path.join(out, "list.txt"), "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", final)
    json.dump({"id": cid, "seconds": t / FPS, "parts": chapters}, open(os.path.join(HERE, "compilations", cid + "_timing.json"), "w"), indent=1)
    print("FILM", final, nframes(final), "frames,", t, "expected")


if __name__ == "__main__": main()
