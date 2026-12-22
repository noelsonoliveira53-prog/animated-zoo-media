"""Take a repeated instrumental phrase out of a sung take, on the beat (zm_ep01, Dec 22 2026: the engine played the same four bars twice in the
break and again at the end: 17 s and 14 s with nobody singing).

python3 song_cut.py <song.mp3> <words.json> <words_tx.json> <out dir> --cut A:B [--cut A:B ...]
A:B = seconds in the take: the music from A to B is taken out (A and B just before a downbeat, B - A a whole number of bars). The join is moved
by up to 60 ms to the place where the music at A and at B is most alike, then crossfaded over 12 ms. A cut that holds a word is refused.
Writes <out dir>/song.mp3 (320 kb/s), words.json, words_tx.json with the new times: run song_timing.py on those.
"""
import sys, os, json, subprocess
import numpy as np, soundfile as sf


def main():
    a = sys.argv[1:]; cuts = [tuple(float(x) for x in a[i + 1].split(":")) for i, v in enumerate(a) if v == "--cut"]
    song, wj, tj, out = a[:4]; os.makedirs(out, exist_ok=True)
    tmp = os.path.join(out, "_in.wav"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", song, "-ar", "48000", "-ac", "2", tmp], check=True)
    y, sr = sf.read(tmp, dtype="float32"); m = y.mean(1); W = int(.35 * sr); R = int(.06 * sr); X = int(.012 * sr)
    W1, W2 = json.load(open(wj)), json.load(open(tj)); done = []
    for A, B in sorted(cuts):
        ia, ib = int(A * sr), int(B * sr); ref = m[ia:ia + W]; best = (-2, 0)
        for o in range(-R, R + 1, 8):
            s = m[ib + o:ib + o + W]; c = float(np.dot(ref, s) / (np.linalg.norm(ref) * np.linalg.norm(s) + 1e-9)); best = max(best, (c, o))
        ib += best[1]
        for w in W1["words"]:
            if w["end"] > ia / sr + .02 and w["start"] < ib / sr - .02: sys.exit(f"a word is sung inside the cut: {w}")
        done.append((ia, ib)); print(f"cut {ia / sr:.3f} -> {ib / sr:.3f} s ({(ib - ia) / sr:.3f} s out), likeness of the music at the join {best[0]:.2f}")
    parts, pos = [], 0
    for ia, ib in done: parts.append((pos, ia)); pos = ib
    parts.append((pos, len(y))); f = np.linspace(0, 1, X)[:, None]; z = y[parts[0][0]:parts[0][1] + X].copy()
    for s, e in parts[1:]:
        nx = y[s:min(len(y), e + X)].copy(); z[-X:] = z[-X:] * np.cos(f * np.pi / 2) + nx[:X] * np.sin(f * np.pi / 2); z = np.concatenate([z, nx[X:]])
    sf.write(tmp, z, sr); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-b:a", "320k", os.path.join(out, "song.mp3")], check=True); os.remove(tmp)

    def shift(t):
        d = 0
        for ia, ib in done:
            if t >= ib / sr - .03: d += (ib - ia) / sr
            elif t > ia / sr: return round(ia / sr - d, 3)
        return round(t - d, 3)
    for J, n in ((W1, "words.json"), (W2, "words_tx.json")):
        J["words"] = [dict(w, start=shift(w["start"]), end=shift(w["end"])) for w in J["words"]]; J["duration"] = round(len(z) / sr, 3)
        json.dump(J, open(os.path.join(out, n), "w"))
    print(f"{len(y) / sr:.1f} s -> {len(z) / sr:.1f} s")


if __name__ == "__main__": main()
