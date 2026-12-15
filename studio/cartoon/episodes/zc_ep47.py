"""zc_ep47: "Why Do Wild Elephants Sleep Standing Up?" - a cartoon fact lesson (2D, Savanna week: Tumble the baby elephant and Mama), the
FIRST lesson told by FLOW (docs/CARTOON_RUN.md "FLOW", owner Dec 14 2026 9:33 PM): one story without stopping, no answer signs and no
thinking pauses inside it, ONE quiz of 2-3 questions drawn by quiz.pick at the end. Also "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND
SUBSCRIBE", "A fact lesson and its three Shorts", and the 3D music-and-sync process ("beat").

The story: one day and one night on the savanna. Cold open on the promise: Mama elephant asleep on her feet under the moon. Milo says his name,
the main intro. Part 1 (the afternoon): Tumble is sleepy and lies down for a nap in the shade (young elephants may lie down to sleep at any
time, day or night); Mama stays standing; Tumble asks when SHE sleeps; "late at night" - so Tumble wants to stay up and see it. Part 2 (the
night): sunset, the moon, the grown-ups still awake (they sleep mostly in the early hours, before dawn); then Mama's eyes close, the end of her
trunk rests on the ground: asleep, standing up; Auntie too (the herd often sleeps and wakes together); Tumble tries to sleep standing up,
wobbles and lies down again, snug beside Mama. Part 3 (before dawn to sunrise): Mama is soon awake again: about two hours of sleep a day; she
lies down to sleep only every third or fourth night; some nights no sleep at all; the sun comes up, the herd wakes; callback to the first
scene: Tumble takes another nap, any time is nap time for a little elephant. Quiz (drawn from BANK), goodbye, like-and-subscribe, intro.
Tumble and Mama speak (their voices as in za_ep57 and za_ep01-03). Nobody is hurt, lost, scared or alone; nobody is kept from sleeping.

FACTS, read at the source on Dec 15 2026, about 2:15-2:25 AM ET (pages found by a web search and read by the session's page reader, which quoted
these verbatim, each under 125 characters; all seven loaded, the PMC and SDZWA library pages partly as summaries: only their verbatim quotes are used):
 [SN]   Science News, Wild elephants clock shortest shut-eye recorded for mammals (sciencenews.org): "The elephants get by just fine on about two
        hours of sleep a day."; "Much of that shut-eye comes while standing up"; "the animals sleep lying down only once every three or four days";
        "the elephants' ability to skip a night's sleep without needing extra naps later"
 [SNE]  Science News Explores, Wild elephants sleep only two hours a night: "The animals lie down to sleep only once every three to four nights."
 [SD]   ScienceDaily (University of the Witwatersrand release, Mar 2 2017): "the two matriarch elephants slept only two hours per day on average";
        "could sleep while standing up, or while lying down"; "this sleep occurred mostly in the early hours of the morning, well before dawn"
 [PMC]  Gravett et al. 2017, PLoS ONE (pmc.ncbi.nlm.nih.gov/articles/PMC5382951): "had an average daily total sleep time of 2 h"; "only exhibited
        recumbent sleep every third or fourth day"; "mostly between 02:00 and 06:00"; standing rest "with the end of their trunk resting on the
        ground and usually with their eyes closed"
 [TC]   The Conversation, Why it's so important to understand how elephants sleep: "wild elephants mostly slept standing up"; "there were nights
        when they didn't sleep at all"
 [EV]   ElephantVoices, The Elephant Ethogram, Lie-Down: "Immature elephants may Lie-Down to sleep at any time of the day or night"; "older
        elephants are more likely to Lie-Down to sleep at night"
 [SDZ]  San Diego Zoo Wildlife Alliance Library, African elephant fact sheet, Behavior (ielc.libguides.com/sdzg): "For groups, sleeping and waking
        often synchronized within the herd"; "May sleep at night lying down, but usually rest standing up during the day"
 Said as: wild elephants sleep only about two hours a day [SN, SD, PMC]; much of their sleep is standing up [SN, TC, SD]; when Mama sleeps standing
 her eyes close and the end of her trunk rests on the ground [PMC]; they sleep mostly in the early hours of the morning, long before the sun comes
 up [SD, PMC]; a wild elephant lies down to sleep only every third or fourth night [SN, SNE, PMC, SD]; some nights they do not sleep at all [TC,
 SN]; little elephants can lie down to sleep at any time, in the day or in the night [EV]; often the whole herd sleeps and wakes at the same time
 [SDZ]; in the day Mama rests standing up [SDZ].
 Read but NOT said: zoo elephants sleep about four hours, the 46 or 48 hours without sleep, REM sleep, the study's collars, which side they lie on,
 leaning on trees (only a hypothesis on the pages), "the least of any mammal" (the pages say "recorded", the film does not compare).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3
import art_za_ep21                # acacia, waterhole (read only)
import art_zc_ep47 as A           # savdusk, savnight, acacnight, savdawn, tumble_nap, clockboard, nightsboard, zzz, mama_asleep
from kit import Kit, prop, W
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE
from quiz import pick


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption band
    (zc_ep46's helper: no word left of fx .3 above fy .3; words between fy .2 and .78, placed from the LAST camera of a push-in; 9:16 words for the END
    camera and never above .3 of the 9:16 height, under the two-line title band)."""
    ws = kw.pop("words", ())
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
        pc, pc2 = kw.get("pcam"), kw.get("pcam2")
        if isinstance(pc, tuple) and isinstance(pc2, tuple) and pc2 != pc:
            pf = w[6] if len(w) > 6 else (.5, .34); pk = w[7] if len(w) > 7 else min(w[4] if len(w) > 4 else 1.0, 1.2)
            pf = (pf[0], max(.3, pf[1]))
            pw, pw2 = pc[2] * 9 / 16, pc2[2] * 9 / 16
            X = pc2[0] + (pf[0] - .5) * pw2; Y = pc2[1] + (pf[1] - .5) * pc2[2]
            pf = (round(.5 + (X - pc[0]) / pw, 3), round(.5 + (Y - pc[1]) / pc[2], 3))
            while len(w) < 8: w.append({4: 1.0, 5: "", 6: (.5, .34), 7: 1.0}[len(w)])
            w[6], w[7] = pf, pk * pw2 / pw
        if len(w) > 6 and w[6][1] < .3 and not (isinstance(pc, tuple) and isinstance(pc2, tuple) and pc2 != pc): w[6] = (w[6][0], .3)
        out.append(tuple(w))
    return _kit.S(place, cam, say, words=out, **kw)


EP = {"id": "zc_ep47", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "cast": {"milo": {"voice": "af_heart", "speed": .8}, "tumble": {"voice": "am_puck", "speed": .85, "pitch": 5, "formant": 1.16, "gain": .66},
               "mama": {"voice": "bf_emma", "speed": .8, "gain": .8}},
      "title": "Why Do Wild Elephants Sleep Standing Up?", "thumb_text": "SHH!", "series": "Animal Facts with Milo",
      "description": ("Why do wild elephants sleep standing up? Mama elephant's eyes are closed under the moon... is she asleep on her feet? Stay up "
                      "for one whole night on the savanna with Milo the bluebird and Tumble the baby elephant: a gentle bedtime animal story for "
                      "ages 2-6, with a little quiz at the end.\n"
                      "Kids see that little elephants can lie down for a nap at any time, day or night; that wild elephants sleep mostly in the "
                      "early hours of the morning, often the whole herd together, and much of the time standing up, with the end of the trunk "
                      "resting on the ground; that they sleep only about two hours a day, lie down to sleep only every third or fourth night, "
                      "and some nights do not sleep at all.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nScience News (Wild elephants clock shortest shut-eye recorded for mammals); Science News "
                      "Explores (Wild elephants sleep only two hours a night); University of the Witwatersrand via ScienceDaily (2017); Gravett et "
                      "al. 2017, PLoS ONE; The Conversation (Why it's so important to understand how elephants sleep); ElephantVoices (The "
                      "Elephant Ethogram: Lie-Down); San Diego Zoo Wildlife Alliance Library (African elephant fact sheet)."),
      "tags": ["why do elephants sleep standing up", "how do elephants sleep", "elephant sleep", "baby elephant", "elephants for kids",
               "elephant facts for kids", "bedtime story for kids", "savanna animals for kids", "animal facts for kids", "learning videos for toddlers",
               "preschool", "Tumble the baby elephant", "Milo the bluebird", "The Animated Zoo"]}

# ------------------------------------------------------------------ stages
G = 930
TU = lambda x, y=G, s=.6, f=False, k="tumble", a="tumble": (a, k, x, y, s, f)
TN = lambda x, y=G, s=.6, f=False: ("tnap", "tumble_nap", x, y, s, f)          # Tumble lying down
MA = lambda x, y=G, s=.88, f=True: ("mama", "elephant", x, y, s, f)
AU = lambda x, y=G - 30, s=.55, f=True: ("aunt", "elephant", x, y, s, f)
MI = lambda x, y, s=.55, fly=False: ("milo", "milo", x, y, s, False, fly)
STAGES = {
    "acacia":    [TU(420), TN(420), MA(1320), MI(810, 470, .5, True)],
    "savdusk":   [TU(420), MA(1320), MI(810, 470, .5, True)],
    "savnight":  [TU(420), TN(420), MA(1320), AU(1880), MI(810, 470, .5, True)],
    "acacnight": [TU(420), TN(420), MA(1320), MI(810, 470, .5, True)],
    "savdawn":   [TU(420), TN(420), MA(1320), AU(1880), MI(810, 470, .5, True)],
    "zoo": [("milo", "milo", 960, 940, 1.1)], "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    "paper": [], "paper_blue": [], "paper_pink": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))

# ------------------------------------------------------------------ moves
EAR = "250 -590"
def FLAP(at, who="tumble", n=5): return ("to", at, "#{p}%s-ear" % who, {"rotation": 14, "svgOrigin": EAR, "duration": .22, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "%s flaps an ear" % who)
def NAPIN(at, d=.6):
    """Tumble lies down: the standing Tumble sinks and fades, Tumble lying down fades in where he stood"""
    return [("to", at, "#{p}tumble", {"y": "+=40", "opacity": 0, "duration": d, "ease": "sine.in"}, "Tumble lies down"),
            ("to", at, "#{p}tnap", {"opacity": 1, "duration": d, "ease": "sine.out"}, "")]
def NAPOUT(at, d=.6):
    """Tumble gets up: the lying Tumble fades, the standing Tumble rises in"""
    return [("to", at, "#{p}tnap", {"opacity": 0, "duration": d}, "Tumble gets up"), ("fromto", at, "#{p}tumble", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0, "duration": d, "ease": "back.out(1.4)"}, "")]
HIDE_NAP = ("to", 0.0, "#{p}tnap", {"opacity": 0, "duration": .01}, "")
HIDE_UP = ("to", 0.0, "#{p}tumble", {"opacity": 0, "duration": .01}, "")
def SHUT(at, who="mama"): return ("sleep", at, who)
def TRUNKDOWN(at, who="mama", d=1.4): return ("to", at, "#{p}%s-trunk" % who, {"scaleY": 1.28, "svgOrigin": "392 -430", "duration": d, "ease": "sine.inOut"}, "the end of her trunk rests on the ground")
def ASLEEP(who="mama"):
    """already asleep when the shot opens: eyes shut, head a little low, trunk tip on the ground"""
    return [("to", 0.0, "#{p}%s-eye-lid" % who, {"opacity": 1, "duration": .01}, ""), ("to", 0.0, "#{p}%s-neck" % who, {"rotation": 9, "svgOrigin": "190 -330", "duration": .01}, ""),
            ("to", 0.0, "#{p}%s-trunk" % who, {"scaleY": 1.28, "svgOrigin": "392 -430", "duration": .01}, "")]
def BREATHE(at, who="mama", n=5): return ("to", at, "#{p}%s-body,#{p}%s" % (who, who), {"scaleY": 1.015, "svgOrigin": "0 0", "duration": 1.0, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "%s breathes slowly" % who)
def WAKE(at, who="mama"): return [("to", at, "#{p}%s-eye-lid" % who, {"opacity": 0, "duration": .2}, "%s opens her eyes" % who),
                                  ("to", at, "#{p}%s-neck" % who, {"rotation": 0, "svgOrigin": "190 -330", "duration": .8}, ""),
                                  ("to", at, "#{p}%s-trunk" % who, {"scaleY": 1, "svgOrigin": "392 -430", "duration": .8}, "")]
def ZZ(at, pid="zz"): return [("show", at, pid), ("to", at, "#{p}%s-a,#{p}%s-b,#{p}%s-c" % (pid, pid, pid), {"y": -24, "opacity": .55, "duration": .9, "yoyo": True, "repeat": 5, "stagger": .3, "ease": "sine.inOut"}, "the Z's float up")]
ZZP = lambda x, y, s=1.0, pid="zz": prop(pid, A.zzz, x, y, s, True)
def PULSE(at, sel, k=1.12, n=1, o="50% 50%"): return ("to", at, sel, {"scale": k, "transformOrigin": o, "duration": .22, "yoyo": True, "repeat": 2 * n - 1}, "it pulses")
def MFLAP(at, n=5): return ("to", at, "#{p}milo-wl,#{p}milo-wr", {"y": -26, "duration": .16, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, "Milo flaps his wings")

# ------------------------------------------------------------------ cameras (16:9: (x, y, width); 9:16: (x, y, height))
WIDE = (1000, 560, 2100)
TH = lambda place, w=900, dx=80, dy=20, who="tumble": C(place, who, "head", w, dx, dy)
MH = lambda place, w=1000, dx=-80, dy=40: C(place, "mama", "head", w, dx, dy)
TV = lambda place, who="tumble", h=1150: V(place, who, "body", h, 0, -60)
PAIR = lambda place, whos=("tumble", "mama"), **k: WV(place, list(whos), **k)
CARD = lambda fn, nm, s=1.0, x=960, y=560, px=960, py=640, ps=.8: prop(nm, fn, x, y, s, p=(px, py, ps))
BRD = (960, 560, 1700); BRDP = (960, 600, 1600)

# ------------------------------------------------------------------ the end quiz: 4-6 questions about what the episode SHOWED (quiz.py)
BANK = [
    {"q": "How did Mama elephant sleep at night? Standing up, or upside down?", "right": "STANDING", "wrong": ["UPSIDE DOWN"],
     "rev": ("savnight", "Standing up, on her four strong legs! Much of a wild elephant's sleep is standing up.", "STANDING UP!")},
    {"q": "When can little Tumble lie down for a nap? Any time, or never?", "right": "ANY TIME", "wrong": ["NEVER"],
     "rev": ("acacia", "Any time, in the day or in the night! Little elephants can nap whenever they need to.", "NAP TIME!")},
    {"q": "Where did the end of Mama's trunk rest while she slept? On the ground, or up in the air?", "right": "GROUND", "wrong": ["AIR"],
     "rev": ("savnight", "On the ground! Her eyes were closed, and the end of her trunk rested on the ground.", "ON THE GROUND!")},
    {"q": "How long do wild elephants sleep in a whole day? About two hours, or twelve hours?", "right": "2 HOURS", "wrong": ["12 HOURS"],
     "rev": ("paper_blue", "About two hours! That is a very short sleep, for such a big animal.", "2 HOURS!")},
    {"q": "When did the big elephants fall asleep? Before sunrise, or at lunch time?", "right": "BEFORE SUNRISE", "wrong": ["AT LUNCH"],
     "rev": ("savdawn", "Before sunrise! Wild elephants sleep mostly in the very early hours of the morning.", "BEFORE SUNRISE!")},
]
LAST = {"STANDING": "standing", "ANY TIME": "time,", "GROUND": "ground,", "2 HOURS": "hours,", "BEFORE SUNRISE": "sunrise,"}


SHOTS = [
    # ---------------------------------------------------------------- HOOK: the promise from the first frame: Mama asleep on her feet under the moon
    S("savnight", (1240, 600, 1250), "Shh! Look at Mama elephant. Her eyes are closed. Is she asleep, standing up?", q=True, tag="hook: asleep standing up?",
      pcam=V("savnight", "mama", "body", 1500, -120, -40), cam2=(1240, 590, 1150), pcam2=V("savnight", "mama", "body", 1420, -120, -40), hide=["tumble", "tnap", "aunt", "milo"],
      props=[ZZP(1130, 240, .9)], fx=[*ASLEEP(), BREATHE(0.1, n=4), *ZZ("w:closed.")],
      words=[("w:standing", "STANDING UP?", .74, .3, .8, "sun", (.5, .32), .8)]),
    S("savnight", (660, 590, 1250), "She is! I'm Milo the bluebird, and tonight, Tumble and I will stay awake and watch how wild elephants sleep!", tag="hook: Milo and Tumble",
      pcam=V("savnight", "tumble", "head", 1250, 120, 60), cam2=(660, 590, 1180), pcam2=V("savnight", "tumble", "head", 1180, 120, 60), hide=["tnap"],
      fx=[*ASLEEP(), ("face", 0.02, "tumble", "happy"), MFLAP("w:Milo", 5), FLAP("w:tonight,", n=5), ("hop", "w:awake", "tumble"), ("hop", "w:watch", "milo")],
      words=[("w:tonight,", "TONIGHT!", .74, .3, .7, "sun", (.5, .32), .8)]),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # both intros enter on a cut (IMPROVE Dec 7)
    # ---------------------------------------------------------------- PART 1: the afternoon nap
    S("acacia", WIDE, "But first, it is a hot afternoon on the savanna. Tumble has played all morning, and now he yawns a great big yawn.", part=1, trans="iris", tag="a hot afternoon: Tumble yawns",
      pcam=PAIR("acacia"), cam2=(980, 580, 1760), pcam2=W(PAIR("acacia"), .94), hide=["tnap"],
      fx=[("walk", 0.1, "tumble", 60, 2.4), ("face", "w:played", "tumble", "happy"), ("trunk", "w:yawns", "tumble", -70, .6), ("face", "w:yawns", "tumble", "sleepy"),
          ("trunk", "w:yawn.", "tumble", 0, .8), FLAP("w:afternoon", "mama", 5), ("hop", "w:morning,", "milo")],
      words=[("w:yawns", "YAWN!", .32, .3, .9, "sun", (.5, .32), .9)]),
    S("acacia", (580, 600, 1100), "Milo, I'm so sleepy. I need a nap, right here in the shade of the big tree.", who="tumble", part=1, tag="Tumble: I need a nap",
      pcam=TV("acacia", h=1050), cam2=(580, 600, 1000), pcam2=TV("acacia", h=980), hide=["tnap"], move={"tumble": (420, G, .6)},
      fx=[("face", 0.02, "tumble", "sleepy"), ("nod", "w:sleepy.", "tumble"), ("trunk", "w:shade", "tumble", -30, .6), ("trunk", "w:tree.", "tumble", 0, .6)],
      words=[("w:nap,", "NAP TIME!", .74, .3, .7, "sun", (.5, .32), .8)]),
    S("acacia", WIDE, "Flump! Tumble lies down on the warm ground, under the tall tree, and closes his eyes.", part=1, tag="Flump: Tumble lies down",
      pcam=PAIR("acacia", ("tnap", "mama")), cam2=(900, 600, 1700), pcam2=W(PAIR("acacia", ("tnap", "mama")), .94), move={"tumble": (420, G, .6), "tnap": (420, G, .6)}, props=[ZZP(600, 620, .8)],
      fx=[HIDE_NAP, *NAPIN("w:Flump!"), SHUT("w:closes", "tnap"), *ZZ("w:eyes."), FLAP("w:tall", "mama", 4)],
      words=[("w:Flump!", "FLUMP!", .62, .26, .9, "sun", (.5, .32), .9)]),
    S("acacia", (640, 580, 1200), "Shh, Mama! Tumble is taking a nap, right in the middle of the sunny day!", part=1, tag="Milo: a nap in the day",
      pcam=PAIR("acacia", ("tnap", "milo")), cam2=(640, 580, 1150), pcam2=W(PAIR("acacia", ("tnap", "milo")), .95), hide=["tumble"], move={"tnap": (420, G, .6)},
      fx=[*ASLEEP("tnap"), ("hop", "w:Shh,", "milo"), MFLAP("w:nap,", 4), ("hop", "w:day!", "milo")],
      words=[("w:middle", "IN THE DAY!", .74, .3, .8, "sun", (.5, .32), .8)]),
    S("acacia", (560, 700, 1000), "Little elephants like Tumble can lie down to sleep at any time, in the day or in the night.", part=1, tag="fact: little elephants nap any time",
      pcam=V("acacia", "tnap", "body", 1260, 20, -40), cam2=(560, 710, 920), pcam2=V("acacia", "tnap", "body", 1200, 20, -40), hide=["tumble"], move={"tnap": (420, G, .6)},
      props=[ZZP(600, 620, .8)], fx=[*ASLEEP("tnap"), BREATHE(0.1, "tnap", 5), *ZZ(0.2), FLAP("w:sleep", "tnap", 3)],
      words=[("w:time,", "ANY TIME!", .74, .3, .8, "sun", (.5, .3), .8)]),
    S("acacia", MH("acacia", 1000), "But Mama does not lie down. She stands beside him in the shade, and gently flaps her big ears.", part=1, tag="Mama stays standing",
      pcam=V("acacia", "mama", "body", 1250, -60, -40), cam2=MH("acacia", 920), pcam2=V("acacia", "mama", "body", 1180, -60, -40), hide=["tumble"], move={"tnap": (420, G, .6)},
      fx=[*ASLEEP("tnap"), FLAP("w:flaps", "mama", 7), ("nod", "w:beside", "mama"), ("face", "w:gently", "mama", "happy")],
      words=[("w:stands", "STANDING!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("acacia", MH("acacia", 900, -60, 30), "Rest, my little one. In the daytime, I rest standing up.", who="mama", part=1, tag="Mama: I rest standing up",
      pcam=V("acacia", "mama", "head", 1100, -60, 80), cam2=MH("acacia", 840, -60, 30), pcam2=V("acacia", "mama", "head", 1040, -60, 80), hide=["tumble"], move={"tnap": (420, G, .6)},
      fx=[*ASLEEP("tnap"), ("face", 0.02, "mama", "happy"), ("trunk", "w:Rest,", "mama", -20, .8), ("trunk", "w:daytime,", "mama", 0, .8), FLAP("w:standing", "mama", 3)],
      words=[("w:daytime,", "DAYTIME", .3, .3, .7, "pill", (.5, .32), .7)]),
    S("acacia", WIDE, "Milo flies up to a low branch of the tree, to keep his good friend company while he sleeps.", part=1, tag="Milo keeps Tumble company",
      pcam=PAIR("acacia", ("tnap", "mama")), cam2=(940, 590, 1800), pcam2=W(PAIR("acacia", ("tnap", "mama")), .95), hide=["tumble"], move={"tnap": (420, G, .6)}, props=[ZZP(600, 620, .7)],
      fx=[*ASLEEP("tnap"), *ZZ(0.2), ("fly", "w:flies", "milo", 1120, 520, 1.6), FLAP("w:company", "mama", 4), BREATHE("w:sleeps.", "tnap", 2)],
      words=[("w:branch,", "UP HE GOES!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("acacia", WIDE, "A little while later, Tumble wakes up and stretches his trunk. Then he has a big question for Mama.", part=1, tag="Tumble wakes up",
      pcam=PAIR("acacia"), cam2=(960, 580, 1800), pcam2=W(PAIR("acacia"), .95), move={"tumble": (420, G, .6), "tnap": (420, G, .6)},
      fx=[*ASLEEP("tnap"), HIDE_UP, ("to", "w:wakes", "#{p}tnap-eye-lid", {"opacity": 0, "duration": .2}, "Tumble opens his eyes"), *NAPOUT("w:stretches"),
          ("trunk", "w:trunk.", "tumble", -90, .7), ("trunk", "w:question", "tumble", 0, .6), ("face", "w:question", "tumble", "wow"), ("hop", "w:Mama.", "milo")],
      words=[("w:stretches", "STRETCH!", .5, .26, .8, "sun", (.5, .32), .8)]),
    S("acacia", (640, 600, 1150), "Mama, when do you sleep? I never, ever see you sleeping!", who="tumble", part=1, tag="Tumble: when do you sleep?",
      pcam=PAIR("acacia", ("tumble",)), cam2=(640, 600, 1060), pcam2=W(PAIR("acacia", ("tumble",)), .94), hide=["tnap"], move={"tumble": (420, G, .6)},
      fx=[("face", 0.02, "tumble", "wow"), ("trunk", "w:sleep?", "tumble", -40, .5), ("trunk", "w:never,", "tumble", 0, .5), FLAP("w:sleeping!", n=4), ("nod", "w:Mama,", "mama")],
      words=[("w:when", "WHEN?", .3, .3, 1.0, "sun", (.5, .32), .9)]),
    S("acacia", MH("acacia", 900, -60, 30), "Late at night, little one, when the savanna is dark and quiet. Big elephants sleep only a little.", who="mama", part=1, tag="Mama: late at night",
      pcam=V("acacia", "mama", "head", 1100, -60, 80), cam2=MH("acacia", 840, -60, 30), pcam2=V("acacia", "mama", "head", 1040, -60, 80), hide=["tnap"], move={"tumble": (420, G, .6)},
      fx=[("face", 0.02, "mama", "happy"), ("nod", "w:night,", "mama"), FLAP("w:dark", "mama", 3), ("trunk", "w:little.", "mama", -20, .6)],
      words=[("w:night,", "LATE AT NIGHT", .3, .3, .7, "pill", (.5, .32), .7)]),
    S("acacia", (640, 600, 1150), "Only a little? Then tonight, I want to stay up late, and see it for myself!", who="tumble", part=1, tag="Tumble: I want to stay up",
      pcam=PAIR("acacia", ("tumble",)), cam2=(640, 600, 1060), pcam2=W(PAIR("acacia", ("tumble",)), .94), hide=["tnap"], move={"tumble": (420, G, .6)},
      fx=[("face", 0.02, "tumble", "happy"), ("hop", "w:tonight,", "tumble"), FLAP("w:late,", n=4), ("trunk", "w:myself!", "tumble", -60, .5)],
      words=[("w:tonight,", "TONIGHT!", .3, .3, 1.0, "sun", (.5, .32), .9)]),
    S("acacia", WIDE, "Me too! We'll be as quiet as two little mice. Tonight, Tumble and Milo will watch the big elephants sleep!", part=1, tag="the plan: stay up tonight",
      pcam=PAIR("acacia", ("tumble", "milo")), cam2=(960, 590, 1820), pcam2=W(PAIR("acacia", ("tumble", "milo")), .95), hide=["tnap"], move={"tumble": (420, G, .6)},
      fx=[("face", 0.02, "tumble", "happy"), ("hop", "w:Me", "milo"), MFLAP("w:quiet", 5), ("hop", "w:Tonight,", "tumble"), FLAP("w:watch", n=4), ("hop", "w:sleep!", "tumble")],
      words=[("w:quiet", "SHH!", .5, .26, 1.0, "sun", (.5, .32), .9)]),
    # ---------------------------------------------------------------- PART 2: the night: Mama sleeps standing up
    S("savdusk", WIDE, "The sun goes down, and the sky turns orange. Tumble and Milo stand very still, wide awake.", part=2, trans="iris", tag="sunset: wide awake",
      pcam=PAIR("savdusk", ("tumble", "milo")), cam2=(960, 590, 1760), pcam2=W(PAIR("savdusk", ("tumble", "milo")), .94),
      fx=[("walk", 0.1, "tumble", 60, 2.2), ("face", "w:orange.", "tumble", "wow"), ("face", "w:still,", "tumble", "happy"), FLAP("w:awake.", n=4), ("hop", "w:wide", "milo"), FLAP("w:sky", "mama", 3)],
      words=[("w:wide", "WIDE AWAKE!", .5, .26, .9, "sun", (.5, .32), .8)]),
    S("savnight", WIDE, "Now the moon is high. The grown-up elephants are still awake, standing together in the moonlight.", part=2, tag="the moon is high: still awake",
      pcam=PAIR("savnight", ("mama", "aunt")), cam2=(1000, 580, 1800), pcam2=W(PAIR("savnight", ("mama", "aunt")), .94), hide=["tnap"],
      fx=[FLAP("w:moon", "mama", 4), FLAP("w:awake,", "aunt", 4), ("trunk", "w:together", "aunt", -30, .8), ("trunk", "w:moonlight.", "aunt", 0, .8), ("nod", "w:grown-up", "mama"), ("hop", "w:still", "milo")],
      words=[("w:moon", "THE MOON!", .3, .3, .8, "sun", (.5, .3), .8)]),
    S("savnight", TH("savnight", 900), "Milo, it's so late, and the stars are out! Why are the big elephants still awake?", who="tumble", part=2, tag="Tumble: why still awake?",
      pcam=V("savnight", "tumble", "head", 1150, 120, 60), cam2=TH("savnight", 830), pcam2=V("savnight", "tumble", "head", 1080, 120, 60), hide=["tnap"],
      fx=[("face", 0.02, "tumble", "wow"), FLAP("w:late!", n=4), ("trunk", "w:Why", "tumble", -40, .5), ("trunk", "w:awake?", "tumble", 0, .5), ("face", "w:stars", "tumble", "happy")],
      words=[("w:late!", "SO LATE!", .74, .3, .8, "sun", (.5, .32), .8)]),
    S("savnight", C("savnight", "milo", "body", 820, 120, 60), "Wild elephants sleep mostly in the very early hours of the morning, long before the sun comes up.", part=2, tag="fact: they sleep in the early hours",
      pcam=V("savnight", "milo", "body", 1100, 120, -40), cam2=C("savnight", "milo", "body", 760, 120, 60), pcam2=V("savnight", "milo", "body", 1040, 120, -40), hide=["tnap"],
      fx=[("hop", "w:Wild", "milo"), MFLAP("w:early", 5), ("hop", "w:morning,", "milo"), MFLAP("w:sun", 5)],
      words=[("w:early", "EARLY MORNING", .62, .3, .7, "sun", (.5, .32), .7), ("w:before", "BEFORE SUNRISE", .62, .45, .6, "pill", (.5, .45), .6)]),
    S("savnight", WIDE, "So Tumble and Milo wait, and wait. Then, in the quietest part of the night, something happens.", part=2, tag="they wait: something happens",
      pcam=PAIR("savnight", ("tumble", "mama")), cam2=(1040, 600, 1700), pcam2=W(PAIR("savnight", ("tumble", "mama")), .92), hide=["tnap"],
      fx=[FLAP("w:wait,", n=3), ("face", "w:wait.", "tumble", "sleepy"), MFLAP("w:quietest", 3), ("face", "w:something", "tumble", "wow"), ("nod", "w:happens.", "mama")],
      words=[("w:wait,", "WAIT...", .3, .3, .8, "pill", (.5, .32), .8)]),
    S("savnight", (1240, 600, 1250), "Look! Mama's eyes close. Slowly, slowly, the end of her trunk comes down, and rests on the ground.", part=2, tag="Mama falls asleep: trunk on the ground",
      pcam=V("savnight", "mama", "body", 1500, -120, -40), cam2=(1240, 600, 1120), pcam2=V("savnight", "mama", "body", 1420, -120, -40), hide=["tumble", "tnap", "aunt", "milo"],
      props=[ZZP(1130, 240, .9)], fx=[SHUT("w:close."), TRUNKDOWN("w:trunk", d=2.0), BREATHE("w:rests", n=3), *ZZ("w:ground."), PULSE("w:ground.", "#{p}mama-trunk", 1.04, 1, "50% 0%")],
      words=[("w:close.", "EYES CLOSED", .74, .26, .7, "pill", (.5, .3), .7), ("w:ground.", "ON THE GROUND!", .74, .38, .7, "sun", (.5, .42), .7)]),
    S("savnight", TH("savnight", 900), "Look, Milo! She's asleep, and she's still standing up! How does she not fall over?", who="tumble", part=2, tag="Tumble: she's asleep standing up",
      pcam=V("savnight", "tumble", "head", 1150, 120, 60), cam2=TH("savnight", 840), pcam2=V("savnight", "tumble", "head", 1080, 120, 60), hide=["tnap"],
      fx=[*ASLEEP(), ("face", 0.02, "tumble", "wow"), FLAP("w:asleep!", n=4), ("trunk", "w:standing", "tumble", -50, .5), ("trunk", "w:up!", "tumble", 0, .5), ("face", "w:fall", "tumble", "wow")],
      words=[("w:asleep!", "ASLEEP!", .74, .3, .8, "sun", (.5, .32), .8)]),
    S("savnight", WIDE, "Yes! Wild elephants do much of their sleeping standing up, on their four big, strong legs.", part=2, tag="fact: much of their sleep is standing up",
      pcam=PAIR("savnight", ("tumble", "mama")), cam2=(1000, 580, 1780), pcam2=W(PAIR("savnight", ("tumble", "mama")), .95), hide=["tnap"], props=[ZZP(1130, 240, .9)],
      fx=[*ASLEEP(), BREATHE(0.1, n=4), *ZZ(0.2), ("hop", "w:Yes!", "milo"), ("face", "w:Yes!", "tumble", "happy"),
          *[PULSE(f"w:{w}", f"#{{p}}mama-{l}", 1.06, 1, "50% 0%") for w, l in (("four", "fl"), ("big,", "bl"), ("strong", "fl2"), ("legs.", "bl2"))]],
      words=[("w:standing", "STANDING UP!", .5, .24, .8, "sun", (.5, .3), .8)]),
    S("savnight", (1580, 600, 1500), "Then Auntie elephant closes her eyes too. Often, the whole herd sleeps, and wakes up, at the same time.", part=2, tag="fact: the herd sleeps together",
      pcam=PAIR("savnight", ("mama", "aunt")), cam2=(1580, 590, 1620), pcam2=W(PAIR("savnight", ("mama", "aunt")), .95), hide=["tumble", "tnap", "milo"],
      props=[ZZP(1130, 240, .9), ZZP(1680, 440, .7, "zz2")], fx=[*ASLEEP(), SHUT("w:eyes", "aunt"), TRUNKDOWN("w:eyes", "aunt", 1.6), *ZZ("w:too.", "zz2"), *ZZ(0.2), BREATHE("w:herd", "aunt", 3)],
      words=[("w:whole", "THE WHOLE HERD", .5, .24, .7, "sun", (.5, .3), .7)]),
    S("savnight", TH("savnight", 900), "I want to sleep standing up, just like Mama! Here I go...", who="tumble", part=2, tag="Tumble tries to sleep standing up",
      pcam=V("savnight", "tumble", "head", 1150, 120, 60), cam2=TH("savnight", 840), pcam2=V("savnight", "tumble", "head", 1080, 120, 60), hide=["tnap"],
      fx=[*ASLEEP(), ("face", 0.02, "tumble", "happy"), ("hop", "w:standing", "tumble"), SHUT("w:Mama!", "tumble")],
      words=[("w:standing", "LIKE MAMA!", .74, .3, .8, "sun", (.5, .32), .8)]),
    S("savnight", WIDE, "Tumble shuts his eyes. He wobbles, and wobbles, and flump! He lies down, all snug, right next to Mama.", part=2, tag="Tumble wobbles and lies down",
      pcam=PAIR("savnight", ("tumble", "mama")), cam2=(900, 600, 1700), pcam2=W(PAIR("savnight", ("tumble", "mama")), .95), props=[ZZP(1130, 240, .9), ZZP(600, 620, .7, "zz2")],
      fx=[*ASLEEP(), HIDE_NAP, ("to", 0.0, "#{p}tumble-eye-lid", {"opacity": 1, "duration": .01}, ""),
          ("to", "w:wobbles,", "#{p}tumble", {"rotation": 4, "svgOrigin": "0 0", "duration": .35, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "Tumble wobbles"),
          *NAPIN("w:flump!"), SHUT("w:flump!", "tnap"), *ZZ("w:snug,", "zz2"), ("hop", "w:Mama.", "milo")],
      words=[("w:flump!", "FLUMP!", .4, .26, .9, "sun", (.5, .32), .9)]),
    S("savnight", (900, 640, 1500), "Big Mama sleeps on her feet. Little Tumble sleeps lying down. Goodnight, you two!", part=2, tag="goodnight, you two",
      pcam=PAIR("savnight", ("tnap", "mama")), cam2=(920, 630, 1400), pcam2=W(PAIR("savnight", ("tnap", "mama")), .94), hide=["tumble", "aunt"], props=[ZZP(1130, 240, .9), ZZP(600, 620, .7, "zz2")],
      fx=[*ASLEEP(), *ASLEEP("tnap"), *ZZ(0.2), *ZZ(0.4, "zz2"), BREATHE("w:feet.", n=3), BREATHE("w:lying", "tnap", 3), MFLAP("w:Goodnight,", 3)],
      words=[("w:feet.", "ON HER FEET", .66, .26, .7, "pill", (.5, .3), .7), ("w:lying", "LYING DOWN", .3, .4, .7, "pill", (.5, .42), .7)]),
    # ---------------------------------------------------------------- PART 3: before dawn to sunrise: two hours, every third or fourth night, some nights none
    S("savnight", (960, 520, 1920), "The stars twinkle, and the whole savanna is quiet. Everyone is asleep, except one little bird.", part=2, tag="the quiet savanna",
      pcam=WV("savnight", ["milo"], pad=.9), cam2=(960, 540, 1800), pcam2=W(WV("savnight", ["milo"], pad=.9), .94), hide=["tumble"], props=[ZZP(1130, 240, .9), ZZP(600, 620, .7, "zz2")],
      fx=[*ASLEEP(), *ASLEEP("tnap"), *ASLEEP("aunt"), *ZZ(0.2), *ZZ(0.5, "zz2"), BREATHE("w:quiet.", n=3), ("hop", "w:except", "milo"), MFLAP("w:bird.", 4)],
      words=[("w:twinkle,", "TWINKLE", .5, .24, .8, "sun", (.5, .3), .8)]),
    S("acacnight", WIDE, "Milo keeps watch under the big tree. And before long, Mama opens her eyes. She is awake again already!", part=3, trans="iris", tag="Mama is awake again already",
      pcam=PAIR("acacnight", ("tnap", "mama")), cam2=(1000, 600, 1760), pcam2=W(PAIR("acacnight", ("tnap", "mama")), .95), hide=["tumble"], props=[ZZP(1130, 240, .9)],
      fx=[*ASLEEP(), *ASLEEP("tnap"), *ZZ(0.1), ("hop", "w:watch", "milo"), *WAKE("w:opens"), ("to", "w:opens", "#{p}zz_w", {"opacity": 0, "duration": .3}, ""), FLAP("w:already!", "mama", 4)],
      words=[("w:awake", "AWAKE!", .7, .26, .9, "sun", (.5, .32), .8)]),
    S("acacnight", WIDE, "Tumble wakes up too, and gets up on his feet, with a question.", part=3, tag="Tumble gets up",
      pcam=PAIR("acacnight", ("tumble", "mama")), cam2=(900, 600, 1600), pcam2=W(PAIR("acacnight", ("tumble", "mama")), .94),
      fx=[*ASLEEP("tnap"), HIDE_UP, ("to", "w:wakes", "#{p}tnap-eye-lid", {"opacity": 0, "duration": .2}, ""), *NAPOUT("w:gets"), ("face", "w:question.", "tumble", "wow"), ("hop", "w:feet,", "milo")],
      words=[("w:wakes", "GOOD MORNING?", .5, .26, .8, "sun", (.5, .32), .8)]),
    S("acacnight", (640, 600, 1150), "Mama, did you sleep only a tiny bit? I slept for a long, long time!", who="tumble", part=3, tag="Tumble: only a tiny bit?",
      pcam=PAIR("acacnight", ("tumble",)), cam2=(640, 600, 1060), pcam2=W(PAIR("acacnight", ("tumble",)), .94), hide=["tnap"],
      fx=[("face", 0.02, "tumble", "wow"), ("trunk", "w:sleep", "tumble", -40, .5), ("trunk", "w:bit?", "tumble", 0, .5), FLAP("w:tiny", n=3), ("face", "w:long,", "tumble", "happy"), ("hop", "w:time!", "tumble")],
      words=[("w:tiny", "A TINY BIT?", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("acacnight", MH("acacnight", 900, -60, 30), "Yes, little one. Wild elephants sleep only about two hours, in a whole day and night.", who="mama", part=3, tag="Mama: about two hours a day",
      pcam=V("acacnight", "mama", "head", 1100, -60, 80), cam2=MH("acacnight", 840, -60, 30), pcam2=V("acacnight", "mama", "head", 1040, -60, 80), hide=["tnap"],
      fx=[("face", 0.02, "mama", "happy"), ("nod", "w:Yes,", "mama"), FLAP("w:two", "mama", 3), ("trunk", "w:night.", "mama", -20, .6)],
      words=[("w:two", "2 HOURS", .3, .3, .9, "sun", (.5, .32), .8)]),
    S("paper_blue", BRD, "Just two hours! The clock goes all the way round, two times, for one day and night... and the big elephants sleep for only this much.", part=3, tag="board: two hours on the clock",
      pcam=BRDP, props=[CARD(A.clockboard, "cb", 1.15, py=620, ps=.95)],
      fx=[("to", "w:round,", "#{p}cb-min", {"rotation": 720, "svgOrigin": "0 0", "duration": 2.2, "ease": "none"}, "the clock hand goes round"),
          ("to", "w:round,", "#{p}cb-hr", {"rotation": 60, "svgOrigin": "0 0", "duration": 2.2, "ease": "none"}, ""), PULSE("w:this", "#{p}cb-wedge", 1.05, 2, "0% 100%"), PULSE("w:Just", "#{p}cb", 1.04, 1)],
      words=[("w:this", "2 HOURS!", .76, .74, 1.0, "sun", (.5, .26), .9)]),
    S("acacnight", (640, 600, 1150), "And do you ever lie down to sleep, like me?", who="tumble", part=3, tag="Tumble: do you ever lie down?",
      pcam=PAIR("acacnight", ("tumble",)), cam2=(640, 600, 1060), pcam2=W(PAIR("acacnight", ("tumble",)), .94), hide=["tnap"],
      fx=[("face", 0.02, "tumble", "happy"), ("trunk", "w:lie", "tumble", -40, .5), ("trunk", "w:me?", "tumble", 0, .5), FLAP("w:ever", n=3)],
      words=[("w:lie", "LIE DOWN?", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("acacnight", MH("acacnight", 900, -60, 30), "Sometimes. A wild elephant lies down to sleep only on every third or fourth night.", who="mama", part=3, tag="Mama: every third or fourth night",
      pcam=V("acacnight", "mama", "head", 1100, -60, 80), cam2=MH("acacnight", 840, -60, 30), pcam2=V("acacnight", "mama", "head", 1040, -60, 80), hide=["tnap"],
      fx=[("face", 0.02, "mama", "happy"), ("nod", "w:Sometimes.", "mama"), FLAP("w:lies", "mama", 3), ("trunk", "w:fourth", "mama", -20, .6)],
      words=[("w:third", "3 OR 4 NIGHTS", .3, .3, .7, "sun", (.5, .32), .7)]),
    S("paper", BRD, "Night one, standing. Night two, standing. Night three, standing. And on the next night, Mama may lie down.", part=3, tag="board: every third or fourth night",
      pcam=(960, 600, 2100), props=[CARD(A.nightsboard, "nb", 1.05, py=640, ps=.8)],
      fx=[PULSE("w:one,", "#{p}nb-n0", 1.1, 1), PULSE("w:two,", "#{p}nb-n1", 1.1, 1), PULSE("w:three,", "#{p}nb-n2", 1.1, 1), PULSE("w:next", "#{p}nb-n3", 1.1, 2), PULSE("w:lie", "#{p}nb-lie", 1.2, 2)],
      words=[("w:lie", "LIE DOWN!", .78, .74, .8, "sun", (.5, .26), .8)]),
    S("acacnight", C("acacnight", "milo", "body", 800, 0, -40), "And on some nights, wild elephants don't sleep at all!", part=3, tag="fact: some nights no sleep",
      pcam=V("acacnight", "milo", "body", 1100, 0, -80), cam2=C("acacnight", "milo", "body", 740, 0, -40), pcam2=V("acacnight", "milo", "body", 1040, 0, -80), hide=["tnap"],
      fx=[("hop", "w:some", "milo"), MFLAP("w:don't", 5), ("hop", "w:all!", "milo")],
      words=[("w:all!", "NO SLEEP!", .74, .3, .9, "sun", (.5, .32), .8)]),
    S("acacnight", (640, 600, 1150), "No sleep at all? Mama, you're amazing!", who="tumble", part=3, tag="Tumble: you're amazing",
      pcam=PAIR("acacnight", ("tumble",)), cam2=(640, 600, 1060), pcam2=W(PAIR("acacnight", ("tumble",)), .94), hide=["tnap"],
      fx=[("face", 0.02, "tumble", "wow"), ("hop", "w:Mama,", "tumble"), FLAP("w:amazing!", n=4), ("trunk", "w:amazing!", "tumble", -80, .5)],
      words=[("w:amazing!", "WOW!", .3, .3, 1.0, "sun", (.5, .32), .9)]),
    S("acacnight", MH("acacnight", 900, -60, 30), "And you, my little one, are a very good sleeper.", who="mama", part=3, tag="Mama: a very good sleeper",
      pcam=V("acacnight", "mama", "head", 1100, -60, 80), cam2=MH("acacnight", 840, -60, 30), pcam2=V("acacnight", "mama", "head", 1040, -60, 80), hide=["tnap"],
      fx=[("face", 0.02, "mama", "happy"), ("trunk", "w:you,", "mama", -30, .6), ("nod", "w:good", "mama"), ("trunk", "w:sleeper.", "mama", 0, .6)],
      words=[("w:good", "GOOD SLEEPER!", .3, .3, .8, "sun", (.5, .32), .7)]),
    S("savdawn", WIDE, "Then the sky turns pink, and the sun comes up. The whole herd is awake, ready for a brand new day.", part=3, trans="iris", tag="sunrise: the herd wakes",
      pcam=PAIR("savdawn", ("tumble", "mama")), cam2=(960, 590, 1800), pcam2=W(PAIR("savdawn", ("tumble", "mama")), .94), hide=["tnap"],
      fx=[("walk", 0.1, "tumble", 60, 2.2), ("face", "w:pink,", "tumble", "happy"), FLAP("w:sun", "mama", 4), FLAP("w:herd", "aunt", 4), ("trunk", "w:ready", "aunt", -60, .7), ("trunk", "w:new", "aunt", 0, .7), MFLAP("w:brand", 5)],
      words=[("w:sun", "SUNRISE!", .5, .26, .9, "sun", (.5, .32), .9)]),
    S("savdawn", C("savdawn", "milo", "body", 820, 40, 0), "Milo yawns a little yawn. Staying up all night is hard work, for a small bird!", part=3, tag="Milo yawns",
      pcam=V("savdawn", "milo", "body", 1100, 40, -40), cam2=C("savdawn", "milo", "body", 760, 40, 0), pcam2=V("savdawn", "milo", "body", 1040, 40, -40), hide=["tnap"],
      fx=[("face", "w:yawns", "milo", "sleepy"), MFLAP("w:Staying", 3), ("face", "w:work,", "milo", "happy"), ("hop", "w:bird!", "milo")],
      words=[("w:yawns", "YAWN!", .74, .3, .9, "sun", (.5, .32), .8)]),
    S("savdawn", TH("savdawn", 900, 80, 20), "I stayed up almost all night! Now I need another nap.", who="tumble", part=3, tag="Tumble: another nap",
      pcam=V("savdawn", "tumble", "head", 1150, 120, 60), cam2=TH("savdawn", 840, 80, 20), pcam2=V("savdawn", "tumble", "head", 1080, 120, 60), hide=["tnap"],
      fx=[("face", 0.02, "tumble", "happy"), ("hop", "w:stayed", "tumble"), ("trunk", "w:another", "tumble", -70, .6), ("face", "w:nap.", "tumble", "sleepy"), ("trunk", "w:nap.", "tumble", 0, .6)],
      words=[("w:another", "ANOTHER NAP!", .74, .3, .7, "sun", (.5, .32), .7)]),
    S("savdawn", (900, 620, 1500), "Flump! And that's fine. For a little elephant, any time can be nap time, and Mama stands right beside him.", part=3, tag="callback: any time is nap time",
      pcam=PAIR("savdawn", ("tnap", "mama")), cam2=(920, 630, 1400), pcam2=W(PAIR("savdawn", ("tnap", "mama")), .94), hide=["aunt"], props=[ZZP(600, 620, .7, "zz2")],
      fx=[HIDE_NAP, *NAPIN("w:Flump!"), SHUT("w:fine.", "tnap"), *ZZ("w:little", "zz2"), ("face", "w:Mama", "mama", "happy"), FLAP("w:beside", "mama", 3), ("hop", "w:time,", "milo")],
      words=[("w:nap", "NAP TIME!", .3, .3, .9, "sun", (.5, .32), .8)]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QCAM = {"savnight": ((1100, 600, 1500), "mama"), "acacia": ((700, 620, 1400), "tnap"), "paper_blue": (BRD, None), "savdawn": ((1000, 600, 1700), "mama")}
QUIZ = [S("zoo_eve", (960, 560, 1860), "Quiz time! What do you remember from our night on the savanna?", beat="quiz", tag="quiz time", pcam=(960, 560, 1800),
          words=[("w:Quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:Quiz", "milo"), ("hop", "w:remember", "milo"), ("hop", "w:savanna?", "milo", 2)])]
_bank = {b["q"]: b for b in BANK}
for n, (question, options, correct) in enumerate(pick(EP["id"], BANK), 1):
    b = _bank[question]; place, line, word = b["rev"]
    right = options[correct]
    last = question.rstrip("?").split()[-1] + "?"
    if place == "paper_blue":
        qs = dict(props=[CARD(A.clockboard, "cb", .8, y=680, py=820, ps=.75)])
        rs = dict(props=[CARD(A.clockboard, "cb", 1.15, py=620, ps=.95)], fx=[PULSE(0.4, "#{p}cb-wedge", 1.05, 2, "0% 100%")])
        cam, rcam, pq, pr = (960, 600, 2000), BRD, (960, 560, 1900), BRDP
    else:
        cam, who = QCAM[place]
        hid = {"savnight": ["tumble", "aunt", "milo"], "acacia": ["tumble", "milo"], "savdawn": ["tumble", "aunt", "milo"]}[place]
        st = {"savnight": [*ASLEEP(), BREATHE(0.2, n=4), ("show", 0.4, "zz"), ("to", 0.6, "#{p}zz-a,#{p}zz-b,#{p}zz-c", {"y": -24, "opacity": .55, "duration": .9, "yoyo": True, "repeat": 7, "stagger": .3}, "the Z's float up")], "acacia": [*ASLEEP("tnap"), FLAP(0.5, "mama", 3), BREATHE(0.2, "tnap", 4), ("show", 0.4, "zz"), ("to", 0.6, "#{p}zz-a,#{p}zz-b,#{p}zz-c", {"y": -24, "opacity": .55, "duration": .9, "yoyo": True, "repeat": 7, "stagger": .3}, "the Z's float up"), FLAP(3.2, "mama", 3)], "savdawn": [FLAP(0.5, "mama", 3)]}[place]
        mv = {"acacia": {"tnap": (420, G, .6)}}.get(place, {})
        zp = {"savnight": [ZZP(1130, 240, .9)], "acacia": [ZZP(600, 620, .8)]}.get(place, [])
        lw = line.split(); mid = [lw[len(lw) // 2], lw[3 * len(lw) // 4]]
        if len(set(mid)) < 2 or any(lw.count(w) > 1 for w in mid): mid = [w for w in lw[len(lw) // 2:] if lw.count(w) == 1][:2]
        qs = dict(hide=hid, move=mv, fx=list(st), props=zp)
        rs = dict(hide=hid, move=mv, fx=list(st) + [("nod", f"w:{mid[0]}", "mama"), FLAP(f"w:{mid[1]}", "mama", 3)], props=zp)
        rcam = W(cam, .92); pq = PAIR(place, (who,)); pr = W(pq, .94)
        cam = W(cam, 1.25)
    QUIZ.append(S(place, cam, question, q=True, beat="quiz", tag=f"quiz {n}", pause=3.2, pcam=pq,
                  **{k: v for k, v in qs.items() if k != "fx"}, fx=qs.get("fx", []) + [("signs", f"w:{last}", options, correct, "wait:2.0")]))
    QUIZ.append(S(place, rcam, line, beat="quiz", tag=f"quiz {n}: {right.lower()}", pcam=pr, **{k: v for k, v in rs.items() if k != "fx"},
                  fx=rs.get("fx", []), words=[(f"w:{line.split()[0]}", word, .5, .26, .9, "sun", (.5, .32), .8)]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + LIKE AND SUBSCRIBE + the main intro again
    S("savdawn", (900, 620, 1500), "Sleep tight, Tumble! Thank you for a wonderful night, Mama!", tag="goodbye friends", pcam=PAIR("savdawn", ("tnap", "mama")), cam2=(920, 630, 1600),
      hide=["aunt", "tumble"], props=[ZZP(600, 620, .7, "zz2")], fx=[*ASLEEP("tnap"), *ZZ(0.2, "zz2"), ("face", 0.02, "mama", "happy"), ("nod", "w:Mama!", "mama"), ("hop", "w:Sleep", "milo"), MFLAP("w:wonderful", 4)],
      words=[("w:tight,", "SLEEP TIGHT!", .3, .3, .9, "sun", (.5, .32), .8)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .2, .72, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]
for _s in SHOTS:        # Milo stays out of the close two-character views (he was cut at the frame top in stills r2)
    if (_s["tag"].startswith(("Tumble:", "Mama:")) or _s["tag"] in ("fact: little elephants nap any time", "Mama stays standing", "Tumble tries to sleep standing up")) and "milo" not in _s["hide"]: _s["hide"].append("milo")
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

# Shorts: each part whole, after its own mystery shot (a close camera, the question band), never the quiz
SHORTS = [
    {"id": "zc_ep47_short1", "title": "When Do Baby Elephants Take a Nap?", "band": ("WHEN DO THEY", "NAP?"), "thumb_text": "FLUMP!", "part": 1,
     "extra_first": [S("acacia", (560, 700, 1000), "When does a baby elephant take a nap? Look at Tumble!", part=1, q=True, tag="hook: when do they nap?",
                       pcam=V("acacia", "tnap", "body", 1200, 20, -40), cam2=(560, 700, 920), pcam2=V("acacia", "tnap", "body", 1260, 20, -40), hide=["tumble", "milo"],
                       move={"tnap": (420, G, .6)}, props=[ZZP(600, 620, .8)], fx=[*ASLEEP("tnap"), BREATHE(0.1, "tnap", 3), *ZZ(0.2)],
                       words=[("w:nap?", "?", .3, .3, 1.4, "sun", (.5, .34), 1.5)])]},
    {"id": "zc_ep47_short2", "title": "Can an Elephant Sleep on Its Feet?", "band": ("ASLEEP ON", "ITS FEET?"), "thumb_text": "SHH!", "part": 2,
     "extra_first": [S("savnight", (1240, 600, 1250), "Can an elephant sleep on its feet? Look closely!", part=2, q=True, tag="hook: asleep on its feet?",
                       pcam=V("savnight", "mama", "body", 1500, -120, -40), cam2=(1240, 600, 1150), pcam2=V("savnight", "mama", "body", 1560, -120, -40),
                       hide=["tumble", "tnap", "aunt", "milo"], props=[ZZP(1130, 240, .9)], fx=[*ASLEEP(), BREATHE(0.1, n=3), *ZZ(0.3)],
                       words=[("w:feet?", "?", .3, .3, 1.4, "sun", (.5, .34), 1.5)])]},
    {"id": "zc_ep47_short3", "title": "How Long Do Wild Elephants Sleep?", "band": ("SLEEP FOR", "HOW LONG?"), "thumb_text": "TICK TOCK!", "part": 3,
     "extra_first": [S("paper_blue", (960, 580, 1500), "How long do wild elephants sleep? Watch the clock!", part=3, q=True, tag="hook: how long?",
                       pcam=(960, 620, 1400), pcam2=(960, 620, 1500), cam2=(960, 580, 1600), props=[CARD(A.clockboard, "cb", 1.15, py=620, ps=.95)],
                       fx=[("to", "w:Watch", "#{p}cb-min", {"rotation": 360, "svgOrigin": "0 0", "duration": 1.6, "ease": "none"}, "the clock hand goes round"), PULSE(0.3, "#{p}cb", 1.04, 1)],
                       words=[("w:sleep?", "?", .78, .3, 1.4, "sun", (.5, .34), 1.5)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep47": {"place": "savnight", "cam": (1240, 600, 1250), "actors": [], "props": [(A.mama_asleep, 1320, 930, .95), (A.zzz, 1130, 260, 1.2)],
                "words": [("SHH!", 520, 260, 190, "sun", -5)]},
    "zc_ep47_short1": {"place": "acacia", "cam": (760, 640, 1200), "actors": [], "props": [(A.tumble_nap, 620, 900, .8), (A.zzz, 880, 520, 1.0)],
                       "words": [("FLUMP!", 540, 1640, 170, "sun")]},
    "zc_ep47_short2": {"place": "savnight", "cam": (1240, 600, 1300), "actors": [], "props": [(A.mama_asleep, 1320, 930, .95), (A.zzz, 1130, 260, 1.0)],
                       "words": [("SHH!", 540, 1640, 170, "sun")]},
    "zc_ep47_short3": {"place": "paper_blue", "cam": (960, 600, 1500), "actors": [], "props": [(A.clockboard, 960, 600, 1.4)],
                       "words": [("TICK TOCK!", 540, 1640, 150, "sun")]},
}
