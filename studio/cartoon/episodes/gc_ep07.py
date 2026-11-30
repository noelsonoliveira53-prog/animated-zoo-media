"""gc_ep07: "Why Does Ice Melt?" - Gizmo Explains cartoon explainer (daily run, Nov 29 2026, session_014CFVfVQAgNcv615ecFaKQm).
Gizmo hosts in his lab, at his bench, at the sunny lab window, in his kitchen, in the snowy yard and in the park ("beat" process).
Three parts, each cut whole into one Short: 1. ice is water in its solid form; a solid holds its own shape, liquid water takes the shape of its
container; 2. when heat is added, ice melts into liquid water; ice melts at 0 degrees Celsius (32 Fahrenheit); when the temperature rises the tiny
bits (molecules) move faster; a snowflake is frozen water, made of up to 200 ice crystals, and it melts when heat is added; 3. removing heat makes
water freeze into ice (the freezer); water freezes at 0 degrees too; water can melt and freeze again and again; ice floats, it is lighter than water.

FACTS, read at the source on Nov 29 2026 (pages fetched in this session by the page reader; quotes copied from the page text, under 125 characters):
 [SLH8] Science Learning Hub (NZ), "Melting and freezing" (sciencelearn.org.nz/resources/608-melting-and-freezing):
   "A block of ice is solid water."   "It has reached its melting point – 0°C."
   "When heat (a form of energy) is added, the ice melts into liquid water."
   "Removing heat causes water (a liquid) to freeze to form ice (a solid)."
   "It can be melted, frozen and evaporated again and again."
   "A snowflake is frozen water."   "When heat is added, the snowflake melts and changes state to become liquid water."
 [SLH7] Science Learning Hub (NZ), "Solids, liquids and gases" (sciencelearn.org.nz/resources/607-solids-liquids-and-gases):
   "Ice is water in its solid form or state."   "Something is usually described as a solid if it can hold its own shape"
   "Liquid water takes on the shape of its container."   "Snow and ice are solid water."   "This is why ice floats."
 [NG] National Geographic Education, "Ice" (education.nationalgeographic.org/resource/ice):
   "Ice is water in its frozen, solid form."   "Water will freeze at zero degrees Celsius (32 degrees Fahrenheit)."
   "The expanded molecules make ice a lot lighter than liquid water, which is why ice floats."
 [DUCK] Ducksters, "Melting and Boiling" (ducksters.com/science/melting_and_boiling.php):
   "The melting point for water is 0 degrees C (32 degrees F)."   "When a solid turns into a liquid it is called melting."
   "As the energy in the molecules increases from a rise in temperature, the molecules start moving faster."
 [UCAR] UCAR Center for Science Education, "What Are Snowflakes?" (scied.ucar.edu/kids/snowstorms-blizzards/snowflakes):
   "Each snowflake is made of as many as 200 ice crystals."
 [BRIT] Britannica Kids, "ice" (kids.britannica.com/students/article/ice/274629):
   "When liquid water or water vapor becomes cold enough, it changes into solid water, called ice."   "the normal freezing point of 32° F (0° C)"
 Said as: ice is water, in its solid form; a solid can hold its own shape; liquid water takes the shape of its container (tall in a tall glass,
 wide in a round bowl: the picture of that sentence); a puddle is liquid water; when heat is added, ice melts into liquid water; ice melts at zero
 degrees Celsius, thirty-two degrees Fahrenheit; ice is made of tiny bits, much too small to see (molecules), and when it gets warmer they move
 faster; snow is frozen water; a snowflake is made of as many as two hundred ice crystals; when heat is added snow melts into water; taking away
 heat makes water freeze into ice; water freezes at zero degrees too; water can melt and freeze again and again; ice floats, it is lighter than
 liquid water.
 Taken out (not on the pages read today): ice melting faster in the sun than in the shade (no page said it), how icicles form, why ice is lighter
 (the molecules spreading out) beyond "lighter".
 Pictures that are ours, not facts: the sun's heat lines, the drawn tiny bits, the little snowflake marks in the freezer.
 Safe: no stove, no oven, no hot water, nothing to climb; the only things to do are pretend moves, rubbing hands and watching an ice cube melt on a
 plate with a grown-up; nobody puts ice in a mouth.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit
import art_gizmo as G
import art_gc_ep03 as A3      # registers gpark (and the puddle, heat lines)
import art_gc_ep07 as A
from kit import Kit, S, prop, W
from intro_gizmo import GZ_INTRO_STAGES, gz_intro_shots      # Gizmo's main intro (owner, Nov 21 2026 12:18 PM: "amazing emplement on every new video")
from episodes.gc_ep01 import WAVE, IDEA, ARMS, UP, DOWN, WIDEARMS, CURL, HOP, PULSE, OFF, ON

BOILER = ("Gizmo Explains makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 4-8. "
          "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.")
SRC = ("WHERE THE FACTS COME FROM\nScience Learning Hub, New Zealand (Melting and freezing; Solids, liquids and gases), National Geographic Education (Ice), "
       "UCAR Center for Science Education (What Are Snowflakes?), Britannica Kids (Ice), Ducksters (Melting and Boiling).")
EP = {"id": "gc_ep07", "nest": True, "beat": True, "voice": "am_michael", "speed": 0.85, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0, "wm": "brand/gizmo",      # Gizmo's OWN main intro (intro_gizmo.py): after the hook and as the last four shots
      "cast": {"gizmo": {"voice": "am_michael", "speed": 0.85}},
      "title": "Why Does Ice Melt? Gizmo Explains", "thumb_text": "DRIP DRIP", "series": "Gizmo Explains",
      "description": ("Why does ice melt? Gizmo the robot watches an ice cube turn into a puddle by his sunny window, finds out what solids and liquids "
                      "are, sees snow melt in the yard and turns water back into ice in his freezer. A gentle science lesson for ages 4-8 with questions "
                      "to answer, things to try and a quiz at the end.\n"
                      "Kids learn that ice is water in its solid form, that a solid holds its own shape while liquid water takes the shape of its "
                      "container, that ice melts into water when heat is added, that ice melts at 0 degrees Celsius (32 degrees Fahrenheit), that snow "
                      "is frozen water and a snowflake can have as many as 200 ice crystals, that taking heat away makes water freeze, that water can "
                      "melt and freeze again and again, and that ice floats.\n\n" + BOILER + "\n\n" + SRC),
      "tags": ["why does ice melt", "melting and freezing for kids", "solid and liquid", "states of matter for kids", "ice and water",
               "science for kids", "how does water freeze", "snow melting", "Gizmo Explains", "Gizmo the robot", "preschool science", "kindergarten science"]}

GX, GY, GS = 700, 900, .7
STAGES = {"glab": [("gizmo", "gizmo", GX, GY, GS)],
          "gbench": [("gizmo", "gizmo", 520, 860, .66)],
          "gpark": [("gizmo", "gizmo", 470, 960, .6)],       # on the grass, left of the path
          "gsnow": [("gizmo", "gizmo", 560, 930, .62)],      # in the snow, left of the shed
          "gwindow": [("gizmo", "gizmo", 560, 900, .66)],    # never in the picture (hidden in every gwindow shot)
          "gkitchen": [("gizmo", "gizmo", 300, 900, .5)], **GZ_INTRO_STAGES}     # never in the picture (hidden in every gkitchen shot)
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
GP = lambda place: WV(place, ["gizmo"], floor=.72, top=.42)
GPL = lambda place: WV(place, ["gizmo"], floor=.62, top=.42)        # Gizmo smaller: room for a word under him
GCAM = lambda place, w=1000: C(place, "gizmo", "all", w)


# ------------------------------------------------------------------ moves
def MELT(at, sel, d=3.0, s=.4, what="the ice melts into a puddle"):
    return [("to", at, sel + "-body", {"scale": s, "transformOrigin": "50% 100%", "duration": d, "ease": "none"}, what),
            ("fromto", at, sel + "-pud", {"opacity": 0, "scaleX": .4, "transformOrigin": "50% 50%"}, {"opacity": 1, "scaleX": 1, "duration": d, "ease": "none"}, ""),
            ("to", at, sel + "-drip", {"opacity": 1, "duration": .3}, "")]
def MELTED(sel, s=.4):             # already melted when the shot starts
    return [("fromto", 0, sel + "-body", {"scale": s, "transformOrigin": "50% 100%"}, {"scale": s, "transformOrigin": "50% 100%", "duration": .01}, ""),
            ("fromto", 0, sel + "-pud", {"opacity": 1}, {"opacity": 1, "duration": .01}, "")]
def WARM(at, sel): return [ON(at, sel + "-h", "warm heat lines rise"), ("to", at, sel + "-h", {"y": "-=24", "duration": .8, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "")]
def WIGGLE(at, sel, d=.07, n=40, what="the tiny bits move fast"):
    return ("to", at, sel + " > g", {"x": "+=12", "duration": d, "yoyo": True, "repeat": n, "ease": "sine.inOut", "stagger": {"each": .03}}, what)
def SLOW(sel): return ("to", 0, sel + " > g", {"x": "+=4", "duration": .5, "yoyo": True, "repeat": 9, "ease": "sine.inOut", "stagger": {"each": .05}}, "the tiny bits move a little")
def RISE(at, sel, d=2.0): return [("fromto", at, sel + "-red", {"scaleY": .25, "transformOrigin": "50% 100%"}, {"scaleY": 1, "transformOrigin": "50% 100%", "duration": d, "ease": "power1.out"}, "the red line rises to the mark"),
                                  ("to", at, sel + "-mark", {"opacity": 1, "duration": .3, "delay": d}, "")]
def MARKED(sel): return ("fromto", 0, sel + "-mark", {"opacity": 1}, {"opacity": 1, "duration": .01}, "")
def BOB(sel): return ("to", 0, sel, {"y": "+=12", "duration": .6, "yoyo": True, "repeat": 13, "ease": "sine.inOut"}, "the ice cube bobs on the water")
def POUR(at, sel, d=2.4): return [ON(at, sel + "-s", "water pours out"), ("to", at, sel + "-s", {"opacity": 0, "duration": .3, "delay": d}, "")]
def DRIPS(at, sel, n=4): return [ON(at, sel + "-drip", "drops fall"), ("fromto", at, sel + "-drip", {"y": -30}, {"y": 70, "duration": .8, "repeat": n, "ease": "power1.in"}, "")]
def ICEMELT(at, sel, d=3.0): return ("to", at, ",".join(f"{sel}-i{k}" for k in range(6)), {"scaleY": .55, "transformOrigin": "50% 0%", "duration": d, "ease": "none"}, "the icicles get shorter")
def STIFF(at): return ARMS(at, -6, 6, 2.2, "Gizmo stands up stiff")
def FLOW(at, n=4, what="Gizmo wiggles his arms like flowing water"):
    kl = [{"rotation": r, "svgOrigin": "-120 120", "duration": .22} for _ in range(n) for r in (35, -10)] + [{"rotation": 0, "svgOrigin": "-120 120", "duration": .2}]
    kr = [{"rotation": -r, "svgOrigin": "120 120", "duration": .22} for _ in range(n) for r in (-10, 35)] + [{"rotation": 0, "svgOrigin": "120 120", "duration": .2}]
    return [("to", at, "#{p}gizmo-al", {"keyframes": kl}, what), ("to", at, "#{p}gizmo-ar", {"keyframes": kr}, "")]
def RUB(at, n=6, what="Gizmo rubs his hands together"):
    kl = [{"rotation": r, "svgOrigin": "-120 120", "duration": .14} for _ in range(n) for r in (-24, -38)] + [{"rotation": 0, "svgOrigin": "-120 120", "duration": .2}]
    kr = [{"rotation": -r, "svgOrigin": "120 120", "duration": .14} for _ in range(n) for r in (-38, -24)] + [{"rotation": 0, "svgOrigin": "120 120", "duration": .2}]
    return [("to", at, "#{p}gizmo-al", {"keyframes": kl}, what), ("to", at, "#{p}gizmo-ar", {"keyframes": kr}, "")]
def SHIVER(at, n=24): return ("to", at, "#{p}gizmo-body", {"x": "+=7", "duration": .05, "yoyo": True, "repeat": n, "ease": "none"}, "Gizmo shivers")
def FADE(at, sel): return ("to", at, sel, {"opacity": 0, "duration": .4}, "")
def SHOWN(*sels): return ("fromto", 0, ",".join(sels), {"opacity": 1}, {"opacity": 1, "duration": .01}, "")


# ------------------------------------------------------------------ places, cameras, props
# the kitchen (Gizmo never in the picture): counter top at y 750
KIT = (960, 560, 1920); KITP = (960, 560, 1700)
ICEC = (960, 600, 900); ICECP = (960, 600, 1000)                  # close on the ice cube on its plate
def kplate(): return prop("pl", A.plate, 960, 752, 1.0, p=(960, 752, .9))
def kice(name="ic"): return prop(name, A.ice, 960, 748, 1.0, p=(960, 748, .9))
JUGC = (1060, 560, 1300); JUGCP = (1100, 580, 1300)
def kglass(): return prop("gl", A.glass, 700, 752, 1.0, p=(860, 752, .8))
def kbowl(): return prop("bw", A.bowl, 1240, 752, 1.0, p=(1240, 752, .75))
def kjug(x=990, y=470): return prop("jg", A.cup_pour, x, y, 1.0, p=(x + 40, y + 20, .9))
def ktray(): return prop("tr", A.tray, 960, 640, 1.0, p=(960, 660, .8))
TRAYC = (960, 560, 1300); TRAYCP = (960, 560, 1300)
def kgice(): return prop("gi", A.glass_ice, 960, 752, 1.0, p=(960, 752, .9))
GIC = (960, 580, 900); GICP = (960, 590, 1000)

# the sunny lab window (Gizmo never in the picture): sill top at y 740, the sun's beam falls near x 1150
WIN = (960, 480, 1600); WINP = (1050, 520, 1500)
WINC = (1120, 600, 900); WINCP = (1120, 600, 1000)
def wplate(): return prop("pl", A.plate, 1120, 742, .9, p=(1120, 742, .85))
def wice(): return prop("ic", A.ice, 1120, 738, .9, p=(1120, 738, .85))
def wheat(): return prop("ht", A3.heat, 1120, 500, .7, p=(1120, 500, .7))

# the snowy yard: the shed's roof edge at y 440 (x 1330-1870)
SNOWW = (960, 540, 1920); SNOWP = (900, 560, 1700)
PILEC = (900, 640, 1200); PILECP = (900, 640, 1200)
def spile(): return prop("sp", A.snowpile, 900, 900, 1.0, p=(900, 900, .9))
def ssun(): return prop("su", G.warm_sun, 420, 220, .6, p=(620, 260, .5))
SHEDC = (1600, 520, 1000); SHEDCP = (1600, 540, 1000)
def sicicles(): return prop("ic", A.icicles, 1600, 448, 1.0, p=(1600, 448, 1.0))

# the park: a puddle on the path
PARKC = (960, 720, 1300); PARKCP = (1000, 760, 1200)
def ppud(): return prop("pd", A3.puddle, 1100, 920, 1.0, p=(1100, 920, .8))
PARKG = GCAM("gpark", 1150)

# the picture board: props between the signs and the caption (their tops below about 0.35 of the view)
BOARD = (960, 540, 1500); PBOARD = (960, 470, 1700)
QCAM = (960, 555, 1390)
def b_ice(): return prop("bi", A.ice, 960, 760, 1.25, p=(960, 760, 1.1))
def b_glass(): return prop("bg", A.glass, 700, 770, 1.0, p=(800, 770, .8))
def b_bowl(): return prop("bb", A.bowl, 1220, 770, 1.0, p=(1150, 770, .7))
def b_cube(): return prop("bc", A.ice, 960, 760, 1.0, p=(960, 760, .9))
def b_sun(): return prop("bs", G.warm_sun, 660, 560, .62, p=(760, 480, .5))
def b_ice2(): return prop("bi", A.ice, 1220, 770, 1.0, p=(1120, 760, .8))
def b_thermo(): return prop("bt", A.thermo, 960, 780, .62, p=(960, 760, .6))
def b_bits(): return prop("bx", A.bits, 960, 600, .8, p=(960, 600, .75))
def b_flake(): return prop("bf", A.bigflake, 960, 600, .9, p=(960, 600, .8))
def b_tray(): return prop("bt2", A.tray, 960, 620, 1.1, p=(960, 620, .8))
def b_freezer(): return prop("fz", A.freezer, 960, 600, .7, p=(960, 600, .6))
def b_gice(): return prop("gi", A.glass_ice, 960, 790, 1.1, p=(960, 780, .9))
def b_pud(): return prop("pd", A3.puddle, 960, 700, 1.1, p=(960, 700, .75))

BEN = (960, 540, 1800); BENP = (900, 560, 1500)


SHOTS = [
    # ---------------------------------------------------------------- HOOK
    S("gkitchen", ICEC, "Why does ice melt? Look at this ice cube!", q=True, tag="hook: the ice cube", pcam=ICECP, hide=["gizmo"], props=[kplate(), kice()], cam2=W(ICEC, .94),
      fx=[PULSE(0.3, "#{p}ic-body", 2, 1.04), ON("w:cube!", "#{p}ic-drip", "drops run down the ice")],
      words=[("w:melt?", "?", .2, .3, 2.0, "sun", (.22, .6), 1.3)]),
    S("gkitchen", ICEC, "Drip, drip! It is turning into water!", tag="hook: it melts", pcam=ICECP, hide=["gizmo"], props=[kplate(), kice()], cam2=W(ICEC, .9), pcam2=W(ICECP, .9),
      fx=MELT(0.2, "#{p}ic", 3.2), words=[("w:Drip,", "DRIP DRIP!", .5, .14, 1.0, "sun", (.5, .36), .85)]),
    S("glab", (GX, 640, 1000), "Hi! I'm Gizmo. Let's find out why ice melts!", tag="hook: Gizmo", pcam=GP("glab"), fx=[WAVE("w:Hi!"), HOP("w:find")],
      words=[("w:Gizmo.", "GIZMO", .78, .3, 1.1, "pill", (.5, .36), .9)]),
    # ---------------------------------------------------------------- MAIN INTRO (right after the hook; again as the last four shots)
    *gz_intro_shots(),
    S("glab", WIDE, "Welcome to my lab, science fans!", trans="iris", tag="lab wide", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=[WAVE("w:Welcome", 4)],
      words=[("w:lab,", "HELLO!", .74, .5, 1.2, "pill", (.5, .36), 1.0)]),
    S("gbench", BEN, "Today, we see how ice turns into water, and how water turns back into ice!", tag="bench wide", pcam=BENP, props=[prop("gq", A.glass_ice, 1250, 752, .8, p=(1180, 752, .7))],
      fx=[BOB("#{p}gq-cube"), PULSE("w:ice!", "#{p}gq", 2, 1.05)], words=[("w:ice", "ICE!", .5, .14, 1.0, "sun", (.5, .36), .85)]),
    # ---------------------------------------------------------------- PART 1: ice is solid water; solids and liquids
    S("gkitchen", ICEC, "This ice cube is cold and hard. But what is ice made of?", part=1, tag="cold and hard", pcam=ICECP, hide=["gizmo"], props=[kplate(), kice()], cam2=W(ICEC, .92),
      fx=[PULSE("w:hard.", "#{p}ic-body", 2, 1.04)], words=[("w:made", "WHAT?", .2, .3, 1.1, "sun", (.3, .62), .9)]),
    S("paper_gz", BOARD, "What is ice made of? Water, or glass?", part=1, q=True, tag="question 1", pause=3.2, pcam=PBOARD, cam2=QCAM, props=[b_ice()],
      fx=[PULSE(0.3, "#{p}bi-body", 2, 1.04), ("signs", "w:Water,", ["WATER", "GLASS"], 0, "wait:2.0")]),
    S("paper_gz", BOARD, "Water! Ice is water, in its solid form.", part=1, tag="solid water", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_ice()],
      fx=[PULSE("w:solid", "#{p}bi-body", 3, 1.06)], words=[("w:solid", "SOLID WATER!", .5, .14, .9, "sun", (.5, .38), .75)]),
    S("paper_gz", (960, 600, 1250), "A solid can hold its own shape. This ice cube stays a cube!", part=1, tag="holds its shape", pcam=(960, 560, 1400), cam2=(960, 610, 1150), pcam2=(960, 580, 1300), props=[b_cube()],
      fx=[("to", "w:stays", "#{p}bc", {"rotation": 8, "transformOrigin": "50% 100%", "duration": .3, "yoyo": True, "repeat": 3}, "the cube rocks and keeps its shape")],
      words=[("w:cube!", "A CUBE!", .78, .3, 1.0, "sun", (.72, .38), .85)]),
    S("paper_gz", BOARD, "If we put the ice cube in a cup, does it change its shape? Yes, or no?", part=1, q=True, tag="question 1b", pause=3.2, pcam=PBOARD, cam2=QCAM,
      props=[prop("cq", A.glass, 960, 790, 1.15, p=(960, 790, 1.0)), prop("cc", A.ice, 960, 720, .55, p=(960, 730, .5))],
      fx=[OFF("#{p}cq-w"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:2.0")]),
    S("paper_gz", (960, 600, 1250), "No! It is a solid, so it stays a cube, even in the cup.", part=1, tag="still a cube", pcam=(960, 560, 1400), cam2=(960, 620, 1100), pcam2=(960, 590, 1250),
      props=[prop("cq", A.glass, 960, 790, 1.15, p=(960, 790, 1.0)), prop("cc", A.ice, 960, 720, .55, p=(960, 730, .5))],
      fx=[OFF("#{p}cq-w"), PULSE("w:solid,", "#{p}cc", 3, 1.12)], words=[("w:cube,", "STILL A CUBE!", .5, .14, .9, "sun", (.5, .36), .75)]),
    S("gkitchen", JUGC, "Now look at liquid water. Let's pour some into a bowl!", part=1, tag="pour", pcam=JUGCP, hide=["gizmo"], props=[kglass(), kbowl(), kjug()], cam2=W(JUGC, .94),
      fx=POUR("w:pour", "#{p}jg", 2.6), words=[("w:liquid", "LIQUID!", .24, .14, 1.0, "sun", (.3, .38), .85)]),
    S("gkitchen", (1240, 600, 900), "Splash! The water spreads out, all the way to the sides of the bowl.", part=1, tag="it spreads", pcam=(1240, 620, 1000), hide=["gizmo"], props=[kglass(), kbowl()], cam2=W((1240, 600, 900), .9), pcam2=W((1240, 620, 1000), .9),
      fx=[("fromto", "w:spreads", "#{p}bw-w", {"scaleX": .3, "transformOrigin": "50% 100%"}, {"scaleX": 1, "transformOrigin": "50% 100%", "duration": 1.8, "ease": "power1.out"}, "the water spreads to the sides of the bowl")],
      words=[("w:Splash!", "SPLASH!", .5, .14, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", BOARD, "Does liquid water keep its own shape? Yes, or no?", part=1, q=True, tag="question 2", pause=3.2, pcam=PBOARD, cam2=QCAM, props=[b_glass(), b_bowl()],
      fx=[PULSE(0.3, "#{p}bg-w", 2, 1.03), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:2.0")]),
    S("paper_gz", BOARD, "No! Liquid water takes the shape of its container.", part=1, tag="takes the shape", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_glass(), b_bowl()],
      fx=[PULSE("w:shape", "#{p}bg-w", 2, 1.04), PULSE("w:container.", "#{p}bb-w", 2, 1.04)], words=[("w:shape", "ITS SHAPE!", .5, .14, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", (960, 600, 1250), "Tall in a tall glass, and wide in a round bowl!", part=1, tag="tall and wide", pcam=(960, 560, 1400), cam2=(960, 610, 1150), pcam2=(960, 580, 1300), props=[b_glass(), b_bowl()],
      fx=[PULSE("w:Tall", "#{p}bg", 2, 1.05), PULSE("w:wide", "#{p}bb", 2, 1.05)],
      words=[("w:Tall", "TALL!", .24, .2, 1.0, "sun", (.3, .36), .85), ("w:wide", "WIDE!", .78, .2, 1.0, "sun", (.72, .36), .85)]),
    S("gpark", PARKC, "What about a puddle? Is a puddle a solid, or a liquid?", part=1, q=True, tag="question 3", pause=3.2, pcam=PARKCP, hide=["gizmo"], props=[ppud()], cam2=W(PARKC, .92),
      fx=[PULSE(0.3, "#{p}pd", 2, 1.03), ("signs", "w:solid,", ["SOLID", "LIQUID"], 1, "wait:2.0")]),
    S("gpark", PARKG, "A liquid! A puddle is liquid water, flat on the ground.", part=1, tag="a liquid", pcam=GPL("gpark"), props=[prop("pd", A3.puddle, 1200, 990, .8, p=(700, 1040, .6))],
      fx=[("face", "w:liquid!", "gizmo", "wow"), PULSE("w:puddle", "#{p}pd", 2, 1.05)], words=[("w:liquid!", "LIQUID!", .8, .3, .9, "sun", (.5, .67), .85)]),
    S("glab", GCAM("glab"), "Stand up tall and stiff, like a solid ice cube!", part=1, q=True, tag="stiff", pause=1.4, pcam=GPL("glab"), fx=STIFF("w:Stand"),
      words=[("w:stiff,", "STIFF!", .8, .3, .7, "sun", (.5, .67), .8)]),
    S("glab", (GX, 640, 1400), "Now wiggle, and flow, like runny water!", part=1, q=True, tag="flow", pause=1.4, pcam=GP("glab"), fx=FLOW("w:wiggle,", 5),
      words=[("w:flow,", "FLOW!", .22, .3, 1.0, "sun", (.5, .36), .8)]),
    S("gbench", (900, 560, 1500), "Say it with me. Ice is solid water!", part=1, q=True, tag="say it", pcam=GPL("gbench"), fx=[HOP("w:water!")],
      words=[("w:solid", "SOLID!", .55, .2, .9, "sun", (.5, .36), .75)]),
    S("paper_gz", BOARD, "Ice is a solid. It keeps its shape. So, why does it melt?", part=1, tag="part 1 recap", pcam=PBOARD, props=[b_ice()],
      fx=[PULSE("w:solid.", "#{p}bi-body", 2, 1.05), ON("w:melt?", "#{p}bi-drip", "drops run down the ice")], words=[("w:melt?", "WHY?", .5, .14, 1.1, "sun", (.5, .36), .9)]),
    # ---------------------------------------------------------------- PART 2: heat melts ice; 0 degrees; tiny bits move faster; snow melts
    S("gwindow", WIN, "Let's put an ice cube on a plate, by the sunny window.", part=2, trans="iris", tag="the sunny window", pcam=WINP, hide=["gizmo"], props=[wplate(), wice()], cam2=W(WIN, .95),
      fx=[PULSE("w:sunny", "#{p}ic-body", 2, 1.04)], words=[("w:sunny", "SUNNY!", .26, .2, 1.0, "sun", (.3, .36), .85)]),
    S("gwindow", WINC, "The sun warms the ice. Look, it is melting!", part=2, tag="melting", pcam=WINCP, hide=["gizmo"], props=[wheat(), wplate(), wice()], cam2=W(WINC, .92),
      fx=WARM("w:warms", "#{p}ht") + MELT("w:melting!", "#{p}ic", 3.0), words=[("w:melting!", "MELTING!", .24, .2, 1.0, "sun", (.3, .36), .85)]),
    S("paper_gz", BOARD, "What makes the ice melt? Heat, or cold?", part=2, q=True, tag="question 4", pause=3.2, pcam=PBOARD, cam2=QCAM, props=[b_sun(), b_ice2()],
      fx=[PULSE(0.3, "#{p}bs", 2, 1.04), ("signs", "w:Heat,", ["HEAT", "COLD"], 0, "wait:2.0")]),
    S("paper_gz", BOARD, "Heat! When heat is added, ice melts into liquid water.", part=2, tag="heat", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_sun(), b_ice2()],
      fx=[PULSE("w:Heat!", "#{p}bs", 2, 1.06)] + MELT("w:melts", "#{p}bi", 2.6), words=[("w:Heat!", "HEAT!", .5, .14, 1.1, "sun", (.5, .36), .9)]),
    S("glab", GCAM("glab"), "Rub your hands together. Can you feel them get warm?", part=2, q=True, tag="rub hands", pause=1.4, pcam=GPL("glab"), fx=RUB("w:Rub", 7),
      words=[("w:Rub", "RUB RUB!", .8, .3, .7, "sun", (.5, .67), .85)]),
    S("paper_gz", (960, 600, 1300), "Ice melts at zero degrees Celsius. That is thirty-two degrees Fahrenheit!", part=2, tag="zero degrees", pcam=(960, 560, 1400), cam2=(960, 610, 1200), pcam2=(960, 580, 1300), props=[b_thermo()],
      fx=RISE("w:melts", "#{p}bt", 2.0) + [PULSE("w:thirty-two", "#{p}bt-mark", 2, 1.04)]),
    S("paper_gz", BOARD, "Ice is made of tiny bits, much too small to see. Here they are, very, very big!", part=2, tag="tiny bits", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_bits()],
      fx=[SLOW("#{p}bx"), PULSE("w:big!", "#{p}bx", 2, 1.04)], words=[("w:tiny", "TINY BITS!", .5, .14, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", (960, 600, 1250), "When the ice gets warmer, do the tiny bits move faster, or stop?", part=2, q=True, tag="question 5", pause=3.2, pcam=(960, 560, 1400), cam2=(960, 610, 1150), pcam2=(960, 580, 1300), props=[b_bits()],
      fx=[SLOW("#{p}bx"), ("signs", "w:faster,", ["FASTER", "STOP"], 0, "wait:2.0")]),
    S("paper_gz", BOARD, "Faster! When it gets warmer, the tiny bits move faster, and the ice melts.", part=2, tag="faster", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_bits()],
      fx=[WIGGLE("w:Faster!", "#{p}bx")], words=[("w:Faster!", "FASTER!", .5, .14, 1.1, "sun", (.5, .36), .9)]),
    S("glab", (GX, 640, 1400), "Wiggle your fingers fast, like tiny bits of warm ice!", part=2, q=True, tag="wiggle", pause=1.4, pcam=GP("glab"), fx=FLOW("w:Wiggle", 6, "Gizmo wiggles his hands fast"),
      words=[("w:fast,", "WIGGLE!", .22, .3, 1.0, "sun", (.5, .36), .8)]),
    S("gsnow", SNOWW, "Snow is frozen water, too. Look at all this snow!", part=2, trans="iris", tag="the snowy yard", pcam=SNOWP, props=[spile()], cam2=W(SNOWW, .95),
      fx=[("face", "w:snow!", "gizmo", "wow"), WAVE("w:Look", 2)], words=[("w:snow!", "SNOW!", .5, .14, 1.1, "sun", (.5, .36), .9)]),
    S("paper_gz", BOARD, "One snowflake is made of as many as two hundred ice crystals!", part=2, tag="snowflake", pcam=PBOARD, cam2=W(BOARD, .88), props=[b_flake()],
      fx=[("to", 0.3, "#{p}bf", {"rotation": 30, "transformOrigin": "50% 50%", "duration": 5.0, "ease": "sine.inOut"}, "the snowflake turns slowly"), PULSE("w:crystals!", "#{p}bf", 2, 1.05)],
      words=[("w:hundred", "200!", .5, .14, 1.2, "sun", (.5, .36), 1.0)]),
    S("gsnow", PILEC, "Now the warm sun comes out. What happens to the snow? Does it melt, or grow?", part=2, q=True, tag="question 6", pause=3.2, pcam=PILECP, hide=["gizmo"], props=[ssun(), spile()], cam2=W(PILEC, .92),
      fx=[("fromto", 0.2, "#{p}su", {"y": 260}, {"y": 0, "duration": 1.6, "ease": "power1.out"}, "the sun comes up"), ("signs", "w:melt,", ["MELT", "GROW"], 0, "wait:2.0")]),
    S("gsnow", PILEC, "It melts! The heat turns the snow into water.", part=2, tag="snow melts", pcam=PILECP, hide=["gizmo"], props=[ssun(), spile()], cam2=W(PILEC, .9), pcam2=W(PILECP, .9),
      fx=MELT("w:melts!", "#{p}sp", 3.0, .5, "the snow melts into water"), words=[("w:melts!", "IT MELTS!", .76, .2, 1.0, "sun", (.5, .36), .8)]),
    S("gbench", (900, 560, 1500), "Say it with me. Heat makes ice melt!", part=2, q=True, tag="say it 2", pcam=GPL("gbench"), fx=[HOP("w:melt!")],
      words=[("w:Heat", "HEAT!", .55, .2, .9, "sun", (.5, .36), .75)]),
    S("paper_gz", BOARD, "Heat makes ice melt into water. But can water turn back into ice?", part=2, tag="part 2 recap", pcam=PBOARD, props=[b_sun(), b_ice2()],
      fx=MELTED("#{p}bi") + [PULSE("w:back", "#{p}bi-pud", 2, 1.06)], words=[("w:back", "BACK?", .5, .14, 1.1, "sun", (.5, .36), .9)]),
    # ---------------------------------------------------------------- PART 3: cold freezes water; 0 degrees; again and again; ice floats
    S("glab", WIDE, "Can water turn back into ice? Let's find out in the kitchen!", part=3, trans="iris", tag="back into ice", cam2=W(WIDE, 1.0), pcam=(GX + 60, 560, 1500), fx=IDEA("w:find"),
      words=[("w:ice?", "ICE?", .74, .5, 1.1, "sun", (.5, .35), .9)]),
    S("gkitchen", TRAYC, "We pour water into an ice cube tray.", part=3, tag="the tray", pcam=TRAYCP, hide=["gizmo"], props=[ktray(), kjug(700, 380)], cam2=W(TRAYC, .94),
      fx=POUR("w:pour", "#{p}jg", 2.2) + [("fromto", "w:pour", "#{p}tr-w", {"opacity": 0}, {"opacity": 1, "duration": 2.0}, "the tray fills with water")],
      words=[("w:tray.", "WATER!", .76, .2, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", BOARD, "Where do we put the tray, to make ice? In the freezer, or in the sun?", part=3, q=True, tag="question 7", pause=3.2, pcam=PBOARD, cam2=QCAM, props=[b_tray()],
      fx=[("signs", "w:freezer,", ["FREEZER", "THE SUN"], 0, "wait:2.0")]),
    S("paper_gz", (960, 600, 1250), "In the freezer! It is very cold in there.", part=3, tag="the freezer", pcam=(960, 560, 1400), cam2=(960, 610, 1150), pcam2=(960, 580, 1300), props=[b_freezer()],
      fx=[ON("w:cold", "#{p}fz-cold", "cold snowflake marks drift"), ("to", "w:cold", "#{p}fz-cold", {"y": "+=30", "duration": 1.0, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, "")],
      words=[("w:cold", "BRRR!", .78, .2, 1.0, "sun", (.72, .36), .85)]),
    S("paper_gz", BOARD, "Taking away heat makes water freeze, and turn into ice.", part=3, tag="it freezes", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_tray()],
      fx=[SHOWN("#{p}bt2-w"), ON("w:freeze,", "#{p}bt2-ice", "the water turns to ice"), FADE("w:ice.", "#{p}bt2-w")], words=[("w:freeze,", "FREEZE!", .5, .14, 1.1, "sun", (.5, .36), .9)]),
    S("paper_gz", (960, 600, 1250), "Now the water in the tray is ice. Is it a solid, or a liquid?", part=3, q=True, tag="question 7b", pause=3.2, pcam=(960, 560, 1400), cam2=(960, 610, 1150), pcam2=(960, 580, 1300), props=[b_tray()],
      fx=[SHOWN("#{p}bt2-ice"), ("signs", "w:solid,", ["SOLID", "LIQUID"], 0, "wait:2.0")]),
    S("paper_gz", BOARD, "A solid! Hard, cold ice cubes, each one keeping its shape.", part=3, tag="solid again", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_tray()],
      fx=[SHOWN("#{p}bt2-ice"), PULSE("w:Hard,", "#{p}bt2-ice", 3, 1.04)], words=[("w:solid!", "SOLID!", .5, .14, 1.1, "sun", (.5, .36), .9)]),
    S("paper_gz", (960, 600, 1300), "Water freezes at zero degrees, too. The same mark!", part=3, tag="zero again", pcam=(960, 560, 1400), cam2=(960, 610, 1200), pcam2=(960, 580, 1300), props=[b_thermo()],
      fx=[MARKED("#{p}bt"), PULSE("w:mark!", "#{p}bt-mark", 3, 1.05)], words=[("w:same", "SAME!", .5, .14, 1.0, "sun", (.5, .36), .85)]),
    S("glab", GCAM("glab"), "Shiver, like you are inside a cold freezer!", part=3, q=True, tag="shiver", pause=1.4, pcam=GPL("glab"), fx=[SHIVER("w:Shiver,", 30), CURL("w:freezer!", 1.0)],
      words=[("w:freezer!", "BRRR!", .8, .3, .8, "sun", (.5, .67), .85)]),
    S("paper_gz", BOARD, "Can ice melt, and then freeze again? Yes, or no?", part=3, q=True, tag="question 8", pause=3.2, pcam=PBOARD, cam2=QCAM, props=[b_cube()],
      fx=[("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("paper_gz", (960, 600, 1250), "Yes! Water can melt and freeze, again and again.", part=3, tag="again and again", pcam=(960, 560, 1400), cam2=(960, 610, 1150), pcam2=(960, 580, 1300), props=[b_cube()],
      fx=MELT("w:melt", "#{p}bc", 1.4, .5) + [("to", "w:freeze,", "#{p}bc-body", {"scale": 1, "duration": 1.2}, "it freezes back into a cube"), FADE("w:freeze,", "#{p}bc-pud")],
      words=[("w:again", "AGAIN!", .5, .14, 1.1, "sun", (.5, .36), .9)]),
    S("gsnow", SHEDC, "Look at the icicles on the shed. On a warm day, they drip, drip, drip!", part=3, tag="icicles", pcam=SHEDCP, hide=["gizmo"], props=[sicicles()], cam2=W(SHEDC, .92),
      fx=DRIPS("w:drip,", "#{p}ic", 3) + [ICEMELT("w:warm", "#{p}ic", 3.4)], words=[("w:icicles", "ICICLES!", .5, .82, .9, "sun", (.5, .68), .8)]),
    S("paper_gz", BOARD, "Does an ice cube float on water, or sink to the bottom?", part=3, q=True, tag="question 9", pause=3.2, pcam=PBOARD, cam2=QCAM, props=[b_gice()],
      fx=[BOB("#{p}gi-cube"), ("signs", "w:float", ["FLOAT", "SINK"], 0, "wait:2.0")]),
    S("gkitchen", GIC, "It floats! Ice is lighter than liquid water.", part=3, tag="it floats", pcam=GICP, hide=["gizmo"], props=[kgice()], cam2=W(GIC, .92),
      fx=[BOB("#{p}gi-cube"), PULSE("w:lighter", "#{p}gi-cube", 2, 1.08)], words=[("w:floats!", "IT FLOATS!", .5, .12, 1.0, "sun", (.5, .36), .85)]),
    S("gbench", (900, 560, 1500), "Say it with me. Cold makes water freeze!", part=3, q=True, tag="say it 3", pcam=GPL("gbench"), fx=[HOP("w:freeze!")],
      words=[("w:Cold", "COLD!", .55, .2, .9, "sun", (.5, .36), .75)]),
    S("gkitchen", KIT, "With a grown-up, put an ice cube on a plate, and watch it melt!", part=3, tag="watch it melt", pcam=KITP, hide=["gizmo"], props=[prop("pl", A.plate, 960, 752, 1.0, p=(960, 752, .9)), prop("ic", A.ice, 960, 748, 1.0, p=(960, 748, .9))], cam2=W(KIT, .9),
      fx=MELT("w:watch", "#{p}ic", 3.0), words=[("w:watch", "WATCH IT!", .5, .14, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", BOARD, "Heat makes ice melt. Cold makes water freeze. That is why ice melts!", part=3, tag="part 3 recap", pcam=PBOARD, props=[b_sun(), b_ice2()],
      fx=[PULSE("w:Heat", "#{p}bs", 2, 1.06)] + MELT("w:Cold", "#{p}bi", 1.0, .99, "") + [("to", "w:Cold", "#{p}bi-body", {"scale": 1, "duration": .01}, "")],
      words=[("w:Cold", "WARM AND COLD!", .5, .14, .8, "sun", (.5, .36), .7)]),
    # ---------------------------------------------------------------- QUIZ + GOODBYE
    S("glab", WIDE, "Quiz time! Let's remember what we learned.", part=4, trans="iris", tag="quiz time", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=IDEA("w:Quiz"),
      words=[("w:Quiz", "QUIZ TIME!", .74, .5, 1.3, "sun", (.5, .36), 1.0)]),
    S("gkitchen", ICEC, "What is ice? Solid water, or frozen milk?", part=4, q=True, tag="quiz 1", pause=3.2, pcam=ICECP, hide=["gizmo"], props=[kplate(), kice()], cam2=W(ICEC, .92),
      fx=[PULSE(0.3, "#{p}ic-body", 2, 1.04), ("signs", "w:Solid", ["WATER", "MILK"], 0, "wait:2.0")]),
    S("gkitchen", (960, 620, 800), "Solid water! It keeps its own shape.", part=4, tag="quiz 1 answer", pcam=(960, 620, 900), hide=["gizmo"], props=[kplate(), kice()],
      fx=[PULSE("w:shape.", "#{p}ic-body", 2, 1.05)], words=[("w:Solid", "SOLID!", .22, .2, 1.0, "sun", (.3, .36), .85)]),
    S("paper_gz", BOARD, "What makes ice melt? Heat, or a hat?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=PBOARD, cam2=QCAM, trans="iris", props=[b_sun(), b_ice2()],
      fx=[("signs", "w:Heat,", ["HEAT", "A HAT"], 0, "wait:2.0")]),
    S("paper_gz", BOARD, "Heat! The warm ice melts into water.", part=4, tag="quiz 2 answer", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_sun(), b_ice2()],
      fx=MELT("w:melts", "#{p}bi", 2.0), words=[("w:Heat!", "HEAT!", .5, .14, 1.1, "sun", (.5, .36), .9)]),
    S("paper_gz", (960, 600, 1250), "Where does water freeze into ice? In the freezer, or in the bath?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=(960, 560, 1400), cam2=(960, 610, 1150), pcam2=(960, 580, 1300), trans="iris", props=[b_freezer()],
      fx=[("signs", "w:freezer,", ["FREEZER", "THE BATH"], 0, "wait:2.0")]),
    S("paper_gz", BOARD, "In the cold freezer! The water freezes into ice.", part=4, tag="quiz 3 answer", pcam=PBOARD, cam2=W(BOARD, .9), props=[b_tray()],
      fx=[SHOWN("#{p}bt2-w"), ON("w:freezes", "#{p}bt2-ice", "the water turns to ice"), FADE("w:ice.", "#{p}bt2-w")], words=[("w:cold", "BRRR!", .5, .14, 1.1, "sun", (.5, .36), .9)]),
    S("gsnow", GCAM("gsnow", 1150), "Ice melts, and water freezes. Thanks for exploring with me!", part=4, tag="goodbye", pcam=GP("gsnow"),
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
    {"id": "gc_ep07_short1", "title": "What Is Ice Made Of? Gizmo Explains", "band": ("WHAT IS ICE", "MADE OF?"), "thumb_text": "SO COLD", "part": 1,
     "extra_first": [S("gkitchen", ICEC, "What is ice made of? Let's look closely!", part=1, q=True, tag="hook: what is ice", pcam=ICECP, hide=["gizmo"], who="gizmo",
                       props=[kplate(), kice()], fx=[PULSE(0.3, "#{p}ic-body", 2, 1.04)], pcam2=W(ICECP, .9), cam2=W(ICEC, .94), words=[("w:made", "?", .2, .3, 2.0, "sun", (.22, .6), 1.3)])]},
    {"id": "gc_ep07_short2", "title": "What Makes Ice Melt? Gizmo Explains", "band": ("WHAT MAKES", "ICE MELT?"), "thumb_text": "HEAT!", "part": 2,
     "extra_first": [S("gwindow", WINC, "What makes ice melt? Watch this ice cube!", part=2, q=True, tag="hook: what makes ice melt", pcam=WINCP, hide=["gizmo"], who="gizmo", pcam2=W(WINCP, .88),
                       cam2=W(WINC, .92), props=[wheat(), wplate(), wice()], fx=WARM(0.3, "#{p}ht") + MELT("w:Watch", "#{p}ic", 2.4),
                       words=[("w:melt?", "?", .2, .3, 2.0, "sun", (.22, .6), 1.3)])]},
    {"id": "gc_ep07_short3", "title": "Can Water Turn Back Into Ice? Gizmo Explains", "band": ("CAN WATER", "FREEZE?"), "thumb_text": "BRRR!", "part": 3,
     "extra_first": [S("gkitchen", TRAYC, "Can water turn back into ice? Let's try it!", part=3, q=True, tag="hook: back into ice", pcam=TRAYCP, hide=["gizmo"], who="gizmo", pcam2=W(TRAYCP, .88),
                       cam2=W(TRAYC, .92), props=[ktray()], fx=[SHOWN("#{p}tr-w"), PULSE(0.3, "#{p}tr", 2, 1.03)], words=[("w:ice?", "?", .82, .2, 2.0, "sun", (.75, .36), 1.3)])]},
]
for _sp in SHORTS:
    for _s in _sp["extra_first"]:
        for _f in _s["fx"]:
            if _f[0] == "word" and len(_f) > 3 and "p" in _f[3] and _s["pcam"]: _f[3]["p"]["y"] = max(_f[3]["p"]["y"], round(_s["pcam"][1] - .15 * _s["pcam"][2]))


def _lit(fn, *parts):      # a prop drawn with some of its parts shown (for a thumbnail: no timeline there)
    def f(p):
        s = fn(p)
        for x in parts: s = s.replace(f'id="{p}-{x}" opacity="0"', f'id="{p}-{x}" opacity="1"')
        return s
    return f


# thumbnails (thumb.py): the example in the picture, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "gc_ep07": {"place": "gwindow", "cam": (1120, 560, 1000), "actors": [],
                "props": [(A.plate, 1120, 742, .9), (_lit(A.ice, "pud", "drip"), 1120, 738, 1.25)],
                "words": [("DRIP", 420, 330, 210, ""), ("DRIP!", 420, 560, 210, "sun")]},
    "gc_ep07_short1": {"place": "gkitchen", "cam": (960, 600, 900), "actors": [],
                       "props": [(A.plate, 960, 752, 1.0), (A.ice, 960, 748, 1.3)],
                       "words": [("SO", 540, 1500, 220, ""), ("COLD", 540, 1730, 220, "sun")]},
    "gc_ep07_short2": {"place": "gwindow", "cam": (1120, 560, 1000), "actors": [],
                       "props": [(_lit(A3.heat, "h"), 1120, 470, .8), (A.plate, 1120, 742, .9), (_lit(A.ice, "pud", "drip"), 1120, 738, 1.1)],
                       "words": [("HEAT!", 540, 1600, 240, "sun")]},
    "gc_ep07_short3": {"place": "gkitchen", "cam": (960, 560, 1100), "actors": [],
                       "props": [(_lit(A.tray, "ice"), 960, 640, 1.2)],
                       "words": [("BRRR!", 540, 1600, 240, "sun")]},
}
