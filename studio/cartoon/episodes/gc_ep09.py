"""gc_ep09: "Where Do Shadows Come From?" - Gizmo Explains cartoon explainer (daily run, Dec 1 2026, session_014CFVfYTK28L21m6s6BBdFA).
Gizmo hosts in the sunny yard, his shadow-show corner, his lab, at his bench, at the lab window and in the park ("beat" process).
Three parts, each cut whole into one Short: 1. light travels in straight lines; a thing that light cannot pass blocks it and a shadow forms;
the thing is always between the light and its shadow; a shadow has the shape of the thing; 2. some things let light through: clear glass lets
most light through (a faint shadow), a pink see-through bottle lets some through (a faint pink shadow), a wooden block stops it (a dark shadow);
hand shadows with a grown-up and a flashlight; 3. the Sun low (morning, evening): long shadows; the Sun high: short shadows; a shadow points
away from the Sun; the Sun seems to move across the sky because the Earth is spinning, so shadows change all day; never look right at the Sun.

FACTS, read at the source on Dec 1 2026 (pages read in full in this session by the page reader; quotes copied from the page text, under 125 characters):
 [SLH1] Science Learning Hub (NZ), "Light and shadows" (sciencelearn.org.nz/resources/2771-light-and-shadows):
   "If the object they hit is opaque, the light cannot pass through, and a shadow forms."
   "All of this light travels in a straight line until it hits something."
   "An object is always between a light source and the surface on which its shadow forms."
   "When the Sun is low on the horizon, the shadows are long."   "When the Sun is high in the sky, the shadows are much shorter."
   "From our vantage point on Earth, it appears that the Sun moves across the sky during the day."
   "Actually, the Earth is spinning (rotating on its axis)"   "A shape of an object always determines the shape of its shadow."
 [SLH3] Science Learning Hub (NZ), image 4012: "A shadow forms where light has failed to pass through an opaque object."
 [SLH4] Science Learning Hub (NZ), image 4007: "Small angles – when the Sun is at its highest point overhead – make short shadows."
 [SLH5] Science Learning Hub (NZ), "Investigating shadows using transparent, translucent and opaque materials" (resources/2792):
   "Transparent materials let most of the light pass through."   "Translucent materials allow some light to pass through."
   "Transparent and translucent objects still form shadows, but they may be faint, fuzzy or coloured."
   "Two of the drink bottles are opaque and form solid shadows."
 [SLH8] Science Learning Hub (NZ), "Alternative conceptions about light and shadows": "Light travels in straight lines outwards from its source."
 [UCAR] UCAR Center for Science Education, "Shadow Science": "When the Sun is low in the sky in the early morning or evening, your shadow is very long"
   "Try this at different times of day to see how your shadow changes as the Sun moves across the sky."   "(Remember: never look directly at the Sun.)"
 [TSO] The Schools' Observatory, "Why Do Shadows Change Over Time?": "When an object (like the stick in the cartoon) blocks some of the Sun's light, it casts a shadow."
   "The shadow always points away from the Sun."   "If the Sun is low, we see a longer shadow."   "If the Sun is high, we see a shorter shadow."
 Said as: light travels in straight lines until it hits something; a thing that light cannot get through blocks it and a shadow forms; the thing is
 always between the light and its shadow; a shadow has the same shape as the thing (said as "the shape of the thing that makes it"); a wooden block
 stops all the light: a dark shadow; clear glass lets most of the light through: a very faint shadow; a pink see-through bottle lets some light
 through: a faint pink shadow; in the morning and evening the Sun is low and shadows are long; at noon the Sun is high and shadows are much shorter;
 a shadow always points away from the Sun; the Sun seems to move across the sky because the Earth is spinning, so shadows change all day; never look
 right at the Sun.
 Not said (not on a page read today): that a thing closer to the light makes a bigger shadow, any number for the speed of light, why the sky is blue,
 that shadows point north (the page says so for the northern half of the world only).
 Pictures that are ours, not facts: the drawn light rays and beams, the flashlight picture, the hand-shadow bird (an activity, not a fact).
 Safe: no fire, no candles, nothing hot; a flashlight only with a grown-up; never look at the Sun (said once, plainly, as the safety rule); the
 things to do are waving at a wall, a hand-shadow bird with a grown-up and a flashlight, looking at your own shadow on the ground.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit
import art_gizmo as G
import art_gc_ep03 as A3      # registers gpark
import art_gc_ep09 as A
from art_gizmo import NAVY, SUN
from kit import Kit, S, prop, W
from intro_gizmo import GZ_INTRO_STAGES, gz_intro_shots      # Gizmo's main intro (owner, Nov 21 2026 12:18 PM: "amazing emplement on every new video")
from episodes.gc_ep01 import WAVE, IDEA, ARMS, UP, DOWN, WIDEARMS, CURL, HOP, PULSE, OFF, ON

BOILER = ("Gizmo Explains makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 4-8. "
          "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.")
SRC = ("WHERE THE FACTS COME FROM\nScience Learning Hub, New Zealand (Light and shadows; Investigating shadows using transparent, translucent and "
       "opaque materials; Alternative conceptions about light and shadows), UCAR Center for Science Education (Shadow Science), The Schools' Observatory "
       "(Why Do Shadows Change Over Time?).")
EP = {"id": "gc_ep09", "nest": True, "beat": True, "voice": "am_michael", "speed": 0.85, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0, "wm": "brand/gizmo",      # Gizmo's OWN main intro (intro_gizmo.py): after the hook and as the last four shots
      "cast": {"gizmo": {"voice": "am_michael", "speed": 0.85}},
      "title": "Where Do Shadows Come From? Gizmo Explains", "thumb_text": "SO LONG!", "series": "Gizmo Explains",
      "description": ("Where do shadows come from? Gizmo the robot shines a lamp in his shadow-show corner, sees light travel in straight lines, "
                      "finds out which things block light and which let it through, and watches his own shadow grow long and short as the Sun "
                      "moves across the sky. A gentle science lesson for ages 4-8 with questions to answer, things to try and a quiz at the end.\n"
                      "Kids learn that light travels in straight lines, that a shadow forms where a thing blocks the light, that the thing is always "
                      "between the light and its shadow, that a shadow has the shape of the thing that makes it, that clear glass lets most light "
                      "through and makes only a faint shadow, that shadows are long when the Sun is low and short when it is high, that a shadow "
                      "points away from the Sun, and that shadows change all day because the Earth is spinning.\n\n" + BOILER + "\n\n" + SRC),
      "tags": ["where do shadows come from", "shadows for kids", "how are shadows made", "light and shadow for kids", "long and short shadows",
               "light for kids", "science for kids", "shadow puppets", "Gizmo Explains", "Gizmo the robot", "preschool science", "kindergarten science"]}

GX, GY, GS = 700, 900, .7
YX, YY, YS = 560, 900, .6        # the yard: where Gizmo stands
STAGES = {"glab": [("gizmo", "gizmo", GX, GY, GS)],
          "gbench": [("gizmo", "gizmo", 520, 860, .66)],
          "gpark": [("gizmo", "gizmo", 470, 960, .6)],
          "gyard": [("gizmo", "gizmo", YX, YY, YS)],
          "gshow": [("gizmo", "gizmo", 210, 930, .55)],      # left of the lamp: out of the beam
          "gwindow": [("gizmo", "gizmo", 700, 900, .6)], **GZ_INTRO_STAGES}     # never in the picture at the window (hidden there)
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
GP = lambda place: WV(place, ["gizmo"], floor=.72, top=.42)
GPL = lambda place: WV(place, ["gizmo"], floor=.62, top=.42)        # Gizmo smaller: room for a word under him
GCAM = lambda place, w=1000: C(place, "gizmo", "all", w)


# ------------------------------------------------------------------ moves
def SHADE(at, sel, frm=0.0, to=1.0, d=1.2, what="the shadow grows"):
    """Gizmo's ground shadow (prop gzshadow) grows or shrinks along the ground from his feet."""
    return ("fromto", at, sel + "-sh", {"scaleX": frm, "svgOrigin": "0 0"}, {"scaleX": to, "svgOrigin": "0 0", "duration": d, "ease": "power1.inOut"}, what)
def SETSHADE(sel, v): return ("fromto", 0, sel + "-sh", {"scaleX": v, "svgOrigin": "0 0"}, {"scaleX": v, "svgOrigin": "0 0", "duration": .01}, "")
def BEAM(at, sel, what="the light comes on"):
    return ("fromto", at, sel + "-beam", {"opacity": 0}, {"opacity": 1, "duration": .4}, what)
def RAYS(at, sel, what="straight light rays go out"):
    return ("fromto", at, sel + "-rays > path", {"opacity": 0}, {"opacity": 1, "duration": .3, "stagger": .18}, what)
def FLAP(at, sel, n=8, what="the shadow bird flaps"):
    return [("to", at, sel + "-wl", {"rotation": 22, "svgOrigin": "-10 20", "duration": .22, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, what),
            ("to", at, sel + "-wr", {"rotation": -22, "svgOrigin": "20 10", "duration": .22, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "")]
def WAVEBOTH(at, n=3, sel="#{p}gw"):
    """Gizmo waves and his shadow on the screen waves with him (the same keyframes on both arms)."""
    k = [{"rotation": -70, "svgOrigin": "120 120", "duration": .25}] + [{"rotation": r, "svgOrigin": "120 120", "duration": .2} for _ in range(n) for r in (-50, -84)] + [{"rotation": 0, "svgOrigin": "120 120", "duration": .3}]
    return [("to", at, "#{p}gizmo-ar", {"keyframes": k}, "Gizmo waves"), ("to", at, sel + "-ar", {"keyframes": k}, "his shadow waves too")]
def SPIN(at, sel, n=3, what="the Earth turns"):
    return ("fromto", at, sel + "-land", {"x": -440}, {"x": 0, "duration": 3.0, "repeat": n, "ease": "none"}, what)
def SUNMOVE(at, sel, d=2.0, dx=0, dy=0, what="the Sun moves"):
    return ("to", at, sel, {"x": f"+={dx}", "y": f"+={dy}", "duration": d, "ease": "sine.inOut"}, what)


# ------------------------------------------------------------------ places, cameras, props
# the yard: Gizmo at x 560, the grass from y 800; the Sun is a prop
YARD = (900, 600, 1800); YARDP = (820, 600, 1800)
def ysh(k=1.5, side=1, x=YX, name="gs"): return prop(name, lambda p: A.gzshadow(p, k, side), x, YY + 4, YS, p=(x, YY + 4, YS))
def ysun(x, y, s=.55, name="su", px=None, py=None): return prop(name, G.warm_sun, x, y, s, p=(px or x, py or y, s))
MORN = ysun(170, 470, px=470, py=330); EVE = ysun(1730, 470, px=1330, py=470)
EVEX = 1180          # evening: Gizmo stands on the right, his shadow falls to the left

# the shadow-show corner: the lamp on the table at x 380, the screen x 980-1860 (lit oval about x 1020-1820, y 110-750)
SHOWW = (1000, 540, 1920); SHOWP = (1260, 520, 1900)
SCR = (1360, 450, 1250); SCRP = (1420, 470, 1500)
LIT = (780, 930, .55)                   # Gizmo standing in the light (between the lamp and the screen)
SHOWLIT = (1150, 520, 1700); SHOWLITP = (1090, 560, 2050)
def lampp(): return prop("lp", A.lamp, 420, 905, 1.0)
def gwall(): return prop("gw", A.gzwall, 1450, 730, .95, p=(1420, 700, .8))
def hbird(): return prop("hb", A.handbird, 1420, 420, 1.0, p=(1420, 470, .9))

# the lab window: the Sun shines through the glass onto the floor
WINW = (960, 480, 1700); WINP = (1000, 560, 1500)
def _winlight(pid):
    return (f'<g id="{pid}"><g id="{pid}-r" opacity=".9">' + "".join(f'<path d="M1320 160 L{x} 930" stroke="#fff3a6" stroke-width="12" stroke-linecap="round" opacity=".7"/>' for x in (820, 980, 1140))
            + f'</g><ellipse cx="980" cy="930" rx="300" ry="60" fill="#fff3a6" opacity=".55"/></g>')
def wlight(): return prop("wl", _winlight, 0, 0, 1.0)

# the picture board: props between the signs and the caption (their tops below about 0.35 of the view)
BOARD = (960, 540, 1500); PBOARD = (960, 470, 1700)
QCAM = (960, 560, 1500)
TWP = (960, 630, .7); TWPP = (960, 600, .75)
def b_tw(kind, shadow=False, cover=False, name="tw"): return prop(name, A.tw(kind, shadow, cover), *TWP, p=TWPP)
def b_pair(): return prop("pr", A.pair, 960, 660, 1.0, p=(960, 640, .72))
def b_sun(): return prop("sd", A.sunday, 960, 640, .9, p=(960, 760, .7))
def b_earth(): return prop("ea", A.earth, 960, 640, .8, p=(960, 700, .9))
TW_C = (1200, 640, 1150); TW_CP = (1150, 600, 1300)       # close on the wall and its shadow

SHOTS = [
    # ---------------------------------------------------------------- HOOK
    S("gyard", YARD, "Where do shadows come from? Look, I have a long one!", q=True, tag="hook: the long shadow", pcam=YARDP, props=[ysh(1.5), MORN], cam2=W(YARD, .92),
      fx=[SHADE(0.2, "#{p}gs", .3, 1.0, 1.6), HOP("w:long")], words=[("w:from?", "?", .5, .22, 2.0, "sun", (.5, .36), 1.3)]),
    S("gshow", SCR, "A bird? No! It is a shadow, made by hands!", tag="hook: the hand bird", pcam=SCRP, hide=["gizmo"], props=[lampp(), hbird()], cam2=W(SCR, 1.05),
      fx=FLAP(0.1, "#{p}hb", 9), words=[("w:hands!", "HANDS!", .5, .16, 1.1, "sun", (.5, .36), .9)]),
    S("glab", (GX, 640, 1000), "Hi! I'm Gizmo. Let's find out where shadows come from!", tag="hook: Gizmo", pcam=GP("glab"), fx=[WAVE("w:Hi!"), HOP("w:find")],
      words=[("w:Gizmo.", "GIZMO", .78, .3, 1.1, "pill", (.5, .36), .9)]),
    # ---------------------------------------------------------------- MAIN INTRO (right after the hook; again as the last four shots)
    *gz_intro_shots(),
    S("glab", WIDE, "Welcome to my lab, shadow explorers!", trans="iris", tag="lab wide", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=[WAVE("w:Welcome", 4)],
      words=[("w:lab,", "HELLO!", .74, .5, 1.2, "pill", (.5, .36), 1.0)]),
    S("gyard", (960, 560, 1920), "Today, we find out how shadows are made, and why they change!", tag="yard", pcam=YARDP, props=[ysh(1.5), MORN], cam2=W((960, 560, 1920), 1.0),
      fx=[WAVE("w:Today,", 2), SHADE("w:change!", "#{p}gs", 1.0, .5, 1.0)], words=[("w:change!", "CHANGE!", .62, .2, 1.0, "sun", (.5, .36), .85)]),
    # ---------------------------------------------------------------- PART 1: light is blocked, and a shadow forms
    S("gshow", SHOWW, "This is my shadow corner. I turn on my lamp, and its light shines on the screen.", part=1, tag="the lamp", pcam=SCRP, props=[lampp()], cam2=W(SHOWW, 1.0),
      fx=[OFF("#{p}lp-beam"), BEAM("w:lamp,", "#{p}lp")] + ARMS("w:turn", -70, 0, 1.6, "Gizmo points to the lamp"), words=[("w:shines", "LIGHT!", .62, .2, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", BOARD, "Light travels in straight lines, like arrows, until it hits something.", part=1, tag="straight lines", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_tw("ball")],
      fx=[RAYS("w:Light", "#{p}tw")], words=[("w:straight", "STRAIGHT!", .5, .16, 1.0, "sun", (.5, .36), .85)]),
    S("glab", (GX, 640, 1400), "Point your arm out straight, like a ray of light! Zoom!", part=1, q=True, tag="arm ray", pause=1.4, pcam=GP("glab"),
      fx=ARMS("w:Point", 0, -75, 2.4, "Gizmo points his arm out straight") + [HOP("w:Zoom!")], words=[("w:Zoom!", "ZOOM!", .22, .3, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", QCAM, "The ball is in the way. Is the light blocked, or does it go through?", part=1, q=True, tag="question 1", pause=3.2, pcam=PBOARD, cam2=(960, 560, 1600), props=[b_tw("ball")],
      fx=[PULSE(0.4, "#{p}tw-obj", 2, 1.06), ("signs", "w:blocked,", ["BLOCKED", "GOES THROUGH"], 0, "wait:2.0")]),
    S("paper_gz", TW_C, "Blocked! The light cannot get past the ball, so a dark shadow forms.", part=1, tag="the shadow forms", pcam=TW_CP, cam2=W(TW_C, .9), pcam2=W(TW_CP, .92), props=[b_tw("ball")],
      fx=[ON("w:shadow", "#{p}tw-shad", "the shadow appears on the wall")], words=[("w:shadow", "SHADOW!", .5, .16, 1.0, "sun", (.5, .36), .85)]),
    S("gshow", SHOWLIT, "When I stand in the light, I block it too. Look, there is my shadow!", part=1, tag="Gizmo's shadow", pcam=SHOWLITP, pcam2=W(SHOWLITP, 1.04), props=[lampp(), gwall()], cam2=W(SHOWLIT, .94),
      move={"gizmo": LIT}, fx=[OFF("#{p}gw"), ON("w:block", "#{p}gw", "Gizmo's shadow appears on the screen"), HOP("w:there")],
      words=[("w:there", "MY SHADOW!", .3, .2, .9, "sun", (.5, .36), .75)]),
    S("gshow", SHOWW, "When I step out of the light, my shadow goes away!", part=1, tag="step out", pcam=SHOWLITP, props=[lampp(), gwall()], cam2=W(SHOWW, 1.0),
      move={"gizmo": LIT}, fx=[("walk", "w:step", "gizmo", -570, 1.4), ("to", "w:step", "#{p}gw", {"opacity": 0, "duration": .6, "delay": .5}, "the shadow goes away")],
      words=[("w:away!", "GONE!", .62, .2, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", (960, 560, 1650), "Where is the shadow? Away from the light, or next to the lamp?", part=1, q=True, tag="question 2", pause=3.2, pcam=(960, 470, 1750), cam2=(960, 560, 1550), pcam2=(960, 470, 1820),
      props=[b_tw("ball", True)], fx=[("signs", "w:Away", ["AWAY", "BY THE LAMP"], 0, "wait:2.0")]),
    S("paper_gz", W(BOARD, .92), "Away from the light! The thing is always between the light and its shadow.", part=1, tag="between", pcam=PBOARD, cam2=W(BOARD, .82), props=[b_tw("ball", True)],
      fx=[PULSE("w:between", "#{p}tw-obj", 2, 1.08)], words=[("w:between", "IN BETWEEN!", .5, .16, .95, "sun", (.5, .36), .8)]),
    S("paper_gz", QCAM, "Look at this shadow. Is it a bunny, or a fish?", part=1, q=True, tag="question 3", pause=3.2, pcam=PBOARD, cam2=(960, 560, 1400), props=[b_tw("bunny", True, True)],
      fx=[PULSE(0.4, "#{p}tw-shad", 2, 1.03), ("signs", "w:bunny,", ["BUNNY", "FISH"], 0, "wait:2.0")]),
    S("paper_gz", W(BOARD, .94), "A bunny! A shadow has the shape of the thing that makes it.", part=1, tag="same shape", pcam=PBOARD, cam2=W(BOARD, .86), props=[b_tw("bunny", True, True)],
      fx=[("to", "w:bunny!", "#{p}tw-cover", {"opacity": 0, "duration": .4}, "the card lifts: a toy bunny"), PULSE("w:shape", "#{p}tw-shad", 2, 1.04)],
      words=[("w:shape", "SAME SHAPE!", .5, .16, .95, "sun", (.5, .36), .8)]),
    S("paper_gz", BOARD, "A star makes a star shadow. A ball makes a round one!", part=1, tag="star shadow", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_tw("star")],
      fx=[ON("w:star:2", "#{p}tw-shad", "a star-shaped shadow")], words=[("w:star:2", "STAR!", .7, .16, 1.0, "sun", (.5, .36), .85)]),
    S("gshow", SHOWLIT, "Wave at the screen with me! Look, my shadow waves too!", part=1, q=True, tag="wave", pause=1.4, pcam=SHOWLITP, pcam2=W(SHOWLITP, 1.04), props=[lampp(), gwall()], cam2=W(SHOWLIT, 1.04),
      move={"gizmo": LIT}, fx=WAVEBOTH("w:Wave", 4) + WAVEBOTH("w:Look,", 4), words=[("w:waves", "WAVE!", .3, .2, 1.0, "sun", (.5, .36), .85)]),
    S("gbench", (900, 560, 1500), "Say it with me, friends. Blocked light makes a shadow!", part=1, q=True, tag="say it", pcam=GPL("gbench"), fx=[HOP("w:shadow!")],
      words=[("w:Blocked", "BLOCKED!", .78, .62, .9, "sun", (.5, .36), .75)]),
    S("paper_gz", BOARD, "Things block light, and make shadows. But do all things make dark shadows? Let's see!", part=1, tag="part 1 recap", pcam=PBOARD, props=[b_tw("star", True)],
      fx=[RAYS(0.3, "#{p}tw")], words=[("w:all", "ALL?", .5, .16, 1.1, "sun", (.5, .36), .9)]),
    # ---------------------------------------------------------------- PART 2: block, clear glass, see-through pink; hand shadows
    S("gwindow", WINW, "Look at my window. The Sun is shining outside!", part=2, trans="iris", tag="the window", pcam=WINP, hide=["gizmo"], props=[wlight()], cam2=W(WINW, .92),
      fx=[OFF("#{p}wl")], words=[("w:shining", "SUNNY!", .5, .2, 1.0, "sun", (.5, .36), .85)]),
    S("gwindow", (1000, 520, 1500), "Can sunlight pass through clear glass? Yes, or no?", part=2, q=True, tag="question 4a", pause=3.2, pcam=(1000, 560, 1600), hide=["gizmo"], props=[wlight()], cam2=(1000, 520, 1400),
      fx=[OFF("#{p}wl"), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("gwindow", (980, 640, 1300), "Yes! It shines right through the glass, onto the floor.", part=2, tag="through the glass", pcam=(980, 640, 1500), hide=["gizmo"], props=[wlight()], cam2=(980, 650, 1200),
      fx=[("fromto", "w:shines", "#{p}wl", {"opacity": 0}, {"opacity": 1, "duration": .8}, "sunlight comes through the glass")], words=[("w:through", "THROUGH!", .5, .16, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", BOARD, "This wooden block stops all the light. It makes a dark shadow.", part=2, tag="wooden block", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_tw("wood")],
      fx=[ON("w:dark", "#{p}tw-shad", "a dark shadow")], words=[("w:dark", "DARK!", .78, .16, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", (960, 600, 1250), "This clear glass lets most of the light pass through.", part=2, tag="clear glass", pcam=(1120, 600, 1300), cam2=(960, 610, 1150), pcam2=(1120, 600, 1250), props=[b_tw("glass")],
      fx=[RAYS("w:light", "#{p}tw")], words=[("w:clear", "CLEAR!", .5, .16, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", QCAM, "Does the clear glass make a dark shadow, or a faint shadow?", part=2, q=True, tag="question 4", pause=3.2, pcam=PBOARD, cam2=(960, 560, 1650), props=[b_tw("glass")],
      fx=[PULSE(0.4, "#{p}tw-obj", 2, 1.05), ("signs", "w:dark", ["DARK", "FAINT"], 1, "wait:2.0")]),
    S("paper_gz", TW_C, "A faint one! The light goes through, so its shadow is very faint.", part=2, tag="faint shadow", pcam=TW_CP, cam2=W(TW_C, .9), pcam2=W(TW_CP, .92), props=[b_tw("glass")],
      fx=[ON("w:faint", "#{p}tw-shad", "a very faint shadow")], words=[("w:faint", "FAINT!", .5, .16, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", (960, 600, 1250), "Here is a pink bottle. You can see through it, a little bit.", part=2, tag="pink bottle", pcam=(1120, 600, 1300), cam2=(960, 610, 1150), pcam2=(1120, 600, 1250), props=[b_tw("tint")],
      fx=[OFF("#{p}tw-rays"), PULSE("w:pink", "#{p}tw-obj", 2, 1.06)], words=[("w:little", "A LITTLE!", .78, .16, .95, "sun", (.5, .36), .8)]),
    S("paper_gz", QCAM, "Does the pink bottle let some light through? Yes, or no?", part=2, q=True, tag="question 4b", pause=3.2, pcam=PBOARD, cam2=(960, 560, 1650), props=[b_tw("tint")],
      fx=[OFF("#{p}tw-rays"), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("paper_gz", W(BOARD, .94), "Yes! Some light gets through. Its shadow is faint, and pink!", part=2, tag="pink shadow", pcam=PBOARD, cam2=W(BOARD, .86), props=[b_tw("tint")],
      fx=[OFF("#{p}tw-rays"), RAYS("w:Some", "#{p}tw"), ON("w:shadow", "#{p}tw-shad", "a faint pink shadow")], words=[("w:pink!", "PINK!", .5, .16, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", (960, 600, 1600), "Which makes the darker shadow? The wooden block, or the clear glass?", part=2, q=True, tag="question 5", pause=3.2, pcam=(960, 470, 1750), cam2=(960, 600, 1500), pcam2=(960, 470, 1820), props=[b_pair()],
      fx=[("signs", "w:block,", ["BLOCK", "GLASS"], 0, "wait:2.0")]),
    S("paper_gz", (960, 640, 1250), "The block! It stops all the light. The glass lets most of it through.", part=2, tag="the block", pcam=(960, 580, 1450), cam2=(960, 650, 1150), pcam2=(960, 590, 1380), props=[b_pair()],
      fx=[ON("w:block!", "#{p}pr-sb", "the block's dark shadow"), ON("w:glass", "#{p}pr-sg", "the glass's faint shadow")], words=[("w:stops", "STOPS IT!", .3, .16, .9, "sun", (.5, .36), .75)]),
    S("gshow", SCR, "With a grown-up and a flashlight, make a bird with your hands! Flap, flap, flap!", part=2, q=True, tag="hand bird", pause=1.6, pcam=SCRP, hide=["gizmo"], props=[lampp(), hbird()], cam2=W(SCR, .9),
      fx=FLAP("w:bird", "#{p}hb", 12), words=[("w:Flap,", "FLAP!", .2, .2, 1.0, "sun", (.5, .36), .85)]),
    S("gbench", (900, 560, 1500), "Say it with me, friends. Clear things let light through!", part=2, q=True, tag="say it 2", pcam=GPL("gbench"), fx=[HOP("w:through!")],
      words=[("w:Clear", "CLEAR!", .78, .62, .9, "sun", (.5, .36), .75)]),
    S("paper_gz", BOARD, "Some things block light, and some let it through. Now, what does the Sun do?", part=2, tag="part 2 recap", pcam=PBOARD, props=[b_pair()],
      fx=[("fromto", 0, "#{p}pr-sb,#{p}pr-sg", {"opacity": 1}, {"opacity": 1, "duration": .01}, ""), PULSE("w:Sun", "#{p}pr", 1, 1.03)],
      words=[("w:Sun", "THE SUN?", .5, .16, 1.0, "sun", (.5, .36), .85)]),
    # ---------------------------------------------------------------- PART 3: the Sun low and high; away from the Sun; the Earth spins
    S("gyard", YARD, "In the morning, the Sun is low in the sky. Look how long my shadow is!", part=3, trans="iris", tag="morning", pcam=YARDP, props=[ysh(1.5), MORN], cam2=W(YARD, .94),
      fx=[SHADE("w:long", "#{p}gs", .6, 1.0, 1.0), HOP("w:long")], words=[("w:long", "LONG!", .72, .2, 1.1, "sun", (.5, .36), .9)]),
    S("glab", (GX, 640, 1400), "Stretch up long and tall, like a morning shadow!", part=3, q=True, tag="stretch", pause=1.4, pcam=GP("glab"),
      fx=UP("w:Stretch", 2.4) + [("to", "w:tall,", "#{p}gizmo-body", {"scaleY": 1.12, "svgOrigin": "0 0", "duration": .4, "yoyo": True, "repeat": 1, "repeatDelay": 1.0}, "Gizmo stretches tall")],
      words=[("w:tall,", "TALL!", .2, .3, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", (960, 560, 1600), "At noon, the Sun is high in the sky. Is the shadow long, or short?", part=3, q=True, tag="question 6", pause=3.2, pcam=PBOARD, cam2=(960, 560, 1700), props=[b_sun()],
      fx=[ON(0.2, "#{p}sd-s1", "the Sun high in the sky"), ("signs", "w:long,", ["LONG", "SHORT"], 1, "wait:2.0")]),
    S("paper_gz", (960, 560, 1250), "Short! When the Sun is high, shadows are much shorter.", part=3, tag="short", pcam=(960, 720, 1500), cam2=(960, 570, 1200), pcam2=(960, 720, 1450), props=[b_sun()],
      fx=[("fromto", 0, "#{p}sd-s1", {"opacity": 1}, {"opacity": 1, "duration": .01}, ""), ON("w:Short!", "#{p}sd-h1", "a short shadow")], words=[("w:shorter.", "SHORT!", .78, .16, 1.0, "sun", (.5, .68), .85)]),
    S("glab", GCAM("glab", 1150), "Now curl up small, like a noon shadow!", part=3, q=True, tag="curl", pause=1.4, pcam=GPL("glab"), fx=[CURL("w:curl", 1.6)],
      words=[("w:small,", "SMALL!", .82, .62, .9, "sun", (.5, .67), .8)]),
    S("gyard", (1000, 600, 1800), "In the evening, the Sun is low again. My shadow is long again!", part=3, tag="evening", pcam=(EVEX - 200, 600, 1800), props=[ysh(1.5, -1, EVEX), EVE], cam2=W((1000, 600, 1800), .94),
      move={"gizmo": (EVEX, YY, YS)}, fx=[SHADE("w:long", "#{p}gs", .5, 1.0, 1.0), HOP("w:again!")], words=[("w:again!", "LONG AGAIN!", .3, .2, .95, "sun", (.5, .36), .8)]),
    S("paper_gz", (960, 580, 1600), "Which way does the shadow point? Away from the Sun, or toward it?", part=3, q=True, tag="question 7", pause=3.2, pcam=PBOARD, cam2=(960, 580, 1500), props=[b_sun()],
      fx=[ON(0.2, "#{p}sd-s2", "the Sun low on the right"), ("signs", "w:Away", ["AWAY", "TOWARD"], 0, "wait:2.0")]),
    S("paper_gz", W(BOARD, .92), "Away from the Sun! A shadow always points away from the Sun.", part=3, tag="away", pcam=PBOARD, cam2=W(BOARD, .84), props=[b_sun()],
      fx=[("fromto", 0, "#{p}sd-s2", {"opacity": 1}, {"opacity": 1, "duration": .01}, ""), ON("w:Away", "#{p}sd-h2", "the shadow points away from the Sun")],
      words=[("w:points", "AWAY!", .78, .16, 1.0, "sun", (.5, .36), .85)]),
    S("gyard", (960, 560, 1920), "All day long, the Sun seems to move across the sky, and shadows move too!", part=3, tag="all day", pcam=(960, 600, 2000), props=[ysh(1.5, 1, 960), ysun(250, 520, .5, px=600)],
      move={"gizmo": (960, YY, YS)}, cam2=W((960, 560, 1920), 1.0),
      fx=[SUNMOVE(0.3, "#{p}su", 2.6, 1420, -700, "the Sun climbs high"), SUNMOVE(3.0, "#{p}su", 2.6, 1420, 700, "the Sun goes down on the other side"),
          ("to", 0.3, "#{p}gs-sh", {"keyframes": [{"scaleX": .2, "svgOrigin": "0 0", "duration": 2.6}, {"scaleX": -.2, "svgOrigin": "0 0", "duration": .1}, {"scaleX": -1, "svgOrigin": "0 0", "duration": 2.6}]}, "the shadow shrinks and swings to the other side")],
      words=[("w:move", "MOVE!", .5, .2, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", BOARD, "That is because the Earth is spinning, all day, and all night!", part=3, tag="the Earth spins", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_earth()],
      fx=[SPIN(0.1, "#{p}ea", 3)], words=[("w:spinning,", "SPIN!", .78, .2, 1.1, "sun", (.5, .36), .9)]),
    S("paper_gz", QCAM, "Is the Earth spinning right now? Yes, or no?", part=3, q=True, tag="question 8", pause=3.2, pcam=PBOARD, cam2=(960, 560, 1600), props=[b_earth()],
      fx=[SPIN(0.1, "#{p}ea", 3), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("paper_gz", (960, 640, 1150), "Yes! It turns all the way around, every day.", part=3, tag="every day", pcam=(960, 600, 1350), cam2=(960, 650, 1100), pcam2=(960, 610, 1300), props=[b_earth()],
      fx=[SPIN(0.1, "#{p}ea", 2)], words=[("w:every", "EVERY DAY!", .26, .16, .8, "sun", (.5, .36), .7)]),
    S("glab", (GX, 640, 1400), "Never look right at the Sun. Look down at your shadow instead!", part=3, q=True, tag="look down", pause=1.4, pcam=GP("glab"),
      fx=DOWN("w:Look", 2.0), words=[("w:down", "LOOK DOWN!", .82, .28, .9, "sun", (.5, .36), .75)]),
    S("gyard", GCAM("gyard", 1300), "With a grown-up, find your shadow in the morning, and again at noon. Did it change?", part=3, q=True, tag="find your shadow", pause=1.6, pcam=(YX + 160, 600, 1500),
      props=[ysh(1.5)], fx=[SHADE("w:noon.", "#{p}gs", 1.0, .25, 1.4, "the shadow gets short"), HOP("w:change?")], words=[("w:change?", "CHANGE?", .82, .2, .9, "sun", (.5, .36), .75)]),
    S("gbench", (900, 560, 1500), "Say it with me. Low Sun, long shadow!", part=3, q=True, tag="say it 3", pcam=GPL("gbench"), fx=[HOP("w:shadow!")],
      words=[("w:long", "LONG!", .78, .62, .9, "sun", (.5, .36), .75)]),
    S("paper_gz", BOARD, "Light, things in the way, and the Sun. That is where shadows come from!", part=3, tag="part 3 recap", pcam=PBOARD, props=[b_sun()],
      fx=[("fromto", 0, "#{p}sd-s0,#{p}sd-h0", {"opacity": 1}, {"opacity": 1, "duration": .01}, ""), PULSE("w:shadows", "#{p}sd-h0", 2, 1.03)],
      words=[("w:shadows", "SHADOWS!", .5, .16, 1.0, "sun", (.5, .36), .85)]),
    # ---------------------------------------------------------------- QUIZ + GOODBYE
    S("glab", WIDE, "Quiz time! Let's remember what we learned.", part=4, trans="iris", tag="quiz time", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=IDEA("w:Quiz"),
      words=[("w:Quiz", "QUIZ TIME!", .45, .16, 1.3, "sun", (.5, .36), 1.0)]),
    S("paper_gz", QCAM, "What makes a shadow? Blocked light, or a loud sound?", part=4, q=True, tag="quiz 1", pause=3.2, pcam=PBOARD, cam2=(960, 560, 1580), props=[b_tw("ball")],
      fx=[("signs", "w:Blocked", ["BLOCKED LIGHT", "A SOUND"], 0, "wait:2.0")]),
    S("paper_gz", TW_C, "Blocked light! The ball blocks it, and there is the shadow.", part=4, tag="quiz 1 answer", pcam=TW_CP, cam2=W(TW_C, .9), pcam2=W(TW_CP, .92), props=[b_tw("ball")],
      fx=[ON("w:there", "#{p}tw-shad", "the shadow appears")], words=[("w:shadow.", "SHADOW!", .5, .16, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", (960, 600, 1600), "Which makes a faint shadow? The clear glass, or the wooden block?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=(960, 470, 1750), cam2=(960, 600, 1500), pcam2=(960, 470, 1820),
      trans="iris", props=[b_pair()], fx=[("signs", "w:glass,", ["GLASS", "BLOCK"], 0, "wait:2.0")]),
    S("paper_gz", (960, 640, 1250), "The clear glass! It lets most of the light through.", part=4, tag="quiz 2 answer", pcam=(960, 580, 1450), cam2=(960, 650, 1150), pcam2=(960, 590, 1380), props=[b_pair()],
      fx=[ON("w:glass!", "#{p}pr-sg", "the glass's faint shadow"), ON("w:light", "#{p}pr-sb", "")], words=[("w:through.", "FAINT!", .7, .16, 1.0, "sun", (.5, .36), .85)]),
    S("gyard", YARD, "When the Sun is low, is your shadow long, or short?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=YARDP, props=[ysh(1.5), MORN], cam2=W(YARD, 1.04), trans="iris",
      fx=[SETSHADE("#{p}gs", .0), ("signs", "w:long,", ["LONG", "SHORT"], 0, "wait:2.0")]),
    S("gyard", GCAM("gyard", 1300), "Long! A low Sun makes a long shadow.", part=4, tag="quiz 3 answer", pcam=(YX + 160, 600, 1500), props=[ysh(1.5), MORN],
      fx=[SHADE(0.1, "#{p}gs", 0, 1.0, 1.6), HOP("w:long")], words=[("w:Long!", "LONG!", .82, .2, 1.0, "sun", (.5, .36), .85)]),
    S("gpark", GCAM("gpark", 1150), "Shadows come from blocked light. Thanks for exploring with me!", part=4, tag="goodbye", pcam=GP("gpark"),
      fx=[WAVE("w:Thanks", 5), HOP("w:exploring")], words=[("w:Thanks", "BYE-BYE!", .8, .3, 1.1, "pill", (.5, .36), .9)]),
    *gz_intro_shots(),      # the main intro again, as the last four shots
]
for _s in SHOTS:
    _s["who"] = "gizmo"        # Gizmo speaks every line, so his mouth moves
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)     # a picture board never drifts closer (zc_ep08)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)
    for _f in _s["fx"]:        # 9:16: a word never sits on the title band's second line
        if _f[0] == "word" and len(_f) > 3 and "p" in _f[3] and _s["pcam"]: _f[3]["p"]["y"] = max(_f[3]["p"]["y"], round(_s["pcam"][1] - .15 * _s["pcam"][2]))

SHORTS = [
    {"id": "gc_ep09_short1", "title": "How Is a Shadow Made? Gizmo Explains", "band": ("HOW IS A SHADOW", "MADE?"), "thumb_text": "BLOCKED!", "part": 1,
     "extra_first": [S("paper_gz", TW_C, "How is a shadow made? Watch this ball!", part=1, q=True, tag="hook: how a shadow is made", pcam=TW_CP, who="gizmo", pcam2=W(TW_CP, .9),
                       cam2=W(TW_C, .92), props=[b_tw("ball")], fx=[RAYS(0.2, "#{p}tw"), ON("w:ball!", "#{p}tw-shad", "the shadow appears")],
                       words=[("w:made?", "?", .2, .2, 1.8, "sun", (.22, .4), 1.2)])]},
    {"id": "gc_ep09_short2", "title": "Can Light Pass Through Glass? Gizmo Explains", "band": ("CAN LIGHT PASS", "IN GLASS?"), "thumb_text": "CLEAR!", "part": 2,
     "extra_first": [S("paper_gz", (960, 600, 1250), "Can light pass through glass? Let's see!", part=2, q=True, tag="hook: through glass", pcam=(1120, 600, 1300), who="gizmo", pcam2=(1120, 600, 1250),
                       cam2=(960, 610, 1150), props=[b_tw("glass")], fx=[RAYS(0.2, "#{p}tw")], words=[("w:glass?", "?", .2, .2, 1.8, "sun", (.22, .4), 1.2)])]},
    {"id": "gc_ep09_short3", "title": "Why Is My Shadow So Long? Gizmo Explains", "band": ("WHY SO LONG,", "SHADOW?"), "thumb_text": "LOW SUN!", "part": 3,
     "extra_first": [S("gyard", YARD, "Why is my shadow so long? Let's find out!", part=3, q=True, tag="hook: so long", pcam=YARDP, who="gizmo", pcam2=W(YARDP, 1.04),
                       cam2=W(YARD, .92), props=[ysh(1.5), MORN], fx=[SHADE(0.2, "#{p}gs", .3, 1.0, 1.6), HOP("w:long?")],
                       words=[("w:long?", "?", .5, .22, 1.8, "sun", (.5, .36), 1.2)])]},
]
for _sp in SHORTS:
    for _s in _sp["extra_first"]:
        for _f in _s["fx"]:
            if _f[0] == "word" and len(_f) > 3 and "p" in _f[3] and _s["pcam"]: _f[3]["p"]["y"] = max(_f[3]["p"]["y"], round(_s["pcam"][1] - .15 * _s["pcam"][2]))


# thumbnails (thumb.py): the example in the picture, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "gc_ep09": {"place": "gyard", "cam": (760, 760, 1250), "actors": [("gizmo", "gizmo", YX, YY, YS)],
                "props": [(lambda p: A.gzshadow(p, 1.5, 1), YX, YY + 4, YS), (G.warm_sun, 250, 520, .55)],
                "words": [("SO LONG!", 1100, 330, 190, "sun")]},
    "gc_ep09_short1": {"place": "paper_gz", "cam": (1080, 640, 1250), "actors": [],
                       "props": [(A.tw("ball", True), 960, 640, .9)],
                       "words": [("BLOCKED!", 540, 1620, 200, "sun")]},
    "gc_ep09_short2": {"place": "paper_gz", "cam": (960, 640, 1300), "actors": [],
                       "props": [(A.tw("glass", True), 960, 640, .9)],
                       "words": [("CLEAR!", 540, 1620, 230, "sun")]},
    "gc_ep09_short3": {"place": "gyard", "cam": (760, 740, 1500), "actors": [("gizmo", "gizmo", YX, YY, YS)],
                       "props": [(lambda p: A.gzshadow(p, 1.5, 1), YX, YY + 4, YS), (G.warm_sun, 250, 560, .55)],
                       "words": [("LOW", 540, 1450, 220, ""), ("SUN!", 540, 1690, 220, "sun")]},
}
