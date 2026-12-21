"""gc_ep27: "How Does a Mirror Work?" - Gizmo Explains cartoon explainer (daily run Dec 20 2026, session_014CFVfXh4UQVjT9oxvDY6Vn).
Told by FLOW (docs/CARTOON_RUN.md "FLOW"): one story without stopping, Gizmo and Pal talking, ONE quiz at the end, the goodbye, Gizmo's main intro.

The story: Pal meets a pink robot in the lab's big mirror. Part 1 (what is a mirror?): it is Pal's own light, bounced back; Pal wants a mirror by her
bed and tries white paper: no Pal; paper is bumpy up close and scatters the light, a mirror is very smooth glass with a thin layer of metal; a shiny
tray shows a blurry Pal. Part 2 (backwards): Pal's HELLO sign looks backwards in the mirror; the same side stays on the same side; a mirror flips
front to back, and Pal turned the sign around herself; a clear sheet shows it; she writes the sign the wrong way around and the mirror says HELLO.
Part 3 (around the corner): the ball rolls behind the toy box; a ball bounces off a wall as slanted as it came, light does the same at a mirror; a
tilted mirror shows the ball; a periscope; a still pond and its ripples; a spoon at home; callback: Pal waves at her mirror. Problems of three
kinds: the wrong stuff (paper), a puzzle (letters), something hidden. Nobody is in danger; what a child could copy is a sign, paper and a spoon.
No sunlight is bounced anywhere, no mirror is broken or carried by hand.

FACTS, read at the source on Dec 20 2026 about 10:35 PM ET by the page reader (all eight pages answered; the ones marked * were stored copies):
 [SB] Science Buddies lesson plan "Mirror, Mirror on the Wall..." (Svenja Lohner; the page was read to 69%): "We see objects when they reflect light that
      then enters our eyes."  "The mirror reflects this light back into our eyes, and we see an image of ourselves!"  "Bumps on their surface cause
      light to reflect in many different directions."  "the angle at which the light hits the reflecting surface is identical to the angle at which
      it bounces back"
 [W*] Wonderopolis "How Do Mirrors Work?": "The key factor is a smooth surface, because rough surfaces scatter light instead of reflecting it."
      "coated on one side with a thin film of metal, such as silver or aluminum"  "calm, dark water has been used as a mirror"
      "mirrors are used to make periscopes that can extend vision beyond the line of sight"
 [MF] Mental Floss "How Do Mirrors Work?" (Anna Green): "Most household mirrors are made of glass with a thin layer of metal backing (usually
      aluminum)"  "Light passes through the glass part of the mirror and is reflected by the metal."  "When rays of light hit rough surfaces, they
      bounce the light back in all directions."  ripples: "your reflection will become distorted, or more diffuse."
 [K]  Kiddle "Mirror Facts for Kids": "When light hits a mirror, it bounces off at the same angle it hit."  "Imagine a ball bouncing off a wall: it
      bounces off at the same angle it came in."  "Sometimes, a flat piece of metal or even the surface of water can act like a mirror."
      "if you hold writing up to a mirror, it will appear backwards"  "reverse things in the direction that is straight out from its surface"
 [TA] West Texas A&M, Christopher S. Baird: "Mirrors do not flip left to right. They flip front to back."
 [ET] Explain that Stuff "How mirrors work" (Chris Woodford): "What they really do is flip things front-back"; on clear plastic "what you write isn't
      inverted at all"
 [OS*] OpenStax University Physics 3, 1.2: "When you look at a piece of white paper, you are seeing light scattered from it."
 [Q*] Questacon "Reflections": "a spoon and you can see my reflection in the spoon."  "if I turn the spoon around now my reflection is upside down."
 NOT said: "left and right swap" (the topic list's angle: [TA] and [ET] say it is not what a mirror does), "angle", "reflection" as a drill, silver,
 how far behind the mirror the picture looks. Story, not facts: the robots, the lab, the paper, the tray, the toy box, the hidden ball.
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_gizmo as G
import art_gc_ep07 as A7      # gkitchen
import art_gc_ep09 as A9      # gyard
import art_gc_ep23 as A23     # Pal
import art_gc_ep27 as A       # this story's places and props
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

SRC = ("Where the facts come from: Science Buddies (Mirror, Mirror on the Wall), Wonderopolis (How Do Mirrors Work?), Mental Floss (How Do Mirrors Work?), "
       "Kiddle (Mirror Facts for Kids), West Texas A&M University (Why do mirrors flip left to right and not up to down?), Explain that Stuff (How mirrors work), "
       "OpenStax University Physics (The Law of Reflection), Questacon (Reflections).")
EP = {"id": "gc_ep27", "nest": True, "beat": True, "voice": "am_michael", "speed": 0.85, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0, "wm": "brand/gizmo",
      "cast": {"gizmo": {"voice": "am_michael", "speed": 0.85}, "pal": {"voice": "af_sarah", "speed": .84, "pitch": 3, "formant": 1.1, "gain": .9}},
      "title": "How Does a Mirror Work? Gizmo Explains", "thumb_text": "THAT'S ME!", "series": "Gizmo Explains",
      "description": ("How does a mirror work? Pal, Gizmo's little helper robot, sees a pink robot in the big mirror, and it does everything she does! A gentle "
                      "science story for ages 4-8, with a little quiz at the end.\n"
                      "Kids see that we see ourselves in a mirror because light bounces off us, then off the mirror and back to our eyes; that a mirror is very "
                      "smooth, while paper is bumpy up close and scatters the light; that most mirrors are glass with a thin layer of metal on the back; that a "
                      "mirror flips things front to back; that light bounces off a mirror as slanted as it came in, so a tilted mirror can show what is around a "
                      "corner; and that still water and a shiny spoon can be mirrors, too.\n\n"
                      + BOILER + "\n\n" + SRC),
      "tags": ["how does a mirror work", "how do mirrors work for kids", "mirror science for kids", "reflection for kids", "light for kids",
               "why are mirrors backwards", "periscope for kids", "science for kids", "Gizmo Explains", "Gizmo the robot", "kindergarten science",
               "preschool science", "light bounces"]}

# ------------------------------------------------------------------ stages. gmirror: Pal from behind ("pal", pal_b) and her picture in the glass ("refl")
GZ = lambda x, y, s=.6: ("gizmo", "gizmo", x, y, s)
PL = lambda x, y, s=.42: ("pal", "pal", x, y, s)
PBX, PBY, PBS = 620, 1010, .56
RX, RY, RS = 1040, 800, .44
STAGES = {"gmirror": [("refl", "pal", RX, RY, RS), GZ(1600, 940), ("pal", "pal_b", PBX, PBY, PBS)],
          "gbench": [GZ(380, 860), PL(700, 870)],
          "glab": [GZ(480, 900, .62), PL(860, 905, .44)],
          "gyard": [GZ(260, 960), PL(560, 965)],
          "gkitchen": [PL(420, 905, .5)],
          "glake": [("refl", "pal_r", 960, 652, .6), ("pal", "pal", 960, 648, .6)],
          "gmeadow": [GZ(700, 960), PL(1020, 965)],
          "paper_gz": [], **GZ_INTRO_STAGES}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
GP = lambda place, **k: WV(place, ["gizmo"], **{"floor": .72, "top": .42, **k})
PP = lambda place, **k: WV(place, ["pal"], **{"floor": .72, "top": .46, **k})
TWO = lambda place, **k: WV(place, ["gizmo", "pal"], **{"floor": .68, "top": .38, **k})
GC = lambda place, w=900, dx=0, dy=0, stage=None: C(place, "gizmo", "all", round(w * 1.22), dx, dy, stage)
PC = lambda place, w=700, dx=0, dy=0, stage=None: C(place, "pal", "all", round(w * 1.3), dx, dy, stage)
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



def BOTH(f, at, *a, **k): return f(at, "pal", *a, **k) + f(at, "refl", *a, **k)          # Pal and her picture do the same thing at the same time, on the same side
def HOP2(at, n=1): return [("hop", at, "pal", n), ("to", at, "#{p}refl", {"y": "-=60", "duration": .2, "yoyo": True, "repeat": 2 * n - 1, "ease": "power2.out"}, "")]
def LEAN(at, degs, who): return ("to", at, "#{p}%s" % who, {"keyframes": [{"rotation": d, "svgOrigin": "0 0", "duration": .6, "ease": "sine.inOut"} for d in degs]}, f"{who} leans" if who == "pal" else "")
def HOLD(who, r=-50): return SET("#{p}%s-ar" % who, rotation=r, svgOrigin="120 120")
def RISE(at, n, what="up it goes"): return [SET("#{p}%s" % n, opacity=0, y=180), ("to", at, "#{p}%s" % n, {"opacity": 1, "y": 0, "duration": .5, "ease": "back.out(1.5)"}, what)]

# ------------------------------------------------------------------ cameras
GM = (1080, 620, 1860); PGM = (885, 650, 1740)                      # the big mirror, Pal from behind, her picture (Gizmo at the right in 16:9)
GML = (960, 655, 1640)
RF = (RX, 650, 880); PRF = (RX, 640, 1080)                          # on the picture in the glass
RFS = (RX + 50, 590, 1000); PRFS = (RX + 40, 560, 1250)             # the picture with its sign
BENCHW = (1040, 600, 1500); PBENCHW = (1150, 560, 1500)
BOARD = (960, 540, 1500); PBOARD = (960, 470, 1700)
HX, HY = PBX + round(280 * PBS), PBY - round(277 * PBS)             # Pal's raised hand; and the hand of her picture
RHX, RHY = RX + round(280 * RS), RY - round(277 * RS)
SHINE = lambda: prop("sh", A.shine, 0, 0, 1, False, p=(0, 0, 1))
def SG(name, fn, who="pal"):
    x, y, s = (HX, HY, PBS) if who == "pal" else (RHX, RHY, RS)
    return prop(name, fn, x, y, s, False, p=(x, y, s))
BK = lambda p: A.sign(p, "back"); WR = lambda p: A.sign(p, "front", True); RT = lambda p: A.sign(p, "front", False)
def B_(name, fn, y=800, k=.72, pk=.6, py=780): return prop(name, fn, 960, y, k, False, p=(960, py, pk))
PAPERP = lambda: prop("pp", A.paper, 1180, 748, .95, False, p=(1180, 748, .95))
YW = (1080, 690, 1750); PYW = (975, 690, 2020)
BOX = lambda: prop("bx", A.toybox, 1270, 985, .95, False, p=(1270, 985, .95))
MIR = lambda x=1680: prop("mr", A.standmirror, x, 1000, .95, False, p=(x, 1000, .95))
MC = (1560, 740, 1060); PMC = (1680, 700, 1300)

# ------------------------------------------------------------------ the end quiz (quiz.py)
BANK = [
    {"q": "What does a mirror bounce back to your eyes? Light, or water?", "right": "LIGHT", "wrong": ["WATER"],
     "rev": "Light! It bounces off you, then off the mirror, and back to your eyes.", "show": "path", "word": "LIGHT!"},
    {"q": "What does a good mirror have to be? Very smooth, or very bumpy?", "right": "SMOOTH", "wrong": ["BUMPY"],
     "rev": "Smooth! Then the light bounces back in neat lines.", "show": "smooth", "word": "SMOOTH!"},
    {"q": "What thin, shiny layer is on the back of most mirrors? Metal, or paper?", "right": "METAL", "wrong": ["PAPER"],
     "rev": "Metal! A thin layer behind the glass bounces the light.", "show": "layers", "word": "METAL!"},
    {"q": "Which way does a mirror flip things? Front to back, or top to bottom?", "right": "FRONT TO BACK", "wrong": ["TOP TO BOTTOM"],
     "rev": "Front to back! The toy arrow points in, and its picture points out.", "show": "flip", "word": "FLIP!"},
    {"q": "What helped Pal find the ball? A tilted mirror, or a long stick?", "right": "A MIRROR", "wrong": ["A STICK"],
     "rev": "A tilted mirror! The light bounced around the corner.", "show": "corner", "word": "FOUND IT!"},
]

SHOTS = [
    # ---------------------------------------------------------------- HOOK
    S("gmirror", GM, "Gizmo, how does a mirror work? There's a pink robot in there, and she does everything I do!", who="pal", also=["refl"], q=True, tag="hook: how does a mirror work?",
      cam2=W(GM, .95), pcam=PGM, pcam2=W(PGM, .96), props=[SHINE()], fx=[*BOTH(ARMS, 0.5, 0, -70, 1.2), *HOP2("w:pink"), *BOTH(ARMS, "w:everything", 60, 0, 1.2), FACE(0.02, "refl", "wow")],
      words=[("w:robot", "WHO'S THAT?", .2, .36, .7, "sun", (.5, .3), .8)]),
    S("gmirror", (1140, 630, 1760), "I'm Gizmo, and this is my helper, Pal. And that, in the mirror, is Pal, too! Today, we learn how.", tag="hook: Gizmo and Pal",
      cam2=(1140, 630, 1690), pcam=(1080, 610, 1900), pcam2=W((1080, 610, 1900), .97), props=[SHINE()], fx=[WAVE("w:Gizmo,"), *HOP2("w:Pal."), *ARMS("w:mirror,", "gizmo", 60, 0, 1.4, "Gizmo points at the mirror"), *IDEA("w:learn")],
      words=[("w:Gizmo,", "GIZMO", .77, .34, .7, "pill", (.8, .36), .8), ("w:too!", "PAL, TOO!", .44, .3, .6, "sun", (.45, .3), .7)]),
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],
    # ---------------------------------------------------------------- PART 1: what is a mirror?
    S("gmirror", GML, "Pal hops, and the robot in the mirror hops.", part=1, trans="iris", tag="Pal hops, she hops",
      cam2=W(GML, .95), pcam=PGM, pcam2=W(PGM, .97), props=[SHINE()], hide=["gizmo"], fx=[*HOP2("w:hops,"), *HOP2("w:hops.")]),
    S("gmirror", (900, 715, 1180), "Pal leans, and she leans along, at the very same time.", part=1, tag="Pal leans, she leans",
      cam2=W((900, 715, 1180), .96), pcam=(885, 690, 1520), pcam2=W((885, 690, 1520), .97), props=[SHINE()], hide=["gizmo"],
      fx=[LEAN("w:leans,", [12, 12, -12, 0], "pal"), LEAN("w:leans,", [12, 12, -12, 0], "refl"), FACE("w:along,", "refl", "happy")],
      words=[("w:same", "THE SAME!", .84, .34, .6, "sun", (.5, .3), .8)]),
    S("gmirror", RF, "She has my heart, and my yellow light! But how did I get in there?", who="pal", also=["refl"], part=1, tag="Pal: how did I get in there?",
      cam2=W(RF, .93), pcam=PRF, pcam2=W(PRF, .95), props=[SHINE()], hide=["gizmo", "pal"], fx=[FACE(0.02, "refl", "wow"), *IDEA("w:light!", "refl"), *ARMS("w:how", "refl", 45, -45, .9)],
      words=[("w:there?", "HOW?", .22, .4, .9, "sun", (.5, .3), .9)]),
    S("gmirror", GC("gmirror", 900), "You're still out here, Pal. What you see in there is light, bouncing back to you.", part=1, tag="Gizmo: it's light",
      cam2=GC("gmirror", 840), pcam=GP("gmirror"), pcam2=W(GP("gmirror"), .95), hide=["pal", "refl"], fx=[*IDEA("w:light,"), HOP("w:you.")],
      words=[("w:light,", "LIGHT!", .8, .3, .9, "sun", (.5, .32), .9)]),
    S("paper_gz", BOARD, "Light from the lamp lands on Pal, and bounces off. Some goes to the mirror. The mirror bounces it back, right into her eyes.", part=1, tag="board: the path of the light",
      pcam=PBOARD, props=[B_("bp", A.bd_path, 830, .74)], cam2=W(BOARD, .93), fx=[ON("w:lands", "#{p}bp-a1", "light lands on Pal"), ON("w:goes", "#{p}bp-a2", "light goes to the mirror"), ON("w:back,", "#{p}bp-a3", "it bounces back to her eyes")],
      words=[("w:back,", "BOUNCE!", .62, .3, .8, "sun", (.6, .4), .8)]),
    S("glab", PC("glab", 700), "My very own light! I want a mirror by my bed. This nice white paper could be one!", who="pal", part=1, trans="iris", tag="Pal: a mirror by my bed",
      cam2=PC("glab", 650), pcam=PP("glab"), pcam2=W(PP("glab"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), HOP("w:light!", "pal"), *IDEA("w:paper", "pal")],
      words=[("w:bed.", "MY MIRROR!", .22, .36, .7, "sun", (.5, .32), .8)]),
    S("gbench", BENCHW, "Pal stands the paper up, and looks. The lamp shines on it. But there's no Pal. Just white paper.", part=1, tag="the paper: no Pal",
      cam2=W(BENCHW, .95), pcam=(1045, 580, 1620), pcam2=W((1045, 580, 1620), .97), props=[PAPERP()], move={"pal": (760, 870)}, hide=["gizmo"],
      fx=[*RISE("w:stands", "pp", "the paper stands up"), *POINT("w:looks.", "pal"), FACE("w:no", "pal", "sad")],
      words=[("w:no", "NO PAL?", .59, .42, .7, "sun", (.72, .38), .8)]),
    S("gbench", PC("gbench", 700), "The lamp shines on me, and on the paper, too. So where did my picture go?", who="pal", part=1, tag="Pal: where did my picture go?",
      cam2=PC("gbench", 650), pcam=PP("gbench"), pcam2=W(PP("gbench"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "sad"), *POINT("w:lamp", "pal"), *ARMS("w:where", "pal", 45, -45, .9)],
      words=[("w:go?", "WHERE?", .8, .26, .9, "sun", (.5, .32), .9)]),
    S("gbench", GC("gbench", 900), "Paper feels smooth. But if you get very, very close, it's full of tiny bumps!", part=1, tag="Gizmo: tiny bumps",
      cam2=GC("gbench", 840), pcam=GP("gbench"), pcam2=W(GP("gbench"), .95), hide=["pal"], fx=[*WIDEARMS("w:smooth."), *IDEA("w:tiny"), HOP("w:bumps!")],
      words=[("w:bumps!", "TINY BUMPS!", .8, .26, .7, "sun", (.5, .32), .7)]),
    S("paper_gz", BOARD, "Light hits the bumps, and bounces off every which way. So the picture gets all mixed up.", part=1, tag="board: bumpy paper",
      pcam=PBOARD, props=[B_("br", A.bd_rough, 830)], cam2=W(BOARD, .93), fx=[*[ON("w:hits", "#{p}br-i%d" % k, "light comes in" if k == 0 else "") for k in range(3)], ON("w:bounces", "#{p}br-o0", "it scatters"), ON("w:every", "#{p}br-o1", ""), ON("w:way.", "#{p}br-o2", "")],
      words=[("w:mixed", "MIXED UP!", .5, .2, .7, "sun", (.5, .34), .8)]),
    S("paper_gz", BOARD, "A mirror is super smooth. The light bounces back in neat lines, and the picture stays whole.", part=1, tag="board: a smooth mirror",
      pcam=PBOARD, props=[B_("bs", A.bd_smooth, 830)], cam2=W(BOARD, .93), fx=[*[ON("w:smooth.", "#{p}bs-i%d" % k, "light comes in" if k == 0 else "") for k in range(3)], *[ON("w:neat", "#{p}bs-o%d" % k, "neat lines out" if k == 0 else "") for k in range(3)]],
      words=[("w:smooth.", "SMOOTH", .5, .2, .7, "pill", (.5, .34), .8)]),
    S("paper_gz", BOARD, "Most mirrors are made of glass, with a thin layer of metal on the back. The shiny metal bounces the light.", part=1, tag="board: glass and metal",
      pcam=PBOARD, props=[B_("bl", A.bd_layers, 850, .8, .62)], cam2=W(BOARD, .93), fx=[("to", "w:glass,", "#{p}bl-gl", {"x": -190, "duration": .8, "ease": "power2.out"}, "the glass"), ("to", "w:layer", "#{p}bl-mt", {"x": 150, "duration": .8, "ease": "power2.out"}, "the metal behind it"), PULSE("w:shiny", "#{p}bl-mt", 3, 1.04)],
      words=[("w:glass,", "GLASS", .3, .34, .8, "pill", (.3, .36), .8), ("w:metal:1", "METAL", .78, .34, .8, "sun", (.72, .36), .8)]),
    S("gkitchen", (900, 620, 1400), "Smooth, and shiny? The kitchen tray! Look, there I am! A bit blurry, but it's me!", who="pal", part=1, trans="iris", tag="Pal: the shiny tray",
      cam2=(900, 620, 1330), pcam=(725, 610, 1720), pcam2=W((725, 610, 1720), .98), props=[prop("ty", A.tray, 1080, 748, .9, False, p=(930, 748, .72))],
      fx=[FACE(0.02, "pal", "happy"), *POINT("w:tray!", "pal"), ON("w:there", "#{p}ty-im", "a blurry Pal in the tray"), HOP("w:me!", "pal", 2)],
      words=[("w:me!", "IT'S ME!", .26, .3, .65, "sun", (.45, .3), .8)]),
    S("glab", PAIR("glab", 1300), "A flat, shiny piece of metal can be a mirror, too. And this one fits right by your bed!", part=1, trans="iris", tag="Gizmo: metal can be a mirror",
      cam2=PAIR("glab", 1220), pcam=TWO("glab"), pcam2=W(TWO("glab"), .95), fx=[*IDEA("w:metal"), *POINT("w:this"), HOP("w:bed!", "pal", 2), FACE("w:bed!", "pal", "happy")],
      words=[("w:mirror,", "A MIRROR, TOO!", .58, .2, .6, "sun", (.5, .32), .65)]),
    # ---------------------------------------------------------------- PART 2: backwards
    S("glab", PC("glab", 700), "Now I'll make a sign for the big mirror. It says hello! Then the mirror can say hello to me.", who="pal", part=2, trans="iris", tag="Pal: a hello sign",
      cam2=PC("glab", 660), pcam=PP("glab"), pcam2=W(PP("glab"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), *IDEA("w:sign", "pal"), HOP("w:hello!", "pal"), *POINTL("w:mirror", "pal")],
      words=[("w:hello!", "HELLO!", .22, .36, .9, "sun", (.5, .32), .9)]),
    S("gmirror", GM, "Up goes the sign, facing the mirror. But look at the letters in there. They're all backwards!", part=2, tag="the sign is backwards",
      cam2=W(GM, .95), pcam=PGM, pcam2=W(PGM, .96), props=[SHINE(), SG("sg", BK), SG("rs", WR, "refl")],
      fx=[HOLD("pal"), HOLD("refl"), *RISE("w:Up", "sg", "Pal's sign goes up"), *RISE("w:Up", "rs", ""), PULSE("w:letters", "#{p}rs", 3, 1.06), FACE("w:backwards!", "refl", "wow")],
      words=[("w:backwards!", "BACKWARDS?", .2, .36, .7, "sun", (.5, .24), .8)]),
    S("gmirror", RFS, "That's not how I wrote it! Did the mirror mix up my letters?", who="pal", also=["refl"], part=2, tag="Pal: not how I wrote it",
      cam2=W(RFS, .94), pcam=PRFS, pcam2=W(PRFS, .96), props=[SHINE(), SG("rs", WR, "refl")], hide=["gizmo", "pal"], fx=[HOLD("refl"), FACE(0.02, "refl", "sad"), PULSE("w:letters?", "#{p}rs", 3, 1.05)],
      words=[("w:letters?", "HUH?", .24, .34, .9, "sun", (.32, .32), .9)]),
    S("gmirror", GC("gmirror", 900), "The mirror is playing fair, Pal. Put the sign down, and lift one arm.", part=2, tag="Gizmo: lift one arm",
      cam2=GC("gmirror", 840), pcam=GP("gmirror"), pcam2=W(GP("gmirror"), .95), hide=["pal", "refl"], fx=[HOP("w:fair,"), *POINT("w:lift")],
      words=[("w:arm.", "ONE ARM", .8, .3, .8, "sun", (.5, .32), .8)]),
    S("gmirror", GML, "Up goes Pal's arm. And up goes the arm right across from it. It stays on the very same side!", part=2, tag="the same side",
      cam2=W(GML, .95), pcam=PGM, pcam2=W(PGM, .96), props=[SHINE()], hide=["gizmo"], fx=[*BOTH(ARMS, "w:Up", 0, -75, 5.0), PULSE("w:across", "#{p}refl-ar", 3, 1.12), *HOP2("w:side!")],
      words=[("w:same", "SAME SIDE!", .6, .22, .7, "sun", (.5, .3), .8)]),
    S("gmirror", RF, "My top is at the top, and my sides stay on their sides. So what did the mirror flip?", who="pal", also=["refl"], part=2, tag="Pal: what did it flip?",
      cam2=W(RF, .93), pcam=PRF, pcam2=W(PRF, .95), props=[SHINE()], hide=["gizmo", "pal"], fx=[*IDEA("w:top", "refl"), *ARMS("w:sides", "refl", 60, -60, 1.0), FACE("w:what", "refl", "wow")],
      words=[("w:flip?", "FLIP?", .22, .4, .9, "sun", (.5, .3), .9)]),
    S("paper_gz", BOARD, "Front and back! Point a toy arrow at a mirror, and the arrow in the mirror points right back at you.", part=2, tag="board: front and back",
      pcam=PBOARD, props=[B_("bf", A.bd_flip, 850, .8, .62)], cam2=W(BOARD, .93), fx=[("to", "w:Point", "#{p}bf-t1", {"x": 50, "duration": .5, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "the toy arrow points at the mirror"), ON("w:arrow:2", "#{p}bf-t2", "its picture points back"),
                                                                                    ("to", "w:points", "#{p}bf-t2", {"x": -50, "duration": .5, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "")],
      words=[("w:Front", "FRONT", .3, .28, .8, "pill", (.3, .36), .8), ("w:back!", "BACK", .72, .28, .8, "sun", (.7, .36), .8)]),
    S("gmirror", GC("gmirror", 900), "And to show the mirror your sign, you turned it around. That's why the letters came out backwards!", part=2, tag="Gizmo: you turned it",
      cam2=GC("gmirror", 840), pcam=GP("gmirror"), pcam2=W(GP("gmirror"), .95), hide=["pal", "refl"], fx=[*IDEA("w:turned"), *WIDEARMS("w:around."), HOP("w:backwards!")],
      words=[("w:turned", "YOU TURNED IT!", .82, .3, .5, "sun", (.5, .32), .7)]),
    S("gmirror", RF, "Oh! I turned my own sign around! So it was me, all along!", who="pal", also=["refl"], part=2, tag="Pal: it was me",
      cam2=W(RF, .93), pcam=PRF, pcam2=W(PRF, .95), props=[SHINE()], hide=["gizmo", "pal"], fx=[FACE(0.02, "refl", "wow"), *ARMS("w:turned", "refl", 45, -45, .9), FACE("w:me,", "refl", "happy"), ("to", "w:along!", "#{p}refl", {"y": "-=60", "duration": .2, "yoyo": True, "repeat": 1}, "Pal hops")],
      words=[("w:me,", "IT WAS ME!", .22, .36, .7, "sun", (.5, .3), .8)]),
    S("gmirror", GM, "Pal tries a clear sheet. You can read it from both sides, so she doesn't turn it. And the mirror says hello, just right!", part=2, tag="the clear sheet",
      cam2=W(GM, .95), pcam=PGM, pcam2=W(PGM, .96), props=[SHINE(), SG("sg", A.clear), SG("rs", A.clear, "refl")],
      fx=[HOLD("pal"), HOLD("refl"), *RISE("w:clear", "sg", "the clear sheet goes up"), *RISE("w:clear", "rs", ""), *WIDEARMS("w:both"), HOP("w:turn"), PULSE("w:hello,", "#{p}rs", 3, 1.08), FACE("w:right!", "refl", "happy"), WAVE("w:right!")],
      words=[("w:right!", "JUST RIGHT!", .2, .36, .7, "sun", (.5, .24), .8)]),
    S("gbench", PC("gbench", 700), "Then I know a trick for my paper sign! I'll write it the wrong way around!", who="pal", part=2, trans="iris", tag="Pal: I know a trick",
      cam2=PC("gbench", 650), pcam=PP("gbench"), pcam2=W(PP("gbench"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), *IDEA("w:trick", "pal"), HOP("w:around!", "pal", 2)],
      words=[("w:trick", "A TRICK!", .8, .26, .8, "sun", (.5, .32), .8)]),
    S("paper_gz", BOARD, "One letter at a time, every letter backwards. It looks so silly!", part=2, tag="writing it backwards",
      pcam=(960, 520, 1800), props=[prop("wt", lambda p: A.writing(p, True), 960, 560, 1.15, False, p=(960, 600, .98))], cam2=W(BOARD, .95),
      fx=[*[f for k in range(5) for f in (ON(.35 + .75 * k, "#{p}wt-l%d" % k, "a backwards letter"),)], ("fromto", 0, "#{p}wt-pc", {"x": 300}, {"x": 300, "duration": .01}, ""),
          ("to", .35, "#{p}wt-pc", {"keyframes": [{"x": 300 - 150 * k, "y": 0 if k % 2 else -20, "duration": .7 if k else .1} for k in range(5)] + [{"x": -420, "y": 60, "duration": .5}]}, "Pal's pencil writes")],
      words=[("w:silly!", "SILLY!", .5, .22, .7, "sun", (.5, .32), .8)]),
    S("gmirror", GM, "Pal holds her new sign up to the mirror. And the mirror says, hello, Pal!", part=2, trans="iris", tag="the mirror says hello",
      cam2=W(GM, .95), pcam=PGM, pcam2=W(PGM, .96), props=[SHINE(), SG("sg", BK), SG("rs", RT, "refl")],
      fx=[HOLD("pal"), HOLD("refl"), *RISE("w:new", "sg", "the new sign goes up"), *RISE("w:new", "rs", ""), PULSE("w:hello,", "#{p}rs", 3, 1.08), FACE("w:hello,", "refl", "happy"), HOP("w:hello,")],
      words=[("w:hello,", "IT WORKS!", .2, .36, .7, "sun", (.5, .24), .8)]),
    S("glab", PC("glab", 700), "I wrote it wrong, and the mirror made it right! What else can a mirror do?", who="pal", part=2, tag="Pal: what else?",
      cam2=PC("glab", 660), pcam=PP("glab"), pcam2=W(PP("glab"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), HOP("w:right!", "pal", 2), *IDEA("w:else", "pal")],
      words=[("w:else", "WHAT ELSE?", .22, .36, .7, "sun", (.5, .32), .8)]),
    # ---------------------------------------------------------------- PART 3: around the corner
    S("gyard", YW, "Outside, Pal rolls her red ball. It rolls, and rolls, right behind the big toy box.", part=3, trans="iris", tag="the ball rolls away",
      cam2=W(YW, .97), pcam=PYW, pcam2=W(PYW, .98), props=[prop("bl", A.ball, 760, 985, .9, False, p=(860, 985, .9)), BOX()], hide=["gizmo"], move={"pal": (560, 965)},
      fx=[*POINT("w:rolls", "pal"), ("to", "w:rolls", "#{p}bl", {"x": 520, "duration": 2.6, "ease": "power1.inOut"}, "the ball rolls behind the box"), ("to", "w:rolls", "#{p}bl-bl", {"rotation": 720, "svgOrigin": "0 -62", "duration": 2.6, "ease": "power1.inOut"}, ""), FACE("w:behind", "pal", "wow")],
      words=[("w:behind", "WHERE?", .62, .2, .8, "sun", (.55, .3), .8)]),
    S("gyard", PC("gyard", 700), "Where did it stop? I want to see it from right here, without taking a step!", who="pal", part=3, tag="Pal: without a step",
      cam2=PC("gyard", 650), pcam=PP("gyard"), pcam2=W(PP("gyard"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), LEAN("w:see", [14, 14, 0], "pal"), HOP("w:step!", "pal")],
      words=[("w:step!", "NO STEPS!", .8, .26, .8, "sun", (.5, .32), .8)]),
    S("gyard", GC("gyard", 900), "A fun game! Then we need light to bounce around the corner. What bounces light? A mirror!", part=3, tag="Gizmo: bounce the light",
      cam2=GC("gyard", 840), pcam=GP("gyard"), pcam2=W(GP("gyard"), .95), hide=["pal"], fx=[HOP("w:game!"), *IDEA("w:light"), *POINT("w:corner."), HOP("w:mirror!")],
      words=[("w:mirror!", "A MIRROR!", .8, .26, .8, "sun", (.5, .32), .8)]),
    S("paper_gz", BOARD, "Roll a ball at a wall, on a slant. It bounces off on the other side, with the very same slant.", part=3, tag="board: a ball at a wall",
      pcam=PBOARD, props=[B_("bb", A.bd_ball, 830)], cam2=W(BOARD, .93), fx=[SET("#{p}bb-b", x=-440, y=-410), ("to", "w:Roll", "#{p}bb-b", {"x": 0, "y": 0, "duration": 1.6, "ease": "none"}, "the ball rolls in"), ON("w:slant.:1", "#{p}bb-s1", "the slant in"),
                                                                                    ("to", "w:bounces", "#{p}bb-b", {"x": 440, "y": -410, "duration": 1.6, "ease": "none"}, "it bounces off"), ON("w:same", "#{p}bb-s2", "the same slant out")],
      words=[("w:same", "SAME SLANT!", .5, .24, .7, "sun", (.5, .34), .7)]),
    S("paper_gz", BOARD, "Light does that, too. However it comes in to a mirror, that's how it bounces out.", part=3, tag="board: light at a mirror",
      pcam=PBOARD, props=[B_("ba", A.bd_angle, 830)], cam2=W(BOARD, .93), fx=[ON("w:comes", "#{p}ba-i", "light in"), ON("w:bounces", "#{p}ba-o", "light out"), ON("w:out.", "#{p}ba-c", "the same slant on both sides")],
      words=[("w:comes", "IN", .24, .3, .8, "pill", (.24, .36), .8), ("w:bounces", "OUT", .76, .3, .8, "sun", (.76, .36), .8)]),
    S("gyard", PC("gyard", 700), "So if we tilt the mirror, the light goes to a new place! Gizmo, tilt it to me!", who="pal", part=3, tag="Pal: tilt it",
      cam2=PC("gyard", 660), pcam=PP("gyard"), pcam2=W(PP("gyard"), .96), hide=["gizmo"], fx=[LEAN("w:tilt:1", [-12, -12, 0], "pal"), *IDEA("w:light", "pal"), *POINT("w:Gizmo,", "pal")],
      words=[("w:tilt:1", "TILT!", .8, .26, .9, "sun", (.5, .32), .9)]),
    S("gyard", MC, "Gizmo sets a mirror by the corner. He tilts it a little. Grass. A little more. There! The red ball!", part=3, tag="the ball in the mirror",
      cam2=W(MC, .92), pcam=PMC, pcam2=W(PMC, .95), props=[BOX(), MIR()], hide=["gizmo", "pal"],
      fx=[*RISE("w:sets", "mr", "the mirror stands by the corner"), ("to", "w:tilts", "#{p}mr-tm", {"rotation": -9, "svgOrigin": "0 -300", "duration": .7}, "the mirror tilts"), ("to", "w:more.", "#{p}mr-tm", {"rotation": 6, "svgOrigin": "0 -300", "duration": .7}, "it tilts more"),
          ON("w:There!", "#{p}mr-im", "the red ball shows in the mirror"), ON("w:There!", "#{p}mr-g0", ""), PULSE("w:ball!", "#{p}mr-g0", 3, 1.05)],
      words=[("w:There!", "FOUND IT!", .26, .36, .62, "sun", (.5, .28), .8)]),
    S("paper_gz", BOARD, "From up above, it looks like this. Light leaves the ball, bounces off the mirror, and comes around the box to Pal.", part=3, tag="board: around the corner",
      pcam=PBOARD, props=[B_("bc", A.bd_corner, 800, .8, .64, 760)], cam2=W(BOARD, .95), fx=[ON("w:leaves", "#{p}bc-p1", "light from the ball"), ON("w:comes", "#{p}bc-p2", "around the box to Pal")],
      words=[("w:mirror,", "BOUNCE!", .575, .505, .42, "sun", (.632, .556), .42)]),
    S("paper_gz", BOARD, "A periscope does that with two mirrors in a tube. So Pal can look right over a wall!", part=3, tag="board: a periscope",
      pcam=PBOARD, props=[B_("bq", A.bd_peri, 850, .82, .64, 790)], cam2=W(BOARD, .95), fx=[ON("w:does", "#{p}bq-p1", "light comes in at the top"), ON("w:mirrors", "#{p}bq-p2", "down the tube"), ON("w:Pal", "#{p}bq-p3", "out to Pal's eyes")],
      words=[("w:periscope", "PERISCOPE", .3, .3, .7, "pill", (.32, .36), .7)]),
    S("glake", (960, 610, 1540), "At the pond, the still water is smooth, too. Hello, upside down Pal! Then, plip! Ripples! She's all wobbly.", part=3, trans="iris", tag="the pond",
      cam2=W((960, 610, 1540), .96), pcam=(960, 540, 1850), pcam2=W((960, 540, 1850), .98), props=[prop("rp", A.ripples, 960, 900, 1, False, p=(960, 900, 1))],
      fx=[*BOTH(ARMS, "w:Hello,", 0, -70, 1.0), *[ON("w:plip!" if k == 0 else "w:Ripples!", "#{p}rp-r%d" % k, "ripples") for k in range(3)], PULSE("w:Ripples!", "#{p}rp", 5, 1.12),
          ("to", "w:Ripples!", "#{p}refl", {"keyframes": [{"scaleX": q, "skewX": z, "svgOrigin": "0 0", "duration": .22} for q, z in ((1.1, 8), (.92, -8), (1.08, 7), (.94, -7), (1.06, 6), (.95, -6), (1, 0))]}, "the picture wobbles"), FACE("w:wobbly.", "pal", "wow")],
      words=[("w:smooth,", "SMOOTH", .24, .38, .7, "pill", (.2, .46), .55), ("w:wobbly.", "WOBBLY!", .79, .36, .8, "sun", (.5, .3), .65)]),
    S("gkitchen", (960, 520, 1300), "At home, try a shiny spoon. Look into the inside of it, where the soup goes. You're upside down!", part=3, trans="iris", tag="at home: a spoon",
      cam2=W((960, 520, 1300), .94), pcam=(960, 500, 1500), pcam2=W((960, 500, 1500), .96), props=[prop("sn", A.spoon, 960, 460, .95, False, p=(960, 575, .95))], hide=["pal"],
      fx=[SET("#{p}sn-im", opacity=0), ON("w:inside", "#{p}sn-im", "Gizmo upside down in the spoon"), ("to", "w:You're", "#{p}sn", {"keyframes": [{"rotation": z, "svgOrigin": "0 0", "duration": .3} for z in (6, -6, 5, 0)]}, "the spoon wiggles")],
      words=[("w:upside", "UPSIDE DOWN!", .79, .4, .6, "sun", (.5, .3), .7)]),
    S("gmirror", GM, "That night, Pal waves to the pink robot. And her own light bounces back, and waves goodnight.", part=3, trans="iris", tag="Pal waves goodnight",
      cam2=W(GM, .95), pcam=PGM, pcam2=W(PGM, .96), props=[SHINE()], fx=[WAVE("w:waves", "pal", 6), WAVE("w:waves", "refl", 6), *IDEA("w:light"), *HOP2("w:goodnight.")],
      words=[("w:goodnight.", "GOODNIGHT!", .2, .36, .7, "sun", (.5, .24), .8)]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick; part 0: never in a Short)
QUIZ = [S("glab", PAIR("glab", 1300), "Quiz time! What do you remember about mirrors?", beat="quiz", tag="quiz time", trans="iris",
          cam2=PAIR("glab", 1240), pcam=WV("glab", ["gizmo", "pal"], floor=.74, top=.42), fx=[*IDEA("w:Quiz"), HOP("w:remember", "pal")],
          words=[("w:Quiz", "QUIZ TIME!", .82, .24, .6, "sun", (.5, .3), 1.0)])]
_bank = {b["q"]: b for b in BANK}
QCAM = (960, 560, 1800); PQ = (960, 600, 1900)
QP = {"path": ("bp", A.bd_path, [("a1", 1)], [("a1", .1), ("a2", .5), ("a3", 1.0)]),
      "smooth": ("bs", A.bd_smooth, [(f"i{k}", 1) for k in range(3)], [(f"i{k}", .1) for k in range(3)] + [(f"o{k}", .6) for k in range(3)]),
      "layers": ("bl", A.bd_layers, [], []),
      "flip": ("bf", A.bd_flip, [], [("t2", .4)]),
      "corner": ("bc", A.bd_corner, [], [("p1", .2), ("p2", .8)])}
for n, (question, options, correct) in enumerate(pick(EP["id"], BANK), 1):
    b = _bank[question]; last = question.rstrip("?").split()[-1] + "?"
    nm, fn, qon, ron = QP[b["show"]]
    PR = lambda: [B_(nm, fn, 880, .72)]
    qfx = [ON(2.6, "#{p}%s-%s" % (nm, g), "a light beam comes on") for g, _ in qon] + [PULSE(.4, "#{p}%s" % nm, 3, 1.03), PULSE("w:" + last, "#{p}%s" % nm, 5, 1.03)]
    rfx = [ON(t, "#{p}%s-%s" % (nm, g), "the light") for g, t in ron] + [PULSE(1.2, "#{p}%s" % nm, 3, 1.03)]
    if b["show"] == "layers":
        qfx.append(("to", 2.2, "#{p}bl-gl", {"x": -190, "duration": .8}, "the glass slides away")); rfx += [("to", .05, "#{p}bl-gl", {"x": -190, "duration": .1}, ""), ("to", .3, "#{p}bl-mt", {"x": 150, "duration": .7}, "the metal")]
    if b["show"] == "flip": qfx.append(("to", 1.2, "#{p}bf-t1", {"x": 60, "duration": .6, "yoyo": True, "repeat": 7, "ease": "sine.inOut"}, "the toy arrow points at the mirror"))
    if b["show"] == "corner": qfx.append(ON("w:mirror,", "#{p}bc-p1", "light from the ball"))
    QUIZ.append(S("paper_gz", QCAM, question, q=True, beat="quiz", tag=f"quiz {n}", pause=3.2, props=PR(), cam2=W(QCAM, 1.04), pcam=PQ, pcam2=W(PQ, 1.04),
                  fx=qfx + [("signs", f"w:{last}", options, correct, "wait:2.0")]))
    rc = (1000, 640, 1300)
    QUIZ.append(S("paper_gz", rc, b["rev"], beat="quiz", tag=f"quiz {n}: {b['right'].lower()}", props=PR(), cam2=W(rc, 1.04), pcam=PQ, pcam2=W(PQ, 1.04),
                  fx=rfx, words=[(f"w:{b['rev'].split()[0]}", b["word"], *((.562, .52, .42) if b["show"] == "corner" else (.5, .2, .7)), "sun", (.5, .3), .8)]))

SHOTS += QUIZ + [
    S("gmeadow", PAIR("gmeadow", 1200), "Thanks for bouncing light with us, friends! Say hi to your mirror!", tag="goodbye", cam2=PAIR("gmeadow", 1140), pcam=TWO("gmeadow"), pcam2=W(TWO("gmeadow"), .96),
      fx=[WAVE("w:Thanks", "gizmo", 5), WAVE("w:friends!", "pal", 4), HOP("w:hi", "pal")], words=[("w:hi", "BYE-BYE!", .8, .26, .9, "pill", (.5, .3), .9)]),
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],
]
for _s in SHOTS:
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)     # a picture board never drifts closer
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

# Shorts: each part whole, after its own mystery shot (never the quiz)
SHORTS = [
    {"id": "gc_ep27_short1", "title": "Why Can't You See Yourself in Paper? Gizmo Explains", "band": ("WHERE DID", "PAL GO?"), "thumb_text": "NO PAL!", "part": 1,
     "extra_first": [S("gbench", BENCHW, "Why can't I see myself in this paper? A mirror shows me!", who="pal", part=1, q=True, tag="hook: why not paper?", cam2=W(BENCHW, .95),
                       pcam=(1045, 580, 1620), pcam2=W((1045, 580, 1620), .95), props=[PAPERP()], move={"pal": (760, 870)}, hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), *POINT("w:paper?", "pal"), HOP("w:me!", "pal")],
                       words=[("w:paper?", "?", .59, .42, 1.4, "sun", (.72, .4), 1.4)])]},
    {"id": "gc_ep27_short2", "title": "Why Are Words Backwards in a Mirror? Gizmo Explains", "band": ("WHY IS IT", "FLIPPED?"), "thumb_text": "HUH?", "part": 2,
     "extra_first": [S("gmirror", RFS, "Why does my sign look backwards in here?", who="pal", also=["refl"], part=2, q=True, tag="hook: why backwards?", cam2=W(RFS, .95),
                       pcam=PRFS, pcam2=W(PRFS, .95), props=[SHINE(), SG("rs", WR, "refl")], hide=["gizmo", "pal"], fx=[HOLD("refl"), FACE(0.02, "refl", "wow"), PULSE("w:sign", "#{p}rs", 3, 1.08)],
                       words=[("w:here?", "?", .24, .34, 1.4, "sun", (.3, .32), 1.4)])]},
    {"id": "gc_ep27_short3", "title": "Can a Mirror See Around a Corner? Gizmo Explains", "band": ("WHERE IS", "THE BALL?"), "thumb_text": "FOUND IT!", "part": 3,
     "extra_first": [S("gyard", MC, "How can a mirror find a hidden ball? Watch!", part=3, q=True, tag="hook: a hidden ball", cam2=W(MC, .95), pcam=PMC, pcam2=W(PMC, .95), props=[BOX(), MIR()], hide=["gizmo", "pal"],
                       fx=[("to", .4, "#{p}mr-tm", {"keyframes": [{"rotation": z, "svgOrigin": "0 -300", "duration": .6} for z in (-10, 8, 0)]}, "the mirror tilts"), ON("w:ball?", "#{p}mr-im", "the ball shows")],
                       words=[("w:hidden", "?", .3, .3, 1.4, "sun", (.5, .3), 1.4)])]},
]

THUMBS = {
    "gc_ep27": {"place": "gmirror", "cam": (930, 600, 1300),
                "actors": [("pal", RX, RY, RS * 1.35, False, 'gsap.set("#P-ar",{rotation:-70,svgOrigin:"120 120"});'), ("pal_b", 560, 1050, .62, False, 'gsap.set("#P-ar",{rotation:-70,svgOrigin:"120 120"});')], "props": [],
                "words": [("THAT'S ME!", 1100, 120, 165, "sun")]},
    "gc_ep27_short1": {"place": "gbench", "cam": (1010, 600, 1560), "actors": [("pal", 740, 870, .5, False, 'gsap.set("#P-smile",{opacity:0});gsap.set("#P-frown",{opacity:1});')], "props": [(A.paper, 1160, 748, .95)],
                       "words": [("NO PAL!", 540, 1640, 180, "sun")]},
    "gc_ep27_short2": {"place": "gmirror", "cam": (RX + 40, 590, 1000), "actors": [("pal", RX, RY, RS, False, 'gsap.set("#P-ar",{rotation:-50,svgOrigin:"120 120"});')], "props": [(WR, RHX, RHY, RS)],
                       "words": [("HUH?", 540, 1640, 220, "sun")]},
    "gc_ep27_short3": {"place": "gyard", "cam": (1660, 740, 1150), "actors": [], "props": [(A.toybox, 1270, 985, .95), (lambda p: A.standmirror(p).replace(f'id="{p}-im" opacity="0"', f'id="{p}-im"'), 1680, 1000, .95)],
                       "words": [("FOUND IT!", 540, 1640, 160, "sun")]},
}
