#!/usr/bin/env python3
"""The timing of a sung song for a 2D sing-along (the song series of Dec 11 2026; owner: "a sing daily video the same way we had the 3D but 2D produced").

    python3 song_timing.py <song.mp3> <words.json> <words_tx.json> <id>.song.json <out timing.json> [--report]

The song is sung by the song engine on the PC (ACE-Step, studio/zoo3d/worker.py: jobs/<id>.song.json -> songs_out/<id>/song.mp3, words.json =
the lyrics aligned to the sound, words_tx.json = what a listener model hears). This script turns that into what toon.py's song shots need:
  lines     every sung line with its words and their times (zoo3d/timing_lib.build: collapsed spots repaired from the transcription)
  mouth     the mouth, 24 values a second: a pulse per syllable inside every sung word
  bpm, beat0  the song's real tempo and the time of a beat, MEASURED from the sound (the 3D process assumed the spec's tempo from 0.0)
  end       where the sound ends
  check     per line: how many of its words the listener model heard near that time; "bad_lines" lists the lines that were not sung as written
            (toon.py's plan gate fails on them: a wrong word in a kids' song is a wrong fact)
It measures, it does not hear: how the voice sounds is for a person to judge."""
import sys, os, json, subprocess
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(HERE), "zoo3d"))
import timing_lib
from timing_lib import norm


def beat_grid(path, bpm0):
    """bpm, the time of a beat, how far the drums of any 9 s of the song sit from that grid (ms, the middle section), length.
    One steady comb laid over the drum hits (kick + all onsets), every tempo within 3% tried in steps of 0.01 (zm_ep01, Dec 22 2026: a line
    through librosa's tracked beats said 115.69 for a song that is 115.00 all through: half a second of drift by its end)."""
    import librosa
    y, sr = librosa.load(path, sr=22050, mono=True); H = 128
    o = librosa.onset.onset_strength(y=y, sr=sr, hop_length=H, aggregate=np.median); t = np.arange(len(o)) * H / sr; D = len(y) / sr
    lo = np.abs(librosa.stft(y, n_fft=1024, hop_length=H))[:8].sum(0)[:len(o)]; lo = np.maximum(0, np.diff(lo, prepend=lo[0]))
    f = lo / (lo.std() + 1e-9) + o / (o.std() + 1e-9)

    def score(p0, per, a, b):
        g = np.arange(np.ceil((a - p0) / per), (b - p0) / per) * per + p0
        return float(np.interp(g, t, f).mean()) if len(g) else 0.0
    best = max((score(p0, 60 / m, 0, D), m, p0) for m in np.arange(bpm0 * .97, bpm0 * 1.03, .05) for p0 in np.arange(0, 60 / m, .012))
    best = max((score(p0, 60 / m, 0, D), m, p0) for m in np.arange(best[1] - .06, best[1] + .061, .01) for p0 in np.arange(best[2] - .03, best[2] + .031, .004))
    bpm, b0 = best[1], best[2]; per = 60 / bpm; dev = []
    for a in np.arange(0, D - 9, 9):
        q = max((score(b0 + d, per, a, a + 9), d) for d in np.arange(-per / 2, per / 2, .006))[1]; dev.append(abs(q))
    return float(bpm), float(b0 % per), float(np.median(dev) * 1000), D


def main():
    song, wj, txj, specj, out = sys.argv[1:6]
    spec = json.load(open(specj, encoding="utf-8")); al = json.load(open(wj, encoding="utf-8"))["words"]
    tx = json.load(open(txj, encoding="utf-8"))["words"] if os.path.exists(txj) else []
    t = timing_lib.build(song, al, tx, spec)
    words = t["words"]; lines = []; k = 0
    for l in t["lines"]:
        n = len(l["text"].split()); lw = words[k:k + n]; k += n
        near = {norm(x["w"]) for x in tx if l["start"] - 1.5 <= x["start"] <= l["end"] + 1.5}
        ws = [norm(w) for w in l["text"].split() if norm(w)]; sc = sum(w in near for w in ws) / max(1, len(ws))
        lines.append({"text": l["text"], "start": l["start"], "end": l["end"], "section": l["section"], "extra": bool(l.get("extra")), "heard": round(sc, 2),
                      "words": [{"w": w["w"], "start": w["start"], "end": w["end"]} for w in lw]})
    bpm, b0, err, dur = beat_grid(song, spec.get("bpm", 116))
    pcm = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", song, "-ac", "1", "-ar", "24000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
    hop = 2400; rms = np.array([np.sqrt(np.mean(pcm[q:q + hop] ** 2)) for q in range(0, len(pcm), hop)]); loud = np.where(rms > 0.01 * rms.max())[0]
    end = min(len(pcm) / 24000, (loud[-1] + 3) * hop / 24000) if len(loud) else len(pcm) / 24000
    own = [l for l in lines if not l["extra"]]
    bad = [f'{l["text"]} (heard {l["heard"]:.0%})' for l in own if l["heard"] < 0.6 or (l["end"] - l["start"]) < 0.22 * len(l["text"].split())]
    res = {"id": os.path.basename(specj).split(".")[0], "duration": round(len(pcm) / 24000, 3), "end": round(end, 3), "bpm": round(bpm, 3), "spec_bpm": spec.get("bpm"), "beat0": round(b0, 4),
           "beat_fit_ms": None if err is None else round(err, 1), "fps": t["fps"], "mouth": t["mouth"], "lines": [l for l in lines if not l["extra"]],
           "extra_lines": [l for l in lines if l["extra"]], "repaired_words": t["repaired_words"], "heard_mean": round(float(np.mean([l["heard"] for l in own])), 3), "bad_lines": bad}
    json.dump(res, open(out, "w"), indent=0)
    print(json.dumps({k: res[k] for k in ("id", "duration", "end", "bpm", "spec_bpm", "beat0", "beat_fit_ms", "repaired_words", "heard_mean")}))
    print("lines:", len(own), " extra (sung but not in the lyrics):", len(res["extra_lines"]), " bad:", len(bad))
    if "--report" in sys.argv:
        for l in lines: print(f'  {l["start"]:6.2f}-{l["end"]:6.2f}  heard {l["heard"]:.2f}  {"EXTRA " if l["extra"] else ""}{l["text"]}')
    for b in bad: print("  BAD", b)


if __name__ == "__main__":
    main()
