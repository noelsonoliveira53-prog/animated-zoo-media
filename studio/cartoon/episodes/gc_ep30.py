"""gc_ep30: "How Does Soap Clean Our Hands?" - Gizmo Explains cartoon explainer (daily run Dec 23 2026, session_014CFVfVzvD6q3Q3t9FGX5s6).
Told by FLOW (docs/CARTOON_RUN.md "FLOW"): one story without stopping, Gizmo and Pal talking, ONE quiz at the end, the goodbye, Gizmo's main intro.

The story: Pal mixes cookie dough with butter and her hands get greasy; why won't water wash them clean? Part 1 (water alone): at the sink the water
runs off the butter in beads and the greasy spots stay; oil and water don't mix; with water alone plenty is left behind, and grease can hold dirt and
germs; Pal wants a helper that can grab grease: soap. Part 2 (how soap works): on the bench, a soap molecule is shaped like a tadpole, a round head
that loves water and a long tail that stays away from water and holds on to oil; rubbing hands with soap and water makes a lather; the molecules
crowd around the grease and trap the dirt in a tiny ball, heads out, and running water washes it away; soap and water can even break some germs open.
Part 3 (how to wash): Pal rinses at once, too fast; scrub for at least 20 seconds (hum Happy Birthday from beginning to end twice); wet, turn off the
tap, soap, lather; the backs of the hands, between the fingers, under the nails; rinse under clean running water; dry with a clean towel; wash before
eating and after the toilet; the cookies, eaten with clean hands. Three kinds of problem: something that will not mix, something too small to see
(the molecules: not said as a size), something done too fast. Nobody is in danger; what a child could copy is washing hands well.

FACTS, read at the source on Dec 23 2026 about 8:20 PM PT / 11:20 PM ET (Dec 24 04:20 UTC + the wait) by the page reader:
 [CDC] CDC, "About Handwashing" (cdc.gov/clean-hands/about): "Wet your hands with clean, running water (warm or cold), turn off the tap, and apply
      soap."  "Lather your hands by rubbing them together with the soap."  "Lather the backs of your hands, between your fingers, and under your nails."
      "Scrub your hands for at least 20 seconds."  "Need a timer? Hum the "Happy Birthday" song from beginning to end twice."  "Rinse your hands well
      under clean, running water."  "Dry your hands using a clean towel or an air dryer."  When: "Before and after eating food", "After using the toilet".
 [CDCF] CDC, "Hand Hygiene Frequently Asked Questions": "Soap and water, worked into a lather, trap and remove germs and chemicals from hands."  "A good
      lather forms pockets called micelles that trap and remove germs, harmful chemicals, and dirt from your hands."
 [CV] The Conversation, "Curious Kids: How does soap keep you clean?" (Paul E. Richardson, Coastal Carolina University; read as republished by the
      Cobb County Courier and the Kiowa County Press): "oil and water just don't mix"  "If you use only water to clean your hands, plenty will be left
      behind"  "Shaped like a tadpole, the soap molecule has a round head and long tail"  "the head is hydrophilic, and the tail is hydrophobic"
      "Soap molecules come together and surround the grime on your hands, forming what's known as a micelle structure."  "This structure traps the dirt,
      and running water washes it all away."  "soap and water can disrupt the membrane, causing the microorganism to burst open. The water then washes the
      remains of the microorganism away"
 [SF] BBC Science Focus, "How does soap work?" (Luis Villazon): "The hydrocarbon end is attracted to oil and repels water, whereas the other end attracts
      water."  "oily dirt particles are surrounded by soap molecules with their water-loving heads facing outwards."  "This breaks up the dirt and lets it
      wash away in the water."
 NOT said (left out): that germs are too small to see (no page read today said it), how small a soap molecule is, warm water being better, how soap is
 made. Story, not facts: the robots, the cookies, the robot hands, the tadpole faces.
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_gizmo as G
import art_gc_ep07          # gkitchen
import art_gc_ep12          # gsink
import art_gc_ep23 as A23   # Pal
import art_gc_ep30 as A     # this story's props
from kit import Kit, prop, W
import kit as _kit
from intro_gizmo import GZ_INTRO_STAGES, gz_intro_shots      # Gizmo's main intro (owner, Nov 21 2026 12:18 PM)
from quiz import pick


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras (gc_ep23's helper, as in gc_ep29): fy kept between .2 and .78, never top-left
    (the mark), 9:16 words for the END camera and never above .3 of the 9:16 height."""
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
SRC = ("Where the facts come from: CDC (About Handwashing; Hand Hygiene Frequently Asked Questions), The Conversation (Curious Kids: How does soap keep "
       "you clean?, Paul E. Richardson, Coastal Carolina University), BBC Science Focus (How does soap work?).")
EP = {"id": "gc_ep30", "nest": True, "beat": True, "voice": "am_michael", "speed": 0.85, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0, "wm": "brand/gizmo",
      "cast": {"gizmo": {"voice": "am_michael", "speed": 0.85}, "pal": {"voice": "af_sarah", "speed": .84, "pitch": 3, "formant": 1.1, "gain": .9}},
      "title": "How Does Soap Clean Our Hands? Gizmo Explains", "thumb_text": "BUBBLES!", "series": "Gizmo Explains",
      "description": ("How does soap clean our hands? Pal, Gizmo's little helper robot, mixes cookie dough and ends up with buttery, greasy hands, and "
                      "water alone will not wash them clean. So Gizmo shows her how soap does its job. A gentle science story for ages 4-8, with a little quiz at the end.\n"
                      "Kids see that oil and water don't mix, so water alone leaves plenty behind; that a soap molecule is shaped like a tadpole, with a "
                      "round head that loves water and a long tail that holds on to oil and grease; that soap and water rubbed into a lather surround the "
                      "grease and trap the dirt in tiny balls that running water washes away, and can even break some germs open; and how to wash: wet "
                      "your hands, turn off the tap, add soap, lather the backs of your hands, between your fingers and under your nails, scrub for at "
                      "least 20 seconds (hum Happy Birthday from beginning to end twice), rinse under clean running water and dry with a clean towel.\n\n"
                      + BOILER + "\n\n" + SRC),
      "tags": ["how does soap work", "how does soap clean hands", "soap for kids", "handwashing for kids", "how to wash your hands", "soap science for kids",
               "why wash hands", "germs for kids", "soap molecule", "science for kids", "Gizmo Explains", "Gizmo the robot", "healthy habits for kids"]}

# ------------------------------------------------------------------ stages
GZ = lambda x, y, s=.6: ("gizmo", "gizmo", x, y, s)
PL = lambda x, y, s=.42: ("pal", "pal", x, y, s)
STAGES = {"gkitchen": [GZ(400, 860, .6), PL(800, 850, .44)],
          "gsink": [GZ(380, 930, .6), PL(760, 720, .42)],
          "gbench": [GZ(380, 860), PL(700, 870)],
          "glab": [GZ(480, 900, .62), PL(860, 905, .44)],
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
def WIDEARMS(at, who="gizmo", hold=1.4): return ARMS(at, who, 45, -45, hold, f"{who} opens the arms wide")
def SCRUB(at, who="pal", n=6):
    kl = [{"rotation": (40 if k % 2 == 0 else 20), "svgOrigin": "-120 120", "duration": .22} for k in range(n)] + [{"rotation": 0, "svgOrigin": "-120 120", "duration": .3}]
    kr = [{"rotation": (-40 if k % 2 == 0 else -20), "svgOrigin": "120 120", "duration": .22} for k in range(n)] + [{"rotation": 0, "svgOrigin": "120 120", "duration": .3}]
    return [("to", at, "#{p}%s-al" % who, {"keyframes": kl}, f"{who} rubs the hands together"), ("to", at, "#{p}%s-ar" % who, {"keyframes": kr}, "")]
def HOP(at, who="gizmo", n=1): return ("hop", at, who, n)
def FACE(at, who, mood): return ("face", at, who, mood)
def FLY(at, who, x, y, d=1.2): return ("fly", at, who, x, y, d)
def ON(at, sel, what="it appears"): return ("to", at, sel, {"opacity": 1, "duration": .3}, what)
def OFF(at, sel, what=""): return ("to", at, sel, {"opacity": 0, "duration": .3}, what)
def PULSE(at, sel, n=3, s=1.1, org=None):
    o = {"svgOrigin": org} if org else {"transformOrigin": "50% 50%"}      # a whole board or prop pulses about a fixed point
    return ("to", at, sel, dict({"scale": s, "duration": .22, "yoyo": True, "repeat": n}, **o), "it pulses")
def SET(sel, **v): return ("fromto", 0, sel, dict(v), dict(v, duration=.01), "")
def LEAN(at, degs, who): return ("to", at, "#{p}%s" % who, {"keyframes": [{"rotation": d, "svgOrigin": "0 0", "duration": .6, "ease": "sine.inOut"} for d in degs]}, f"{who} leans" if who == "pal" else "")
def RUNOFF(at, sel, d=2.2): return ("fromto", at, sel, {"y": -40}, {"y": 60, "duration": d, "ease": "power1.in"}, "the drops roll off")
def SLIDE(at, sel, dx=900, d=2.6): return ("to", at, sel, {"x": dx, "duration": d, "ease": "power1.in"}, "the little ball rides away on the water")
def B_(name, fn, y=830, k=.74, pk=.6, py=800): return prop(name, fn, 960, y, k, False, p=(960, py, pk))

# ------------------------------------------------------------------ cameras and props
BOARD = (960, 540, 1500); PBOARD = (960, 470, 1700)
KB = (1050, 640, 1150); PKB = (1000, 650, 1500)                     # the kitchen: Pal and the bowl
SNK = (1000, 520, 1300); PSNK = (980, 560, 1500)                    # the sink: Pal and the tap
KP = (820, 640, 1500)
BW = (900, 600, 1500); PBW = (740, 600, 2100)                      # the bench
BOWL = lambda: prop("bw", A.bowl, 1200, 760, .8, False, p=(1150, 760, .8))
TRAY = lambda: prop("ty", A.tray, 1180, 760, .9, False, p=(1150, 760, .85))
TAP = lambda: prop("tp", A.tapwater, 0, 0, 1.0, False, p=(0, 0, 1.0))
BAR = lambda: prop("sb", A.soapbar, 1150, 748, .9, False, p=(1150, 748, .9))
b_hand = lambda: B_("bh", A.bd_hand, 860, .78, .66)
b_mol = lambda: B_("bm", A.bd_mol, 850, .78, .6)
b_ball = lambda: B_("bb", A.bd_ball, 850, .78, .62)
b_steps = lambda: B_("bs", A.bd_steps, 850, .74, .56)
b_spots = lambda: B_("bp", A.bd_spots, 860, .76, .62)

# ------------------------------------------------------------------ the end quiz (quiz.py)
BANK = [
    {"q": "Can water alone wash away greasy butter? Yes, or no?", "right": "NO", "wrong": ["YES"],
     "rev": "No! Oil and water don't mix, so the water just slides off.", "show": "hand", "word": "NO!"},
    {"q": "What does the soap molecule's tail hold on to? Grease, or water?", "right": "GREASE", "wrong": ["WATER"],
     "rev": "Grease! The tail grabs the grease, and the round head holds on to water.", "show": "mol", "word": "GREASE!"},
    {"q": "What shape is a soap molecule? A tadpole, or a star?", "right": "A TADPOLE", "wrong": ["A STAR"],
     "rev": "A tadpole! A round head, and a long, wiggly tail.", "show": "mol", "word": "TADPOLE!"},
    {"q": "How long should you scrub with soap? Twenty seconds, or two seconds?", "right": "20 SECONDS", "wrong": ["2 SECONDS"],
     "rev": "Twenty seconds or more! Hum Happy Birthday from beginning to end, twice.", "show": "steps", "word": "20 SECONDS!"},
    {"q": "What carries the dirt away, once the soap has trapped it? Running water, or a sneeze?", "right": "WATER", "wrong": ["A SNEEZE"],
     "rev": "Running water! It washes the little balls of dirt away.", "show": "ball", "word": "WATER!"},
]

SHOTS = [
    # ---------------------------------------------------------------- HOOK
    S("gkitchen", KB, "Gizmo, how does soap get my hands clean? Water alone won't wash off this sticky butter!", who="pal", q=True, tag="hook: how does soap clean?",
      cam2=W(KB, .94), pcam=PKB, pcam2=W(PKB, .95), props=[BOWL()], hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), *WIDEARMS("w:soap", "pal"), HOP("w:butter!", "pal", 2)],
      words=[("w:soap", "SOAP?", .72, .3, .8, "sun", (.5, .3), .9)]),
    S("gkitchen", KP, "I'm Gizmo, and this is my little helper, Pal. Today, we discover how soap does its clever job!", tag="hook: Gizmo and Pal",
      cam2=W(KP, .96), pcam=TWO("gkitchen", pad=.12), pcam2=W(TWO("gkitchen", pad=.12), .96), fx=[WAVE("w:Gizmo,"), HOP("w:Pal.", "pal"), *IDEA("w:discover")],
      words=[("w:Gizmo,", "GIZMO", .48, .2, .7, "pill", (.3, .36), .8), ("w:job!", "HOW?", .66, .26, .8, "sun", (.5, .3), .9)]),
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],
    # ---------------------------------------------------------------- PART 1: water alone is not enough
    S("gkitchen", (900, 640, 1500), "Earlier this morning, Pal mixed a big bowl of cookie dough, with soft, yellow butter. Squish, squish, squish! Now both her hands are slippery and shiny.", part=1, trans="iris", tag="the cookie dough",
      cam2=(920, 640, 1440), pcam=(1150, 640, 2000), pcam2=(1150, 640, 1940), props=[BOWL()], fx=[LEAN("w:mixed", [10, -10, 10, 0], "pal"), PULSE("w:butter.", "#{p}bw", 2, 1.03, "0 -100"), FACE("w:slippery", "pal", "wow")],
      words=[("w:butter.", "BUTTER", .76, .3, .7, "pill", (.5, .3), .8)]),
    S("gkitchen", PC("gkitchen", 700), "Eek, my fingers feel all greasy, and they stick to everything! A splash of water will fix that, won't it?", who="pal", part=1, tag="Pal: water will fix it",
      cam2=PC("gkitchen", 650), pcam=PP("gkitchen"), pcam2=W(PP("gkitchen"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), *WIDEARMS("w:greasy!", "pal"), HOP("w:water", "pal")],
      words=[("w:greasy!", "GREASY!", .8, .28, .8, "sun", (.5, .32), .8)]),
    S("gsink", SNK, "So Pal zooms to the sink, and holds her hands under the tap. Splash! The water pours down, and runs right off.", part=1, trans="iris", tag="water at the sink",
      cam2=W(SNK, .95), pcam=PSNK, pcam2=W(PSNK, .96), props=[TAP()], hide=["gizmo"], move={"pal": (200, 720, .42)},
      fx=[("walk", 0.1, "pal", 560, 1.6), ON("w:Splash!", "#{p}tp-w", "the water runs"), LEAN("w:holds", [12, 12, 12, 0], "pal"), FACE("w:off.", "pal", "wow")],
      words=[("w:Splash!", "SPLASH!", .74, .26, .8, "sun", (.5, .3), .8)]),
    S("gsink", PC("gsink", 700), "Maybe it needs more water! Rub, rub, rub. Hmm, my fingers are still slippery, and shiny, and smooth.", who="pal", part=1, tag="Pal: more water",
      cam2=PC("gsink", 650), pcam=PP("gsink"), pcam2=W(PP("gsink"), .95), props=[TAP()], hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), SET("#{p}tp-w", opacity=1), *SCRUB("w:Rub,:1", "pal", 6), FACE("w:Hmm,", "pal", "wow"), LEAN("w:slippery,", [-10, 10, 0], "pal")],
      words=[("w:Rub,:1", "RUB, RUB!", .8, .28, .7, "sun", (.5, .32), .8)]),
    S("paper_gz", BOARD, "Look closely at her hand. The water makes little round beads on the butter, and they roll right off. The greasy spots stay right where they were.", part=1, tag="board: water beads off the butter",
      pcam=(960, 560, 1500), pcam2=(960, 590, 1250), props=[b_hand()], cam2=W(BOARD, .93), fx=[ON("w:beads", "#{p}bh-d", "beads of water on the butter"), RUNOFF("w:roll", "#{p}bh-d"), PULSE("w:greasy", "#{p}bh-g", 2, 1.04, "0 -300")],
      words=[("w:beads", "BEADS", .3, .3, .6, "pill", (.3, .34), .7)]),
    S("gsink", PC("gsink", 700), "The water won't even touch it! It's like my hands are wearing a raincoat!", who="pal", part=1, tag="Pal: a raincoat",
      cam2=PC("gsink", 650), pcam=PP("gsink"), pcam2=W(PP("gsink"), .95), props=[TAP()], hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), SET("#{p}tp-w", opacity=1), *WIDEARMS("w:touch", "pal"), HOP("w:raincoat!", "pal")],
      words=[("w:raincoat!", "RAINCOAT?", .82, .28, .7, "sun", (.5, .32), .8)]),
    S("gsink", GC("gsink", 900), "That's because oil and water just don't mix. Butter is greasy, like oil. So if you use only water, plenty is left behind.", part=1, tag="Gizmo: oil and water don't mix",
      cam2=GC("gsink", 840), pcam=GP("gsink"), pcam2=W(GP("gsink"), .95), hide=["pal"], fx=[*POINT("w:oil"), *ARMS("w:mix.", "gizmo", 45, -45, 1.0, "Gizmo pulls his hands apart"), HOP("w:Butter"), *POINT("w:plenty", "gizmo", .9), *IDEA("w:behind.")],
      words=[("w:mix.", "DON'T MIX!", .78, .26, .6, "sun", (.5, .32), .75)]),
    S("paper_gz", BOARD, "And grease is good at holding on to dirt, and to germs. Here they are, stuck in the butter.", part=1, tag="board: germs in the grease",
      pcam=(960, 560, 1500), pcam2=(960, 590, 1250), props=[b_hand()], cam2=W(BOARD, .93), fx=[ON("w:dirt,", "#{p}bh-m", "three tiny germs in the grease"), PULSE("w:germs.", "#{p}bh-m", 3, 1.06, "0 -300")],
      words=[("w:germs.", "GERMS", .7, .26, .7, "pill", (.5, .34), .8)]),
    S("gsink", PC("gsink", 700), "Germs, on my hands? Then water alone is not enough. I need a helper that can grab the grease, and pull it right off!", who="pal", part=1, tag="Pal: a helper that grabs grease",
      cam2=PC("gsink", 650), pcam=PP("gsink"), pcam2=W(PP("gsink"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), *POINT("w:helper", "pal"), *ARMS("w:pull", "pal", 45, -45, 1.0, "Pal pulls")],
      words=[("w:helper", "A HELPER!", .8, .28, .7, "sun", (.5, .32), .8)]),
    S("gsink", PAIR("gsink", 1250), "I know just the helper, Pal. A bar of soap! Bring it to my work bench, and we'll take a closer look at how it works.", part=1, tag="Gizmo: a bar of soap",
      cam2=PAIR("gsink", 1330), pcam=TWO("gsink"), pcam2=W(TWO("gsink"), 1.05), props=[TAP()], fx=[*IDEA("w:helper."), PULSE("w:soap!", "#{p}tp-s", 3, 1.1, "960 500"), FLY("w:bench,", "gizmo", 640, -260, 1.6), FLY("w:bench,", "pal", 900, -240, 1.6)],
      words=[("w:soap!", "SOAP!", .64, .24, .8, "sun", (.5, .3), .9)]),
    # ---------------------------------------------------------------- PART 2: how soap works
    S("gbench", BW, "On the bench, Pal sets the soap down. It looks like a plain green bar. But it's made of lots and lots of teeny parts, called soap molecules.", part=2, trans="iris", tag="the soap on the bench",
      cam2=W(BW, .95), pcam=PBW, pcam2=W(PBW, .96), props=[BAR()], fx=[("fromto", "w:sets", "#{p}sb", {"y": -160, "opacity": 0}, {"y": 0, "opacity": 1, "duration": .8, "ease": "bounce.out"}, "the soap lands on the bench"),
                                                               FACE("w:plain", "pal", "happy"), PULSE("w:molecules.", "#{p}sb", 3, 1.06, "0 -50")],
      words=[("w:molecules.", "MOLECULES", .7, .28, .55, "sun", (.5, .32), .65)]),
    S("paper_gz", BOARD, "Each soap molecule is shaped a bit like a tadpole, with a happy little face. It has a round head, and a long, wiggly tail.", part=2, tag="board: a tadpole shape",
      pcam=(960, 530, 1550), pcam2=(960, 560, 1350), props=[b_mol()], cam2=W(BOARD, .93), fx=[PULSE("w:tadpole.", "#{p}bm-mo", 2, 1.04, "0 -320"), ON("w:head,", "#{p}bm-h", "a ring around the head"), ON("w:tail.", "#{p}bm-t", "a ring around the tail")],
      words=[("w:tadpole.", "A TADPOLE?", .7, .2, .6, "sun", (.5, .34), .75)]),
    S("paper_gz", BOARD, "The head loves water, and holds on to it. The tail keeps away from water, but it holds on tight to oil and grease!", part=2, tag="board: head and tail",
      pcam=(960, 530, 1550), pcam2=(960, 560, 1350), props=[b_mol()], cam2=W(BOARD, .93), fx=[SET("#{p}bm-h", opacity=1), ON("w:water,", "#{p}bm-w", "water drops by the head"), PULSE("w:holds:1", "#{p}bm-w", 2, 1.06, "-560 -300"), OFF("w:tail", "#{p}bm-h"), PULSE("w:keeps", "#{p}bm-mo", 2, 1.03, "0 -320"), ON("w:tail", "#{p}bm-t", ""), ON("w:grease!", "#{p}bm-o", "grease at the tail")],
      words=[("w:water,", "WATER", .3, .3, .6, "pill", (.3, .34), .7), ("w:grease!", "GREASE", .74, .3, .6, "pill", (.7, .4), .7)]),
    S("gbench", PC("gbench", 700), "One end for water, and one end for grease? What a funny little shape! But how does it get the butter off?", who="pal", part=2, tag="Pal: a funny shape",
      cam2=PC("gbench", 650), pcam=PP("gbench"), pcam2=W(PP("gbench"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), *ARMS("w:water,", "pal", 45, 0, 1.0, "one arm"), *ARMS("w:grease?", "pal", 0, -45, 1.0, "the other arm"), FACE("w:butter", "pal", "wow")],
      words=[("w:shape!", "FUNNY!", .8, .28, .8, "sun", (.5, .32), .8)]),
    S("gbench", GC("gbench", 900), "That funny shape is the whole trick! When you rub soap and water between your hands, you make a lather, full of bubbles.", part=2, tag="Gizmo: the lather",
      cam2=GC("gbench", 840), pcam=GP("gbench"), pcam2=W(GP("gbench"), .95), hide=["pal"], fx=[HOP("w:trick!"), *SCRUB("w:rub", "gizmo", 6), *IDEA("w:bubbles.")],
      words=[("w:lather,", "LATHER!", .78, .26, .7, "sun", (.5, .32), .8)]),
    S("paper_gz", BOARD, "In the lather, the tails dive into the grease. The soap molecules crowd all the way around it, and trap the dirt inside a tiny ball.", part=2, tag="board: the soap traps the grease",
      pcam=(960, 520, 1550), pcam2=(960, 550, 1350), props=[b_ball()], cam2=W(BOARD, .93), fx=[PULSE("w:grease.", "#{p}bb-m", 2, 1.03, "0 -320"), ON("w:crowd", "#{p}bb-r", "the soap molecules close round the grease"), PULSE("w:trap", "#{p}bb-m", 3, 1.12, "0 -320"),
                                                                  PULSE("w:ball.", "#{p}bb-m", 3, 1.05, "0 -320")],
      words=[("w:ball.", "TRAPPED!", .74, .2, .6, "sun", (.5, .34), .75)]),
    S("paper_gz", BOARD, "See? All the heads face out, toward the water. So when you rinse, the running water carries the little ball away!", part=2, tag="board: the water washes it away",
      pcam=(960, 520, 1550), pcam2=(960, 550, 1350), props=[b_ball()], cam2=W(BOARD, .93), fx=[SET("#{p}bb-r", opacity=1), PULSE("w:heads", "#{p}bb-r", 2, 1.12, "0 -320"), ON("w:toward", "#{p}bb-a", "running water along the bottom"),
                                                                  ("to", "w:carries", "#{p}bb-m", {"y": 200, "duration": .9, "ease": "power1.in"}, "the ball drops onto the water"), SLIDE("w:running", "#{p}bb-m", 1900, 1.8)],
      words=[("w:rinse,", "RINSE!", .3, .3, .7, "pill", (.3, .34), .8)]),
    S("gbench", PC("gbench", 700), "Bye-bye, butter! It rides away like a tiny butter taxi. And what about those germs? Do they get washed away, too?", who="pal", part=2, tag="Pal: and the germs?",
      cam2=PC("gbench", 650), pcam=PP("gbench"), pcam2=W(PP("gbench"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), HOP("w:butter!", "pal", 2), *WIDEARMS("w:taxi.", "pal", 1.0), LEAN("w:germs?", [12, -12, 0], "pal"), HOP("w:washed", "pal")],
      words=[("w:germs?", "GERMS?", .82, .28, .8, "sun", (.5, .32), .8)]),
    S("gbench", GC("gbench", 900), "They do! Soap and water can even break some germs open. Then the water rinses them away, down the drain.", part=2, tag="Gizmo: soap breaks germs open",
      cam2=GC("gbench", 840), pcam=GP("gbench"), pcam2=W(GP("gbench"), .95), hide=["pal"], fx=[HOP("w:do!"), *WIDEARMS("w:break"), *POINT("w:drain.")],
      words=[("w:drain.", "DOWN THE DRAIN!", .76, .24, .5, "sun", (.5, .32), .62)]),
    S("gbench", PAIR("gbench", 1150), "Then I'll grab the soap, and race back to the sink. I'll be clean in a flash!", who="pal", part=2, tag="Pal: clean in a flash",
      cam2=PAIR("gbench", 1250), pcam=TWO("gbench"), pcam2=W(TWO("gbench"), 1.05), props=[BAR()], fx=[FACE(0.02, "pal", "happy"), HOP("w:soap,", "pal"), FLY("w:race", "pal", 1000, -260, 1.4), FLY("w:flash!", "gizmo", 700, -260, 1.4)],
      words=[("w:flash!", "IN A FLASH!", .74, .22, .65, "sun", (.5, .32), .75)]),
    # ---------------------------------------------------------------- PART 3: how to wash
    S("gsink", SNK, "Pal wets her hands, rubs on a little soap, and then, whoosh! She rinses it all off, right away.", part=3, trans="iris", tag="Pal rinses at once",
      cam2=W(SNK, .95), pcam=PSNK, pcam2=W(PSNK, .96), props=[TAP()], hide=["gizmo"], move={"pal": (200, 720, .42)},
      fx=[("walk", 0.1, "pal", 560, 1.2), ON("w:wets", "#{p}tp-w", "the water runs"), OFF("w:rubs", "#{p}tp-w"), ON("w:rubs", "#{p}tp-b", "a few bubbles"), *SCRUB("w:rubs", "pal", 2),
          ON("w:whoosh!", "#{p}tp-w", ""), OFF("w:whoosh!", "#{p}tp-b"), FACE("w:away.", "pal", "happy")],
      words=[("w:whoosh!", "WHOOSH!", .74, .26, .8, "sun", (.5, .3), .8)]),
    S("gsink", GC("gsink", 900), "Whoa, not so fast, Pal! The soap needs time to do its work. Scrub your hands for at least twenty seconds.", part=3, tag="Gizmo: not so fast",
      cam2=GC("gsink", 840), pcam=GP("gsink"), pcam2=W(GP("gsink"), .78), hide=["pal"], fx=[*ARMS("w:Whoa,", "gizmo", 0, -80, .8, "Gizmo lifts a hand"), HOP("w:fast,"), *SCRUB("w:Scrub", "gizmo", 6)],
      words=[("w:Whoa,", "WHOA!", .78, .26, .8, "sun", (.5, .32), .9), ("w:twenty", "20 SECONDS", .78, .26, .55, "sun", (.5, .32), .65)]),
    S("gsink", PC("gsink", 700), "Twenty whole seconds? But I don't have a clock! How will I know when they're up?", who="pal", part=3, tag="Pal: how will I know?",
      cam2=PC("gsink", 650), pcam=PP("gsink"), pcam2=W(PP("gsink"), .95), props=[TAP()], hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), *WIDEARMS("w:clock!", "pal"), LEAN("w:know", [-10, 10, 0], "pal")],
      words=[("w:clock!", "NO CLOCK?", .86, .22, .7, "sun", (.5, .32), .8)]),
    S("gsink", GC("gsink", 900), "Here's a handy trick. Hum the Happy Birthday song, from beginning to end, two times. Then your twenty seconds are done!", part=3, tag="Gizmo: the birthday trick",
      cam2=GC("gsink", 840), pcam=GP("gsink"), pcam2=W(GP("gsink"), .95), hide=["pal"], fx=[*IDEA("w:trick."), HOP("w:Birthday"), *POINT("w:two")],
      words=[("w:two", "TWO TIMES!", .78, .26, .7, "sun", (.5, .32), .8)]),
    S("paper_gz", BOARD, "Step by step! Wet your hands, and turn off the tap. Then add the soap, and rub your hands together, to make a lather.", part=3, tag="board: wet and lather",
      pcam=(960, 520, 1900), pcam2=(960, 540, 1800), props=[b_steps()], cam2=W(BOARD, .93), fx=[ON("w:Wet", "#{p}bs-s1", "step one: wet"), ON("w:soap,", "#{p}bs-s2", "step two: soap and lather"), PULSE("w:lather.", "#{p}bs-s2", 2, 1.05, "-180 -300")],
      words=[("w:Wet", "WET", .26, .2, .6, "pill", (.5, .3), .6), ("w:lather.", "LATHER", .48, .2, .6, "pill", (.5, .37), .6)]),
    S("paper_gz", BOARD, "Scrub the backs of your hands, in between your fingers, and under your nails, too.", part=3, tag="board: where to scrub",
      pcam=(960, 540, 1700), pcam2=(960, 560, 1500), props=[b_spots()], cam2=W(BOARD, .93), fx=[ON("w:backs", "#{p}bp-r1", "the back of the hand"), ON("w:fingers,", "#{p}bp-r2", "between the fingers"), ON("w:nails,", "#{p}bp-r3", "under the nails")],
      words=[("w:nails,", "NAILS TOO!", .7, .2, .6, "sun", (.5, .34), .7)]),
    S("gsink", SNK, "So Pal scrubs, and scrubs, humming her birthday tune, all the way through, twice. Bubbles everywhere!", part=3, tag="Pal scrubs for twenty seconds",
      cam2=W(SNK, .95), pcam=PSNK, pcam2=W(PSNK, .96), props=[TAP()], hide=["gizmo"], fx=[ON("w:scrubs,:1", "#{p}tp-b", "bubbles over the sink"), *SCRUB("w:scrubs,:1", "pal", 8), *SCRUB("w:twice.", "pal", 6),
                                                                  PULSE("w:Bubbles", "#{p}tp-b", 3, 1.06, "1240 440"), FACE("w:Bubbles", "pal", "happy")],
      words=[("w:Bubbles", "BUBBLES!", .72, .26, .8, "sun", (.5, .3), .8)]),
    S("paper_gz", BOARD, "Last steps! Rinse your hands well, under clean, running water. Then dry them with a clean towel.", part=3, tag="board: rinse and dry",
      pcam=(960, 520, 1900), pcam2=(960, 540, 1800), props=[b_steps()], cam2=W(BOARD, .93), fx=[SET("#{p}bs-s1", opacity=1), SET("#{p}bs-s2", opacity=1), ON("w:Last", "#{p}bs-s3", "step three: scrub twenty seconds"), ON("w:Rinse", "#{p}bs-s4", "step four: rinse and dry"), PULSE("w:towel.", "#{p}bs-s4", 2, 1.05, "540 -300")],
      words=[("w:towel.", "DRY!", .76, .2, .8, "sun", (.5, .34), .8)]),
    S("paper_gz", BOARD, "And look at Pal's hand now. The butter is gone, and so are the germs. Squeaky clean!", part=3, tag="board: a clean hand",
      pcam=(960, 560, 1500), pcam2=(960, 590, 1250), props=[b_hand()], cam2=W(BOARD, .93), fx=[SET("#{p}bh-m", opacity=1), OFF("w:butter", "#{p}bh-g"), OFF("w:germs.", "#{p}bh-m"), ON("w:Squeaky", "#{p}bh-k", "it sparkles"), PULSE("w:clean!", "#{p}bh-k", 3, 1.08, "0 -300")],
      words=[("w:clean!", "CLEAN!", .7, .26, .8, "sun", (.5, .34), .8)]),
    S("gsink", PAIR("gsink", 1250), "It's a great idea to wash like this before you eat, and after you use the toilet.", part=3, tag="Gizmo: when to wash",
      cam2=PAIR("gsink", 1330), pcam=TWO("gsink"), pcam2=W(TWO("gsink"), 1.05), props=[TAP()], fx=[*POINT("w:eat,"), HOP("w:toilet.", "pal"), FACE("w:wash", "pal", "happy")],
      words=[("w:eat,", "BEFORE YOU EAT", .52, .2, .55, "sun", (.5, .3), .65)]),
    S("gkitchen", KB, "Back in the kitchen, the cookies are baked, and cooled on the tray. Pal picks one up, with squeaky clean hands.", part=3, trans="iris", tag="the cookies are ready",
      cam2=W(KB, .95), pcam=PKB, pcam2=W(PKB, .96), props=[TRAY()], hide=["gizmo"], fx=[ON("w:cookies", "#{p}ty-c", "a tray of cookies"), PULSE("w:tray.", "#{p}ty", 2, 1.03, "0 -40"), LEAN("w:picks", [10, 10, 0], "pal"), HOP("w:hands.", "pal", 2)],
      words=[("w:cookies", "COOKIES!", .72, .3, .8, "sun", (.5, .3), .8)]),
    S("gkitchen", KP, "This morning, I thought water could wash off anything. Now I know: soap's tiny tadpoles grab the grease, and the water does the rest!", who="pal", part=3, tag="Pal: tiny tadpoles",
      cam2=W(KP, .96), pcam=TWO("gkitchen", pad=.12), pcam2=W(TWO("gkitchen", pad=.12), .96), props=[TRAY()], fx=[SET("#{p}ty-c", opacity=1), FACE(0.02, "pal", "happy"), *IDEA("w:Now", "pal"), WAVE("w:grease,", "gizmo", 4), HOP("w:rest!", "pal")],
      words=[("w:tadpoles", "TADPOLES!", .6, .24, .7, "sun", (.5, .3), .8)]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick; part 0: never in a Short)
QUIZ = [S("glab", PAIR("glab", 1300), "Quiz time! How much do you remember about soap?", beat="quiz", tag="quiz time", trans="iris",
          cam2=PAIR("glab", 1240), pcam=WV("glab", ["gizmo", "pal"], floor=.74, top=.42), fx=[*IDEA("w:Quiz"), HOP("w:remember", "pal")],
          words=[("w:Quiz", "QUIZ TIME!", .82, .24, .6, "sun", (.5, .3), 1.0)])]
_bank = {b["q"]: b for b in BANK}
QCAM = (960, 560, 1800); PQ = (960, 600, 1900)
QP = {"hand": ("bh", A.bd_hand, lambda: [PULSE(1.0, "#{p}bh-g", 3, 1.04, "0 -300")], lambda: [ON(.2, "#{p}bh-d", "beads of water"), RUNOFF(.4, "#{p}bh-d", 2.0)]),
      "mol": ("bm", A.bd_mol, lambda: [PULSE(1.0, "#{p}bm-mo", 3, 1.03, "0 -320")], lambda: [ON(.2, "#{p}bm-t", "the tail"), ON(.8, "#{p}bm-o", "grease at the tail")]),
      "steps": ("bs", A.bd_steps, lambda: [ON(1.0, "#{p}bs-s3", "the scrub step")], lambda: [SET("#{p}bs-s3", opacity=1), PULSE(.3, "#{p}bs-s3", 3, 1.05, "180 -300")]),
      "ball": ("bb", A.bd_ball, lambda: [ON(1.0, "#{p}bb-r", "the soap round the grease")], lambda: [SET("#{p}bb-r", opacity=1), ON(.2, "#{p}bb-a", "running water"), SLIDE(.8, "#{p}bb-m", 1900, 1.8)])}
for n, (question, options, correct) in enumerate(pick(EP["id"], BANK), 1):
    b = _bank[question]; last = question.rstrip("?").split()[-1] + "?"
    nm, fn, qf, rf = QP[b["show"]]
    PR = (lambda nm=nm, fn=fn: [B_(nm, fn, 880, .72)])
    QUIZ.append(S("paper_gz", QCAM, question, q=True, beat="quiz", tag=f"quiz {n}", pause=3.2, props=PR(), cam2=W(QCAM, 1.04), pcam=PQ, pcam2=W(PQ, 1.04),
                  fx=qf() + [PULSE(.4, "#{p}%s" % nm, 3, 1.03, "0 -310"), PULSE("w:" + last, "#{p}%s" % nm, 5, 1.03, "0 -310"), ("signs", f"w:{last}", options, correct, "wait:2.0")]))
    rc = (1000, 640, 1300)
    QUIZ.append(S("paper_gz", rc, b["rev"], beat="quiz", tag=f"quiz {n}: {b['right'].lower()}", props=PR(), cam2=W(rc, 1.04), pcam=PQ, pcam2=W(PQ, 1.04),
                  fx=rf() + [PULSE(1.2, "#{p}%s" % nm, 3, 1.03, "0 -310")], words=[(f"w:{b['rev'].split()[0]}", b["word"], .5, .2, .7, "sun", (.5, .3), .8)]))

SHOTS += QUIZ + [
    S("gkitchen", KP, "Thanks for scrubbing along with us, friends! Next time you wash, picture the little tadpoles, grabbing the grease!", tag="goodbye",
      cam2=W(KP, .96), pcam=TWO("gkitchen", pad=.12), pcam2=W(TWO("gkitchen", pad=.12), .96), props=[TRAY()],
      fx=[SET("#{p}ty-c", opacity=1), WAVE("w:Thanks", "gizmo", 5), WAVE("w:friends!", "pal", 4), HOP("w:wash,", "pal")], words=[("w:wash,", "BYE-BYE!", .8, .26, .9, "pill", (.5, .3), .9)]),
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],
]
for _s in SHOTS:
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)     # a picture board never drifts closer
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

# Shorts: each part whole, after its own mystery shot (never the quiz)
SHORTS = [
    {"id": "gc_ep30_short1", "title": "Why Can't Water Wash Off Butter? Gizmo Explains", "band": ("WHY WON'T", "IT WASH?"), "thumb_text": "STUCK!", "part": 1,
     "extra_first": [S("paper_gz", BOARD, "Why can't water wash off butter? Watch what the water does!", who="pal", part=1, q=True, tag="hook: why can't water wash it off?", cam2=W(BOARD, .93),
                       pcam=(960, 560, 1500), pcam2=(960, 590, 1250), props=[b_hand()], fx=[PULSE("w:butter?", "#{p}bh-g", 3, 1.05, "0 -300"), ON("w:Watch", "#{p}bh-d", "beads of water")],
                       words=[("w:butter?", "?", .72, .3, 1.4, "sun", (.5, .3), 1.4)])]},
    {"id": "gc_ep30_short2", "title": "How Does Soap Grab Grease? Gizmo Explains", "band": ("HOW DOES", "SOAP WORK?"), "thumb_text": "TADPOLE!", "part": 2,
     "extra_first": [S("gbench", BW, "How does soap grab grease? The secret is hiding inside this bar!", who="pal", part=2, q=True, tag="hook: how does soap grab grease?", cam2=W(BW, .95),
                       pcam=PBW, pcam2=W(PBW, .96), props=[BAR()], hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), PULSE("w:bar!", "#{p}sb", 3, 1.06, "0 -50"), *POINT("w:secret", "pal")],
                       words=[("w:grease?", "?", .72, .3, 1.4, "sun", (.5, .3), 1.4)])]},
    {"id": "gc_ep30_short3", "title": "How Long Should You Wash Your Hands? Gizmo Explains", "band": ("HOW LONG", "TO WASH?"), "thumb_text": "SCRUB!", "part": 3,
     "extra_first": [S("gsink", SNK, "How long should you wash your hands? Longer than Pal thinks!", who="pal", part=3, q=True, tag="hook: how long to wash?", cam2=W(SNK, .95),
                       pcam=PSNK, pcam2=W(PSNK, .96), props=[TAP()], hide=["gizmo"], fx=[ON(0.1, "#{p}tp-w", "the water runs"), FACE(0.02, "pal", "wow"), *SCRUB("w:wash", "pal", 3)],
                       words=[("w:long", "?", .72, .3, 1.4, "sun", (.5, .3), 1.4)])]},
]

THUMBS = {
    "gc_ep30": {"place": "paper_gz", "cam": (1060, 560, 1150), "actors": [],
                "props": [(lambda p: A.bd_hand(p).replace(f'id="{p}-b" opacity="0"', f'id="{p}-b"'), 960, 880, .8)],
                "words": [("BUBBLES!", 1300, 170, 165, "sun")]},
    "gc_ep30_short1": {"place": "paper_gz", "cam": (960, 600, 1350), "actors": [], "props": [(lambda p: A.bd_hand(p).replace(f'id="{p}-d" opacity="0"', f'id="{p}-d"'), 960, 900, .85)],
                       "words": [("STUCK!", 540, 1640, 200, "sun")]},
    "gc_ep30_short2": {"place": "paper_gz", "cam": (960, 560, 1250), "actors": [], "props": [(A.bd_mol, 1020, 880, .9)],
                       "words": [("TADPOLE!", 540, 1640, 175, "sun")]},
    "gc_ep30_short3": {"place": "gsink", "cam": (1150, 480, 1100), "actors": [],
                       "props": [(lambda p: A.tapwater(p).replace(f'id="{p}-b" opacity="0"', f'id="{p}-b"').replace(f'id="{p}-w" opacity="0"', f'id="{p}-w"'), 0, 0, 1.0)],
                       "words": [("SCRUB!", 540, 1640, 200, "sun")]},
}

# the WHOA! word in "Gizmo: not so fast" leaves before 20 SECONDS comes in the same spot (pace in 9:16: the shot sat still 8.5 s in Short 3's first render)
for _s in SHOTS:
    if _s.get("tag") == "Gizmo: not so fast":
        _s["fx"] = [(f[0], f[1], f[2], dict(f[3], hold=1.8)) if f[0] == "word" and f[2] == "WHOA!" else f for f in _s["fx"]]
