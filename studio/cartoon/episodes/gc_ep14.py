"""gc_ep14: "Where Does Light Come From?" - Gizmo Explains cartoon explainer (daily run, Dec 6 2026, session_014CFVfUir3JMEMr1VzbCr7T).
Gizmo (a robot whose screen glows) hosts in his lab, at his bench, in the park, in the sunny yard, in his shadow-show corner and on the night hill.
Three parts, each cut whole into one Short: 1. the Sun and the stars: some things make their own light; the light of daytime comes from our
closest star, the Sun; a star is a hot, glowing ball of gas; the tiny lights in the night sky are stars; sunlight takes about 8 minutes to reach
us; plants use light energy to make food; 2. things that glow: a lamp gives off its own light; fireflies make their own light at the end of their
body and use it to talk to each other; many kinds of squid make their own light, and the deep ocean is full of glowing animals; the Moon does not
make its own light: moonlight is sunlight that bounces off the Moon; 3. how light travels: light usually travels in a straight line; we see
things because of light: everything in a room reflects the light from a lamp; light is the fastest thing there is.

FACTS, read at the source on Dec 6 2026 (pages loaded in full in this session by the page reader; quotes copied from the page text, under 125 characters):
 [KL] Kiddle, "Light facts for kids" (kids.kiddle.co/Light):
   "Objects either give off their own light, like a lamp, or they reflect light from another source."
   "Light usually travels in a straight line."   "This means it takes about 8 minutes for sunlight to reach Earth."
   "We see things because of light."   "For instance, everything else in a room reflects the light from a lamp."
   "Light is a type of energy that we can see."   "Plants use this energy to make sugars (like starches) through a process called photosynthesis."
   "Some animals can even make their own light!"
 [NSP] NASA Space Place, "All About the Sun" (spaceplace.nasa.gov/all-about-the-sun):
   "The light of daytime comes from our closest star: the Sun."   "A star is a hot, glowing ball of gas."
   "The Sun is so far away that it takes light about 8 minutes and 20 seconds for it to get to us" (... "light is the fastest thing in the universe.")
 [SI] Smithsonian How Things Fly, "How long does it take light from the Sun to get to Earth?":
   "This means that it takes a photon of light about 8 minutes and 20 seconds to travel from the Sun to Earth."
 [NGK] National Geographic Kids, "Firefly": "They use this light, called bioluminescence, to light up the ends of their abdomen."
   "Fireflies mostly use their light to "talk" to other fireflies and find a mate."
 [KF] Kiddle, "Firefly facts for kids": "Fireflies are amazing insects that can create their own light!"
   "Fireflies use their light to talk to each other, especially to find mates."
 [TFK] TIME for Kids, "Bioluminescent": "Fireflies are bioluminescent. That means they make their own light."
   "Many types of SQUID are bioluminescent."   "And the ocean depths are full of bioluminescence."
 [NASA] NASA Science, "Moonlight" (science.nasa.gov/moon/moonlight): "The Moon does not make its own light."   ""Moonlight" is actually reflected sunlight."
   NASA Space Place, "All About the Moon": "The Moon does not shine with its own light."   "It simply reflects light coming from the Sun."
 Said as: some things make their own light; the light of daytime comes from the Sun, our closest star; a star is a hot, glowing ball of gas;
 the tiny lights in the night sky are stars, glowing balls of gas too; sunlight takes about eight minutes to reach us; plants use light energy to
 make food (sugar); a lamp gives off its own light; fireflies make their own light at the end of their body; fireflies use their light to talk to
 each other; many kinds of squid make their own light; the deep ocean is full of glowing animals; the Moon does not make its own light; moonlight
 is sunlight that bounces off the Moon; light usually travels in a straight line; we see things because of light; everything in a room bounces
 back the light from a lamp, so we can see it; light is the fastest thing there is.
 Not said (not on a page read today): that mirrors reflect light, any speed number, what makes a star glow (fusion), fire or candles as light,
 electricity, how far away the stars are, the firefly's mate-finding.
 Pictures that are ours, not facts: the drawn rays, beams and arrows, the clock, the eye, the sunflower, the squid's drawn spots, the colours.
 Safe: nothing a child could copy unsafely: no fire, no candles, no plugs or wires; never look at the Sun is said once in the yard; the things to
 do are making a Sun with the arms, pretending to click a lamp on, blinking like a firefly with open and closed hands, holding the arms out straight.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit
import art_gizmo as G
import art_gc_ep03 as A3      # registers gpark
import art_gc_ep09 as A9      # registers gyard, gshow
import art_gc_ep10 as A10     # registers gnight
import art_gc_ep14 as A
from kit import Kit, S, prop, W
from intro_gizmo import GZ_INTRO_STAGES, gz_intro_shots      # Gizmo's main intro (owner, Nov 21 2026 12:18 PM: "amazing emplement on every new video")
from episodes.gc_ep01 import WAVE, IDEA, ARMS, UP, DOWN, WIDEARMS, CURL, HOP, PULSE, OFF, ON

BOILER = ("Gizmo Explains makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 4-8. "
          "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.")
SRC = ("Where the facts come from: Kiddle (Light facts for kids; Firefly facts for kids), NASA Space Place (All About the Sun; All About the Moon), "
       "NASA Science (Moonlight), Smithsonian National Air and Space Museum (How Things Fly), National Geographic Kids (Firefly), TIME for Kids (Bioluminescent).")
EP = {"id": "gc_ep14", "nest": True, "beat": True, "voice": "am_michael", "speed": 0.85, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0, "wm": "brand/gizmo",      # Gizmo's OWN main intro (intro_gizmo.py): after the hook and as the last four shots
      "cast": {"gizmo": {"voice": "am_michael", "speed": 0.85}},
      "title": "Where Does Light Come From? Gizmo Explains", "thumb_text": "SUNSHINE!", "series": "Gizmo Explains",
      "description": ("Where does light come from? Gizmo the robot finds out: some things make their own light, like the Sun, a lamp and even a "
                      "tiny firefly. A gentle science lesson for ages 4-8 with questions to answer, things to try and a quiz at the end.\n"
                      "Kids learn that the light of daytime comes from the Sun, our closest star, that a star is a hot, glowing ball of gas, that "
                      "sunlight takes about 8 minutes to reach us, that plants use light energy to make food, that fireflies and many squid make their "
                      "own light, that the Moon does not make its own light (moonlight is sunlight bouncing off the Moon), that light usually travels "
                      "in a straight line, and that we see things because light bounces off them.\n\n"
                      + BOILER + "\n\n" + SRC),
      "tags": ["where does light come from", "light for kids", "sources of light", "light science for kids", "is the sun a star", "fireflies glow",
               "bioluminescence for kids", "moonlight", "light travels in straight lines", "science for kids", "Gizmo Explains", "Gizmo the robot"]}

GX, GY, GS = 700, 900, .7
STAGES = {"glab": [("gizmo", "gizmo", GX, GY, GS)],
          "gbench": [("gizmo", "gizmo", 520, 860, .66)],
          "gpark": [("gizmo", "gizmo", 470, 960, .6)],
          "gyard": [("gizmo", "gizmo", 560, 900, .6)],
          "gshow": [("gizmo", "gizmo", 230, 930, .55)],
          "gnight": [("gizmo", "gizmo", 420, 900, .55)], **GZ_INTRO_STAGES}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
GP = lambda place: WV(place, ["gizmo"], floor=.72, top=.42)
GPL = lambda place: WV(place, ["gizmo"], floor=.62, top=.42)        # Gizmo smaller: room for a word under him
GCAM = lambda place, w=1000: C(place, "gizmo", "all", w)


# ------------------------------------------------------------------ moves
def SETON(*sels): return ("fromto", 0, ",".join(sels), {"opacity": 1}, {"opacity": 1, "duration": .01}, "")
def HALO(at, sel, n=5, what="the Sun's glow pulses"):
    return ("to", at, sel + "-halo", {"scale": 1.12, "transformOrigin": "50% 50%", "duration": .45, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, what)
def SUNRAYS(at, sel, d=4.0, what="the Sun's rays turn"):
    return ("fromto", at, sel + "-rays", {"rotation": 0, "svgOrigin": "0 0"}, {"rotation": 30, "svgOrigin": "0 0", "duration": d, "ease": "none"}, what)
def TRAVEL(at, sel, d=3.0, what="a dot of sunlight travels from the Sun to the Earth"):
    return ("fromto", at, sel + "-dot", {"x": 0}, {"x": 600, "duration": d, "ease": "none"}, what)
def TICK(at, sel, turns=1.0, d=3.0, what="the clock's hand goes round"):
    return ("fromto", at, sel + "-hand", {"rotation": 0, "svgOrigin": "0 0"}, {"rotation": 360 * turns, "svgOrigin": "0 0", "duration": d, "ease": "none"}, what)
def GLOW(at, sel, n=5, low=.2, d=.32, what="it blinks"):
    return ("to", at, sel, {"opacity": low, "duration": d, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, what)
def FLAP(at, sel, n=12, what="the firefly's wings flap"):
    return ("to", at, sel + "-wg", {"rotation": -16, "svgOrigin": "0 -40", "duration": .12, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, what)
def RAYS(at, sel, d=1.2, what="the light rays travel out, straight"):
    return ("fromto", at, sel + "-rays", {"scaleX": 0, "svgOrigin": "-380 0"}, {"scaleX": 1, "svgOrigin": "-380 0", "duration": d, "ease": "power1.out"}, what)
def WAVEARMS(at, sel, n=4, what="the squid waves its arms"):
    return ("to", at, sel + "-arms", {"skewX": 6, "svgOrigin": "0 70", "duration": .4, "yoyo": True, "repeat": n, "ease": "sine.inOut"}, what)
def BLINK_HANDS(at, n=3, what="Gizmo opens and closes his hands, like a blinking firefly"):
    return [("to", at, "#{p}gizmo-glow", {"keyframes": [{"opacity": o, "duration": .3} for _ in range(n) for o in (1, .1)] + [{"opacity": 0, "duration": .2}]}, what)] + WIDEARMS(at, 1.6)
def TWINKLE(at, sel, what="the stars twinkle"):
    return [("to", at, sel + f"-t{g}", {"opacity": .25, "duration": .4, "yoyo": True, "repeat": 5, "delay": .25 * g, "ease": "sine.inOut"}, what if g == 0 else "") for g in range(3)]
def FLIES(at, sel, what="the fireflies blink one after the other"):
    return [("to", at, sel + f"-x{k}-glow", {"opacity": .1, "duration": .35, "yoyo": True, "repeat": 5, "delay": .2 * k, "ease": "sine.inOut"}, what if k == 0 else "") for k in range(5)]


# ------------------------------------------------------------------ cameras, props
# the sunny yard (gyard): the Sun is a prop in the sky; Gizmo hidden unless he is framed
YSUN = (1150, 470, 1300); YSUNP = (1150, 520, 1300)
def ysun(name="su", s=.62, y=380): return prop(name, A.glowsun, 1250, y, s, p=(1150, 580, .5))
YQ = (1150, 500, 1500); YQP = (1150, 560, 1500)          # a question in the yard (20% pull-out to 1800)
def yplant(): return prop("pl", A.sunplant, 1150, 640, .78, p=(1150, 780, .6))
YPLANT = (1150, 560, 1300); YPLANTP = (1150, 600, 1300)

# the night hill (gnight)
NIGHT = (960, 460, 1700); NIGHTP = (960, 460, 1500)
def nstars(): return prop("ts", A.twinkles, 960, 330, .95, p=(960, 380, .55))
def nflies(): return prop("nf", A.flies, 960, 580, 1.2, p=(960, 600, .62))
def nmoon(): return prop("mo", A.moonbig, 1250, 370, .9, p=(1020, 580, .8))
NMOON = (1150, 420, 1500); NMOONP = (1020, 450, 1400)

# the shadow-show corner (gshow): the lamp on the floor at x 620, Gizmo at the left (x 230)
SHOWC = (640, 600, 1300); SHOWCP = (470, 600, 1500)
def slamp(on=False): return prop("lp", lambda p: A.desklamp(p, on), 640, 830, 1.0, p=(600, 830, .9))
SEE = (960, 540, 1500); SEEP = (960, 560, 1700)
def sseeball(): return prop("sb", A.seeball, 1250, 560, .62, p=(980, 620, .58))
SEEW = (1000, 560, 1800); SEEWP = (900, 600, 1800)       # Gizmo, the lamp, the ball and the eye

# the picture board: props between the signs and the caption
BOARD = (960, 540, 1500); PBOARD = (960, 470, 1700)
QBIG = (960, 560, 1800); PQBIG = (960, 470, 1980)        # a question's 20% pull-out
def b_trio(): return prop("tr", A.trio, 960, 560, .72, p=(960, 620, .62))
def b_sun(name="gs"): return prop(name, A.glowsun, 960, 580, .78, p=(960, 640, .9))
def b_beam(): return prop("bm", A.sunbeam, 960, 600, .8, p=(960, 660, .62))
def b_plant(): return prop("pl", A.sunplant, 960, 580, .78, p=(960, 660, .72))
def b_lb(s=.8, ps=.62): return prop("lb", A.lampblock, 960, 560, s, p=(960, 640, ps))
def b_fly(name="ff"): return prop(name, A.firefly, 1000, 570, 1.8, p=(1000, 650, 1.6))
def b_squid(): return prop("sq", A.squid, 960, 540, .9, p=(960, 660, .95))
def b_ml(): return prop("ml", A.moonlight, 960, 580, .8, p=(960, 650, .64))
def b_torch(): return prop("tc", A.torch, 960, 590, .8, p=(990, 660, .66))
def b_see(): return prop("sb", A.seeball, 960, 570, .78, p=(960, 660, .62))


SHOTS = [
    # ---------------------------------------------------------------- HOOK (the first frame: the glowing Sun, big)
    S("gyard", YSUN, "Where does light come from? Look up! The Sun lights up the whole sky!", q=True, tag="hook: the Sun", pcam=YSUNP, hide=["gizmo"], props=[ysun()],
      cam2=W(YSUN, 1.1), fx=[HALO(0.2, "#{p}su", 6), SUNRAYS(0.2, "#{p}su-s", 5.0)],
      words=[("w:Sun", "SUNNY!", .8, .16, 1.0, "sun", (.5, .62), .85)]),
    S("paper_gz", BOARD, "The Sun, a lamp, and even a tiny bug can make light!", tag="hook: makers", pcam=PBOARD, props=[b_trio()], cam2=W(BOARD, .9),
      fx=[ON("w:Sun,", "#{p}tr-g0", "a ring around the Sun"), ON("w:lamp,", "#{p}tr-g1", "a ring around the lamp"), ON("w:bug", "#{p}tr-g2", "a ring around the firefly"),
          GLOW("w:bug", "#{p}tr-fly-glow", 3)],
      words=[("w:light!", "GLOW!", .5, .14, 1.0, "sun", (.5, .34), .85)]),
    S("glab", (GX, 640, 1000), "Hi! I'm Gizmo. My screen glows, but today, let's find out where light comes from!", tag="hook: Gizmo", pcam=GP("glab"), fx=[WAVE("w:Hi!"), HOP("w:find")],
      words=[("w:Gizmo.", "GIZMO", .78, .3, 1.1, "pill", (.5, .36), .9)]),
    # ---------------------------------------------------------------- MAIN INTRO (right after the hook; again as the last four shots)
    *gz_intro_shots(),
    S("glab", WIDE, "Welcome to my lab, little light finders!", trans="iris", tag="lab wide", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=[WAVE("w:Welcome", 4)],
      words=[("w:lab,", "HELLO!", .74, .5, 1.2, "pill", (.5, .36), 1.0)]),
    S("paper_gz", W(BOARD, .94), "Today, we find out about the Sun and the stars, things that glow, and how light travels!", tag="today", pcam=PBOARD, props=[b_trio()], cam2=W(BOARD, .86),
      fx=[ON("w:Sun", "#{p}tr-g0", ""), ON("w:glow,", "#{p}tr-g2", ""), GLOW("w:glow,", "#{p}tr-fly-glow", 3), ON("w:travels!", "#{p}tr-g1", "")],
      words=[("w:travels!", "LET'S GO!", .5, .14, 1.0, "sun", (.5, .34), .85)]),
    # ---------------------------------------------------------------- PART 1: the Sun and the stars
    S("paper_gz", BOARD, "Some things make their own light. The light of daytime comes from the Sun!", part=1, trans="iris", tag="own light", pcam=PBOARD, props=[b_sun()], cam2=W(BOARD, .88),
      fx=[HALO("w:own", "#{p}gs", 6), SUNRAYS(0.2, "#{p}gs-s", 6.0)], words=[("w:daytime", "DAYTIME!", .74, .14, .95, "sun", (.5, .34), .8)]),
    S("gyard", YQ, "Is the Sun a planet, or a star?", part=1, q=True, tag="question 1", pause=3.2, pcam=YQP, cam2=W(YQ, 1.2), pcam2=W(YQP, 1.2), hide=["gizmo"], props=[ysun(y=480)],
      fx=[HALO(0.3, "#{p}su", 6), ("signs", "w:planet,", ["PLANET", "STAR"], 1, "wait:2.0")]),
    S("paper_gz", W(BOARD, .9), "A star! The Sun is our closest star.", part=1, tag="star", pcam=PBOARD, props=[b_sun()], cam2=W(BOARD, .8),
      fx=[HALO("w:star!", "#{p}gs", 4), SUNRAYS(0.2, "#{p}gs-s", 4.0)], words=[("w:star!", "STAR!", .74, .14, 1.1, "sun", (.5, .34), .9)]),
    S("gyard", (900, 600, 1800), "A star is a hot, glowing ball of gas. Never look right at the Sun!", part=1, tag="ball of gas", pcam=GP("gyard"), cam2=(900, 600, 1900), props=[ysun("su", .5)],
      fx=[HALO("w:glowing", "#{p}su", 5), ("to", "w:Never", "#{p}gizmo-body", {"rotation": -6, "svgOrigin": "0 0", "duration": .4, "yoyo": True, "repeat": 1}, "Gizmo turns away from the Sun")],
      words=[("w:glowing", "GLOWING!", .5, .16, 1.0, "sun", (.5, .34), .85)]),
    S("gnight", NIGHT, "At night, what are the tiny lights in the sky? Stars, or bubbles?", part=1, q=True, tag="question 2", pause=3.2, pcam=NIGHTP, cam2=W(NIGHT, 1.2), pcam2=W(NIGHTP, 1.2),
      hide=["gizmo"], props=[nstars()], fx=TWINKLE(0.3, "#{p}ts") + [("signs", "w:Stars,", ["STARS", "BUBBLES"], 0, "wait:2.0")]),
    S("gnight", (760, 520, 1500), "Stars! Every star is a hot, glowing ball of gas, like our Sun.", part=1, tag="stars", pcam=GP("gnight"), cam2=(860, 480, 1800), props=[nstars()],
      fx=TWINKLE("w:Stars!", "#{p}ts") + [*IDEA("w:glowing")], words=[("w:Stars!", "STARS!", .78, .5, 1.1, "sun", (.5, .36), .9)]),
    S("glab", (GX, 640, 1400), "Make a big, round Sun with your arms. Shine, shine!", part=1, q=True, tag="arm sun", pause=2.2, pcam=GP("glab"),
      fx=UP("w:Make", 2.0) + [HOP("w:Shine,:1"), HOP("w:shine!")], words=[("w:Shine,:1", "SHINE!", .78, .3, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", BOARD, "Sunlight travels all the way from the Sun to the Earth, through empty space.", part=1, trans="iris", tag="travels", pcam=PBOARD, props=[b_beam()], cam2=W(BOARD, .9),
      fx=[TRAVEL("w:travels", "#{p}bm", 3.2), ON("w:Earth.", "#{p}bm-lit", "the Earth's side lights up")], words=[("w:Earth.", "EARTH!", .74, .14, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", QBIG, "How long does sunlight take to reach us? About eight minutes, or about eight days?", part=1, q=True, tag="question 3", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08),
      props=[b_beam()], fx=[TRAVEL(0.3, "#{p}bm", 5.0), ("signs", "w:minutes,", ["MINUTES", "DAYS"], 0, "wait:2.0")]),
    S("paper_gz", W(BOARD, .92), "About eight minutes! Sunlight travels a long, long way to reach us.", part=1, tag="8 minutes", pcam=PBOARD, props=[b_beam()], cam2=W(BOARD, .84),
      fx=[ON("w:About", "#{p}bm-clock", "a little clock"), TICK("w:About", "#{p}bm", 1.0, 3.0), TRAVEL("w:travels", "#{p}bm", 3.0), SETON("#{p}bm-lit")],
      words=[("w:minutes!", "8 MINUTES!", .5, .14, .95, "sun", (.5, .34), .8)]),
    S("paper_gz", QBIG, "What uses sunlight to make food? Plants, or rocks?", part=1, q=True, tag="question 4", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_plant()],
      fx=[ON(0.5, "#{p}pl-rays", "sunbeams reach the flower"), ("signs", "w:Plants,", ["PLANTS", "ROCKS"], 0, "wait:2.0")]),
    S("gyard", YPLANT, "Plants! Plants use light energy to make sugar, their food.", part=1, tag="plants", pcam=YPLANTP, hide=["gizmo"], props=[yplant()], cam2=W(YPLANT, 1.1),
      fx=[ON("w:Plants!", "#{p}pl-rays", "sunbeams reach the leaves"), ON("w:sugar,", "#{p}pl-food", "sparkles of food in the leaves"), PULSE("w:food.", "#{p}pl-food", 2, 1.08)],
      words=[("w:Plants!", "PLANTS!", .76, .16, 1.0, "sun", (.5, .34), .85)]),
    S("gbench", (900, 560, 1500), "Say it with me, friends. The Sun is a star! One more time. The Sun is a star!", part=1, q=True, tag="say it", pcam=GPL("gbench"), fx=[HOP("w:Sun:1"), HOP("w:star!:1"), *IDEA("w:time."), HOP("w:star!:2")],
      words=[("w:star!:1", "STAR!", .78, .62, .9, "sun", (.5, .36), .75)]),
    S("paper_gz", BOARD, "The Sun is a star, and its light reaches us in about eight minutes. But what else makes light? Let's see!", part=1, tag="part 1 recap", pcam=PBOARD, props=[b_beam()],
      fx=[TRAVEL("w:light", "#{p}bm", 2.6), ON("w:minutes.", "#{p}bm-clock", ""), TICK("w:minutes.", "#{p}bm", 1.0, 2.4)],
      words=[("w:else", "WHAT ELSE?", .5, .14, .95, "sun", (.5, .34), .8)]),
    # ---------------------------------------------------------------- PART 2: things that glow, the Moon
    S("gshow", SHOWC, "People make light too. Click! A lamp gives off its own light!", part=2, trans="iris", tag="lamp", pcam=SHOWCP, cam2=W(SHOWC, 1.08), props=[slamp()],
      fx=[ON("w:Click!", "#{p}lp-glow", "the lamp switches on"), HOP("w:Click!"), *IDEA("w:own")], words=[("w:Click!", "CLICK!", .78, .2, 1.1, "sun", (.5, .34), .9)]),
    S("paper_gz", QBIG, "Which one makes its own light? The lamp, or the wooden block?", part=2, q=True, tag="question 5", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_lb(1.05, .85)],
      fx=[GLOW(0.4, "#{p}lb-lamp-glow", 3, .5), ("signs", "w:lamp,", ["LAMP", "BLOCK"], 0, "wait:2.0")]),
    S("paper_gz", W(BOARD, .92), "The lamp! The wooden block makes no light. It only bounces light back.", part=2, tag="lamp answer", pcam=PBOARD, props=[b_lb()], cam2=W(BOARD, .84),
      fx=[ON("w:lamp!", "#{p}lb-g0", "a ring around the lamp"), GLOW("w:lamp!", "#{p}lb-lamp-glow", 2, .5), ON("w:bounces", "#{p}lb-g1", "a ring around the block")],
      words=[("w:lamp!", "LAMP!", .74, .14, 1.1, "sun", (.5, .34), .9)]),
    S("glab", (GX, 640, 1400), "Pretend to switch on a lamp. Click, and glow!", part=2, q=True, tag="click copy", pause=2.2, pcam=GP("glab"),
      fx=[HOP("w:Click,")] + IDEA("w:glow!"), words=[("w:Click,", "CLICK!", .78, .3, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", BOARD, "Some animals make their own light, too. Look, a firefly! A firefly is an insect.", part=2, trans="iris", tag="firefly", pcam=PBOARD, props=[b_fly()], cam2=W(BOARD, .88),
      fx=[FLAP(0.3, "#{p}ff", 16), GLOW("w:firefly!", "#{p}ff-glow", 3)], words=[("w:firefly!", "FIREFLY!", .5, .14, .95, "sun", (.5, .34), .8)]),
    S("paper_gz", QBIG, "Where does a firefly glow? At the end of its body, or on its head?", part=2, q=True, tag="question 6", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_fly()],
      fx=[OFF("#{p}ff-glow"), FLAP(0.3, "#{p}ff", 20), ("signs", "w:end", ["TAIL END", "HEAD"], 0, "wait:2.0")]),
    S("gnight", NIGHT, "At the end of its body! Fireflies use their light to talk to each other.", part=2, tag="flies talk", pcam=NIGHTP, cam2=W(NIGHT, 1.1), pcam2=W(NIGHTP, 1.1), hide=["gizmo"],
      props=[nflies()], fx=FLIES("w:end", "#{p}nf"), words=[("w:talk", "BLINK!", .8, .16, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", BOARD, "Many kinds of squid make their own light, too. The deep ocean is full of glowing animals!", part=2, tag="squid", pcam=PBOARD, props=[b_squid()], cam2=W(BOARD, .88),
      fx=[GLOW("w:squid", "#{p}sq-glow", 7, .25), WAVEARMS(0.3, "#{p}sq", 9)], words=[("w:squid", "SQUID!", .74, .14, 1.0, "sun", (.5, .34), .85)]),
    S("glab", (GX, 640, 1400), "Blink like a firefly. Open your hands, close your hands. Glow, blink!", part=2, q=True, tag="blink copy", pause=2.2, pcam=GP("glab"),
      fx=BLINK_HANDS("w:Open", 6) + [HOP("w:close"), HOP("w:Glow,"), HOP("w:blink!"), ("to", "w:blink!", "#{p}gizmo-body", {"rotation": 6, "svgOrigin": "0 0", "duration": .4, "yoyo": True, "repeat": 3}, "Gizmo rocks side to side")], words=[("w:Blink", "BLINK!", .78, .3, 1.0, "sun", (.5, .36), .85)]),
    S("gnight", NMOON, "Does the Moon make its own light? Yes, or no?", part=2, q=True, tag="question 7", pause=3.2, pcam=NMOONP, cam2=W(NMOON, 1.2), pcam2=W(NMOONP, 1.2), hide=["gizmo"],
      props=[nmoon(), nstars()], fx=TWINKLE(0.4, "#{p}ts") + [("signs", "w:Yes,", ["YES", "NO"], 1, "wait:2.0")]),
    S("paper_gz", BOARD, "No! The Moon does not make its own light. Moonlight is sunlight that bounces off the Moon.", part=2, tag="moonlight", pcam=PBOARD, props=[b_ml()], cam2=W(BOARD, .88),
      fx=[ON("w:sunlight", "#{p}ml-r1", "sunbeams go from the Sun to the Moon"), ON("w:bounces", "#{p}ml-r2", "and bounce from the Moon to the Earth")],
      words=[("w:bounces", "BOUNCE!", .74, .14, 1.0, "sun", (.5, .34), .85)]),
    S("gpark", GCAM("gpark", 1300), "Say it with me. Moonlight is sunlight! One more time. Moonlight is sunlight!", part=2, q=True, tag="say it 2", pcam=GPL("gpark"), fx=[HOP("w:Moonlight:1"), HOP("w:sunlight!:1"), *IDEA("w:time."), HOP("w:sunlight!:2")],
      words=[("w:sunlight!:1", "SUNLIGHT!", .8, .55, .8, "sun", (.5, .67), .75)]),
    S("paper_gz", BOARD, "Lamps glow, fireflies glow, and the Moon shines with sunlight. Now, how does light travel?", part=2, tag="part 2 recap", pcam=PBOARD, props=[b_trio()],
      fx=[ON("w:Lamps", "#{p}tr-g1", ""), ON("w:fireflies", "#{p}tr-g2", ""), GLOW("w:fireflies", "#{p}tr-fly-glow", 3), ON("w:sunlight.", "#{p}tr-g0", "")],
      words=[("w:travel?", "HOW?", .74, .14, 1.1, "sun", (.5, .34), .9)]),
    # ---------------------------------------------------------------- PART 3: how light travels, how we see
    S("paper_gz", BOARD, "Here is a flashlight. Its light usually travels in a straight line!", part=3, trans="iris", tag="flashlight", pcam=PBOARD, props=[b_torch()], cam2=W(BOARD, .9),
      fx=[RAYS("w:light", "#{p}tc", 1.4)], words=[("w:straight", "STRAIGHT!", .74, .14, .95, "sun", (.5, .34), .8)]),
    S("paper_gz", QBIG, "Does light travel in straight lines, or in wiggly lines?", part=3, q=True, tag="question 8", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_torch()],
      fx=[RAYS(0.3, "#{p}tc", 2.4), ("signs", "w:straight", ["STRAIGHT", "WIGGLY"], 0, "wait:2.0")]),
    S("gshow", SHOWC, "Straight lines! Look, the lamp's light goes straight out.", part=3, tag="straight", pcam=SHOWCP, cam2=W(SHOWC, 1.1), props=[slamp(True)],
      fx=[GLOW("w:Straight", "#{p}lp-glow", 3, .4), *WIDEARMS("w:straight:2", 1.6)], words=[("w:Straight", "STRAIGHT!", .78, .2, 1.0, "sun", (.5, .34), .85)]),
    S("glab", (GX, 640, 1400), "Hold your arms out straight, like beams of light. Zoom!", part=3, q=True, tag="arms copy", pause=2.2, pcam=GP("glab"),
      fx=WIDEARMS("w:Hold", 2.2) + [HOP("w:Zoom!")], words=[("w:Zoom!", "ZOOM!", .78, .3, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", BOARD, "We see things because of light. The lamp's light bounces off the ball.", part=3, trans="iris", tag="see ball", pcam=PBOARD, props=[b_see()], cam2=W(BOARD, .9),
      fx=[ON("w:lamp's", "#{p}sb-r1", "an arrow of light from the lamp to the ball"), ON("w:ball.", "#{p}sb-r2", "an arrow from the ball to the eye")],
      words=[("w:see", "SEE!", .74, .14, 1.1, "sun", (.5, .34), .9)]),
    S("paper_gz", QBIG, "What helps us see the ball? Light, or a loud sound?", part=3, q=True, tag="question 9", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_see()],
      fx=[GLOW(0.4, "#{p}sb-lamp-glow", 3, .5), ("signs", "w:Light,", ["LIGHT", "SOUND"], 0, "wait:2.0")]),
    S("gshow", SEEW, "Light! Everything in the room bounces back the lamp's light, so we can see it.", part=3, tag="see answer", pcam=SEEWP, cam2=W(SEEW, 1.08), props=[sseeball()],
      fx=[ON("w:bounces", "#{p}sb-r1", ""), ON("w:see", "#{p}sb-r2", "the light reaches the eye"), HOP("w:see")], words=[("w:Light!", "LIGHT!", .82, .2, 1.1, "sun", (.5, .34), .9)]),
    S("paper_gz", QBIG, "Does the ball make its own light? Yes, or no?", part=3, q=True, tag="question 9b", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_see()],
      fx=[OFF("#{p}sb-lamp-glow"), ("to", 0.6, "#{p}sb-lamp-glow", {"opacity": 1, "duration": .3}, "the lamp switches on"), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:2.0")]),
    S("gshow", SEE, "No! The ball only bounces back the lamp's light. Lamps give off their own light.", part=3, tag="ball answer", pcam=SEEP, cam2=W(SEE, 1.1), pcam2=W(SEEP, 1.06), hide=["gizmo"],
      props=[sseeball()], fx=[ON("w:bounces", "#{p}sb-r1", ""), ON("w:back", "#{p}sb-r2", ""), GLOW("w:Lamps", "#{p}sb-lamp-glow", 3, .5)],
      words=[("w:No!", "NO!", .82, .2, 1.1, "sun", (.5, .34), .9)]),
    S("paper_gz", BOARD, "Light is a kind of energy that we can see!", part=3, trans="iris", tag="energy", pcam=PBOARD, props=[b_sun()], cam2=W(BOARD, .88),
      fx=[HALO("w:energy", "#{p}gs", 5), SUNRAYS(0.2, "#{p}gs-s", 4.0)], words=[("w:energy", "ENERGY!", .74, .14, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", QBIG, "When you switch on a flashlight, does its light go fast, or slow?", part=3, q=True, tag="question 10", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_torch()],
      fx=[RAYS("w:switch", "#{p}tc", .5), ("signs", "w:fast,", ["FAST", "SLOW"], 0, "wait:2.0")]),
    S("gyard", (900, 600, 1800), "Super fast! Light is the fastest thing there is.", part=3, tag="fast", pcam=GP("gyard"), cam2=(900, 600, 1900), props=[ysun("su", .5)],
      fx=[HALO("w:Super", "#{p}su", 4), HOP("w:fast!"), *IDEA("w:fastest")], words=[("w:fastest", "FASTEST!", .5, .16, 1.0, "sun", (.5, .34), .85)]),
    S("gbench", (900, 560, 1500), "Say it with me. Light goes straight!", part=3, q=True, tag="say it 3", pcam=GPL("gbench"), fx=[HOP("w:Light"), HOP("w:straight!"), *WIDEARMS("w:straight!", 1.2)],
      words=[("w:straight!", "STRAIGHT!", .78, .62, .9, "sun", (.5, .36), .75)]),
    S("glab", (GX, 640, 1400), "Look around you. Can you find something that makes its own light?", part=3, q=True, tag="look around", pause=2.6, pcam=GP("glab"),
      fx=[("to", "w:Look", "#{p}gizmo-body", {"keyframes": [{"rotation": r, "svgOrigin": "0 0", "duration": .5} for r in (-8, 8, -8, 0)]}, "Gizmo looks around"), *IDEA("w:find")],
      words=[("w:find", "LOOK!", .78, .3, 1.0, "sun", (.5, .36), .85)]),
    S("paper_gz", BOARD, "Light comes from the Sun, from lamps and from fireflies, and it travels in straight lines. That is where light comes from!", part=3, tag="part 3 recap", pcam=PBOARD,
      props=[b_trio()], fx=[ON("w:Sun,", "#{p}tr-g0", ""), ON("w:lamps", "#{p}tr-g1", ""), ON("w:fireflies,", "#{p}tr-g2", ""), GLOW("w:fireflies,", "#{p}tr-fly-glow", 3)],
      words=[("w:That", "THAT'S IT!", .5, .14, .95, "sun", (.5, .34), .8)]),
    # ---------------------------------------------------------------- QUIZ + GOODBYE
    S("glab", WIDE, "Quiz time! Let's remember what we learned.", part=4, trans="iris", tag="quiz time", cam2=W(WIDE, 1.0), pcam=(GX + 60, 640, 1500), fx=IDEA("w:Quiz"),
      words=[("w:Quiz", "QUIZ TIME!", .45, .16, 1.3, "sun", (.5, .36), 1.0)]),
    S("paper_gz", QBIG, "What is the Sun? A star, or a cloud?", part=4, q=True, tag="quiz 1", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), props=[b_sun()],
      fx=[HALO(0.4, "#{p}gs", 6), ("signs", "w:star,", ["STAR", "CLOUD"], 0, "wait:2.0")]),
    S("gyard", YSUN, "A star! The Sun is a hot, glowing ball of gas.", part=4, tag="quiz 1 answer", pcam=YSUNP, hide=["gizmo"], props=[ysun()], cam2=W(YSUN, 1.1),
      fx=[HALO("w:star!", "#{p}su", 5), SUNRAYS(0.2, "#{p}su-s", 4.0)], words=[("w:star!", "STAR!", .82, .16, 1.1, "sun", (.5, .62), .9)]),
    S("paper_gz", QBIG, "Where does moonlight come from? The Sun, or a lamp inside the Moon?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), trans="iris",
      props=[b_ml()], fx=[("signs", "w:Sun,", ["THE SUN", "A LAMP"], 0, "wait:2.0")]),
    S("gnight", NMOON, "The Sun! Moonlight is sunlight that bounces off the Moon.", part=4, tag="quiz 2 answer", pcam=NMOONP, cam2=W(NMOON, 1.1), pcam2=W(NMOONP, 1.1), hide=["gizmo"],
      props=[nmoon()], fx=[PULSE("w:Moonlight", "#{p}mo", 2, 1.05), PULSE("w:bounces", "#{p}mo", 2, 1.05)], words=[("w:Sun!", "THE SUN!", .3, .3, 1.0, "sun", (.5, .34), .85)]),
    S("paper_gz", QBIG, "What can make its own light? A firefly, or a rock?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=PQBIG, cam2=W(QBIG, 1.12), pcam2=W(PQBIG, 1.08), trans="iris", props=[b_fly()],
      fx=[FLAP(0.3, "#{p}ff", 20), GLOW(0.5, "#{p}ff-glow", 5, .4), ("signs", "w:firefly,", ["FIREFLY", "ROCK"], 0, "wait:2.0")]),
    S("gnight", NIGHT, "A firefly! Its body makes its own glowing light.", part=4, tag="quiz 3 answer", pcam=NIGHTP, cam2=W(NIGHT, 1.1), pcam2=W(NIGHTP, 1.1), hide=["gizmo"],
      props=[nflies()], fx=FLIES("w:firefly!", "#{p}nf"), words=[("w:firefly!", "FIREFLY!", .78, .16, 1.0, "sun", (.5, .34), .85)]),
    S("gyard", (900, 600, 1800), "The Sun shines, lamps glow, and fireflies blink. Thanks for exploring with me!", part=4, tag="goodbye", pcam=GP("gyard"), cam2=(900, 600, 1900), props=[ysun("su", .5)],
      fx=[WAVE("w:Thanks", 5), HOP("w:exploring"), HALO(0.3, "#{p}su", 6), SUNRAYS(0.3, "#{p}su-s", 6.0)], words=[("w:Thanks", "BYE-BYE!", .34, .22, 1.1, "pill", (.5, .36), .9)]),
    *gz_intro_shots(),      # the main intro again, as the last four shots
]
for _s in SHOTS:
    _s["who"] = "gizmo"        # Gizmo speaks every line, so his mouth moves
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)     # a picture board never drifts closer (zc_ep08)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)
    if _s["place"] in ("gpark", "gyard", "gnight", "gshow") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)     # a wide 9:16 view only pulls out
    for _f in _s["fx"]:        # 9:16: a word never sits on the title band's second line
        if _f[0] == "word" and len(_f) > 3 and "p" in _f[3] and _s["pcam"]: _f[3]["p"]["y"] = max(_f[3]["p"]["y"], round(_s["pcam"][1] - .15 * _s["pcam"][2]))

SHORTS = [
    {"id": "gc_ep14_short1", "title": "Is the Sun a Star? Gizmo Explains", "band": ("IS THE SUN", "A STAR?"), "thumb_text": "GLOWING!", "part": 1,
     "extra_first": [S("paper_gz", BOARD, "Is the Sun really a star? Let's find out!", part=1, q=True, tag="hook: sun star", pcam=PBOARD, who="gizmo", pcam2=W(PBOARD, 1.04),
                       cam2=W(BOARD, .9), props=[b_sun()], fx=[HALO(0.2, "#{p}gs", 5), SUNRAYS(0.2, "#{p}gs-s", 3.0)],
                       words=[(0.4, "?", .82, .2, 1.8, "sun", (.5, .36), 1.2)])]},
    {"id": "gc_ep14_short2", "title": "Can Animals Make Their Own Light? Gizmo Explains", "band": ("CAN ANIMALS", "GLOW?"), "thumb_text": "BLINK!", "part": 2,
     "extra_first": [S("paper_gz", BOARD, "Can animals make their own light? Let's find out!", part=2, q=True, tag="hook: glow", pcam=PBOARD, who="gizmo", pcam2=W(PBOARD, 1.04),
                       cam2=W(BOARD, .9), props=[b_fly()], fx=[FLAP(0.2, "#{p}ff", 12), GLOW(0.3, "#{p}ff-glow", 5, .3)],
                       words=[(0.4, "?", .82, .2, 1.8, "sun", (.5, .36), 1.2)])]},
    {"id": "gc_ep14_short3", "title": "Does Light Travel in Straight Lines? Gizmo Explains", "band": ("LIGHT GOES", "STRAIGHT?"), "thumb_text": "ZOOM!", "part": 3,
     "extra_first": [S("paper_gz", BOARD, "How does light travel? Let's find out!", part=3, q=True, tag="hook: travel", pcam=PBOARD, who="gizmo", pcam2=W(PBOARD, 1.04),
                       cam2=W(BOARD, .9), props=[b_torch()], fx=[RAYS(0.3, "#{p}tc", 1.4)],
                       words=[(0.4, "?", .82, .2, 1.8, "sun", (.5, .36), 1.2)])]},
]
for _sp in SHORTS:
    for _s in _sp["extra_first"]:
        for _f in _s["fx"]:
            if _f[0] == "word" and len(_f) > 3 and "p" in _f[3] and _s["pcam"]: _f[3]["p"]["y"] = max(_f[3]["p"]["y"], round(_s["pcam"][1] - .15 * _s["pcam"][2]))


# thumbnails (thumb.py): the example in the picture, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "gc_ep14": {"place": "gyard", "cam": (1150, 470, 1150), "actors": [],
                "props": [(A.glowsun, 1250, 470, .85)],
                "words": [("SUNSHINE!", 960, 150, 150, "sun")]},
    "gc_ep14_short1": {"place": "paper_gz", "cam": (960, 640, 1300), "actors": [],
                       "props": [(A.glowsun, 960, 700, 1.0)],
                       "words": [("GLOWING!", 540, 1620, 190, "sun")]},
    "gc_ep14_short2": {"place": "gnight", "cam": (960, 500, 1300), "actors": [],
                       "props": [(A.firefly, 1000, 600, 2.0)],
                       "words": [("BLINK!", 540, 1620, 220, "sun")]},
    "gc_ep14_short3": {"place": "paper_gz", "cam": (960, 640, 1300), "actors": [],
                       "props": [(A.torch, 1000, 700, .66)],
                       "words": [("ZOOM!", 540, 1620, 220, "sun")]},
}
