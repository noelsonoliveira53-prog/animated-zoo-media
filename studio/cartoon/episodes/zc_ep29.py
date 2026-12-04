"""zc_ep29: "How Do Baby Sea Turtles Find the Sea?" - Ocean week, fact lesson (2D, docs/CARTOON_RUN.md "A fact lesson and its three Shorts",
"VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE"), with the 3D music-and-sync process ("beat"). Cold open on the promise: a mound of
sand on a moonlit beach wiggles and a baby sea turtle pops out: "How do baby sea turtles find the sea? Look, the sand is wiggling!", and the first
answer-sign question inside the first 15 s ("Can it find the sea, all by itself? Yes, or no?"). Milo says his name after the hook; the main intro
right after the hook and again as the last shots; Milo's like-and-subscribe goodbye right before the closing intro. Three parts ("the babies'
three secrets"), each cut whole into one Short:
1. out of the egg and up through the sand: a tiny pointy bump on the tip of the baby's nose opens the egg; the babies hatch at about the same time
   and dig up together (when one digs, the others dig too); dig and rest, dig and rest; they come out at night, when the sand is cool,
2. to the bright sea: at night the moon and the stars shine on the water, so the sea is the brightest place; the babies crawl toward the brightest
   place, the line where the sky meets the sea,
3. into the water: they swim; they swim for a whole day and a whole night, and even more.
Quiz, recap, goodbye to Tula (no "Bye-bye"), the like-and-subscribe line, the intro.
zc_ep14 (the mama lays about one hundred eggs, ping-pong ball size, soft and leathery) is not repeated here.

FACTS, read at the source on Dec 4 2026, about 2:05-2:10 AM ET (pages read by the session's page reader, which quoted these verbatim; quotes from
non-preapproved pages are capped at 125 characters, so long sentences are quoted as exact fragments):
 [NSU] Nova Southeastern University, "SEA TURTLE LIFE CYCLE - Hatchlings" (hcas.nova.edu/seaturtles/life-cycle-hatchlings.html): "After emerging
   from the nest, they begin crawling towards the brightest horizon."   "In a natural setting, the night sky, moon, and stars reflect off the
   water, making it the brightest horizon."   "Once in the water, the hatchlings will swim for 24-48 hours straight"
 [USF] University of South Florida St. Petersburg, "How Florida's sea turtle hatchlings find the ocean in the dark" (2026): "One sea turtle
   hatchling breaks free first."   "Soon, others begin hatching too, crawling over one another towards the surface."   "They are orienting toward
   the horizon line,"   "Depending on the night, that line may be shaped by moonlight, starlight, clouds or the reflection of the water."
   (emergence "at night")
 [ORP] Olive Ridley Project, "How are sea turtles born?": "Hatching typically begins with the baby turtle using a small, point keratinous bump on
   the tip of their snout"   "baby turtles will hatch almost synchronously with their siblings to allow simultaneous digging"   "Once one of the
   hatchlings decides it is time to continue, its digging will trigger its siblings to do the same."   "most hatchlings will emerge after the sand
   cools in the late afternoon or at night, or during cool cloudy days."   "Once they emerge at the sand surface, they will quickly crawl towards
   the ocean."
 [BRIT] Britannica, "How do turtle eggs hatch?": "Hatchlings use a pointed keratinous bump, called a caruncle, on the tip of their snout"   "To
   emerge from the nest, hatchlings dig upward, most often together, through the material covering the nest."
 [CBC] CBC The Nature of Things, "Turtle teamwork: Sea turtles help each other out before they've even left the nest": "the movement of the first
   hatchlings triggers synchronized movement throughout the nest."   "They then dig themselves out, have a rest, and try again."   "It's thought
   that they gravitate toward the brightest horizon, usually the light of the moon reflecting off the ocean."
 Said as: a tiny pointy bump on the tip of the baby's nose opens the egg [ORP, BRIT] ("cuts the shell": ORP/BRIT say the bump is used to open the
 shell, then "They then tear a larger opening and climb out" [BRIT]); the babies hatch at about the same time [ORP "almost synchronously", USF];
 they dig up together [BRIT, ORP]; when one digs, the others dig too [ORP, CBC]; dig and rest, dig and rest [CBC]; they come out at night, when the
 sand is cool [ORP, USF]; the moon and the stars shine on the water, so the sea is the brightest place [NSU, CBC]; the babies crawl toward the
 brightest place [NSU, CBC]; they look at the line where the sky meets the sea [USF "orienting toward the horizon line"]; they hurry, they crawl
 quickly to the sea [ORP]; they swim, a whole day and a whole night, and even more [NSU 24-48 hours]. Tula was a baby in the sand once (every sea
 turtle hatches from an egg in a nest in the sand: CBC, ORP).
 Read but NOT said: artificial lights pulling hatchlings the wrong way (NSU, USF: a baby going the wrong way is a baby lost: not for ages 2-6),
 predators and "pitfalls" (CBC), "trapped in the nest chamber" (CBC: the lesson shows the babies digging up happily), the Gulf Stream, 3-5 days of
 digging, 50-80 days or seven to eight weeks in the egg, how deep the nest is, vibrations of the waves (USF "may"), "4,000 offspring".
 Kid safety: every baby comes out, every baby reaches the water and swims; nobody is lost, hurt, scared or stuck; nothing chases them. Copy-me
 moves: tapping the tip of your nose, digging with your hands, pointing, flapping your arms like flippers. Tula is a girl (za_ep12, zc_ep16/17/19).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit
import art_za_ep12 as A12     # Tula's PT/BOX
import art_zc_ep13 as A13     # pointer (read only)
import art_zc_ep14 as A14     # the "turtle_baby" rig (registered there), small eggs
import art_za_ep17 as A17     # skycard (day / night)
import art_zc_ep29 as A       # tbeach, nightsea, moonpath, nest_front, nest_cut, hatch_egg, brightcards, splash2, baby_card
from kit import Kit, S, prop, W
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE

EP = {"id": "zc_ep29", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "title": "How Do Baby Sea Turtles Find the Sea?", "thumb_text": "GO, GO!", "series": "Animal Facts with Milo",
      "description": ("How do baby sea turtles find the sea? Follow the little sea turtles from their nest in the sand to the waves with Milo the "
                      "bluebird and Tula the sea turtle! A gentle animal lesson for ages 2-6 with questions to answer, things to count, moves to copy "
                      "and a quiz at the end.\n"
                      "Kids learn that a baby sea turtle opens its egg with a tiny pointy bump on the tip of its nose, and that the babies dig up "
                      "through the sand together and come out at night, when the sand is cool; that the moon and the stars shine on the water, so "
                      "the sea is the brightest place, and the babies crawl toward it; and that in the water they swim and swim, for a whole day "
                      "and a night, and even more.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nNova Southeastern University (Sea Turtle Life Cycle: Hatchlings); University of South Florida "
                      "St. Petersburg (How Florida's sea turtle hatchlings find the ocean in the dark); Olive Ridley Project (How are sea turtles "
                      "born?); Britannica (How do turtle eggs hatch?); CBC The Nature of Things (Turtle teamwork)."),
      "tags": ["how do baby sea turtles find the sea", "baby sea turtles", "sea turtle hatchlings", "sea turtle facts for kids", "sea turtle",
               "ocean animals for kids", "animal facts for kids", "learning videos for toddlers", "preschool", "Milo the bluebird", "The Animated Zoo"]}

NX, NY = A.NEST
B = lambda who, x, y, s=.42: (who, "turtle_baby", x, y, s)
BABIES = ["b1", "b2", "b3", "b4"]
STAGES = {
    "tbeach": [B("b1", 560, 1000), B("b2", 800, 1055), B("b3", 1040, 995), B("b4", 1280, 1050)],
    "nightsea": [("tur", "turtle", 1480, 800, 1.0), B("b1", 520, 560, .34), B("b2", 780, 660, .34), B("b3", 1030, 540, .34)],
    "zoo": [("milo", "milo", 960, 940, 1.1)], "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))


def PULSE(at, sel, k=1.2, n=1, o="50% 50%"): return ("to", at, sel, {"scale": k, "transformOrigin": o, "duration": .2, "yoyo": True, "repeat": 2 * n - 1}, "a picture pulses")
def SHOW(at, sel, what="it shows"): return ("to", at, sel, {"opacity": 1, "duration": .25}, what)
def HIDE(at, sel, what="it goes"): return ("to", at, sel, {"opacity": 0, "duration": .25}, what)
def PADDLE(at, n=4, who="tur"):     # a turtle swims or crawls: both flippers stroke
    return [("to", at, f"#{{p}}{who}-ff", {"rotation": -26, "svgOrigin": "100 -120", "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{who} paddles"),
            ("to", at, f"#{{p}}{who}-bf", {"rotation": 18, "svgOrigin": "-140 -120", "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "")]
def CRAWL(at, who, dx, d=2.0, dy=0):
    return [("to", at, f"#{{p}}{who}_w", {"x": f"+={dx}", "y": f"+={dy}", "duration": d, "ease": "sine.inOut"}, f"{who} crawls along"), *PADDLE(at, max(1, round(d / .6)), who)]
def RISE(at, who, dy=-140, d=.5): return ("to", at, f"#{{p}}{who}_w", {"y": f"+={dy}", "duration": d, "ease": "back.out(1.6)"}, f"{who} pops up out of the sand")
def WIGGLE(at, n=3): return ("to", at, "#{p}nf", {"scaleY": 1.1, "scaleX": 1.04, "transformOrigin": "50% 100%", "duration": .16, "yoyo": True, "repeat": 2 * n - 1}, "the sand wiggles")
def GLIDE(at, who, dx=120, d=2.0, dy=0): return ("to", at, f"#{{p}}{who}_w", {"x": f"+={dx}", "y": f"+={dy}", "duration": d, "ease": "sine.inOut"}, f"{who} swims along")
def NOD(at, who): return ("nod", at, who)
def CRACK(at, egg="he"): return SHOW(at, f"#{{p}}{egg}-e-crack", "a crack in the shell")
def HATCH(at, egg="he"):
    return [HIDE(at, f"#{{p}}{egg}-e-whole", ""), ("to", at, f"#{{p}}{egg}-e-bot", {"opacity": 1, "duration": .01}, ""), ("to", at, f"#{{p}}{egg}-e-top", {"opacity": 1, "duration": .01}, ""),
            ("to", at, f"#{{p}}{egg}-e-top", {"y": -40, "x": -250, "rotation": -40, "svgOrigin": "-200 -240", "duration": .5, "ease": "back.out(1.4)"}, "the top of the shell pops off"),
            ("to", at, f"#{{p}}{egg}-e-crack", {"opacity": 0, "duration": .1}, ""), ("to", at, f"#{{p}}{egg}-head", {"opacity": 1, "duration": .3}, "the baby's head peeks out")]
def HATCHED(egg="he"):          # the egg already open (a later shot of the same egg)
    return [("to", 0.0, f"#{{p}}{egg}-e-whole", {"opacity": 0, "duration": .01}, ""), ("to", 0.0, f"#{{p}}{egg}-e-bot", {"opacity": 1, "duration": .01}, ""),
            ("to", 0.0, f"#{{p}}{egg}-e-top", {"opacity": 1, "y": -40, "x": -250, "rotation": -40, "svgOrigin": "-200 -240", "duration": .01}, ""),
            ("to", 0.0, f"#{{p}}{egg}-head", {"opacity": 1, "duration": .01}, "")]


def _arrow_right(q):
    return f'<g id="{q}"><g transform="scale(-1 1)">{A13.pointer(q + "-a")}</g></g>'
def _bigstar(q):
    return f'<g id="{q}"><path d="M0 -60 L16 -18 L60 -16 L26 10 L38 54 L0 28 L-38 54 L-26 10 L-60 -16 L-16 -18Z" fill="#fff3a8" stroke="#e8c84a" stroke-width="8" stroke-linejoin="round"/></g>'
def _horizon(q):
    return f'<g id="{q}"><path d="M1180 {A.HY} L2420 {A.HY}" stroke="#fff6c9" stroke-width="16" stroke-linecap="round" opacity=".9"/></g>'


# ------------------------------------------------------------------ props and cameras
MP = lambda: prop("mp", A.moonpath, 0, 0, 1.0, p=(0, 0, 1.0))
NF = lambda: prop("nf", A.nest_front, NX, NY, 1.4, p=(NX, NY, 1.4))
NESTC = (620, 790, 1350); NESTP = (600, 720, 1700)                  # the nest mound, close
NQ = (640, 780, 1450); NQP = (620, 660, 1900)                       # a question at the nest: room for the signs
CR = (1000, 760, 1700); CRP = (1000, 700, 2500)                       # the babies crawling on the sand
SEA = (1260, 700, 1700); SEAP = (1300, 640, 2200)                   # the bright sea and the moon, babies on the sand in front
BW = (980, 700, 1920); BWP = (1100, 640, 2300)                      # the whole beach
EDGE = (1210, 720, 1700); EDGEP = (1080, 760, 2350)                 # the water's edge
SKYC = (1100, 480, 1500); SKYCP = (1150, 520, 2000)                 # the moon and the sky
NS = (960, 600, 1700); NSP = (980, 560, 2000)                       # nightsea: the babies swimming
NSC = (860, 600, 1200); NSCP = (800, 580, 1700)                     # nightsea: the babies, closer
TULA = C("nightsea", "tur", "all", 1200, 0, -40); TULAP = V("nightsea", "tur", "all", 1500, -40, 0)
CUT = lambda: prop("nc", A.nest_cut, 960, 600, .9, p=(960, 820, .56))
CUTC = (960, 600, 1700); CUTCP = (960, 720, 1700)
EGG = lambda: prop("he", A.hatch_egg, 960, 960, 1.0, p=(960, 1080, .95))
EGGC = (960, 700, 1400); EGGCP = (960, 820, 1500)
HEADC = (1000, 640, 900); HEADCP = (1000, 760, 1150)
CARDS = lambda: prop("bc", A.brightcards, 960, 600, 1.0, p=(960, 760, .62))
CARDC = (960, 600, 1700); CARDCP = (960, 720, 1750)
SKY = lambda: [prop("sd", lambda q: A17.skycard(q, False), 620, 560, 1.2, p=(960, 600, .85)), prop("sn", lambda q: A17.skycard(q, True), 1300, 560, 1.2, p=(960, 920, .85))]
SKC = (960, 560, 1500); SKCP = (960, 700, 1750)
STARS = lambda: [prop(f"st{k}", _bigstar, x, y, .8, p=(x, y, .9)) for k, (x, y) in enumerate(((800, 240), (1000, 160), (1250, 230)))]
Q16 = lambda c: (c[0], c[1] - 20, round(c[2] * 1.12))
Q9 = lambda c: (c[0], c[1] - 160, round(c[2] * 1.12))
IN_NEST = {"b1": (NX, NY + 190, .42), "b2": (NX - 280, NY + 200, .42), "b3": (NX + 280, NY + 200, .42)}
ON_SAND = {"b1": (580, 1000, .42), "b2": (840, 1055, .42), "b3": (1100, 995, .42), "b4": (1360, 1050, .42)}
NEAR_SEA = {"b4": (560, 1045, .42), "b1": (830, 995, .42), "b2": (1090, 1050, .42), "b3": (1350, 1000, .42)}

SHOTS = [
    # ---------------------------------------------------------------- HOOK (cold open on the promise: the nest wiggles, a baby pops out)
    S("tbeach", NESTC, "How do baby sea turtles find the sea? Look, the sand is wiggling!", q=True, tag="hook: the sand wiggles", pcam=NESTP, cam2=W(NESTC, 1.06), pcam2=W(NESTP, 1.04),
      hide=["b2", "b3", "b4"], move={"b1": IN_NEST["b1"]}, props=[NF()],
      fx=[WIGGLE(0.3, 3), WIGGLE("w:Look,", 3), RISE("w:sand", "b1", -270, .5)],
      words=[("e:sea?", "?", .86, .16, 1.6, "sun", (.8, .26), 1.3), ("w:wiggling!", "WIGGLE!", .5, .3, 1.0, "sun", (.45, .36), .9)]),
    S("tbeach", NQ, "A baby sea turtle! Can it find the sea, all by itself? Yes, or no?", q=True, tag="hook: yes or no?", pause=3.2, pcam=NQP, cam2=W(NQ, 1.04), pcam2=W(NQP, 1.04),
      hide=["b2", "b3", "b4"], move={"b1": (NX, NY - 80, .42)}, props=[NF()],
      fx=[NOD("w:baby", "b1"), *PADDLE("w:find", 2, "b1"), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("zoo_eve", say="Yes! I'm Milo the bluebird. Let's follow the babies to the sea!", q=True, tag="hook: Milo", fx=[("hop", "w:Yes!", "milo"), ("hop", "w:sea!", "milo")],
      words=[("w:Yes!", "YES!", .8, .2, 1.1, "sun", (.5, .33), .9)], **MILO("zoo_eve", 900)),
    *intro_shots(),
    S("nightsea", TULA, "Splash! Here is Tula the sea turtle, in the sea at night. Hello, Tula!", q=True, tag="hello Tula", trans="iris", pcam=TULAP, cam2=W(TULA, 1.08), pcam2=W(TULAP, 1.06),
      hide=["b1", "b2", "b3"], fx=[*PADDLE(0.1, 8), GLIDE("w:Here", "tur", -80, 3.0), ("face", 0.05, "tur", "happy"), NOD("w:Hello,", "tur")],
      words=[("e:Splash!", "SPLASH!", .4, .22, 1.0, "sun", (.5, .3), .9), ("w:Hello,", "HELLO!", .78, .16, 1.0, "pill", (.5, .3), .9)]),
    S("nightsea", W(TULA, 1.1), "Tula was a tiny baby once, in the sand. Let's see how the babies find the sea!", q=True, tag="Tula was a baby", pcam=W(TULAP, 1.08), cam2=W(TULA, 1.18), pcam2=W(TULAP, 1.14),
      hide=["b1", "b2", "b3"], fx=[*PADDLE(0.1, 8), ("face", 0.05, "tur", "happy")], words=[("w:baby", "BABY!", .78, .16, 1.0, "sun", (.5, .3), .9)]),
    # ---------------------------------------------------------------- PART 1: out of the egg, up through the sand
    S("paper", CUTC, "Baby secret number one! Deep under the sand, the babies are inside their eggs.", part=1, q=True, tag="secret 1", trans="iris", pcam=CUTCP,
      props=[CUT()], fx=[PULSE("w:eggs.", "#{p}nc-b1", 1.12, 2)],
      words=[("w:one!", "1", .34, .1, 1.4, "sun", (.22, .36), 1.2), ("w:eggs.", "EGGS!", .76, .09, 1.0, "sun", (.7, .36), .9)]),
    S("paper", Q16(EGGC), "Hmm. How does a baby open its egg? With a tiny bump on its nose, or with its tail?", part=1, q=True, tag="question 1a", pause=3.2, pcam=Q9(EGGCP), cam2=W(Q16(EGGC), 1.04),
      props=[EGG()], fx=[PULSE("w:egg?", "#{p}he-e", 1.04, 2, "50% 100%"), ("signs", "w:nose,", ["NOSE", "TAIL"], 0, "wait:2.0")]),
    S("paper", EGGC, "With its nose! A tiny, pointy bump on its nose cuts the shell. Crack!", part=1, tag="board: the egg hatches", pcam=EGGCP, cam2=W(EGGC, 1.04),
      props=[EGG()], fx=[CRACK("w:cuts"), PULSE("w:cuts", "#{p}he-e", 1.03, 2, "50% 100%"), *HATCH("w:Crack!")],
      words=[("w:Crack!", "CRACK!", .78, .16, 1.1, "sun", (.5, .3), 1.0)]),
    S("paper", HEADC, "Look! Here is the little bump, on the tip of its nose. Hello, baby!", part=1, q=True, tag="board: the bump on the nose", pcam=HEADCP, cam2=W(HEADC, 1.06),
      props=[EGG(), prop("pt", A13.pointer, 1260, 690, .6, True, p=(1150, 700, .45))],
      fx=[*HATCHED(), SHOW("w:bump,", "#{p}pt_w", "an arrow points at the bump"), PULSE("w:bump,", "#{p}he-hd-bump", 1.4, 2), PULSE("w:tip", "#{p}he-hd-bump", 1.4, 1)],
      words=[("w:bump,", "BUMP!", .76, .14, 1.0, "sun", (.5, .3), .9)]),
    S("zoo_eve", say="Tap the tip of your nose, like the baby turtle. Tap, tap!", part=1, q=True, tag="tap your nose", pause=2.8,
      fx=[("hop", "w:Tap:1", "milo"), ("hop", "w:Tap,:2", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Tap,:2", "TAP, TAP!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 940)),
    S("paper", W(CUTC, .94), "All the babies hatch at about the same time. Then they dig up, up, up!", part=1, tag="board: they dig up", pcam=W(CUTCP, .96),
      props=[CUT()], fx=[("to", "w:dig", "#{p}nc-b0", {"y": -90, "duration": .9, "ease": "sine.inOut"}, "the babies dig up"),
                         ("to", "w:dig", "#{p}nc-b1", {"y": -110, "duration": .9, "ease": "sine.inOut"}, ""), ("to", "w:dig", "#{p}nc-b2", {"y": -80, "duration": .9, "ease": "sine.inOut"}, ""),
                         PULSE("w:same", "#{p}nc-b1", 1.1, 2)],
      words=[("w:up,:1", "UP!", .78, .1, 1.0, "sun", (.72, .36), .9)]),
    S("paper", Q16(CUTC), "Hmm. Do the babies dig alone, or all together?", part=1, q=True, tag="question 1b", pause=3.2, pcam=Q9(CUTCP), cam2=W(Q16(CUTC), 1.04),
      props=[CUT()], fx=[("to", 0.0, "#{p}nc-b0", {"y": -90, "duration": .01}, ""), ("to", 0.0, "#{p}nc-b1", {"y": -110, "duration": .01}, ""), ("to", 0.0, "#{p}nc-b2", {"y": -80, "duration": .01}, ""),
                         ("signs", "w:alone,", ["ALONE", "TOGETHER"], 1, "wait:2.0")]),
    S("paper", CUTC, "All together! When one baby digs, the others dig too. Dig, dig, dig!", part=1, tag="board: all together", pcam=CUTCP,
      props=[CUT()], fx=[("to", 0.0, "#{p}nc-b0", {"y": -90, "duration": .01}, ""), ("to", 0.0, "#{p}nc-b1", {"y": -110, "duration": .01}, ""), ("to", 0.0, "#{p}nc-b2", {"y": -80, "duration": .01}, ""),
                         PULSE("w:one", "#{p}nc-b1", 1.15), PULSE("w:others", "#{p}nc-b0", 1.15), PULSE("w:others", "#{p}nc-b2", 1.15), SHOW("w:Dig,", "#{p}nc-bits", "sand flies up"),
                         ("to", "w:Dig,", "#{p}nc-b0", {"y": -200, "duration": 1.4, "ease": "sine.inOut"}, "they dig higher"), ("to", "w:Dig,", "#{p}nc-b1", {"y": -230, "duration": 1.4, "ease": "sine.inOut"}, ""),
                         ("to", "w:Dig,", "#{p}nc-b2", {"y": -190, "duration": 1.4, "ease": "sine.inOut"}, "")],
      words=[("w:together!", "TOGETHER!", .7, .1, .9, "sun", (.5, .36), .85)]),
    S("paper", W(CUTC, .94), "Dig, and rest. Dig, and rest. Up they go!", part=1, tag="board: dig and rest", pcam=W(CUTCP, .96),
      props=[CUT()], fx=[*[("to", 0.0, f"#{{p}}nc-b{k}", {"y": y, "duration": .01}, "") for k, y in ((0, -200), (1, -230), (2, -190))],
                         *[("to", f"w:{w_}", f"#{{p}}nc-b{k}", {"y": f"-={d}", "duration": .6, "ease": "sine.out"}, "they dig a little more" if k == 0 else "") for w_, d in (("Dig,:1", 60), ("Dig,:2", 60), ("Up", 70)) for k in range(3)]],
      words=[("w:rest.:1", "REST!", .3, .3, .9, "sun", (.3, .5), .8), ("w:Up", "UP!", .76, .1, 1.0, "sun", (.72, .36), .9)]),
    S("zoo", say="Dig with your hands, like the babies. Dig, dig, dig!", part=1, q=True, tag="dig with your hands", pause=2.8,
      fx=[("hop", "w:Dig:1", "milo"), ("hop", "w:Dig,:2", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Dig,:2", "DIG!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo", 940)),
    S("tbeach", NESTC, "Pop, pop, pop! Let's count the babies. One, two, three!", part=1, q=True, tag="count the babies", pcam=NESTP, cam2=W(NESTC, 1.08), pcam2=W(NESTP, 1.06),
      hide=["b4"], move=dict(IN_NEST), props=[NF()],
      fx=[WIGGLE("w:Pop,:1", 2), RISE("w:One,", "b1", -230), RISE("w:two,", "b2", -230), RISE("w:three!", "b3", -230)],
      words=[("w:One,", "1", .3, .2, 1.0, "sun", (.25, .3), .9), ("w:two,", "2", .5, .2, 1.0, "sun", (.5, .3), .9), ("w:three!", "3", .72, .2, 1.0, "sun", (.75, .3), .9)]),
    S("tbeach", W(NESTC, 1.2), "They come out at night, when the sand is cool.", part=1, tag="out at night", pcam=W(NESTP, 1.1), cam2=W(NESTC, 1.28), pcam2=W(NESTP, 1.16),
      hide=["b4"], move={k: (x, y - 230, s) for k, (x, y, s) in IN_NEST.items()}, props=[NF()],
      fx=[*CRAWL("w:come", "b1", 120, 2.4, 0), *CRAWL("w:come", "b2", 120, 2.4, 0), *CRAWL("w:come", "b3", 140, 2.4, 0)],
      words=[("w:night,", "NIGHT!", .7, .18, 1.0, "sun", (.5, .3), .9)]),
    S("tbeach", CR, "Say it with me. Baby turtles dig up together!", part=1, q=True, tag="say it: dig up together", pcam=CRP, cam2=W(CR, 1.06), pcam2=W(CRP, 1.06),
      move=dict(ON_SAND), props=[], fx=[*[p_ for b in BABIES for p_ in PADDLE("w:Say", 4, b)]],
      words=[("w:Say", "SAY IT!", .5, .16, 1.1, "sun", (.5, .32), .9)]),
    S("tbeach", Q16(NQ), "Quick check! Do the babies dig up together? Yes, or no?", part=1, q=True, tag="question 1c", pause=3.2, pcam=Q9(NQP), cam2=W(Q16(NQ), 1.04),
      hide=["b4"], move={k: (x + 60, y - 230, s) for k, (x, y, s) in IN_NEST.items()}, props=[NF()],
      fx=[NOD("w:dig", "b1"), *PADDLE("w:Yes,", 4, "b2"), *PADDLE("w:Yes,", 4, "b3"), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("tbeach", W(CR, 1.04), "Yes! Great job, friends!", part=1, tag="great job 1", pcam=W(CRP, 1.04), cam2=W(CR, 1.12), pcam2=W(CRP, 1.1),
      move=dict(ON_SAND), props=[], fx=[*[p_ for b in BABIES for p_ in PADDLE("w:Yes!", 3, b)], ("face", 0.02, "b1", "happy")],
      words=[("w:Great", "GREAT!", .46, .2, 1.2, "sun", (.5, .32), 1.0)]),
    # ---------------------------------------------------------------- PART 2: to the bright sea
    S("tbeach", BW, "Secret number two! The babies are out. Which way is the sea?", part=2, q=True, tag="secret 2", trans="iris", pcam=BWP, pcam2=W(BWP, 1.04), cam2=W(BW, 1.04),
      move=dict(ON_SAND), props=[MP()], fx=[NOD("w:out.", "b3"), NOD("w:sea?", "b1")],
      words=[("w:two!", "2", .36, .2, 1.4, "sun", (.22, .3), 1.2), ("e:sea?", "WHICH WAY?", .6, .3, 1.0, "sun", (.6, .3), .9)]),
    S("tbeach", (900, 680, 2150), "Hmm. Which way is brighter? The dark dunes, or the shiny sea?", part=2, q=True, tag="question 2a", pause=3.2, pcam=Q9(BWP), cam2=W((900, 680, 2150), 1.04),
      move=dict(ON_SAND), props=[MP()], fx=[PULSE("w:shiny", "#{p}mp", 1.03, 2), ("signs", "w:dunes,", ["DUNES", "SEA"], 1, "wait:2.0")]),
    S("tbeach", SEA, "The shiny sea! The moon and the stars shine on the water.", part=2, tag="the moon shines on the sea", pcam=SEAP, cam2=W(SEA, 1.04), pcam2=W(SEAP, 1.04),
      hide=["b4"], move=dict(NEAR_SEA), props=[MP()], fx=[PULSE("w:moon", "#{p}mp", 1.04, 2, "85% 50%"), ("to", "w:shine", "#{p}mp", {"opacity": .6, "duration": .4, "yoyo": True, "repeat": 3}, "the moonlight twinkles on the water")],
      words=[("w:shiny", "SHINY!", .2, .2, 1.0, "sun", (.3, .3), .9)]),
    S("paper_blue", CARDC, "Dark on this side. Bright on this side. The sea is the brightest place!", part=2, tag="board: dark and bright", pcam=CARDCP,
      props=[CARDS()], fx=[PULSE("w:Dark", "#{p}bc-land", 1.05), PULSE("w:Bright", "#{p}bc-sea", 1.08), PULSE("w:brightest", "#{p}bc-sea", 1.08, 2)],
      words=[("w:Dark", "DARK", .3, .14, 1.0, "sun", (.27, .68), .7), ("w:Bright", "BRIGHT!", .7, .14, 1.0, "sun", (.72, .68), .7)]),
    S("tbeach", CR, "So the babies crawl to the brightest place. That way!", part=2, tag="that way", pcam=CRP, cam2=W(CR, 1.04), pcam2=W(CRP, 1.04),
      move=dict(ON_SAND), props=[MP(), prop("ar", _arrow_right, 1600, 830, .7, True, p=(1560, 800, .5))],
      fx=[*[c for b in BABIES for c in CRAWL("w:crawl", b, 40, 1.8)], SHOW("w:That", "#{p}ar_w", "an arrow points to the sea"), PULSE("w:way!", "#{p}ar", 1.15, 2)],
      words=[("w:way!", "THAT WAY!", .5, .2, 1.0, "sun", (.5, .3), .9)]),
    S("tbeach", Q16(SKYC), "Hmm. What is shining in the sky? The moon, or the sun?", part=2, q=True, tag="question 2b", pause=3.2, pcam=Q9(SKYCP), cam2=W(Q16(SKYC), 1.04),
      props=[MP()], fx=[("signs", "w:moon,", ["MOON", "SUN"], 0, "wait:2.0")], hide=BABIES),
    S("tbeach", SKYC, "The moon! And little stars. Let's count three stars. One, two, three!", part=2, q=True, tag="count the stars", pcam=SKYCP, cam2=W(SKYC, 1.04), pcam2=W(SKYCP, 1.04),
      hide=BABIES, props=[MP(), *STARS()], fx=[PULSE("w:One,", "#{p}st0", 1.4), PULSE("w:two,", "#{p}st1", 1.4), PULSE("w:three!", "#{p}st2", 1.4)],
      words=[("w:moon!", "MOON!", .42, .56, 1.0, "sun", (.5, .62), .9), ("w:One,", "1", .35, .3, .9, "sun", (.25, .43), .7), ("w:two,", "2", .48, .21, .9, "sun", (.43, .39), .7),
             ("w:three!", "3", .65, .29, .9, "sun", (.65, .43), .7)]),
    S("zoo", say="Point to the bright sea! Point, point!", part=2, q=True, tag="point to the sea", pause=2.8,
      fx=[("hop", "w:Point:1", "milo"), ("hop", "w:Point,:2", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Point,:2", "POINT!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo", 940)),
    S("tbeach", W(CR, 1.06), "The babies follow the light. Crawl, crawl, crawl!", part=2, tag="follow the light", pcam=W(CRP, 1.04), cam2=W(CR, 1.1), pcam2=W(CRP, 1.08),
      move={k: (x - 150, y, s) for k, (x, y, s) in ON_SAND.items()}, props=[MP()],
      fx=[*[c for b in BABIES for c in CRAWL("w:follow", b, 200, 3.0)]], words=[("w:Crawl,:1", "CRAWL!", .5, .2, 1.0, "sun", (.5, .3), .9)]),
    S("tbeach", W(EDGE, 1.1), "They hurry, quick, quick, quick, to the sea!", part=2, tag="they hurry", pcam=W(EDGEP, 1.04), cam2=W(EDGE, 1.16), pcam2=W(EDGEP, 1.08),
      move={k: (x - 160, y, s) for k, (x, y, s) in NEAR_SEA.items()}, props=[MP()], fx=[*[c for b in BABIES for c in CRAWL("w:hurry,", b, 150, 1.8)]],
      words=[("w:quick,:1", "QUICK!", .3, .2, 1.0, "sun", (.3, .3), .9)]),
    S("tbeach", (800, 680, 1904), "Hmm. Where is the moon? Over the dunes, or over the sea?", part=2, q=True, tag="question 2d", pause=3.2, pcam=Q9(SEAP), cam2=W((800, 680, 1904), 1.04),
      hide=["b4"], move=dict(NEAR_SEA), props=[MP()], fx=[("signs", "w:dunes,", ["DUNES", "SEA"], 1, "wait:2.0")]),
    S("tbeach", W(SEA, 1.04), "Over the sea! Its light shines on the water, like a shiny road.", part=2, tag="a shiny road", pcam=W(SEAP, 1.02), cam2=W(SEA, 1.1), pcam2=W(SEAP, 1.08),
      hide=["b4"], move=dict(NEAR_SEA), props=[MP()], fx=[PULSE("w:light", "#{p}mp", 1.04, 2, "85% 50%"), ("to", "w:road.", "#{p}mp", {"opacity": .6, "duration": .4, "yoyo": True, "repeat": 3}, "the moonlight twinkles")],
      words=[("w:sea!", "SEA!", .2, .2, 1.0, "sun", (.3, .3), .9)]),
    S("tbeach", SEA, "They look for the line where the sky meets the sea.", part=2, tag="the line where the sky meets the sea", pcam=SEAP, cam2=W(SEA, 1.06), pcam2=W(SEAP, 1.04),
      hide=["b4"], move=dict(NEAR_SEA), props=[MP(), prop("hz", _horizon, 0, 0, 1.0, True, p=(0, 0, 1.0))],
      fx=[SHOW("w:line", "#{p}hz_w", "the line where the sky meets the sea lights up"), PULSE("w:meets", "#{p}hz", 1.02, 2, "80% 50%"), *[p_ for b in BABIES for p_ in PADDLE("w:look", 3, b)]],
      words=[("w:sky", "SKY", .5, .14, .9, "sun", (.35, .34), .8), ("w:sea.", "SEA", .5, .44, .9, "sun", (.35, .5), .8)]),
    S("tbeach", W(CR, 1.1), "Say it with me. Baby turtles crawl to the bright sea!", part=2, q=True, tag="say it: crawl to the bright sea", pcam=W(CRP, 1.06), cam2=W(CR, 1.16), pcam2=W(CRP, 1.12),
      move={k: (x - 150, y, s) for k, (x, y, s) in ON_SAND.items()}, props=[MP()], fx=[*[c for b in BABIES for c in CRAWL("w:Say", b, 120, 2.4)]],
      words=[("w:Say", "SAY IT!", .5, .16, 1.1, "sun", (.5, .32), .9)]),
    S("paper_blue", Q16(CARDC), "Quick check! Do the babies crawl to the dark, or to the bright light?", part=2, q=True, tag="question 2c", pause=3.2, pcam=Q9(CARDCP), cam2=W(Q16(CARDC), 1.04),
      props=[CARDS()], fx=[PULSE("w:dark,", "#{p}bc-land", 1.04), PULSE("w:bright", "#{p}bc-sea", 1.04), ("signs", "w:dark,", ["DARK", "BRIGHT"], 1, "wait:2.0")]),
    S("paper_blue", CARDC, "To the bright light! Super, friends!", part=2, tag="super", pcam=CARDCP,
      props=[CARDS()], fx=[PULSE("w:bright", "#{p}bc-sea", 1.1, 2)], words=[("w:Super!", "SUPER!", .7, .14, 1.3, "sun", (.5, .72), 1.0)]),
    # ---------------------------------------------------------------- PART 3: into the water
    S("tbeach", EDGE, "Secret number three! The babies reach the water. What do they do?", part=3, q=True, tag="secret 3", trans="iris", pcam=EDGEP, pcam2=W(EDGEP, 1.04), cam2=W(EDGE, 1.06),
      move=dict(NEAR_SEA), props=[MP()], fx=[*[c for b in ("b1", "b2", "b3") for c in CRAWL("w:reach", b, 60, 1.6)]],
      words=[("w:three!", "3", .36, .2, 1.4, "sun", (.25, .3), 1.2), ("e:do?", "?", .82, .2, 1.8, "sun", (.75, .3), 1.3)]),
    S("tbeach", (1050, 700, 1904), "Hmm. Do the babies swim, or go to sleep?", part=3, q=True, tag="question 3a", pause=3.2, pcam=Q9(EDGEP), cam2=W((1050, 700, 1904), 1.04),
      move={k: (x + 90 if k in ("b1", "b2", "b3") else x, y, s) for k, (x, y, s) in NEAR_SEA.items()}, props=[MP()],
      fx=[NOD("w:swim,", "b3"), ("signs", "w:swim,", ["SWIM", "SLEEP"], 0, "wait:2.0")]),
    S("tbeach", EDGE, "They swim! Into the waves they go. Splash!", part=3, tag="into the waves", pcam=EDGEP, cam2=W(EDGE, 1.04), pcam2=W(EDGEP, 1.04),
      move={k: (x + 90 if k in ("b1", "b2", "b3") else x, y, s) for k, (x, y, s) in NEAR_SEA.items()}, props=[MP(), prop("sp", A.splash2, 1560, 1000, 1.0, True, p=(1560, 1000, 1.0))],
      fx=[*[c for b in BABIES for c in CRAWL("w:Into", b, 330, 1.6)], SHOW("w:Splash!", "#{p}sp_w", "a splash"),
          *[HIDE("w:Splash!", f"#{{p}}{b}_w", "") for b in BABIES]],
      words=[("w:swim!", "SWIM!", .3, .2, 1.0, "sun", (.5, .33), .9), ("w:Splash!", "SPLASH!", .52, .5, 1.0, "sun", (.5, .5), .9)]),
    S("nightsea", NSC, "Flap, flap! Their little flippers paddle, paddle, paddle in the water.", part=3, tag="flippers paddle", pcam=NSCP, cam2=W(NSC, 1.08), pcam2=W(NSCP, 1.06),
      hide=["tur"], fx=[*[p_ for b in ("b1", "b2", "b3") for p_ in PADDLE(0.1, 8, b)], *[GLIDE("w:paddle", b, 60, 2.0) for b in ("b1", "b2", "b3")]],
      words=[("w:Flap,:1", "FLAP!", .3, .2, 1.0, "sun", (.5, .33), .9), ("w:paddle", "PADDLE!", .72, .2, 1.0, "sun", (.5, .62), .9)]),
    S("nightsea", (960, 560, 1900), "Three little swimmers, under the moon. Splash, splash!", part=3, tag="three swimmers", pcam=(900, 480, 1800), cam2=(960, 560, 1980), pcam2=(900, 480, 1880),
      hide=["tur"], fx=[*[p_ for b in ("b1", "b2", "b3") for p_ in PADDLE(0.1, 8, b)], *[GLIDE("w:little", b, 90, 2.4) for b in ("b1", "b2", "b3")]],
      words=[("w:Splash,", "SPLASH!", .3, .3, 1.0, "sun", (.5, .62), .9)]),
    S("nightsea", W(NSC, .94), "Let's count the flipper flaps! One, two, three!", part=3, q=True, tag="count the flaps", pcam=W(NSCP, .96), cam2=W(NSC, .9),
      hide=["tur"], fx=[*[p_ for w_ in ("One,", "two,", "three!") for p_ in PADDLE(f"w:{w_}", 1, "b2")]],
      words=[("w:One,", "1", .3, .2, 1.0, "sun", (.25, .3), .9), ("w:two,", "2", .5, .2, 1.0, "sun", (.5, .3), .9), ("w:three!", "3", .7, .2, 1.0, "sun", (.75, .3), .9)]),
    S("nightsea", NS, "Look! Tula waves her flipper, like this. Hello, little swimmers!", part=3, tag="Tula says hello", pcam=(1110, 600, 2400), cam2=W(NS, 1.06), pcam2=(1110, 600, 2480),
      move={"tur": (1500, 800, 1.0, True)}, fx=[("to", "w:waves", "#{p}tur-ff", {"rotation": -40, "svgOrigin": "100 -120", "duration": .3, "yoyo": True, "repeat": 5}, "Tula waves her flipper"),
          ("face", 0.02, "tur", "happy"), *[p_ for b in ("b1", "b2", "b3") for p_ in PADDLE(0.1, 7, b)]],
      words=[("w:Hello,", "HELLO!", .5, .2, 1.0, "pill", (.5, .3), .9)]),
    S("nightsea", Q16(NSC), "Hmm. Do the babies stop to sleep? Yes, or no?", part=3, q=True, tag="question 3d", pause=3.2, pcam=Q9(NSCP), cam2=W(Q16(NSC), 1.04),
      hide=["tur"], fx=[*[p_ for b in ("b1", "b2", "b3") for p_ in PADDLE(0.1, 6, b)], ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:2.0")]),
    S("nightsea", W(NSC, 1.04), "No! They keep on swimming. Swim, little turtles, swim!", part=3, tag="keep on swimming", pcam=W(NSCP, 1.02), cam2=W(NSC, 1.1),
      hide=["tur"], fx=[*[p_ for b in ("b1", "b2", "b3") for p_ in PADDLE(0.1, 8, b)], *[GLIDE("w:keep", b, 120, 2.6) for b in ("b1", "b2", "b3")]],
      words=[("w:No!", "NO!", .7, .2, 1.1, "sun", (.5, .3), .9), ("w:Swim,", "SWIM!", .3, .2, 1.0, "sun", (.5, .45), .9)]),
    S("zoo_eve", say="Flap your arms, like little flippers. Flap, flap!", part=3, q=True, tag="flap your arms", pause=2.8,
      fx=[("hop", "w:Flap:1", "milo"), ("hop", "w:Flap,:2", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Flap,:2", "FLAP!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 940)),
    S("nightsea", Q16(NS), "Hmm. How long do they swim? Just a little, or a long, long time?", part=3, q=True, tag="question 3b", pause=3.2, pcam=Q9(NSP), cam2=W(Q16(NS), 1.04),
      hide=["tur"], fx=[*[p_ for b in ("b1", "b2", "b3") for p_ in PADDLE(0.1, 6, b)], ("signs", "w:little,", ["A LITTLE", "LONG"], 1, "wait:2.0")]),
    S("paper_blue", SKC, "A long, long time! They swim all day, and all night, and even more!", part=3, tag="board: day and night", pcam=SKCP,
      props=SKY(), fx=[PULSE("w:day,", "#{p}sd", 1.1, 2), PULSE("w:night,", "#{p}sn", 1.1, 2), PULSE("w:more!", "#{p}sn", 1.06)],
      words=[("w:long,:1", "LONG!", .5, .14, 1.1, "sun", (.5, .28), 1.0)]),
    S("nightsea", NS, "Swim, swim, swim, out to the big blue sea!", part=3, tag="out to the big sea", pcam=NSP, cam2=W(NS, 1.04), pcam2=W(NSP, 1.04),
      hide=["tur"], fx=[*[p_ for b in ("b1", "b2", "b3") for p_ in PADDLE(0.1, 8, b)], *[GLIDE("w:Swim,:1", b, 260, 3.4) for b in ("b1", "b2", "b3")]],
      words=[("w:big", "BIG SEA!", .7, .2, 1.0, "sun", (.5, .3), .9)]),
    S("nightsea", W(NSC, 1.06), "Say it with me. Baby turtles swim, and swim, and swim!", part=3, q=True, tag="say it: swim and swim", pcam=W(NSCP, 1.04), cam2=W(NSC, 1.14), pcam2=W(NSCP, 1.1),
      hide=["tur"], fx=[*[p_ for b in ("b1", "b2", "b3") for p_ in PADDLE(0.1, 8, b)]], words=[("w:Say", "SAY IT!", .5, .16, 1.1, "sun", (.5, .32), .9)]),
    S("nightsea", Q16(NS), "Quick check! What do the babies do in the sea? Swim, or dig?", part=3, q=True, tag="question 3c", pause=3.2, pcam=Q9(NSP), cam2=W(Q16(NS), 1.04),
      hide=["tur"], fx=[*[p_ for b in ("b1", "b2", "b3") for p_ in PADDLE(0.1, 6, b)], ("signs", "w:Swim,", ["SWIM", "DIG"], 0, "wait:2.0")]),
    S("nightsea", NSC, "Swim! You remembered! Hooray!", part=3, tag="you remembered", pcam=NSCP, cam2=W(NSC, 1.08),
      hide=["tur"], fx=[*[p_ for b in ("b1", "b2", "b3") for p_ in PADDLE(0.1, 5, b)], ("face", 0.02, "b2", "happy")],
      words=[("w:Swim!", "YES!", .7, .2, 1.3, "sun", (.5, .31), 1.0)]),
    # ---------------------------------------------------------------- QUIZ
    S("zoo_eve", WIDE, "Hatch, crawl, and swim! Now it is quiz time!", part=4, trans="iris", tag="quiz time", cam2=(960, 560, 1860), pcam=(960, 560, 1800),
      words=[("w:quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:quiz", "milo", 2)]),
    S("paper", Q16(EGGC), "What helps the baby open its egg? A bump on its nose, or its tail?", part=4, q=True, tag="quiz 1", pause=3.2, pcam=Q9(EGGCP), cam2=W(Q16(EGGC), 1.04),
      props=[EGG()], fx=[PULSE("w:egg?", "#{p}he-e", 1.04, 2, "50% 100%"), ("signs", "w:nose,", ["NOSE", "TAIL"], 0, "wait:2.0")]),
    S("paper", EGGC, "The bump on its nose! Crack!", part=4, tag="quiz 1: the nose", pcam=EGGCP, cam2=W(EGGC, 1.04),
      props=[EGG()], fx=[CRACK("w:bump"), *HATCH("w:Crack!")], words=[("w:Crack!", "CRACK!", .78, .16, 1.2, "sun", (.5, .3), 1.0)]),
    S("tbeach", (900, 680, 2150), "Which way do the babies crawl? To the dark dunes, or the bright sea?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=Q9(BWP), cam2=W((900, 680, 2150), 1.04),
      move=dict(ON_SAND), props=[MP()], fx=[PULSE("w:bright", "#{p}mp", 1.03, 2), ("signs", "w:dunes,", ["DUNES", "SEA"], 1, "wait:2.0")]),
    S("tbeach", W(CR, 1.06), "To the bright sea! Crawl, crawl!", part=4, tag="quiz 2: the bright sea", pcam=W(CRP, 1.04), cam2=W(CR, 1.1),
      move={k: (x - 150, y, s) for k, (x, y, s) in ON_SAND.items()}, props=[MP()], fx=[*[c for b in BABIES for c in CRAWL("w:bright", b, 160, 2.0)]],
      words=[("w:sea!", "SEA!", .5, .2, 1.2, "sun", (.5, .3), 1.0)]),
    S("nightsea", Q16(NS), "What do the babies do in the water? Swim, or sleep?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=Q9(NSP), cam2=W(Q16(NS), 1.04),
      hide=["tur"], fx=[*[p_ for b in ("b1", "b2", "b3") for p_ in PADDLE(0.1, 6, b)], ("signs", "w:Swim,", ["SWIM", "SLEEP"], 0, "wait:2.0")]),
    S("nightsea", NSC, "They swim! Flap, flap!", part=4, tag="quiz 3: swim", pcam=NSCP, cam2=W(NSC, 1.08),
      hide=["tur"], fx=[*[p_ for b in ("b1", "b2", "b3") for p_ in PADDLE(0.1, 5, b)], *[GLIDE("w:swim!", b, 80, 1.6) for b in ("b1", "b2", "b3")]],
      words=[("w:swim!", "SWIM!", .7, .2, 1.2, "sun", (.5, .3), 1.0)]),
    # ---------------------------------------------------------------- RECAP + GOODBYE + LIKE AND SUBSCRIBE
    S("paper", (960, 600, 1900), "Hatch, crawl to the bright sea, and swim. You found out how baby sea turtles find the sea!", part=4, trans="iris", tag="recap",
      pcam=(960, 640, 2500), cam2=(960, 610, 1980),
      props=[prop("re", A.hatch_egg, 360, 780, .55, p=(960, 560, .5)), prop("rc", A.brightcards, 1000, 560, .48, p=(960, 840, .4)), prop("rb", A.baby_card, 1540, 600, .7, p=(960, 1230, .6))],
      fx=[*HATCHED("re"), PULSE("w:Hatch,", "#{p}re_w", 1.1), PULSE("w:crawl", "#{p}rc_w", 1.1), PULSE("w:swim.", "#{p}rb_w", 1.08), PULSE("w:found", "#{p}rc_w", 1.06)],
      words=[("w:Hatch,", "1", .2, .16, 1.0, "sun", (.18, .2), .9), ("w:crawl", "2", .5, .16, 1.0, "sun", (.18, .5), .9), ("w:swim.", "3", .8, .16, 1.0, "sun", (.18, .78), .9)]),
    S("zoo_eve", say="Tap your nose, point to the sea, and flap your arms!", part=4, q=True, tag="all three moves", pause=1.6,
      fx=[("hop", "w:Tap", "milo"), ("hop", "w:point", "milo"), ("hop", "w:flap", "milo")],
      words=[("w:flap", "FLAP!", .82, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 940)),
    S("nightsea", (1060, 640, 1700), "Thank you, Tula! Swim happy, little sea turtles!", part=4, tag="goodbye Tula", pcam=(1000, 600, 1700), cam2=(1060, 620, 1780),
      fx=[*PADDLE(0.1, 8), NOD("w:Thank", "tur"), ("face", 0.02, "tur", "happy"), *[p_ for b in ("b1", "b2", "b3") for p_ in PADDLE(0.1, 6, b)]],
      words=[("w:happy,", "SWIM HAPPY!", .5, .18, .9, "sun", (.5, .3), .8)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, part=4, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .16, .66, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *intro_shots(),      # the main intro again as the last shots (owner, Nov 20 4:50 PM: at the beginning and at the end of every new long video)
]
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

SHORTS = [
    {"id": "zc_ep29_short1", "title": "How Does a Baby Sea Turtle Hatch?", "band": ("HOW DOES IT", "HATCH?"), "thumb_text": "CRACK!", "part": 1,
     "extra_first": [S("tbeach", NESTC, "How does a baby sea turtle get out of its egg?", part=1, q=True, tag="hook: how does it hatch?", pcam=NESTP, pcam2=W(NESTP, 1.06), cam2=W(NESTC, 1.08),
                       hide=["b2", "b3", "b4"], move={"b1": IN_NEST["b1"]}, props=[NF()], fx=[WIGGLE(0.2, 4), RISE("w:baby", "b1", -270)],
                       words=[("w:egg?", "?", .82, .2, 1.8, "sun", (.75, .3), 1.5)])]},
    {"id": "zc_ep29_short2", "title": "Which Way Is the Sea for a Baby Turtle?", "band": ("WHICH WAY IS", "THE SEA?"), "thumb_text": "SHINY!", "part": 2,
     "extra_first": [S("tbeach", W(CR, 1.02), "Little sea turtles on the sand at night. Which way is the sea?", part=2, q=True, tag="hook: which way?", pcam=W(CRP, 1.02), pcam2=W(CRP, 1.08), cam2=W(CR, 1.08),
                       move=dict(ON_SAND), props=[MP()], fx=[*[p_ for b in BABIES for p_ in PADDLE(0.2, 3, b)]], words=[("w:sea?", "?", .82, .2, 1.8, "sun", (.75, .3), 1.5)])]},
    {"id": "zc_ep29_short3", "title": "What Do Baby Sea Turtles Do in the Water?", "band": ("WHAT DO THEY DO", "IN WATER?"), "thumb_text": "SPLASH!", "part": 3,
     "extra_first": [S("tbeach", W(EDGE, 1.02), "Baby sea turtles reach the waves. What happens next?", part=3, q=True, tag="hook: what next?", pcam=W(EDGEP, 1.02), pcam2=W(EDGEP, 1.08), cam2=W(EDGE, 1.08),
                       move=dict(NEAR_SEA), props=[MP()], fx=[*[c for b in ("b1", "b2", "b3") for c in CRAWL(0.2, b, 60, 1.6)]], words=[("w:next?", "?", .82, .2, 1.8, "sun", (.75, .3), 1.5)])]},
]

def HATCHED(q):   # the thumbnail's egg as in the "crack" shot: the bottom half of the shell with the baby's head out of it (no top, no whole egg)
    s = A.hatch_egg(q)
    for part, op in (("-head", "1"), ("-e-whole", "0"), ("-e-bot", "1")):
        s = s.replace(f'id="{q}{part}" opacity="0"', f'id="{q}{part}" opacity="{op}"').replace(f'<g id="{q}{part}">', f'<g id="{q}{part}" opacity="{op}">')
    return s


# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep29": {"place": "tbeach", "cam": (1230, 700, 1050), "actors": [("turtle_baby", 1120, 1000, .75, False, "")], "props": [(A.moonpath, 0, 0, 1.0)],
                "words": [("GO, GO!", 520, 190, 170, "sun")]},
    "zc_ep29_short1": {"place": "paper", "cam": (960, 760, 1000), "props": [(HATCHED, 900, 1000, 1.15)],
                       "words": [("CRACK!", 540, 1620, 190, "sun")]},
    "zc_ep29_short2": {"place": "tbeach", "cam": (1340, 720, 1100), "actors": [("turtle_baby", 1250, 1000, .7, False, "")], "props": [(A.moonpath, 0, 0, 1.0)],
                       "words": [("SHINY!", 540, 1620, 190, "sun")]},
    "zc_ep29_short3": {"place": "nightsea", "cam": (900, 600, 1100), "actors": [("turtle_baby", 860, 650, .8, False, "")], "words": [("SPLASH!", 540, 1620, 190, "sun")]},
}
