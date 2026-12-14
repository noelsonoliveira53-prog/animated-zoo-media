"""za_ep56's hook music (a copy of score_za_ep52: the same checked tune): the episode's own tune (the same notes as SING_PLAY in episodes/za_ep56.py, which are za_ep33's notes, checked by listen.py there) played on RECORDED instruments
(studio/sing/sf2render.py, the instruments of the approved main intro score: flute + glockenspiel tune, harp, nylon guitar, pizzicato, strings,
acoustic bass, shaker) from the first frame of the hook, under the promise line (IMPROVE 2026-12-06: "the instrument tune enters on the first
frame of the hook"). toon.mix_parts dips it under the voice (x0.5) and holds the lesson bed back while it plays.
    shot: score="score_za_ep56:score", score_shots=<the hook shots>.
96 bpm, C major, chords C G F C (one a bar); every tune note is a tone of its bar's chord. Ends on a C chord with the last hook shot.
"""
import numpy as np
from score_intro import Score, m, B

TUNE = [("C", "E4 G4 C5 G4"), ("G", "D5 B4 G4 -"), ("F", "F4 A4 C5 A4"), ("C", "G4 E4 C4 -")]
TRI = {"C": [48, 52, 55], "G": [43, 47, 50], "F": [41, 45, 48]}


def compose(dur):
    # seed 46 as in za_ep46 / za_ep47 (seed 47 put an F3 under an E4 in za_ep47's hook)
    s = Score(seed=46); bars = max(1, int(dur / (4 * B) + .2))
    s.chord(0, 4 * B, "harp", [60, 64, 67, 72, 76], 52, strum=.05)
    for k in range(bars):
        t = k * 4 * B; ch, notes = TUNE[k % 4]; tri = TRI[ch]
        if k < 4:
            for q, n in enumerate(notes.split()):
                if n != "-": s.melody(t + q * B, n + ":1", 84)
        s.chord(t, 4 * B * .98, "strings", [tri[0], tri[1] + 12, tri[2] + 12], 36)
        for b in range(4):
            tb = t + b * B
            s.note(tb, B * .8, "bass", tri[0] - 12 + (7 if b == 2 else 0), 70)
            s.chord(tb + B / 2, B * .3, "pizz", [x + 12 for x in tri], 40)
            s.drum(tb, "shaker", 34); s.drum(tb + B / 2, "shaker", 26)
            if b % 2 == 0: s.chord(tb, B * .45, "nylon", [tri[0] + 12, tri[1] + 12, tri[2] + 12], 44, strum=.012)
    end = bars * 4 * B
    if end < dur:      # the rest of the hook: a held C chord, soft
        s.chord(end, dur - end, "strings", [48, 64, 67], 32); s.note(end, dur - end, "bass", 36, 60)
    return s.n


def score(shots):
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "sing"))
    import sf2render
    start = max(0.0, shots[0]["t0"]); end = shots[-1]["t1"]
    n = compose(end - start - .2)
    a = sf2render.render(n, end - start + 1.0, 24000)
    # the last C chord rings 0.45 s into the intro's first shot and fades there (render 1/2: a fade to nothing by the shot's end left a 0.3 s hole
    # in the sound at 14.4 s before the intro's music entered); the intro's own score starts on a C harp chord, so the two overlap in C
    k = int(24000 * .5); fade = np.ones(len(a), np.float32); e = int(24000 * (end - start - .05))
    fade[e:e + k] = np.linspace(1, 0, len(fade[e:e + k])); fade[e + k:] = 0
    return a * fade, start, end
