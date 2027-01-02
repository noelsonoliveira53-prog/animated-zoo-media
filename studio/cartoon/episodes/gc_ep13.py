"""gc_ep13: "How Does a Bicycle Move?" - Gizmo Explains cartoon explainer (daily run, Dec 5 2026, session_014CFVfUir3JMEMr1VzbCr7T).
Gizmo (a robot who rolls on a base) hosts in his lab, at his bench, in the park, on the bike path, in the hills and in his music corner ("beat").
Three parts, each cut whole into one Short: 1. pedals and chain: a bike has a seat, two wheels, two pedals and a chain; you push the pedals with
your feet, round in a circle; the crank carries the big front gear; the chain connects the pedals to the back wheel and turns it, so the bike moves
forward; 2. wheels, steering, stopping: a wheel is a hub, spokes, a metal rim and a rubber tyre; tyres are filled with air; turning the handlebars
moves the front wheel and steers the bike; you squeeze the brakes to stop; brake pads squeeze the sides of the rim; a helmet makes riding much
safer; 3. how bikes began, and gears: in 1817 a German professor made the first two-wheeled machine; it had no pedals: riders pushed their feet on
the ground; in the 1860s inventors added pedals to the front wheel; later gears made riding over hills much easier; the chain moves from one gear
to the next.

FACTS, read at the source on Dec 5 2026 (pages read in full in this session by the page reader; quotes copied from the page text, under 125 characters):
 [KID] Kiddle, "Bicycle facts for kids" (kids.kiddle.co/Bicycle):
   "You ride a bike by pushing the pedals with your feet to make it move forward."
   "It has a seat, two wheels, two pedals, and a metal chain that connects the pedals to the back wheel."
   "This moves the chain, which then turns the back wheel of the bike."   "This makes the bike move forward."
   "Turning the handlebars from side to side moves the front wheel, which steers the bike."
   "In 1888, a Scottish inventor named John Boyd Dunlop re-invented a type of tire filled with air."
   "In 1817, a German professor named Baron Karl von Drais created the first two-wheeled machine."
   "However, it didn't have pedals."   "Riders had to push their feet on the ground to make it go."
   "In the 1860s, French inventors added pedals to the front wheel."   "Later, gears were added, which made riding over hills much easier."
   "Wearing a helmet makes bicycle riding much safer."
 [WIS] Wisconsin Department of Transportation, "Bike parts" (wisconsindot.gov/Pages/safety/education/bike/bikeparts.aspx):
   "You press down on the pedals with your feet and push them in a circular motion to move."
   "You squeeze them to make your bike stop moving."   "They also help you steer, or move, the bike in the direction that you want to go."
 [BRI] Britannica, "Bicycle design" (britannica.com/technology/bicycle/Bicycle-design):
   "The right crank carries the chainwheel (or chainwheels)."   "Caliper brakes squeeze two pads against the sides of the rim."
   "Air pressure is contained by a butyl rubber inner tube with either a Presta or a Schrader valve."
   "The rear derailleur moves the chain from one rear sprocket to the next."
 [HSW] HowStuffWorks, "How Bicycles Work" (science.howstuffworks.com/bicycle.htm):
   "The wheels - The wheels are made of a hub, the spokes, the metal rim and the rubber tire."
   "The chain naturally slips from one gear to the next as you turn the pedals."
   "In a penny-farthing bicycle, the pedals and the front wheel are directly connected" (part of a longer sentence)
   "it lets the rider climb the steepest hill very slowly or race almost as fast as a car!"
 NOT READ: britannica.com/technology/bicycle (the page did not load): nothing is taken from it.
 Said as: a bike has a seat, two wheels, two pedals and a chain; you push the pedals with your feet, round and round in a circle; the pedals turn a
 big gear in the middle (the chainwheel, carried by the crank); the chain connects the pedals to the back wheel; the chain turns the back wheel and
 the bike moves forward; a wheel has a hub, spokes, a metal rim and a rubber tyre; bike tyres are filled with air; turning the handlebars moves the
 front wheel and steers the bike; you squeeze the brakes to stop; two brake pads squeeze the sides of the rim; a helmet makes riding much safer;
 in 1817 a German professor made the first two-wheeled machine; it had no pedals; riders pushed their feet on the ground; in the 1860s inventors put
 pedals on the front wheel; later bikes got gears; gears make riding over hills much easier; the chain moves from one gear to the next.
 Not said: the inventor's name, Dunlop, the word "derailleur", which gear is easier, balance, speed numbers, how to ride, anything about traffic.
 Pictures that are ours, not facts: the gear teeth counts, the 16 spokes, the colours, the brake drawn on the front wheel only, the hill.
 Safe: nothing a child could copy unsafely: the things to do are making circles with the hands, steering with the hands in the air, squeezing the
 hands, stamping the feet on the spot. Nobody rides in the video (the bikes move by themselves), so no rider without a helmet is shown.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit
import art_gizmo as G
import art_gc_ep03 as A3      # registers gpark, ghills
import art_gc_ep08 as A8      # registers gmusic
import art_gc_ep13 as A
from kit import Kit, S, prop, W
from intro_gizmo import GZ_INTRO_STAGES, gz_intro_shots      # Gizmo's main intro (owner, Nov 21 2026 12:18 PM: "amazing emplement on every new video")
from episodes.gc_ep01 import WAVE, IDEA, ARMS, UP, DOWN, WIDEARMS, CURL, HOP, PULSE, OFF, ON

BOILER = ("Gizmo Explains makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 4-8. "
          "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.")
SRC = ("Where the facts come from: Kiddle (Bicycle facts for kids), Wisconsin Department of Transportation (Bike parts), "
       "Britannica (Bicycle design), HowStuffWorks (How Bicycles Work).")
EP = {"id": "gc_ep13", "nest": True, "beat": True, "voice": "am_michael", "speed": 0.85, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0, "wm": "brand/gizmo",      # Gizmo's OWN main intro (intro_gizmo.py): after the hook and as the last four shots
      "cast": {"gizmo": {"voice": "am_michael", "speed": 0.85}},
      "title": "How Does a Bicycle Move? Gizmo Explains", "thumb_text": "PEDAL POWER!", "series": "Gizmo Explains",
      "description": ("How does a bicycle move? Gizmo the robot rolls on a base, so he finds out how a bike goes: you push the pedals with your "
                      "feet, the pedals turn a big gear, and the chain turns the back wheel, so the bike moves forward. A gentle science lesson "
                      "for ages 4-8 with questions to answer, things to try and a quiz at the end.\n"
                      "Kids learn the parts of a wheel, that bike tires are filled with air, that the handlebars steer the front wheel, that "
                      "brake pads squeeze the rim to stop, that a helmet makes riding safer, that the first two-wheeled machine of 1817 had no "
                      "pedals, and that gears make riding over hills much easier.\n\n"
                      + BOILER + "\n\n" + SRC),
      "tags": ["how does a bicycle move", "how does a bike work", "bicycle for kids", "bike chain", "bike parts for kids", "pedals and chain",
               "history of the bicycle", "bike gears", "science for kids", "Gizmo Explains", "Gizmo the robot", "kindergarten science"]}

GX, GY, GS = 700, 900, .7
TX, TY, TS = 430, 930, .6        # the bike path: Gizmo at the left, the bike at the right
STAGES = {"glab": [("gizmo", "gizmo", GX, GY, GS)],
          "gbench": [("gizmo", "gizmo", 520, 860, .66)],
          "gpark": [("gizmo", "gizmo", 470, 960, .6)],
          "gtrack": [("gizmo", "gizmo", TX, TY, TS)],
          "gmusic": [("gizmo", "gizmo", 470, 930, .6)],
          "ghills": [("gizmo", "gizmo", 300, 900, .5)], **GZ_INTRO_STAGES}     # never in the picture (hidden in every ghills shot)
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
GP = lambda place: WV(place, ["gizmo"], floor=.72, top=.42)
GPL = lambda place: WV(place, ["gizmo"], floor=.62, top=.42)        # Gizmo smaller: room for a word under him
GCAM = lambda place, w=1000: C(place, "gizmo", "all", w)


# ------------------------------------------------------------------ moves
def SETON(*sels): return ("fromto", 0, ",".join(sels), {"opacity": 1}, {"opacity": 1, "duration": .01}, "")
def SPIN(at, sel, turns=2.0, d=3.0, ox=0, oy=0, ease="none", what="the wheel turns"):
    return ("fromto", at, sel, {"rotation": 0, "svgOrigin": f"{ox} {oy}"}, {"rotation": 360 * turns, "svgOrigin": f"{ox} {oy}", "duration": d, "ease": ease}, what)
def RIDE(at, name, d=3.0, turns=1.2, dx=0, what="the bike rolls: pedals, chain and wheels turn"):
    """Pedal turns, the chain moves and both wheels turn (the back wheel 2.2 times as fast as the pedals, as the small gear); dx moves the bike."""
    p = "#{p}" + name
    out = [SPIN(at, p + "-crank", turns, d, what=what), SPIN(at, p + "-wr", turns * 2.2, d, what=""), SPIN(at, p + "-wf", turns * 2.2, d, what=""),
           ("fromto", at, p + "-chain", {"strokeDashoffset": 0}, {"strokeDashoffset": -round(turns * 2 * 3.1416 * A.CR), "duration": d, "ease": "none"}, "")]
    if dx: out.append(("to", at, p + "_w", {"x": f"+={dx}", "duration": d, "ease": "sine.inOut"}, ""))
    return out
def PEDALHANDS(at, n=4, what="Gizmo makes circles with his hands, like pedals"):
    kr = [{"rotation": r, "svgOrigin": "120 120", "duration": .22} for _ in range(n) for r in (-50, -84)] + [{"rotation": 0, "svgOrigin": "120 120", "duration": .3}]
    kl = [{"rotation": r, "svgOrigin": "-120 120", "duration": .22} for _ in range(n) for r in (84, 50)] + [{"rotation": 0, "svgOrigin": "-120 120", "duration": .3}]
    return [("to", at, "#{p}gizmo-ar", {"keyframes": kr}, what), ("to", at, "#{p}gizmo-al", {"keyframes": kl}, "")]
def STEER(at, what="Gizmo steers left and right"):
    k = [{"rotation": a, "svgOrigin": "0 0", "duration": .4} for a in (-8, 8, -8, 0)]
    return [("to", at, "#{p}gizmo-body", {"keyframes": k}, what)] + WIDEARMS(at, 1.4)[1:] + [WIDEARMS(at, 1.4)[0]]
def SQUEEZE(at, name, what="the brake lever is squeezed and the pads press on the rim"):
    p = "#{p}" + name
    return [("to", at, p + "-lever", {"rotation": -14, "svgOrigin": "300 -232", "duration": .3, "yoyo": True, "repeat": 3}, what),
            ("to", at, p + "-pads", {"y": 10, "duration": .3, "yoyo": True, "repeat": 3}, "")]
def BOB(at, name, dy=-40, d=1.2, what="it bobs up"):
    return ("to", at, "#{p}" + name + "_w", {"y": f"+={dy}" if dy > 0 else f"-={-dy}", "duration": d, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, what)


# ------------------------------------------------------------------ cameras, props
# the bike on the bike path: tyres on y 900
def tbike(name="bk", x=1250, s=.6, p=None): return prop(name, A.bike, x, 900 - 340 * s, s, p=p or (960, 900 - 340 * .38, .38))
TRACK = (960, 560, 1920); TRACKP = (760, 600, 1700)                     # Gizmo and the bike
TBIKE = (1250, 640, 1250); TBIKEP = (1250, 690, 1000)                 # the bike alone (Gizmo out of the picture at the left)
def bbike(name="bb", x=1100): return prop(name, A.bike, x, 640, .52, p=(1000, 690, .45))   # alone, no Gizmo: the hook and answers
HOOK = (1100, 600, 1150); HOOKP = (1000, 640, 1000)

# the picture board: props between the signs and the caption
BOARD = (960, 540, 1500); PBOARD = (960, 470, 1700)
QBIG = (960, 560, 1800); PQBIG = (960, 470, 1980)        # a question's 20% pull-out
def b_bike(name="bk"): return prop(name, A.bike, 960, 520, .72, p=(960, 610, .58))
def b_wheel(): return prop("wh", A.bike, 640, 470, 1.25, p=(560, 520, 1.2))          # close on the front wheel (FW at 340, 130)
WHEEL = (1065, 630, 1300); WHEELP = (968, 476, 1400)
def b_crank(): return prop("cr", A.bike, 1060, 400, 1.3, p=(1060, 400, 1.3))         # close on the pedals and chain (BB at -20, 150)
CRANK = (880, 620, 1250); CRANKP = (940, 640, 1100)
def b_bars(): return prop("hb", A.bike, 700, 760, 1.25, p=(660, 820, 1.2))           # close on the handlebars and brake (bars at 250, -230)
BARS = (1060, 470, 1300); BARSP = (1030, 520, 1100)
def b_drais(name="dr"): return prop(name, A.draisine, 960, 520, .8, p=(960, 620, .6))
def b_tall(name="tw"): return prop(name, A.tallwheel, 960, 560, .78, p=(960, 640, .62))
def b_gears(name="gs"): return prop(name, A.gears, 960, 580, 1.25, p=(960, 680, 1.1))
def b_helmet(name="hm"): return prop(name, A.helmet, 960, 600, 1.1, p=(960, 690, .8))
# the hill (ghills, Gizmo hidden)
HILL = (960, 600, 1700); HILLP = (1000, 620, 1500)
def hhill(): return prop("hl", A.hill, 960, 620, 1.0, p=(1000, 640, .82))

SHOTS = [
    # ---------------------------------------------------------------- HOOK (the first frame: the bike, big)
    S("gpark", HOOK, "How does a bicycle move? Look! The wheels go round and round!", q=True, tag="hook: the bike", pcam=HOOKP, hide=["gizmo"], props=[bbike()], cam2=W(HOOK, 1.08),
      fx=RIDE(0.2, "bb", 4.5, 1.4) + [ON("w:round:1", "#{p}bb-rwg", ""), ON("w:round:1", "#{p}bb-fwg", "both wheels light up")],
      words=[("w:round:1", "ROUND!", .2, .2, 1.1, "sun", (.5, .34), .9)]),
    S("paper_gz", BOARD, "Pedals, a chain, and wheels all work together!", tag="hook: parts", pcam=PBOARD, props=[b_bike()], cam2=W(BOARD, .9),
      fx=[ON("w:Pedals,", "#{p}bk-pg", "the pedals light up"), ON("w:chain,", "#{p}bk-cg", "the chain lights up"), ON("w:wheels", "#{p}bk-rwg", ""), ON("w:wheels", "#{p}bk-fwg", "the wheels light up")],
      words=[("w:together!", "TOGETHER!", .5, .14, 1.0, "sun", (.5, .34), .85)]),
    S("glab", (GX, 640, 1000), "Hi! I'm Gizmo. I roll on my base, but today, let's find out how a bicycle moves!", tag="hook: Gizmo", pcam=GP("glab"), fx=[WAVE("w:Hi!"), HOP("w:find")],
      words=[("w:Gizmo.", "GIZMO", .78, .3, 1.1, "pill", (.5, .36), .9)]),
    # ---------------------------------------------------------------- MAIN INTRO (right after the hook; again as the last four shots)
    *gz_intro_shots(),
    S("glab", WIDE, "Welcome to my lab, little riders!", trans="iris", tag="lab wide", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=[WAVE("w:Welcome", 4)],
      words=[("w:lab,", "HELLO!", .74, .5, 1.2, "pill", (.5, .36), 1.0)]),
    S("paper_gz", W(BOARD, .94), "Today, we find out how pedals make a bike go, how we steer and stop, and how bikes began!", tag="today", pcam=PBOARD, props=[b_bike()], cam2=W(BOARD, .86),
      fx=[ON("w:pedals", "#{p}bk-pg", ""), ON("w:steer", "#{p}bk-hg", ""), ON("w:stop,", "#{p}bk-lg", "")] + RIDE("w:find", "bk", 5.0, 1.6),
      words=[("w:began!", "LET'S GO!", .5, .14, 1.0, "sun", (.5, .34), .85)]),
    # ---------------------------------------------------------------- PART 1: pedals and chain
    S("paper_gz", BOARD, "Here is a bicycle. It has a seat, two wheels, two pedals, and a metal chain!", part=1, trans="iris", tag="parts", pcam=PBOARD, props=[b_bike()], cam2=W(BOARD, .9),
      fx=[ON("w:seat,", "#{p}bk-seatg", "the seat lights up"), ON("w:wheels,", "#{p}bk-rwg", ""), ON("w:wheels,", "#{p}bk-fwg", "the wheels light up"),
          ON("w:pedals,", "#{p}bk-pg", "the pedals light up"), ON("w:chain!", "#{p}bk-cg", "the chain lights up")],
      words=[("w:bicycle.", "BICYCLE!", .82, .14, .95, "sun", (.5, .34), .8)]),
    S("gtrack", (1250, 600, 1500), "What makes a bike move? Pushing the pedals, or ringing the bell?", part=1, q=True, tag="question 1", pause=3.2, pcam=(1200, 620, 1300),
      cam2=(1250, 600, 1800), pcam2=(1200, 620, 1600), props=[tbike(p=(1200, 900 - 340 * .45, .45))], hide=["gizmo"],
      fx=RIDE(0.3, "bk", 2.4, .8) + [("signs", "w:Pushing", ["PEDALS", "BELL"], 0, "wait:2.0")]),
    S("paper_gz", CRANK, "Pushing the pedals! You push the pedals with your feet, round and round, in a circle.", part=1, tag="pedals", pcam=CRANKP, cam2=W(CRANK, .9), pcam2=W(CRANKP, .92), props=[b_crank()],
      fx=[ON("w:Pushing", "#{p}cr-pg", "the pedals light up"), SPIN("w:feet,", "#{p}cr-crank", 1.5, 3.2, what="the pedals go round in a circle")],
      words=[("w:circle.", "CIRCLE!", .5, .14, .95, "sun", (.5, .62), .8)]),
    S("glab", (GX, 640, 1400), "Make circles with your hands, like pedals. Round and round!", part=1, q=True, tag="hand circles", pause=2.2, pcam=GP("glab"),
      fx=PEDALHANDS("w:circles", 5) + [HOP("w:round!")], words=[("w:circles", "ROUND!", .22, .3, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", W(CRANK, .94), "The pedals turn a big gear in the middle. Look at all its teeth!", part=1, trans="iris", tag="big gear", pcam=CRANKP, cam2=W(CRANK, .86), props=[b_crank()],
      fx=[ON("w:gear", "#{p}cr-gg", "the big gear lights up"), SPIN("w:turn", "#{p}cr-crank", 1.0, 3.0, what="the big gear turns")],
      words=[("w:gear", "GEAR!", .82, .14, 1.0, "sun", (.5, .62), .85)]),
    S("paper_gz", QBIG, "What goes from the big gear to the back wheel? A chain, or a string?", part=1, q=True, tag="question 2", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_bike()],
      fx=[SETON("#{p}bk-gg"), ("signs", "w:chain,", ["CHAIN", "STRING"], 0, "wait:2.0")]),
    S("paper_gz", CRANK, "A chain! The chain connects the pedals to the back wheel.", part=1, tag="chain", pcam=CRANKP, cam2=W(CRANK, .9), pcam2=W(CRANKP, .92), props=[b_crank()],
      fx=[ON("w:chain!", "#{p}cr-cg", "the chain lights up")] + RIDE("w:connects", "cr", 3.0, 1.0), words=[("w:chain!", "CHAIN!", .5, .14, 1.0, "sun", (.5, .62), .85)]),
    S("paper_gz", QBIG, "When the chain moves, which wheel does it turn? The front wheel, or the back wheel?", part=1, q=True, tag="question 3", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_bike()],
      fx=[SETON("#{p}bk-cg"), ("signs", "w:front", ["FRONT", "BACK"], 1, "wait:2.0")]),
    S("gtrack", TBIKE, "The back wheel! The chain turns the back wheel, and the bike moves forward.", part=1, tag="back wheel", pcam=TBIKEP, cam2=W(TBIKE, 1.1), pcam2=W(TBIKEP, 1.1), hide=["gizmo"],
      props=[tbike(p=(1250, 900 - 340 * .4, .4))], fx=[ON("w:back:1", "#{p}bk-rwg", "the back wheel lights up"), ON("w:forward.", "#{p}bk-go", "an arrow points forward")] + RIDE("w:turns", "bk", 3.2, 1.2),
      words=[("w:back:1", "BACK!", .22, .2, 1.1, "sun", (.5, .34), .9)]),
    S("paper_gz", QBIG, "Do you push the pedals with your hands, or with your feet?", part=1, q=True, tag="question 4", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_bike()],
      fx=[SETON("#{p}bk-pg"), ("signs", "w:hands,", ["HANDS", "FEET"], 1, "wait:2.0")]),
    S("gpark", HOOK, "With your feet! Press down, and the pedals go round and round.", part=1, tag="feet", pcam=HOOKP, hide=["gizmo"], props=[bbike()], cam2=W(HOOK, 1.08),
      fx=[ON("w:feet!", "#{p}bb-pg", "the pedals light up")] + RIDE("w:Press", "bb", 3.0, 1.2), words=[("w:feet!", "FEET!", .2, .2, 1.1, "sun", (.5, .34), .9)]),
    S("gbench", (900, 560, 1500), "Say it with me, friends. Pedals, chain, wheel!", part=1, q=True, tag="say it", pcam=GPL("gbench"), fx=[HOP("w:Pedals,"), HOP("w:chain,"), HOP("w:wheel!")],
      words=[("w:wheel!", "WHEEL!", .78, .62, .9, "sun", (.5, .36), .75)]),
    S("paper_gz", BOARD, "Feet push the pedals, and the chain turns the back wheel, so the bike moves forward. But how do we steer? Let's see!", part=1, tag="part 1 recap", pcam=PBOARD, props=[b_bike()],
      fx=[ON("w:pedals,", "#{p}bk-pg", ""), ON("w:chain", "#{p}bk-cg", ""), ON("w:back", "#{p}bk-rwg", "")] + RIDE("w:turns", "bk", 2.4, .8), words=[("w:steer?", "STEER?", .82, .14, 1.0, "sun", (.5, .34), .85)]),
    # ---------------------------------------------------------------- PART 2: wheels, steering, stopping, helmet
    S("gtrack", TRACK, "A bicycle has two wheels. Let's look at one wheel up close!", part=2, trans="iris", tag="two wheels", pcam=TRACKP, cam2=W(TRACK, 1.0), props=[tbike()],
      fx=[WAVE("w:bicycle", 2), ON("w:two", "#{p}bk-rwg", ""), ON("w:two", "#{p}bk-fwg", "both wheels light up"), HOP("w:close!")], words=[("w:two", "TWO!", .5, .2, 1.1, "sun", (.5, .36), .9)]),
    S("paper_gz", WHEEL, "It has a hub in the middle, thin spokes, a metal rim, and a rubber tire.", part=2, tag="wheel parts", pcam=WHEELP, cam2=W(WHEEL, .92), pcam2=W(WHEELP, .94), props=[b_wheel()],
      fx=[ON("w:hub", "#{p}wh-hubg", "the hub lights up"), ON("w:spokes,", "#{p}wh-spg", "the spokes light up"), ON("w:rim,", "#{p}wh-rimg", "the rim lights up"), ON("w:tire.", "#{p}wh-tg", "the tyre lights up")],
      words=[("w:hub", "HUB!", .85, .16, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", QBIG, "What is inside a bike tire? Air, or water?", part=2, q=True, tag="question 5", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_bike()],
      fx=[SETON("#{p}bk-tg"), ("signs", "w:Air,", ["AIR", "WATER"], 0, "wait:2.0")]),
    S("paper_gz", WHEEL, "Air! Bike tires are filled with air.", part=2, tag="air", pcam=WHEELP, cam2=W(WHEEL, .92), pcam2=W(WHEELP, .94), props=[b_wheel()],
      fx=[SETON("#{p}wh-tg"), ON("w:filled", "#{p}wh-air", "dots of air in the tyre"), PULSE("w:air.", "#{p}wh-air", 2, 1.03)], words=[("w:Air!", "AIR!", .85, .16, 1.1, "sun", (.5, .34), .9)]),
    S("paper_gz", BARS, "Now, how do we steer? We hold the handlebars.", part=2, trans="iris", tag="handlebars", pcam=BARSP, cam2=W(BARS, .92), pcam2=W(BARSP, .94), props=[b_bars()],
      fx=[ON("w:handlebars.", "#{p}hb-hg", "the handlebars light up"), PULSE("w:hold", "#{p}hb-hg", 2, 1.02)], words=[("w:steer?", "STEER?", .8, .14, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", QBIG, "When you turn the handlebars, which wheel turns? The front wheel, or the back wheel?", part=2, q=True, tag="question 6", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_bike()],
      fx=[SETON("#{p}bk-hg"), ("signs", "w:front", ["FRONT", "BACK"], 0, "wait:2.0")]),
    S("gtrack", TBIKE, "The front wheel! Turning the handlebars moves the front wheel, and steers the bike.", part=2, tag="steer", pcam=TBIKEP, cam2=W(TBIKE, 1.1), pcam2=W(TBIKEP, 1.1), hide=["gizmo"],
      props=[tbike(p=(1250, 900 - 340 * .4, .4))], fx=[ON("w:front:1", "#{p}bk-fwg", "the front wheel lights up"), ON("w:steers", "#{p}bk-turn", "a curved arrow: the bike turns")] + RIDE("w:Turning", "bk", 3.0, 1.0),
      words=[("w:front:1", "FRONT!", .22, .2, 1.1, "sun", (.5, .34), .9)]),
    S("glab", (GX, 640, 1400), "Hold your hands out, like on handlebars. Steer left, and steer right!", part=2, q=True, tag="steer copy", pause=2.2, pcam=GP("glab"),
      fx=STEER("w:Steer:1") + [HOP("w:right!")], words=[("w:Steer:1", "STEER!", .22, .3, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", BARS, "To stop, we use the brakes. Squeeze the brake lever!", part=2, trans="iris", tag="brakes", pcam=BARSP, cam2=W(BARS, .92), pcam2=W(BARSP, .94), props=[b_bars()],
      fx=[ON("w:brakes.", "#{p}hb-lg", "the brake lever lights up")] + SQUEEZE("w:Squeeze", "hb"), words=[("w:stop,", "STOP!", .8, .14, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", QBIG, "What do the brakes squeeze? The wheel's rim, or the seat?", part=2, q=True, tag="question 7", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_bike()],
      fx=[SETON("#{p}bk-lg"), ("signs", "w:rim,", ["RIM", "SEAT"], 0, "wait:2.0")]),
    S("paper_gz", WHEEL, "The rim! Brake pads squeeze the sides of the rim, and the wheel stops.", part=2, tag="pads", pcam=WHEELP, cam2=W(WHEEL, .92), pcam2=W(WHEELP, .94), props=[b_wheel()],
      fx=[SPIN(0.2, "#{p}wh-wf", 1.2, 4.6, 0, 0, "power2.out", "the wheel turns, slows down and stops"), ON("w:pads", "#{p}wh-bpg", "the brake pads light up"),
          ON("w:rim,", "#{p}wh-rimg", "")] + SQUEEZE("w:squeeze", "wh")[1:], words=[("w:rim!", "RIM!", .85, .16, 1.1, "sun", (.5, .34), .9)]),
    S("glab", (GX, 640, 1400), "Squeeze your hands, like brakes. Squeeze, and stop!", part=2, q=True, tag="squeeze copy", pause=2.0, pcam=GP("glab"),
      fx=[CURL("w:Squeeze:2", 1.0), HOP("w:stop!")], words=[("w:Squeeze:1", "SQUEEZE!", .22, .3, 1.0, "sun", (.5, .36), .8)]),
    S("paper_gz", QBIG, "What do we wear on our heads when we ride a bike? A helmet, or a party hat?", part=2, q=True, tag="question 8", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_helmet()], fx=[BOB(0.4, "hm", -30, 1.0), ("signs", "w:helmet,", ["HELMET", "PARTY HAT"], 0, "wait:2.0")]),
    S("gmusic", GCAM("gmusic", 1300), "A helmet! Wearing a helmet makes riding much safer.", part=2, tag="helmet", pcam=GP("gmusic"), props=[prop("hm", A.helmet, 860, 770, .4, p=(700, 790, .3))],
      fx=[HOP("w:helmet!"), ON("w:safer.", "#{p}hm-shine", "the helmet sparkles"), BOB("w:Wearing", "hm", -30, .8)], words=[("w:safer.", "SAFER!", .8, .3, 1.1, "sun", (.5, .36), .9)]),
    S("paper_gz", BOARD, "Handlebars steer, brakes stop, and tires hold air. How did bikes begin?", part=2, tag="part 2 recap", pcam=PBOARD, props=[b_bike()],
      fx=[ON("w:Handlebars", "#{p}bk-hg", ""), ON("w:brakes", "#{p}bk-lg", ""), ON("w:tires", "#{p}bk-tg", "")], words=[("w:begin?", "BEGIN?", .82, .14, 1.1, "sun", (.5, .34), .9)]),
    # ---------------------------------------------------------------- PART 3: how bikes began, gears
    S("paper_gz", BOARD, "Long ago, in eighteen seventeen, a professor in Germany made the first machine with two wheels.", part=3, trans="iris", tag="1817", pcam=PBOARD, cam2=W(BOARD, .92), props=[b_drais()],
      fx=[PULSE("w:machine", "#{p}dr", 1, 1.04)], words=[("w:seventeen,", "1817!", .5, .14, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", QBIG, "Did that first machine have pedals? Yes, or no?", part=3, q=True, tag="question 9", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_drais()],
      fx=[ON(0.5, "#{p}dr-mid", "an empty ring where pedals would be"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:2.0")]),
    S("gtrack", TBIKE, "No pedals! Riders pushed their feet on the ground to make it go.", part=3, tag="push", pcam=TBIKEP, cam2=W(TBIKE, 1.1), pcam2=W(TBIKEP, 1.1), hide=["gizmo"],
      props=[prop("dr", A.draisine, 1250, 900 - 340 * .6, .6, p=(1130, 900 - 340 * .4, .4))],
      fx=[ON("w:pushed", "#{p}dr-feet", "footprints and a push arrow"), SPIN("w:feet", "#{p}dr-wr", 1.2, 3.0), SPIN("w:feet", "#{p}dr-wf", 1.2, 3.0),
          ("to", "w:feet", "#{p}dr_w", {"x": "+=160", "duration": 3.0, "ease": "sine.inOut"}, "the machine rolls forward")],
      words=[("w:No", "PUSH!", .22, .2, 1.1, "sun", (.5, .34), .9)]),
    S("glab", (GX, 640, 1400), "Stamp your feet, like the first riders. Push, push, push!", part=3, q=True, tag="stamp", pause=2.0, pcam=GP("glab"),
      fx=[HOP("w:Push,:1"), HOP("w:Push,:2"), HOP("w:push!")], words=[("w:Stamp", "STAMP!", .22, .3, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", BOARD, "Later, in the eighteen sixties, inventors put pedals on the front wheel!", part=3, trans="iris", tag="tall wheel", pcam=PBOARD, cam2=W(BOARD, .92), props=[b_tall()],
      fx=[ON("w:pedals", "#{p}tw-pg", "the pedals on the front wheel light up"), SPIN("w:front", "#{p}tw-wf", .6, 2.6, what="the big wheel and its pedals turn together"),
          SPIN("w:front", "#{p}tw-crank", .6, 2.6), SPIN("w:front", "#{p}tw-wr", 2.4, 2.6)],
      words=[("w:sixties,", "1860s!", .5, .14, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", QBIG, "Today, where are the pedals? In the middle, or on the front wheel?", part=3, q=True, tag="question 10", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_bike()],
      fx=[SETON("#{p}bk-pg"), ("signs", "w:middle,", ["MIDDLE", "FRONT"], 0, "wait:2.0")]),
    S("gpark", HOOK, "In the middle! With a chain to the back wheel.", part=3, tag="middle", pcam=HOOKP, hide=["gizmo"], props=[bbike()], cam2=W(HOOK, 1.08),
      fx=[ON("w:middle!", "#{p}bb-pg", ""), ON("w:chain", "#{p}bb-cg", "the chain lights up")] + RIDE("w:chain", "bb", 2.6, 1.0), words=[("w:middle!", "MIDDLE!", .2, .2, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", BOARD, "Later, bikes got gears, too. Big gears and small gears, on the back wheel.", part=3, trans="iris", tag="gears", pcam=PBOARD, cam2=W(BOARD, .92), props=[b_gears()],
      fx=[ON("w:Big", "#{p}gs-big", "the biggest gear lights up"), ON("w:small", "#{p}gs-small", "the smallest gear lights up"), SPIN("w:gears,", "#{p}gs-set", .5, 3.0)],
      words=[("w:gears,", "GEARS!", .82, .14, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", W(BOARD, .94), "When we change gears, the chain moves from one gear to the next.", part=3, tag="change gears", pcam=PBOARD, cam2=W(BOARD, .86), props=[b_gears()],
      fx=[("to", "w:moves", "#{p}gs-k1", {"opacity": 0, "duration": .3}, "the chain leaves one gear"), ON("w:moves", "#{p}gs-k2", "and lies on the next gear"),
          ("to", "w:next.", "#{p}gs-k2", {"opacity": 0, "duration": .3}, ""), ON("w:next.", "#{p}gs-k3", "")],
      words=[("w:change", "CHANGE!", .82, .14, 1.0, "sun", (.5, .34), .85)]),
    S("ghills", HILL, "What do gears help with? Riding up hills, or flying in the sky?", part=3, q=True, tag="question 11", pause=3.2, pcam=HILLP, cam2=W(HILL, 1.15), pcam2=W(HILLP, 1.15), hide=["gizmo"],
      props=[hhill()], fx=[("signs", "w:hills,", ["HILLS", "SKY"], 0, "wait:2.0"), ("fromto", 0.4, "#{p}hl-ride", {"x": -380, "y": 47}, {"x": -220, "y": 12, "duration": 3.5, "ease": "sine.inOut"}, "the bike starts up the hill"),
                           SPIN(0.4, "#{p}hl-bk-crank", .8, 3.5), SPIN(0.4, "#{p}hl-bk-wr", 1.6, 3.5), SPIN(0.4, "#{p}hl-bk-wf", 1.6, 3.5)]),
    S("ghills", W(HILL, .9), "Riding up hills! Gears make riding over hills much easier.", part=3, tag="hills", pcam=HILLP, cam2=W(HILL, .82), pcam2=W(HILLP, .9), hide=["gizmo"], props=[hhill()],
      fx=[("fromto", 0.2, "#{p}hl-ride", {"x": -380, "y": 47}, {"x": 140, "y": -67, "duration": 4.0, "ease": "sine.inOut"}, "the bike rides up the hill"),
          SPIN(0.2, "#{p}hl-bk-crank", 1.6, 4.0), SPIN(0.2, "#{p}hl-bk-wr", 3.4, 4.0), SPIN(0.2, "#{p}hl-bk-wf", 3.4, 4.0)],
      words=[("w:easier.", "EASIER!", .8, .2, 1.1, "sun", (.5, .34), .9)]),
    S("glab", (GX, 640, 1400), "Pretend to pedal up a big hill. Pedal, pedal, pedal!", part=3, q=True, tag="pedal hill", pause=2.0, pcam=GP("glab"),
      fx=PEDALHANDS("w:Pretend", 7) + [HOP("w:pedal!")], words=[("w:Pedal,:1", "PEDAL!", .22, .3, 1.0, "sun", (.5, .36), .85)]),
    S("gmusic", GCAM("gmusic", 1300), "Say it with me. Gears help on hills!", part=3, q=True, tag="say it 3", pcam=GPL("gmusic"), fx=[HOP("w:Gears"), HOP("w:hills!")],
      words=[("w:hills!", "HILLS!", .8, .3, .9, "sun", (.5, .67), .75)]),
    S("paper_gz", BOARD, "Feet push the pedals, the chain turns the back wheel, and the bike rolls. That is how a bicycle moves!", part=3, tag="part 3 recap", pcam=PBOARD, props=[b_bike()],
      fx=[ON("w:pedals,", "#{p}bk-pg", ""), ON("w:chain", "#{p}bk-cg", ""), ON("w:back", "#{p}bk-rwg", "")] + RIDE("w:rolls.", "bk", 2.6, .9),
      words=[("w:how", "THAT'S HOW!", .5, .14, .95, "sun", (.5, .34), .8)]),
    # ---------------------------------------------------------------- QUIZ + GOODBYE
    S("glab", WIDE, "Quiz time! Let's remember what we learned.", part=4, trans="iris", tag="quiz time", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=IDEA("w:Quiz"),
      words=[("w:Quiz", "QUIZ TIME!", .45, .16, 1.3, "sun", (.5, .36), 1.0)]),
    S("paper_gz", QBIG, "What turns the back wheel? The chain, or the seat?", part=4, q=True, tag="quiz 1", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_bike()],
      fx=[ON(0.5, "#{p}bk-rwg", ""), ("signs", "w:chain,", ["CHAIN", "SEAT"], 0, "wait:2.0")]),
    S("gtrack", TBIKE, "The chain! The pedals pull the chain, and the chain turns the back wheel.", part=4, tag="quiz 1 answer", pcam=TBIKEP, cam2=W(TBIKE, 1.1), pcam2=W(TBIKEP, 1.1), hide=["gizmo"],
      props=[tbike(p=(1250, 900 - 340 * .4, .4))], fx=[ON("w:chain!", "#{p}bk-cg", "the chain lights up")] + RIDE("w:pull", "bk", 3.2, 1.2), words=[("w:chain!", "CHAIN!", .22, .2, 1.1, "sun", (.5, .34), .9)]),
    S("paper_gz", QBIG, "What do we turn to steer? The handlebars, or the pedals?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), trans="iris", props=[b_bike()],
      fx=[("signs", "w:handlebars,", ["BARS", "PEDALS"], 0, "wait:2.0")]),
    S("paper_gz", BARS, "The handlebars! They turn the front wheel.", part=4, tag="quiz 2 answer", pcam=BARSP, cam2=W(BARS, .92), pcam2=W(BARSP, .94), props=[b_bars()],
      fx=[ON("w:handlebars!", "#{p}hb-hg", "the handlebars light up"), PULSE("w:turn", "#{p}hb-hg", 2, 1.02)], words=[("w:handlebars!", "STEER!", .8, .14, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", QBIG, "What fills a bike tire? Air, or sand?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), trans="iris", props=[b_bike()],
      fx=[SETON("#{p}bk-tg"), ("signs", "w:Air,", ["AIR", "SAND"], 0, "wait:2.0")]),
    S("gpark", HOOK, "Air! Air fills the tires, and the wheels roll.", part=4, tag="quiz 3 answer", pcam=HOOKP, hide=["gizmo"], props=[bbike()], cam2=W(HOOK, 1.08),
      fx=[ON("w:Air!", "#{p}bb-tg", "the tyres light up")] + RIDE("w:roll.", "bb", 2.4, .9), words=[("w:Air!", "AIR!", .2, .2, 1.1, "sun", (.5, .34), .9)]),
    S("gtrack", TRACK, "Push the pedals, steer, and stop. Thanks for exploring with me!", part=4, tag="goodbye", pcam=TRACKP, cam2=W(TRACK, 1.0), props=[tbike()],
      fx=[WAVE("w:Thanks", 5), HOP("w:exploring")] + RIDE("w:Push", "bk", 2.6, .9), words=[("w:Thanks", "BYE-BYE!", .5, .2, 1.1, "pill", (.5, .36), .9)]),
    *gz_intro_shots(),      # the main intro again, as the last four shots
]
for _s in SHOTS:
    _s["who"] = "gizmo"        # Gizmo speaks every line, so his mouth moves
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)     # a picture board never drifts closer (zc_ep08)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)
    if _s["place"] in ("gpark", "gtrack", "gmusic", "ghills") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)     # a wide 9:16 view only pulls out
    for _f in _s["fx"]:        # 9:16: a word never sits on the title band's second line
        if _f[0] == "word" and len(_f) > 3 and "p" in _f[3] and _s["pcam"]: _f[3]["p"]["y"] = max(_f[3]["p"]["y"], round(_s["pcam"][1] - .15 * _s["pcam"][2]))

SHORTS = [
    {"id": "gc_ep13_short1", "title": "What Does a Bike Chain Do? Gizmo Explains", "band": ("WHAT DOES THE", "CHAIN DO?"), "thumb_text": "PULL!", "part": 1,
     "extra_first": [S("paper_gz", CRANK, "What does a bike chain do? Let's find out!", part=1, q=True, tag="hook: chain", pcam=CRANKP, who="gizmo", pcam2=W(CRANKP, .94),
                       cam2=W(CRANK, .92), props=[b_crank()], fx=[ON(0.2, "#{p}cr-cg", "the chain lights up")] + RIDE(0.2, "cr", 2.8, 1.0),
                       words=[(0.4, "?", .2, .2, 1.8, "sun", (.5, .36), 1.2)])]},
    {"id": "gc_ep13_short2", "title": "How Do We Steer and Stop a Bike? Gizmo Explains", "band": ("HOW DO WE", "STEER?"), "thumb_text": "SQUEEZE!", "part": 2,
     "extra_first": [S("paper_gz", BARS, "How do we steer and stop a bike? Let's find out!", part=2, q=True, tag="hook: steer", pcam=BARSP, who="gizmo", pcam2=W(BARSP, .94),
                       cam2=W(BARS, .92), props=[b_bars()], fx=[ON(0.2, "#{p}hb-hg", "the handlebars light up")] + SQUEEZE(1.4, "hb"),
                       words=[(0.4, "?", .2, .2, 1.8, "sun", (.5, .36), 1.2)])]},
    {"id": "gc_ep13_short3", "title": "Did the First Bike Have Pedals? Gizmo Explains", "band": ("FIRST BIKE", "PEDALS?"), "thumb_text": "1817!", "part": 3,
     "extra_first": [S("paper_gz", BOARD, "Did the very first bike have pedals? Let's find out!", part=3, q=True, tag="hook: first bike", pcam=PBOARD, who="gizmo", pcam2=W(PBOARD, 1.04),
                       cam2=W(BOARD, .96), props=[b_drais()], fx=[ON(0.3, "#{p}dr-mid", "an empty ring where pedals would be"), PULSE(1.0, "#{p}dr-mid", 2, 1.06)],
                       words=[(0.4, "?", .2, .16, 1.8, "sun", (.5, .36), 1.2)])]},
]
for _sp in SHORTS:
    for _s in _sp["extra_first"]:
        for _f in _s["fx"]:
            if _f[0] == "word" and len(_f) > 3 and "p" in _f[3] and _s["pcam"]: _f[3]["p"]["y"] = max(_f[3]["p"]["y"], round(_s["pcam"][1] - .15 * _s["pcam"][2]))


# thumbnails (thumb.py): the example in the picture, 1-2 words, none of the title's words, no watermark
def _on(fn, *parts):
    def f(p):
        s = fn(p)
        for part in parts: s = s.replace('id="' + p + '-' + part + '" opacity="0"', 'id="' + p + '-' + part + '" opacity="1"')
        return s
    return f
THUMBS = {
    "gc_ep13": {"place": "gtrack", "cam": (960, 560, 1150), "actors": [],
                "props": [(_on(A.bike, "pg", "cg"), 900, 600, .74)],
                "words": [("PEDAL POWER!", 960, 150, 150, "sun")]},
    "gc_ep13_short1": {"place": "paper_gz", "cam": (960, 640, 1300), "actors": [],
                       "props": [(_on(A.bike, "cg"), 1000, 560, 1.3)],
                       "words": [("PULL!", 540, 1620, 220, "sun")]},
    "gc_ep13_short2": {"place": "paper_gz", "cam": (960, 640, 1300), "actors": [],
                       "props": [(_on(A.bike, "lg", "bpg"), 700, 820, 1.25)],
                       "words": [("SQUEEZE!", 540, 1620, 190, "sun")]},
    "gc_ep13_short3": {"place": "paper_gz", "cam": (960, 640, 1300), "actors": [],
                       "props": [(_on(A.draisine, "mid"), 960, 700, .68)],
                       "words": [("1817!", 540, 1620, 220, "sun")]},
}
