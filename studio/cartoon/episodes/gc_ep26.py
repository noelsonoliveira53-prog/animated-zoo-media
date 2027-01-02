"""gc_ep26: "How Does a Seesaw Lift Things?" - Gizmo Explains cartoon explainer (daily run Dec 19 2026, session_014CFVfXbSdzgypjZ9J64Rjf).
Told by FLOW (docs/CARTOON_RUN.md "FLOW"; owner Dec 14 2026 9:55 PM: "Do the same for gizmo explains channel"): one story without stopping, no
answer signs and no thinking pauses inside it, Gizmo and his little helper robot Pal talking to each other, ONE quiz of 2-3 questions drawn by
quiz.pick at the end, then the goodbye and Gizmo's main intro.

The story: Pal wants to ride the park seesaw with Gizmo, but Gizmo's end stays down and Pal stays up high. Part 1 (too heavy): a seesaw is a lever,
a long board that turns on one point in the middle; push one end down and the other end goes up; levers help lift heavy things; but metal Gizmo
is much heavier than little Pal, so his end stays down. Part 2 (where you sit): on Gizmo's bench, a ruler on a little block is a small seesaw;
Pal's little block near the middle cannot lift the box of crayons, slid out to the far end it can; the farther from the middle you push, the
more a lever can lift (one child lifts two by sitting twice as far out); so the heavier one sits close to the middle; back at the park, Gizmo
slides in, Pal sits far out, and up and down they go. Part 3 (the long way): Pal goes down a long way while Gizmo goes up only a little: the
lever makes the push smaller, but the far end has to move a longer way; a longer lever needs even less push (Pal's one block lifts two boxes
with a long stick in the yard); at home: a ruler, a pencil and a box of crayons; callback: the seesaw ride. Problems of three kinds: too heavy
(weight), the wrong place to sit (where), the long way down (distance). Nobody is in danger; what a child could copy is a ruler, a pencil and a
box of crayons on a table, and riding a seesaw sitting down, holding the handles.

FACTS, read at the source on Dec 19 2026 about 10:40 PM ET (seven pages read in this session by the page reader, all loaded; it served stored copies
of the Scientific American page and the UAF page; quotes copied from the page text, each under 125 characters):
 [SB1] Science Buddies, "The See-Saw as a Simple Machine" (La Ne Powers; sciencebuddies.org/.../Phys_p014/physics/see-saw-simple-machine):
       "A lever is a straight rod or board that pivots on a stationary point called a pivot point or a fulcrum."
       "A see-saw, a shovel, and a wheelbarrow are all examples of levers."   "Levers are often used to lift heavy loads."
       "With a mass on one end of the see-saw, push down on the other end."
 [SB6] Science Buddies lesson plan, "Lifting with a Lever" (Ben Finio, PhD): "A lever consists of a beam attached to a pivot (called the fulcrum)."
       "A seesaw at the playground is a simple example of a lever."   "One of the children can lift the other two children on the seesaw by
       sitting twice as far away from the fulcrum"   "Two people weigh twice as much as the single person but they are twice as close to the
       fulcrum"   "the distance over which you must exert this force increases"   "By pushing down on the far end of the ruler, you can lift
       the box of crayons."
 [SB3] Science Buddies, "Give It a Lift with a Lever" (Teisha Rowland, PhD) / [SA] Scientific American "Heavy Lifting with a Lever" (stored copy):
       "Between the two ends of the beam is the fulcrum, or pivot point, which is the point at which the beam can balance"
       "Seesaws and scissors belong to a certain class of levers, called class 1."   "the greater the distance between the effort force and the fulcrum"
 [IL]  Illinois Physics Van Q&A "Levers": "A lever is a rigid bar that can turn around a pivot point, called a fulcrum."   "Consider a see-saw, two
       kids on either side of a board."   "The fulcrum is the thing in the middle that holds it up."   "Using a lever makes it easier to move a
       load and so you use less effort."   "you need to pull a lever or a rope longer with same proportionality."
 [KD]  Kids Discover Online, "Levers" (intro only, the rest needs a log-in): "The stick is propped up on a small object called the fulcrum."
       "the closer the load is to the fulcrum, the less effort you will need to lift it."
 [UAF] University of Alaska Fairbanks physics page "The Physics of a Seesaw" (stored copy): "A seesaw is a great example of a lever."
       "The longer the lever, the less force one needs to lift a heavy object."
 Said as: a seesaw is a lever [SB1, SB6, UAF]; a lever is a long board that turns on one point, called the fulcrum; on a seesaw it is in the middle
 [SB1, IL]; push one end down and the other end goes up [SB1, KD]; levers help lift heavy things, with less push [SB1, IL]; the farther from the
 turning point you push, the more you can lift [SB3, SA, SB6]; one child can lift two by sitting twice as far from the middle [SB6]; so the heavier
 one sits closer to the middle [SB6, KD]; the lever makes the push smaller, but the far end has to move a longer way [SB6, IL]; the longer the
 lever, the less push you need [UAF]; a ruler on a pencil lifts a box of crayons when you push down on the far end [SB6].
 Read but NOT said: "class 1", "mechanical advantage", "effort" and "load" by name, shovels, wheelbarrows, scissors, the balance sum.
 Not facts, said as what happens in THIS story: Gizmo is metal and heavier than Pal, the park, the crayon boxes, Pal's pink block, the angles.
 IMPROVE kept (Dec 10-18): board props at about 60% of the board view's height; words at fy .2-.3, never top-left (the mark) or below .8; close
 cameras 1.22-1.3 x wider so a word fits beside the head; 9:16 words at .3 or lower in the view; GP(place) for every Gizmo 9:16 camera; a cue on a
 repeated word carries its number; the hook's promise whole on frame one; a thing that must appear later starts hidden and comes ON; words never
 touch in pairs (gc_ep25); a wide shot keeps both robots whole inside the frame.
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2
import art_gizmo as G
import art_gc_ep03 as A3      # gpark
import art_gc_ep07 as A7      # gkitchen
import art_gc_ep09 as A9      # gyard
import art_gc_ep23 as A23     # Pal
import art_gc_ep26 as A       # this story's props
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
SRC = ("Where the facts come from: Science Buddies (The See-Saw as a Simple Machine; Lifting with a Lever; Give It a Lift with a Lever), "
       "University of Illinois Physics Van Q&A (Levers), Kids Discover (Levers), University of Alaska Fairbanks physics (The Physics of a Seesaw).")
EP = {"id": "gc_ep26", "nest": True, "beat": True, "voice": "am_michael", "speed": 0.85, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0, "wm": "brand/gizmo",
      "cast": {"gizmo": {"voice": "am_michael", "speed": 0.85}, "pal": {"voice": "af_sarah", "speed": .84, "pitch": 3, "formant": 1.1, "gain": .9}},
      "title": "How Does a Seesaw Lift Things? Gizmo Explains", "thumb_text": "UP!", "series": "Gizmo Explains",
      "description": ("How does a seesaw lift things? Gizmo the robot and his little helper Pal want to ride the park seesaw, but Gizmo's end stays "
                      "down and Pal stays up high. A gentle science story for ages 4-8, with a little quiz at the end.\n"
                      "Kids see that a seesaw is a lever: a long board that turns on one point in the middle, called the fulcrum; that pushing one "
                      "end down lifts the other end; that the farther from the middle you push, the more a lever can lift, so the heavier rider sits "
                      "closer to the middle; that the far end moves a longer way than the near end; and that a longer lever needs an even smaller "
                      "push. They can make a little lever at home with a ruler, a pencil and a box of crayons.\n\n"
                      + BOILER + "\n\n" + SRC),
      "tags": ["how does a seesaw work", "seesaw science for kids", "lever for kids", "simple machines for kids", "what is a fulcrum",
               "lever and fulcrum", "physics for kids", "science for kids", "Gizmo Explains", "Gizmo the robot", "kindergarten science",
               "preschool science", "ruler lever experiment"]}

# ------------------------------------------------------------------ stages (Gizmo and Pal; Pal is the smaller robot)
GZ = lambda x, y, s=.6: ("gizmo", "gizmo", x, y, s)
PL = lambda x, y, s=.42: ("pal", "pal", x, y, s)
SSX, SSY = 960, 1000                                  # the seesaw's foot in gpark
TMAX = round(A.SS_MAX, 2)                             # one end on the grass


def RIDE(x_r, deg):
    dx, dy = A.seat_at(x_r, deg); return (SSX + dx, SSY + dy)


GIN = -260                                            # Gizmo's seat after he slides in close to the middle (part 2)
STAGES = {"gpark": [GZ(*RIDE(-A.SS_SEAT, -TMAX)), PL(*RIDE(A.SS_SEAT, -TMAX))],     # the hook: Gizmo down, Pal up high
          "gbench": [GZ(380, 860), PL(700, 870)],
          "glab": [GZ(480, 900, .62), PL(860, 905, .44)],
          "gyard": [GZ(260, 960), PL(560, 965)],
          "gkitchen": [GZ(300, 900, .5)],                 # never in the picture (hidden in every gkitchen shot)
          "gmeadow": [GZ(700, 960), PL(1020, 965)],
          "paper_gz": [], **GZ_INTRO_STAGES}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
GP = lambda place, **k: WV(place, ["gizmo"], **{"floor": .72, "top": .42, **k})
PP = lambda place, **k: WV(place, ["pal"], **{"floor": .72, "top": .46, **k})
TWO = lambda place, **k: WV(place, ["gizmo", "pal"], **{"floor": .68, "top": .38, **k})
GC = lambda place, w=900, dx=0, dy=0, stage=None: C(place, "gizmo", "all", round(w * 1.22), dx, dy, stage)
PC = lambda place, w=700, dx=0, dy=0, stage=None: C(place, "pal", "all", round(w * 1.3), dx, dy, stage)
PAIR = lambda place, w=1100: (round((P(place, "gizmo", "all")[0] + P(place, "pal", "all")[0]) / 2), round((P(place, "gizmo", "all")[1] + P(place, "pal", "all")[1]) / 2) - 20, w)


def ST(g=None, p=None):
    """a gpark stage with Gizmo and Pal at these feet positions (for cameras)"""
    return [GZ(*(g or STAGES["gpark"][0][2:4])), PL(*(p or STAGES["gpark"][1][2:4]))]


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


# ------------------------------------------------------------------ the seesaw: the board turns, the riders go with it
PIV = f"0 {-A.SS_H}"


def BOARD0(deg, sel="#{p}ss-bd", piv=PIV): return SET(sel, rotation=deg, svgOrigin=piv)


def TILT(at, d1, dur=.9, riders=None, ease="sine.inOut", what="the seesaw tips"):
    """the board turns to d1 degrees (clockwise = the right end goes down); each rider {who: x_r} goes with its seat"""
    out = [("to", at, "#{p}ss-bd", {"rotation": d1, "svgOrigin": PIV, "duration": dur, "ease": ease}, what)]
    for who, xr in (riders or {}).items():
        x, y = RIDE(xr, d1); out.append(("to", at, "#{p}%s_w" % who, {"x": x, "y": y, "duration": dur, "ease": ease}, ""))
    return out


def SWAY(at, degs, dur=1.0, riders=None, what="up and down they go"):
    """the board rocks through these angles, the riders with it"""
    out = [("to", at, "#{p}ss-bd", {"keyframes": [{"rotation": d, "svgOrigin": PIV, "duration": dur, "ease": "sine.inOut"} for d in degs]}, what)]
    for who, xr in (riders or {}).items():
        out.append(("to", at, "#{p}%s_w" % who, {"keyframes": [dict(zip(("x", "y"), RIDE(xr, d)), duration=dur, ease="sine.inOut") for d in degs]}, ""))
    return out


def SEESAW(): return prop("ss", A.seesaw, SSX, SSY, 1, False, p=(SSX, SSY, 1))


def ON_SEESAW(g=None, p=None, deg=-TMAX):
    """`move` for riders sitting at these seats with the board at deg"""
    m = {}
    if g is not None: m["gizmo"] = RIDE(g, deg)
    if p is not None: m["pal"] = RIDE(p, deg)
    return m


# ------------------------------------------------------------------ the small levers
LVT = round(A.lever_tilt(420, 70), 2)              # the bench ruler: box end down at -LVT, far end down at +LVT
BENCH = (1290, 742)                                # the bench top (y), the block under the ruler
LEV = lambda: prop("lv", lambda p: A.lever(p, 420, 70, box_x=-200, blk_x=90), *BENCH, 1, False, p=(*BENCH, 1))
LONGT = round(A.lever_tilt(640, 70), 2)
YARD = (1260, 975)
LONG = lambda: prop("lg", lambda p: A.lever(p, 640, 70, box_x=-300, blk_x=600, boxes=2), *YARD, 1, False, p=(*YARD, 1))
PENT = round(A.lever_tilt(420, 32, True), 2)
KIT = (980, 745)
PEN = lambda: prop("pn", lambda p: A.lever(p, 420, 32, pencil=True, box_x=-300), *KIT, 1, False, p=(*KIT, 1))


def RTILT(at, sel, piv, d1, dur=.9, what="the ruler tips"): return ("to", at, sel, {"rotation": d1, "svgOrigin": piv, "duration": dur, "ease": "back.out(1.4)"}, what)


# ------------------------------------------------------------------ cameras
WIDE = (960, 690, 1750); PWIDE = (960, 620, 2880)                      # the whole seesaw, both riders
BENCHW = (1100, 600, 1500); PBENCHW = (1240, 560, 1500)
LVCAM = (1300, 610, 1000); PLV = (1300, 560, 1650)
YARDW = (1160, 700, 1700); PYARD = (1350, 680, 2400)
KITC = (980, 600, 1100); PKIT = (980, 520, 1650)
BOARD = (960, 540, 1500); PBOARD = (960, 470, 1700)
b_lever = lambda: prop("bl", A.bd_lever, 960, 760, .72, p=(960, 700, .58))
b_two = lambda: prop("bt", A.bd_two, 960, 760, .66, p=(960, 720, .55))
b_trade = lambda: prop("br", A.bd_trade, 1000, 760, .66, p=(1000, 720, .52))
BPIV = f"0 {-A.BD_H}"; TPIV = f"{A.TR_P} {-A.BD_H}"

# camera on one rider of the seesaw at a known seat and angle
def RC(who, xr, deg, w):
    x, y = RIDE(xr, deg); s = .6 if who == "gizmo" else .42
    return (x, round(y - 330 * s), round(w * (1.22 if who == "gizmo" else 1.3)))
def RV(who, xr, deg, h=1500):
    x, y = RIDE(xr, deg); return (x, round(y - 330 * (.6 if who == "gizmo" else .42) - h * .02), h)


# ------------------------------------------------------------------ the end quiz: 4-6 questions about what the episode SHOWED (quiz.py)
BANK = [
    {"q": "On a seesaw, what does the long board turn on? A point in the middle, or a wheel?", "right": "THE MIDDLE", "wrong": ["A WHEEL"],
     "rev": "A point in the middle! It's called the fulcrum.", "show": "lever", "word": "FULCRUM!"},
    {"q": "When you push one end of a seesaw down, what does the other end do?", "right": "GOES UP", "wrong": ["GOES DOWN"],
     "rev": "It goes up! Push down here, lift up there.", "show": "push", "word": "UP!"},
    {"q": "Where did Pal's little block lift the crayons? Near the middle, or at the far end?", "right": "FAR END", "wrong": ["NEAR MIDDLE"],
     "rev": "At the far end! Far out lifts more.", "show": "block", "word": "FAR OUT!"},
    {"q": "Who sat closer to the middle, so the seesaw could go up and down? Gizmo, or Pal?", "right": "GIZMO", "wrong": ["PAL"],
     "rev": "Gizmo! The heavier one sits closer to the middle.", "show": "two", "word": "CLOSE IN!"},
    {"q": "Which lever needs a smaller push? A long one, or a short one?", "right": "LONG", "wrong": ["SHORT"],
     "rev": "A long one! The longer the lever, the smaller the push.", "show": "long", "word": "LONG!"},
]

R = A.SS_SEAT
SHOTS = [
    # ---------------------------------------------------------------- HOOK: Pal up high on frame one, Gizmo down on the grass
    S("gpark", WIDE, "Gizmo, how does a seesaw lift things? Why can't it lift you? My end just stays way up here!", who="pal", q=True, tag="hook: how does a seesaw lift?",
      cam2=W(WIDE, .96), pcam=PWIDE, pcam2=W(PWIDE, .97), props=[SEESAW()], fx=[BOARD0(-TMAX), FACE(0.02, "pal", "wow"), *POINTL("w:lift:2", "pal", 1.2),
                                                                                ("to", "w:way", "#{p}pal", {"y": "-=26", "duration": .18, "yoyo": True, "repeat": 3}, "Pal wiggles on her seat"), FACE("w:here!", "pal", "sad")],
      words=[("w:here!", "UP HIGH?", .74, .22, .7, "sun", (.5, .32), .8)]),
    S("gpark", (960, 640, 1500), "I'm Gizmo, and this is my helper, Pal. Today, we learn how a seesaw lifts things, and we get this one going up and down!", tag="hook: Gizmo and Pal",
      cam2=(960, 650, 1420), pcam=PWIDE, pcam2=W(PWIDE, .96), props=[SEESAW()], fx=[BOARD0(-TMAX), WAVE("w:Gizmo,"), HOP("w:Pal.", "pal"), *IDEA("w:lifts")],
      words=[("w:Gizmo,", "GIZMO", .3, .3, .9, "pill", (.3, .36), .9), ("w:Pal.", "PAL", .8, .5, .9, "pill", (.7, .36), .8)]),
    # ---------------------------------------------------------------- MAIN INTRO (right after the hook; again as the last four shots)
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],
    # ---------------------------------------------------------------- PART 1: too heavy
    S("gpark", WIDE, "Gizmo hops off. Without him, Pal's end comes gently down to the grass, and Gizmo's empty seat goes up.", part=1, trans="iris", tag="Gizmo hops off",
      cam2=W(WIDE, .96), pcam=PWIDE, pcam2=W(PWIDE, .97), props=[SEESAW()], move=ON_SEESAW(-R, R),
      fx=[BOARD0(-TMAX), FLY("w:hops", "gizmo", -320, 965, 1.0), *TILT("w:gently", TMAX, 1.6, {"pal": R}, what="Pal's end comes down"), FACE("w:up.", "pal", "happy")],
      words=[("w:up.", "UP!", .26, .3, .9, "sun", (.3, .32), .9), ("w:down,", "DOWN", .62, .3, .8, "pill", (.72, .44), .8)]),
    S("gpark", RC("pal", R, TMAX, 720), "Now my end went down! What makes a seesaw tip, like that?", who="pal", part=1, tag="Pal: what makes it tip?",
      cam2=RC("pal", R, TMAX, 660), pcam=RV("pal", R, TMAX), pcam2=W(RV("pal", R, TMAX), .95), props=[SEESAW()], move=ON_SEESAW(None, R, TMAX), hide=["gizmo"],
      fx=[BOARD0(TMAX), FACE(0.02, "pal", "wow"), HOP("w:down!", "pal"), *ARMS("w:tip,", "pal", 45, -45, .9)],
      words=[("w:tip,", "TIP?", .8, .26, 1.0, "sun", (.5, .32), .9)]),
    S("gpark", (960, 760, 1000), "A seesaw is a long board, resting on one point in the middle. The whole board turns on that point.", part=1, tag="the turning point",
      cam2=(960, 760, 940), pcam=(960, 760, 1500), pcam2=W((960, 760, 1500), .95), props=[SEESAW()], move={**ON_SEESAW(None, R, TMAX), "gizmo": (180, 965)},
      fx=[BOARD0(TMAX), ON("w:point", "#{p}ss-g0", "a ring around the turning point"), PULSE("w:middle.", "#{p}ss-g0", 1, 1.08), *TILT("w:turns", 0, 1.2, {"pal": R}, what="the board turns a little"),
          *TILT("w:point.", TMAX, 1.0, {"pal": R}), OFF("w:point.", "#{p}ss-g0")],
      words=[("w:middle.", "THE MIDDLE", .3, .3, .7, "pill", (.5, .36), .7)]),
    S("paper_gz", BOARD, "That makes a seesaw a lever. A lever is a long board that turns on one point, called the fulcrum.", part=1, tag="board: a lever",
      pcam=PBOARD, props=[b_lever()], cam2=W(BOARD, .92), fx=[BOARD0(-12, "#{p}bl-bd", BPIV), ("to", "w:lever.", "#{p}bl-bd", {"rotation": 12, "svgOrigin": BPIV, "duration": 1.6, "ease": "sine.inOut"}, "the board turns"),
                                                                 ON("w:point,", "#{p}bl-g0", "a ring around the turning point"), PULSE("w:fulcrum.", "#{p}bl-g0", 1, 1.08)],
      words=[("w:lever.", "LEVER", .3, .3, .8, "pill", (.3, .36), .8), ("w:fulcrum.", "FULCRUM", .72, .3, .8, "sun", (.7, .44), .8)]),
    S("paper_gz", BOARD, "Push one end down, and the other end goes up. Push down here, lift up there!", part=1, tag="board: push down, lift up",
      pcam=PBOARD, props=[b_lever()], cam2=W(BOARD, .92), fx=[BOARD0(-12, "#{p}bl-bd", BPIV), ON("w:Push:1", "#{p}bl-dn", "the push, an arrow down"),
                                                                 ("to", "w:down,", "#{p}bl-bd", {"rotation": 12, "svgOrigin": BPIV, "duration": 1.0, "ease": "power2.inOut"}, "the right end goes down"),
                                                                 ON("w:up.", "#{p}bl-up", "the other end goes up"), PULSE("w:there!", "#{p}bl-up", 1, 1.06)],
      words=[("w:down,", "DOWN", .72, .3, .8, "pill", (.7, .36), .8), ("w:up.", "UP!", .3, .3, .9, "sun", (.3, .44), .9)]),
    S("gpark", WIDE, "Pal hops off too, and Gizmo presses his end down. Down goes his end, and up goes Pal's!", part=1, tag="Gizmo presses his end",
      cam2=W(WIDE, .96), pcam=(945, 590, 2950), pcam2=W((945, 590, 2950), .99), props=[SEESAW()], move={"pal": RIDE(R, TMAX), "gizmo": (330, 965)},
      fx=[BOARD0(TMAX), FLY("w:hops", "pal", 1640, 965, .8), *WIDEARMS("w:presses", "gizmo", 1.6), *TILT("w:Down", -TMAX, 1.0, what="Gizmo's end goes down"), HOP("w:Pal's!", "pal")],
      words=[("w:Pal's!", "UP!", .82, .3, .9, "sun", (.7, .36), .9)]),
    S("gpark", PC("gpark", 700, stage=ST(p=(1640, 965))), "Push down here, and it lifts up over there! So a seesaw is a lifting machine!", who="pal", part=1, tag="Pal: a lifting machine",
      cam2=PC("gpark", 650, stage=ST(p=(1640, 965))), pcam=(1620, 690, 1500), pcam2=W((1620, 690, 1500), .95), props=[SEESAW()], move={"pal": (1640, 965), "gizmo": (330, 965)}, hide=["gizmo"],
      fx=[BOARD0(-TMAX), FACE(0.02, "pal", "happy"), *POINTL("w:lifts"), HOP("w:machine!", "pal", 2)],
      words=[("w:machine!", "LIFTING!", .74, .26, .9, "sun", (.5, .32), .9)]),
    S("gpark", GC("gpark", 900, stage=ST(g=(150, 965))), "It is! Levers help us lift heavy things, with a smaller push. A seesaw lifts whoever sits on the other end.", part=1, tag="Gizmo: levers lift",
      cam2=GC("gpark", 840, stage=ST(g=(150, 965))), pcam=(210, 660, 1500), pcam2=W((210, 660, 1500), .95), props=[SEESAW()], move={"pal": (1640, 965), "gizmo": (150, 965)}, hide=["pal"],
      fx=[BOARD0(-TMAX), HOP("w:is!"), *IDEA("w:heavy"), *POINT("w:other")],
      words=[("w:heavy", "HEAVY THINGS", .8, .26, .7, "sun", (.5, .32), .7)]),
    S("gpark", WIDE, "So Pal sits on her end, and Gizmo sits on his. Bump! Down goes Gizmo, and up goes Pal, again.", part=1, tag="they sit: bump",
      cam2=W(WIDE, .96), pcam=(945, 590, 2950), pcam2=W((945, 590, 2950), .99), props=[SEESAW()], move={"pal": (1640, 965), "gizmo": (330, 965)},
      fx=[BOARD0(-TMAX), *TILT(0.2, TMAX, .9, what="Pal pulls her end down"), FLY("w:sits:1", "pal", *RIDE(R, TMAX), .8), FLY("w:Gizmo", "gizmo", *RIDE(-R, TMAX), .8),
          *TILT("w:Bump!", -TMAX, .5, {"gizmo": -R, "pal": R}, ease="power2.in", what="bump: Gizmo's end goes down"), FACE("w:again.", "pal", "sad")],
      words=[("w:Bump!", "BUMP!", .3, .3, .9, "sun", (.3, .36), .9)]),
    S("gpark", RC("pal", R, -TMAX, 720), "I'm pushing down as hard as I can, but you won't go up!", who="pal", part=1, tag="Pal: you won't go up",
      cam2=RC("pal", R, -TMAX, 660), pcam=RV("pal", R, -TMAX), pcam2=W(RV("pal", R, -TMAX), .95), props=[SEESAW()], move=ON_SEESAW(-R, R), hide=["gizmo"],
      fx=[BOARD0(-TMAX), FACE(0.02, "pal", "sad"), ("to", "w:pushing", "#{p}pal", {"y": "-=24", "duration": .2, "yoyo": True, "repeat": 5}, "Pal bounces on her seat"), *ARMS("w:up!", "pal", 45, -45, .9)],
      words=[("w:up!", "WON'T GO!", .3, .3, .8, "sun", (.5, .32), .8)]),
    S("gpark", RC("gizmo", -R, -TMAX, 900), "That's because I'm made of metal. I'm much heavier than you, Pal, so my end pushes down harder.", part=1, tag="Gizmo: I'm heavier",
      cam2=RC("gizmo", -R, -TMAX, 840), pcam=RV("gizmo", -R, -TMAX, 1600), pcam2=W(RV("gizmo", -R, -TMAX, 1600), .95), props=[SEESAW()], move=ON_SEESAW(-R, R), hide=["pal"],
      fx=[BOARD0(-TMAX), *IDEA("w:metal."), *WIDEARMS("w:heavier"), HOP("w:harder.")],
      words=[("w:heavier", "HEAVY!", .8, .26, .9, "sun", (.5, .32), .9)]),
    S("gpark", (960, 640, 1500), "Then how can a little robot like me lift a big robot like you?", who="pal", part=1, tag="Pal: how can little lift big?",
      cam2=(960, 650, 1420), pcam=PWIDE, pcam2=W(PWIDE, .96), props=[SEESAW()], move=ON_SEESAW(-R, R), fx=[BOARD0(-TMAX), FACE(0.02, "pal", "wow"), *POINTL("w:you?")],
      words=[("w:little", "LITTLE", .6, .22, .8, "pill", (.6, .32), .8), ("w:big", "BIG?", .3, .3, .9, "sun", (.25, .38), .9)]),
    S("gpark", RC("gizmo", -R, -TMAX, 900), "A little seesaw on my work bench can show us how. Come on, Pal!", part=1, tag="Gizmo: my work bench",
      cam2=RC("gizmo", -R, -TMAX, 840), pcam=RV("gizmo", -R, -TMAX, 1600), pcam2=W(RV("gizmo", -R, -TMAX, 1600), .95), props=[SEESAW()], move=ON_SEESAW(-R, R), hide=["pal"],
      fx=[BOARD0(-TMAX), *IDEA("w:little"), *POINT("w:bench"), HOP("w:Pal!")],
      words=[("w:bench", "A LITTLE SEESAW", .8, .26, .6, "sun", (.5, .32), .6)]),
    # ---------------------------------------------------------------- PART 2: where you sit
    S("gbench", BENCHW, "On the bench, Gizmo lays a ruler across a little block. On one end, he sets a box of crayons. A tiny seesaw!", part=2, trans="iris", tag="the ruler seesaw",
      cam2=W(BENCHW, .95), pcam=PBENCHW, pcam2=W(PBENCHW, .96), props=[LEV()], move={"gizmo": (560, 860)}, hide=["pal"], fx=[BOARD0(-LVT, "#{p}lv-bd", "0 -70"), OFF(0.01, "#{p}lv-blk"), *POINT("w:ruler"), PULSE("w:crayons.", "#{p}lv-bd", 1, 1.02), HOP("w:seesaw!", "gizmo")],
      words=[("w:seesaw!", "TINY SEESAW!", .78, .26, .7, "sun", (.5, .32), .7)]),
    S("gbench", PC("gbench", 700), "This little pink block can be me! I'll put it near the middle.", who="pal", part=2, tag="Pal: the block is me",
      cam2=PC("gbench", 650), pcam=PP("gbench"), pcam2=W(PP("gbench"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), *POINTL("w:block"), HOP("w:me!", "pal")],
      words=[("w:me!", "ME!", .82, .26, 1.0, "sun", (.5, .32), .9)]),
    S("gbench", LVCAM, "Pal sets her block down, close to the middle. The ruler wobbles, but the box of crayons stays down.", part=2, tag="the block near the middle",
      cam2=W(LVCAM, .95), pcam=PLV, pcam2=W(PLV, .96), props=[LEV()], hide=["gizmo", "pal"],
      fx=[BOARD0(-LVT, "#{p}lv-bd", "0 -70"), SET("#{p}lv-blk", opacity=0, y=-60), ("to", "w:down,", "#{p}lv-blk", {"opacity": 1, "y": 0, "duration": .5, "ease": "power2.out"}, "the block comes down near the middle"),
          ("to", "w:wobbles,", "#{p}lv-bd", {"keyframes": [{"rotation": -LVT + 2, "svgOrigin": "0 -70", "duration": .25}, {"rotation": -LVT, "svgOrigin": "0 -70", "duration": .25}] * 2}, "the ruler wobbles")],
      words=[("w:middle.", "NEAR THE MIDDLE", .3, .3, .6, "pill", (.5, .32), .6), ("w:stays", "STAYS DOWN", .72, .3, .7, "sun", (.6, .46), .7)]),
    S("gbench", PC("gbench", 700), "My block is too little! It can't lift that box.", who="pal", part=2, tag="Pal: too little",
      cam2=PC("gbench", 650), pcam=PP("gbench"), pcam2=W(PP("gbench"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "sad"), *ARMS("w:little!", "pal", 45, -45, .9)],
      words=[("w:little!", "TOO LITTLE?", .82, .26, .8, "sun", (.5, .32), .8)]),
    S("gbench", GC("gbench", 900), "Same block, new spot. Slide it out, far from the middle, all the way to the end.", part=2, tag="Gizmo: slide it out",
      cam2=GC("gbench", 840), pcam=GP("gbench"), pcam2=W(GP("gbench"), .95), hide=["pal"], fx=[*IDEA("w:spot."), *POINT("w:Slide"), HOP("w:end.")],
      words=[("w:end.", "FAR OUT!", .82, .26, .9, "sun", (.5, .32), .9)]),
    S("gbench", LVCAM, "Pal slides her block along the ruler. Farther, and farther. Then the ruler tips, and up goes the box of crayons!", part=2, tag="the block at the end",
      cam2=W(LVCAM, .95), pcam=PLV, pcam2=W(PLV, .96), props=[LEV()], hide=["gizmo", "pal"],
      fx=[BOARD0(-LVT, "#{p}lv-bd", "0 -70"), ("to", "w:slides", "#{p}lv-blk", {"x": 300, "duration": 3.0, "ease": "power1.inOut"}, "the block slides out to the end"),
          RTILT("w:tips,", "#{p}lv-bd", "0 -70", LVT), PULSE("w:crayons!", "#{p}lv-bd", 1, 1.02)],
      words=[("w:Farther,", "FARTHER", .78, .38, .7, "pill", (.7, .5), .7), ("w:up", "UP!", .5, .24, 1.0, "sun", (.5, .36), 1.0)]),
    S("gbench", PC("gbench", 700), "The same little block, and now it lifts! Why does the end work better?", who="pal", part=2, tag="Pal: why the end?",
      cam2=PC("gbench", 650), pcam=PP("gbench"), pcam2=W(PP("gbench"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), HOP("w:lifts!", "pal", 2), *POINTL("w:end")],
      words=[("w:better?", "WHY?", .82, .26, 1.0, "sun", (.5, .32), .9)]),
    S("paper_gz", BOARD, "The farther from the middle you push, the more a lever can lift. One child can lift two, by sitting twice as far from the middle.", part=2, tag="board: one lifts two",
      pcam=PBOARD, props=[b_two()], cam2=W(BOARD, .92), fx=[BOARD0(6, "#{p}bt-bd", BPIV), ("to", "w:lift.", "#{p}bt-bd", {"rotation": 0, "svgOrigin": BPIV, "duration": 1.2, "ease": "back.out(1.6)"}, "the board comes level"),
                                                                 ON("w:two,", "#{p}bt-m1", "the short distance"), ON("w:twice", "#{p}bt-m2", "the long distance, twice as far")],
      words=[("w:two,", "TWO", .3, .3, .8, "pill", (.3, .36), .8), ("w:twice", "TWICE AS FAR", .7, .3, .7, "sun", (.66, .44), .7)]),
    S("gbench", GC("gbench", 900), "So on a seesaw, the heavy one sits close to the middle, and the light one sits far out.", part=2, tag="Gizmo: heavy in, light out",
      cam2=GC("gbench", 840), pcam=GP("gbench"), pcam2=W(GP("gbench"), .95), hide=["pal"], fx=[*IDEA("w:heavy"), *WIDEARMS("w:far"), HOP("w:out.")],
      words=[("w:heavy", "HEAVY: IN", .8, .26, .8, "pill", (.5, .32), .8), ("w:far", "LIGHT: OUT", .8, .46, .8, "sun", (.5, .44), .8)]),
    S("glab", PAIR("glab", 1300), "That's me far out, and you close in! Back to the park, Gizmo!", who="pal", part=2, trans="iris", tag="Pal: back to the park",
      cam2=PAIR("glab", 1220), pcam=TWO("glab"), pcam2=W(TWO("glab"), .95), move={"gizmo": (300, 900), "pal": (640, 905)},
      fx=[FLY(0.05, "gizmo", 480, 900, 1.4), FLY(0.2, "pal", 860, 905, 1.4), FACE("w:me", "pal", "happy"), HOP("w:in!", "pal"), *POINT("w:park,")],
      words=[("w:out,", "ME: OUT", .8, .2, .7, "pill", (.7, .44), .7), ("w:in!", "YOU: IN", .42, .2, .7, "sun", (.3, .34), .7)]),
    S("gpark", WIDE, "Gizmo slides in, close to the middle. Pal sits at the very end. And the seesaw comes level.", part=2, trans="iris", tag="Gizmo slides in",
      cam2=W(WIDE, .96), pcam=PWIDE, pcam2=W(PWIDE, .97), props=[SEESAW()], move=ON_SEESAW(-R, R),
      fx=[BOARD0(-TMAX), ("to", "w:slides", "#{p}gizmo_w", {"x": RIDE(GIN, -TMAX)[0], "y": RIDE(GIN, -TMAX)[1], "duration": 1.4, "ease": "power1.inOut"}, "Gizmo slides in"),
          *TILT("w:level.", 0, 1.4, {"gizmo": GIN, "pal": R}, what="the seesaw comes level"), HOP("w:end.", "pal")],
      words=[("w:middle.", "CLOSE IN", .3, .3, .7, "pill", (.3, .32), .7), ("w:end.", "FAR OUT", .82, .3, .7, "pill", (.72, .42), .7)]),
    S("gpark", WIDE, "Pal gives a little push, and up goes Gizmo! Down comes Pal. Up and down, up and down!", part=2, tag="up and down",
      cam2=W(WIDE, .96), pcam=PWIDE, pcam2=W(PWIDE, .97), props=[SEESAW()], move=ON_SEESAW(GIN, R, 0),
      fx=[BOARD0(0), *SWAY("w:push,", [10, -10, 10, -10, 0], 1.0, {"gizmo": GIN, "pal": R}), FACE("w:Gizmo!", "pal", "happy")],
      words=[("w:Gizmo!", "UP!", .2, .36, .9, "sun", (.3, .36), .9), ("w:Pal.", "DOWN!", .62, .3, .9, "pill", (.74, .36), .8)]),
    S("gpark", RC("pal", R, 0, 720), "I lifted you, Gizmo! Sitting far out made my little push strong!", who="pal", part=2, tag="Pal: I lifted you",
      cam2=RC("pal", R, 0, 660), pcam=RV("pal", R, 0), pcam2=W(RV("pal", R, 0), .95), props=[SEESAW()], move=ON_SEESAW(GIN, R, 0), hide=["gizmo"],
      fx=[BOARD0(0), *SWAY(0.1, [6, -6, 6, 0], .9, {"pal": R}), FACE(0.02, "pal", "happy"), HOP("w:strong!", "pal")],
      words=[("w:strong!", "STRONG!", .3, .3, .9, "sun", (.5, .32), .9)]),
    # ---------------------------------------------------------------- PART 3: the long way
    S("gpark", WIDE, "Up and down they go. But on every ride, Pal notices something funny.", part=3, trans="iris", tag="Pal notices",
      cam2=W(WIDE, .96), pcam=PWIDE, pcam2=W(PWIDE, .97), props=[SEESAW()], move=ON_SEESAW(GIN, R, 0),
      fx=[BOARD0(0), *SWAY(0.1, [11, -11, 11, -11, 0], 1.0, {"gizmo": GIN, "pal": R}), FACE("w:funny.", "pal", "wow")],
      words=[("w:funny.", "HMM?", .82, .3, .9, "sun", (.7, .36), .9)]),
    S("gpark", RC("pal", R, 11, 760), "When I go down, I go down a long way. But you only go up a little bit. Why?", who="pal", part=3, tag="Pal: a long way, a little bit",
      cam2=RC("pal", R, 11, 700), pcam=RV("pal", R, 11, 1700), pcam2=W(RV("pal", R, 11, 1700), .95), props=[SEESAW()], move=ON_SEESAW(GIN, R, -11), hide=["gizmo"],
      fx=[BOARD0(-11), *TILT("w:down:2", 11, 1.4, {"pal": R}, what="Pal goes down a long way"), *ARMS("w:Why?", "pal", 45, -45, .9)],
      words=[("w:way.", "A LONG WAY", .3, .3, .7, "sun", (.5, .32), .7)]),
    S("gpark", WIDE, "Your seat is far from the middle, so it moves a long way. Mine is close in, so it moves just a little.", part=3, tag="Gizmo: far moves far",
      cam2=W(WIDE, .96), pcam=PWIDE, pcam2=W(PWIDE, .97), props=[SEESAW()], move=ON_SEESAW(GIN, R, -11),
      fx=[BOARD0(-11), *SWAY("w:far", [11, -11, 11], 1.1, {"gizmo": GIN, "pal": R}), *IDEA("w:close")],
      words=[("w:way.", "LONG WAY", .8, .22, .7, "sun", (.74, .32), .7), ("w:little.", "A LITTLE", .18, .4, .7, "pill", (.28, .3), .7)]),
    S("paper_gz", BOARD, "That's the trade a lever makes. It turns a small push into a big lift. But your end has to move a longer way.", part=3, tag="board: the trade",
      pcam=PBOARD, props=[b_trade()], cam2=W(BOARD, .92), fx=[BOARD0(-6, "#{p}br-bd", TPIV), ON("w:push", "#{p}br-push", "a small push"),
                                                                 ("to", "w:lift.", "#{p}br-bd", {"rotation": 12, "svgOrigin": TPIV, "duration": 1.4, "ease": "sine.inOut"}, "the long end goes down, the box goes up"),
                                                                 ON("w:lift.", "#{p}br-al", "the box's short path"), ON("w:longer", "#{p}br-ar", "the long end's long path")],
      words=[("w:push", "SMALL PUSH", .7, .26, .7, "pill", (.66, .36), .7), ("w:longer", "LONG WAY", .72, .5, .7, "sun", (.66, .5), .7)]),
    S("gpark", RC("pal", R, 0, 720), "Small push, long way. So would a longer board make lifting even easier?", who="pal", part=3, tag="Pal: a longer board?",
      cam2=RC("pal", R, 0, 660), pcam=RV("pal", R, 0), pcam2=W(RV("pal", R, 0), .95), props=[SEESAW()], move=ON_SEESAW(GIN, R, 0), hide=["gizmo"],
      fx=[BOARD0(0), FACE(0.02, "pal", "wow"), *IDEA("w:longer", "pal"), HOP("w:easier?", "pal")],
      words=[("w:longer", "LONGER?", .3, .3, .9, "sun", (.5, .32), .9)]),
    S("gyard", PAIR("gyard", 1300), "It would! The longer the lever, the less push you need. Back home, Gizmo finds a long stick.", part=3, trans="iris", tag="Gizmo: the longer, the less",
      cam2=PAIR("gyard", 1220), pcam=TWO("gyard"), pcam2=W(TWO("gyard"), .95), move={"gizmo": (120, 960), "pal": (420, 965)},
      fx=[FLY(0.05, "gizmo", 260, 960, 1.3), FLY(0.2, "pal", 560, 965, 1.3), *IDEA("w:longer"), *WIDEARMS("w:stick.")],
      words=[("w:need.", "LESS PUSH!", .8, .26, .8, "sun", (.5, .32), .8)]),
    S("gyard", YARDW, "Two boxes of crayons on one end. Pal's one little block on the other. And up go both boxes!", part=3, tag="the long stick",
      cam2=W(YARDW, .95), pcam=PYARD, pcam2=W(PYARD, .96), props=[LONG()], move={"pal": (520, 965)}, hide=["gizmo"],
      fx=[SET("#{p}lg-bd", rotation=-LONGT, svgOrigin="0 -70"), SET("#{p}lg-blk", opacity=0, y=-60), PULSE("w:Two", "#{p}lg-bd", 1, 1.01),
          ("to", "w:block", "#{p}lg-blk", {"opacity": 1, "y": 0, "duration": .5, "ease": "power2.out"}, "the block comes down at the far end"),
          RTILT("w:up", "#{p}lg-bd", "0 -70", LONGT, 1.0, "the long stick tips: both boxes go up"), HOP("w:boxes!", "pal", 2)],
      words=[("w:Two", "TWO!", .3, .3, .8, "pill", (.42, .36), .8), ("w:boxes!", "UP!", .8, .3, .9, "sun", (.7, .44), .9)]),
    S("gyard", PC("gyard", 700), "One little block lifted two whole boxes! A long stick makes my little push super strong!", who="pal", part=3, tag="Pal: one block, two boxes",
      cam2=PC("gyard", 650), pcam=PP("gyard"), pcam2=W(PP("gyard"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "wow"), HOP("w:boxes!", "pal"), *ARMS("w:strong!", "pal", 45, -45, .9)],
      words=[("w:boxes!", "TWO BOXES!", .82, .26, .8, "sun", (.5, .32), .8)]),
    S("gkitchen", KITC, "You can make a lever too, with a ruler, a round pencil and a box of crayons. Push down on the far end, and up goes the box.", part=3, trans="iris", tag="at home: ruler and pencil",
      cam2=W(KITC, .95), pcam=PKIT, pcam2=W(PKIT, .96), props=[PEN()], hide=["gizmo"],
      fx=[SET("#{p}pn-bd", rotation=-PENT, svgOrigin="0 -64"), ON("w:Push", "#{p}pn-push", "a push on the far end"), RTILT("w:far", "#{p}pn-bd", "0 -64", PENT, 1.0, "the box goes up"),
          PULSE("w:box.", "#{p}pn-bd", 1, 1.02)],
      words=[("w:pencil", "PENCIL", .5, .74, .7, "pill", (.5, .62), .7), ("w:box.", "UP!", .46, .24, .9, "sun", (.4, .36), .9)]),
    S("gyard", PC("gyard", 700), "A ruler is a lever, and the park seesaw is a lever! Gizmo, can we ride one more time?", who="pal", part=3, tag="Pal: one more ride",
      cam2=PC("gyard", 650), pcam=PP("gyard"), pcam2=W(PP("gyard"), .95), hide=["gizmo"], fx=[FACE(0.02, "pal", "happy"), *IDEA("w:lever,", "pal"), HOP("w:ride", "pal", 2)],
      words=[("w:ride", "ONE MORE!", .82, .26, .8, "sun", (.5, .32), .8)]),
    S("gpark", RC("gizmo", GIN, 0, 900), "Of course! I'll sit close in, and you sit far out. Ready, Pal? Off we go!", part=3, trans="iris", tag="Gizmo: off we go",
      cam2=RC("gizmo", GIN, 0, 840), pcam=RV("gizmo", GIN, 0, 1600), pcam2=W(RV("gizmo", GIN, 0, 1600), .95), props=[SEESAW()], move=ON_SEESAW(GIN, R, 0), hide=["pal"],
      fx=[BOARD0(0), HOP("w:course!"), *IDEA("w:close"), WAVE("w:Ready,", "gizmo", 2)],
      words=[("w:go!", "OFF WE GO!", .8, .26, .8, "sun", (.5, .32), .8)]),
    S("gpark", WIDE, "Gizmo close in, Pal far out. Push down here, lift up there. Up and down, all afternoon!", part=3, tag="the last ride",
      cam2=W(WIDE, .96), pcam=PWIDE, pcam2=W(PWIDE, .97), props=[SEESAW()], move=ON_SEESAW(GIN, R, 0),
      fx=[BOARD0(0), *SWAY(0.1, [12, -12, 12, -12, 12, -12, 0], 1.0, {"gizmo": GIN, "pal": R}), FACE(0.1, "pal", "happy"), FACE(0.1, "gizmo", "happy")],
      words=[("w:up:1", "UP!", .2, .36, .9, "sun", (.3, .36), .9), ("w:down:2", "DOWN!", .62, .3, .9, "pill", (.74, .36), .8)]),
]

# ---------------------------------------------------------------- QUIZ (drawn from BANK by quiz.pick, seeded by the id; part 0: never in a Short)
QUIZ = [S("glab", PAIR("glab", 1300), "Quiz time! What do you remember about seesaws and levers?", beat="quiz", tag="quiz time", trans="iris",
          cam2=PAIR("glab", 1240), pcam=WV("glab", ["gizmo", "pal"], floor=.74, top=.42), fx=[*IDEA("w:Quiz"), HOP("w:remember", "pal")],
          words=[("w:Quiz", "QUIZ TIME!", .82, .24, .6, "sun", (.5, .3), 1.0)])]
_bank = {b["q"]: b for b in BANK}
QCAM = (960, 560, 1800); PQ = (960, 600, 1900)
for n, (question, options, correct) in enumerate(pick(EP["id"], BANK), 1):
    b = _bank[question]; last = question.rstrip("?").split()[-1] + "?"
    sh = b["show"]
    if sh in ("lever", "push"):
        q = dict(props=[b_lever()], fx=[BOARD0(-12, "#{p}bl-bd", BPIV), ("to", 0.3, "#{p}bl-bd", {"rotation": 2, "svgOrigin": BPIV, "duration": .9, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "the board rocks")])
        r = dict(props=[b_lever()], fx=[BOARD0(-12, "#{p}bl-bd", BPIV)] + ([ON(0.2, "#{p}bl-g0"), PULSE(0.6, "#{p}bl-g0", 2, 1.08)] if sh == "lever" else
                                                                           [ON(0.2, "#{p}bl-dn"), ("to", 0.4, "#{p}bl-bd", {"rotation": 12, "svgOrigin": BPIV, "duration": 1.0}, "push down, lift up"), ON(0.9, "#{p}bl-up")]))
    elif sh == "block":
        q = dict(props=[LEV()], place="gbench", cam=LVCAM, pc=PLV, fx=[BOARD0(-LVT, "#{p}lv-bd", "0 -70"), ("to", 0.3, "#{p}lv-blk", {"y": -30, "duration": .8, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "the block hovers")])
        r = dict(props=[LEV()], place="gbench", cam=LVCAM, pc=PLV, fx=[BOARD0(-LVT, "#{p}lv-bd", "0 -70"), ("to", 0.2, "#{p}lv-blk", {"x": 300, "duration": 1.2}, "the block slides out"), RTILT(1.4, "#{p}lv-bd", "0 -70", LVT)])
    elif sh == "two":
        q = dict(props=[b_two()], fx=[BOARD0(0, "#{p}bt-bd", BPIV), ("to", 0.3, "#{p}bt-bd", {"rotation": 3, "svgOrigin": BPIV, "duration": .9, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "the board rocks a little")])
        r = dict(props=[b_two()], fx=[BOARD0(6, "#{p}bt-bd", BPIV), ("to", 0.2, "#{p}bt-bd", {"rotation": 0, "svgOrigin": BPIV, "duration": 1.0, "ease": "back.out(1.6)"}, "level"), ON(0.6, "#{p}bt-m1"), ON(0.8, "#{p}bt-m2")])
    else:
        q = dict(props=[b_trade()], fx=[BOARD0(-6, "#{p}br-bd", TPIV), ("to", 0.3, "#{p}br-bd", {"rotation": 4, "svgOrigin": TPIV, "duration": .9, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "the board rocks"),
                                        ON("w:push?", "#{p}br-push", "the push arrow comes on"), ON("w:long", "#{p}br-ar", "the long end's path"), ON("w:short", "#{p}br-al", "the short end's path")])
        r = dict(props=[b_trade()], fx=[BOARD0(-6, "#{p}br-bd", TPIV), ON(0.2, "#{p}br-push"), ("to", 0.4, "#{p}br-bd", {"rotation": 12, "svgOrigin": TPIV, "duration": 1.0}, "a small push, a big lift")])
    qp, qc, qpc = q.get("place", "paper_gz"), q.get("cam", QCAM), q.get("pc", PQ)
    hid = ["gizmo", "pal"] if qp != "paper_gz" else []
    QUIZ.append(S(qp, qc, question, q=True, beat="quiz", tag=f"quiz {n}", pause=3.2, props=q["props"], cam2=W(qc, 1.04), pcam=qpc, pcam2=W(qpc, 1.04), hide=hid,
                  fx=q["fx"] + [("signs", f"w:{last}", options, correct, "wait:2.0")]))
    rc = (qc[0] + 120, qc[1] + 40, round(qc[2] * .72))          # the reveal on a closer camera: a cut the eye (and pace_check) sees
    QUIZ.append(S(qp, rc, b["rev"], beat="quiz", tag=f"quiz {n}: {b['right'].lower()}", props=r["props"], cam2=W(rc, 1.04), pcam=qpc, pcam2=W(qpc, 1.04), hide=hid,
                  fx=r["fx"], words=[(f"w:{b['rev'].split()[0]}", b["word"], .58, .24, .8, "sun", (.5, .3), .8)]))

SHOTS += QUIZ + [
    # ---------------------------------------------------------------- GOODBYE + Gizmo's main intro again (no like-and-subscribe on Gizmo)
    S("gmeadow", PAIR("gmeadow", 1200), "Thanks for riding along with us, friends! See you soon!", tag="goodbye", cam2=PAIR("gmeadow", 1140), pcam=TWO("gmeadow"), pcam2=W(TWO("gmeadow"), .96),
      fx=[WAVE("w:Thanks", "gizmo", 5), WAVE("w:friends!", "pal", 4), HOP("w:soon!", "pal")],
      words=[("w:See", "BYE-BYE!", .8, .26, .9, "pill", (.5, .3), .9)]),
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],
]
for _s in SHOTS:
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)     # a picture board never drifts closer
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

# Shorts: each part whole, after its own mystery shot (never the quiz)
SHORTS = [
    {"id": "gc_ep26_short1", "title": "Why Won't the Seesaw Go Up? Gizmo Explains", "band": ("WHY WON'T", "IT GO UP?"), "thumb_text": "BUMP!", "part": 1,
     "extra_first": [S("gpark", WIDE, "Why won't this seesaw lift Gizmo up? I stay up high!", who="pal", part=1, q=True, tag="hook: why won't it go up?", cam2=W(WIDE, .93),
                       pcam=PWIDE, pcam2=W(PWIDE, .93), props=[SEESAW()], fx=[BOARD0(-TMAX), FACE(0.02, "pal", "wow"), ("to", "w:stay", "#{p}pal", {"y": "-=26", "duration": .18, "yoyo": True, "repeat": 3}, "Pal wiggles")],
                       words=[("w:up?", "?", .7, .26, 1.4, "sun", (.5, .32), 1.4)])]},
    {"id": "gc_ep26_short2", "title": "Where Should You Sit on a Seesaw? Gizmo Explains", "band": ("WHERE DO", "I SIT?"), "thumb_text": "FAR OUT!", "part": 2,
     "extra_first": [S("gbench", LVCAM, "Where should my little block sit, to lift the crayons? Watch!", who="pal", part=2, q=True, tag="hook: where to sit?", cam2=W(LVCAM, .93),
                       pcam=PLV, pcam2=W(PLV, .93), props=[LEV()], hide=["gizmo", "pal"], fx=[BOARD0(-LVT, "#{p}lv-bd", "0 -70"), ("to", 0.5, "#{p}lv-blk", {"x": 300, "duration": 1.6, "ease": "power1.inOut"}, "the block slides out"), RTILT(2.2, "#{p}lv-bd", "0 -70", LVT)],
                       words=[("w:sit,", "?", .5, .26, 1.4, "sun", (.5, .32), 1.4)])]},
    {"id": "gc_ep26_short3", "title": "Why Do You Go Down So Far? Gizmo Explains", "band": ("WHY SO", "FAR DOWN?"), "thumb_text": "LONG WAY", "part": 3,
     "extra_first": [S("gpark", WIDE, "Why do I go down so far, when Gizmo only goes up a little?", who="pal", part=3, q=True, tag="hook: why so far?", cam2=W(WIDE, .93),
                       pcam=PWIDE, pcam2=W(PWIDE, .93), props=[SEESAW()], move=ON_SEESAW(GIN, R, -11), fx=[BOARD0(-11), *SWAY(0.3, [11, -11, 11], 1.2, {"gizmo": GIN, "pal": R})],
                       words=[("w:far,", "?", .82, .26, 1.4, "sun", (.66, .32), 1.4)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "gc_ep26": {"place": "gpark", "cam": (960, 700, 1450),
                "actors": [("gizmo", *RIDE(-R, -TMAX), .6), ("pal", *RIDE(R, -TMAX), .42)],
                "props": [(lambda p: A.seesaw(p, -TMAX), SSX, SSY, 1.0)],
                "words": [("UP!", 1180, 220, 230, "sun")]},
    "gc_ep26_short1": {"place": "gpark", "cam": (660, 740, 1500),
                       "actors": [("gizmo", *RIDE(-R, -TMAX), .6), ("pal", *RIDE(R, -TMAX), .42)],
                       "props": [(lambda p: A.seesaw(p, -TMAX), SSX, SSY, 1.0)],
                       "words": [("BUMP!", 540, 1640, 190, "sun")]},
    "gc_ep26_short2": {"place": "gbench", "cam": (1300, 600, 1500), "actors": [],
                       "props": [(lambda p: A.lever(p, 420, 70, box_x=-200, blk_x=390).replace(f'id="p0-bd"', f'id="p0-bd" transform="rotate({LVT} 0 -70)"'), 1290, 742, 1.0)],
                       "words": [("FAR OUT!", 540, 1640, 160, "sun")]},
    "gc_ep26_short3": {"place": "gpark", "cam": (1370, 720, 1600),
                       "actors": [("gizmo", *RIDE(GIN, 11), .6), ("pal", *RIDE(R, 11), .42)],
                       "props": [(lambda p: A.seesaw(p, 11), SSX, SSY, 1.0)],
                       "words": [("LONG WAY", 540, 1640, 150, "sun")]},
}
