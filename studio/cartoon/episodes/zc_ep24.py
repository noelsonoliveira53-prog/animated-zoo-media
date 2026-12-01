"""zc_ep24: "Can Sheep See Behind Them?" - Farm week, fact lesson (2D, docs/CARTOON_RUN.md "A fact lesson and its three Shorts", "VIRAL
PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE"), with the 3D music-and-sync process ("beat"). Cold open on the promise: Milo tiptoes up
behind Clover, "Can sheep see behind them?", and the first answer-sign question inside the first 15 s ("Did she see us? Yes, or no?").
Milo says his name after the hook; the main intro right after the hook and again as the last shots; Milo's like-and-subscribe goodbye right before
the closing intro. Three parts ("Clover's three seeing secrets"), each cut whole into one Short:
1. eyes on the sides: Clover has one eye on each side of her head; so she can see almost all the way around without turning her head, even behind
   her; there is a tiny spot right behind her that she cannot see,
2. the pupil: the dark part in the middle of the eye is the pupil; a sheep's pupil is a wide, flat rectangle; the wide pupil helps her see wide,
3. head down: when Clover puts her head down to eat, her eyes turn so the pupils stay flat with the ground; so even with her head down, she can
   see all around.
Quiz, recap, goodbye to Clover (no "Bye-bye"), the like-and-subscribe line, the intro.

FACTS, read at the source on Dec 1 2026, about 1:30-1:40 PM ET (pages read by the session's page reader; quotes are exact, each under 125 characters):
 [S101] sheep101.info "Sheep Senses" (sheep101.info/senses.html, read):
   "They have excellent peripheral vision and can see behind themselves without turning their heads."
   (also read, not said: "they have poor depth perception"; colour vision "not as well-developed")
 [SPCA] BC SPCA, "10 fun facts about sheep" (spca.bc.ca/news/facts-about-sheep, read): "Sheep have rectangular pupils"
   "Rectangular pupils allow for a wide field of vision, around 270 to 320 degrees."
   "sheep can see almost everything around them, except for what's directly behind them"
   "this helps sheep stay aware of their surroundings and watch for predators"   "even when their head is down grazing"
 [UCB] University of California, Berkeley news release "Pupil shape linked to animals' ecological niche" (EurekAlert, Aug 7 2015, read):
   "corresponded to grazing prey animals such as sheep, deer and horses" (horizontally elongated pupils)
   "plant-eating prey species with eyes on the sides of their heads"   "When stretched horizontally, the pupils are aligned with the ground"
   "the horizontal pupils expanded the effective field of view"
   "when goats, antelope and other grazing prey animals put their head down to eat, their eyes rotated to maintain the pupils' horizontal
   alignment with the ground" (Banks)   "found this same pattern when observing sheep and horses at nearby farms."
 Not readable today (nothing taken from them): Wikipedia "Sheep" (permission timeout); news.berkeley.edu (redirect not followed; the same release
 was read on EurekAlert).
 Said as: Clover has one eye on each side of her head [UCB "eyes on the sides of their heads", sheep named among those grazing animals; and the rig
 shows it]; she can see almost all the way around without turning her head, even behind her [S101; SPCA "almost everything around them"]; a tiny
 spot right behind her she cannot see [SPCA "except for what's directly behind them"]; the dark middle of the eye is the pupil (word only); a
 sheep's pupil is a wide, flat rectangle [SPCA "rectangular pupils", UCB "horizontally elongated", "stretched horizontally"]; the wide pupil helps
 her see wide [SPCA "allow for a wide field of vision", UCB "expanded the effective field of view"]; sheep can watch what is all around them [SPCA
 "stay aware of their surroundings"]; when she puts her head down to eat, her eyes turn so the pupils stay flat with the ground [UCB, sheep
 observed]; even with her head down she can see all around [SPCA "even when their head is down grazing"; UCB].
 Read but NOT said: degrees as a number; predators (kid safety: no fear); depth perception; colour vision; "50 degrees" of eye turning.
 Kid safety: copy-me moves are looking to the side without turning the head, turning around slowly, drawing a rectangle in the air, stretching
 arms out wide, nodding the head down and up, looking up and down. Nobody is hurt, lost, crying or trapped; Milo's tiptoe is a friendly hello.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit
import art_za_ep16 as A16     # lamb / sheep kinds (Clover, Mama, Woolly, Daisy), meadow, meadow_gold, barn, tuft
import art_zc_ep24 as A       # seemap, eye, headdown
from kit import Kit, S, prop, W
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE

EP = {"id": "zc_ep24", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "title": "Can Sheep See Behind Them?", "thumb_text": "LOOK BACK!", "series": "Animal Facts with Milo",
      "description": ("Can sheep see behind them? Find Clover the lamb's three seeing secrets with Milo the bluebird! A gentle farm animal lesson for "
                      "ages 2-6 with questions to answer, corners to count, moves to copy and a quiz at the end.\n"
                      "Kids learn that sheep have eyes on the sides of their heads, so they can see almost all the way around without turning, except "
                      "a tiny spot right behind them; that a sheep's pupil is a wide, flat rectangle that helps it see wide; and that when a sheep puts "
                      "its head down to eat, its eyes turn so the pupils stay flat with the ground.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nsheep101.info (Sheep Senses); BC SPCA (10 fun facts about sheep); University of California, Berkeley "
                      "(Pupil shape linked to animals' ecological niche, 2015)."),
      "tags": ["can sheep see behind them", "sheep eyes", "sheep pupils", "rectangle pupils", "sheep facts for kids", "how animals see",
               "farm animals for kids", "animal facts for kids", "learning videos for toddlers", "preschool", "Milo the bluebird", "The Animated Zoo"]}

CL = lambda x, y, s=.52, f=False: ("clover", "lamb", x, y, s, f)
MA = lambda x, y, s=.74, f=False: ("mama", "sheep_mama", x, y, s, f)
WO = lambda x, y, s=.6, f=False: ("woolly", "sheep_woolly", x, y, s, f)
DA = lambda x, y, s=.6, f=False: ("daisy", "sheep_daisy", x, y, s, f)
MI = lambda x, y, s=.6: ("milo", "milo", x, y, s, False, True)
STAGES = {
    "meadow": [CL(270, 945), WO(660, 925), DA(1060, 940, f=True), MA(1520, 935, f=True)],     # the flock: nobody inside another (zc_ep21's places)
    "farm": [CL(520, 935), MA(1010, 935, f=True), MI(300, 500)],
    "barn": [CL(820, 940, .46), MA(1240, 935, f=True)],
    "meadow_gold": [CL(500, 945), MA(1420, 935, f=True)],
    "zoo": [("milo", "milo", 960, 940, 1.1)],
    "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))


def PULSE(at, sel, k=1.2, n=1, o="50% 50%"): return ("to", at, sel, {"scale": k, "transformOrigin": o, "duration": .2, "yoyo": True, "repeat": 2 * n - 1}, "a picture pulses")
def SHOW(at, sel, what="it shows"): return ("to", at, sel, {"opacity": 1, "duration": .25}, what)
def CHEW(at, who="clover", n=3):
    return ("to", at, f"#{{p}}{who}-jaw", {"opacity": 1, "duration": .13, "yoyo": True, "repeat": 2 * n - 1, "repeatDelay": .12}, f"{who} chews")
def BOB(at, who="clover", n=3):
    return ("to", at, f"#{{p}}{who}-neck", {"rotation": 4, "svgOrigin": "150 -290", "duration": .25, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{who}'s head bobs")
def DIP(at, who="clover", n=2):       # the head dips to the grass: eating
    return ("to", at, f"#{{p}}{who}-neck", {"rotation": 22, "svgOrigin": "150 -290", "duration": .35, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{who} nibbles")
def MUNCH(at, who="clover", n=3): return [CHEW(at, who, n), BOB(at, who, n)]
def DOWN(at, d=.8, nm="hd"):          # the board's head goes down; its pupil turns the other way and stays flat
    return [("to", at, f"#{{p}}{nm}-head", {"rotation": 38, "svgOrigin": "-120 40", "duration": d, "ease": "sine.inOut"}, "her head goes down"),
            ("to", at, f"#{{p}}{nm}-pup", {"rotation": -38, "svgOrigin": "40 -100", "duration": d, "ease": "sine.inOut"}, "the eye turns, the pupil stays flat")]
def UP(at, d=.8, nm="hd"):
    return [("to", at, f"#{{p}}{nm}-head", {"rotation": 0, "svgOrigin": "-120 40", "duration": d, "ease": "sine.inOut"}, "her head comes up"),
            ("to", at, f"#{{p}}{nm}-pup", {"rotation": 0, "svgOrigin": "40 -100", "duration": d, "ease": "sine.inOut"}, "the pupil stays flat")]
def ISDOWN(nm="hd"):                  # the head is already down when the shot opens
    return [("to", 0.0, f"#{{p}}{nm}-head", {"rotation": 38, "svgOrigin": "-120 40", "duration": .01}, "her head is down"),
            ("to", 0.0, f"#{{p}}{nm}-pup", {"rotation": -38, "svgOrigin": "40 -100", "duration": .01}, "the pupil is flat")]
def WIDEN(at, sel="#{p}ey-pup"): return ("to", at, sel, {"scaleX": 1.15, "transformOrigin": "50% 50%", "duration": .3, "yoyo": True, "repeat": 1}, "the pupil stretches wide")
def FANGROW(at, nm="sm"): return ("fromto", at, f"#{{p}}{nm}-fan", {"scale": .05, "svgOrigin": "0 0"}, {"scale": 1, "svgOrigin": "0 0", "duration": 1.4, "ease": "power2.out"}, "the seeing fan grows all around her")


# ------------------------------------------------------------------ cameras (zc_ep23's, same places and stages)
CW = C("meadow", "clover", "head", 880, 120, 10); CWP = V("meadow", "clover", "head", 1400, 0, 60)
FL = (920, 640, 1900)
FL4P = WV("meadow", ["clover", "woolly", "daisy", "mama"], floor=.72, top=.46, pad=.03)
CWD = (620, 700, 1240); CWDP = WV("meadow", ["clover", "woolly"], floor=.64, top=.4, pad=.08)
WDP = WV("meadow", ["woolly", "daisy"], floor=.68, top=.44, pad=.15)
FT = (790, 720, 1160); FTP = WV("farm", ["clover", "mama"], floor=.72, top=.46, pad=.16)
FTPC = WV("farm", ["clover", "mama"], floor=.66, top=.42, pad=.05)
FC = C("farm", "clover", "head", 760, 110, 10); FCP = V("farm", "clover", "head", 1150, 0, 60)
FM = C("farm", "mama", "head", 820, -110, 20); FMP = (975, V("farm", "mama", "head", 1200, 0, 60)[1], 1200)
BN = (1030, 700, 1100); BNP = WV("barn", ["clover", "mama"], floor=.72, top=.46, pad=.12)
BC = C("barn", "clover", "head", 700, 90, 20); BCP = V("barn", "clover", "head", 1100, -60, 60)
HK = (640, 610, 1240); HKP = WV("farm", ["clover", "milo"], floor=.72, top=.42, pad=.1)        # the hook: Milo up behind Clover

TUFT = lambda: prop("tf", A16.tuft, 440, 952, .9)
SEE = lambda: prop("sm", A.seemap, 960, 600, 1.0, p=(960, 820, .85))
EYE = lambda: prop("ey", A.eye, 960, 650, 1.2, p=(960, 800, .95))
HEAD = lambda: prop("hd", A.headdown, 1000, 590, 1.1, p=(990, 830, .95))
RECAP = lambda: [prop("rm", A.seemap, 380, 660, .75, p=(960, 470, .5)), prop("re", A.eye, 980, 660, .7, p=(960, 720, .42)),
                 prop("rh", A.headdown, 1570, 660, .65, p=(975, 930, .42))]
SEEC = (960, 580, 1500); SEECP = (960, 760, 1500)           # the see-map board
EYEC = (960, 620, 1400); EYECP = (960, 740, 1300)            # the eye board
HDC = (980, 620, 1560); HDCP = (990, 760, 1450)              # the head-down board
Q16 = lambda c: (c[0], c[1] - 10, round(c[2] * 1.12))       # question views on a board: a little wider, room for the signs on top

SHOTS = [
    # ---------------------------------------------------------------- HOOK (cold open on the promise: Milo tiptoes up behind Clover)
    S("farm", HK, "Can sheep see behind them? Let's tiptoe behind Clover, very quietly.", q=True, tag="hook: tiptoe", hide=["mama"], pcam=HKP, cam2=W(HK, .95),
      fx=[("fly", "w:tiptoe", "milo", 360, 560, 1.4), *MUNCH(0.3, n=3)],
      words=[("e:them?", "?", .88, .22, 1.8, "sun", (.75, .3), 1.2), ("w:quietly.", "TIPTOE!", .6, .2, 1.0, "sun", (.5, .35), .8)]),
    S("farm", FC, "Clover looks, and says baa! Did she see us? Yes, or no?", q=True, tag="hook: did she see us?", pause=3.2, hide=["mama", "milo"], pcam=FCP, pcam2=W(FCP, 1.04), cam2=W(FC, 1.05),
      fx=[("face", "w:looks,", "clover", "wow"), ("nod", "w:baa!", "clover"), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("farm", say="Yes! I'm Milo the bluebird. Let's find out how Clover saw us!", q=True, tag="hook: Milo", hide=["clover", "mama"], fx=[("hop", "w:Yes!", "milo")],
      words=[("w:Yes!", "YES!", .8, .45, 1.0, "sun", (.5, .33), .9)], **dict(cam=C("farm", "milo", "body", 900), pcam=V("farm", "milo", "body", 1100, 0, -90))),
    *intro_shots(),
    S("farm", W(FT, 1.08), "Clover has three seeing secrets. Let's find them, one by one!", q=True, tag="three secrets", trans="iris", hide=["milo"], pcam=W(FTP, 1.06), cam2=W(FT, 1.16),
      fx=[("nod", "w:three", "clover"), ("nod", "w:one:1", "mama")],
      words=[("w:three", "1", .25, .2, 1.1, "sun", (.3, .3), 1.0), ("w:secrets.", "2", .5, .2, 1.1, "sun", (.5, .35), 1.0), ("w:one:1", "3", .75, .2, 1.1, "sun", (.7, .3), 1.0)]),
    # ---------------------------------------------------------------- PART 1: eyes on the sides, seeing almost all around
    S("meadow", CW, "Seeing secret number one! Look at Clover's eyes. Where are they?", part=1, q=True, tag="secret 1", hide=["woolly", "daisy", "mama"], pcam=CWP, pcam2=W(CWP, .92), cam2=W(CW, 1.05),
      fx=[("face", 0.02, "clover", "happy"), ("nod", "w:eyes.", "clover")], words=[("w:one!", "1", .72, .2, 1.4, "sun", (.3, .3), 1.2), ("e:they?", "?", .86, .4, 1.8, "sun", (.75, .32), 1.2)]),
    S("meadow", W(CW, 1.25), "Hmm. Are her eyes on the front of her face, or on the sides of her head?", part=1, q=True, tag="question 1a", pause=3.2, hide=["woolly", "daisy", "mama"], pcam=W(CWP, 1.1), pcam2=W(CWP, 1.0), cam2=W(CW, 1.15),
      fx=[("signs", "w:front", ["FRONT", "SIDES"], 1, "wait:2.0")]),
    S("paper", SEEC, "On the sides! Clover has one eye on each side of her head.", part=1, tag="board: eyes on the sides", pcam=SEECP, cam2=W(SEEC, 1.04),
      props=[SEE()], fx=[PULSE("w:sides!", "#{p}sm-eyes", 1.08, 1, "140px 0px"), PULSE("w:each", "#{p}sm-eyes", 1.08, 2, "140px 0px")],
      words=[("w:sides!", "SIDES!", .5, .12, 1.0, "sun", (.5, .32), .85)]),
    S("paper", SEEC, "So she can see almost all the way around, without turning her head!", part=1, tag="board: all the way around", pcam=SEECP, cam2=W(SEEC, 1.04),
      props=[SEE()], fx=[FANGROW("w:see")], words=[("w:around,", "ALL AROUND!", .5, .12, .85, "sun", (.5, .32), .7)]),
    S("paper", SEEC, "She can even see this little bird, behind her. Wow!", part=1, tag="board: the bird behind", pcam=SEECP, cam2=W(SEEC, 1.04),
      props=[SEE()], fx=[PULSE("w:bird,", "#{p}sm-bird", 1.25, 2), PULSE("w:Wow!", "#{p}sm-bird", 1.2, 1)], words=[("w:Wow!", "WOW!", .5, .12, 1.1, "sun", (.5, .32), .9)]),
    S("zoo", say="Can you look to the side, without turning your head? Try it!", part=1, q=True, tag="look to the side", pause=3.0, fx=[("hop", "w:side,", "milo"), ("hop", "w:Try", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Try", "TRY IT!", .82, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo", 940)),
    S("meadow", (880, 740, 1150), "Woolly and Daisy have eyes on the sides of their heads, too.", part=1, tag="the flock's eyes", hide=["clover", "mama"], pcam=WDP, cam2=(880, 740, 1080),
      fx=[("nod", "w:Woolly", "woolly"), ("nod", "w:Daisy", "daisy")], words=[("w:too.", "TOO!", .5, .14, 1.1, "sun", (.5, .33), .9)]),
    S("paper", Q16(SEEC), "Hmm. Is there a tiny spot, that she cannot see? Yes, or no?", part=1, q=True, tag="question 1b", pause=3.2, pcam=Q16(SEECP), pcam2=W(Q16(SEECP), 1.04), cam2=W(Q16(SEEC), 1.04),
      props=[SEE()], fx=[("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("paper", SEEC, "Yes! Right behind her, there is a tiny spot she cannot see.", part=1, tag="board: the tiny spot", pcam=SEECP, cam2=W(SEEC, 1.04),
      props=[SEE()], fx=[PULSE("w:behind", "#{p}sm-gap", 1.08, 2, "0px 0px"), PULSE("w:tiny", "#{p}sm-gap", 1.08, 1, "0px 0px")],
      words=[("w:tiny", "TINY SPOT!", .5, .12, .9, "sun", (.5, .32), .75)]),
    S("barn", W(BN, 1.06), "Hmm. Does Clover see almost all the way around, or only in front?", part=1, q=True, tag="question 1c", pause=3.2, pcam=W(BNP, 1.06), pcam2=W(BNP, 1.0), cam2=W(BN, 1.0),
      fx=[("signs", "w:almost", ["AROUND", "FRONT"], 0, "wait:2.0")]),
    S("barn", BC, "Almost all the way around! Sheep see so much, without turning their heads.", part=1, tag="almost all around", hide=["mama"], pcam=BCP, cam2=W(BC, 1.06),
      fx=[("face", 0.02, "clover", "happy"), ("nod", "w:much,", "clover")], words=[("w:around!", "AROUND!", .74, .22, 1.1, "sun", (.5, .35), .9)]),
    S("zoo_eve", say="Turn around slowly, and look all around you!", part=1, q=True, tag="turn around slowly", pause=2.8, fx=[("hop", "w:Turn", "milo"), ("hop", "w:you!", "milo")],
      words=[("w:slowly,", "SLOWLY!", .8, .3, .9, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    S("meadow", W(CW, 1.04), "Say it with me. Sheep see almost all around!", part=1, q=True, tag="say it: all around", hide=["woolly", "daisy", "mama"], pcam=W(CWP, 1.04), cam2=W(CW, 1.1),
      fx=[("nod", "w:around!", "clover")], words=[("w:Say", "SAY IT!", .72, .22, 1.1, "sun", (.5, .35), .9)]),
    S("farm", W(FT, 1.04), "Quick check! Are Clover's eyes on the sides of her head? Yes, or no?", part=1, q=True, tag="question 1d", pause=3.2, hide=["milo"], pcam=W(FTP, 1.1), pcam2=W(FTP, 1.02), cam2=W(FT, .98),
      fx=[("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("farm", FC, "Yes! On the sides. Great job, friends!", part=1, tag="great job 1", hide=["milo", "mama"], pcam=FCP, cam2=W(FC, 1.06),
      fx=[("face", 0.02, "clover", "happy"), ("hop", "w:Great", "clover")], words=[("w:Great", "GREAT!", .74, .22, 1.2, "sun", (.5, .35), 1.0)]),
    # ---------------------------------------------------------------- PART 2: the wide, flat pupil
    S("farm", FT, "Seeing secret number two! Let's look very close, at Clover's eye.", part=2, q=True, tag="secret 2", trans="iris", hide=["milo"], pcam=FTP, pcam2=W(FTP, 1.04), cam2=W(FT, .95),
      fx=[("nod", "w:close,", "clover")], words=[("w:two!", "2", .2, .2, 1.4, "sun", (.3, .3), 1.2), ("w:eye.", "?", .86, .2, 1.8, "sun", (.75, .32), 1.2)]),
    S("paper_blue", EYEC, "This dark part in the middle is called the pupil. Pupil!", part=2, q=True, tag="board: the pupil", pcam=EYECP, cam2=W(EYEC, 1.04),
      props=[EYE()], fx=[PULSE("w:dark", "#{p}ey-pup", 1.1, 1), PULSE("w:Pupil!:2", "#{p}ey-pup", 1.12, 2)], words=[("w:pupil.:1", "PUPIL!", .5, .1, 1.1, "sun", (.5, .31), .9)]),
    S("paper_blue", Q16(EYEC), "Hmm. Is Clover's pupil round, or a wide, flat rectangle?", part=2, q=True, tag="question 2a", pause=3.2, pcam=Q16(EYECP), pcam2=W(Q16(EYECP), 1.04), cam2=W(Q16(EYEC), 1.04),
      props=[EYE()], fx=[("signs", "w:round,", ["ROUND", "FLAT"], 1, "wait:2.0")]),
    S("paper_blue", EYEC, "A wide, flat rectangle! Sheep have rectangle pupils.", part=2, tag="board: a rectangle", pcam=EYECP, cam2=W(EYEC, 1.04),
      props=[EYE()], fx=[WIDEN("w:wide,"), PULSE("w:rectangle:2", "#{p}ey-pup", 1.1, 2)], words=[("w:rectangle!:1", "RECTANGLE!", .5, .1, .9, "sun", (.5, .31), .7)]),
    S("paper_blue", EYEC, "Clover's pupil is wide, from side to side. Wide!", part=2, tag="board: side to side", pcam=EYECP, cam2=W(EYEC, 1.04),
      props=[EYE()], fx=[WIDEN("w:side:1"), WIDEN("w:Wide!")], words=[("w:Wide!", "WIDE!", .5, .1, 1.1, "sun", (.5, .31), .9)]),
    S("paper_blue", EYEC, "Let's count its corners! One, two, three, four!", part=2, q=True, tag="count the corners", pcam=EYECP, cam2=W(EYEC, 1.04),
      props=[EYE()], fx=[SHOW("w:One,", "#{p}ey-k1", "corner 1"), SHOW("w:two,", "#{p}ey-k2", "corner 2"), SHOW("w:three,", "#{p}ey-k3", "corner 3"), SHOW("w:four!", "#{p}ey-k4", "corner 4"),
                         PULSE("w:One,", "#{p}ey-k1", 1.3, 1), PULSE("w:two,", "#{p}ey-k2", 1.3, 1), PULSE("w:three,", "#{p}ey-k3", 1.3, 1), PULSE("w:four!", "#{p}ey-k4", 1.3, 1)],
      words=[("w:One,", "1", .2, .14, 1.0, "sun", (.2, .3), .9), ("w:two,", "2", .4, .14, 1.0, "sun", (.4, .3), .9), ("w:three,", "3", .6, .14, 1.0, "sun", (.6, .3), .9),
             ("w:four!", "4", .8, .14, 1.0, "sun", (.8, .3), .9)]),
    S("zoo", say="Draw a rectangle in the air, with your finger!", part=2, q=True, tag="draw a rectangle", pause=3.0, fx=[("hop", "w:Draw", "milo"), ("hop", "w:finger!", "milo")],
      words=[("w:rectangle", "DRAW IT!", .82, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo", 1300)),
    S("paper", SEEC, "The wide pupil helps Clover see wide, all around her.", part=2, tag="board: see wide", pcam=SEECP, cam2=W(SEEC, 1.04),
      props=[SEE()], fx=[PULSE("w:wide:2", "#{p}sm-fan", 1.04, 2, "0px 0px")], words=[("w:wide:2", "WIDE!", .5, .12, 1.1, "sun", (.5, .32), .9)]),
    S("meadow", FL, "So sheep can watch what is all around them. Look, look!", part=2, tag="the flock watches", pcam=FL4P, cam2=W(FL, .94),
      fx=[("nod", "w:sheep", "woolly"), ("nod", "w:watch", "daisy"), ("nod", "w:around", "mama"), ("nod", "w:Look,:1", "clover")],
      words=[("w:Look,:1", "LOOK!", .5, .14, 1.0, "sun", (.5, .33), .85)]),
    S("meadow", (880, 740, 1150), "Woolly and Daisy have rectangle pupils, too. Look!", part=2, tag="the flock's pupils", hide=["clover", "mama"], pcam=WDP, cam2=(880, 740, 1080),
      fx=[("nod", "w:Woolly", "woolly"), ("nod", "w:Daisy", "daisy"), ("nod", "w:Look!", "woolly")], words=[("w:Look!", "LOOK!", .5, .14, 1.1, "sun", (.5, .33), .9)]),
    S("barn", W(BN, 1.06), "Hmm. Does a wide pupil help Clover see wide? Yes, or no?", part=2, q=True, tag="question 2b", pause=3.2, pcam=W(BNP, 1.06), pcam2=W(BNP, 1.0), cam2=W(BN, 1.0),
      fx=[("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("barn", BC, "Yes! A wide pupil helps her see wide.", part=2, tag="it helps", hide=["mama"], pcam=BCP, cam2=W(BC, 1.06),
      fx=[("face", 0.02, "clover", "happy"), ("hop", "w:Yes!", "clover")], words=[("w:Yes!", "YES!", .74, .22, 1.2, "sun", (.5, .35), 1.0)]),
    S("zoo_eve", say="Stretch your arms out wide, like a wide pupil!", part=2, q=True, tag="arms out wide", pause=2.8, fx=[("hop", "w:Stretch", "milo"), ("hop", "w:pupil!", "milo")],
      words=[("w:wide,:1", "WIDE!", .82, .3, 1.1, "sun", (.5, .33), .9)], **MILO("zoo_eve", 1300)),
    S("farm", FM, "Mama has wide, flat pupils, too.", part=2, tag="Mama's pupils", hide=["milo", "clover"], pcam=FMP, pcam2=W(FMP, 1.04), cam2=W(FM, 1.06),
      fx=[("nod", "w:Mama", "mama"), ("nod", "w:too.", "mama")], words=[("w:too.", "TOO!", .28, .22, 1.2, "sun", (.5, .35), 1.0)]),
    S("farm", W(FT, .9), "Say it with me. Sheep have rectangle pupils!", part=2, q=True, tag="say it: rectangle", hide=["milo"], pcam=FTPC, pcam2=W(FTPC, 1.05), cam2=W(FT, .96),
      fx=[("nod", "w:rectangle", "mama"), ("nod", "w:pupils!", "clover")], words=[("w:Say", "SAY IT!", .2, .2, 1.1, "sun", (.5, .35), .9)]),
    S("paper_blue", Q16(EYEC), "Quick check! Is a sheep's pupil a rectangle? Yes, or no?", part=2, q=True, tag="question 2c", pause=3.2, pcam=Q16(EYECP), pcam2=W(Q16(EYECP), 1.04), cam2=W(Q16(EYEC), 1.04),
      props=[EYE()], fx=[("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("farm", FC, "Yes! A rectangle. Super!", part=2, tag="super", hide=["milo", "mama"], pcam=FCP, cam2=W(FC, 1.06), fx=[("face", 0.02, "clover", "happy"), ("hop", "w:Super!", "clover")],
      words=[("w:Super!", "SUPER!", .74, .22, 1.3, "sun", (.5, .35), 1.0)]),
    # ---------------------------------------------------------------- PART 3: head down, pupils stay flat
    S("meadow", CW, "Seeing secret number three! What happens to her eyes, when Clover eats?", part=3, q=True, tag="secret 3", trans="iris", hide=["woolly", "daisy", "mama"], pcam=CWP, pcam2=W(CWP, .92), cam2=W(CW, .94),
      fx=[("face", 0.02, "clover", "happy"), DIP("w:eats?", n=1)], words=[("w:three!", "3", .72, .2, 1.4, "sun", (.3, .3), 1.2), ("e:eats?", "?", .86, .4, 1.8, "sun", (.75, .32), 1.2)]),
    S("meadow", CWD, "Nibble, nibble! Clover puts her head down, to eat the grass.", part=3, tag="head down to eat", hide=["daisy", "mama"], pcam=CWDP, cam2=W(CWD, .94),
      props=[TUFT()], fx=[DIP("w:Nibble,", n=3), CHEW("w:eat", n=2)], words=[("w:down,", "HEAD DOWN!", .7, .2, .9, "sun", (.5, .35), .75)]),
    S("paper", HDC, "Look at her eye, as her head goes down.", part=3, tag="board: head goes down", pcam=HDCP, cam2=W(HDC, 1.04),
      props=[HEAD()], fx=[*DOWN("w:as", 1.0)], words=[("w:Look", "LOOK!", .27, .12, 1.1, "sun", (.5, .31), .9)]),
    S("paper", Q16(HDC), "Hmm. Does her pupil stay flat, or does it tip over?", part=3, q=True, tag="question 3a", pause=3.2, pcam=Q16(HDCP), pcam2=W(Q16(HDCP), 1.04), cam2=W(Q16(HDC), 1.04),
      props=[HEAD()], fx=[*ISDOWN(), ("signs", "w:flat,", ["FLAT", "TIPPED"], 0, "wait:2.0")]),
    S("paper", HDC, "It stays flat! Her eyes turn, so the pupils stay flat with the ground.", part=3, tag="board: it stays flat", pcam=HDCP, cam2=W(HDC, 1.04),
      props=[HEAD()], fx=[*ISDOWN(), SHOW("w:flat!:1", "#{p}hd-line", "a flat line through the pupil"), PULSE("w:turn,", "#{p}hd-pup", 1.15, 2, "40px -100px")],
      words=[("w:flat!:1", "FLAT!", .27, .12, 1.1, "sun", (.5, .31), .9)]),
    S("paper", HDC, "Head up, flat. Head down, still flat!", part=3, tag="board: up and down", pcam=HDCP, cam2=W(HDC, 1.04),
      props=[HEAD()], fx=[SHOW(0.0, "#{p}hd-line", "the flat line"), *DOWN("w:down,", .7)], words=[("w:still", "STILL FLAT!", .3, .12, .9, "sun", (.5, .31), .75)]),
    S("zoo", say="Nod your head, down and up. Down, and up!", part=3, q=True, tag="nod your head", pause=2.6, fx=[("hop", "w:Nod", "milo"), ("hop", "w:Down,:2", "milo")],
      words=[("w:Nod", "NOD!", .82, .3, 1.1, "sun", (.5, .33), .9)], **MILO("zoo", 940)),
    S("meadow", (880, 740, 1150), "Daisy eats grass too. Her pupils stay flat, too.", part=3, tag="Daisy eats", hide=["clover", "mama"], pcam=WDP, cam2=(880, 740, 1080),
      props=[prop("tf2", A16.tuft, 900, 952, .9)], fx=[DIP("w:eats", "daisy", 3), ("nod", "w:pupils", "woolly")], words=[("w:flat,", "FLAT!", .5, .14, 1.1, "sun", (.5, .33), .9)]),
    S("meadow", W(CWD, 1.04), "Hmm. Can Clover look around, while she eats? Yes, or no?", part=3, q=True, tag="question 3b", pause=3.2, hide=["daisy", "mama"], pcam=W(CWDP, 1.04), pcam2=W(CWDP, 1.0), cam2=W(CWD, 1.0),
      props=[TUFT()], fx=[DIP(0.3, n=2), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("meadow", CW, "Yes! Even with her head down, Clover can see all around.", part=3, tag="she sees while she eats", hide=["woolly", "daisy", "mama"], pcam=CWP, cam2=W(CW, 1.04),
      fx=[DIP("w:head", n=2), ("nod", "w:around.", "clover")], words=[("w:Yes!", "YES!", .74, .22, 1.3, "sun", (.5, .35), 1.0)]),
    S("meadow", CWD, "Clover can nibble and watch, at the same time!", part=3, tag="nibble and watch", hide=["daisy", "mama"], pcam=CWDP, cam2=W(CWD, .94),
      props=[TUFT()], fx=[DIP("w:nibble", n=2), ("nod", "w:watch,", "clover")], words=[("w:same", "SAME TIME!", .7, .2, .9, "sun", (.5, .35), .75)]),
    S("zoo_eve", say="Look up, look down, look all around!", part=3, q=True, tag="look up, look down", pause=2.6, fx=[("hop", "w:up,", "milo"), ("hop", "w:around!", "milo")],
      words=[("w:around!", "LOOK!", .82, .3, 1.1, "sun", (.5, .33), .9)], **MILO("zoo_eve", 940)),
    S("farm", FM, "Mama watches, while she munches. Munch, munch!", part=3, tag="Mama munches", hide=["milo", "clover"], pcam=FMP, cam2=W(FM, 1.06),
      fx=[*MUNCH("w:munches.", "mama", 5)], words=[("w:Munch,", "MUNCH!", .28, .22, 1.1, "sun", (.5, .35), .9)]),
    S("meadow", (880, 740, 1150), "Woolly eats too. Nibble, nibble!", part=3, tag="Woolly eats", hide=["clover", "mama"], pcam=WDP, cam2=(880, 740, 1080),
      props=[prop("tf3", A16.tuft, 820, 952, .9)], fx=[DIP("w:eats", "woolly", 3), ("nod", "w:Nibble,", "daisy")], words=[("w:Nibble,", "NIBBLE!", .5, .14, 1.1, "sun", (.5, .33), .9)]),
    S("farm", FT, "Let's count Clover's nibbles! One, two, three, four!", part=3, q=True, tag="count the nibbles", hide=["milo"], pcam=W(FTP, 1.22), cam2=W(FT, .92),
      fx=[DIP("w:One,", n=1), DIP("w:two,", n=1), DIP("w:three,", n=1), DIP("w:four!", n=1)],
      words=[("w:One,", "1", .2, .2, 1.1, "sun", (.2, .3), 1.0), ("w:two,", "2", .4, .2, 1.1, "sun", (.4, .3), 1.0), ("w:three,", "3", .6, .2, 1.1, "sun", (.6, .3), 1.0),
             ("w:four!", "4", .8, .2, 1.1, "sun", (.8, .3), 1.0)]),
    S("meadow", W(CW, 1.04), "Say it with me. Clover's pupils stay flat!", part=3, q=True, tag="say it: flat", hide=["woolly", "daisy", "mama"], pcam=W(CWP, 1.04), cam2=W(CW, 1.1),
      fx=[("nod", "w:flat!", "clover")], words=[("w:Say", "SAY IT!", .72, .22, 1.1, "sun", (.5, .35), .9)]),
    S("barn", W(BN, 1.06), "Quick check! When Clover eats, do her eyes turn to keep the pupils flat? Yes, or no?", part=3, q=True, tag="question 3c", pause=3.2, pcam=W(BNP, 1.12), pcam2=W(BNP, 1.02), cam2=W(BN, .98),
      fx=[("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("barn", BC, "Yes! You remembered!", part=3, tag="you remembered", hide=["mama"], pcam=W(BCP, .9), cam2=W(BC, 1.04),
      fx=[("face", 0.02, "clover", "happy"), ("hop", "w:Yes!", "clover")], words=[("w:Yes!", "YES!", .74, .22, 1.3, "sun", (.5, .35), 1.0)]),
    # ---------------------------------------------------------------- QUIZ
    S("zoo_eve", WIDE, "Three seeing secrets! Now it is quiz time!", part=4, trans="iris", tag="quiz time", cam2=(960, 560, 1860), pcam=(960, 560, 1800),
      words=[("w:quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:quiz", "milo", 2)]),
    S("meadow", W(CW, 1.25), "Where are a sheep's eyes? On the sides of its head, or on its tail?", part=4, q=True, tag="quiz 1", pause=3.2, hide=["woolly", "daisy", "mama"], pcam=W(CWP, 1.1), cam2=W(CW, 1.15),
      fx=[("signs", "w:sides", ["SIDES", "TAIL"], 0, "wait:2.0")]),
    S("paper", SEEC, "On the sides! So it sees almost all around.", part=4, tag="quiz 1: sides", pcam=SEECP, cam2=W(SEEC, 1.04), props=[SEE()],
      fx=[PULSE("w:sides!", "#{p}sm-eyes", 1.08, 2, "140px 0px")], words=[("w:sides!", "SIDES!", .5, .12, 1.1, "sun", (.5, .32), .9)]),
    S("paper_blue", Q16(EYEC), "What shape is a sheep's pupil? A rectangle, or a star?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=Q16(EYECP), cam2=W(Q16(EYEC), 1.04),
      props=[EYE()], fx=[("signs", "w:rectangle,", ["RECTANGLE", "STAR"], 0, "wait:2.0")]),
    S("paper_blue", EYEC, "A rectangle!", part=4, tag="quiz 2: rectangle", pcam=EYECP, cam2=W(EYEC, 1.04), props=[EYE()],
      fx=[WIDEN("w:rectangle!")], words=[("w:rectangle!", "RECTANGLE!", .5, .1, .9, "sun", (.5, .31), .7)]),
    S("paper", Q16(HDC), "When a sheep eats, does its pupil stay flat? Yes, or no?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=Q16(HDCP), cam2=W(Q16(HDC), 1.04),
      props=[HEAD()], fx=[*ISDOWN(), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("paper", HDC, "Yes! It stays flat!", part=4, tag="quiz 3: flat", pcam=HDCP, cam2=W(HDC, 1.04), props=[HEAD()],
      fx=[*ISDOWN(), SHOW("w:flat!", "#{p}hd-line", "the flat line")], words=[("w:flat!", "FLAT!", .27, .12, 1.2, "sun", (.5, .31), 1.0)]),
    # ---------------------------------------------------------------- RECAP + GOODBYE + LIKE AND SUBSCRIBE
    S("paper", (960, 620, 1800), "Sheep have eyes on the sides of their heads, wide, flat pupils, and eyes that turn to keep them flat. You found all three seeing secrets!", part=4, trans="iris", tag="recap",
      pcam=(960, 700, 2000), cam2=(960, 630, 1900), props=RECAP(),
      fx=[PULSE("w:sides", "#{p}rm", 1.1, 1), PULSE("w:pupils,", "#{p}re", 1.1, 1), PULSE("w:turn", "#{p}rh", 1.1, 1)],
      words=[("w:sides", "1", .2, .2, 1.1, "sun", (.25, .3), 1.0), ("w:pupils,", "2", .5, .2, 1.1, "sun", (.5, .35), 1.0), ("w:turn", "3", .8, .2, 1.1, "sun", (.75, .3), 1.0)]),
    S("zoo_eve", say="Look to the side. Stretch out wide. And nod your head!", part=4, q=True, tag="all three moves", pause=1.6,
      fx=[("hop", "w:side.", "milo"), ("hop", "w:Stretch", "milo"), ("hop", "w:nod", "milo")],
      words=[("w:nod", "NOD!", .82, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 940)),
    S("farm", W(FT, 1.04), "Thank you, Clover and Mama! Have a happy day of looking all around!", part=4, tag="goodbye clover", hide=["milo"], pcam=W(FTP, 1.04), cam2=W(FT, 1.1),
      fx=[("nod", "w:Thank", "clover"), ("nod", "w:Mama!", "mama"), ("hop", "w:happy", "clover"), ("nod", "w:looking", "mama")],
      words=[("w:happy", "HAPPY DAY!", .5, .2, 1.0, "sun", (.5, .35), .85)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, part=4, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .78, .18, .72, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *intro_shots(),      # the main intro again as the last shots (owner, Nov 20 4:50 PM: at the beginning and at the end of every new long video)
]
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

SHORTS = [
    {"id": "zc_ep24_short1", "title": "Where Are a Sheep's Eyes?", "band": ("WHERE ARE", "ITS EYES?"), "thumb_text": "ALL AROUND!", "part": 1,
     "extra_first": [S("paper", SEEC, "Where are a sheep's eyes?", part=1, q=True, tag="hook: where are its eyes?", pcam=SEECP, pcam2=W(SEECP, 1.06), cam2=W(SEEC, 1.04),
                       props=[SEE()], fx=[PULSE("w:eyes?", "#{p}sm-eyes", 1.1, 1, "140px 0px")], words=[("e:eyes?", "?", .86, .2, 1.8, "sun", (.8, .36), 1.5)])]},
    {"id": "zc_ep24_short2", "title": "What Shape Is a Sheep's Pupil?", "band": ("WHAT SHAPE", "PUPIL?"), "thumb_text": "RECTANGLE!", "part": 2,
     "extra_first": [S("paper_blue", EYEC, "What shape is a sheep's pupil?", part=2, q=True, tag="hook: what shape?", pcam=EYECP, pcam2=W(EYECP, 1.06), cam2=W(EYEC, 1.04),
                       props=[EYE()], fx=[PULSE("w:pupil?", "#{p}ey-pup", 1.1, 1)], words=[("e:pupil?", "?", .86, .2, 1.8, "sun", (.8, .36), 1.5)])]},
    {"id": "zc_ep24_short3", "title": "What Do Sheep Eyes Do When They Eat?", "band": ("WHEN SHEEP", "EAT?"), "thumb_text": "STAYS FLAT!", "part": 3,
     "extra_first": [S("paper", HDC, "What do sheep eyes do, when they eat?", part=3, q=True, tag="hook: when they eat?", pcam=HDCP, pcam2=W(HDCP, 1.06), cam2=W(HDC, 1.04),
                       props=[HEAD()], fx=[*DOWN("w:eat?", .9)], words=[("e:eat?", "?", .86, .2, 1.8, "sun", (.8, .36), 1.5)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep24": {"place": "farm", "cam": (640, 775, 660), "actors": [("lamb", 520, 935, .52, False, ""), ("milo", 375, 725, .28, False, "")],
                "words": [("LOOK", 1500, 230, 190, "sun"), ("BACK!", 1500, 430, 190, "sun")]},
    "zc_ep24_short1": {"place": "paper", "cam": (960, 700, 1350), "props": [(A.seemap, 960, 600, 1.0)], "words": [("ALL AROUND!", 540, 1600, 170, "sun")]},
    "zc_ep24_short2": {"place": "paper_blue", "cam": (960, 680, 1250), "props": [(A.eye, 960, 640, 1.0)], "words": [("RECTANGLE!", 540, 1600, 180, "sun")]},
    "zc_ep24_short3": {"place": "paper", "cam": (975, 700, 1420), "props": [(A.headdown_low, 1000, 600, 1.0)], "words": [("STAYS FLAT!", 540, 1600, 170, "sun")]},
}
