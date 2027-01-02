"""Moonbeam Bedtime main intro: its lullaby, one arrangement across the four shots on recorded instruments (celesta, harp, strings, flute). No drums, no brass.
C major, half-time over the 96 grid: G C E | F C A | B D G | E C, every note a chord tone; it ends on a soft open C."""
from score_intro import Score, m, B
from score_bsintro import play


def compose(a, b, c, d0, voice_end, end):
    s = Score(seed=47)
    def tune(t, notes, vel):
        for tok in notes.split():
            n, d = tok.split(":"); d = float(d); s.note(t, d * B + .5, "celesta", m(n) + 12, vel); s.note(t, d * B * .95, "flute", m(n), vel - 26); t += d * B
    def bed(t, beats, root, notes, vel=40):
        """Warm strings and a rocking harp."""
        s.chord(t, beats * B, "strings", notes, vel); s.note(t, beats * B, "strings", root, vel - 4)
        for k in range(int(beats * 2)): s.note(t + k * B / 2, B * 1.4, "harp", (notes + notes[1:-1][::-1])[k % (2 * len(notes) - 2)], 48 if k % 4 == 0 else 40)
    bed(a, 4, 36, [48, 55, 60, 64]); tune(a, "G4:1 C5:1 E5:2", 64)
    bed(b, 4, 41, [48, 53, 57, 60]); tune(b, "F5:1 C5:1 A4:2", 64)
    bed(c, 4, 43, [50, 55, 59, 62]); tune(c, "B4:1 D5:1 G5:2", 66)
    e = c + 4 * B; bed(e, 4, 36, [48, 55, 60, 64]); tune(e, "E5:2 C5:2", 64)
    s.chord(d0, end - d0, "strings", [36, 48, 55, 60, 64], 36)
    f = d0 + round((voice_end + .03 - d0) / (B / 2) + .499) * (B / 2)
    s.chord(f, end - f, "harp", [48, 55, 60, 64, 67, 72], 46, strum=.09)
    for k, n in enumerate(("G5", "E5", "C5")): s.note(f + k * B, 1.6, "celesta", m(n) + 12, 54 - 7 * k)
    return s.n


def score(shots): return play(shots, compose, tail=1.8)
