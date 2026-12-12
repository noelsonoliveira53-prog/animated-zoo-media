"""gc_ep19: "How Do Snowflakes Form?" - Gizmo Explains cartoon explainer (daily run, Dec 11 2026, session_014CFVfWH25ftXXW1FSLzSat).
Gizmo hosts in his lab, at his bench, in the snowy yard, in the park, on the bike path and at the winter window (Gizmo hidden there). Three parts,
each cut whole into one Short: 1. where a snowflake starts: high in a cold cloud, below freezing; water vapor (water you cannot see) freezes onto a
tiny speck of dust or pollen and makes a tiny ice crystal; a snowflake is not a frozen raindrop; 2. how it grows: the crystal has six sides
(the way water freezes); more vapor freezes on, it grows six arms and branches; as it grows it gets heavier and falls, about as fast as you walk;
3. shapes: plates, stars and needles; the shape depends on how cold it is and how much water is in the air; each flake's own path, so no two
are exactly the same; a few crystals can stick together into one snowflake; each crystal is clear, and snow looks white because the light bounces
around.

FACTS, read at the source on Dec 11 2026 (pages read in this session by the page reader; quotes copied from the page text, under 125 characters):
 [UCAR] UCAR Center for Science Education, "What Are Snowflakes?" (scied.ucar.edu/kids/snowstorms-blizzards/snowflakes):
   "Snowflakes form in clouds where the temperature is below freezing (0ºC, or 32ºF)."
   "The ice crystals form around tiny bits of dust that have been carried up into the atmosphere by the wind."
   "As the snow crystals grow, they become heavier and fall toward Earth."
   "They form a hexagonal (six-sided) shape because that is how water molecules organize themselves as they freeze."
   "Temperature determines if the crystals become a flat plate, a long column, or a prism shape."
   "Each snowflake is made of as many as 200 ice crystals."
 [SJ] SciJinks (NOAA / NASA), "How Do Snowflakes Form?": "A snowflake is born when water vapor travels through the air and condenses ... on a particle."
   "The crystal structure of frozen ice is a six-sided shape."   "Branches form because water vapor will condense on the first thing it touches."
   "The order in which it experiences those changes and how long each set of conditions lasts determines the shape it makes."
   "That's why you will never find two truly identical flakes!"
 [SNE] Science News Explores, "Explainer: The making of a snowflake": "Usually, that will be something like a pollen grain, dust particle or some
   other airborne bit."   "To form snowflakes, those clouds need to be below freezing."   "Sometimes, they make needles. Others may form branch-like dendrites."
   "Most snowflakes fall at roughly a walking pace"   "So it stands to reason that no two snowflakes that you encounter will ever be exactly the same."
   "Most come as individuals, although some can fall as multi-flake clumps."
 [MO] Met Office, "Snowflakes": "All snowflakes contain six sides or points owing to the way in which they form."
   "it will begin to grow as water molecules in the air are deposited onto the ice crystal"   "Every snowflake is unique"
   "they are in fact totally clear."   "The many sides of the ice crystals cause diffuse reflection of the whole light spectrum"
   "The number of possibilities of nuances in temperature and humidity as the snowflake falls to the ground is limitless."
 [CT] Caltech, K. Libbrecht, "A Snow Crystal Primer": "Snowflakes are not frozen raindrops."
   "Snow crystals form when water vapor condenses directly into ice, which happens in the clouds."
   "But as they grow, branches sprout from the corners to make more complex shapes."   "their shapes depend on the temperature and humidity."
   "A snowflake is a more general term; it can mean an individual snow crystal, or a few snow crystals stuck together,"
 Said as: snowflakes form high up in clouds; the cloud is very cold, colder than freezing; there is water in the air you cannot see, water vapor;
 a snowflake starts on a tiny speck of dust or pollen; the vapor freezes onto the speck and turns into a tiny bit of ice, an ice crystal; a
 snowflake is not a frozen raindrop, the vapor turns right into ice; the crystal has six sides because of the way water freezes; more vapor freezes
 on, it grows six arms (from its corners) and branches; as it grows it gets heavier and falls; most snowflakes fall about as fast as you walk;
 crystals come as flat plates, stars with branches and long thin needles; the shape depends on how cold it is and how much water is in the air;
 each flake takes its own path through the cloud, so no two are exactly the same; every snowflake is one of a kind; a few crystals can stick
 together into one bigger snowflake; each crystal is clear; lots of snow bounces the light all around, so snow looks white.
 Not said: any temperature number (the thermometer shows the 0°C / 32°F mark only, as gc_ep07 did); how many crystals a flake can hold; sizes;
 speeds in numbers; "supercooled" drops; why the six sides happen beyond "the way water freezes". Pictures that are ours, not facts: the round
 magnifier window, the number badges, the sun rays on the heap.
 Safe: the copy-me actions are wiggling your fingers up high, holding your arms out and swaying slowly, drawing a snowflake in the air with a
 finger; nothing about eating or licking snow, nothing to climb, nothing cold to touch.
 IMPROVE Dec 10/11: 9:16 question props sit low and smaller (q=True), clear of the thinking dots; 9:16 question stills looked at in the shot's
 middle; a word in a 9:16 pan is placed for the end camera.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit
import art_gizmo as G
import art_gc_ep03 as A3      # registers gpark; the winter window
import art_gc_ep07 as A7      # registers gsnow
import art_gc_ep13 as A13     # registers gtrack
import art_gc_ep19 as A       # the snowflake props
from kit import Kit, S, prop, W
from intro_gizmo import GZ_INTRO_STAGES, gz_intro_shots      # Gizmo's main intro (owner, Nov 21 2026 12:18 PM: "amazing emplement on every new video")
from episodes.gc_ep01 import WAVE, IDEA, ARMS, UP, DOWN, WIDEARMS, CURL, HOP, PULSE, OFF, ON, GROW

BOILER = ("Gizmo Explains makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 4-8. "
          "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.")
SRC = ("Where the facts come from: UCAR Center for Science Education (What Are Snowflakes?), SciJinks, NOAA and NASA (How Do Snowflakes Form?), "
       "Science News Explores (The making of a snowflake), Met Office (Snowflakes), Caltech, Kenneth Libbrecht (A Snow Crystal Primer).")
EP = {"id": "gc_ep19", "nest": True, "beat": True, "voice": "am_michael", "speed": 0.85, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0, "wm": "brand/gizmo",      # Gizmo's OWN main intro (intro_gizmo.py): after the hook and as the last four shots
      "cast": {"gizmo": {"voice": "am_michael", "speed": 0.85}},
      "title": "How Do Snowflakes Form? Gizmo Explains", "thumb_text": "SIX ARMS!", "series": "Gizmo Explains",
      "description": ("How do snowflakes form? Gizmo the robot follows one tiny snowflake from the very start, high up in a cold cloud. "
                      "A gentle science lesson for ages 4-8 with questions to answer, things to try and a quiz at the end.\n"
                      "Kids learn that snowflakes form in clouds that are colder than freezing, that a snowflake starts on a tiny speck of dust or pollen, "
                      "that water vapor freezes onto it and makes a tiny ice crystal, that a snowflake is not a frozen raindrop, that the crystal has six "
                      "sides and grows six arms and branches, that it gets heavier and falls about as fast as you walk, that snow crystals can be plates, "
                      "stars or needles depending on how cold and how wet the air is, that no two snowflakes are exactly the same, that a few crystals can "
                      "stick together into one snowflake, and that each crystal is clear, while lots of snow looks white.\n\n"
                      + BOILER + "\n\n" + SRC),
      "tags": ["how do snowflakes form", "snowflakes for kids", "how is snow made", "snow for kids", "winter science for kids", "why do snowflakes have six sides",
               "ice crystals for kids", "weather for kids", "science for kids", "Gizmo Explains", "Gizmo the robot", "kindergarten science"]}

GX, GY, GS = 700, 900, .7
STAGES = {"glab": [("gizmo", "gizmo", GX, GY, GS)],
          "gbench": [("gizmo", "gizmo", 520, 860, .66)],
          "gpark": [("gizmo", "gizmo", 470, 960, .6)],
          "gtrack": [("gizmo", "gizmo", 430, 930, .6)],
          "gsnow": [("gizmo", "gizmo", 560, 930, .62)],      # in the snow, left of the shed (gc_ep07)
          "gwindow": [("gizmo", "gizmo", 560, 900, .66)], **GZ_INTRO_STAGES}    # never in the picture (hidden: the winter window is drawn in front)
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
GP = lambda place: WV(place, ["gizmo"], floor=.72, top=.42)
GPL = lambda place: WV(place, ["gizmo"], floor=.62, top=.42)        # Gizmo smaller: room for a word under him
GCAM = lambda place, w=1000: C(place, "gizmo", "all", w)


# ------------------------------------------------------------------ moves
def VAPIN(at, sel, d=1.4, what="the water vapor dots move in to the speck"):
    return ("to", at, sel + "-v", {"scale": .25, "opacity": 0, "svgOrigin": "0 0", "duration": d, "ease": "power1.in"}, what)
def ARMGROW(at, sel, n=6, what="six arms grow out, one after another"):
    return [("fromto", at, f"{sel}-a{k}", {"opacity": 0, "scale": .15, "svgOrigin": "0 0"}, {"opacity": 1, "scale": 1, "svgOrigin": "0 0", "duration": .55, "delay": .22 * k, "ease": "back.out(1.6)"}, what if k == 0 else "")
            for k in range(n)]
def BRANCH(at, sel, what="little branches grow on the arms"):
    return ("fromto", at, sel + "-br", {"opacity": 0, "scale": .6, "svgOrigin": "0 0"}, {"opacity": 1, "scale": 1, "svgOrigin": "0 0", "duration": .9, "ease": "power1.out"}, what)
def HEXIN(at, sel, what="a tiny six-sided ice crystal forms around the speck"):
    return ("fromto", at, sel + "-hx", {"opacity": 0, "scale": .2, "svgOrigin": "0 0"}, {"opacity": 1, "scale": 1, "svgOrigin": "0 0", "duration": .8, "ease": "back.out(1.6)"}, what)
def FALL(at, sel, d=2.6, what="the snowflake falls slowly down"):
    return [("fromto", at, sel + "-f", {"y": 0}, {"y": 250, "duration": d, "ease": "sine.inOut"}, what), ON(at, sel + "-trail", "")]
def SWAYF(sel, what="the snowflake sways a little"):
    return ("to", 0, sel + "-f", {"x": "+=26", "duration": .8, "yoyo": True, "repeat": 7, "ease": "sine.inOut"}, what)
def CLUMPIN(at, sel, what="three snow crystals drift together and stick"):
    return [("fromto", at, f"{sel}-c{k}", {"x": 0, "y": 0}, {"x": b[0] - a[0], "y": b[1] - a[1], "duration": 1.3, "delay": .3 * k, "ease": "power1.inOut"}, what if k == 0 else "")
            for k, (a, b) in enumerate(A.CLUMP)]
def CLUMPED(sel):
    return [("fromto", 0, f"{sel}-c{k}", {"x": b[0] - a[0], "y": b[1] - a[1]}, {"x": b[0] - a[0], "y": b[1] - a[1], "duration": .01}, "") for k, (a, b) in enumerate(A.CLUMP)]
def SPIN(at, sel, d=3.0, what="the snowflake turns slowly"):
    return ("to", at, sel, {"rotation": 30, "svgOrigin": "0 0", "duration": d, "ease": "sine.inOut"}, what)
def COUNT(sel, cues): return [("to", c, f"{sel}-n{k}", {"opacity": 1, "duration": .25}, "the arm's number appears" if k == 0 else "") for k, c in enumerate(cues)] + \
                            [PULSE(c, f"{sel}-a{k}", 1, 1.08) for k, c in enumerate(cues)]
def SHOWN(*sels): return ("fromto", 0, ",".join(sels), {"opacity": 1}, {"opacity": 1, "duration": .01}, "")
def SHIVER(at, n=24): return ("to", at, "#{p}gizmo-body", {"x": "+=7", "duration": .05, "yoyo": True, "repeat": n, "ease": "none"}, "Gizmo shivers")
def FLOW(at, n=4, what="Gizmo wiggles his arms like falling snow"):
    kl = [{"rotation": r, "svgOrigin": "-120 120", "duration": .22} for _ in range(n) for r in (35, -10)] + [{"rotation": 0, "svgOrigin": "-120 120", "duration": .2}]
    kr = [{"rotation": -r, "svgOrigin": "120 120", "duration": .22} for _ in range(n) for r in (-10, 35)] + [{"rotation": 0, "svgOrigin": "120 120", "duration": .2}]
    return [("to", at, "#{p}gizmo-al", {"keyframes": kl}, what), ("to", at, "#{p}gizmo-ar", {"keyframes": kr}, "")]
def SWAY(at, n=3, what="Gizmo sways slowly from side to side"):
    return ("to", at, "#{p}gizmo-body", {"keyframes": [{"x": 26, "duration": .7, "ease": "sine.inOut"}, {"x": -26, "duration": .7, "ease": "sine.inOut"}] * n + [{"x": 0, "duration": .5}]}, what)


# ------------------------------------------------------------------ the picture board: props between the signs and the caption
BOARD = (960, 540, 1500); PBOARD = (960, 470, 1700)
QBIG = (960, 560, 1800); PQBIG = (960, 470, 1980)        # a question's 20% pull-out
def b_cloud(snow=1, th=0, q=False):
    fx = [SHOWN("#{p}cc-th")] if th else []
    return prop("cc", lambda p: A.coldcloud(p, snow), 1060, *((620, 1.05) if q else (570, .85)), p=(900, 700, .9) if q else (900, 650, .85)), fx
def b_start(stage=0, q=False): return prop("st", lambda p: A.start(p, stage), 960, *((600, .95) if q else (500, .85)), p=(960, 700, 1.0) if q else (960, 600, .95))
def b_six(nums=0, q=False): return prop("sx", lambda p: A.six(p, nums), 960, *((600, .8) if q else (500, .7)), p=(960, 700, .85) if q else (960, 590, .85))
def b_fall(q=False): return prop("fl", A.falling, 960, *((600, .95) if q else (520, .8)), p=(960, 700, .8) if q else (960, 570, .75))
def b_shapes(show=1, q=False): return prop("sh", lambda p: A.shapes(p, show), 960, *((620, 1.3) if q else (540, 1.1)), p=(960, 700, .95) if q else (960, 650, .85))
def b_twins(q=False): return prop("tw", A.twins, 960, *((620, 1.3) if q else (560, 1.0)), p=(960, 700, .95) if q else (960, 650, .9))
def b_clump(): return prop("cl", A.clump, 960, 560, 1.1, p=(960, 600, 1.0))
def b_clear(light=0, q=False): return prop("cw", lambda p: A.clearwhite(p, light), 960, *((620, 1.25) if q else (560, 1.0)), p=(950, 690, .85) if q else (950, 650, .78))
def ww(): return prop("ww", A3.winter_window, 960, 350, 1.0, p=(960, 350, 1.0))
def C1(**kw): pr, f = b_cloud(**kw); return pr, f


_cc, _ccfx = b_cloud(1, 1)
_ccq, _ccqfx = b_cloud(1, 1, q=True)

SHOTS = [
    # ---------------------------------------------------------------- HOOK (the first frame: snow falling from a cloud)
    S("paper_gz", BOARD, "How do snowflakes form? Look! Snow is falling from a cloud. Where does each snowflake come from?", q=True, tag="hook: snow cloud", pcam=PBOARD,
      props=[b_cloud(1)[0]], cam2=W(BOARD, .92), fx=[("fromto", 0, "#{p}cc-cl-snow", {"y": -40}, {"y": 40, "duration": 5, "ease": "none"}, "the snow falls from the cloud"),
                                                    ON("w:Where", "#{p}cc-g0", "a ring around the cloud")],
      words=[("w:Look!", "SNOW!", .2, .3, .95, "sun", (.5, .34), .9)]),
    S("paper_gz", BOARD, "Every snowflake starts very, very small. And look, it has six arms!", tag="hook: six arms", pcam=PBOARD, props=[b_six()], cam2=W(BOARD, .9),
      fx=[SPIN(0.2, "#{p}sx", 4.0), *[PULSE("w:six", f"#{{p}}sx-a{k}", 1, 1.08) for k in range(6)]], words=[("w:six", "SIX!", .2, .3, 1.1, "sun", (.5, .3), .9)]),
    S("glab", (GX, 640, 1000), "Hi! I'm Gizmo. Let's find out how a snowflake is made!", tag="hook: Gizmo", pcam=GP("glab"),
      fx=[WAVE("w:Hi!"), *IDEA("w:find")], words=[("w:Gizmo.", "GIZMO", .78, .3, 1.1, "pill", (.5, .36), .9)]),
    # ---------------------------------------------------------------- MAIN INTRO (right after the hook; again as the last four shots)
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],      # the intro enters on a cut (gc_ep15 frames)
    S("glab", WIDE, "Welcome to my lab, snowy-day explorers!", trans="cut", tag="lab wide", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=[WAVE("w:Welcome", 4)],
      words=[("w:lab,", "HELLO!", .74, .5, 1.2, "pill", (.5, .36), 1.0)]),
    S("paper_gz", W(BOARD, .94), "Today, we follow one tiny snowflake, from the very start!", tag="today", pcam=PBOARD, props=[b_start(3)], cam2=W(BOARD, .86),
      fx=[SPIN(0.3, "#{p}st", 3.5), ON("w:start!", "#{p}st-g0", "a ring around the middle")], words=[("w:Today,", "LET'S GO!", .82, .3, .8, "sun", (.5, .3), .85)]),
    # ---------------------------------------------------------------- PART 1: where a snowflake starts
    S("paper_gz", BOARD, "Snowflakes form high up, in clouds. The cloud must be very cold, colder than freezing!", part=1, trans="iris", tag="cold cloud", pcam=PBOARD,
      props=[b_cloud(0)[0]], cam2=W(BOARD, .9), fx=[ON("w:clouds.", "#{p}cc-g0", "a ring around the cloud"), ON("w:cold,", "#{p}cc-th", "a thermometer shows it is colder than freezing")],
      words=[("w:cold,", "COLD!", .19, .3, .85, "sun", (.5, .3), .9)]),
    S("paper_gz", QBIG, "Where do snowflakes form? In a cloud, or in a puddle?", part=1, q=True, tag="question 1", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[_ccq], fx=[*_ccqfx, PULSE(0.5, "#{p}cc-cl", 1, 1.03), ("signs", "w:cloud,", ["CLOUD", "PUDDLE"], 0, "wait:2.0")]),
    S("gsnow", GCAM("gsnow", 1300), "In a cloud! A cold cloud, way up high.", part=1, tag="cloud answer", pcam=GP("gsnow"),
      fx=[HOP("w:cloud!"), SHIVER("w:cold", 18), *UP("w:high.", 1.2)], words=[("w:cloud!", "CLOUD!", .72, .22, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", BOARD, "In the air, there is water you cannot see. It is called water vapor.", part=1, tag="vapor", pcam=PBOARD, props=[b_start(0)], cam2=W(BOARD, .9),
      fx=[("to", "w:water:1", "#{p}st-v", {"rotation": 20, "svgOrigin": "0 0", "duration": 4, "ease": "sine.inOut"}, "the vapor dots drift round"), PULSE("w:vapor.", "#{p}st-v", 2, 1.05)],
      words=[("w:vapor.", "VAPOR", .2, .3, 1.1, "sun", (.5, .3), .9)]),
    S("paper_gz", BOARD, "A snowflake starts on a tiny speck of dust, or pollen, floating in the cloud.", part=1, tag="speck", pcam=PBOARD, props=[b_start(0)], cam2=W(BOARD, .88),
      fx=[ON("w:speck", "#{p}st-g0", "a ring around the speck of dust"), PULSE("w:dust,", "#{p}st-g0", 2, 1.08)],
      words=[("w:dust,", "DUST!", .2, .3, 1.1, "sun", (.5, .3), .9)]),
    S("paper_gz", QBIG, "What does a snowflake start on? A tiny speck of dust, or a big rock?", part=1, q=True, tag="question 2", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_start(0, q=True)], fx=[ON(0.4, "#{p}st-g0", ""), ("signs", "w:speck", ["DUST", "ROCK"], 0, "wait:2.0")]),
    S("gtrack", GCAM("gtrack", 1150), "A tiny speck of dust! It is very, very small.", part=1, tag="dust answer", pcam=GP("gtrack"),
      fx=[HOP("w:speck"), *DOWN("w:small.", 1.2)], words=[("w:speck", "TINY!", .8, .4, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", BOARD, "Now, the water vapor freezes onto the speck. It turns into a tiny bit of ice, called an ice crystal.", part=1, tag="freezes", pcam=PBOARD, props=[b_start(0)],
      cam2=W(BOARD, .9), fx=[VAPIN("w:freezes", "#{p}st"), HEXIN("w:ice,", "#{p}st"), PULSE("w:crystal.", "#{p}st-hx", 1, 1.08)],
      words=[("w:crystal.", "ICE!", .2, .3, 1.1, "sun", (.5, .3), .9)]),
    S("paper_gz", QBIG, "Is a snowflake a frozen raindrop? Yes, or no?", part=1, q=True, tag="question 3", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_start(1, q=True)], fx=[PULSE(0.5, "#{p}st-hx", 1, 1.06), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:2.0")]),
    S("paper_gz", W(BOARD, .94), "No! A snowflake is not a frozen raindrop. The vapor turns right into ice.", part=1, tag="raindrop answer", pcam=PBOARD, props=[b_start(1)], cam2=W(BOARD, .86),
      fx=[ON("w:vapor", "#{p}st-g0", ""), PULSE("w:ice.", "#{p}st-hx", 2, 1.08)], words=[("w:No!", "NO!", .2, .3, 1.1, "sun", (.5, .3), .9)]),
    S("glab", (GX, 640, 1400), "Let's try it. Wiggle your fingers, high up, like snow in a cold cloud. Wiggle, wiggle!", part=1, q=True, tag="fingers copy", pause=2.2, pcam=GP("glab"),
      fx=[*FLOW("w:Wiggle", 5), SHIVER("w:wiggle!:3", 20)], words=[("w:Wiggle", "WIGGLE!", .78, .3, 1.0, "sun", (.5, .36), .85)]),
    S("gbench", (880, 600, 1550), "Say it with me. Snowflakes start in clouds! One more time. Snowflakes start in clouds!", part=1, q=True, tag="say it", pcam=GPL("gbench"),
      fx=[HOP("w:Snowflakes:1"), HOP("w:clouds!:1"), *IDEA("w:time."), HOP("w:clouds!:2")], words=[("w:clouds!:1", "CLOUDS!", .78, .62, .9, "sun", (.32, .37), .75)]),
    S("paper_gz", BOARD, "A snowflake starts on a speck of dust, in a cold cloud. But how does it grow? Let's see!", part=1, tag="part 1 recap", pcam=PBOARD,
      props=[b_start(1)], fx=[ON("w:dust,", "#{p}st-g0", ""), PULSE("w:grow?", "#{p}st-hx", 2, 1.08)],
      words=[("w:grow?", "GROW?", .2, .3, 1.0, "sun", (.5, .3), .85)]),
    # ---------------------------------------------------------------- PART 2: how it grows
    S("paper_gz", BOARD, "The tiny ice crystal has six sides. That is because of the way water freezes into ice.", part=2, trans="iris", tag="six sides", pcam=PBOARD,
      props=[b_start(1)], cam2=W(BOARD, .9), fx=[PULSE("w:six", "#{p}st-hx", 2, 1.1), SPIN("w:freezes", "#{p}st-hx", 2.4)],
      words=[("w:six", "SIX SIDES!", .22, .3, .85, "sun", (.5, .3), .8)]),
    S("paper_gz", QBIG, "How many sides does the ice crystal have? Six, or four?", part=2, q=True, tag="question 4", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_start(1, q=True)], fx=[PULSE(0.5, "#{p}st-hx", 1, 1.06), ("signs", "w:Six,", ["SIX", "FOUR"], 0, "wait:2.0")]),
    S("gpark", GCAM("gpark", 1150), "Six! Snowflakes have six sides, or six points.", part=2, tag="six answer", pcam=GP("gpark"),
      fx=[HOP("w:Six!"), *IDEA("w:points.")], words=[("w:Six!", "SIX!", .8, .4, 1.1, "sun", (.5, .34), .9)]),
    S("paper_gz", BOARD, "More water vapor freezes onto the crystal. It grows six arms, and then little branches!", part=2, tag="arms grow", pcam=PBOARD, props=[b_start(1)],
      cam2=W(BOARD, .88), fx=[*ARMGROW("w:arms,", "#{p}st"), BRANCH("w:branches!", "#{p}st")], words=[("w:branches!", "BRANCHES!", .78, .74, .7, "sun", (.5, .3), .75)]),
    S("paper_gz", BOARD, "Let's count the arms together. One, two, three, four, five, six!", part=2, q=True, tag="count arms", pcam=PBOARD, props=[b_six()], cam2=W(BOARD, .92),
      fx=COUNT("#{p}sx", ["w:One,", "w:two,", "w:three,", "w:four,", "w:five,", "w:six!"])),
    S("paper_gz", QBIG, "How many arms does a snowflake have? Five, or six?", part=2, q=True, tag="question 5", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_six(1, q=True)], fx=[PULSE(0.5, "#{p}sx", 1, 1.03), ("signs", "w:Five,", ["FIVE", "SIX"], 1, "wait:2.0")]),
    S("gsnow", GCAM("gsnow", 1300), "Six arms! One from each corner of the crystal.", part=2, tag="arms answer", pcam=GP("gsnow"),
      fx=[HOP("w:Six"), *WIDEARMS("w:corner", 1.4)], words=[("w:Six", "SIX ARMS!", .72, .22, .9, "sun", (.5, .34), .8)]),
    S("paper_gz", BOARD, "As the snowflake grows, it gets heavier. Then, down, down, it falls!", part=2, tag="falls", pcam=PBOARD, props=[b_fall()], cam2=W(BOARD, .9),
      fx=[PULSE("w:heavier.", "#{p}fl-f", 1, 1.15), *FALL("w:down,:1", "#{p}fl")], words=[("w:falls!", "DOWN!", .8, .14, 1.0, "sun", (.5, .3), .85)]),
    S("paper_gz", QBIG, "When a snowflake gets heavy, does it fall down, or float up?", part=2, q=True, tag="question 6", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_fall(q=True)], fx=[SWAYF("#{p}fl"), ("signs", "w:down,", ["DOWN", "UP"], 0, "wait:2.0")]),
    S("paper_gz", W(BOARD, .94), "It falls down! Most snowflakes fall about as fast as you walk.", part=2, tag="walk answer", pcam=PBOARD, props=[b_fall()], cam2=W(BOARD, .86),
      fx=[*FALL("w:falls", "#{p}fl", 3.2)], words=[("w:walk.", "SLOW!", .2, .3, 1.1, "sun", (.5, .3), .9)]),
    S("glab", (GX, 640, 1400), "Let's try it. Hold your arms out wide, like a snowflake. Now sway, slowly, like falling snow.", part=2, q=True, tag="sway copy", pause=2.2, pcam=GP("glab"),
      fx=[*WIDEARMS("w:arms", 4.0), SWAY("w:sway,", 3)], words=[("w:sway,", "SWAY!", .78, .3, 1.0, "sun", (.5, .36), .85)]),
    S("gbench", (880, 600, 1550), "Say it with me. Six arms! One more time. Six arms!", part=2, q=True, tag="say it 2", pcam=GPL("gbench"),
      fx=[HOP("w:Six:1"), HOP("w:arms!:1"), *IDEA("w:time."), HOP("w:arms!:2")], words=[("w:arms!:1", "SIX ARMS!", .78, .62, .8, "sun", (.32, .37), .7)]),
    S("paper_gz", BOARD, "Water vapor freezes on the crystal, and it grows six arms. But are all snowflakes the same? Let's find out!", part=2, tag="part 2 recap",
      pcam=PBOARD, props=[b_six()], fx=[SPIN("w:freezes", "#{p}sx", 3.0), ON("w:same?", "#{p}sx-g0", "")],
      words=[("w:same?", "SAME?", .2, .3, 1.1, "sun", (.5, .3), .9)]),
    # ---------------------------------------------------------------- PART 3: shapes, one of a kind, clear and white
    S("paper_gz", BOARD, "Snow crystals come in different shapes. Flat plates, stars with branches, and long, thin needles!", part=3, trans="iris", tag="shapes", pcam=PBOARD,
      props=[b_shapes(0)], cam2=W(BOARD, .9), fx=[ON("w:plates,", "#{p}sh-k0", "the flat plate card"), ON("w:stars", "#{p}sh-k1", "the star card"), ON("w:needles!", "#{p}sh-k2", "the needle card")],
      words=[("w:shapes.", "SHAPES!", .2, .3, 1.0, "sun", (.5, .3), .85)]),
    S("paper_gz", W(BOARD, .94), "The shape depends on how cold it is, and how much water is in the air.", part=3, tag="cold and wet", pcam=PBOARD, props=[b_shapes()], cam2=W(BOARD, .86),
      fx=[PULSE("w:cold", "#{p}sh-k1", 2, 1.06), PULSE("w:water", "#{p}sh-k0", 1, 1.06), PULSE("w:air.", "#{p}sh-k2", 1, 1.06)],
      words=[("w:cold", "HOW COLD?", .78, .14, .9, "sun", (.5, .3), .8)]),
    S("paper_gz", QBIG, "What can change a snowflake's shape? How cold it is, or how loud it is?", part=3, q=True, tag="question 7", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_shapes(q=True)], fx=[PULSE(0.5, "#{p}sh-k1", 1, 1.05), ("signs", "w:cold", ["COLD", "LOUD"], 0, "wait:2.0")]),
    S("gtrack", GCAM("gtrack", 1150), "How cold it is! And how wet the air is.", part=3, tag="cold answer", pcam=GP("gtrack"),
      fx=[HOP("w:cold"), SHIVER("w:wet", 16)], words=[("w:cold", "COLD!", .8, .4, 1.1, "sun", (.5, .34), .9)]),
    S("paper_gz", BOARD, "Each snowflake takes its own path through the cloud. So no two are exactly the same!", part=3, tag="no two the same", pcam=PBOARD, props=[b_twins()],
      cam2=W(BOARD, .9), fx=[ON("w:own", "#{p}tw-g0", "a ring around one snowflake"), ON("w:two", "#{p}tw-g1", "a ring around the other one"), SPIN("w:same!", "#{p}tw-f1", 2.0)],
      words=[("w:same!", "DIFFERENT!", .5, .11, .8, "sun", (.5, .3), .7)]),
    S("paper_gz", QBIG, "Are two snowflakes ever exactly the same? Yes, or no?", part=3, q=True, tag="question 8", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_twins(q=True)], fx=[PULSE(0.5, "#{p}tw-f0", 1, 1.04), PULSE(1.2, "#{p}tw-f1", 1, 1.04), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:2.0")]),
    S("gsnow", GCAM("gsnow", 1300), "No! Every snowflake is one of a kind, just like you.", part=3, tag="unique answer", pcam=GP("gsnow"),
      fx=[HOP("w:No!"), *WIDEARMS("w:you.", 1.2)], words=[("w:kind,", "ONE OF A KIND!", .78, .12, .7, "sun", (.5, .34), .7)]),
    S("paper_gz", BOARD, "Sometimes, a few crystals stick together, and make one bigger snowflake!", part=3, tag="stick together", pcam=PBOARD, props=[b_clump()], cam2=W(BOARD, .9),
      fx=[*CLUMPIN("w:stick", "#{p}cl"), ON("w:bigger", "#{p}cl-glow", "a ring around the clump")], words=[("w:together,", "STUCK!", .8, .14, 1.0, "sun", (.5, .3), .85)]),
    S("paper_gz", BOARD, "Here is a surprise. Each snow crystal is clear, like glass! But lots of snow bounces light all around, so it looks white.", part=3, tag="clear and white",
      pcam=PBOARD, props=[b_clear()], cam2=W(BOARD, .88), fx=[ON("w:clear,", "#{p}cw-g0", "a ring around the clear crystal"), ON("w:bounces", "#{p}cw-rays", "light bounces off the snow"),
                                                             ON("w:white.", "#{p}cw-g1", "a ring around the white snow")],
      words=[("w:clear,", "CLEAR!", .5, .15, .95, "sun", (.5, .3), .85)]),
    S("paper_gz", QBIG, "What is one snow crystal like? Clear like glass, or red like a berry?", part=3, q=True, tag="question 9", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_clear(1, q=True)], fx=[ON(0.4, "#{p}cw-g0", ""), ("signs", "w:Clear", ["CLEAR", "RED"], 0, "wait:2.0")]),
    S("gwindow", (960, 450, 1100), "Clear! Next time it snows, look out the window at the snowflakes.", part=3, tag="winter window", pcam=(960, 430, 1000), hide=["gizmo"],
      props=[ww()], cam2=(960, 440, 1000), fx=[("fromto", 0, "#{p}ww", {"y": 0}, {"y": 0, "duration": .01}, "")],
      words=[("w:look", "LOOK!", .3, .2, 1.0, "sun", (.5, .36), .85)]),
    S("glab", (GX, 640, 1400), "Let's practice. Draw a snowflake in the air with your finger. Beautiful!", part=3, q=True, tag="draw copy", pause=2.2, pcam=GP("glab"),
      fx=[*ARMS("w:Draw", 0, -82, 2.4, "Gizmo draws in the air"), *IDEA("w:Beautiful!")], words=[("w:Draw", "DRAW!", .78, .3, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", BOARD, "A speck of dust, water vapor that freezes, six arms, and its own path. That is how a snowflake forms!", part=3, tag="part 3 recap",
      pcam=PBOARD, props=[b_start(3)], fx=[ON("w:dust,", "#{p}st-g0", ""), PULSE("w:arms,", "#{p}st-br", 1, 1.05), SPIN("w:That", "#{p}st", 2.5)],
      words=[("w:That", "THAT'S HOW!", .2, .12, .8, "sun", (.5, .3), .75)]),
    # ---------------------------------------------------------------- QUIZ + GOODBYE
    S("glab", WIDE, "Quiz time! Let's remember what we learned.", part=4, trans="iris", tag="quiz time", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=IDEA("w:Quiz"),
      words=[("w:Quiz", "QUIZ TIME!", .7, .45, 1.1, "sun", (.5, .36), 1.0)]),
    S("paper_gz", QBIG, "What does a snowflake start on? A leaf, or a speck of dust?", part=4, q=True, tag="quiz 1", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_start(0, q=True)], fx=[ON(0.4, "#{p}st-g0", ""), ("signs", "w:leaf,", ["LEAF", "DUST"], 1, "wait:2.0")]),
    S("paper_gz", BOARD, "A speck of dust! The water vapor freezes onto it.", part=4, tag="quiz 1 answer", pcam=PBOARD, props=[b_start(0)], cam2=W(BOARD, .9),
      fx=[VAPIN("w:freezes", "#{p}st", 1.2), HEXIN("w:it.", "#{p}st")], words=[("w:dust!", "YES!", .2, .3, 1.1, "sun", (.5, .3), .9)]),
    S("paper_gz", QBIG, "How many arms does a snowflake have? Eight, or six?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      trans="iris", props=[b_six(q=True)], fx=[SPIN(0.4, "#{p}sx", 3.0), ("signs", "w:Eight,", ["EIGHT", "SIX"], 1, "wait:2.0")]),
    S("paper_gz", W(BOARD, .94), "Six arms! Just like the six sides of an ice crystal.", part=4, tag="quiz 2 answer", pcam=PBOARD, props=[b_six()], cam2=W(BOARD, .86),
      fx=COUNT("#{p}sx", [0.3, 0.5, 0.7, 0.9, 1.1, 1.3]), words=[("w:sides", "SIX!", .2, .3, 1.1, "sun", (.5, .3), .9)]),
    S("paper_gz", QBIG, "Where do snowflakes form? On a sunny beach, or in a cold cloud?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      trans="iris", props=[_ccq], fx=[*_ccqfx, PULSE(0.5, "#{p}cc-cl", 1, 1.03), ("signs", "w:beach,", ["BEACH", "CLOUD"], 1, "wait:2.0")]),
    S("paper_gz", BOARD, "In a cold cloud! Then they float down to us.", part=4, tag="quiz 3 answer", pcam=PBOARD, props=[_cc], cam2=W(BOARD, .9),
      fx=[*_ccfx, ON("w:cloud!", "#{p}cc-g0", ""), ("fromto", "w:float", "#{p}cc-cl-snow", {"y": -40}, {"y": 60, "duration": 3, "ease": "none"}, "the snow falls")],
      words=[("w:cloud!", "CLOUD!", .19, .3, .82, "sun", (.5, .3), .9)]),
    S("gsnow", GCAM("gsnow", 1300), "Dust, ice, and six arms. Thanks for exploring with me! Stay warm!", part=4, tag="goodbye", pcam=GP("gsnow"),
      fx=[WAVE("w:Thanks", 5), HOP("w:warm!")], words=[("w:Thanks", "BYE-BYE!", .72, .22, 1.0, "pill", (.5, .34), .9)]),
    *[dict(s, trans="cut") if k == 0 else s for k, s in enumerate(gz_intro_shots())],      # the main intro again, as the last four shots (entering on a cut)
]
for _s in SHOTS:
    _s["who"] = "gizmo"        # Gizmo speaks every line, so his mouth moves
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)     # a picture board never drifts closer (zc_ep08)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)
    for _f in _s["fx"]:        # 9:16: a word never sits on the title band's second line
        if _f[0] == "word" and len(_f) > 3 and "p" in _f[3] and _s["pcam"]: _f[3]["p"]["y"] = max(_f[3]["p"]["y"], round(_s["pcam"][1] - .15 * _s["pcam"][2]))

SHORTS = [
    {"id": "gc_ep19_short1", "title": "Where Does a Snowflake Start? Gizmo Explains", "band": ("WHERE DOES SNOW", "START?"), "thumb_text": "DUST!", "part": 1,
     "extra_first": [S("paper_gz", BOARD, "Where does a snowflake start? Let's find out!", part=1, q=True, tag="hook: start", pcam=PBOARD, who="gizmo", pcam2=W(PBOARD, 1.04),
                       cam2=W(BOARD, .9), props=[b_cloud(1)[0]], fx=[("fromto", 0, "#{p}cc-cl-snow", {"y": -40}, {"y": 40, "duration": 3, "ease": "none"}, "the snow falls from the cloud")],
                       words=[(0.4, "?", .2, .2, 1.8, "sun", (.5, .36), 1.2)])]},
    {"id": "gc_ep19_short2", "title": "How Does a Snowflake Grow? Gizmo Explains", "band": ("HOW DOES A", "FLAKE GROW"), "thumb_text": "BRANCHES!", "part": 2,
     "extra_first": [S("paper_gz", BOARD, "How does a snowflake grow? Let's find out!", part=2, q=True, tag="hook: grow", pcam=PBOARD, who="gizmo", pcam2=W(PBOARD, 1.04),
                       cam2=W(BOARD, .9), props=[b_start(1)], fx=[*ARMGROW(0.4, "#{p}st"), BRANCH(1.9, "#{p}st")],
                       words=[(0.4, "?", .82, .2, 1.8, "sun", (.5, .36), 1.2)])]},
    {"id": "gc_ep19_short3", "title": "Are Two Snowflakes Ever the Same? Gizmo Explains", "band": ("ARE TWO FLAKES", "THE SAME?"), "thumb_text": "UNIQUE!", "part": 3,
     "extra_first": [S("paper_gz", BOARD, "Are two snowflakes ever the same? Let's find out!", part=3, q=True, tag="hook: same", pcam=PBOARD, who="gizmo", pcam2=W(PBOARD, 1.04),
                       cam2=W(BOARD, .9), props=[b_twins()], fx=[ON(0.3, "#{p}tw-g0", ""), ON(1.0, "#{p}tw-g1", "")],
                       words=[(0.4, "?", .5, .2, 1.8, "sun", (.5, .36), 1.2)])]},
]
for _sp in SHORTS:
    for _s in _sp["extra_first"]:
        for _f in _s["fx"]:
            if _f[0] == "word" and len(_f) > 3 and "p" in _f[3] and _s["pcam"]: _f[3]["p"]["y"] = max(_f[3]["p"]["y"], round(_s["pcam"][1] - .15 * _s["pcam"][2]))


# thumbnails (thumb.py): the example in the picture, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "gc_ep19": {"place": "paper_gz", "cam": (960, 470, 1300), "actors": [],
                "props": [(lambda p: A.six(p, 0), 680, 480, 1.0)],
                "words": [("SIX ARMS!", 1450, 300, 170, "sun")]},
    "gc_ep19_short1": {"place": "paper_gz", "cam": (960, 560, 1300), "actors": [],
                       "props": [(lambda p: A.start(p, 0), 960, 540, .85)],
                       "words": [("DUST!", 540, 1680, 240, "sun")]},
    "gc_ep19_short2": {"place": "paper_gz", "cam": (960, 560, 1300), "actors": [],
                       "props": [(lambda p: A.start(p, 3), 960, 540, .85)],
                       "words": [("BRANCHES!", 540, 1680, 180, "sun")]},
    "gc_ep19_short3": {"place": "paper_gz", "cam": (960, 560, 1300), "actors": [],
                       "props": [(lambda p: A.twins(p), 960, 560, .76)],
                       "words": [("UNIQUE!", 540, 1680, 220, "sun")]},
}
