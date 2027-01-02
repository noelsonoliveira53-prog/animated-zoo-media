"""Bloop's Color Lab main intro: its music, one arrangement across the four shots on recorded instruments (score_intro.py's tools, sf2render.py).
96 bpm, C major: C E G E G | A C A F A C | D G B D B | C G E C over C | F | G C, every note a chord tone; the channel's sound: marimba in front, plucks, claps of tambourine."""
from score_intro import Score, groove, m, scale_keys, B

LETTERS = [.5 + .45 * k for k in range(6)]      # the beats BLOOP'S lands on


def tune(s, t, notes, vel):
    """The tune on the marimba with the flute an octave lower under it."""
    for tok in notes.split():
        n, d = tok.split(":"); d = float(d); s.note(t, d * B * .9, "marimba", m(n), vel); s.note(t, d * B * .95, "flute", m(n) - 12, vel - 18); s.note(t, d * B, "glock", m(n), vel - 42); t += d * B


def compose(a, b, c, d0, voice_end, end):
    s = Score(seed=31)
    # 1 THE DROPS (C)
    s.chord(a - B / 2, 4.4 * B, "harp", [48, 55, 60, 64, 67], 54, strum=.045); tune(s, a, "C5:1 E5:1 G5:1 E5:.5 G5:.5", 96); s.chord(a, 4.5 * B, "strings", [48, 55, 60, 64], 38)
    for k in range(4):
        s.chord(a + (k + .5) * B, B * .3, "pizz", [60, 64, 67], 52); s.drum(a + k * B, "shaker", 32 + 6 * k); s.drum(a + (k + .5) * B, "shaker", 24 + 6 * k)
    s.note(a, 2 * B, "bass", 36, 72); s.note(a + 2 * B, 2 * B, "bass", 43, 68)
    for k, n in enumerate(("C6", "E6", "G6")): s.note(a + (1 + k) * B, B, "celesta", m(n), 76); s.drum(a + (1 + k) * B, "wbh" if k % 2 else "wbl", 62)      # the drops land
    s.gliss(a + 3.75 * B, a + 3.75 * B + .3, "celesta", scale_keys(72, 96, (0, 7)), 44, 66)
    for k in range(4): s.drum(b - B + k * B / 4, "tamb", 38 + 10 * k)
    # 2 NUMBERS, SHAPES, LETTERS (F)
    s.drum(b, "crash", 78); tune(s, b, "A5:.5 C6:.5 A5:.5 F5:.5 A5:1 C6:1", 98); groove(s, b, "F", 4); s.chord(b, 4 * B, "strings", [41, 48, 53, 57], 38)
    for k, n in enumerate(("F5", "A5", "C6", "F6", "C6", "A5", "F5")): s.note(b + k * B / 2, B * .4, "xylo", m(n), 62)
    s.chord(c - B, B, "strings", [41, 48, 53, 57], 46); s.note(c - B, B, "bass", 41, 76)
    for k in range(8): s.drum(c - B + k * B / 8, "shaker", 30 + 6 * k)
    # 3 THE LOGO (G, then C)
    s.drum(c, "crash", 70); s.drum(c, "kick", 88); tune(s, c, "D5:.5 G5:.5 B5:1 D6:1 B5:1 C6:1 G5:.5 E5:.5 C6:1", 98); s.chord(c, 3 * B, "strings", [43, 50, 55, 59], 44)
    for k, n in zip(LETTERS, ("G4", "B4", "D5", "G5", "B5", "D6")): s.note(c + k * B, B / 2, "xylo", m(n), 66 + 7 * k)
    for k in range(3): s.drum(c + k * B, "hat", 40); s.drum(c + (k + .5) * B, "hat", 28); s.note(c + k * B, B * .9, "bass", 31 if k != 1 else 38, 82)
    for k in range(8): s.drum(c + 2 * B + k * B / 8, "shaker", 30 + 7 * k)
    z = c + 3 * B; s.drum(z, "crash", 104); s.drum(z, "kick", 108); s.chord(z, B * .95, "piano", [43, 55], 98); s.chord(z, B * .55, "brass", [67, 71, 74], 92); s.note(z, B, "bass", 31, 100)
    s.note(z + B / 2, 2.5 * B, "tubular", 79, 84); s.gliss(z + B / 2, z + B / 2 + .32, "celesta", scale_keys(74, 98, (7, 2)), 48, 72)
    e = c + 4 * B; groove(s, e, "C", 4, 1.0, fill_last=True); s.chord(e, 4 * B, "strings", [48, 55, 60, 64], 42)
    for k, n in enumerate(("C5", "E5", "G5")): s.note(e + .5 * k * B, B * .4, "pizz", m(n), 84)      # Bloop's three hops
    s.gliss(e + .5 * B, e + .5 * B + .8, "celesta", [84, 88, 91, 96, 100, 103], 46, 68)
    for k, n in enumerate(("C6", "E6", "G6")): s.note(e + (.5 + .5 * k) * B, B * .4, "xylo", m(n), 64)
    s.note(e + 3 * B, B * .9, "bass", 43, 76)
    # 4 THE NAME
    s.drum(d0, "crash", 58); s.note(d0, end - d0, "bass", 36, 78); s.chord(d0, end - d0, "strings", [48, 55, 60, 64, 67], 44); s.chord(d0, 3 * B, "piano", [48, 55, 60, 64], 50, strum=.02)
    f = d0 + round((voice_end + .03 - d0) / (B / 2) + .499) * (B / 2)
    s.chord(f - .26, .3, "harp", [60, 64, 67, 72, 76, 79], 56, strum=.04); s.drum(f, "kick", 94); s.drum(f, "tamb", 70); s.chord(f, 1.2, "strings", [60, 64, 67, 72], 88)
    for k, n in enumerate(("C5", "E5", "G5", "C6")): s.note(f + k * B / 4, B, "marimba", m(n), 84 + 4 * k)
    s.chord(f, end - f, "piano", [48, 55, 60, 64, 72], 94, strum=.008); s.note(f, 1.4, "celesta", 84, 70); s.note(f, 1.0, "celesta", 91, 62)
    for k, n in enumerate(("E6", "C6", "G5")): s.note(f + (k + 1) * B, B, "celesta", m(n), 50 - 6 * k)
    return s.n


def play(shots, compose_, tail=1.6):
    """Times from the four shots after toon.voice_lines -> (audio at toon.SR, start, end)."""
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "sing"))
    import sf2render
    a, b, c, d = shots[:4]; start = max(0.0, a["t0"] - .05); end = d["t0"] + d["dur"] + tail
    n = compose_(a["v0"] - start, b["v0"] - start, c["v0"] - start, d["t0"] - start, d["v0"] + d["dur"] - start, end - start)
    return sf2render.render(n, end - start + 1.5, 24000), start, end


def score(shots): return play(shots, compose)
