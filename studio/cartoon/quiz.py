"""The one quiz at the end of a Zoo episode (owner, Dec 14 2026 9:33 PM: "Change the animated zoo episodes to be more fluid and ask
just a random quiz at the end right now it feels repetitive we need better story telling").

From za_ep58 and zc_ep47 on, an episode is told as one flowing story with NO answer signs and no thinking-time stops inside it. The
viewer's questions come once, at the end: a quiz of 2 or 3 questions drawn at random from what the episode showed, with the right sign on a
random side. Each episode writes a bank of 4 to 6 candidate questions (each about a fact the episode SHOWED), and `pick()` draws from it.

    from quiz import pick
    BANK = [
        {"q": "What does a hummingbird drink?", "right": "NECTAR", "wrong": ["MILK", "SEEDS"]},
        {"q": "Which way can a hummingbird fly?", "right": "BACKWARDS", "wrong": ["UNDERWATER"]},
        ...
    ]
    for n, (question, options, correct) in enumerate(pick(EP["id"], BANK), 1):
        SHOTS.append(S(place, cam, say=question, q=True, beat="quiz", tag=f"quiz {n}", pause=3.2,
                       fx=[("signs", "w:<last word>", options, correct, "wait:2.0")]))

The draw is seeded by the episode id, so a re-build gives the same quiz and two episodes do not repeat the same pattern. toon.py's
plan check (FLOW episodes) fails answer signs outside the quiz, a quiz of fewer than 2 or more than 3 questions, a quiz that is not right
before the goodbye, and a quiz whose right answer sits on the same side every time.
"""
import random


def pick(eid, bank, n=None):
    """2 or 3 questions drawn from the bank, each as (question, [two options], index of the right one)."""
    if len(bank) < 3: raise SystemExit("quiz.pick: write at least 3 candidate questions (4 to 6 is better)")
    r = random.Random("zoo-quiz:" + str(eid))
    n = n or r.choice((2, 3))
    chosen = r.sample(bank, min(n, len(bank)))
    out, sides = [], []
    for c in chosen:
        wrong = r.choice(list(c["wrong"]))
        side = r.randint(0, 1)
        sides.append(side)
        out.append((c["q"], [c["right"], wrong] if side == 0 else [wrong, c["right"]], side))
    if len(out) > 1 and len(set(sides)) == 1:          # never the same side every time
        q, o, s = out[-1]; out[-1] = (q, o[::-1], 1 - s)
    return out
