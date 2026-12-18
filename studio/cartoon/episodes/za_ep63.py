"""za_ep63 - Milo's Zoo Adventures: "Who Is Blowing Bubbles in the Water Hole?" (cartoon adventure, the 3D music-and-sync process: "beat").
Savanna week: Tumble the baby elephant, Milo the bluebird and a hippo (new drawing, no voice). Told by FLOW (docs/CARTOON_RUN.md "FLOW",
owner Dec 14 2026 9:33 PM): one story without stopping, no answer signs and no thinking pauses inside it, ONE quiz of 2-3 questions drawn by
quiz.pick at the end. Also "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE" and the STOP rule (the rhyme is SAID, the tune is
played by instruments). IMPROVE Dec 17: Tumble is already walking to the water in the first frame, before any line is spoken (from frame one; the engine wants the hook line under 1 s, lead_in 0.8).

The story: on a hot day big round bubbles pop up in the middle of Tumble's water hole (the hook, frame one), and Tumble wants to meet whoever
is making them (goal). SO he blows bubbles with his own trunk: obstacle 1 (wrong guesses): his are tiny, these are big; maybe the rain? BUT
the sky is blue, not one cloud. SO Milo flies over the water: obstacle 2 (can't see): the water is brown and muddy, and the bubbles move
across the water hole. BUT the sun is so hot that Tumble goes to the acacia's shade: obstacle 3 (too hot, and then it is gone): when he comes
back the bubbles have stopped, the water is flat. Low moment (a little sad, never crying; Milo comes close). Tumble's own idea, from the hot
day and from breathing: somebody went in the water to keep cool, and everybody needs air, so they will come up to breathe: they watch the
middle. Ears, eyes, then a nose: a hippo. Facts as it happens. Tumble SAYS the rhyme, the tune on instruments. At sunset the hippo walks
out of the water to eat grass, and the water hole is flat: the callback to the bubbles. Quiz, goodbye, like-and-subscribe, the main intro.
Nobody is hurt, lost, crying, trapped or chased; Tumble stays at the edge of the water; nobody touches the hippo.
Changed from the premise: "not a fish" became "not the rain" (nothing was read about fish bubbles); Tumble does not wade in: he waits at the
edge (a child should not copy walking into a water hole).

FACTS, read at the source on Dec 17 2026, about 8:00 PM ET (the session's page reader, all six pages loaded; quotes verbatim, under 125
characters):
 [NG]   National Geographic, "Hippopotamus, facts and photos" (stored copy read today): "to keep cool, wet, and protect their delicate skin"
        (they spend most of the day in water or mud); "hippos can hold their breath for five minutes"; "to the surface to breathe"; "At
        sunset, they leave the water to graze."; "the ears and nostrils shut tight to keep the water out"; "they walk or run along the bottom".
 [NGK]  National Geographic Kids, "Hippopotamus" (stored copy): "helps them stay cool in the hot, tropical climate where they live."; "Hippos
        spend most of their time in the water!"; "The hippo's nose, ears, and eyes are on the top of its head"; "That way a hippo can
        breathe, see, and hear even while its body is submerged."; "its nose and ears automatically close so that no water seeps in";
        "walk along the bottoms of rivers and lakes"; "At dusk, hippos leave their watery daytime spot".
 [PBS]  PBS Nature, "Hippo Fact Sheet" (Jul 9 2020; stored copy read today): "adult hippos can hold their breath underwater for up to five
        minutes."; "hippos eat about 88 pounds of food each night."
 [IFAW] IFAW, "Hippopotamus facts, diet, and threats to survival" (live): "they can hold their breath for up to five minutes."; "They usually
        leave the water at sunset to begin grazing."; "they run or walk along river beds."
 [SD]   San Diego Zoo Wildlife Alliance Library, Hippopotamus fact sheet, Behavior & Ecology (updated Jan 14 2026, live): "Mature hippos can
        remain under water for 5 minutes."; "Herd leaves water shortly before dark."
 [DZ]   Dublin Zoo, "Common hippopotamus" (live): "spends most of its day submerged in rivers and lakes to keep cool"; "Hippos can hold their
        breath for up to 5 minutes."; "At night, they leave the water to graze."; "high-set eyes, ears, and nostrils stay above water".
 Said as facts: hippos spend most of the hot day in the water, to keep cool [NG, NGK, DZ]; a hippo's eyes, ears and nose are on top of its
 head, so it can see, hear and breathe with its body under the water [NGK, DZ]; under the water its nose and ears close up tight [NG, NGK];
 a hippo can hold its breath for up to five minutes, then it comes up to breathe [NG, PBS, IFAW, SD, DZ]; hippos walk along the bottom [NG,
 NGK, IFAW, DZ]; at sunset hippos leave the water to eat grass, and they eat grass at night [NG, IFAW, NGK, DZ, PBS].
 NOT said as facts (the story's): that the hippo made these bubbles, what makes a hippo's bubbles, that Tumble's bubbles are smaller, how much
 grass a hippo eats, the hippo's colours.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep21                # acacia (and its shade)
import art_za_ep63 as A           # the hippo, the water in front, bubbles, the board, bubblehole / hole_gold
import kit
from kit import Kit, prop
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE      # the main intro, right after the hook and as the last shots (owner, Nov 20 4:50 PM)
from quiz import pick

GND = 925
HOLES = {"bubblehole", "hole_gold", "acacia", "savanna"}


def _feet(place, cam, kw):
    """feet above the caption band (IMPROVE Dec 9): wherever Tumble's feet would be inside the frame but under 78% of its height, the camera's
    middle moves down until they end at 78% (za_ep55's helper)."""
    if place not in HOLES or "tumble" in (kw.get("hide") or ()): return cam, kw
    cl = [a for a in (kw.get("actors") if kw.get("actors") is not None else STAGES[place]) if a[0] == "tumble"]
    if not cl: return cam, kw
    fy = cl[0][3]

    def fix(c):
        if not isinstance(c, tuple): return c
        fr = .5 + (fy - c[1]) / (c[2] * 9 / 16)
        return (c[0], round(fy - .1575 * c[2]), c[2]) if .78 < fr < 1.08 else c
    kw = dict(kw)
    if "cam2" in kw: kw["cam2"] = fix(kw["cam2"])
    return fix(cam), kw


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption
    band (za_ep61's helper). Feet above the caption band first."""
    ws = kw.pop("words", ())
    cam, kw = _feet(place, cam, kw)
    c2 = kw.get("cam2")
    ref = cam
    if isinstance(cam, tuple) and isinstance(c2, tuple) and c2[2] < cam[2]: ref = c2
    out = []
    for w in ws:
        w = list(w); fx, fy = w[2], w[3]
        fy = min(.78, max(.2, fy))
        if fx < .3 and fy < .3: fx = .3
        if ref is not cam:
            X = ref[0] + (fx - .5) * ref[2]; Y = ref[1] + (fy - .5) * ref[2] * 9 / 16
            fx = .5 + (X - cam[0]) / cam[2]; fy = .5 + (Y - cam[1]) / (cam[2] * 9 / 16)
            if len(w) > 4: w[4] = w[4] * ref[2] / cam[2]
        w[2], w[3] = round(fx, 3), round(fy, 3)
        out.append(tuple(w))
    return _kit.S(place, cam, say, words=out, **kw)


EP = {"id": "za_ep63", "kind": "story", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.4, "music": 0.5, "lead_in": 0.8, "tail": 1.2,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "tumble": {"voice": "am_puck", "speed": .85, "pitch": 5, "formant": 1.16, "gain": .66}},
      "title": "Who Is Blowing Bubbles in the Water Hole?", "thumb_text": "BLUB, BLUB!",
      "series": "Milo's Zoo Adventures",
      "description": ("Who is blowing bubbles in the water hole? On a hot day on the savanna, big round bubbles keep popping up in the middle of "
                      "Tumble's water hole, and Tumble the baby elephant wants to meet whoever is making them. His own trunk only makes tiny "
                      "bubbles, there is not one cloud in the sky, the water is too muddy to see through, and then the bubbles stop! Then Tumble "
                      "has a clever idea. A gentle savanna story for ages 2-6 about thinking it through and waiting, with a little tune and a "
                      "quiz at the end.\n"
                      "Kids see that hippos spend most of the hot day in the water to keep cool, that a hippo's eyes, ears and nose are on top "
                      "of its head, that its nose and ears close under the water, that it can hold its breath for up to five minutes and then "
                      "comes up to breathe, that hippos walk along the bottom, and that at sunset they leave the water to eat grass.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nNational Geographic (Hippopotamus); National Geographic Kids (Hippopotamus); PBS Nature (Hippo "
                      "Fact Sheet); IFAW (Hippopotamus facts); San Diego Zoo Wildlife Alliance Library (Hippopotamus fact sheet); Dublin Zoo "
                      "(Common hippopotamus)."),
      "tags": ["hippo for kids", "hippopotamus for kids", "hippo cartoon", "hippo facts for kids", "water hole", "baby elephant", "elephant cartoon",
               "savanna animals for kids", "safari animals for kids", "animal stories for kids", "kids adventure cartoon", "preschool", "toddlers",
               "Milo the bluebird", "The Animated Zoo"]}

TU = lambda x, y=GND, s=.62, f=False: ("tumble", "tumble", x, y, s, f)
MI = lambda x, y, s=.62: ("milo", "milo", x, y, s, False, True)          # Milo flying
TX = 420
ONHEAD = lambda x=TX, y=GND: ("milo", "milo", x + 180, y - 368, .42)       # Milo perched on Tumble's head
STAGES = {
    "bubblehole": [TU(TX), MI(800, 520)],
    "hole_gold": [TU(TX), MI(800, 560)],
    "acacia": [TU(1300), MI(900, 640)],
    "savanna": [TU(620), MI(1200, 470)],
    "zoo_eve": [MI(1180, 440)],
    "paper": [], "paper_blue": [], "paper_pink": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
TH = lambda place, w=900, dx=60, dy=40, stage=None: C(place, "tumble", "head", w, dx, dy, stage=stage)     # Tumble's face on the left, room for words on the right
MB = lambda place, w=820, dx=0, dy=-40, stage=None: C(place, "milo", "body", w, dx, dy, stage=stage)         # Milo

EAR = "250 -590"
FLAPE = lambda at, n=7: ("to", at, "#{p}tumble-ear", {"rotation": 14, "svgOrigin": EAR, "duration": .18, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Tumble flaps his ears")
LOOK = lambda at, a, who="tumble": ("lookat", at, who, a)
WALK = lambda at, dx, d: ("walk", at, "tumble", dx, d)

# ---------------------------------------------------------------- the water, the bubbles, the hippo
WL = 930                     # the water line where the hippo comes up (wfront's top)
HX = 1180                    # the hippo's place in the water hole
HS = .85
DEPTH = {"under": 400, "ears": 352, "eyes": 300, "nose": 228, "up": 150}
WF = lambda top=WL, pid="wf": prop(pid, lambda q: A.wfront(q, top), 0, 0, 1.0)
HIPPO = lambda st="under", x=HX, s=HS, hidden=False: prop("hp", A.hippo, x, WL + round(DEPTH[st] * s / HS), s, hidden)
BUB = lambda x=HX - 180, y=WL + 4, s=1.0, pid="bb", n=5, big=True: prop(pid, lambda q: A.bubbles(q, n, big), x, y, s, True)


def BUBBLE(at, pid="bb", n=5, rounds=2, gap=1.3):
    """the bubbles come up one after another, grow from the water and pop, `rounds` times"""
    out = [("show", at, pid)]
    for k in range(n):
        out.append(("fromto", at, "#{p}%s-b%d" % (pid, k), {"scale": 0, "opacity": 1, "transformOrigin": "50% 100%"},
                    {"scale": 1, "duration": .45, "delay": .18 * k, "repeat": rounds - 1, "repeatDelay": gap, "ease": "back.out(2)"}, "bubbles pop up on the water" if k == 0 else ""))
    return out


def POP(at, pid="bb", n=5): return ("to", at, ",".join("#{p}%s-b%d" % (pid, k) for k in range(n)), {"opacity": 0, "scale": 1.3, "transformOrigin": "50% 100%", "duration": .2, "stagger": .1}, "the bubbles pop")
def RISE(at, st, d=1.0, s=HS): return ("to", at, "#{p}hp_w", {"y": WL + round(DEPTH[st] * s / HS), "duration": d, "ease": "sine.out"}, "the hippo comes up a little more")
def SINK(at, d=1.2, s=HS): return ("to", at, "#{p}hp_w", {"y": WL + round(DEPTH["under"] * s / HS) + 20, "duration": d, "ease": "sine.in"}, "the hippo sinks under the water")
def HBOB(at, n=5): return ("to", at, "#{p}hp-b", {"y": -8, "duration": .6, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the hippo bobs in the water")
def EARS(at, n=3): return ("to", at, "#{p}hp-el,#{p}hp-er", {"rotation": 22, "transformOrigin": "50% 100%", "duration": .12, "yoyo": True, "repeat": 2 * n - 1}, "the hippo wiggles its ears")
def HBLINK(at): return ("to", at, "#{p}hp-lids", {"opacity": 1, "duration": .06, "yoyo": True, "repeat": 1, "repeatDelay": .14}, "the hippo blinks")
def NOSE(at, shut=True): return ("to", at, "#{p}hp-nos", {"scaleY": .12 if shut else 1, "transformOrigin": "50% 50%", "duration": .25}, "the hippo's nose closes" if shut else "the hippo's nose opens")
def PFF(at, pid="pf"): return [("show", at, pid), ("fromto", at, "#{p}%s-b0,#{p}%s-b1,#{p}%s-b2" % (pid, pid, pid), {"scale": .2, "opacity": 1, "transformOrigin": "50% 100%"}, {"scale": 1.2, "opacity": 0, "y": -60, "duration": .9, "stagger": .08, "ease": "power1.out"}, "pfff! a big breath")]
def RING(at): return [("to", at, "#{p}wf-ring", {"opacity": 1, "duration": .3}, "ripples ring round the hippo"),
                      ("fromto", at, "#{p}wf-ring", {"scale": .6, "transformOrigin": "50% 50%"}, {"scale": 1.3, "duration": 2.4, "ease": "sine.out"}, "")]
def MUNCH(at, n=6, pid="hp"): return ("to", at, "#{p}%s-jaw" % pid, {"opacity": 1, "y": 9, "duration": .19, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the hippo munches grass")
def HWALK(at, dx, d, pid="hp", dy=0): return [("to", at, "#{p}%s_w" % pid, {"x": "+=%d" % dx, "y": "+=%d" % dy, "duration": d, "ease": "none"}, "the hippo walks"),
                                              ("to", at, "#{p}%s-fl,#{p}%s-br" % (pid, pid), {"rotation": 10, "svgOrigin": "0 -110", "duration": .3, "yoyo": True, "repeat": int(d / .3) | 1}, ""),
                                              ("to", at, "#{p}%s-b" % pid, {"y": -6, "duration": .3, "yoyo": True, "repeat": int(d / .3) | 1}, "")]
def MFLAP(at, n=5): return ("to", at, "#{p}milo-wl,#{p}milo-wr", {"y": -30, "duration": .16, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Milo flaps his wings")

# Owner, Nov 17 8:25 PM: no voice is synthesized onto notes. The rhyme is SAID in a spoken shot, then the tune is played by the bells and the soft band.
# The tune's notes: chord tones over C G F C (bar by bar: G E G C | D B G | A C A F | G E C), checked by listen.py.
REFRAIN = {"bpm": 96, "chords": "C G F C", "outro_bars": 0, "style": "lullaby"}
SING_PLAY = dict(REFRAIN, lines=[{"text": "~ ~ ~ ~ ~ ~ ~", "notes": "G4:1 E4:1 G4:1 C5:1 D5:1 B4:1 G4:1", "rest": 1},      # blub, blub, bubbles, big and round, a hippo walks along the ground (C bar, G bar)
                                 {"text": "~ ~ ~ ~ ~ ~ ~", "notes": "A4:1 C5:1 A4:1 F4:1 G4:1 E4:1 C4:1", "rest": 1}])     # ears pop up, then eyes peek through, a nose goes pfff, hello to you (F bar, C bar)
TB = lambda b: round(0.12 + b * 60 / 96, 2)      # seconds into a tune shot of beat b of its tune
RHYME = "Blub, blub, bubbles, big and round, a hippo walking on the ground! Ears pop up, then eyes peek through, a nose goes pfff, and hello to you!"

# the end quiz: 4-6 questions about what the episode SHOWED (quiz.py); each with the line and word of its reveal
BANK = [
    {"q": "Why does a hippo stay in the water on a hot day? To keep cool, or to find toys?", "right": "COOL", "wrong": ["TOYS"],
     "rev": ("To keep cool! It is nice and cool in the water.", "KEEP COOL!")},
    {"q": "Where are a hippo's eyes, ears and nose? On top of its head, or on its tummy?", "right": "TOP", "wrong": ["TUMMY"],
     "rev": ("On top of its head! Up above the water.", "ON TOP!")},
    {"q": "Why did the hippo come up out of the water? To breathe, or to sing?", "right": "BREATHE", "wrong": ["SING"],
     "rev": ("To breathe! A hippo needs air, just like you.", "BREATHE!")},
    {"q": "How does a hippo get around under the water? It walks, or it flies?", "right": "WALKS", "wrong": ["FLIES"],
     "rev": ("It walks, right along the bottom!", "WALK, WALK!")},
    {"q": "What does a hippo eat when the sun goes down? Grass, or cake?", "right": "GRASS", "wrong": ["CAKE"],
     "rev": ("Grass! Munch, munch, all night long.", "GRASS!")},
]
QS = []
for _n, (_q, _o, _c) in enumerate(pick(EP["id"], BANK), 1):
    _b = next(b for b in BANK if b["q"] == _q)
    QS.append((_n, _q, _o, _c, _b["rev"]))

BANK_T = [TU(TX), MI(800, 520)]
EDGE = [TU(560, 1000), MI(900, 560)]      # Tumble at the very edge of the water, ankle-deep, his trunk over it
PERCH = [TU(TX), ONHEAD()]
SHADE = [TU(1300), MI(900, 640)]
TIP = (870, 990)                           # about where Tumble's trunk tip dips into the water (rig: tip about (330, -20) at .62 with the neck down 22)

SHOTS = [
    # ------------------------------------------------------------ HOOK: the promise on frame one: big bubbles in the middle of the water hole, Tumble already walking to it
    S("bubblehole", (980, 700, 1800), "Who is blowing bubbles in the water hole? Look, Tumble! Big, round bubbles, pop, pop, pop!", q=True, beat="hook", tag="hook: bubbles in the water hole",
      cam2=(1000, 720, 1640), actors=[TU(0), MI(700, 560)], hide=["milo"], props=[BUB(HX - 160, WL + 4, 1.3), WF()],
      fx=[*BUBBLE(0.02, rounds=4, gap=1.0), WALK(0.02, 420, 3.4), ("face", 0.02, "tumble", "wow"), FLAPE("w:Tumble!", 5), ("hop", "w:pop!", "tumble")],
      words=[("w:bubbles:2", "BIG BUBBLES!", .72, .26, .62, "sun"), ("w:pop,:1", "POP, POP, POP!", .72, .42, .55, "pill")]),
    S("bubblehole", TH("bubblehole", stage=[TU(TX)]), "Bubbles, right in the middle of my water hole! Somebody is down there. I want to meet them!", who="tumble", beat="hook", tag="Tumble: I want to meet them",
      actors=[TU(TX)], props=[BUB(980, 892, .6), WF()],
      fx=[("face", 0.02, "tumble", "wow"), LOOK(0.3, 8), *BUBBLE(0.3, rounds=2), ("face", "w:Somebody", "tumble", "happy"), FLAPE("w:meet", 5)],
      words=[("w:middle", "IN THE MIDDLE!", .74, .26, .55, "sun"), ("w:meet", "WHO IS IT?", .74, .42, .55, "pill")]),
    S("bubblehole", MB("bubblehole", 820, stage=BANK_T), "I'm Milo the bluebird, and Tumble the baby elephant is my friend. It's a hot, hot day, and somebody is making bubbles!", beat="hook", tag="hook: Milo",
      cam2=(MB("bubblehole", 820, stage=BANK_T)[0], MB("bubblehole", 820, stage=BANK_T)[1], 700), actors=BANK_T, hide=["tumble"],
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Milo", "milo"), ("fly", "w:elephant", "milo", 800, 450, 1.0), ("flap", "w:hot,", "milo", 4), ("fly", "w:somebody", "milo", 800, 540, 1.0), ("hop", "w:bubbles!", "milo")],
      words=[("w:Milo", "MILO!", .3, .3, .8, "sun"), ("w:elephant", "TUMBLE!", .8, .3, .6, "pill"), ("w:hot,", "A HOT DAY", .22, .46, .5, "pill"), ("w:bubbles!", "BUBBLES!", .8, .46, .6, "sun")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro, right after the hook, entering on a cut
    # ------------------------------------------------------------ GOAL, then OBSTACLE 1: wrong guesses: not Tumble's own tiny bubbles, not the rain
    S("bubblehole", WIDE, "So Tumble walks right to the edge of the water, dips the tip of his trunk in, and blows. Blub, blub!", trans="iris", beat="goal", tag="Tumble blows bubbles with his trunk",
      cam2=(1000, 620, 1760), actors=[TU(260, 1000), MI(700, 520)], props=[BUB(TIP[0], TIP[1], 1.0, "tb", 4, False), WF(985)],
      fx=[("face", 0.02, "tumble", "happy"), WALK(0.1, 300, 3.0), ("fly", 0.3, "milo", 900, 560, 2.8), LOOK("w:dips", 22),
          ("to", "w:dips", "#{p}tumble-trunk", {"scaleY": 1.3, "svgOrigin": "392 -430", "duration": .5}, "Tumble's trunk reaches down"), *BUBBLE("w:Blub,", "tb", 4, 3, .6)],
      words=[("w:Blub,", "BLUB, BLUB!", .26, .36, .6, "sun")]),
    S("bubblehole", (1000, 900, 900), "But Tumble's bubbles are tiny. The bubbles in the middle are big, big, big!", beat="obstacle1", tag="tiny bubbles, big bubbles",
      cam2=(1020, 905, 800), actors=EDGE, hide=["milo"], props=[BUB(TIP[0], TIP[1], 1.0, "tb", 4, False), BUB(1240, WL + 4, .9), WF(985)],
      fx=[LOOK(0.02, 22), ("to", 0.02, "#{p}tumble-trunk", {"scaleY": 1.3, "svgOrigin": "392 -430", "duration": .3}, ""), *BUBBLE(0.1, "tb", 4, 3, .6), *BUBBLE("w:middle", "bb", 5, 3, .9)],
      words=[("w:tiny.", "TINY", .4, .42, .5, "pill"), ("w:big,:1", "BIG, BIG, BIG!", .72, .3, .55, "sun")]),
    S("bubblehole", TH("bubblehole", stage=EDGE), "Those are not my bubbles at all. Maybe it's the rain, plip, plopping on the water?", who="tumble", beat="obstacle1", tag="Tumble: maybe the rain",
      actors=EDGE, hide=["milo"], props=[WF(985)],
      fx=[("face", 0.02, "tumble", "wow"), LOOK(0.2, 0), ("nod", "w:all.", "tumble"), LOOK("w:rain,", -16), ("face", "w:plip,", "tumble", "happy")],
      words=[("w:not", "NOT MINE!", .74, .26, .62, "pill"), ("w:rain,", "RAIN?", .74, .42, .7, "sun")]),
    S("savanna", (1100, 360, 1700), "So Milo flies up, up, up into the sky. But the sky is blue, and the sun is hot. There's not one cloud, so it isn't the rain.", trans="cut", beat="obstacle1", tag="up in the sky: not one cloud",
      cam2=(1200, 330, 1500), actors=[TU(620), MI(700, 700)], hide=["tumble"],
      fx=[("face", 0.02, "milo", "happy"), ("fly", 0.05, "milo", 1100, 420, 2.6), MFLAP(0.1, 9), ("fly", "w:sun", "milo", 1260, 380, 2.0), ("face", "w:cloud,", "milo", "wow")],
      words=[("w:blue,", "BLUE SKY", .3, .3, .55, "sun"), ("w:cloud,", "NO CLOUDS!", .3, .46, .5, "pill")]),
    # ------------------------------------------------------------ OBSTACLE 2: can't see: the water is brown and muddy; the bubbles move across
    S("bubblehole", (1080, 700, 1500), "So Milo swoops over the water, to peek at who is under it. But the water is brown and muddy. He can't see under it at all!", trans="cut", beat="obstacle2", tag="Milo swoops over the muddy water",
      cam2=(1120, 720, 1360), actors=[TU(TX), MI(500, 520)], props=[WF()],
      fx=[("face", 0.02, "milo", "happy"), ("fly", 0.05, "milo", 1100, 780, 3.0), LOOK(0.3, 8), ("fly", "w:muddy.", "milo", 1400, 760, 2.4), ("face", "w:can't", "milo", "wow")],
      words=[("w:peek", "PEEK...", .5, .22, .6, "pill"), ("w:muddy.", "SO MUDDY!", .5, .34, .6, "sun"), ("w:can't", "CAN'T SEE!", .5, .46, .6, "pill")]),
    S("bubblehole", MB("bubblehole", 900, stage=[TU(TX), MI(1300, 760)]), "All I can see is brown water. But look, Tumble, the bubbles are moving. Blub, blub, over here. Blub, blub, over there!", beat="obstacle2", tag="Milo: the bubbles are moving",
      actors=[TU(TX), MI(1300, 760)], hide=["tumble"], props=[BUB(1060, WL + 4, .8, "b1"), BUB(1500, WL + 10, .8, "b2"), WF()],
      fx=[("face", 0.02, "milo", "wow"), *BUBBLE("w:moving.", "b1", 5, 1), *BUBBLE("w:there!", "b2", 5, 2, .8), ("hop", "w:here.", "milo"), ("hop", "w:there!", "milo"), ("face", "w:look,", "milo", "happy")],
      words=[("w:moving.", "MOVING!", .74, .26, .62, "sun")]),
    S("bubblehole", (1100, 820, 1400), "The bubbles go all the way across the water hole, from one side to the other. Somebody is moving down there!", beat="obstacle2", tag="the bubbles go across",
      cam2=(1100, 810, 1260), actors=[TU(TX)], hide=["milo", "tumble"],
      props=[BUB(760, WL + 6, .8, "c1"), BUB(1060, WL + 4, .8, "c2"), BUB(1360, WL + 4, .8, "c3"), BUB(1620, WL + 8, .8, "c4"), WF()],
      fx=[*BUBBLE(0.2, "c1", 5, 1), *BUBBLE(1.6, "c2", 5, 1), *BUBBLE("w:side", "c3", 5, 1), *BUBBLE("w:other.", "c4", 5, 2)],
      words=[("w:across", "ALL THE WAY ACROSS", .5, .26, .5, "sun")]),
    # ------------------------------------------------------------ OBSTACLE 3: too hot: Tumble goes to the shade, and when he comes back the bubbles have stopped
    S("bubblehole", TH("bubblehole", stage=BANK_T), "Phew! The sun is so hot. My ears are flapping and flapping. I need some shade, just for a little while.", who="tumble", beat="obstacle3", tag="Tumble: so hot",
      actors=BANK_T, hide=["milo"], props=[WF()],
      fx=[("face", 0.02, "tumble", "sleepy"), FLAPE("w:hot.", 9), LOOK("w:shade,", -8), ("nod", "w:while.", "tumble")],
      words=[("w:hot.", "SO HOT!", .74, .26, .7, "sun")]),
    S("acacia", WIDE, "So Tumble walks to the big acacia tree, and stands in its cool, dark shade. Milo rests on a branch above him.", trans="iris", beat="obstacle3", tag="the acacia's shade",
      cam2=(1100, 600, 1700), actors=[TU(700), MI(500, 600)],
      fx=[("face", 0.02, "tumble", "happy"), WALK(0.1, 600, 4.0), ("fly", 0.3, "milo", 1240, 420, 3.6), FLAPE("w:shade.", 3), ("face", "w:shade.", "tumble", "sleepy")],
      words=[("w:shade.", "COOL SHADE", .3, .3, .55, "sun")]),
    S("acacia", TH("acacia", stage=SHADE), "Ahh, that's better. When it's hot, I like cool shade, and cool water too. Now, back to the bubbles!", who="tumble", beat="obstacle3", tag="Tumble: cool shade",
      actors=SHADE, hide=["milo"],
      fx=[("face", 0.02, "tumble", "sleepy"), ("nod", "w:better.", "tumble"), ("face", "w:water", "tumble", "happy"), FLAPE("w:back", 3), ("hop", "w:bubbles!", "tumble")],
      words=[("w:water", "COOL WATER", .74, .3, .55, "pill")]),
    S("bubblehole", (1000, 760, 1800), "But when Tumble comes back, the bubbles have stopped. The water hole is flat and still. Nobody is there.", trans="cut", beat="obstacle3", tag="the bubbles have stopped",
      cam2=(1020, 760, 1700), actors=[TU(60), ONHEAD(60)], props=[WF()],
      fx=[WALK(0.05, 300, 2.6), ("to", 0.05, "#{p}milo_w", {"x": "+=300", "duration": 2.6, "ease": "none"}, "Milo rides along on Tumble"), ("face", "w:stopped.", "tumble", "wow"), LOOK("w:flat", 10), ("face", "w:Nobody", "tumble", "sad")],
      words=[("w:stopped.", "NO BUBBLES", .62, .26, .55, "pill"), ("w:still.", "SO STILL", .62, .4, .55, "sun")]),
    # ------------------------------------------------------------ LOW MOMENT: a little sad (nobody cries; Milo comes close)
    S("bubblehole", TH("bubblehole", stage=PERCH), "The bubbles are gone. Maybe they went away, and I never even said hello.", who="tumble", beat="low", tag="Tumble: they went away",
      actors=PERCH, hide=["milo"], props=[WF()],
      fx=[("face", 0.02, "tumble", "sad"), LOOK(0.1, 14), ("to", 0.3, "#{p}tumble-ear", {"rotation": -10, "svgOrigin": EAR, "duration": .8}, "Tumble's ears droop"), ("nod", "w:hello.", "tumble")],
      words=[("w:gone.", "ALL GONE", .74, .26, .6, "pill")]),
    S("bubblehole", (620, 620, 1100), "Milo flutters down beside Tumble, and leans in close. Oh, Tumble. We looked so hard. Let's rest here, by the water, together.", beat="low", tag="Milo: let's rest together",
      cam2=(620, 630, 980), actors=[TU(TX), ("milo", "milo", TX + 400, GND + 12, .42)], props=[WF()],
      fx=[("face", 0.02, "tumble", "sad"), ("face", 0.02, "milo", "happy"), ("fromto", "w:flutters", "#{p}milo_w", {"y": "-=200"}, {"y": "+=200", "duration": .8, "ease": "power1.out"}, "Milo flutters down beside Tumble"),
          ("hop", "w:close.", "milo"), LOOK("w:rest", 4), ("face", "w:together.", "tumble", "happy")],
      words=[("w:together.", "TOGETHER", .8, .24, .6, "sun")]),
    # ------------------------------------------------------------ SOLUTION: Tumble's idea: a hot day, and everybody needs air: they will come up to breathe
    S("bubblehole", TH("bubblehole", stage=PERCH), "Milo, wait! It's so hot today. Maybe somebody went in the water, to keep cool, like me. And everybody needs air. If we watch, they'll come up to breathe!", who="tumble", beat="solution", tag="Tumble's idea: they will come up to breathe",
      actors=PERCH, hide=["milo"], props=[WF()],
      fx=[("face", 0.02, "tumble", "wow"), LOOK(0.02, 0), FLAPE("w:hot", 3), ("face", "w:cool,", "tumble", "happy"), ("trunk", "w:air.", "tumble", -100, .5), ("trunk", "w:watch,", "tumble", 0, .5), ("hop", "w:breathe!", "tumble")],
      words=[("w:cool,", "KEEP COOL", .74, .26, .55, "pill"), ("w:air.", "AIR!", .74, .42, .8, "sun")]),
    S("bubblehole", WIDE, "So Tumble stands at the edge, nice and quiet, with Milo on his head. They watch the middle of the water hole.", trans="iris", beat="solution", tag="watching the middle",
      cam2=(1000, 620, 1760), actors=PERCH, props=[HIPPO("under"), WF()],
      fx=[("face", 0.02, "tumble", "happy"), LOOK(0.2, 8), FLAPE("w:quiet,", 3), ("hop", "w:watch", "milo"), ("nod", "w:hole.", "tumble")],
      words=[("w:quiet,", "SO QUIET", .5, .26, .55, "pill")]),
    S("bubblehole", (HX - 40, WL - 60, 900), "Then, two little ears pop up. Then two round eyes. Then a big nose. Pfff!", beat="solution", tag="ears, eyes, a nose: pfff!",
      cam2=(HX - 60, WL - 70, 780), actors=PERCH, hide=["tumble", "milo"],
      props=[HIPPO("under"), prop("pf", lambda q: A.bubbles(q, 3, True), HX - 330, WL - 30, .5, True), WF()],
      fx=[RISE("w:ears", "ears", .8), EARS("w:up.", 3), RISE("w:eyes.", "eyes", .9), HBLINK("w:round"), RISE("w:nose.", "nose", .9), NOSE(0.02, True), NOSE("w:Pfff!", False), *PFF("w:Pfff!"), *RING("w:ears")],
      words=[("w:ears", "EARS!", .36, .22, .6, "sun"), ("w:eyes.", "EYES!", .6, .22, .6, "sun"), ("w:Pfff!", "PFFF!", .8, .3, .8, "pill")]),
    S("bubblehole", (1000, 760, 1500), "Up comes a big, round hippo, with water running off her back! She blinks at Tumble, and wiggles her ears.", beat="solution", tag="a hippo comes up",
      cam2=(1020, 770, 1380), actors=PERCH, props=[HIPPO("nose"), WF()],
      fx=[RISE(0.1, "up", 1.4), HBOB(1.6, 4), HBLINK("w:blinks"), EARS("w:wiggles", 3), ("face", "w:hippo,", "tumble", "wow"), *RING(0.1)],
      words=[("w:hippo,", "A HIPPO!", .5, .26, .7, "sun")]),
    S("bubblehole", TH("bubblehole", stage=PERCH), "A hippo! Hello, Hippo! Was it you, blowing bubbles? Were you keeping cool, down there?", who="tumble", beat="solution", tag="Tumble: was it you?",
      actors=PERCH, hide=["milo"], props=[HIPPO("up"), WF()],
      fx=[("face", 0.02, "tumble", "wow"), LOOK(0.2, 8), ("face", "w:Hello,", "tumble", "happy"), FLAPE("w:Hello,", 5), ("trunk", "w:you,", "tumble", -60, .4), ("trunk", "w:cool,", "tumble", 0, .4), HBOB(0.1, 6)],
      words=[("w:Hello,", "HELLO, HIPPO!", .74, .26, .5, "sun")]),
    # ------------------------------------------------------------ the facts, as the hippo shows them
    S("bubblehole", (HX - 60, WL - 120, 1000), "Hippos spend most of the hot day in the water. It keeps them nice and cool.", beat="fact", tag="fact: in the water to keep cool",
      cam2=(HX - 60, WL - 120, 880), actors=PERCH, hide=["tumble", "milo"], props=[HIPPO("up"), WF()],
      fx=[HBOB(0.1, 7), HBLINK("w:day"), *RING("w:water."), EARS("w:cool.", 2)],
      words=[("w:hot", "HOT DAY", .56, .2, .5, "sun"), ("w:cool.", "KEEP COOL!", .82, .2, .5, "pill")]),
    S("bubblehole", (HX - 200, WL - 60, 760), "Look at the top of her head. Her eyes, her ears, and her nose are all up on top.", beat="fact", tag="fact: eyes, ears and nose on top",
      cam2=(HX - 200, WL - 60, 700), actors=PERCH, hide=["tumble", "milo"], props=[HIPPO("nose"), WF()],
      fx=[HBOB(0.1, 9), ("to", "w:eyes,", "#{p}hp-lids", {"opacity": 0, "duration": .1}, ""), HBLINK("w:eyes,"), EARS("w:ears,", 3),
          ("to", "w:nose", "#{p}hp-nos", {"scale": 1.4, "transformOrigin": "50% 50%", "duration": .25, "yoyo": True, "repeat": 3}, "the hippo's nose pulses"), EARS("w:top.", 2)],
      words=[("w:eyes,", "EYES", .36, .22, .5, "sun"), ("w:ears,", "EARS", .58, .22, .5, "sun"), ("w:nose", "NOSE", .16, .46, .5, "sun"), ("w:top.", "ON TOP!", .84, .24, .5, "pill")]),
    S("bubblehole", (HX - 40, WL - 140, 1200), "So she can see, hear and breathe, while her big body stays under the water!", beat="fact", tag="fact: see, hear and breathe",
      cam2=(HX - 60, WL - 120, 1060), actors=PERCH, hide=["tumble", "milo"], props=[HIPPO("nose"), WF()],
      fx=[HBOB(0.1, 6), HBLINK("w:see,"), EARS("w:hear", 2), ("to", "w:breathe,", "#{p}hp-nos", {"scale": 1.4, "transformOrigin": "50% 50%", "duration": .25, "yoyo": True, "repeat": 3}, "the hippo's nose pulses"),
          ("to", "w:body", "#{p}wf-ring", {"opacity": 1, "duration": .3}, "ripples ring round the hippo")],
      words=[("w:see,", "SEE, HEAR, BREATHE!", .5, .2, .5, "sun"), ("w:under", "UNDER THE WATER", .5, .72, .45, "pill")]),
    S("bubblehole", (HX - 100, WL - 40, 900), "Now she sinks down. Under the water, her nose and ears close up tight, to keep the water out.", beat="fact", tag="fact: nose and ears close",
      cam2=(HX - 100, WL - 30, 800), actors=PERCH, hide=["tumble", "milo"], props=[HIPPO("nose"), BUB(HX - 220, WL + 4, .7), WF()],
      fx=[NOSE("w:sinks", True), ("to", "w:sinks", "#{p}hp-el,#{p}hp-er", {"scaleY": .5, "transformOrigin": "50% 100%", "duration": .3}, "the hippo's ears fold shut"), SINK("w:down.", 1.6), *BUBBLE("w:Under", "bb", 5, 2), *RING("w:tight,")],
      words=[("w:close", "CLOSED TIGHT", .74, .26, .55, "pill")]),
    S("paper_blue", (960, 560, 1700), "And under the water, a hippo doesn't really swim. She walks along the bottom! Walk, walk, walk, across the water hole.", beat="fact", tag="fact: hippos walk along the bottom",
      cam2=(940, 560, 1560), props=[prop("cw", A.cutaway, 960, 560, 1.0)],
      fx=[("to", 0.3, "#{p}cw-hip", {"x": "-=460", "duration": 7.0, "ease": "none"}, "the hippo walks along the bottom"),
          ("to", 0.3, "#{p}cwh-fl,#{p}cwh-br", {"rotation": 10, "svgOrigin": "0 -110", "duration": .35, "yoyo": True, "repeat": 19}, "her legs step"),
          ("to", 0.3, "#{p}cwh-bl,#{p}cwh-fr", {"rotation": -10, "svgOrigin": "0 -110", "duration": .35, "yoyo": True, "repeat": 19}, ""),
          *[("fromto", round(.5 + .35 * k, 2), "#{p}cw-c%d" % k, {"y": 0, "opacity": 0}, {"y": -150, "opacity": 1, "duration": 1.6, "repeat": 3, "ease": "sine.out"}, "bubbles rise" if k == 0 else "") for k in range(5)],
          ("to", 0.3, "#{p}cw-c0,#{p}cw-c1,#{p}cw-c2,#{p}cw-c3,#{p}cw-c4", {"x": "-=420", "duration": 7.0, "ease": "none"}, "")],
      words=[("w:walks", "WALK, WALK!", .3, .22, .55, "sun"), ("w:bottom!", "ALONG THE BOTTOM", .7, .22, .45, "pill")]),
    S("paper_blue", (900, 600, 1300), "A hippo can hold her breath for up to five minutes. Then, up she comes, to take a big breath of air.", beat="fact", tag="fact: hold her breath, then up to breathe",
      cam2=(860, 560, 1180), props=[prop("cw", A.cutaway, 960, 560, 1.0)],
      fx=[("to", 0.02, "#{p}cw-hip", {"x": "-=300", "duration": .01}, ""), ("to", 0.02, "#{p}cw-c0,#{p}cw-c1,#{p}cw-c2,#{p}cw-c3,#{p}cw-c4", {"opacity": 0, "duration": .01}, ""), ("to", "w:Then,", "#{p}cw-hip", {"y": "-=240", "duration": 1.6, "ease": "sine.out"}, "the hippo rises to the top"),
          ("to", "w:five", "#{p}cw", {"scale": 1.02, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 3}, "")],
      words=[("w:five", "UP TO 5 MINUTES", .62, .66, .5, "sun"), ("w:air.", "AIR!", .8, .3, .7, "pill")]),
    S("bubblehole", TH("bubblehole", stage=PERCH), "So that's why the bubbles moved across my water hole! You were walking along the bottom, all along.", who="tumble", beat="fact", tag="Tumble: so that's why",
      actors=PERCH, hide=["milo"], props=[HIPPO("up"), WF()],
      fx=[("face", 0.02, "tumble", "wow"), LOOK(0.2, 8), ("face", "w:why", "tumble", "happy"), FLAPE("w:walking", 5), ("hop", "w:along.", "tumble"), HBOB(0.1, 6)],
      words=[("w:why", "SO THAT'S WHY!", .74, .26, .5, "sun")]),
    # ------------------------------------------------------------ the song moment: Tumble SAYS the rhyme, then the tune on instruments
    S("bubblehole", (900, 700, 1500), RHYME, who="tumble", beat="solution", tag="the bubble rhyme",
      cam2=(920, 710, 1400), actors=PERCH, props=[HIPPO("up"), BUB(HX - 180, WL + 4, .7), WF()],
      fx=[("face", 0.02, "tumble", "happy"), ("nod", "w:round,", "tumble"), *BUBBLE("w:Blub,:1", "bb", 5, 2), EARS("w:Ears", 3), HBLINK("w:eyes"), ("hop", "w:you!", "milo"), HBOB(0.1, 8)],
      words=[("w:round,", "BIG AND ROUND!", .5, .24, .5, "sun"), ("w:Ears", "EARS, EYES, NOSE!", .5, .24, .5, "pill")]),
    S("bubblehole", WIDE, who="", sing=SING_PLAY, beat="song", tag="song: the bubble tune", cam2=(1000, 620, 1760),
      actors=PERCH, props=[HIPPO("up"), BUB(HX - 180, WL + 4, .8, "bb"), BUB(HX + 320, WL + 6, .6, "bc"), WF()],
      fx=[*BUBBLE(TB(0), "bb", 5, 3, 1.2), *BUBBLE(TB(4), "bc", 5, 3, 1.2), HBOB(0.1, 8), EARS(TB(4), 2), EARS(TB(12), 2),
          ("hop", TB(2), "milo"), ("hop", TB(6), "milo"), ("hop", TB(12), "milo"),
          ("to", TB(0), "#{p}tumble", {"y": "-=10", "duration": 60 / 96, "yoyo": True, "repeat": 15, "ease": "sine.inOut"}, "Tumble bobs to the tune"),
          ("word", TB(0), "BLUB, BLUB!", {"x": 1100, "y": 560, "size": 60, "cls": "sun", "hold": 4.4})],
      words=[(TB(8), "HELLO, HIPPO!", .6, .3, .55, "pill")]),
    # ------------------------------------------------------------ WARM ENDING: at sunset the hippo walks out to eat grass; the water hole is flat: the callback
    S("hole_gold", WIDE, "When the sun goes down, the hippo walks out of the water, up the bank, to find some grass. At sunset, hippos leave the water to eat.", trans="iris", beat="ending", tag="the hippo walks out at sunset",
      cam2=(1040, 620, 1760), actors=PERCH, props=[prop("gp", A.grasspatch, 1760, 990, 1.0), prop("hp", A.hippo_r, 1180, WL + 228, HS), WF()],
      fx=[("face", 0.02, "tumble", "happy"), *HWALK("w:walks", 300, 5.0, dy=-170), LOOK("w:bank,", 6), ("hop", "w:grass.", "milo"), FLAPE("w:sunset,", 3)],
      words=[("w:sunset,", "SUNSET", .5, .24, .6, "sun")]),
    S("hole_gold", (1500, 800, 1100), "Munch, munch, munch! Hippos eat grass at night, and lots of it.", beat="ending", tag="the hippo munches grass",
      cam2=(1500, 810, 1000), actors=PERCH, hide=["tumble", "milo"], props=[prop("gp", A.grasspatch, 1950, 990, 1.0), prop("hp", A.hippo_r, 1640, 990, .8)],
      fx=[MUNCH(0.1, 10), ("to", 0.1, "#{p}hp-head", {"rotation": 10, "svgOrigin": "-150 -250", "duration": .6}, "the hippo lowers her head to the grass"), HBLINK("w:night,"), EARS("w:lots", 2)],
      words=[("w:Munch,:1", "MUNCH, MUNCH!", .2, .26, .5, "sun"), ("w:night,", "AT NIGHT", .2, .4, .5, "pill")]),
    S("hole_gold", (900, 760, 1500), "Back in the water hole, there are no more bubbles. The water is flat and gold in the sunset.", beat="ending", tag="the water hole is flat",
      cam2=(920, 770, 1400), actors=PERCH, props=[WF()],
      fx=[("face", 0.02, "tumble", "happy"), LOOK(0.2, 10), ("nod", "w:bubbles.", "tumble"), ("hop", "w:gold", "milo")],
      words=[("w:bubbles.", "NO BUBBLES", .62, .26, .55, "pill")]),
    S("hole_gold", TH("hole_gold", stage=PERCH), "Today I saw big bubbles in my water hole, and now I know who blew them. A hippo, keeping cool!", who="tumble", beat="ending", tag="Tumble: now I know",
      actors=PERCH, hide=["milo"],
      fx=[("face", 0.02, "tumble", "happy"), LOOK(0.2, 6), ("nod", "w:know", "tumble"), FLAPE("w:hippo,", 5)],
      words=[("w:know", "NOW I KNOW!", .74, .26, .6, "sun")]),
    S("hole_gold", MB("hole_gold", 820, stage=[TU(TX), MI(800, 560)]), "And you found her, Tumble, by thinking about the hot sun, and the air everybody needs.", beat="ending", tag="Milo: you found her by thinking",
      actors=[TU(TX), MI(800, 560)], hide=["tumble"], fx=[("face", 0.02, "milo", "happy"), ("hop", "w:found", "milo"), ("flap", "w:thinking", "milo", 4), ("hop", "w:needs.", "milo")],
      words=[("w:thinking", "GOOD THINKING!", .3, .3, .5, "pill")]),
    S("hole_gold", TH("hole_gold", stage=PERCH), "Goodnight, Hippo! Tomorrow, when the sun is hot, I'll watch for your bubbles again.", who="tumble", beat="ending", tag="Tumble: goodnight, Hippo",
      actors=PERCH, hide=["milo"], fx=[("face", 0.02, "tumble", "happy"), LOOK(0.2, 4), ("trunk", "w:Goodnight,", "tumble", -60, .5), ("trunk", "w:Tomorrow,", "tumble", 0, .5), ("nod", "w:again.", "tumble")],
      words=[("w:Goodnight,", "GOODNIGHT!", .74, .26, .66, "sun")]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember about our hippo friend?", beat="quiz", part=0, tag="quiz time",
          words=[("w:Quiz", "QUIZ TIME!", .36, .3, 1.1, "sun")], fx=[("hop", "w:Quiz", "milo"), ("hop", "w:remember", "milo"), ("hop", "w:friend?", "milo")])]
for n, question, options, correct, (line, word) in QS:
    last = question.split()[-1]
    QUIZ.append(S("bubblehole", (HX - 60, WL - 160, 1300), question, q=True, beat="quiz", part=0, tag=f"quiz {n}", pause=3.2, actors=PERCH, hide=["tumble", "milo"],
                  props=[HIPPO("up"), WF()], fx=[HBOB(0.2, 8), EARS(1.0, 2), HBLINK(1.6), EARS(4.0, 2), HBLINK(5.5), ("signs", f"w:{last}", options, correct, "wait:2.0")]))
    QUIZ.append(S("bubblehole", (HX - 60, WL - 120, 1000), line, beat="quiz", part=0, tag=f"quiz {n}: {options[correct].lower()}", actors=PERCH, hide=["tumble", "milo"],
                  cam2=(HX - 60, WL - 120, 900), props=[HIPPO("up"), WF()],
                  fx=[HBOB(0.1, 4), EARS(0.6, 2)],
                  words=[(f"w:{line.split()[0]}", word, .74, .22, .6, "sun")]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("hole_gold", WIDE, "What a bubbly, splashy day. Thank you, Tumble, for your clever idea!", beat="ending", tag="goodbye friends",
      cam2=(960, 620, 1760), actors=PERCH, props=[prop("gp", A.grasspatch, 1780, 990, .8), prop("hp", A.hippo_r, 1540, 990, .5)],
      fx=[("face", 0.02, "tumble", "happy"), ("hop", "w:Thank", "milo"), FLAPE("w:clever", 5), MUNCH(0.2, 8)],
      words=[("w:Thank", "THANK YOU, TUMBLE!", .5, .22, .5, "sun")]),
    # the goodbye asks to like and subscribe (owner, Nov 27 2026 7:29 PM): Milo alone, the last shot before the closing intro (za_ep61's push-in and flaps)
    S("zoo_eve", (1180, 400, 1100), SUBSCRIBE_LINE, beat="ending", tag="goodbye: like and subscribe", cam2=(1180, 390, 860),
      fx=[("face", 0.02, "milo", "happy"), ("hop", "w:Thank", "milo"), ("flap", "w:like", "milo", 4), ("hop", "w:subscribe,", "milo"), ("flap", "w:supporting", "milo", 4)],
      words=[("w:Thank", "THANK YOU!", .8, .2, .8, "sun")]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]

# thumbnail (thumb.py): one object: big bubbles on the water by a hippo's head just above it (ears, eyes, nose); 2 words, none of the title's words
THUMBS = {
    "za_ep63": {"place": "bubblehole", "cam": (1200, 760, 1300), "actors": [],
                "props": [(A.thumb_hole, 1300, 880, .9)],
                "words": [("BLUB, BLUB!", 980, 190, 150, "sun", -4)]},
}
