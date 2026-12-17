"""gc_ep24: "How Do Our Muscles Help Us Move?" - Gizmo Explains cartoon explainer (daily run Dec 16 2026, session_014CFVfWG8Fg56Drq9SzSiW4).
Told by FLOW (docs/CARTOON_RUN.md "FLOW"; owner Dec 14 2026 9:55 PM: "Do the same for gizmo explains channel"): one story without stopping, no
answer signs and no thinking pauses inside it, Gizmo and his little helper robot Pal talking to each other, ONE quiz of 2-3 questions drawn by
quiz.pick at the end, then the goodbye and Gizmo's main intro.

The story: Pal has built a Robo-Arm like a kid's arm (two bones and an elbow), but it just flops. Part 1 (the floppy arm): robots have motors,
kids have muscles, more than 600 of them; a muscle is tied to a bone by a tendon; when the biceps gets shorter it pulls and the elbow bends;
Pal makes a "muscle" from a stretchy band and the arm bends. Part 2 (stuck up): Pal pushes the band to bring the arm down, but a band (and a
muscle) can only pull; muscles work in pairs: the triceps pulls the arm straight; a blue band underneath, and the arm goes up and down; legs
have pairs too when you run. Part 3 (who pulls?): these muscles move when you think about moving; some muscles work on their own: the heart,
which never gets tired, and the stomach's walls; face muscles help you smile and talk; arm muscles tire easily; being active keeps you fit
and healthy; callback: at the park the Robo-Arm lifts the ball. Problems of three kinds: nothing moves (floppy), it cannot come back (pull
only), who does the pulling (control). Nobody is in danger; the only thing a child could copy is bending an arm, smiling and playing.

FACTS, read at the source on Dec 16 2026 about 10:25 PM ET (five pages read in this session by the page reader; quotes copied from the page
text, each under 125 characters; the reader served stored copies of the Cleveland Clinic pages dated Dec 13 and Dec 15 2026):
 [KH]  KidsHealth (Nemours), "Bones, Muscles & Joints" (kidshealth.org/NAPNAP/en/kids/muscles.html, same text at /RadyChildrens/en/kids/bones.html):
       "Skeletal muscle is attached by cord-like tendons to bone, such as in the legs, arms, and face."   "Muscles move body parts by contracting
       and then relaxing."   "Muscles can pull bones, but they can't push them back to the original position."   "So they work in pairs of flexors
       and extensors."   "When you bend at your elbow, the biceps contracts."   "Then the biceps relaxes and the triceps contracts to straighten
       the elbow."   "Examples of smooth muscles are the walls of the stomach and intestines"   "We can't consciously control our smooth muscles"
       "us communicate when we smile and talk"   "us stay physically fit and healthy when we exercise"   "They can contract (shorten or tighten)
       quickly and powerfully, but they tire easily."
 [CC]  Cleveland Clinic, "Muscle" (my.clevelandclinic.org/health/body/21887-muscle): "There are more than 600 muscles located almost everywhere
       throughout your body."   "Tendons attach skeletal muscles to bones all over your body."   "Your heart is an involuntary muscle — it beats on
       its own without your input."   "Skeletal muscles are voluntary — they move when you think about moving that part of your body."
       "They'll suggest exercises, movements or physical activities that'll keep you strong, safe and healthy."
 [CS]  Cleveland Clinic, "Skeletal Muscle" (my.clevelandclinic.org/health/body/21787-skeletal-muscle): "Tendons (tough bands of connective tissue)
       attach skeletal muscle tissue to bones throughout your body."   "The fibers contract (tighten), which allows the muscles to move bones"
 [CK]  CK-12 Life Science for Middle School 11.10 "Skeletal Muscles" (k12.libretexts.org): "When muscles contract, they get shorter."   "By
       contracting, muscles pull on bones and allow the body to move."   "the biceps and triceps muscles work together to allow you to bend and
       straighten your elbow."   "The hamstrings and quadriceps work together as a pair to move your legs back and forth while you run."
       "luckily the heart muscle never gets tired."
 Said as: more than 600 muscles, all over the body, in the arms, legs, tummy and face [CC, KH]; a muscle is tied to a bone by a strong cord, a
 tendon [KH, CC, CS]; when the biceps gets shorter it pulls and the elbow bends; muscles move bones by pulling [CK, KH]; muscles can pull bones
 but can't push them back [KH]; they work in pairs: the biceps rests and the triceps pulls to straighten the arm [KH, CK]; a muscle in front of the
 thigh and one behind it pull in turn when you run, and the leg swings back and forth [CK]; arm and leg muscles move when you think about moving
 [CC]; the heart is a muscle that beats on its own, and it never gets tired [CC, CK]; the walls of the stomach have muscles that work by themselves
 [KH]; face muscles help you smile and talk [KH]; arm muscles can tire quickly [KH]; moving and playing keeps you fit and healthy and strong [KH, CC].
 Read but NOT said: the biggest and smallest muscle (no page read today names them), intestines in detail, the names hamstrings and quadriceps,
 flexor and extensor, "contracts" (said as "gets shorter"), anything about injuries.
 Not facts, said as what happens in THIS story: the Robo-Arm and its stretchy bands (a model, not a body), the robots' motors, the flights, the
 park game. Pictures that are ours: the see-through child, the muscle colours, the arrows.
 IMPROVE kept (Dec 10-16): board props at about 60% of the board view's height; words at fy .2-.3, never top-left (the mark) or below .8; close
 cameras 1.22-1.3 x wider so a word fits beside the head (fx .82 fy .26); 9:16 words at .3 or lower in the view; GP(place) for every Gizmo 9:16
 camera; robots fly out of the top of the 9:16 frame; a cue on a repeated word carries its number; the hook's promise whole on frame one; a
 fromTo draws its start state on frame one (rain from the first frame in gc_ep23): a thing that must appear later starts hidden and comes ON.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_gizmo as G
import art_gc_ep03 as A3      # gpark
import art_gc_ep09 as A9      # gyard
import art_gc_ep23 as A23     # Pal
import art_gc_ep24 as A       # this story's props
from kit import Kit, prop, W
import kit as _kit
from intro_gizmo import GZ_INTRO_STAGES, gz_intro_shots      # Gizmo's main intro (owner, Nov 21 2026 12:18 PM)
from quiz import pick


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras (gc_ep23's helper): fy kept between .2 and .78, never top-left (the mark),
    9:16 words for the END camera and never above .3 of the 9:16 height."""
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
            pf = w[6] if len(w) > 6 else (.5, .32); pk = w[7] if len(w) > 7 else min(w[4] if len(w) > 4 else 1.0, 1.2)
            pf = (pf[0], max(.3, pf[1]))
            pw, pw2 = pc[2] * 9 / 16, pc2[2] * 9 / 16
            X = pc2[0] + (pf[0] - .5) * pw2; Y = pc2[1] + (pf[1] - .5) * pc2[2]
            pf = (round(.5 + (X - pc[0]) / pw, 3), round(.5 + (Y - pc[1]) / pc[2], 3))
            while len(w) < 8: w.append({4: 1.0, 5: "", 6: (.5, .32), 7: 1.0}[len(w)])
            w[6], w[7] = pf, pk * pw2 / pw
        if len(w) > 6 and w[6][1] < .3 and not (isinstance(pc, tuple) and isinstance(pc2, tuple) and pc2 != pc): w[6] = (w[6][0], .3)
        out.append(tuple(w))
    kw.setdefault("who", "gizmo")
    return _kit.S(place, cam, say, words=out, **kw)


BOILER = ("Gizmo Explains makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 4-8. "
          "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.")
SRC = ("Where the facts come from: KidsHealth from Nemours (Bones, Muscles and Joints), Cleveland Clinic (Muscle; Skeletal Muscle), "
       "CK-12 Life Science (Skeletal Muscles).")
EP = {"id": "gc_ep24", "nest": True, "beat": True, "voice": "am_michael", "speed": 0.85, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0, "wm": "brand/gizmo",
      "cast": {"gizmo": {"voice": "am_michael", "speed": 0.85}, "pal": {"voice": "af_sarah", "speed": .84, "pitch": 3, "formant": 1.1, "gain": .9}},
      "title": "How Do Our Muscles Help Us Move? Gizmo Explains", "thumb_text": "FLOP!", "series": "Gizmo Explains",
      "description": ("How do our muscles help us move? Gizmo the robot and his little helper Pal build a Robo-Arm that just flops, and find out "
                      "what a kid's arm has that theirs does not. A gentle science story for ages 4-8, with a little quiz at the end.\n"
                      "Kids see that the body has more than 600 muscles; that tendons tie muscles to bones; that a muscle gets shorter and pulls "
                      "on a bone, and that muscles can pull but cannot push; that muscles work in pairs, like the biceps that bends the elbow and "
                      "the triceps that straightens it; that some muscles move when we think about moving, while the heart and the stomach's "
                      "muscles work on their own; that face muscles help us smile and talk; and that moving and playing helps keep us fit and healthy.\n\n"
                      + BOILER + "\n\n" + SRC),
      "tags": ["how do muscles work", "muscles for kids", "how do muscles help us move", "biceps and triceps for kids", "muscles pull bones",
               "human body for kids", "science for kids", "Gizmo Explains", "Gizmo the robot", "kindergarten science", "body science for kids",
               "tendons for kids", "heart is a muscle"]}

# ------------------------------------------------------------------ stages (Gizmo and Pal; Pal is the smaller robot)
GZ = lambda x, y, s=.6: ("gizmo", "gizmo", x, y, s)
PL = lambda x, y, s=.42: ("pal", "pal", x, y, s)
STAGES = {"gbench": [GZ(380, 860), PL(700, 870)],
          "gpark": [GZ(420, 960), PL(730, 965)],
          "gmeadow": [GZ(560, 920, .62), PL(900, 925, .44)],
          "gyard": [GZ(520, 960), PL(840, 965)],
          "glab": [GZ(640, 900, .66), PL(1060, 905, .46)],
          "paper_gz": [], **GZ_INTRO_STAGES}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
GP = lambda place, **k: WV(place, ["gizmo"], **{"floor": .72, "top": .42, **k})
PP = lambda place, **k: WV(place, ["pal"], **{"floor": .72, "top": .46, **k})
TWO = lambda place, **k: WV(place, ["gizmo", "pal"], **{"floor": .68, "top": .38, **k})
GC = lambda place, w=900, dx=0, dy=0: C(place, "gizmo", "all", round(w * 1.22), dx, dy)
PC = lambda place, w=700, dx=0, dy=0: C(place, "pal", "all", round(w * 1.3), dx, dy)
PAIR = lambda place, w=1100: (round((P(place, "gizmo", "all")[0] + P(place, "pal", "all")[0]) / 2), round((P(place, "gizmo", "all")[1] + P(place, "pal", "all")[1]) / 2) - 20, w)


# ------------------------------------------------------------------ moves (Gizmo's arms stay between -50 and -85 degrees)
def ARMS(at, who, l, r, hold=1.4, what=""):
    kl = [{"rotation": l, "svgOrigin": "-120 120", "duration": .3}, {"rotation": l, "svgOrigin": "-120 120", "duration": hold}, {"rotation": 0, "svgOrigin": "-120 120", "duration": .3}]
    kr = [{"rotation": r, "svgOrigin": "120 120", "duration": .3}, {"rotation": r, "svgOrigin": "120 120", "duration": hold}, {"rotation": 0, "svgOrigin": "120 120", "duration": .3}]
    return [("to", at, "#{p}%s-al" % who, {"keyframes": kl}, what or f"{who} moves the arms"), ("to", at, "#{p}%s-ar" % who, {"keyframes": kr}, "")]
def WAVE(at, who="gizmo", n=3):
    k = [{"rotation": -70, "svgOrigin": "120 120", "duration": .25}] + [{"rotation": r, "svgOrigin": "120 120", "duration": .2} for _ in range(n) for r in (-50, -84)] + [{"rotation": 0, "svgOrigin": "120 120", "duration": .3}]
    return ("to", at, "#{p}%s-ar" % who, {"keyframes": k}, f"{who} waves")
def IDEA(at, who="gizmo"):
    k = [{"opacity": 1, "duration": .12}] + [{"opacity": o, "duration": .18} for o in (.55, 1, .55, 1, 0)]
    return [("to", at, "#{p}%s-glow" % who, {"keyframes": k}, f"{who}'s antenna lights up"),
            ("to", at, "#{p}%s-ar" % who, {"keyframes": [{"rotation": -82, "svgOrigin": "120 120", "duration": .25}, {"rotation": -82, "svgOrigin": "120 120", "duration": 1.1}, {"rotation": 0, "svgOrigin": "120 120", "duration": .3}]}, "")]
def POINT(at, who="gizmo", hold=1.4): return ARMS(at, who, 0, -60, hold, f"{who} points")
def POINTL(at, who="pal", hold=1.4): return ARMS(at, who, 60, 0, hold, f"{who} points")
def WIDEARMS(at, who="gizmo", hold=1.4): return ARMS(at, who, 45, -45, hold, f"{who} opens the arms wide")
def HOP(at, who="gizmo", n=1): return ("hop", at, who, n)
def FACE(at, who, mood): return ("face", at, who, mood)
def FLY(at, who, x, y, d=1.2): return ("fly", at, who, x, y, d)
def ON(at, sel, what="it appears"): return ("to", at, sel, {"opacity": 1, "duration": .3}, what)
def OFF(at, sel, what=""): return ("to", at, sel, {"opacity": 0, "duration": .3}, what)
def PULSE(at, sel, n=3, s=1.1): return ("to", at, sel, {"scale": s, "transformOrigin": "50% 50%", "duration": .22, "yoyo": True, "repeat": n}, "it pulses")
def SET(sel, **v): return ("fromto", 0, sel, dict(v), dict(v, duration=.01), "")


# the Robo-Arm (prop "ra"): turn the forearm, swap the bands with it
def ROT(at, deg, d=.6, sel="#{p}ra", what="the Robo-Arm's forearm turns at the elbow"):
    return ("to", at, sel + "-fore", {"rotation": deg, "svgOrigin": "0 0", "duration": d, "ease": "sine.inOut"}, what)
def SWAP(at, a, b, d=.6, sel="#{p}ra"):
    return [("to", at, f"{sel}-{a}", {"opacity": 0, "duration": d}, ""), ("to", at, f"{sel}-{b}", {"opacity": 1, "duration": d}, "")]
def FLOPS(at, sel="#{p}ra", n=1):
    kf = [{"rotation": -30, "svgOrigin": "0 0", "duration": .35, "ease": "power1.out"}, {"rotation": A.FLOP, "svgOrigin": "0 0", "duration": .5, "ease": "bounce.out"}] * n
    return ("to", at, sel + "-fore", {"keyframes": kf}, "Pal lifts the forearm and it flops down")
def UPDOWN(at, n=2, sel="#{p}ra"):
    """pink pulls up, blue pulls down, n times (forearm keyframes; the bands swap on the same beats)"""
    out = []; t = 0.0
    kf = []
    for k in range(n):
        kf += [{"rotation": A.BENT, "svgOrigin": "0 0", "duration": .6, "ease": "sine.inOut"}, {"rotation": A.BENT, "svgOrigin": "0 0", "duration": .3}, {"rotation": 0, "svgOrigin": "0 0", "duration": .6, "ease": "sine.inOut"}, {"rotation": 0, "svgOrigin": "0 0", "duration": .3}]
    out.append(("to", at, sel + "-fore", {"keyframes": kf}, "the Robo-Arm bends up and goes down again"))
    for nm, seq in (("top0", [0, 0, 1, 1]), ("top1", [1, 1, 0, 0]), ("bot0", [0, 0, 1, 1]), ("bot1", [1, 1, 0, 0])):
        k2 = []
        for k in range(n): k2 += [{"opacity": seq[0], "duration": .6}, {"opacity": seq[1], "duration": .3}, {"opacity": seq[2], "duration": .6}, {"opacity": seq[3], "duration": .3}]
        out.append(("to", at, f"{sel}-{nm}", {"keyframes": k2}, ""))
    return out
# the child's arm on the board (prop "ap")
def BEND(at, deg=-70, sel="#{p}ap", d=.8, what="the lower arm bends up at the elbow"):
    return ("to", at, sel + "-fore", {"rotation": deg, "svgOrigin": "0 0", "duration": d, "ease": "sine.inOut"}, what)
def BULGE(at, part="bi", sel="#{p}ap", up=True, what="the muscle gets shorter and fatter as it pulls"):
    v = {"scaleX": .78, "scaleY": 1.45} if up else {"scaleX": 1, "scaleY": 1}
    return ("to", at, f"{sel}-{part}", dict(v, transformOrigin="0% 50%" if part == "bi" else "0% 50%", duration=.8, ease="sine.inOut"), what if up else "")
def RUN(at, n=3, sel="#{p}lp"):
    kf = []
    for _ in range(n): kf += [{"rotation": 55, "svgOrigin": "0 0", "duration": .5, "ease": "sine.inOut"}, {"rotation": -5, "svgOrigin": "0 0", "duration": .5, "ease": "sine.inOut"}]
    out = [("to", at, sel + "-shin", {"keyframes": kf}, "the lower leg swings back and forth")]
    for nm, a, b in (("back", 1, 0), ("front", 0, 1)):
        k2 = []
        for _ in range(n): k2 += [{"scaleX": 1 + .3 * a, "scaleY": 1 - .15 * a, "transformOrigin": "50% 50%", "duration": .5}, {"scaleX": 1 + .3 * b, "scaleY": 1 - .15 * b, "transformOrigin": "50% 50%", "duration": .5}]
        out.append(("to", at, f"{sel}-{nm}", {"keyframes": k2}, ""))
    return out
def BEAT(at, sel="#{p}in-heart", n=6): return ("to", at, sel, {"scale": 1.12, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the heart beats")
def SQUEEZE(at, sel="#{p}in-tum", n=3): return ("to", at, sel, {"scaleX": .9, "scaleY": 1.08, "transformOrigin": "50% 50%", "duration": .55, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the stomach squeezes")

# ------------------------------------------------------------------ props
RA_B = (1380, 484, .7)                                   # the Robo-Arm on the bench (base on the bench top, y 740)
def ARM(rest=0, top=0, bot=0, ball=0, at=RA_B): return prop("ra", lambda p: A.robarm(p, 0, top, bot, ball), *at, False, p=at)
def rest_fx(deg): return [SET("#{p}ra-fore", rotation=deg, svgOrigin="0 0")] if deg else []
BOARD = (960, 540, 1500); PBOARD = (960, 470, 1700)
b_kid = lambda: prop("km", A.kidmus, 960, 540, .48, p=(960, 640, .62))
b_arm = lambda: prop("ap", A.armpair, 1000, 700, .95, p=(985, 760, .8))
b_leg = lambda: prop("lp", A.legpair, 940, 590, .6, p=(960, 600, .7))
b_in = lambda: prop("in", A.inside, 960, 560, .82, p=(960, 660, 1.0))
b_smile = lambda: prop("sm", A.smile, 960, 560, .82, p=(960, 660, 1.0))
b_play = lambda: prop("pc", lambda p: A.play(p, 0), 960, 600, .72, p=(960, 660, .72))

# cameras for the Robo-Arm
ARMC = (1390, 420, 1450); PARM = (1390, 420, 1750)
BENCH = (1000, 520, 1920)
RA_P = (1400, 715, .66)                                   # the Robo-Arm in the park, on the grass (base bottom at 715 + 366 * .66 = 957)
PARKARM = (1300, 600, 1500); PPARKARM = (1360, 620, 1750)

# ------------------------------------------------------------------ the end quiz: 4-6 questions about what the episode SHOWED (quiz.py)
BANK = [
    {"q": "Can a muscle push a bone, or can it only pull?", "right": "ONLY PULL", "wrong": ["PUSH"],
     "rev": "Only pull! Muscles pull bones, but they can't push them back.", "show": "pull", "word": "PULL!"},
    {"q": "What ties a muscle to a bone? A tendon, or a button?", "right": "TENDON", "wrong": ["BUTTON"],
     "rev": "A tendon! It's a strong cord from the muscle to the bone.", "show": "tendon", "word": "TENDON!"},
    {"q": "Which muscle beats all on its own? Your heart, or your arm?", "right": "HEART", "wrong": ["ARM"],
     "rev": "Your heart! It beats on its own, all day and all night.", "show": "heart", "word": "HEART!"},
    {"q": "How many muscles does your body have? More than six hundred, or just six?", "right": "600+", "wrong": ["6"],
     "rev": "More than six hundred! They're all over your body.", "show": "kid", "word": "600+!"},
    {"q": "To bend and straighten an arm, do muscles work in pairs, or all alone?", "right": "PAIRS", "wrong": ["ALONE"],
     "rev": "In pairs! One pulls to bend, and one pulls to straighten.", "show": "arm", "word": "PAIRS!"},
]

SHOTS = [
    # ---------------------------------------------------------------- HOOK: the flopping Robo-Arm is on frame one
    S("gbench", (1180, 520, 1500), "How do our muscles help us move, Gizmo? My Robo-Arm won't move at all. It just flops!", who="pal", q=True, tag="hook: how do muscles help us move?",
      cam2=(1220, 520, 1400), pcam=(1250, 560, 1750), pcam2=W((1250, 560, 1750), .96), props=[ARM()], hide=["gizmo"], move={"pal": (860, 870, .42)},
      fx=[*rest_fx(A.FLOP), FACE(0.02, "pal", "sad"), FLOPS("w:flops!"), *POINTL("w:Robo-Arm", "pal", 1.2), PULSE(0.3, "#{p}ra-g0", 1, 1.0), ON(0.2, "#{p}ra-g0"), OFF("w:move", "#{p}ra-g0")],
      words=[("w:flops!", "FLOP!", .8, .26, .9, "sun", (.5, .32), .9)]),
    S("gbench", PAIR("gbench", 1150), "I'm Gizmo, and this is my little helper, Pal. Today, we learn how muscles move a body, and we fix that arm!", tag="hook: Gizmo and Pal",
      cam2=PAIR("gbench", 1080), pcam=TWO("gbench"), pcam2=W(TWO("gbench"), .96), fx=[WAVE("w:Gizmo,"), HOP("w:Pal.", "pal"), *IDEA("w:muscles")],
      words=[("w:Gizmo,", "GIZMO", .3, .3, .9, "pill", (.5, .32), .9), ("w:Pal.", "PAL", .74, .4, .9, "pill", (.5, .3), .8)]),
    # ---------------------------------------------------------------- MAIN INTRO (right after the hook; again as the last four shots)
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],
    # ---------------------------------------------------------------- PART 1: the floppy arm
    S("gbench", BENCH, "Pal built her arm just like a kid's: a bone on top, a bone below, and an elbow in the middle. But when she lets go... flop!", part=1, trans="iris", tag="the floppy arm",
      cam2=(1080, 520, 1800), pcam=PARM, pcam2=W(PARM, .95), props=[ARM()], fx=[*rest_fx(A.FLOP), PULSE("w:top,", "#{p}ra", 1, 1.02), ON("w:elbow", "#{p}ra-g0", "a ring around the elbow"), OFF("w:But", "#{p}ra-g0"),
                                                                             FLOPS("w:flop!"), FACE("w:flop!", "pal", "sad"), HOP("w:built", "pal")],
      words=[("w:elbow", "ELBOW", .62, .26, .8, "pill", (.3, .42), .8), ("w:flop!", "FLOP!", .82, .3, .9, "sun", (.72, .3), .9)]),
    S("gbench", ARMC, "Pal tries again. Lift it up, and... flop! Lift it up, and... flop!", who="pal", hide=["gizmo", "pal"], part=1, tag="Pal tries again",
      cam2=W(ARMC, .93), pcam=PARM, pcam2=W(PARM, .95), props=[ARM()], fx=[*rest_fx(A.FLOP), FLOPS("w:Lift:1"), FLOPS("w:Lift:2")],
      words=[("w:flop!:1", "FLOP!", .3, .3, .9, "sun", (.28, .32), .8), ("w:flop!:2", "FLOP!", .62, .3, .9, "sun", (.72, .32), .8)]),
    S("gbench", PC("gbench", 700), "A kid's arm doesn't flop like that! What does a kid's arm have, that my arm doesn't?", who="pal", part=1, tag="Pal: what does a kid's arm have?",
      cam2=PC("gbench", 650), pcam=PP("gbench"), pcam2=W(PP("gbench"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), HOP("w:flop", "pal"), *POINTL("w:have,")],
      words=[("w:have,", "WHAT?", .82, .26, 1.0, "sun", (.5, .32), .9)]),
    S("gbench", GC("gbench", 900), "Muscles! Robots like us move with motors. But kids move with muscles, and they have more than six hundred of them!", part=1, tag="Gizmo: muscles!",
      cam2=GC("gbench", 840), pcam=GP("gbench"), pcam2=W(GP("gbench"), .95), hide=["pal"], fx=[HOP("w:Muscles!"), *IDEA("w:Muscles!"), HOP("w:motors."), *WIDEARMS("w:hundred")],
      words=[("w:Muscles!", "MUSCLES!", .82, .26, .9, "sun", (.5, .32), .9), ("w:hundred", "600+", .82, .5, .9, "sun", (.5, .4), .9)]),
    S("paper_gz", BOARD, "Muscles are all over a kid's body: in the arms and legs, in the tummy, and even in the face.", part=1, tag="board: muscles everywhere",
      pcam=PBOARD, props=[b_kid()], cam2=W(BOARD, .9), fx=[PULSE("w:arms", "#{p}km-m", 1, 1.02), PULSE("w:legs,", "#{p}km-m", 1, 1.02), PULSE("w:tummy,", "#{p}km-m", 1, 1.02), PULSE("w:face.", "#{p}km-m", 1, 1.02), ON("w:all", "#{p}km-g0")],
      words=[("w:all", "600+ MUSCLES", .76, .26, .7, "sun", (.5, .3), .7)]),
    S("gbench", PC("gbench", 700), "More than six hundred! But how does a muscle make a bone move?", who="pal", part=1, tag="Pal: how does a muscle move a bone?",
      cam2=PC("gbench", 650), pcam=PP("gbench"), pcam2=W(PP("gbench"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), *ARMS("w:hundred!", "pal", 45, -45, 1.0), HOP("w:move?", "pal")],
      words=[("w:move?", "HOW?", .82, .26, 1.0, "sun", (.5, .32), .9)]),
    S("paper_gz", BOARD, "Here's a kid's arm. On top is a muscle called the biceps. A strong cord, called a tendon, ties it to the bone.", part=1, tag="board: biceps and tendon",
      pcam=PBOARD, props=[b_arm()], cam2=W(BOARD, .9), fx=[SET("#{p}ap-tri", opacity=.25), ON("w:biceps.", "#{p}ap-gb", "a ring around the biceps"), OFF("w:cord,", "#{p}ap-gb"), ON("w:tendon,", "#{p}ap-g1", "a ring around the tendon"), PULSE("w:ties", "#{p}ap-ten", 1, 1.05)],
      words=[("w:biceps.", "BICEPS", .3, .3, .8, "pill", (.3, .32), .8), ("w:tendon,", "TENDON", .72, .3, .8, "pill", (.7, .42), .8)]),
    S("paper_gz", BOARD, "Tendons are tough, like strong ropes. They tie muscles to bones all over the body: in the legs, the arms, and the face.", part=1, tag="board: tendons everywhere",
      pcam=PBOARD, props=[b_kid()], cam2=W(BOARD, .92), fx=[ON("w:Tendons", "#{p}km-g0", ""), PULSE("w:legs,", "#{p}km-m", 1, 1.02), PULSE("w:arms,", "#{p}km-m", 1, 1.02), PULSE("w:face.", "#{p}km-m", 1, 1.02)],
      words=[("w:ropes.", "STRONG ROPES", .76, .26, .7, "sun", (.5, .3), .7)]),
    S("paper_gz", BOARD, "When the biceps gets shorter, it pulls on the bone, and the elbow bends! That's how muscles move bones. They pull!", part=1, tag="board: the biceps pulls",
      pcam=PBOARD, props=[b_arm()], cam2=W(BOARD, .9), fx=[SET("#{p}ap-tri", opacity=.25), BULGE("w:shorter,"), BEND("w:pulls"), ON("w:elbow", "#{p}ap-g0", "a ring around the elbow"), OFF("w:That's", "#{p}ap-g0")],
      words=[("w:pull!", "PULL!", .74, .26, .9, "sun", (.5, .3), .9)]),
    S("gbench", PC("gbench", 700), "A muscle that pulls! I can make one, with a stretchy band!", who="pal", part=1, tag="Pal: a stretchy band!",
      cam2=PC("gbench", 650), pcam=PP("gbench"), pcam2=W(PP("gbench"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), *IDEA("w:make", "pal"), HOP("w:band!", "pal")],
      words=[("w:band!", "A BAND!", .82, .26, .9, "sun", (.5, .32), .9)]),
    S("gbench", ARMC, "Pal ties a pink band from the top part to the lower part. Then she pulls it tight...", hide=["gizmo", "pal"], part=1, tag="the pink band",
      cam2=W(ARMC, .92), pcam=PARM, pcam2=W(PARM, .95), props=[ARM()], fx=[*rest_fx(A.FLOP), ROT(0.2, 0, .8, what="Pal holds the forearm straight"), ON("w:band", "#{p}ra-top0", "the pink band appears"), ON("w:pulls", "#{p}ra-arr", "an arrow along the band"), PULSE("w:tight...", "#{p}ra-top0", 1, 1.03)],
      words=[("w:band", "PINK BAND", .3, .3, .8, "pill", (.5, .32), .8)]),
    S("gbench", ARMC, "And up comes the arm! The band got short and fat, just like a real biceps.", hide=["gizmo", "pal"], part=1, tag="the arm bends",
      cam2=W(ARMC, .94), pcam=PARM, pcam2=W(PARM, .96), props=[ARM(top=1)], fx=[ON(0.0, "#{p}ra-arr"), ROT("w:up", A.BENT, .7), *SWAP("w:up", "top0", "top1", .7), OFF("w:band", "#{p}ra-arr"), PULSE("w:fat,", "#{p}ra-top1", 1, 1.04)],
      words=[("w:up", "UP!", .62, .26, 1.0, "sun", (.5, .32), .9)]),
    S("gbench", PAIR("gbench", 1150), "It bends! My arm bends, just like a kid's! Gizmo, I made a muscle!", who="pal", part=1, tag="Pal: it bends!",
      cam2=PAIR("gbench", 1080), pcam=TWO("gbench"), pcam2=W(TWO("gbench"), .96), fx=[FACE(0.02, "pal", "happy"), HOP("w:bends!:1", "pal"), *ARMS("w:bends,", "pal", 45, -45, 1.0), HOP("w:muscle!", "gizmo"), WAVE("w:Gizmo,", "gizmo", 2)],
      words=[("w:bends!:1", "IT BENDS!", .8, .2, .9, "sun", (.5, .32), .9)]),
    # ---------------------------------------------------------------- PART 2: stuck up
    S("gbench", ARMC, "Now Pal wants the arm back down. So she pushes on the band. But the band just goes wiggly, and the arm stays up!", hide=["gizmo", "pal"], part=2, trans="iris", tag="Pal pushes the band",
      cam2=W(ARMC, .93), pcam=PARM, pcam2=W(PARM, .95), props=[ARM(top=2)], fx=[*rest_fx(A.BENT), ("to", "w:pushes", "#{p}ra-top1", {"opacity": 0, "duration": .3}, "the band goes slack"),
                                                                                   ("to", "w:pushes", "#{p}ra-top2", {"opacity": 1, "duration": .3}, "the band goes wiggly"), PULSE("w:wiggly,", "#{p}ra-top2", 2, 1.03), PULSE("w:stays", "#{p}ra-fore", 1, 1.02)],
      words=[("w:wiggly,", "WIGGLY!", .32, .3, .9, "sun", (.5, .32), .9)]),
    S("gbench", PC("gbench", 700), "Why won't my band push the arm, Gizmo?", who="pal", part=2, tag="Pal: why won't it push?",
      cam2=PC("gbench", 650), pcam=PP("gbench"), pcam2=W(PP("gbench"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "sad"), *POINTL("w:band")],
      words=[("w:push", "PUSH?", .82, .26, 1.0, "sun", (.5, .32), .9)]),
    S("gbench", GC("gbench", 900), "Because a band can only pull. And so can a muscle! Muscles pull bones, but they can't push them back.", part=2, tag="Gizmo: only pull",
      cam2=GC("gbench", 840), pcam=GP("gbench"), pcam2=W(GP("gbench"), .95), hide=["pal"], fx=[*IDEA("w:only"), HOP("w:muscle!"), *POINT("w:push")],
      words=[("w:only", "ONLY PULL!", .82, .26, .8, "sun", (.5, .32), .8)]),
    S("gbench", GC("gbench", 900), "Try it! Bend your elbow, and feel the top of your arm. That's your biceps, pulling!", part=2, tag="Gizmo: feel your biceps",
      cam2=GC("gbench", 840), pcam=GP("gbench"), pcam2=W(GP("gbench"), .95), hide=["pal"], fx=[HOP("w:Try"), *ARMS("w:Bend", "gizmo", 0, -80, 1.6, "Gizmo bends his arm up"), *IDEA("w:biceps,")],
      words=[("w:biceps,", "BICEPS!", .82, .26, .9, "sun", (.5, .32), .9)]),
    S("gbench", PC("gbench", 700), "Then how does a kid's arm ever get straight again?", who="pal", part=2, tag="Pal: how does it get straight?",
      cam2=PC("gbench", 650), pcam=PP("gbench"), pcam2=W(PP("gbench"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), HOP("w:straight", "pal"), *ARMS("w:again?", "pal", 60, -60, .8)],
      words=[("w:straight", "STRAIGHT?", .82, .26, .8, "sun", (.5, .32), .8)]),
    S("paper_gz", BOARD, "With a second muscle! Under the arm is the triceps. The biceps rests, the triceps pulls, and the arm goes straight.", part=2, tag="board: the triceps",
      pcam=PBOARD, props=[b_arm()], cam2=W(BOARD, .9), fx=[SET("#{p}ap-fore", rotation=A.BENT, svgOrigin="0 0"), SET("#{p}ap-bi", scaleX=.78, scaleY=1.45, transformOrigin="0% 50%"),
                                                           ON("w:triceps.", "#{p}ap-gt", "a ring around the triceps"), OFF("w:rests,", "#{p}ap-gt"), BULGE("w:rests,", up=False), BULGE("w:pulls,", "tri"), BEND("w:pulls,", 0)],
      words=[("w:triceps.", "TRICEPS", .3, .3, .8, "pill", (.3, .32), .8)]),
    S("paper_gz", BOARD, "Biceps pulls to bend. Triceps pulls to straighten. Muscles work in pairs, like a team!", part=2, tag="board: a team",
      pcam=PBOARD, props=[b_arm()], cam2=W(BOARD, .92), fx=[BULGE("w:Biceps"), BEND("w:Biceps", A.BENT, d=.7), BULGE("w:Triceps", up=False), BULGE("w:Triceps", "tri"), BEND("w:Triceps", 0, d=.7),
                                                           ("to", "w:Triceps", "#{p}ap-tri", {"scaleX": 1, "scaleY": 1, "duration": .8, "delay": 1.6}, ""), BULGE("w:team!"), BEND("w:team!", A.BENT, d=.7)],
      words=[("w:pairs,", "A TEAM!", .3, .26, .9, "sun", (.5, .3), .9)]),
    S("gbench", PC("gbench", 700), "A team! My Robo-Arm needs a partner band!", who="pal", part=2, tag="Pal: a partner band!",
      cam2=PC("gbench", 650), pcam=PP("gbench"), pcam2=W(PP("gbench"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), *IDEA("w:partner", "pal"), HOP("w:team!", "pal")],
      words=[("w:partner", "A PARTNER!", .82, .26, .8, "sun", (.5, .32), .8)]),
    S("gbench", ARMC, "Pal ties a blue band under the arm. Now the blue band pulls, and down comes the arm!", hide=["gizmo", "pal"], part=2, tag="the blue band",
      cam2=W(ARMC, .93), pcam=PARM, pcam2=W(PARM, .95), props=[ARM(top=3)], fx=[*rest_fx(A.BENT), ON("w:blue:1", "#{p}ra-bot1", "the blue band appears"), ON("w:pulls,", "#{p}ra-arr2", "an arrow along the blue band"),
                                                                                   ROT("w:down", 0, .7), *SWAP("w:down", "bot1", "bot0", .7), *SWAP("w:down", "top2", "top0", .7), OFF("w:arm!", "#{p}ra-arr2")],
      words=[("w:down", "DOWN!", .62, .74, 1.0, "sun", (.5, .32), .9)]),
    S("gbench", PC("gbench", 700), "Hooray! Now my arm can go up, and down again!", who="pal", part=2, tag="Pal: hooray!",
      cam2=PC("gbench", 650), pcam=PP("gbench"), pcam2=W(PP("gbench"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), HOP("w:Hooray!", "pal", 2), *ARMS("w:up,", "pal", 60, -60, .8)],
      words=[("w:Hooray!", "HOORAY!", .82, .26, .9, "sun", (.5, .32), .9)]),
    S("gbench", BENCH, "Pink pulls up, blue pulls down. Up, down, up, down! The Robo-Arm waves hello!", part=2, tag="up and down",
      cam2=(1100, 520, 1760), pcam=PARM, pcam2=W(PARM, .95), props=[ARM(top=1, bot=1)], fx=[*UPDOWN("w:Pink", 2), *UPDOWN("w:waves", 1), HOP("w:Up,:1", "pal"), FACE("w:waves", "pal", "happy"), WAVE("w:hello!", "pal", 3)],
      words=[("w:Up,:1", "UP, DOWN!", .45, .22, .9, "sun", (.5, .32), .9)]),
    S("paper_gz", BOARD, "Legs have teams too. When you run, a muscle in front of the thigh and one behind it pull in turn, and the leg swings.", part=2, tag="board: the leg team",
      pcam=PBOARD, props=[b_leg()], cam2=W(BOARD, .9), fx=[ON("w:front", "#{p}lp-gf", "a ring around the muscle in front"), ON("w:behind", "#{p}lp-gk", "a ring around the muscle behind"), OFF("w:pull", "#{p}lp-gf"), OFF("w:pull", "#{p}lp-gk"), *RUN("w:run,", 2), *RUN("w:swings.", 2)],
      words=[("w:run,", "RUN!", .74, .26, .9, "sun", (.5, .3), .9)]),
    S("gbench", GC("gbench", 900), "Swing, pull, swing, pull! Every step you run, your leg muscles take turns.", part=2, tag="Gizmo: take turns",
      cam2=GC("gbench", 840), pcam=GP("gbench"), pcam2=W(GP("gbench"), .95), hide=["pal"], fx=[HOP("w:Swing,:1"), HOP("w:Swing,:2"), *WIDEARMS("w:turns.")],
      words=[("w:turns.", "TAKE TURNS!", .82, .26, .8, "sun", (.5, .32), .8)]),
    S("gbench", PC("gbench", 700), "My arm can wave! But wait. I have to pull the bands myself. Who pulls a kid's muscles?", who="pal", part=2, tag="Pal: who pulls a kid's muscles?",
      cam2=PC("gbench", 650), pcam=W(PP("gbench"), 1.1), pcam2=W(PP("gbench"), .72), hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), WAVE("w:wave!", "pal", 2), FACE("w:wait.", "pal", "wow"), *POINTL("w:Who")],
      words=[("w:Who", "WHO PULLS?", .82, .26, .8, "sun", (.5, .32), .8)]),
    # ---------------------------------------------------------------- PART 3: who does the pulling?
    S("gyard", PAIR("gyard", 1200), "You do! Arm and leg muscles move when you think about moving. Think, wave, and the arm muscles pull!", part=3, trans="iris", tag="Gizmo: you do!",
      cam2=PAIR("gyard", 1120), pcam=TWO("gyard"), pcam2=W(TWO("gyard"), .95), move={"gizmo": (200, 700), "pal": (470, 720)},
      fx=[FLY(0.05, "gizmo", 520, 960, 1.6), FLY(0.2, "pal", 840, 965, 1.6), *IDEA("w:think"), WAVE("w:wave,", "gizmo", 3), WAVE("w:pull!", "pal", 2)],
      words=[("w:think", "THINK!", .58, .2, .9, "sun", (.5, .32), .9)]),
    S("gyard", PC("gyard", 700), "So kids are the boss of their muscles?", who="pal", part=3, tag="Pal: the boss?",
      cam2=PC("gyard", 650), pcam=PP("gyard"), pcam2=W(PP("gyard"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), HOP("w:boss", "pal")],
      words=[("w:boss", "THE BOSS?", .82, .26, .9, "sun", (.5, .32), .9)]),
    S("gyard", GC("gyard", 900), "Of a lot of them! But some muscles work all on their own, without you thinking at all.", part=3, tag="Gizmo: some work on their own",
      cam2=GC("gyard", 840), pcam=GP("gyard"), pcam2=W(GP("gyard"), .95), hide=["pal"], fx=[HOP("w:lot"), *POINT("w:own,"), *IDEA("w:thinking")],
      words=[("w:own,", "ON THEIR OWN!", .8, .26, .6, "sun", (.5, .32), .7)]),
    S("paper_gz", BOARD, "Your heart is a muscle! It beats on its own, all day and all night, and it never gets tired.", part=3, tag="board: the heart",
      pcam=PBOARD, props=[b_in()], cam2=W(BOARD, .9), fx=[ON("w:heart", "#{p}in-g0", "a ring around the heart"), BEAT("w:heart", n=9)],
      words=[("w:beats", "BEAT, BEAT!", .8, .26, .8, "sun", (.5, .3), .8)]),
    S("gyard", PC("gyard", 700), "All night? Even when kids are fast asleep?", who="pal", part=3, tag="Pal: even asleep?",
      cam2=PC("gyard", 650), pcam=PP("gyard"), pcam2=W(PP("gyard"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), HOP("w:asleep?", "pal")],
      words=[("w:asleep?", "ASLEEP?", .82, .26, .9, "sun", (.5, .32), .9)]),
    S("gyard", GC("gyard", 900), "Yes! Even then, your heart keeps on beating, all by itself.", part=3, tag="Gizmo: even then",
      cam2=GC("gyard", 840), pcam=GP("gyard"), pcam2=W(GP("gyard"), .95), hide=["pal"], fx=[HOP("w:Yes!"), *IDEA("w:beating,")],
      words=[("w:beating,", "BEAT, BEAT!", .82, .26, .8, "sun", (.5, .32), .8)]),
    S("paper_gz", BOARD, "The walls of your stomach have muscles too. They squeeze and work by themselves, while you play.", part=3, tag="board: the stomach",
      pcam=PBOARD, props=[b_in()], cam2=W(BOARD, .9), fx=[BEAT(0.1, n=8), ON("w:stomach", "#{p}in-g1", "a ring around the stomach"), SQUEEZE("w:squeeze", n=3)],
      words=[("w:squeeze", "SQUEEZE!", .74, .7, .8, "sun", (.5, .3), .8)]),
    S("gmeadow", PAIR("gmeadow", 1200), "Muscles inside, muscles outside! Do muscles help with smiling too?", who="pal", part=3, trans="iris", tag="Pal: smiling too?",
      cam2=PAIR("gmeadow", 1120), pcam=TWO("gmeadow"), pcam2=W(TWO("gmeadow"), .95), move={"gizmo": (300, 700, .62), "pal": (620, 720, .44)},
      fx=[FLY(0.05, "gizmo", 560, 920, 1.6), FLY(0.2, "pal", 900, 925, 1.6), FACE("w:smiling", "pal", "happy"), HOP("w:too?", "pal")],
      words=[("w:smiling", "SMILING?", .58, .2, .9, "sun", (.5, .32), .9)]),
    S("paper_gz", BOARD, "They do! Muscles in your face pull, and up goes a big smile. They help you talk, too.", part=3, tag="board: the smile",
      pcam=PBOARD, props=[b_smile()], cam2=W(BOARD, .9), fx=[ON("w:face", "#{p}sm-ch", "the cheek muscles show"), *SWAP("w:up", "m0", "m1", .5, "#{p}sm"), PULSE("w:smile.", "#{p}sm-ch", 1, 1.03), PULSE("w:talk,", "#{p}sm-m1", 2, 1.04)],
      words=[("w:smile.", "SMILE!", .76, .26, .9, "sun", (.5, .3), .9)]),
    S("gmeadow", PC("gmeadow", 700), "I smile with my screen. Kids smile with muscles!", who="pal", part=3, tag="Pal: I smile with my screen",
      cam2=PC("gmeadow", 650), pcam=PP("gmeadow"), pcam2=W(PP("gmeadow"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), HOP("w:screen.", "pal"), HOP("w:muscles!", "pal")],
      words=[("w:muscles!", "SMILE!", .82, .26, .9, "sun", (.5, .32), .9)]),
    S("gmeadow", GC("gmeadow", 900), "Arm muscles can get tired quickly. So kids rest a little, then off they go again!", part=3, tag="Gizmo: rest a little",
      cam2=GC("gmeadow", 840), pcam=GP("gmeadow"), pcam2=W(GP("gmeadow"), .95), hide=["pal"], fx=[*WIDEARMS("w:tired"), HOP("w:again!", "gizmo", 2)],
      words=[("w:rest", "REST!", .82, .26, .9, "sun", (.5, .32), .9)]),
    S("paper_gz", BOARD, "And running, jumping and playing, every day, help keep your muscles fit, healthy and strong!", part=3, tag="board: play every day",
      pcam=PBOARD, props=[b_play()], cam2=W(BOARD, .9), fx=[ON("w:running,", "#{p}pc-k0", "the ball card"), ON("w:jumping", "#{p}pc-k1", "the shoe card"), ON("w:playing,", "#{p}pc-k2", "the music card"), PULSE("w:strong!", "#{p}pc", 1, 1.03)],
      words=[("w:strong!", "STRONG!", .5, .2, .9, "sun", (.5, .3), .9)]),
    S("gpark", PARKARM, "Out in the park, Pal tries her Robo-Arm one more time. Pink pulls, and up comes the ball!", part=3, trans="iris", tag="the arm lifts the ball",
      cam2=W(PARKARM, .94), pcam=PPARKARM, pcam2=W(PPARKARM, .95), props=[ARM(top=1, bot=1, ball=1, at=RA_P)], move={"pal": (900, 700)},
      fx=[FLY(0.05, "pal", 730, 965, 1.4), ROT("w:up", A.BENT, .7), *SWAP("w:up", "top0", "top1", .7), *SWAP("w:up", "bot0", "bot1", .7), PULSE("w:ball!", "#{p}ra-ball", 2, 1.06), FACE("w:ball!", "pal", "happy")],
      words=[("w:ball!", "UP!", .35, .26, 1.0, "sun", (.5, .32), .9)]),
    S("gpark", PARKARM, "Blue pulls, and down it comes, gently. Up and down, like a team of muscles!", part=3, tag="the arm puts the ball down",
      cam2=W(PARKARM, .94), pcam=PPARKARM, pcam2=W(PPARKARM, .95), props=[ARM(top=2, bot=2, ball=1, at=RA_P)],
      fx=[SET("#{p}ra-fore", rotation=A.BENT, svgOrigin="0 0"), ROT("w:down", 0, .8), *SWAP("w:down", "top1", "top0", .8), *SWAP("w:down", "bot1", "bot0", .8), *UPDOWN("w:Up", 1)],
      words=[("w:team", "A TEAM!", .5, .26, .9, "sun", (.5, .32), .9)]),
    S("gpark", PAIR("gpark", 1200), "Muscles pull, and bones move. Now I know how muscles help us move!", who="pal", part=3, tag="Pal: now I know",
      cam2=PAIR("gpark", 1120), pcam=TWO("gpark"), pcam2=W(TWO("gpark"), .95), fx=[HOP("w:pull,", "pal"), *ARMS("w:move.", "pal", 45, -45, 1.0), HOP("w:know", "gizmo"), *IDEA("w:know", "pal")],
      words=[("w:know", "NOW I KNOW!", .78, .2, .8, "sun", (.5, .3), .8)]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("glab", PAIR("glab", 1300), "Quiz time! What do you remember about muscles?", beat="quiz", tag="quiz time", trans="iris",
          cam2=PAIR("glab", 1240), pcam=WV("glab", ["gizmo", "pal"], floor=.74, top=.42), fx=[*IDEA("w:Quiz"), HOP("w:remember", "pal")],
          words=[("w:Quiz", "QUIZ TIME!", .86, .42, .6, "sun", (.5, .3), 1.0)])]
_bank = {b["q"]: b for b in BANK}
QCAM = (960, 560, 1800); PQ = (960, 600, 1900)
for n, (question, options, correct) in enumerate(pick(EP["id"], BANK), 1):
    b = _bank[question]; last = question.rstrip("?").split()[-1] + "?"
    sh = b["show"]
    if sh == "pull":
        q = dict(place="gbench", cam=ARMC, props=[ARM(top=3)], fx=[*rest_fx(A.BENT), PULSE(0.3, "#{p}ra-top2", 2, 1.03)])
        r = dict(place="gbench", cam=ARMC, props=[ARM(top=1)], fx=[ON(0.2, "#{p}ra-arr"), ROT(0.3, A.BENT, .7), *SWAP(0.3, "top0", "top1", .7)])
    elif sh == "tendon":
        q = dict(place="paper_gz", cam=QCAM, props=[b_arm()], fx=[PULSE(0.3, "#{p}ap-ten", 2, 1.05)]); r = dict(place="paper_gz", cam=QCAM, props=[b_arm()], fx=[ON(0.3, "#{p}ap-g1")])
    elif sh == "heart":
        q = dict(place="paper_gz", cam=QCAM, props=[b_in()], fx=[BEAT(0.1, n=10)]); r = dict(place="paper_gz", cam=QCAM, props=[b_in()], fx=[BEAT(0.1, n=8), ON(0.3, "#{p}in-g0")])
    elif sh == "kid":
        q = dict(place="paper_gz", cam=QCAM, props=[b_kid()], fx=[PULSE(0.3, "#{p}km-m", 2, 1.02)]); r = dict(place="paper_gz", cam=QCAM, props=[b_kid()], fx=[ON(0.3, "#{p}km-g0"), PULSE(0.5, "#{p}km-m", 1, 1.02)])
    else:
        kf = [{"rotation": r, "svgOrigin": "0 0", "duration": .8, "ease": "sine.inOut"} for _ in range(4) for r in (A.BENT, 0)]
        kb = [dict(v, transformOrigin="0% 50%", duration=.8) for _ in range(4) for v in ({"scaleX": .78, "scaleY": 1.45}, {"scaleX": 1, "scaleY": 1})]
        kt = [dict(v, transformOrigin="0% 50%", duration=.8) for _ in range(4) for v in ({"scaleX": 1, "scaleY": 1}, {"scaleX": .78, "scaleY": 1.45})]
        q = dict(place="paper_gz", cam=QCAM, props=[b_arm()], fx=[("to", 0.3, "#{p}ap-fore", {"keyframes": kf}, "the arm bends and straightens, again and again"),
                                                                    ("to", 0.3, "#{p}ap-bi", {"keyframes": kb}, ""), ("to", 0.3, "#{p}ap-tri", {"keyframes": kt}, "")])
        r = dict(place="paper_gz", cam=QCAM, props=[b_arm()], fx=[SET("#{p}ap-fore", rotation=A.BENT, svgOrigin="0 0"), ON(0.2, "#{p}ap-gt"), BULGE(0.3, "tri"), BEND(0.3, 0)])
    def cams(d):
        if d["place"] == "paper_gz": return dict(cam2=W(QCAM, 1.04), pcam=PQ, pcam2=W(PQ, 1.04))
        return dict(cam2=W(ARMC, .96), pcam=PARM, pcam2=W(PARM, .96))
    QUIZ.append(S(q["place"], q["cam"], question, q=True, beat="quiz", tag=f"quiz {n}", pause=3.2, props=q["props"], hide=["gizmo", "pal"] if q["place"] == "gbench" else [],
                  fx=q["fx"] + [("signs", f"w:{last}", options, correct, "wait:2.0")], **cams(q)))
    QUIZ.append(S(r["place"], r["cam"], b["rev"], beat="quiz", tag=f"quiz {n}: {b['right'].lower()}", props=r["props"], hide=["gizmo", "pal"] if r["place"] == "gbench" else [],
                  fx=r["fx"], words=[(f"w:{b['rev'].split()[0]}", b["word"], .8, .3, .8, "sun", (.5, .3), .8)], **cams(r)))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + Gizmo's main intro again (no like-and-subscribe on Gizmo)
    S("gpark", PAIR("gpark", 1200), "Thanks for moving along with us, friends! See you soon!", tag="goodbye", cam2=PAIR("gpark", 1140), pcam=TWO("gpark"), pcam2=W(TWO("gpark"), .96),
      fx=[WAVE("w:Thanks", "gizmo", 5), WAVE("w:friends!", "pal", 4), HOP("w:soon!", "pal")],
      words=[("w:See", "BYE-BYE!", .8, .26, .9, "pill", (.5, .3), .9)]),
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],
]
for _s in SHOTS:
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)     # a picture board never drifts closer
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

# Shorts: each part whole, after its own mystery shot (never the quiz)
SHORTS = [
    {"id": "gc_ep24_short1", "title": "Why Does a Robot Arm Flop? Gizmo Explains", "band": ("WHY DOES", "IT FLOP?"), "thumb_text": "MUSCLES!", "part": 1,
     "extra_first": [S("gbench", ARMC, "Why does my Robo-Arm flop? Watch!", who="pal", hide=["gizmo", "pal"], part=1, q=True, tag="hook: why does it flop?", cam2=W(ARMC, .92),
                       pcam=PARM, pcam2=W(PARM, .92), props=[ARM()], fx=[*rest_fx(A.FLOP), FLOPS(0.4)],
                       words=[("w:flop?", "?", .5, .26, 1.4, "sun", (.5, .32), 1.4)])]},
    {"id": "gc_ep24_short2", "title": "Can a Muscle Push? Gizmo Explains", "band": ("CAN IT", "PUSH?"), "thumb_text": "WIGGLY!", "part": 2,
     "extra_first": [S("gbench", ARMC, "Can a muscle push? Look at this!", who="pal", hide=["gizmo", "pal"], part=2, q=True, tag="hook: can a muscle push?", cam2=W(ARMC, .92),
                       pcam=PARM, pcam2=W(PARM, .92), props=[ARM(top=3)], fx=[*rest_fx(A.BENT), PULSE(0.3, "#{p}ra-top2", 2, 1.03)],
                       words=[("w:push?", "?", .4, .3, 1.4, "sun", (.25, .34), 1.4)])]},
    {"id": "gc_ep24_short3", "title": "Who Is the Boss of Your Muscles? Gizmo Explains", "band": ("WHO IS", "THE BOSS?"), "thumb_text": "BEAT BEAT!", "part": 3,
     "extra_first": [S("paper_gz", BOARD, "Which muscle works without you even thinking? Watch!", part=3, q=True, tag="hook: which muscle works alone?", cam2=W(BOARD, .92),
                       pcam=PBOARD, pcam2=W(PBOARD, 1.04), props=[b_in()], fx=[BEAT(0.1, n=6)],
                       words=[("w:thinking?", "?", .76, .26, 1.4, "sun", (.5, .3), 1.4)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "gc_ep24": {"place": "gbench", "cam": (1300, 430, 1450), "actors": [],
                "props": [(lambda p: A.robarm(p, A.FLOP, 0, 0, 0), 1420, 470, .82)],
                "words": [("FLOP!", 1060, 230, 190, "sun")]},
    "gc_ep24_short1": {"place": "paper_gz", "cam": (960, 600, 1300), "actors": [],
                       "props": [(lambda p: A.armpair(p, A.BENT), 1100, 790, .8)],
                       "words": [("MUSCLES!", 540, 1640, 170, "sun")]},
    "gc_ep24_short2": {"place": "gbench", "cam": (1380, 420, 1300), "actors": [],
                       "props": [(lambda p: A.robarm(p, A.BENT, 3, 0, 0), 1380, 560, .95)],
                       "words": [("WIGGLY!", 540, 1640, 180, "sun")]},
    "gc_ep24_short3": {"place": "paper_gz", "cam": (960, 600, 1300), "actors": [],
                       "props": [(A.inside, 960, 760, .8)],
                       "words": [("BEAT BEAT!", 540, 1640, 160, "sun")]},
}
