"""gc_ep10: "Why Does the Moon Change Shape?" - Gizmo Explains cartoon explainer (daily run, Dec 2 2026, session_014CFVfVv9yttgEVQvko89Hvv).
Gizmo hosts on the night hill, in his lab, at his bench, at the lab window at night, in the sunny yard and in the park ("beat" process).
Three parts, each cut whole into one Short: 1. the Moon does not make its own light: sunlight shines on it and bounces off; the Sun always lights
one half of the Moon; the Moon's shape is not changing; 2. the Moon travels around the Earth, so we see a different amount of its lit half each
night: new Moon (we cannot see it), crescent, half, gibbous, full Moon (the whole lit side); getting bigger is called waxing; 3. after the full
Moon the lit part we see gets smaller (waning), back to a new Moon; from one new Moon to the next takes about 29 and a half days, about a month;
the Moon is often seen in the daytime too, faint and pale.

FACTS, read at the source on Dec 2 2026 (pages read in full in this session by the page reader; quotes copied from the page text, under 125 characters):
 [NSP1] NASA Space Place, "What Are the Moon's Phases?" (spaceplace.nasa.gov/moon-phases/en/):
   "The Moon does not produce its own light."   "sunlight reflecting off of the Moon's surface."
   "it always illuminates, or lights up, one half of the Moon"
   "our view of the illuminated part of the Moon changes each night, depending on where the Moon is in its orbit"
   phase names "New", "Waxing Crescent", "First Quarter", "Waxing Gibbous", "Full", "Waning Gibbous", "Third Quarter", "Waning Crescent"
   "We cannot see the Moon when it is a new moon."   "We can see the Moon completely illuminated during full moons."
   "it takes about 29.5 days to go from one new moon to the next new moon."
   "Waxing means it is getting bigger."   "Waning means it is getting smaller."
   "The shape of the Moon isn't changing throughout the month."
 [NSM] NASA Science, "Moon Phases" (science.nasa.gov/moon/moon-phases/):
   "The Sun always illuminates half of the Moon while the other half remains dark"
   "how much we are able to see of that illuminated half changes as the Moon travels through its orbit."
   "The cycle repeats about once a month (every 29.5 days)."
   "it's often visible during the day as a faint, pale presence."
 [NSP2] NASA Space Place, "All About the Moon" (spaceplace.nasa.gov/all-about-the-moon/en/):
   "The Moon does not shine with its own light. It simply reflects light coming from the Sun."
   "we see different parts of the Moon lit up by the Sun as the Moon travels in its orbit."
   "from a tiny sliver to a half moon to a full moon and back again."
 Said as: the Moon does not make its own light; sunlight shines on it and bounces off ("reflects", said as "bounces off"); the Sun always lights
 up one half of the Moon, the other half stays dark; the Moon's shape is not changing; the Moon travels around the Earth; as it travels, we see a
 different amount of its lit half; at a new Moon we cannot see it; then a thin crescent, then a half Moon, then more, then the full Moon, all lit
 up; getting bigger is called waxing, getting smaller is called waning; about 29 and a half days from one new Moon to the next, about a month;
 the Moon can often be seen in the daytime, faint and pale.
 Not said (no page read today says it, or it could not be read): any distance to the Moon; that the Moon is a ball (the pages say its shape does
 not change, not what shape it is: said as "the whole Moon is still there"); how many days between the phases; the 27-day orbit (not needed);
 the Sun-safety rule (the UCAR page could not be loaded today: the Sun is never shown in the daytime-Moon shots and nobody is told to look
 toward it); Royal Museums Greenwich (did not load).
 Pictures that are ours, not facts: the drawn sunbeams, the faint dashed outline of the dark part of the Moon, the view from above of the
 Moon's path with eight Moons on it (not to scale).
 Safe: nothing hot, no climbing, no flashlight in the eyes; the things to do are holding the arms out wide, drawing a circle in the air, curling
 up small, and looking at the Moon at night with a grown-up.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit
import art_gizmo as G
import art_gc_ep03 as A3      # registers gpark
import art_gc_ep04 as A4      # the lab window at night
import art_gc_ep09 as A9      # registers gyard
import art_gc_ep10 as A
from art_gizmo import NAVY, SUN
from kit import Kit, S, prop, W
from intro_gizmo import GZ_INTRO_STAGES, gz_intro_shots      # Gizmo's main intro (owner, Nov 21 2026 12:18 PM: "amazing emplement on every new video")
from episodes.gc_ep01 import WAVE, IDEA, ARMS, UP, DOWN, WIDEARMS, CURL, HOP, PULSE, OFF, ON

BOILER = ("Gizmo Explains makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 4-8. "
          "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.")
SRC = ("WHERE THE FACTS COME FROM\nNASA Space Place (What Are the Moon's Phases?; All About the Moon), NASA Science (Moon Phases).")
EP = {"id": "gc_ep10", "nest": True, "beat": True, "voice": "am_michael", "speed": 0.85, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0, "wm": "brand/gizmo",      # Gizmo's OWN main intro (intro_gizmo.py): after the hook and as the last four shots
      "cast": {"gizmo": {"voice": "am_michael", "speed": 0.85}},
      "title": "Why Does the Moon Change Shape? Gizmo Explains", "thumb_text": "SO THIN!", "series": "Gizmo Explains",
      "description": ("Why does the Moon change shape? Gizmo the robot watches the Moon from his night hill and finds out that the Moon does not "
                      "make its own light, that the Sun always lights up one half of it, and that as the Moon travels around the Earth we see a "
                      "different part of that lit half each night. A gentle science lesson for ages 4-8 with questions to answer, things to try "
                      "and a quiz at the end.\n"
                      "Kids learn that sunlight shines on the Moon and bounces off, that the Moon's shape is not really changing, the names new "
                      "Moon, crescent, half Moon and full Moon, that waxing means getting bigger and waning means getting smaller, that the whole "
                      "cycle takes about 29 and a half days, about a month, and that the Moon can often be seen in the daytime too.\n\n"
                      + BOILER + "\n\n" + SRC),
      "tags": ["why does the moon change shape", "moon phases for kids", "phases of the moon", "new moon full moon", "waxing and waning",
               "moon for kids", "science for kids", "space for kids", "Gizmo Explains", "Gizmo the robot", "preschool science", "kindergarten science"]}

GX, GY, GS = 700, 900, .7
NX, NY, NS = 560, 900, .6        # the night hill: where Gizmo stands
STAGES = {"glab": [("gizmo", "gizmo", GX, GY, GS)],
          "gbench": [("gizmo", "gizmo", 520, 860, .66)],
          "gpark": [("gizmo", "gizmo", 470, 960, .6)],
          "gnight": [("gizmo", "gizmo", NX, NY, NS)],
          "gyard": [("gizmo", "gizmo", 560, 900, .6)],
          "gwindow": [("gizmo", "gizmo", 700, 900, .6)], **GZ_INTRO_STAGES}     # never in the picture at the window (hidden there)
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
GP = lambda place: WV(place, ["gizmo"], floor=.72, top=.42)
GPL = lambda place: WV(place, ["gizmo"], floor=.62, top=.42)        # Gizmo smaller: room for a word under him
GCAM = lambda place, w=1000: C(place, "gizmo", "all", w)


# ------------------------------------------------------------------ moves
def PH(at, sel, frm, to, d=.6, what="the Moon's lit part changes"):
    """A moonset (art_gc_ep10.moonset) fades from phase frm to phase to."""
    return [("to", at, f"{sel}-p{frm}", {"opacity": 0, "duration": d}, what), ("to", at, f"{sel}-p{to}", {"opacity": 1, "duration": d}, "")]
def PHSEQ(at, sel, phases, step=1.0, what="the Moon's lit part changes night by night"):
    """Phase after phase, one every `step` seconds, starting at time `at` (a number)."""
    out = []
    for i in range(len(phases) - 1): out += PH(round(at + i * step, 2), sel, phases[i], phases[i + 1], .45, what if i == 0 else "")
    return out
def SETPH(sel, ph):
    return [("fromto", 0, ",".join(f"{sel}-p{k}" for k in range(8) if k != ph), {"opacity": 0}, {"opacity": 0, "duration": .01}, ""),
            ("fromto", 0, f"{sel}-p{ph}", {"opacity": 1}, {"opacity": 1, "duration": .01}, "")]
def RAYS(at, sel, what="sunbeams travel to the Moon"):
    return ("fromto", at, sel + "-rays > path", {"opacity": 0}, {"opacity": .9, "duration": .3, "stagger": .18}, what)
def ORBIT(at, sel, steps=8, d=.7, what="the ring goes around, Moon by Moon"):
    k = [{"rotation": 45 * (i + 1), "svgOrigin": "0 0", "duration": d, "ease": "power1.inOut"} for i in range(steps)]
    return ("to", at, sel + "-spin", {"keyframes": k}, what)
def HL(at, sel, frm, to, d=.5, gap=150, what="the ring moves to the next Moon"):
    return ("fromto", at, sel + "-hl", {"x": frm * gap}, {"x": to * gap, "duration": d * max(1, abs(to - frm)), "ease": "power1.inOut"}, what)
def HLSET(sel, i, gap=150): return ("fromto", 0, sel + "-hl", {"x": i * gap}, {"x": i * gap, "duration": .01}, "")
def CIRCLE(at, what="Gizmo draws a circle in the air"):
    k = [{"rotation": r, "svgOrigin": "120 120", "duration": .35} for r in (-50, -84, -50, -20, -50, -84, -50, -20)] + [{"rotation": 0, "svgOrigin": "120 120", "duration": .3}]
    return ("to", at, "#{p}gizmo-ar", {"keyframes": k}, what)


# ------------------------------------------------------------------ places, cameras, props
# the night hill: Gizmo at x 560, the grass from y 800; the Moon is a prop up on the right
NIGHT = (900, 560, 1800); NIGHTP = (760, 560, 1800)
def nmoon(show=1, x=1350, y=330, s=.85, name="mn"): return prop(name, A.ms(show), x, y, s, p=(1120, 470, .7))
NMOON = (1350, 300, 1000); NMOONP = (1250, 470, 1200)       # close on the Moon

# the picture board: props between the signs and the caption (their tops below about 0.35 of the view)
BOARD = (960, 540, 1500); PBOARD = (960, 470, 1700)
QCAM = (960, 560, 1500)
def b_moon(show=1, name="bm"): return prop(name, A.ns(show), 960, 650, .9, p=(960, 720, .8))
def b_sun(): return prop("sm", A.sunmoon, 960, 650, .95, p=(990, 720, .68))
def b_orbit(): return prop("ob", A.orbit, 960, 600, .75, p=(990, 720, .6))
def b_row(): return prop("rw", A.moonrow, 960, 600, 1.05, p=(960, 720, .7))
MCLOSE = (960, 650, 1150); MCLOSEP = (960, 690, 1300)       # close on the board Moon

# the lab window at night (art_gc_ep04.night covers the window, centre (960, 350))
WINW = (960, 480, 1700); WINP = (1060, 520, 1500)
def wnight(): return prop("wn", A4.night, 960, 350, 1.0)

# the sunny yard: a pale daytime Moon high on the right, no Sun in the picture
YARD = (900, 600, 1800); YARDP = (760, 600, 1800)
def dmoon(): return prop("dm", A.ms(2, ghost=False, day=True), 1400, 330, .7, p=(1100, 430, .65))

SHOTS = [
    # ---------------------------------------------------------------- HOOK
    S("gnight", NIGHT, "Why does the Moon change shape? Tonight, it is thin, like a smile!", q=True, tag="hook: the thin Moon", pcam=NIGHTP, props=[nmoon(1)], cam2=W(NIGHT, .92),
      fx=[PULSE("w:thin,", "#{p}mn-p1", 2, 1.06), HOP("w:smile!")], words=[("w:shape?", "?", .5, .22, 2.0, "sun", (.5, .36), 1.3)]),
    S("gnight", NMOON, "But on other nights, it is big and round!", tag="hook: the full Moon", pcam=NMOONP, hide=["gizmo"], props=[nmoon(1)], cam2=W(NMOON, .9),
      fx=PH("w:big", "#{p}mn", 1, 4, 1.0, "the Moon becomes full"), words=[("w:round!", "ROUND!", .3, .2, 1.1, "sun", (.5, .36), .9)]),
    S("glab", (GX, 640, 1000), "Hi! I'm Gizmo. Let's find out why the Moon changes shape!", tag="hook: Gizmo", pcam=GP("glab"), fx=[WAVE("w:Hi!"), HOP("w:find")],
      words=[("w:Gizmo.", "GIZMO", .78, .3, 1.1, "pill", (.5, .36), .9)]),
    # ---------------------------------------------------------------- MAIN INTRO (right after the hook; again as the last four shots)
    *gz_intro_shots(),
    S("glab", WIDE, "Welcome to my lab, Moon watchers!", trans="iris", tag="lab wide", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=[WAVE("w:Welcome", 4)],
      words=[("w:lab,", "HELLO!", .74, .5, 1.2, "pill", (.5, .36), 1.0)]),
    S("gnight", (960, 560, 1920), "Today, we find out what the Moon is really doing, up in the sky!", tag="night wide", pcam=NIGHTP, props=[nmoon(2)], cam2=W((960, 560, 1920), 1.0),
      fx=[WAVE("w:Today,", 2), PULSE("w:Moon", "#{p}mn-p2", 2, 1.05)], words=[("w:really", "REALLY?", .4, .2, 1.0, "sun", (.5, .36), .85)]),
    # ---------------------------------------------------------------- PART 1: sunlight on the Moon; half is lit; the shape is not changing
    S("gnight", NIGHT, "Look how the Moon glows at night. But does the Moon make its own light?", part=1, tag="the glow", pcam=NIGHTP, props=[nmoon(4)], cam2=W(NIGHT, .94),
      fx=ARMS("w:Look", 0, -70, 1.6, "Gizmo points to the Moon") + [PULSE("w:glows", "#{p}mn-p4", 2, 1.05)], words=[("w:own", "ITS OWN?", .4, .2, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", QCAM, "Does the Moon make its own light? Yes, or no?", part=1, q=True, tag="question 1", pause=3.2, pcam=PBOARD, cam2=(960, 560, 1600), props=[b_moon(4)],
      fx=[PULSE(0.4, "#{p}bm-ms-p4", 2, 1.04), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:2.0")]),
    S("paper_gz", BOARD, "No! The Moon does not make its own light. Sunlight shines on it, and bounces off.", part=1, tag="sunlight", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_sun()],
      fx=[OFF("#{p}sm-rays > path"), RAYS("w:Sunlight", "#{p}sm"), PULSE("w:bounces", "#{p}sm-lit", 2, 1.04)], words=[("w:Sunlight", "SUNLIGHT!", .5, .16, 1.0, "sun", (.5, .36), .85)]),
    S("gnight", NMOON, "So moonlight is really sunlight, bouncing off the Moon!", part=1, tag="moonlight", pcam=NMOONP, hide=["gizmo"], props=[nmoon(4)], cam2=W(NMOON, .9),
      fx=[PULSE("w:sunlight,", "#{p}mn-p4", 2, 1.06)], words=[("w:sunlight,", "SUNLIGHT!", .3, .2, .95, "sun", (.5, .36), .8)]),
    S("glab", (GX, 640, 1400), "Hold your arms out wide, like the shining Sun!", part=1, q=True, tag="arms wide", pause=2.4, pcam=GP("glab"),
      fx=WIDEARMS("w:Hold", 2.6) + [HOP("w:Sun!")], words=[("w:Sun!", "SHINE!", .22, .3, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", W(BOARD, .92), "The Sun always lights up one half of the Moon. The other half stays dark.", part=1, tag="one half", pcam=PBOARD, cam2=W(BOARD, .84), props=[b_sun()],
      fx=[ON("w:half", "#{p}sm-half", "HALF marks the lit half"), PULSE("w:dark.", "#{p}sm-moon", 1, 1.03)], words=[("w:dark.", "DARK!", .84, .2, .9, "sun", (.5, .36), .8)]),
    S("paper_gz", (960, 600, 1600), "How much of the Moon does the Sun light up? Half, or all of it?", part=1, q=True, tag="question 2", pause=3.2, pcam=(960, 470, 1750), cam2=(960, 600, 1500), pcam2=(960, 470, 1820),
      props=[b_sun()], fx=[("signs", "w:Half,", ["HALF", "ALL"], 0, "wait:2.0")]),
    S("paper_gz", (960, 620, 1450), "Half! Always the half that faces the Sun.", part=1, tag="half answer", pcam=(1150, 650, 1300), cam2=(980, 620, 1380), pcam2=(1150, 650, 1250), props=[b_sun()],
      fx=[ON("w:Half!", "#{p}sm-half", "HALF marks the lit half"), PULSE("w:faces", "#{p}sm-lit", 2, 1.04), PULSE("w:Sun.", "#{p}sm-sun", 1, 1.06)]),
    S("gwindow", WINW, "From my window, I can see the Moon. Tonight, it looks thin.", part=1, tag="the window", pcam=WINP, hide=["gizmo"], props=[wnight()], cam2=W(WINW, .92),
      words=[("w:thin.", "THIN!", .3, .2, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", MCLOSE, "Here is a secret. The Moon's shape is not changing at all!", part=1, tag="secret", pcam=MCLOSEP, cam2=W(MCLOSE, .9), pcam2=W(MCLOSEP, .92), props=[b_moon(1)],
      fx=[PULSE("w:shape", "#{p}bm-ms-base", 2, 1.04)], words=[("w:secret.", "SECRET!", .5, .16, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", QCAM, "When the Moon looks thin, is the whole Moon still there? Yes, or no?", part=1, q=True, tag="question 3", pause=3.2, pcam=PBOARD, cam2=(960, 560, 1400), props=[b_moon(1)],
      fx=[PULSE(0.4, "#{p}bm-ms-p1", 2, 1.04), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("paper_gz", W(BOARD, .94), "Yes! The whole Moon is still there. We only see a little of its lit half.", part=1, tag="still there", pcam=PBOARD, cam2=W(BOARD, .86), props=[b_moon(1)],
      fx=[PULSE("w:whole", "#{p}bm-ms-base", 2, 1.05), PULSE("w:little", "#{p}bm-ms-p1", 2, 1.05)], words=[("w:whole", "ALL THERE!", .5, .16, .95, "sun", (.5, .36), .8)]),
    S("gnight", NMOON, "So the Moon is not really getting thin. It only looks that way!", part=1, tag="looks that way", pcam=NMOONP, hide=["gizmo"], props=[nmoon(1)], cam2=W(NMOON, .9),
      fx=[PULSE("w:looks", "#{p}mn-p1", 2, 1.06)], words=[("w:looks", "IT LOOKS!", .3, .2, .95, "sun", (.5, .36), .8)]),
    S("gbench", (900, 560, 1500), "Say it with me, friends. The Sun lights up the Moon!", part=1, q=True, tag="say it", pcam=GPL("gbench"), fx=[HOP("w:Moon!")],
      words=[("w:Sun", "SUN!", .78, .62, .9, "sun", (.5, .36), .75)]),
    S("paper_gz", BOARD, "Half of the Moon is always lit. So why do we see different shapes? Let's see!", part=1, tag="part 1 recap", pcam=PBOARD, props=[b_sun()],
      fx=[RAYS(0.3, "#{p}sm"), ON("w:Half", "#{p}sm-half", "")], words=[("w:why", "WHY?", .5, .16, 1.1, "sun", (.5, .36), .9)]),
    # ---------------------------------------------------------------- PART 2: the Moon goes around the Earth; new to full; waxing
    S("paper_gz", BOARD, "The Moon travels around the Earth, around and around.", part=2, trans="iris", tag="the path", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_orbit()],
      fx=[ORBIT(0.3, "#{p}ob", 8, .55)], words=[("w:around", "AROUND!", .5, .16, 1.0, "sun", (.5, .36), .85)]),
    S("glab", (GX, 640, 1400), "Draw a big circle in the air, like the Moon going around!", part=2, q=True, tag="draw a circle", pause=1.6, pcam=GP("glab"),
      fx=[CIRCLE("w:Draw"), HOP("w:around!")], words=[("w:circle", "CIRCLE!", .22, .3, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", W(BOARD, .94), "As it travels, we see a different part of its lit half, every night.", part=2, tag="different part", pcam=PBOARD, cam2=W(BOARD, .86), props=[b_orbit()],
      fx=[ORBIT("w:travels,", "#{p}ob", 4, .7)], words=[("w:different", "EACH NIGHT!", .5, .16, .95, "sun", (.5, .36), .8)]),
    S("paper_gz", MCLOSE, "Sometimes, we cannot see the lit half at all.", part=2, tag="no lit part", pcam=MCLOSEP, cam2=W(MCLOSE, .9), pcam2=W(MCLOSEP, .92), props=[b_moon(0)],
      fx=[PULSE("w:cannot", "#{p}bm-ms-base", 2, 1.04)], words=[("w:cannot", "HIDDEN!", .5, .16, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", QCAM, "What is it called? A new Moon, or a full Moon?", part=2, q=True, tag="question 4", pause=3.2, pcam=PBOARD, cam2=(960, 560, 1650), props=[b_moon(0)],
      fx=[("signs", "w:new", ["NEW MOON", "FULL MOON"], 0, "wait:2.0")]),
    S("paper_gz", W(BOARD, .94), "A new Moon! We cannot see the Moon when it is a new Moon.", part=2, tag="new moon", pcam=PBOARD, cam2=W(BOARD, .86), props=[b_moon(0)],
      fx=[PULSE("w:cannot", "#{p}bm-ms-base", 2, 1.04)], words=[("w:new:1", "NEW MOON!", .5, .16, .95, "sun", (.5, .36), .8)]),
    S("paper_gz", MCLOSE, "Then, a thin sliver of light shows. It is called a crescent!", part=2, tag="crescent", pcam=MCLOSEP, cam2=W(MCLOSE, .9), pcam2=W(MCLOSEP, .92), props=[b_moon(0)],
      fx=PH("w:sliver", "#{p}bm-ms", 0, 1, .8, "a thin crescent appears"), words=[("w:crescent!", "CRESCENT!", .5, .16, .95, "sun", (.5, .36), .8)]),
    S("paper_gz", W(BOARD, .92), "Next, we see half of its face lit up. A half Moon!", part=2, tag="half moon", pcam=(960, 700, 1200), pcam2=(960, 700, 1120), cam2=W(BOARD, .84), props=[b_moon(1)],     # 9:16 push-in: Short 2 render 1 had 8.8 s with no change here (pace_check)
      fx=PH("w:half:1", "#{p}bm-ms", 1, 2, .8, "the Moon is half lit"), words=[("w:Moon!", "HALF MOON!", .5, .16, .95, "sun", (.5, .36), .8)]),
    S("paper_gz", QCAM, "Look, crescent, then half. Is the lit part getting bigger, or smaller?", part=2, q=True, tag="question 5", pause=3.2, pcam=PBOARD, cam2=(960, 560, 1600), props=[b_moon(1)],
      fx=PH("w:crescent,", "#{p}bm-ms", 1, 1, .1, "") + PH("w:half.", "#{p}bm-ms", 1, 2, .6, "crescent, then half") + [("signs", "w:bigger,", ["BIGGER", "SMALLER"], 0, "wait:2.0")]),
    S("paper_gz", (960, 650, 1300), "Bigger! When it gets bigger, we say the Moon is waxing.", part=2, tag="waxing", pcam=(960, 640, 1450), cam2=(960, 650, 1200), pcam2=(960, 640, 1400), props=[b_moon(2)],
      fx=PH("w:bigger,", "#{p}bm-ms", 2, 3, .8, "the lit part grows"), words=[("w:waxing.", "WAXING!", .5, .16, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", MCLOSE, "Now, more than half is lit. This shape is called gibbous!", part=2, tag="gibbous", pcam=MCLOSEP, cam2=W(MCLOSE, .9), pcam2=W(MCLOSEP, .92), props=[b_moon(3)],
      fx=[PULSE("w:more", "#{p}bm-ms-p3", 2, 1.05)], words=[("w:gibbous!", "GIBBOUS!", .5, .16, .95, "sun", (.5, .36), .8)]),
    S("paper_gz", MCLOSE, "It keeps growing, until we see the whole lit side. A full Moon!", part=2, tag="full moon", pcam=MCLOSEP, cam2=W(MCLOSE, .9), pcam2=W(MCLOSEP, .92), props=[b_moon(3)],
      fx=PH("w:until", "#{p}bm-ms", 3, 4, .8, "the Moon is full"), words=[("w:full", "FULL MOON!", .5, .16, .95, "sun", (.5, .36), .8)]),
    S("gnight", (960, 560, 1920), "Look at the full Moon tonight. So round, and so bright!", part=2, trans="iris", tag="full moon night", pcam=NIGHTP, props=[nmoon(4)], cam2=W((960, 560, 1920), 1.0),
      fx=ARMS("w:Look", 0, -70, 1.6, "Gizmo points to the full Moon") + [PULSE("w:bright!", "#{p}mn-p4", 2, 1.05), HOP("w:bright!")], words=[("w:round,", "SO BRIGHT!", .4, .2, .95, "sun", (.5, .36), .8)]),
    S("glab", GCAM("glab", 1150), "Make a big round full Moon with your arms!", part=2, q=True, tag="arms full moon", pause=1.4, pcam=GPL("glab"),
      fx=UP("w:Make", 2.4) + [HOP("w:arms!")], words=[("w:round", "ROUND!", .82, .62, .9, "sun", (.5, .67), .8)]),
    S("paper_gz", BOARD, "When the Moon is on the far side of the Earth from the Sun, we see its whole lit half.", part=2, tag="far side", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_orbit()],
      fx=[("fromto", 0.2, "#{p}ob-spin", {"rotation": 180, "svgOrigin": "0 0"}, {"rotation": 360, "svgOrigin": "0 0", "duration": 2.4, "ease": "power1.inOut"}, "the ring goes from the new Moon to the far side"), PULSE("w:whole", "#{p}ob-spin", 2, 1.05)], words=[("w:whole", "ALL LIT!", .5, .16, 1.0, "sun", (.5, .36), .85)]),
    S("gbench", (900, 560, 1500), "Say it with me, friends. New Moon, full Moon!", part=2, q=True, tag="say it 2", pcam=GPL("gbench"), fx=[HOP("w:New"), HOP("w:full")],
      words=[("w:full", "FULL!", .78, .62, .9, "sun", (.5, .36), .75)]),
    S("paper_gz", BOARD, "From new Moon to full Moon, the lit part we see grows. And then what happens?", part=2, tag="part 2 recap", pcam=PBOARD, props=[b_row()],
      fx=[HL(0.3, "#{p}rw", 0, 4, .55)], words=[("w:then", "THEN?", .5, .16, 1.1, "sun", (.5, .36), .9)]),
    # ---------------------------------------------------------------- PART 3: waning, the month, the daytime Moon
    S("paper_gz", BOARD, "After the full Moon, the lit part we see gets smaller, night after night.", part=3, trans="iris", tag="smaller", pcam=PBOARD, cam2=W(BOARD, .96), props=[b_row()],
      fx=[HLSET("#{p}rw", 4), HL("w:smaller,", "#{p}rw", 4, 7, .6)], words=[("w:smaller,", "SMALLER!", .5, .16, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", QCAM, "When the Moon gets smaller, is it waxing, or waning?", part=3, q=True, tag="question 6", pause=3.2, pcam=PBOARD, cam2=(960, 560, 1650), props=[b_moon(5)],
      fx=PH(0.4, "#{p}bm-ms", 5, 6, .8, "the lit part shrinks") + [("signs", "w:waxing,", ["WAXING", "WANING"], 1, "wait:2.0")]),
    S("paper_gz", (960, 650, 1300), "Waning! Waning means it is getting smaller.", part=3, tag="waning", pcam=(960, 640, 1450), cam2=(960, 650, 1200), pcam2=(960, 640, 1400), props=[b_moon(6)],
      fx=PH("w:getting", "#{p}bm-ms", 6, 7, .8, "the lit part shrinks"), words=[("w:Waning!", "WANING!", .5, .16, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", BOARD, "The Moon keeps going around, so we see less and less of its lit half.", part=3, tag="less and less", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_orbit()],
      fx=[ORBIT("w:going", "#{p}ob", 3, .7)],
      words=[("w:less:2", "LESS!", .5, .16, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", MCLOSE, "Half again, then a thin crescent, then a new Moon, once more.", part=3, tag="back to new", pcam=MCLOSEP, cam2=W(MCLOSE, .9), pcam2=W(MCLOSEP, .92), props=[b_moon(6)],
      fx=PH("w:crescent,", "#{p}bm-ms", 6, 7, .6, "a thin crescent") + PH("w:new", "#{p}bm-ms", 7, 0, .6, "a new Moon"), words=[("w:once", "AGAIN!", .5, .16, 1.0, "sun", (.5, .36), .85)]),
    S("glab", GCAM("glab", 1150), "Curl up small, like a thin crescent Moon!", part=3, q=True, tag="curl", pause=1.4, pcam=GPL("glab"), fx=[CURL("w:Curl", 1.6)],
      words=[("w:small,", "SMALL!", .82, .62, .9, "sun", (.5, .67), .8)]),
    S("paper_gz", BOARD, "From one new Moon to the next takes about twenty nine and a half days.", part=3, tag="the days", pcam=PBOARD, cam2=W(BOARD, .96), props=[b_row()],
      fx=[HL(0.3, "#{p}rw", 0, 7, .4), PULSE("w:half", "#{p}rw-back", 2, 1.04)], words=[("w:days.", "29 AND A HALF!", .5, .16, .85, "sun", (.5, .36), .7)]),
    S("paper_gz", QCAM, "Is that about a month, or about a day?", part=3, q=True, tag="question 7", pause=3.2, pcam=PBOARD, cam2=(960, 560, 1600), props=[b_row()],
      fx=[HLSET("#{p}rw", 0), ("signs", "w:month,", ["A MONTH", "A DAY"], 0, "wait:2.0")]),
    S("paper_gz", BOARD, "About a month! Then the Moon starts it all over again.", part=3, tag="a month", pcam=PBOARD, cam2=W(BOARD, .96), props=[b_row()],
      fx=[ON("w:month!", "#{p}rw-lab", "ABOUT A MONTH"), PULSE("w:again.", "#{p}rw-back", 2, 1.05)]),
    S("gyard", YARD, "Here is a surprise. You can often see the Moon in the daytime, too!", part=3, trans="iris", tag="daytime moon", pcam=YARDP, props=[dmoon()], cam2=W(YARD, .94),
      fx=IDEA("w:surprise.") + [PULSE("w:daytime,", "#{p}dm-p2", 2, 1.06)], words=[("w:daytime,", "DAYTIME!", .4, .2, 1.0, "sun", (.5, .36), .85)]),
    S("gyard", (1350, 300, 1100), "Does the Moon look bright, or faint and pale, in the blue sky?", part=3, q=True, tag="question 8", pause=3.2, pcam=(1150, 420, 1300), hide=["gizmo"], props=[dmoon()], cam2=(1350, 300, 1000),
      fx=[("signs", "w:bright,", ["BRIGHT", "PALE"], 1, "wait:2.0")]),
    S("gyard", GCAM("gyard", 1500), "Faint and pale! It is often there in the day, if you look.", part=3, tag="pale", pcam=(760, 600, 1800), props=[dmoon()],
      fx=[PULSE("w:pale!", "#{p}dm-p2", 2, 1.06), HOP("w:look.")], words=[("w:pale!", "PALE!", .25, .2, 1.0, "sun", (.5, .36), .85)]),
    S("gyard", (1300, 420, 1100), "Look, today the daytime Moon is a half Moon!", part=3, tag="daytime half", pcam=(1150, 560, 1300), hide=["gizmo"], props=[dmoon()], cam2=W((1300, 420, 1100), .9),
      fx=[PULSE("w:half", "#{p}dm-p2", 2, 1.06)], words=[("w:half", "HALF!", .25, .2, 1.0, "sun", (.5, .36), .85)]),
    S("gnight", NIGHT, "With a grown-up, look at the Moon each night for a week. Does it change?", part=3, q=True, tag="watch the moon", pause=1.6, pcam=NIGHTP, props=[nmoon(1)], cam2=W(NIGHT, .94),
      fx=PHSEQ(2.0, "#{p}mn", [1, 2, 3], 1.4) + [HOP("w:change?")], words=[("w:change?", "CHANGE?", .4, .2, .9, "sun", (.5, .36), .75)]),
    S("gbench", (900, 560, 1500), "Say it with me. Waxing grows, waning shrinks!", part=3, q=True, tag="say it 3", pcam=GPL("gbench"), fx=[HOP("w:grows,"), HOP("w:shrinks!")],
      words=[("w:shrinks!", "SHRINKS!", .78, .62, .9, "sun", (.5, .36), .75)]),
    S("paper_gz", BOARD, "The Sun lights it, the Moon goes around, and we see a different part. That is why!", part=3, tag="part 3 recap", pcam=PBOARD, props=[b_orbit()],
      fx=[ORBIT("w:around,", "#{p}ob", 4, .5)], words=[("w:why!", "THAT'S WHY!", .5, .16, .95, "sun", (.5, .36), .8)]),
    # ---------------------------------------------------------------- QUIZ + GOODBYE
    S("glab", WIDE, "Quiz time! Let's remember what we learned.", part=4, trans="iris", tag="quiz time", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=IDEA("w:Quiz"),
      words=[("w:Quiz", "QUIZ TIME!", .45, .16, 1.3, "sun", (.5, .36), 1.0)]),
    S("paper_gz", QCAM, "Where does the Moon's light come from? The Sun, or the Moon itself?", part=4, q=True, tag="quiz 1", pause=3.2, pcam=PBOARD, cam2=(960, 560, 1580), props=[b_sun()],
      fx=[OFF("#{p}sm-rays > path"), ("signs", "w:Sun,", ["THE SUN", "THE MOON"], 0, "wait:2.0")]),
    S("paper_gz", W(BOARD, .94), "The Sun! Sunlight shines on the Moon, and bounces off.", part=4, tag="quiz 1 answer", pcam=PBOARD, cam2=W(BOARD, .86), props=[b_sun()],
      fx=[OFF("#{p}sm-rays > path"), RAYS("w:Sunlight", "#{p}sm")], words=[("w:Sun!", "THE SUN!", .5, .16, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", QCAM, "Can we see the Moon when it is a new Moon? Yes, or no?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=PBOARD, cam2=(960, 560, 1650), trans="iris", props=[b_moon(0)],
      fx=[("signs", "w:Yes,", ["YES", "NO"], 1, "wait:2.0")]),
    S("paper_gz", MCLOSE, "No! At a new Moon, we cannot see it at all.", part=4, tag="quiz 2 answer", pcam=MCLOSEP, cam2=W(MCLOSE, .9), pcam2=W(MCLOSEP, .92), props=[b_moon(0)],
      fx=[PULSE("w:cannot", "#{p}bm-ms-base", 2, 1.04)], words=[("w:No!", "NO!", .5, .16, 1.1, "sun", (.5, .36), .9)]),
    S("gnight", NMOON, "Is the Moon's real shape changing? Yes, or no?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=NMOONP, hide=["gizmo"], props=[nmoon(2)], cam2=W(NMOON, 1.04), trans="iris",
      fx=[("signs", "w:Yes,", ["YES", "NO"], 1, "wait:2.0")]),
    S("gnight", NIGHT, "No! We just see a different part of its lit half.", part=4, tag="quiz 3 answer", pcam=NIGHTP, props=[nmoon(2)], cam2=W(NIGHT, .94),
      fx=PH("w:different", "#{p}mn", 2, 3, .8, "the lit part grows") + [HOP("w:No!")], words=[("w:No!", "NO!", .4, .2, 1.1, "sun", (.5, .36), .9)]),
    S("gpark", GCAM("gpark", 1150), "The Moon keeps its shape. Thanks for exploring with me!", part=4, tag="goodbye", pcam=GP("gpark"),
      fx=[WAVE("w:Thanks", 5), HOP("w:exploring")], words=[("w:Thanks", "BYE-BYE!", .8, .3, 1.1, "pill", (.5, .36), .9)]),
    *gz_intro_shots(),      # the main intro again, as the last four shots
]
for _s in SHOTS:
    _s["who"] = "gizmo"        # Gizmo speaks every line, so his mouth moves
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)     # a picture board never drifts closer (zc_ep08)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)
    if _s["place"] in ("gnight", "gyard") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)     # a wide 9:16 view only pulls out (Gizmo at the edge)
    for _f in _s["fx"]:        # 9:16: a word never sits on the title band's second line
        if _f[0] == "word" and len(_f) > 3 and "p" in _f[3] and _s["pcam"]: _f[3]["p"]["y"] = max(_f[3]["p"]["y"], round(_s["pcam"][1] - .15 * _s["pcam"][2]))

SHORTS = [
    {"id": "gc_ep10_short1", "title": "Does the Moon Make Its Own Light? Gizmo Explains", "band": ("DOES THE MOON", "SHINE?"), "thumb_text": "SUNLIGHT!", "part": 1,
     "extra_first": [S("paper_gz", BOARD, "Does the Moon make its own light? Watch this!", part=1, q=True, tag="hook: own light", pcam=PBOARD, who="gizmo", pcam2=W(PBOARD, 1.04),
                       cam2=W(BOARD, .92), props=[b_sun()], fx=[OFF("#{p}sm-rays > path"), RAYS(0.6, "#{p}sm")], words=[(0.4, "?", .2, .2, 1.8, "sun", (.5, .36), 1.2)])]},
    {"id": "gc_ep10_short2", "title": "What Is a New Moon? Gizmo Explains", "band": ("WHAT IS A", "NEW MOON?"), "thumb_text": "GROWING!", "part": 2,
     "extra_first": [S("paper_gz", MCLOSE, "What is a new Moon? Let's find out!", part=2, q=True, tag="hook: new moon", pcam=MCLOSEP, who="gizmo", pcam2=W(MCLOSEP, .92),
                       cam2=W(MCLOSE, .9), props=[b_moon(0)], fx=[PULSE(0.3, "#{p}bm-ms-base", 2, 1.05)], words=[(0.4, "?", .2, .2, 1.8, "sun", (.5, .36), 1.2)])]},
    {"id": "gc_ep10_short3", "title": "How Long Is a Moon Cycle? Gizmo Explains", "band": ("MOON CYCLE:", "HOW LONG?"), "thumb_text": "MONTHLY!", "part": 3,
     "extra_first": [S("paper_gz", BOARD, "How long is a Moon cycle? Let's count!", part=3, q=True, tag="hook: how long", pcam=PBOARD, who="gizmo", pcam2=W(PBOARD, 1.04),
                       cam2=W(BOARD, .96), props=[b_row()], fx=[HL(0.2, "#{p}rw", 0, 7, .25)], words=[(0.4, "?", .5, .16, 1.8, "sun", (.5, .36), 1.2)])]},
]
for _sp in SHORTS:
    for _s in _sp["extra_first"]:
        for _f in _s["fx"]:
            if _f[0] == "word" and len(_f) > 3 and "p" in _f[3] and _s["pcam"]: _f[3]["p"]["y"] = max(_f[3]["p"]["y"], round(_s["pcam"][1] - .15 * _s["pcam"][2]))


# thumbnails (thumb.py): the example in the picture, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "gc_ep10": {"place": "gnight", "cam": (1000, 560, 1300), "actors": [("gizmo", NX, NY, NS)],
                "props": [(A.ms(1), 1260, 470, 1.25)],
                "words": [("SO THIN!", 1300, 860, 170, "sun")]},
    "gc_ep10_short1": {"place": "paper_gz", "cam": (960, 640, 1300), "actors": [],
                       "props": [(A.sunmoon, 990, 600, .6)],
                       "words": [("SUNLIGHT!", 540, 1620, 190, "sun")]},
    "gc_ep10_short2": {"place": "paper_gz", "cam": (960, 640, 1300), "actors": [],
                       "props": [(A.ms(1), 960, 520, 1.6)],
                       "words": [("GROWING!", 540, 1620, 200, "sun")]},
    "gc_ep10_short3": {"place": "paper_gz", "cam": (960, 600, 1300), "actors": [],
                       "props": [(A.moonrow, 960, 600, .55)],
                       "words": [("MONTHLY!", 540, 1620, 200, "sun")]},
}
