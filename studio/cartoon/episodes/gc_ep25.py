"""gc_ep25: "Why Does a Ball Bounce?" - Gizmo Explains cartoon explainer (daily run Dec 17 2026, session_014CFVfYBqqWUmB1ufutvpaB).
Told by FLOW (docs/CARTOON_RUN.md "FLOW"; owner Dec 14 2026 9:55 PM: "Do the same for gizmo explains channel"): one story without stopping, no
answer signs and no thinking pauses inside it, Gizmo and his little helper robot Pal talking to each other, ONE quiz of 2-3 questions drawn by
quiz.pick at the end, then the goodbye and Gizmo's main intro.

The story: Pal wants a ball game, but the ball she rolled from clay goes splat. Part 1 (splat): gravity pulls a dropped ball down; a rubber
ball squashes a little when it hits, springs back to its round shape and the floor pushes it up; clay squashes and stays flat, so no bounce;
Pal borrows the rubber ball. Part 2 (thud): on the hard lab floor the ball bounces high, on Gizmo's fluffy rug it hardly bounces: the soft rug
squashes too and soaks up the bounce; out on the hard bike path it bounces well, but each bounce is lower than the one before, because a bit
of it turns into sound and a bit into warmth; a new drop starts a new bounce. Part 3 (plop): the big play ball hardly bounces even on the hard
path: it has too little air; the squeezed air inside is what pushes a ball like this round again; with more air it squashes less and bounces
higher; Gizmo pumps it up; callback: the ball game in the park. Problems of three kinds: the ball itself does not spring back (clay), the
ground soaks up the bounce (the rug), the ball has too little air inside (the play ball). Nobody is in danger; what a child could copy is
dropping and bouncing a ball, on a floor or a rug.

FACTS, read at the source on Dec 17 2026 about 10:15 PM ET (eight pages read in this session by the page reader, all loaded; it served stored
copies of the Exploratorium page and the two Illinois pages; quotes copied from the page text, each under 125 characters):
 [EX]  Exploratorium, "Sport! Science: That's the Way the Ball Bounces" (annex.exploratorium.edu/sports/ball_bounces/ballbounces2.html):
       "When you drop a ball, gravity pulls it toward the floor."   "If the ball is made from an elastic material, such as rubber, it springs
       back to its initial shape."   "Strange as it may seem, a ball bounces off the floor because the floor pushes it up!"   "Suppose you drop a
       ball of putty. Rather than bouncing, it hits the floor and flattens."   "Putty is inelastic --it doesn't return to its original shape."
       "The energy in the ball that isn't converted into motion becomes warmth."
 [HL]  Highlights Kids, "Why do balls bounce when they're filled with air?": "both the ball itself and the air inside it get flattened or
       squeezed a little by the impact."   "The squeezed air, under greater pressure, pushes out with greater force, returning the ball to its
       round shape."   "In the process, it heats up a little bit, losing a small amount of energy."   "The ball that's fully inflated would
       bounce better."   "When the ball is fully inflated, it squashes less than when it's not as inflated, so it heats up less."
 [IPM] Indiana Public Media, A Moment of Science, "Bouncing Balls" (Don Glass): "the more air inside the ball, the harder it pushes back against
       the ground, springing the ball into the air."   "The more air inside the ball, the less the ball compresses upon impact."
       "Why does a well-inflated basketball bounce higher than a ball with less air?"
 [SB]  Science Buddies, "Surface Science: Where Does a Basketball Bounce Best?" (Teisha Rowland, PhD): "the force of gravity pulls it down"
       "briefly changing the shape of the ball (flattening it slightly)"   "some kinetic energy gets converted into energy in the form of sound,
       heat"   "A hard surface, like concrete, absorbs less energy compared to a soft surface, like carpet."
 [SS]  Science Sparks, "Why do balls bounce?" (Emma Vanstone): "When a ball is dropped, gravity pulls it toward the ground"   "slowing it down so
       that each bounce is shorter and shorter"   "it would be squashed on the ground and wouldn't bounce back up" (plasticine)
 [IL]  Illinois physics Q&A "Why do Things Bounce?" / "Bouncing Balls on Carpet": "you would see that the ball was squished a bit"   "This pushes
       the ball back up into the air, and is how a bounce happens."   "When it hits the ground on something soft, like carpet, some of that
       energy is absorbed by the ground."
 [SA]  ScienceABC, "Why Does A Rubber Ball Bounce Back While An Iron Ball Doesn't?": "so more of the ball's energy is soaked up by the carpet"
       "or lost as heat, sound and vibration."
 Said as: gravity pulls a dropped ball down [EX, SS, SB]; when a ball hits it squashes a little [HL, SB, IL]; rubber springs back to its round
 shape [EX]; the floor pushes it up, and that push is the bounce [EX, IL]; clay squashes and stays flat, so it does not bounce [EX putty, SS
 plasticine]; a hard floor gives a higher bounce than a soft carpet or rug, because the soft one squashes too and soaks up the bounce [SB, IL,
 SA]; each bounce is shorter and shorter, until the ball stops [SS]; a bit of the bounce turns into sound and a bit into warmth [SB, SA, EX];
 a ball like the play ball is full of air: the ball and the air get squeezed when it hits, and the squeezed air pushes out and makes the ball
 round again [HL]; with more air it squashes less, pushes back harder and bounces higher [HL, IPM].
 Read but NOT said: "elastic" and "energy" by name (said as "springs back" and "the bounce"), the numbers of the Science Buddies test, steel and
 iron balls, putty that bounces when squashed fast, vulcanized rubber.
 Not facts, said as what happens in THIS story: Pal's clay ball, the rug, the bike path, the play ball, the pump, the heights of the bounces.
 Pictures that are ours: the slowed-down ball, the arrows, the dashed bounce paths, the cut-open ball's air dots.
 IMPROVE kept (Dec 10-16): board props at about 60% of the board view's height; words at fy .2-.3, never top-left (the mark) or below .8; close
 cameras 1.22-1.3 x wider so a word fits beside the head; 9:16 words at .3 or lower in the view; GP(place) for every Gizmo 9:16 camera; a cue on a
 repeated word carries its number; the hook's promise whole on frame one; a thing that must appear later starts hidden and comes ON.
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_gizmo as G
import art_gc_ep03 as A3      # gpark
import art_gc_ep09 as A9      # gyard
import art_gc_ep13 as A13     # gtrack
import art_gc_ep23 as A23     # Pal
import art_gc_ep25 as A       # this story's props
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
SRC = ("Where the facts come from: Exploratorium (That's the Way the Ball Bounces), Highlights Kids (Why do balls bounce when they're filled with air?), "
       "Indiana Public Media, A Moment of Science (Bouncing Balls), Science Buddies (Surface Science: Where Does a Basketball Bounce Best?), "
       "Science Sparks (Why do balls bounce?), University of Illinois Physics Van Q&A (Why do Things Bounce?; Bouncing Balls on Carpet), "
       "ScienceABC (Why Does A Rubber Ball Bounce Back?).")
EP = {"id": "gc_ep25", "nest": True, "beat": True, "voice": "am_michael", "speed": 0.85, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0, "wm": "brand/gizmo",
      "cast": {"gizmo": {"voice": "am_michael", "speed": 0.85}, "pal": {"voice": "af_sarah", "speed": .84, "pitch": 3, "formant": 1.1, "gain": .9}},
      "title": "Why Does a Ball Bounce? Gizmo Explains", "thumb_text": "BOING!", "series": "Gizmo Explains",
      "description": ("Why does a ball bounce? Gizmo the robot and his little helper Pal want to play a ball game, but Pal's clay ball just goes "
                      "splat. A gentle science story for ages 4-8, with a little quiz at the end.\n"
                      "Kids see that gravity pulls a dropped ball down; that a rubber ball squashes a little when it hits, springs back to its round "
                      "shape, and the floor pushes it up; that clay squashes and stays flat, so it does not bounce; that a ball bounces higher on a "
                      "hard floor than on a soft rug, which squashes too and soaks up the bounce; that each bounce is a little lower than the one "
                      "before, as a bit of it turns into sound and warmth; and that a ball full of air squashes less and bounces higher than a "
                      "soft one with too little air.\n\n"
                      + BOILER + "\n\n" + SRC),
      "tags": ["why does a ball bounce", "how do balls bounce", "bouncing ball science for kids", "bounce for kids", "gravity for kids",
               "squash and spring back", "physics for kids", "science for kids", "Gizmo Explains", "Gizmo the robot", "kindergarten science",
               "preschool science", "ball pump air"]}

# ------------------------------------------------------------------ stages (Gizmo and Pal; Pal is the smaller robot)
GZ = lambda x, y, s=.6: ("gizmo", "gizmo", x, y, s)
PL = lambda x, y, s=.42: ("pal", "pal", x, y, s)
STAGES = {"gbench": [GZ(380, 860), PL(700, 870)],
          "glab": [GZ(480, 900, .62), PL(860, 905, .44)],
          "gtrack": [GZ(420, 930), PL(740, 935)],
          "gyard": [GZ(520, 960), PL(840, 965)],
          "gpark": [GZ(400, 960), PL(730, 965)],
          "paper_gz": [], **GZ_INTRO_STAGES}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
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


# ------------------------------------------------------------------ the ball: drop, squash, bounce (ids from art_gc_ep25.ball)
def _t(h, slow=1.0): return round((.16 + math.sqrt(max(h, 1)) / 60) * slow, 3)     # time to fall h units (a cartoon's gravity)


def BOUNCE(at, sel, lift, hs=(), xs=None, slow=1.0, sq=.72, what="the ball falls, squashes, and bounces up"):
    """-b falls `lift` (it is drawn lift high), squashes on the ground, then bounces to each height in hs (prop units). xs: the x where each
    landing happens (the first is the drop's own landing), for a ball that travels. The squash rides on -s, timed with the landings."""
    xs = list(xs or [0] * (len(hs) + 1)); ky, ks = [], []
    t0 = _t(lift, slow); ky.append({"y": lift, "x": xs[0], "duration": t0, "ease": "power2.in"}); ks.append({"scaleY": 1, "scaleX": 1, "duration": t0 - .01})
    for k, h in enumerate(hs):
        sqk = sq + (1 - sq) * (1 - min(1, h / max(lift, 1)))      # a lower bounce, a smaller squash
        ks += [{"scaleY": sqk, "scaleX": 2 - sqk, "duration": .07 * slow, "ease": "power1.out"}, {"scaleY": 1, "scaleX": 1, "duration": .09 * slow, "ease": "power1.out"}]
        d = _t(h, slow); xm = (xs[k] + xs[k + 1]) / 2
        ky += [{"y": lift, "x": xs[k], "duration": .16 * slow}, {"y": lift - h, "x": xm, "duration": d, "ease": "power2.out"}, {"y": lift, "x": xs[k + 1], "duration": d, "ease": "power2.in"}]
        ks.append({"scaleY": 1, "scaleX": 1, "duration": 2 * d})
    ks += [{"scaleY": sq + .1, "scaleX": 1.9 - sq, "duration": .07 * slow}, {"scaleY": 1, "scaleX": 1, "duration": .1 * slow}]
    for k in (ky + ks): k["transformOrigin"] = "50% 100%"
    for k in ky: k.pop("transformOrigin")
    return [("to", at, sel + "-b", {"keyframes": ky}, what), ("to", at, sel + "-s", {"keyframes": ks}, "")]


def SPLAT(at, sel, lift, slow=1.0):
    """the clay ball falls and lands flat: -b falls, then goes and -flat comes"""
    t0 = _t(lift, slow)
    return [("to", at, sel + "-b", {"y": lift, "duration": t0, "ease": "power2.in"}, "the clay ball falls"),
            ("to", at, sel + "-b", {"opacity": 0, "duration": .06, "delay": t0}, ""),
            ("to", at, sel + "-flat", {"opacity": 1, "duration": .06, "delay": t0}, "it lands flat: splat")]


def HOLD(sel, lift): return SET(sel + "-b", y=lift)       # the ball resting on the ground from the shot's start


def ROLL(at, sel, lift, dx, d=1.4): return ("to", at, sel + "-b", {"x": dx, "y": lift, "duration": d, "ease": "power1.out"}, "the ball rolls on")


def PUMPS(at, sel, n=4):
    k = [{"y": v, "duration": .3, "ease": "sine.inOut"} for _ in range(n) for v in (180, 0)]
    return ("to", at, sel + "-h", {"keyframes": k}, "the pump's handle goes down and up")


# ------------------------------------------------------------------ props
LIFT = 200
BB = (1180, 742, .9); BR = (1440, 742, .9)           # the clay ball and the rubber ball on the bench top (y 742)
clay = lambda lift=LIFT, flat=0, at=BB: prop("cb", lambda p: A.ball(p, "clay", 100, lift, flat=flat), *at, False, p=at)
rub = lambda lift=LIFT, at=BR, name="rb": prop(name, lambda p: A.ball(p, "rubber", 100, lift), *at, False, p=at)
BENCH = (1000, 520, 1920); BALLS = (1300, 600, 1100); PBALLS = (1310, 560, 1350)
# the lab: tile floor, the rug on the right
RUGAT = (1560, 975, .78); LB = (1040, 930, .62)        # the ball starts beside Pal and bounces right, onto the rug
LABW = (1060, 620, 1700); PLAB = (1240, 660, 2000)
# the bike path
TB = (920, 960, .62); TRACKW = (1100, 640, 1800); PTRACK = (1100, 640, 1900)
TX = [0, 420, 760, 1020, 1200, 1300]                    # landings of the ball on the path (prop units, from its start)
# the park: the big play ball, the pump
BIG = (1200, 985, .9); PUMPAT = (1530, 985, .62)
PARKW = (1060, 640, 1700); PPARK = (1060, 640, 1900)
# the board
BOARD = (960, 540, 1500); PBOARD = (960, 470, 1700)
b_bounce = lambda: prop("bb", lambda p: A.bd_bounce(p, 420), 960, 760, .72, p=(960, 700, .6))
b_two = lambda: prop("bt", lambda p: A.bd_two(p, 480), 960, 760, .68, p=(960, 700, .55))
b_surf = lambda: prop("bs", lambda p: A.bd_surf(p, 480), 960, 760, .68, p=(960, 700, .55))
b_arcs = lambda: prop("ba", A.bd_arcs, 960, 760, .72, p=(960, 700, .58))
b_air = lambda: prop("bi", A.bd_air, 960, 800, .68, p=(960, 760, .62))
b_full = lambda lift=0: prop("bf", lambda p: A.bd_full(p, lift), 960, 760, .68, p=(960, 700, .55))


def SURF(at, slow=1.0):
    """the two balls on the board fall together: high bounce on the tiles, low on the carpet"""
    return [*BOUNCE(at, "#{p}bs-l", 480, (330, 200), slow=slow), *BOUNCE(at, "#{p}bs-r", 480, (70,), slow=slow, sq=.6)]


def ARCRUN(at, slow=1.0):
    """the ball on the board runs along the dashed bounce paths, each lower (A.ARCS)"""
    xs = [x - A.ARCS[0][0] for x in [A.ARCS[0][0]] + [a[1] for a in A.ARCS]]
    return BOUNCE(at, "#{p}ba-k", 380, [a[2] for a in A.ARCS[1:]] + [20], xs=xs + [xs[-1] + 60], slow=slow, what="the ball bounces along, each bounce lower")


# ------------------------------------------------------------------ the end quiz: 4-6 questions about what the episode SHOWED (quiz.py)
BANK = [
    {"q": "When Pal dropped her clay ball, did it go boing, or splat?", "right": "SPLAT", "wrong": ["BOING"],
     "rev": "Splat! Clay squashes, and stays flat.", "show": "clay", "word": "SPLAT!"},
    {"q": "After a rubber ball squashes, does it spring back, or stay squashed?", "right": "SPRING BACK", "wrong": ["STAY SQUASHED"],
     "rev": "It springs back! Then the floor pushes it up.", "show": "bounce", "word": "BOING!"},
    {"q": "Where does a ball bounce higher? On a hard floor, or a soft rug?", "right": "HARD FLOOR", "wrong": ["SOFT RUG"],
     "rev": "On a hard floor! A soft rug soaks up the bounce.", "show": "surf", "word": "HARD!"},
    {"q": "What did the soft play ball need? More air, or more clay?", "right": "MORE AIR", "wrong": ["MORE CLAY"],
     "rev": "More air! A ball full of air bounces higher.", "show": "air", "word": "AIR!"},
    {"q": "What pulls a dropped ball down to the ground? Gravity, or the wind?", "right": "GRAVITY", "wrong": ["WIND"],
     "rev": "Gravity! It pulls the ball down, every time.", "show": "gravity", "word": "GRAVITY!"},
]

SHOTS = [
    # ---------------------------------------------------------------- HOOK: the clay ball over the bench on frame one, then splat
    S("gbench", (1010, 600, 1100), "Why does a ball bounce, Gizmo? I made a ball, but when I drop it, it just goes splat!", who="pal", q=True, tag="hook: why does a ball bounce?",
      cam2=(1030, 600, 1040), pcam=(1020, 600, 1500), pcam2=W((1020, 600, 1500), .96), props=[clay()], hide=["gizmo"], move={"pal": (850, 870, .42)},
      fx=[FACE(0.02, "pal", "wow"), *POINTL("w:made", "pal", 1.2), *SPLAT("w:drop", "#{p}cb", LIFT), FACE("w:splat!", "pal", "sad"), PULSE("w:splat!", "#{p}cb-flat", 1, 1.04)],
      words=[("w:splat!", "SPLAT!", .82, .26, .9, "sun", (.5, .32), .9)]),
    S("gbench", PAIR("gbench", 1150), "I'm Gizmo, and this is my helper, Pal. Today, we learn what makes a ball bounce, and we get Pal's ball game going!", tag="hook: Gizmo and Pal",
      cam2=PAIR("gbench", 1080), pcam=TWO("gbench"), pcam2=W(TWO("gbench"), .96), fx=[WAVE("w:Gizmo,"), HOP("w:Pal.", "pal"), *IDEA("w:bounce,")],
      words=[("w:Gizmo,", "GIZMO", .3, .3, .9, "pill", (.5, .32), .9), ("w:Pal.", "PAL", .74, .4, .9, "pill", (.5, .3), .8)]),
    # ---------------------------------------------------------------- MAIN INTRO (right after the hook; again as the last four shots)
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],
    # ---------------------------------------------------------------- PART 1: splat
    S("gbench", BALLS, "Pal rolled her ball from soft clay, nice and round. She lets it go. Down it falls, and splat! Now it's as flat as a pancake.", part=1, trans="iris", tag="the clay ball",
      cam2=W(BALLS, .94), pcam=PBALLS, pcam2=W(PBALLS, .95), props=[clay()], hide=["gizmo", "pal"], fx=[PULSE("w:round.", "#{p}cb-b", 1, 1.04), *SPLAT("w:Down", "#{p}cb", LIFT, 1.3), ON("w:flat", "#{p}cb-g0", ""), OFF("w:pancake.", "#{p}cb-g0")],
      words=[("w:round.", "CLAY", .3, .3, .8, "pill", (.3, .44), .8), ("w:pancake.", "FLAT!", .72, .3, .9, "sun", (.68, .32), .9)]),
    S("gbench", PC("gbench", 700), "A ball should bounce! What does a bouncy ball have, that my clay ball doesn't?", who="pal", part=1, tag="Pal: what does a bouncy ball have?",
      cam2=PC("gbench", 650), pcam=PP("gbench"), pcam2=W(PP("gbench"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "sad"), HOP("w:bounce!", "pal"), *POINTL("w:have,")],
      words=[("w:have,", "WHAT?", .82, .26, 1.0, "sun", (.5, .32), .9)]),
    S("gbench", GC("gbench", 900), "Here's a rubber ball. I'll drop it right next to yours, from just as high, and we'll watch both of them.", part=1, tag="Gizmo: a rubber ball",
      cam2=GC("gbench", 840), pcam=GP("gbench"), pcam2=W(GP("gbench"), .95), hide=["pal"], fx=[*IDEA("w:rubber"), *POINT("w:drop"), HOP("w:both")],
      words=[("w:rubber", "RUBBER", .82, .26, .9, "sun", (.5, .32), .9)]),
    S("gbench", BALLS, "Gravity pulls it down to the bench, and boing! Up it comes again, and again!", part=1, tag="the rubber ball bounces",
      cam2=W(BALLS, .94), pcam=PBALLS, pcam2=W(PBALLS, .95), props=[clay(flat=1), rub()], hide=["gizmo", "pal"], fx=[ON("w:Gravity", "#{p}rb-g0", ""), OFF("w:down", "#{p}rb-g0"), *BOUNCE("w:down", "#{p}rb", LIFT, (170, 120, 80, 40))],
      words=[("w:Gravity", "GRAVITY", .3, .3, .8, "pill", (.32, .44), .8), ("w:boing!", "BOING!", .78, .3, .9, "sun", (.7, .32), .9)]),
    S("gbench", PC("gbench", 700), "It went up! But it hit the bench just like mine did. So what was different?", who="pal", part=1, tag="Pal: what was different?",
      cam2=PC("gbench", 650), pcam=PP("gbench"), pcam2=W(PP("gbench"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), HOP("w:up!", "pal"), *ARMS("w:different?", "pal", 45, -45, .9)],
      words=[("w:different?", "WHY?", .82, .26, 1.0, "sun", (.5, .32), .9)]),
    S("gbench", GC("gbench", 900), "It happens too fast to see. So I'll play it back on my picture board, nice and slow.", part=1, tag="Gizmo: nice and slow",
      cam2=GC("gbench", 840), pcam=GP("gbench"), pcam2=W(GP("gbench"), .95), hide=["pal"], fx=[*IDEA("w:fast"), *POINT("w:board,"), HOP("w:slow.")],
      words=[("w:slow.", "SLOW!", .82, .26, .9, "sun", (.5, .32), .9)]),
    S("paper_gz", BOARD, "Here it is, slowed way down. Gravity pulls the ball to the floor. When it hits, the ball squashes a little bit.", part=1, tag="board: it squashes",
      pcam=PBOARD, props=[b_bounce()], cam2=W(BOARD, .92), fx=[ON("w:Gravity", "#{p}bb-down", "gravity's arrow"), ("to", "w:pulls", "#{p}bb-k-b", {"y": 420, "duration": 1.6, "ease": "power2.in"}, "the ball falls slowly"),
                                                                 ("to", "w:squashes", "#{p}bb-k-s", {"scaleY": .66, "scaleX": 1.3, "transformOrigin": "50% 100%", "duration": .6, "ease": "power1.out"}, "the ball squashes on the floor"), OFF("w:squashes", "#{p}bb-down")],
      words=[("w:squashes", "SQUASH!", .74, .26, .9, "sun", (.5, .3), .9)]),
    S("paper_gz", BOARD, "Then the rubber springs back to its round shape. It pushes on the floor, and the floor pushes it up! That push is the bounce.", part=1, tag="board: it springs back",
      pcam=PBOARD, props=[b_bounce()], cam2=W(BOARD, .92), fx=[HOLD("#{p}bb-k", 420), SET("#{p}bb-k-s", scaleY=.66, scaleX=1.3, transformOrigin="50% 100%"),
                                                                 ("to", "w:springs", "#{p}bb-k-s", {"scaleY": 1, "scaleX": 1, "transformOrigin": "50% 100%", "duration": .8, "ease": "back.out(2)"}, "the ball springs back round"),
                                                                 ON("w:floor:2", "#{p}bb-push", "the floor's push, arrows up"), PULSE("w:pushes:2", "#{p}bb-push", 1, 1.06),
                                                                 ("to", "w:up!", "#{p}bb-k-b", {"y": 60, "duration": 1.4, "ease": "power2.out"}, "the ball rises")],
      words=[("w:up!", "PUSH!", .74, .26, .9, "sun", (.5, .3), .9)]),
    S("paper_gz", BOARD, "Clay squashes too. But clay doesn't spring back. It stays squashed, so there's no push, and no bounce.", part=1, tag="board: clay stays squashed",
      pcam=PBOARD, props=[b_two()], cam2=W(BOARD, .92), fx=[*SPLAT("w:Clay", "#{p}bt-c", 480, 1.3), *BOUNCE("w:spring", "#{p}bt-r", 480, (330, 220, 120), slow=1.2), PULSE("w:squashed,", "#{p}bt-c-flat", 1, 1.05)],
      words=[("w:spring", "SPRING BACK", .7, .26, .7, "sun", (.6, .3), .7), ("w:squashed,", "NO BOUNCE", .3, .3, .7, "pill", (.35, .44), .7)]),
    S("gbench", GC("gbench", 900), "Rubber is stretchy, like a spring. Squash it, and it pops right back. That's what your clay ball is missing.", part=1, tag="Gizmo: rubber is stretchy",
      cam2=GC("gbench", 840), pcam=GP("gbench"), pcam2=W(GP("gbench"), .95), hide=["pal"], fx=[*WIDEARMS("w:stretchy,"), HOP("w:pops"), *IDEA("w:missing.")],
      words=[("w:stretchy,", "STRETCHY!", .82, .26, .8, "sun", (.5, .32), .8)]),
    S("gbench", PC("gbench", 700), "So a bouncy ball has to spring back! Gizmo, can I play with your rubber ball?", who="pal", part=1, tag="Pal: can I play with it?",
      cam2=PC("gbench", 650), pcam=PP("gbench"), pcam2=W(PP("gbench"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), *IDEA("w:spring", "pal"), HOP("w:play", "pal")],
      words=[("w:spring", "SPRING!", .82, .26, .9, "sun", (.5, .32), .9)]),
    S("gbench", (840, 600, 1400), "Boing, boing, boing! It bounces! Now my ball game can start. Ready, Gizmo?", who="pal", part=1, tag="Pal bounces the ball",
      cam2=(820, 620, 1300), pcam=(640, 600, 1700), pcam2=W((640, 600, 1700), .96), props=[clay(flat=1), rub(LIFT, (900, 742, .8))],
      fx=[FACE(0.02, "pal", "happy"), *BOUNCE(0.2, "#{p}rb", LIFT, (180, 160, 140, 120), sq=.75), HOP("w:bounces!", "pal", 2), WAVE("w:game", "gizmo", 2), HOP("w:Ready,", "gizmo")],
      words=[("w:bounces!", "IT BOUNCES!", .7, .24, .8, "sun", (.5, .32), .9)]),
    # ---------------------------------------------------------------- PART 2: thud
    S("glab", LABW, "In the lab, Pal bounces the ball on the hard floor. Boing! Higher than her head! But then it lands on Gizmo's fluffy rug.", part=2, trans="iris", tag="the ball on the rug",
      cam2=W(LABW, .95), pcam=PLAB, pcam2=W(PLAB, .96), props=[prop("rg", A.rug, *RUGAT, False, p=RUGAT), rub(480, LB, "lb")],
      fx=[*BOUNCE("w:bounces", "#{p}lb", 480, (420, 360, 60), xs=(0, 0, 240, 800), sq=.75), FACE("w:head!", "pal", "happy"), FACE("w:rug.", "pal", "wow"), PULSE("w:fluffy", "#{p}rg", 1, 1.03)],
      words=[("w:head!", "HIGH!", .3, .3, .9, "sun", (.3, .32), .9), ("w:rug.", "RUG", .82, .3, .8, "pill", (.7, .4), .8)]),
    S("glab", LABW, "Thud. The ball hardly bounces at all, and then it just sits there on the rug.", part=2, tag="thud",
      cam2=W(LABW, .97), pcam=PLAB, pcam2=W(PLAB, .97), props=[prop("rg", A.rug, *RUGAT, False, p=RUGAT), rub(120, (1560, 975, .62), "lb")],
      fx=[*BOUNCE(0.1, "#{p}lb", 120, (30,), sq=.6), FACE(0.05, "pal", "sad"), PULSE("w:sits", "#{p}lb-b", 1, 1.04)],
      words=[("w:Thud.", "THUD.", .82, .3, .9, "sun", (.6, .32), .9)]),
    S("glab", PC("glab", 720), "Thud? It bounced so high a moment ago! Is my ball broken?", who="pal", part=2, tag="Pal: is it broken?",
      cam2=PC("glab", 660), pcam=PP("glab"), pcam2=W(PP("glab"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "sad"), HOP("w:high", "pal"), *POINTL("w:broken?")],
      words=[("w:broken?", "BROKEN?", .82, .26, .9, "sun", (.5, .32), .9)]),
    S("glab", GC("glab", 920), "Your ball is fine. It's the rug! The rug is soft, so it squashes too, and it soaks up the bounce.", part=2, tag="Gizmo: the rug soaks it up",
      cam2=GC("glab", 860), pcam=GP("glab"), pcam2=W(GP("glab"), .95), hide=["pal"], fx=[HOP("w:fine."), *POINT("w:rug!"), *WIDEARMS("w:soaks")],
      words=[("w:soaks", "SOAKS IT UP!", .82, .26, .7, "sun", (.5, .32), .7)]),
    S("paper_gz", BOARD, "On a hard floor, only the ball squashes, and it springs back up high. On a soft carpet, the carpet squashes too, and the bounce is low.", part=2, tag="board: hard and soft",
      pcam=PBOARD, props=[b_surf()], cam2=W(BOARD, .92), fx=[*BOUNCE("w:hard", "#{p}bs-l", 480, (330, 200), slow=1.15), ON("w:high.", "#{p}bs-al", "the high bounce path"),
                                                                 *BOUNCE("w:soft", "#{p}bs-r", 480, (70,), slow=1.15, sq=.6), ON("w:low.", "#{p}bs-ar", "the low bounce path")],
      words=[("w:hard", "HARD", .3, .3, .8, "pill", (.28, .36), .8), ("w:soft", "SOFT", .72, .3, .8, "pill", (.72, .36), .8)]),
    S("glab", GC("glab", 920), "You can see it at home, too. Drop a ball on the floor, then on a rug, and watch which bounce is higher.", part=2, tag="Gizmo: see it at home",
      cam2=GC("glab", 860), pcam=GP("glab"), pcam2=W(GP("glab"), .95), hide=["pal"], fx=[HOP("w:home,"), *POINT("w:floor,"), *IDEA("w:higher.")],
      words=[("w:higher.", "HIGHER?", .82, .26, .9, "sun", (.5, .32), .9)]),
    S("glab", PC("glab", 720), "Then my game needs hard ground! The bike path outside is nice and hard!", who="pal", part=2, tag="Pal: the bike path!",
      cam2=PC("glab", 660), pcam=PP("glab"), pcam2=W(PP("glab"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), *IDEA("w:path", "pal"), HOP("w:hard!:1", "pal")],
      words=[("w:path", "THE PATH!", .82, .26, .8, "sun", (.5, .32), .8)]),
    S("gtrack", TRACKW, "Out on the path, Pal lets the ball go. Boing! A big bounce, then a smaller one, then smaller still, until it just rolls.", part=2, trans="iris", tag="each bounce lower",
      cam2=W(TRACKW, .95), pcam=PTRACK, pcam2=(1420, 640, 1900), props=[rub(380, TB, "tb")], move={"gizmo": (180, 700), "pal": (480, 720)},
      fx=[FLY(0.05, "gizmo", 420, 930, 1.4), FLY(0.2, "pal", 740, 935, 1.4), *BOUNCE("w:go.", "#{p}tb", 380, (300, 190, 110, 50, 15), xs=TX, sq=.74), ROLL("w:rolls.", "#{p}tb", 380, 1500)],
      words=[("w:big", "BIG!", .4, .24, .9, "sun", (.4, .32), .9), ("w:smaller:1", "SMALLER", .74, .38, .8, "pill", (.62, .42), .8)]),
    S("gtrack", PC("gtrack", 700), "Why does every bounce get lower? Where does the bounce go?", who="pal", part=2, tag="Pal: where does the bounce go?",
      cam2=PC("gtrack", 650), pcam=PP("gtrack"), pcam2=W(PP("gtrack"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), HOP("w:lower?", "pal"), *ARMS("w:go?", "pal", 45, -45, .9)],
      words=[("w:go?", "WHERE?", .82, .26, 1.0, "sun", (.5, .32), .9)]),
    S("paper_gz", BOARD, "Each time the ball hits, a bit of the bounce turns into the sound you hear, and a bit turns into warmth. So the next bounce is lower.", part=2, tag="board: sound and warmth",
      pcam=PBOARD, props=[b_arcs()], cam2=W(BOARD, .92), fx=[*ARCRUN(0.2, 1.25), *[ON(0.3, f"#{{p}}ba-a{k}", "") for k in range(5)], ON("w:sound", "#{p}ba-snd", "sound lines"), ON("w:warmth.", "#{p}ba-warm", "warm marks"),
                                                                 PULSE("w:lower.", "#{p}ba-a4", 1, 1.05)],
      words=[("w:sound", "SOUND", .3, .3, .8, "pill", (.3, .3), .8), ("w:warmth.", "WARMTH", .72, .3, .8, "pill", (.7, .42), .8)]),
    S("gtrack", GC("gtrack", 900), "Bounce by bounce, it gets smaller, until the ball stops. To keep playing, give it a new drop!", part=2, tag="Gizmo: a new drop",
      cam2=GC("gtrack", 840), pcam=GP("gtrack"), pcam2=W(GP("gtrack"), .95), hide=["pal"], fx=[HOP("w:stops."), *IDEA("w:new"), *POINT("w:drop!")],
      words=[("w:drop!", "A NEW DROP!", .82, .26, .7, "sun", (.5, .32), .7)]),
    S("gtrack", TRACKW, "A new drop, a new bounce! Hard path, rubber ball. This game is the best!", who="pal", part=2, tag="Pal plays on the path",
      cam2=W(TRACKW, .96), pcam=(700, 640, 2000), pcam2=W((700, 640, 2000), .97), props=[rub(300, (1000, 960, .62), "tb")],
      fx=[FACE(0.02, "pal", "happy"), *BOUNCE(0.2, "#{p}tb", 300, (250, 200, 150, 100), sq=.76), HOP("w:best!", "pal", 2), WAVE("w:game", "gizmo", 2)],
      words=[("w:best!", "THE BEST!", .62, .26, .9, "sun", (.5, .32), .9)]),
    # ---------------------------------------------------------------- PART 3: plop
    S("gyard", PAIR("gyard", 1500), "Look, Gizmo! The big play ball! It's perfect for a game of catch on the path!", who="pal", part=3, trans="iris", tag="Pal finds the play ball",
      cam2=PAIR("gyard", 1420), pcam=TWO("gyard", hmin=1800), pcam2=W(TWO("gyard", hmin=1800), .95), props=[prop("yb", lambda p: A.ball(p, "big", 110, 0, soft=1), 1250, 975, .9, p=(1250, 975, .9))],
      move={"gizmo": (200, 700), "pal": (470, 720)}, fx=[FLY(0.05, "gizmo", 520, 960, 1.6), FLY(0.2, "pal", 840, 965, 1.6), FACE("w:Look,", "pal", "happy"), *POINTL("w:ball!"), PULSE("w:perfect", "#{p}yb", 1, 1.03)],
      words=[("w:ball!", "PLAY BALL!", .78, .26, .8, "sun", (.5, .32), .8)]),
    S("gpark", PARKW, "On the hard path, Pal lets the big ball fall. Plop! It hardly bounces at all.", part=3, trans="iris", tag="plop",
      cam2=W(PARKW, .95), pcam=PPARK, pcam2=W(PPARK, .96), props=[prop("pb", lambda p: A.ball(p, "big", 110, 300, soft=1), *BIG, False, p=BIG)], hide=["gizmo"],
      fx=[*BOUNCE("w:fall.", "#{p}pb", 300, (40,), sq=.55), FACE("w:Plop!", "pal", "sad")],
      words=[("w:Plop!", "PLOP!", .74, .3, 1.0, "sun", (.6, .32), .9)]),
    S("gpark", PC("gpark", 700), "But the path is hard, and the ball is rubber! Why won't this one bounce?", who="pal", part=3, tag="Pal: why won't it bounce?",
      cam2=PC("gpark", 650), pcam=PP("gpark"), pcam2=W(PP("gpark"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "sad"), *POINTL("w:hard,"), HOP("w:bounce?", "pal")],
      words=[("w:bounce?", "WHY NOT?", .82, .26, .9, "sun", (.5, .32), .9)]),
    S("gpark", PARKW, "Gizmo gives it a squeeze. It's soft and squishy, and it sags. This ball is missing something: air!", part=3, tag="Gizmo squeezes the ball",
      cam2=W(PARKW, .96), pcam=PPARK, pcam2=W(PPARK, .97), props=[prop("pb", lambda p: A.ball(p, "big", 110, 0, soft=1), *BIG, False, p=BIG)], hide=["pal"], move={"gizmo": (930, 960)},
      fx=[*WIDEARMS("w:squeeze."), ("to", "w:squeeze.", "#{p}pb-s", {"scaleY": .8, "scaleX": 1.15, "transformOrigin": "50% 100%", "duration": .4, "yoyo": True, "repeat": 3}, "the soft ball squishes"),
          *IDEA("w:air!")],
      words=[("w:air!", "AIR!", .3, .3, 1.0, "sun", (.5, .32), .9)]),
    S("gpark", PC("gpark", 700), "Air? But I can't see any air in there!", who="pal", part=3, tag="Pal: I can't see any air",
      cam2=PC("gpark", 650), pcam=PP("gpark"), pcam2=W(PP("gpark"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), HOP("w:see", "pal")],
      words=[("w:see", "AIR?", .82, .26, 1.0, "sun", (.5, .32), .9)]),
    S("gpark", GC("gpark", 900), "You can't see air, but it fills a ball like this one, the way it fills a balloon. This ball has too little.", part=3, tag="Gizmo: too little air",
      cam2=GC("gpark", 840), pcam=GP("gpark"), pcam2=W(GP("gpark"), .95), hide=["pal"], move={"gizmo": (420, 960)}, fx=[*WIDEARMS("w:fills"), HOP("w:balloon."), *IDEA("w:little.")],
      words=[("w:little.", "TOO LITTLE!", .82, .26, .7, "sun", (.5, .32), .7)]),
    S("paper_gz", BOARD, "A ball like this is full of air. When it hits the ground, the ball and the air inside get squeezed. The squeezed air pushes out, and the ball goes round again.", part=3, tag="board: the air inside",
      pcam=PBOARD, props=[b_air()], cam2=W(BOARD, .92), fx=[ON("w:air.", "#{p}bi-g0", "a ring around the air"), OFF("w:When", "#{p}bi-g0"),
                                                                 ("to", "w:squeezed.:1", "#{p}bi-s", {"scaleY": .78, "scaleX": 1.18, "transformOrigin": "50% 100%", "duration": .7, "ease": "power1.out"}, "the ball and the air squeeze"),
                                                                 ON("w:pushes", "#{p}bi-out", "arrows push out"), ("to", "w:round", "#{p}bi-s", {"scaleY": 1, "scaleX": 1, "transformOrigin": "50% 100%", "duration": .8, "ease": "back.out(2)"}, "the ball goes round")],
      words=[("w:pushes", "PUSH OUT!", .78, .26, .8, "sun", (.5, .3), .8)]),
    S("paper_gz", BOARD, "With lots of air, a ball squashes less, pushes back harder, and bounces higher. With too little air, the bounce is low.", part=3, tag="board: full and soft",
      pcam=PBOARD, props=[b_full(400)], cam2=W(BOARD, .92), fx=[*BOUNCE("w:lots", "#{p}bf-l", 400, (330, 220, 130), slow=1.2, sq=.8), ON("w:higher.", "#{p}bf-al", "the high bounce path"), *BOUNCE("w:little", "#{p}bf-r", 400, (80,), slow=1.2, sq=.55), ON("w:low.", "#{p}bf-ar", "the low bounce path")],
      words=[("w:lots", "FULL", .3, .3, .8, "pill", (.28, .36), .8), ("w:little", "SOFT", .72, .3, .8, "pill", (.72, .36), .8)]),
    S("gpark", PARKW, "So Gizmo brings the ball pump. Push, push, push, push! The ball grows round and firm.", part=3, tag="the pump",
      cam2=W(PARKW, .96), pcam=(1380, 640, 1900), pcam2=W((1380, 640, 1900), .97), props=[prop("pb", lambda p: A.ball(p, "big", 110, 0, soft=1), *BIG, False, p=BIG), prop("pm", A.pump, *PUMPAT, False, p=PUMPAT)],
      hide=["pal"], move={"gizmo": (1700, 960)}, fx=[PUMPS("w:Push,:1", "#{p}pm", 4), OFF("w:grows", "#{p}pb-soft", "the soft ball"), ON("w:grows", "#{p}pb-full", "the ball grows round"), HOP("w:firm.", "gizmo")],
      words=[("w:Push,:1", "PUSH!", .3, .3, .9, "sun", (.3, .32), .9), ("w:firm.", "ROUND!", .66, .22, .9, "sun", (.6, .4), .9)]),
    S("gpark", PC("gpark", 700), "It feels hard now, like a drum! Can I drop it?", who="pal", part=3, tag="Pal: hard like a drum",
      cam2=PC("gpark", 650), pcam=PP("gpark"), pcam2=W(PP("gpark"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), HOP("w:drum!", "pal"), *POINTL("w:drop")],
      words=[("w:drum!", "HARD!", .82, .26, 1.0, "sun", (.5, .32), .9)]),
    S("gpark", PARKW, "Pal lets it fall again. Boing! Up it comes, nearly as high as Gizmo's screen!", part=3, tag="the full ball bounces",
      cam2=W(PARKW, .95), pcam=(1335, 640, 1900), pcam2=W((1335, 640, 1900), .96), props=[prop("pb", lambda p: A.ball(p, "big", 110, 300), *BIG, False, p=BIG)], move={"gizmo": (1650, 960), "pal": (960, 965)},
      fx=[*BOUNCE("w:fall", "#{p}pb", 300, (270, 200, 130), sq=.78), FACE("w:Boing!", "pal", "happy"), HOP("w:high", "gizmo")],
      words=[("w:Boing!", "BOING!", .3, .3, 1.0, "sun", (.3, .32), .9)]),
    S("gpark", GC("gpark", 900), "More air inside means more push, and a much bigger bounce!", part=3, tag="Gizmo: more air, more push",
      cam2=GC("gpark", 840), pcam=GP("gpark"), pcam2=W(GP("gpark"), .95), hide=["pal"], fx=[*IDEA("w:air"), *WIDEARMS("w:push,"), HOP("w:bigger")],
      words=[("w:bigger", "BIGGER!", .82, .26, .9, "sun", (.5, .32), .9)]),
    S("gpark", PAIR("gpark", 1300), "Squash, spring back, and boing! Now I know why a ball bounces. Catch, Gizmo!", who="pal", part=3, tag="Pal: now I know",
      cam2=PAIR("gpark", 1220), pcam=TWO("gpark"), pcam2=W(TWO("gpark"), .95), props=[prop("cg", lambda p: A.ball(p, "big", 110, 0), 575, 960, .5, p=(575, 960, .5))],
      fx=[HOP("w:Squash,", "pal"), *IDEA("w:know", "pal"), ("to", "w:Catch,", "#{p}cg-b", {"keyframes": [{"y": -420, "x": 0, "duration": .45, "ease": "power2.out"}, {"y": -100, "x": -300, "duration": .45, "ease": "power2.in"}]}, "Pal throws the ball to Gizmo"),
          SET("#{p}cg-b", x=330, y=-40), HOP("w:Gizmo!", "gizmo")],
      words=[("w:know", "NOW I KNOW!", .78, .2, .8, "sun", (.5, .3), .8)]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("glab", PAIR("glab", 1300), "Quiz time! What do you remember about bouncing balls?", beat="quiz", tag="quiz time", trans="iris",
          cam2=PAIR("glab", 1240), pcam=WV("glab", ["gizmo", "pal"], floor=.74, top=.42), fx=[*IDEA("w:Quiz"), HOP("w:remember", "pal")],
          words=[("w:Quiz", "QUIZ TIME!", .82, .24, .6, "sun", (.5, .3), 1.0)])]
_bank = {b["q"]: b for b in BANK}
QCAM = (960, 560, 1800); PQ = (960, 600, 1900)
for n, (question, options, correct) in enumerate(pick(EP["id"], BANK), 1):
    b = _bank[question]; last = question.rstrip("?").split()[-1] + "?"
    sh = b["show"]
    if sh == "clay":
        q = dict(props=[b_two()], fx=[("to", 0.3, "#{p}bt-c-b", {"y": -30, "duration": .8, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "the clay ball hovers"),
                                      ("to", 0.3, "#{p}bt-r-b", {"y": -30, "duration": .8, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "")])
        r = dict(props=[b_two()], fx=[*SPLAT(0.3, "#{p}bt-c", 480), *BOUNCE(0.3, "#{p}bt-r", 480, (330, 220))])
    elif sh == "bounce":
        q = dict(props=[b_bounce()], fx=[HOLD("#{p}bb-k", 420), ("to", 0.3, "#{p}bb-k-s", {"scaleY": .66, "scaleX": 1.3, "transformOrigin": "50% 100%", "duration": .8, "yoyo": True, "repeat": 5}, "the ball squashes and stays down")])
        r = dict(props=[b_bounce()], fx=[HOLD("#{p}bb-k", 420), SET("#{p}bb-k-s", scaleY=.66, scaleX=1.3, transformOrigin="50% 100%"), ("to", 0.3, "#{p}bb-k-s", {"scaleY": 1, "scaleX": 1, "transformOrigin": "50% 100%", "duration": .6, "ease": "back.out(2)"}, "it springs back"),
                                         ON(0.4, "#{p}bb-push"), ("to", 0.8, "#{p}bb-k-b", {"y": 60, "duration": 1.2, "ease": "power2.out"}, "it rises")])
    elif sh == "surf":
        q = dict(props=[b_surf()], fx=[("to", 0.3, "#{p}bs-lw", {"y": -24, "duration": .7, "yoyo": True, "repeat": 7, "ease": "sine.inOut"}, "the balls hover"), ("to", 0.3, "#{p}bs-rw", {"y": -24, "duration": .7, "yoyo": True, "repeat": 7, "ease": "sine.inOut"}, "")])
        r = dict(props=[b_surf()], fx=[*SURF(0.2), ON(0.4, "#{p}bs-al"), ON(0.4, "#{p}bs-ar")])
    elif sh == "air":
        q = dict(props=[b_full()], fx=[PULSE(0.3, "#{p}bf-r", 5, 1.04), PULSE(0.3, "#{p}bf-l", 5, 1.04)])
        r = dict(props=[b_air()], fx=[ON(0.2, "#{p}bi-g0"), ON(0.4, "#{p}bi-out"), PULSE(0.6, "#{p}bi-dots", 2, 1.04)])
    else:
        q = dict(props=[b_bounce()], fx=[("to", 0.3, "#{p}bb-k-b", {"y": -40, "duration": .8, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "the ball hovers")])
        r = dict(props=[b_bounce()], fx=[ON(0.2, "#{p}bb-down"), *BOUNCE(0.3, "#{p}bb-k", 420, (260, 140), slow=1.1)])
    QUIZ.append(S("paper_gz", QCAM, question, q=True, beat="quiz", tag=f"quiz {n}", pause=3.2, props=q["props"], cam2=W(QCAM, 1.04), pcam=PQ, pcam2=W(PQ, 1.04),
                  fx=q["fx"] + [("signs", f"w:{last}", options, correct, "wait:2.0")]))
    QUIZ.append(S("paper_gz", QCAM, b["rev"], beat="quiz", tag=f"quiz {n}: {b['right'].lower()}", props=r["props"], cam2=W(QCAM, 1.04), pcam=PQ, pcam2=W(PQ, 1.04),
                  fx=r["fx"], words=[(f"w:{b['rev'].split()[0]}", b["word"], .8, .26, .8, "sun", (.5, .3), .8)]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + Gizmo's main intro again (no like-and-subscribe on Gizmo)
    S("gpark", PAIR("gpark", 1200), "Thanks for bouncing along with us, friends! See you soon!", tag="goodbye", cam2=PAIR("gpark", 1140), pcam=TWO("gpark"), pcam2=W(TWO("gpark"), .96),
      fx=[WAVE("w:Thanks", "gizmo", 5), WAVE("w:friends!", "pal", 4), HOP("w:soon!", "pal")],
      words=[("w:See", "BYE-BYE!", .8, .26, .9, "pill", (.5, .3), .9)]),
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],
]
for _s in SHOTS:
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)     # a picture board never drifts closer
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

# Shorts: each part whole, after its own mystery shot (never the quiz)
SHORTS = [
    {"id": "gc_ep25_short1", "title": "Why Doesn't a Clay Ball Bounce? Gizmo Explains", "band": ("WHY NO", "BOUNCE?"), "thumb_text": "SPLAT!", "part": 1,
     "extra_first": [S("gbench", BALLS, "Why doesn't my clay ball bounce? Watch!", who="pal", part=1, q=True, tag="hook: why no bounce?", cam2=W(BALLS, .93), hide=["gizmo", "pal"],
                       pcam=PBALLS, pcam2=W(PBALLS, .93), props=[clay()], fx=[*SPLAT(0.6, "#{p}cb", LIFT)],
                       words=[("w:bounce?", "?", .62, .26, 1.4, "sun", (.5, .32), 1.4)])]},
    {"id": "gc_ep25_short2", "title": "Why Won't It Bounce on a Rug? Gizmo Explains", "band": ("WHY NOT", "ON A RUG?"), "thumb_text": "THUD!", "part": 2,
     "extra_first": [S("glab", LABW, "Why won't my ball bounce on this rug? Look!", who="pal", part=2, q=True, tag="hook: why not on a rug?", cam2=W(LABW, .93),
                       pcam=PLAB, pcam2=W(PLAB, .93), props=[prop("rg", A.rug, *RUGAT, False, p=RUGAT), rub(300, (1560, 975, .62), "lb")], fx=[*BOUNCE(0.5, "#{p}lb", 300, (40,), sq=.6)],
                       words=[("w:rug?", "?", .5, .26, 1.4, "sun", (.5, .32), 1.4)])]},
    {"id": "gc_ep25_short3", "title": "Why Does a Soft Ball Bounce Low? Gizmo Explains", "band": ("WHY SO", "LOW?"), "thumb_text": "PUMP IT!", "part": 3,
     "extra_first": [S("gpark", PARKW, "Why does this big ball hardly bounce? Watch!", who="pal", part=3, q=True, tag="hook: why so low?", cam2=W(PARKW, .93),
                       pcam=PPARK, pcam2=W(PPARK, .93), props=[prop("pb", lambda p: A.ball(p, "big", 110, 300, soft=1), *BIG, False, p=BIG)], hide=["gizmo"], fx=[*BOUNCE(0.5, "#{p}pb", 300, (40,), sq=.55)],
                       words=[("w:bounce?", "?", .74, .26, 1.4, "sun", (.6, .32), 1.4)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "gc_ep25": {"place": "gtrack", "cam": (1200, 690, 1300), "actors": [],
                "props": [(lambda p: A.ball(p, "rubber", 100, 0), 1300, 960, 1.6)],
                "words": [("BOING!", 900, 230, 190, "sun")]},
    "gc_ep25_short1": {"place": "gbench", "cam": (1250, 720, 900), "actors": [],
                       "props": [(lambda p: A.ball(p, "clay", 100, 0, flat=1), 1250, 760, 1.3)],
                       "words": [("SPLAT!", 540, 1640, 180, "sun")]},
    "gc_ep25_short2": {"place": "glab", "cam": (1500, 760, 1100), "actors": [],
                       "props": [(A.rug, 1500, 980, 1.1), (lambda p: A.ball(p, "rubber", 100, 0), 1500, 985, 1.1)],
                       "words": [("THUD!", 540, 1640, 190, "sun")]},
    "gc_ep25_short3": {"place": "gpark", "cam": (1330, 760, 1300), "actors": [],
                       "props": [(lambda p: A.ball(p, "big", 110, 0, soft=1), 1200, 990, 1.3), (A.pump, 1560, 990, .9)],
                       "words": [("PUMP IT!", 540, 1640, 170, "sun")]},
}
