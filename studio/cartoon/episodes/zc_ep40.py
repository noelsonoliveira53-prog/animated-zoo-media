"""zc_ep40: "How Do Sea Turtles Swim So Far?" - a cartoon fact lesson (2D, Ocean week: Tula the green sea turtle; docs/CARTOON_RUN.md
"VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE", "A fact lesson and its three Shorts"), with the 3D music-and-sync process ("beat").
Cold open on the promise: a big blue sea map with a long dotted way, a little turtle swimming along it: "How do sea turtles swim so far?", answer
signs inside the first 20 s. Milo says his name once after the hook; the main intro right after the hook and again as the last four shots, both
entering on a cut; Milo's like-and-subscribe goodbye right before the closing intro, the goodbye before it without "Bye-bye". Three parts
("Tula's three swimming secrets"), each cut whole into one Short:
1. flippers like wings: the big, strong front flippers push her through the water; she uses them like wings and "flies" through the water;
   her smooth, sleek shell helps her slip through,
2. back flippers steer: the smaller back flippers help her steer, this way and that way; mama sea turtles also dig their nest in the sand with
   their back flippers,
3. a long, long trip: sea turtles travel hundreds and even thousands of miles, some across a whole ocean; they are not super fast, they cruise
   along; many mama turtles swim back to the same beach where they hatched, to lay their eggs.
Quiz with three questions, recap, goodbye, the like-and-subscribe line, the intro. Earlier Ocean-week lessons (zc_ep16 breathing, zc_ep19 food,
zc_ep29 hatchlings) said flippers are shaped like paddles and that sea turtles rest and sleep under the water: not repeated here as facts.

FACTS, read at the source on Dec 11 2026, about 2:20 AM ET (pages read by the session's page reader after a web search returned the URLs; quoted
verbatim, each under 125 characters):
 [RR]   Ranger Rick, "Turtle Tale" (rangerrick.org/ranger_rick/sea-turtles, National Wildlife Federation, loaded fully): "Using its flippers as
   wings, this green sea turtle (above) "flies" gracefully through the water.";  "To swim, sea turtles use their strong, paddle-shaped front
   flippers. Their hind flippers help with steering.";  "They often return to the same beaches where they themselves hatched.";  "Others are
   wanderers that travel hundreds or even thousands of miles every year."
 [SI]   Smithsonian Ocean, Sea Turtles (ocean.si.edu/ocean-life/reptiles/sea-turtles): "The large and strong front flippers act like paddles to
   propel them through the water";  "while the smaller back flippers function as rudders to help them steer.";  "they are used to dig an egg
   chamber in the sand when they come ashore to nest.";  "along with a streamlined shell, makes them more hydrodynamic in the water";  "Sea turtles
   are generally not extremely fast swimmers.";  "Usually, they cruise at around 0.9 to 5.8 mph";  "Female sea turtles migrate thousands of miles,
   sometimes to the same beach where they were born, in order to nest."
 [PBS]  PBS Nature, "Voyage of the Lonely Turtle: Turtle Anatomy" (loaded fully): "A turtle's front flippers propel its body through the water";
   "The rear flippers provide direction and stability to the turtle's movement.";  "They use them to dig out holes when nesting.";  "A sea turtle
   shell is lighter and more streamlined than that of land turtles".
 [NOAA] NOAA Fisheries, "10 tremendous turtle facts": "Sea turtles lay their eggs in a nest they dig in the sand with their rear flippers."
 [SEE]  SEE Turtles, Sea Turtle Migration (loaded fully): "Often these migrations take them hundreds and even thousands of miles."
 [OS]   Oceanic Society, 11 sea turtle facts (loaded fully): "Sometimes sea turtles swim across entire oceans for these migrations";  "navigate
   thousands of miles back to the same beach (or nearby beach) to lay its eggs".
 Said as: the front flippers are big and strong [SI, RR]; they push the turtle through the water [SI, PBS]; she uses them like wings and "flies"
 through the water [RR]; her smooth, sleek shell helps her slip through the water [SI "streamlined", PBS]; the back flippers are smaller [SI]; the
 back flippers help her steer [SI, RR, PBS], this way and that way [PBS "direction"]; mama sea turtles dig a nest in the sand with their back
 flippers, for their eggs [NOAA, SI, PBS]; sea turtles swim far: hundreds and even thousands of miles [SEE, RR]; some swim across a whole ocean
 [OS]; they are not super fast, they cruise along, slow and steady [SI "not extremely fast", "cruise"]; many mama turtles swim back to the beach
 where they hatched, to lay their eggs [SI, RR, OS].
 Read but NOT said: the miles per hour, the 22 mph when frightened (no fear), the 12,774-mile and 10,000-mile records, the figure-8 stroke,
 how turtles find the way (magnetic field, currents: "researchers think"/"may"), loggerheads from Japan, "every 2-3 years". "Slow and steady"
 is the lesson's words for "not extremely fast ... cruise". Tula swimming along a map is the story's picture, not a sourced route; Tula is
 called "she" (a girl, za_ep12, zc_ep16/17/19), and the nest fact is said about mama sea turtles, not about Tula.
 Kid safety: nobody is hurt, lost, scared or stuck; nothing chases anybody; Tula is happy and calm the whole time. Copy-me moves on the spot:
 flap your arms like wings, point this way and that way, swim with your arms slowly. Spelling "color" (IMPROVE Dec 8).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit
import art_za_ep12 as A12     # Tula's PT/BOX, sea places (reef), sea_map, bubbles, speed_lines (read only)
import art_za_ep13            # the "kelp" and "deep" places
import art_zc_ep14 as A14     # turtle_nest (read only)
import art_za_ep16 as A16     # arrow (read only)
from kit import Kit, prop, W
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption band
    (as zc_ep39: no word left of fx .3 above fy .3; words between fy .2 and .78, placed from the LAST camera of a push-in)."""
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
        if isinstance(pc, tuple) and isinstance(pc2, tuple) and pc2 != pc:     # 9:16: place the word for the END camera (stills r2: words left a panning view)
            pf = w[6] if len(w) > 6 else (.5, .34); pk = w[7] if len(w) > 7 else min(w[4] if len(w) > 4 else 1.0, 1.2)
            pw, pw2 = pc[2] * 9 / 16, pc2[2] * 9 / 16
            X = pc2[0] + (pf[0] - .5) * pw2; Y = pc2[1] + (pf[1] - .5) * pc2[2]
            pf = (round(.5 + (X - pc[0]) / pw, 3), round(.5 + (Y - pc[1]) / pc[2], 3))
            while len(w) < 8: w.append({4: 1.0, 5: "", 6: (.5, .34), 7: 1.0}[len(w)])
            w[6], w[7] = pf, pk * pw2 / pw
        out.append(tuple(w))
    return _kit.S(place, cam, say, words=out, **kw)


EP = {"id": "zc_ep40", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "title": "How Do Sea Turtles Swim So Far?", "thumb_text": "FLAP, FLAP!", "series": "Animal Facts with Milo",
      "description": ("How do sea turtles swim so far? Look at the big sea map: Tula the green sea turtle's trip goes all the way across the sea! "
                      "Find out her three swimming secrets with Milo the bluebird: a gentle ocean animal lesson for ages 2-6, with answer signs, "
                      "thinking time, moves to copy and a quiz at the end.\n"
                      "Kids learn that a sea turtle's big, strong front flippers push it through the water like wings, so it seems to fly through "
                      "the sea, and that its smooth shell helps it slip along; that the smaller back flippers help it steer, and that mama sea "
                      "turtles dig a nest in the sand with them; and that sea turtles swim hundreds and even thousands of miles, slow and steady, "
                      "and that many mama turtles swim back to the beach where they hatched, to lay their eggs.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nRanger Rick, National Wildlife Federation (Turtle Tale); Smithsonian Ocean (Sea Turtles); PBS "
                      "Nature (Voyage of the Lonely Turtle: Turtle Anatomy); NOAA Fisheries (10 tremendous turtle facts); SEE Turtles (Sea Turtle "
                      "Migration); Oceanic Society (11 sea turtle facts)."),
      "tags": ["how do sea turtles swim", "sea turtle flippers", "sea turtle migration for kids", "sea turtle facts for kids", "green sea turtle",
               "ocean animals for kids", "animal facts for kids", "learning videos for toddlers", "preschool", "Milo the bluebird", "The Animated Zoo"]}

# ------------------------------------------------------------------ stages
# Tula (art2.turtle, kit.BOX (-260, 350, -360)): at s she reaches 260*s behind her feet point, 350*s in front, 360*s up; she faces right.
STAGES = {
    "kelp": [("tur", "turtle", 900, 780, 1.0)],
    "deep": [("tur", "turtle", 560, 700, .8)],
    "reef": [("tur", "turtle", 760, 720, .9)],
    "zoo": [("milo", "milo", 960, 940, 1.1)], "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    "paper": [], "paper_blue": [], "paper_pink": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))
Q20 = lambda c: W(c, 1.2)                                   # a question's slow pull-out (20%)


def PULSE(at, sel, k=1.2, n=1, o="50% 50%"): return ("to", at, sel, {"scale": k, "transformOrigin": o, "duration": .2, "yoyo": True, "repeat": 2 * n - 1}, "a picture pulses")
def SHOW(at, sel, what="it shows"): return ("to", at, sel, {"opacity": 1, "duration": .25}, what)
def HIDE(at, sel, what="it goes"): return ("to", at, sel, {"opacity": 0, "duration": .3}, what)
def PADDLE(at, n=4, who="tur"):     # a turtle swims: both flippers stroke
    return [("to", at, f"#{{p}}{who}-ff", {"rotation": -26, "svgOrigin": "100 -120", "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{who} paddles"),
            ("to", at, f"#{{p}}{who}-bf", {"rotation": 18, "svgOrigin": "-140 -120", "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "")]
def FLAP(at, n=3, who="tur"):       # the front flipper beats like a wing: a big, slow stroke
    return ("to", at, f"#{{p}}{who}-ff", {"rotation": -48, "svgOrigin": "100 -120", "duration": .4, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{who} flaps her front flipper like a wing")
def STEER(at, n=2, who="tur"):      # the back flipper turns like a rudder
    return ("to", at, f"#{{p}}{who}-bf", {"rotation": 30, "svgOrigin": "-140 -120", "duration": .35, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{who} steers with her back flipper")
def DIG(at, n=3, who="tur"):        # the back flipper scoops (on the nest board)
    return ("to", at, f"#{{p}}{who}-bf", {"rotation": -34, "svgOrigin": "-140 -120", "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{who} digs with her back flipper")
def TILT(at, deg=-10, who="tur", d=.6):     # the whole turtle tilts up (-) or down (+) and back
    return ("to", at, f"#{{p}}{who}", {"rotation": deg, "transformOrigin": "50% 60%", "duration": d, "yoyo": True, "repeat": 1, "ease": "sine.inOut"}, f"{who} turns her nose")
def GLIDE(at, dx=120, d=2.0, dy=0, who="tur"):
    return ("to", at, f"#{{p}}{who}_w", {"x": f"+={dx}", "y": f"+={dy}", "duration": d, "ease": "sine.inOut"}, f"{who} swims along")
def NOD(at, who="tur"): return ("nod", at, who)
def HAPPY(at, who="tur"): return ("face", at, who, "happy")
def MAPGO(at, pts, d=1.2, nm="mp"):      # the little map turtle swims along the dotted way, point by point
    return [("to", at, f"#{{p}}{nm}-t", {"keyframes": [{"x": x, "y": y, "duration": d, "ease": "sine.inOut"} for x, y in pts]}, "the little turtle swims along the map")]


# ------------------------------------------------------------------ props and cameras (16:9: (x, y, width); 9:16: (x, y, height))
KB = C("kelp", "tur", "all", 1300, 80, -60); KBP = WV("kelp", ["tur"], floor=.7, top=.46, pad=.3)       # Tula in the kelp
KQ = C("kelp", "tur", "all", 1500, 80, -110); KQP = WV("kelp", ["tur"], floor=.72, top=.5, pad=.3)     # questions: room for the signs on top
KH = C("kelp", "tur", "head", 800, -40, 10); KHP = V("kelp", "tur", "head", 1400, -160, 40)            # Tula's face
KF = (980, 590, 1100); KFP = WV("kelp", ["tur"], floor=.72, top=.46, pad=.1)                                    # Tula close, whole (stills r1: a flipper close cut her head and shell)
KR = (900, 590, 1100); KRP = WV("kelp", ["tur"], floor=.72, top=.46, pad=.1)                                   # Tula close from the back end, whole
DW = (1100, 560, 1920); DWP = (900, 600, 2300)                                                       # the deep blue: Tula glides across
DGO = (1100, 560, 1800); DGOP = (1150, 600, 2100)
TV = lambda x: WV("deep", ["tur"], stage=[("tur", "turtle", x, 700, .8)], floor=.64, top=.42, pad=.3)     # 9:16 on Tula where she is (stills r1: she swam out of a fixed 9:16 view)
TW = lambda x0, x1: WV("deep", ["tur", "t2"], stage=[("tur", "turtle", x0, 700, .8), ("t2", "turtle", x1, 700, .8)], floor=.64, top=.42, pad=.06)   # 9:16 holding the whole swim (Short 3 render 1: a following camera read as no change, 9.0 s)
RV = lambda x: WV("reef", ["tur"], stage=[("tur", "turtle", x, 720, .9)], floor=.7, top=.46, pad=.3)
RB = C("reef", "tur", "all", 1450, 200, -60); RBP = WV("reef", ["tur"], floor=.7, top=.46, pad=.3)       # the coral garden
RQ = C("reef", "tur", "all", 1600, 200, -110); RQP = WV("reef", ["tur"], floor=.72, top=.5, pad=.3)
BRD = (960, 600, 1800); BRDP = (960, 640, 1900)                                                       # a picture board
MAPC = (960, 560, 1700); MAPP = (960, 600, 1700)                                                      # the sea map, filling the picture
MAP = lambda s=1.0, hid=False, nm="mp", x=960, y=560, px=960, py=600, ps=.62: prop(nm, A12.sea_map, x, y, s, hid, p=(px, py, ps))
MAPWAY = [(-300, 40), (-60, 60), (180, 100), (440, 60)]      # points along the map's dotted way (left bay -> right beach)
MAPHALF = [(-300, 40), (-60, 60)]
MAPEND = [(180, 100), (440, 60)]
ARR = lambda x, y, s=1.0, hid=True, nm="ar", px=None, py=None, ps=None: prop(nm, A16.arrow, x, y, s, hid, p=(px or x, py or y, ps or s))
NEST = lambda: prop("ns", A14.turtle_nest, 1180, 900, .9, p=(960, 1060, .8))
BUB = lambda x, y, s=1.0, nm="bb": prop(nm, A12.bubbles, x, y, s, p=(x, y, s))
# the wings board: Milo flying at the left, Tula swimming at the right
WINGS = [("milo", "milo", 560, 760, .95, False, True), ("tur", "turtle", 1260, 760, .85)]
WINGP = (930, 600, 1500)
# the nest board: a mama turtle on the sand beside her nest
NESTA = [("tur", "turtle", 600, 860, .8)]
NESTC = (920, 640, 1700); NESTP = (860, 720, 1800)


SHOTS = [
    # ---------------------------------------------------------------- HOOK (cold open on the promise: a long trip across the sea map)
    S("paper_blue", MAPC, "How do sea turtles swim so far? Look at Tula's trip! All the way across the sea!", q=True, tag="hook: the long trip",
      pcam=MAPP, cam2=W(MAPC, 1.08), pcam2=W(MAPP, 1.06), props=[MAP()],
      fx=[*MAPGO("w:Look", MAPWAY, 1.0), PULSE("w:sea!", "#{p}mp-way", 1.04, 1)],
      words=[("w:far?", "?", .5, .2, 1.6, "sun", (.5, .3), 1.3)]),
    S("kelp", KQ, "Does Tula swim near, or far, far away? What do you think?", q=True, tag="hook: near or far?", pause=3.2, pcam=KQP, cam2=Q20(KQ), pcam2=W(KQP, 1.08),
      fx=[*PADDLE(0.2, 3), ("signs", "w:near,", ["NEAR", "FAR"], 1, "wait:2.0")]),
    S("zoo_eve", say="Far, far away! I'm Milo the bluebird. Let's find out how!", q=True, tag="hook: Milo", fx=[("hop", "w:Far,", "milo"), ("hop", "w:how!", "milo")],
      words=[("w:how!", "HOW?", .8, .2, 1.0, "sun", (.5, .33), .9)], **MILO("zoo_eve", 900)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # both intros enter on a cut (IMPROVE Dec 7)
    S("kelp", KB, "Meet Tula the green sea turtle! She has three swimming secrets. Let's find them, one by one!", q=True,
      tag="meet Tula", pcam=KBP, cam2=W(KB, .96), pcam2=W(KBP, .97),
      fx=[*PADDLE(0.2, 3), NOD("w:Tula"), HAPPY("w:three"), TILT("w:find", -8)],
      words=[("w:three", "1, 2, 3!", .5, .24, 1.0, "sun", (.5, .3), .9)]),
    # ---------------------------------------------------------------- PART 1: flippers like wings
    S("kelp", KB, "Here is the first secret. Look at Tula's front flippers. They are big and strong!", part=1, q=True, tag="secret 1: front flippers",
      pcam=KBP, cam2=W(KB, .9), pcam2=W(KBP, .9),
      fx=[*PADDLE(0.2, 2), PULSE("w:front", "#{p}tur-ff", 1.15, 2, "20% 10%"), FLAP("w:strong!", 1)],
      words=[("w:strong!", "STRONG!", .5, .24, 1.0, "sun", (.5, .3), .9)]),
    S("kelp", Q20(KQ), "Hmm. How does Tula move her front flippers? Like wings, or like wheels?", part=1, q=True, tag="question 1a: wings or wheels", pause=3.2,
      pcam=KQP, cam2=W(Q20(KQ), 1.1), pcam2=W(KQP, 1.06), fx=[FLAP(0.3, 2), ("signs", "w:wings,", ["WINGS", "WHEELS"], 0, "wait:2.0")]),
    S("kelp", KF, "Like wings! Tula flaps her front flippers, up and down, like wings. Flap, flap!", part=1, tag="like wings", pcam=KFP, cam2=W(KF, .92), pcam2=W(KFP, .94),
      fx=[FLAP("w:flaps", 2), FLAP("w:Flap,", 2), HAPPY(0.05)],
      words=[("w:Flap,", "FLAP!", .8, .2, .9, "sun", (.5, .3), .9)]),
    S("paper", WINGP, "Milo flies in the sky with his wings. And Tula flies through the water, with her flippers!", part=1, tag="board: wings and flippers",
      pcam=(960, 640, 2200), cam2=W(WINGP, 1.04), pcam2=(960, 640, 2280), actors=WINGS,
      fx=[("hop", "w:Milo", "milo"), FLAP("w:Tula", 3)],
      words=[("w:sky", "WINGS!", .3, .24, .9, "sun", (.3, .3), .7), ("w:flippers!", "FLIPPERS!", .72, .24, .9, "sun", (.7, .44), .7)]),
    S("kelp", W(KF, .96), "Let's count Tula's flaps. One, two, three!", part=1, q=True, tag="count the flaps", pcam=KFP, cam2=W(KF, .9), pcam2=W(KFP, .92),
      fx=[FLAP("w:One,", 1), FLAP("w:two,", 1), FLAP("w:three!", 1)],
      words=[("w:One,", "1", .6, .2, .75, "sun", (.3, .3), .7), ("w:two,", "2", .72, .2, .75, "sun", (.5, .3), .7), ("w:three!", "3", .84, .2, .75, "sun", (.7, .3), .7)]),
    S("deep", DW, "Hmm. Do the front flippers push Tula through the water? Yes, or no?", part=1, q=True, tag="question 1b: do they push", pause=3.2,
      pcam=TV(560), cam2=W(DW, 1.08), pcam2=W(TV(560), 1.05), fx=[*PADDLE(0.2, 3), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("deep", DGO, "Yes! Big, strong front flippers push her along. Swoosh! Away she glides!", part=1, tag="they push her along", pcam=TV(560), cam2=W(DGO, .96), pcam2=TV(1260),
      fx=[FLAP("w:push", 2), GLIDE(0.2, 700, 5.2), FLAP("w:Swoosh!", 3), HAPPY("w:glides!")],
      words=[("w:Swoosh!", "SWOOSH!", .5, .24, 1.0, "sun", (.5, .3), .9)]),
    S("kelp", W(KB, 1.06), "Up, up, up she flies, past the tall kelp, and down she goes again. Just like a bird in the sky!", part=1, tag="flying past the kelp",
      pcam=W(KBP, 1.04), cam2=W(KB, .94), pcam2=W(KBP, .94), props=[BUB(1250, 470, .9, "b1")],
      fx=[FLAP(0.2, 2), TILT("w:Up,:1", -14, d=.8), FLAP("w:past", 2), TILT("w:down", 12, d=.8), HAPPY("w:bird")],
      words=[("w:bird", "LIKE A BIRD!", .5, .24, .9, "sun", (.5, .3), .8)]),
    S("zoo", say="Flap your arms, like big strong flippers. Flap, flap, flap!", part=1, q=True, tag="flap like flippers", pause=2.8,
      fx=[("hop", "w:Flap:1", "milo"), ("to", "w:Flap:2", "#{p}milo", {"rotation": 8, "svgOrigin": "0 0", "duration": .2, "yoyo": True, "repeat": 7}, "Milo flaps"), ("hop", "wait:0.6", "milo"), ("hop", "wait:1.6", "milo")],
      words=[("w:Flap:2", "FLAP!", .8, .3, .9, "sun", (.5, .33), .8)], **MILO("zoo", 940)),
    S("kelp", KB, "And look at her shell. It is smooth and sleek, so Tula slips through the water. Swish!", part=1, tag="smooth shell", pcam=KBP, cam2=W(KB, .92), pcam2=W(KBP, .92),
      fx=[PULSE("w:shell.", "#{p}tur-shell", 1.06, 2, "50% 100%"), *PADDLE("w:slips", 3), TILT("w:Swish!", -8)],
      words=[("w:Swish!", "SWISH!", .5, .24, 1.0, "sun", (.5, .3), .9)]),
    S("kelp", KB, "Say it with me. Flippers flap like wings!", part=1, q=True, tag="say it: flippers like wings", pcam=KBP, cam2=W(KB, .96), pcam2=W(KBP, .97),
      fx=[FLAP("w:Flippers", 2), NOD("w:wings!")],
      words=[("w:Say", "SAY IT!", .5, .24, 1.1, "sun", (.5, .3), .9)]),
    S("kelp", Q20(KQ), "Quick check! What does Tula flap like wings? Her front flippers, or her tail?", part=1, q=True, tag="question 1c", pause=3.2, pcam=KQP, cam2=W(Q20(KQ), 1.1), pcam2=W(KQP, 1.06),
      fx=[NOD(0.3), FLAP(1.0, 1), ("signs", "w:flippers,", ["FLIPPERS", "TAIL"], 0, "wait:2.0")]),
    S("kelp", KB, "Her front flippers! Flap, flap! Great job, friends!", part=1, tag="great job 1", pcam=KBP, cam2=W(KB, .94), pcam2=W(KBP, .96),
      fx=[FLAP("w:flippers!", 2), HAPPY("w:Great")],
      words=[("w:Great", "GREAT!", .5, .24, 1.0, "sun", (.5, .3), 1.0)]),
    # ---------------------------------------------------------------- PART 2: back flippers steer
    S("reef", RB, "Here is the second secret. Tula has two back flippers, too. They are smaller.", part=2, q=True, tag="secret 2: back flippers", pcam=RBP, cam2=W(RB, .92), pcam2=W(RBP, .92),
      fx=[*PADDLE(0.2, 2), PULSE("w:back", "#{p}tur-bf", 1.2, 2, "90% 10%"), STEER("w:smaller.", 1)],
      words=[("w:smaller.", "SMALL!", .5, .24, 1.0, "sun", (.5, .3), .9)]),
    S("reef", Q20(RQ), "Hmm. What do the back flippers do? Help her turn, or help her eat?", part=2, q=True, tag="question 2a: turn or eat", pause=3.2,
      pcam=RQP, cam2=W(Q20(RQ), 1.1), pcam2=W(RQP, 1.06), fx=[STEER(0.3, 2), ("signs", "w:turn,", ["TURN", "EAT"], 0, "wait:2.0")]),
    S("kelp", KR, "Help her turn! The back flippers help Tula steer. Steer, steer!", part=2, tag="back flippers steer", pcam=KRP, cam2=W(KR, .92), pcam2=W(KRP, .94),
      fx=[STEER("w:turn!", 2), STEER("w:Steer,", 3), HAPPY(0.05)],
      words=[("w:Steer,", "STEER!", .8, .2, .9, "sun", (.5, .3), .9)]),
    S("reef", RB, "She steers up, this way, and down, that way!", part=2, tag="this way, that way", pcam=RBP, cam2=W(RB, .94), pcam2=W(RBP, .95),
      props=[ARR(1190, 470, .6, nm="au", px=1070, py=390, ps=.42), ARR(1190, 700, .6, nm="ad", px=1070, py=760, ps=.42)],
      fx=[STEER("w:steers", 1), TILT("w:up,", -14), ("to", "w:up,", "#{p}au", {"rotation": -30, "transformOrigin": "50% 50%", "duration": .01}, ""), SHOW("w:up,", "#{p}au_w", "an arrow up"),
          STEER("w:down,", 1), TILT("w:down,", 14), ("to", "w:down,", "#{p}ad", {"rotation": 30, "transformOrigin": "50% 50%", "duration": .01}, ""), SHOW("w:down,", "#{p}ad_w", "an arrow down")],
      words=[("w:way!:2", "THIS WAY!", .5, .24, .9, "sun", (.5, .3), .8)]),
    S("reef", W(RB, 1.06), "Which way now? Tula steers over to the pretty pink coral. Hello, coral!", part=2, tag="steers to the coral",
      pcam=(870, 470, 1300), cam2=W(RB, .96), pcam2=RV(920),
      fx=[*PADDLE(0.2, 3), STEER("w:steers", 2), GLIDE("w:steers", 160, 1.6), HAPPY("w:Hello,"), NOD("w:coral!")],
      words=[("w:Hello,", "HELLO!", .5, .24, 1.0, "sun", (.5, .3), .9)]),
    S("zoo", say="Can you wiggle your feet, like little back flippers? Wiggle, wiggle!", part=2, q=True, tag="wiggle your feet", pause=2.8,
      fx=[("hop", "w:wiggle:1", "milo"), ("to", "w:Wiggle,", "#{p}milo", {"rotation": 6, "svgOrigin": "0 0", "duration": .18, "yoyo": True, "repeat": 7}, "Milo wiggles"), ("hop", "wait:0.6", "milo"), ("hop", "wait:1.6", "milo")],
      words=[("w:Wiggle,", "WIGGLE!", .8, .3, .9, "sun", (.5, .33), .8)], **MILO("zoo", 940)),
    S("zoo_eve", say="Steer like Tula! Point this way, and that way. Point, point!", part=2, q=True, tag="point this way and that way", pause=2.6,
      fx=[("hop", "w:Steer", "milo"), ("to", "w:this", "#{p}milo", {"rotation": -10, "svgOrigin": "0 0", "duration": .3, "yoyo": True, "repeat": 1}, "Milo leans this way"),
          ("to", "w:that", "#{p}milo", {"rotation": 10, "svgOrigin": "0 0", "duration": .3, "yoyo": True, "repeat": 1}, "Milo leans that way"), ("hop", "wait:1.0", "milo")],
      words=[("w:Point:2", "POINT!", .8, .3, .9, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    S("deep", DW, "Tula steers around the big shells on the sea floor. Round and round she goes!", part=2, tag="steering around", pcam=TV(560), cam2=W(DW, .96), pcam2=TV(1320),
      fx=[*PADDLE(0.2, 6), GLIDE(0.2, 380, 2.6, -60), STEER("w:steers", 2), GLIDE(2.8, 380, 2.6, 60), STEER("w:Round", 2), HAPPY("w:goes!")],
      words=[("w:Round", "ROUND!", .5, .24, 1.0, "sun", (.5, .3), .9)]),
    S("reef", Q20(RQ), "Hmm. Which flippers help Tula steer? The front ones, or the back ones?", part=2, q=True, tag="question 2b: which steer", pause=3.2,
      pcam=RQP, cam2=W(Q20(RQ), 1.1), pcam2=W(RQP, 1.06), fx=[NOD(0.3), STEER(1.0, 1), ("signs", "w:front", ["FRONT", "BACK"], 1, "wait:2.0")]),
    S("reef", RB, "The back ones! Back flippers steer, front flippers push.", part=2, tag="back steer, front push", pcam=RBP, cam2=W(RB, .94), pcam2=W(RBP, .95),
      fx=[STEER("w:back:1", 2), FLAP("w:push.", 1), HAPPY("w:back:1")],
      words=[("w:back:1", "BACK!", .5, .24, 1.0, "sun", (.5, .3), .9)]),
    S("paper_pink", NESTC, "And mama sea turtles use their back flippers on the beach, too. They dig a nest in the sand, for their eggs!", part=2, tag="board: they dig a nest",
      pcam=NESTP, cam2=W(NESTC, .96), pcam2=W(NESTP, 1.03), actors=NESTA, props=[NEST()],
      fx=[DIG("w:dig", 4), PULSE("w:eggs!", "#{p}ns-eggs", 1.08, 2, "50% 100%")],
      words=[("w:eggs!", "EGGS!", .66, .24, 1.0, "sun", (.5, .3), .9)]),
    S("kelp", KB, "Say it with me. Back flippers steer!", part=2, q=True, tag="say it: back flippers steer", pcam=KBP, cam2=W(KB, .96), pcam2=W(KBP, .97),
      fx=[STEER("w:Back", 2), NOD("w:steer!")],
      words=[("w:Say", "SAY IT!", .5, .24, 1.1, "sun", (.5, .3), .9)]),
    S("reef", Q20(RQ), "Quick check! Tula wants to turn. What helps her? Her back flippers, or her nose?", part=2, q=True, tag="question 2c", pause=3.2,
      pcam=RQP, cam2=W(Q20(RQ), 1.1), pcam2=W(RQP, 1.06), fx=[TILT(0.3, -8), ("signs", "w:flippers,", ["FLIPPERS", "NOSE"], 0, "wait:2.0")]),
    S("reef", RB, "Her back flippers! Super, friends!", part=2, tag="super 2", pcam=RBP, cam2=W(RB, .94), pcam2=W(RBP, .96),
      fx=[STEER("w:flippers!", 2), HAPPY("w:Super,"), TILT("w:Super,", -10)],
      words=[("w:Super,", "SUPER!", .5, .24, 1.2, "sun", (.5, .3), .9)]),
    # ---------------------------------------------------------------- PART 3: a long, long trip
    S("paper_blue", MAPC, "Here is the third secret. Sea turtles swim far, far away. Hundreds, and even thousands of miles!", part=3, q=True, tag="secret 3: so far",
      pcam=MAPP, cam2=W(MAPC, .96), pcam2=W(MAPP, .97), props=[MAP()],
      fx=[*MAPGO("w:far,:1", MAPWAY, 1.1), PULSE("w:thousands", "#{p}mp-way", 1.04, 1)],
      words=[("w:thousands", "SO FAR!", .5, .2, 1.0, "sun", (.5, .3), .9)]),
    S("paper_blue", Q20(MAPC), "Hmm. Is a sea turtle's trip short, or very, very long?", part=3, q=True, tag="question 3a: short or long", pause=3.2,
      pcam=W(MAPP, 1.08), cam2=W(Q20(MAPC), 1.05), pcam2=W(MAPP, 1.12), props=[MAP()], fx=[PULSE(0.5, "#{p}mp-t", 1.25, 2), ("signs", "w:short,", ["SHORT", "LONG"], 1, "wait:2.0")]),
    S("deep", DW, "Very long! Some sea turtles swim across a whole ocean!", part=3, tag="across a whole ocean", pcam=TW(560, 1320), cam2=W(DW, .96), pcam2=W(TW(560, 1320), 1.02),
      fx=[*PADDLE(0.2, 6), GLIDE(0.2, 760, 3.8), HAPPY("w:ocean!")],
      words=[("w:ocean!", "WHOLE OCEAN!", .5, .24, .9, "sun", (.5, .3), .8)]),
    S("deep", W(DGO, 1.04), "Let's count Tula's strokes, as she swims. One, two, three, four!", part=3, q=True, tag="count the strokes", pcam=TW(560, 860), cam2=W(DGO, .96), pcam2=W(TW(560, 860), 1.1),
      fx=[GLIDE(0.2, 300, 4.0), FLAP("w:One,", 1), FLAP("w:two,", 1), FLAP("w:three,", 1), FLAP("w:four!", 1)],
      words=[("w:One,", "1", .3, .24, .9, "sun", (.2, .3), .7), ("w:two,", "2", .44, .24, .9, "sun", (.4, .3), .7), ("w:three,", "3", .58, .24, .9, "sun", (.6, .3), .7), ("w:four!", "4", .72, .24, .9, "sun", (.8, .3), .7)]),
    S("kelp", Q20(KQ), "Hmm. Does Tula zoom super fast, or swim slow and steady?", part=3, q=True, tag="question 3b: fast or steady", pause=3.2,
      pcam=KQP, cam2=W(Q20(KQ), 1.1), pcam2=W(KQP, 1.06), fx=[*PADDLE(0.3, 4), ("signs", "w:fast,", ["FAST", "STEADY"], 1, "wait:2.0")]),
    S("deep", DGO, "Slow and steady! Sea turtles are not super fast. They cruise along, and keep on going, and going, and going.", part=3, tag="slow and steady", pcam=TV(560), cam2=W(DGO, .96), pcam2=TV(980),
      fx=[*PADDLE(0.2, 8), GLIDE(0.2, 420, 7.8), HAPPY("w:cruise")],
      words=[("w:cruise", "SLOW AND STEADY!", .5, .24, .8, "sun", (.5, .3), .7)]),
    S("zoo", say="Swim with your arms, slow and steady. Swim, swim, swim!", part=3, q=True, tag="swim slow and steady", pause=2.8,
      fx=[("hop", "w:Swim:1", "milo"), ("to", "w:steady.", "#{p}milo", {"rotation": 6, "svgOrigin": "0 0", "duration": .45, "yoyo": True, "repeat": 5, "ease": "sine.inOut"}, "Milo swims with his wings"), ("hop", "wait:1.2", "milo")],
      words=[("w:Swim:2", "SWIM!", .8, .3, .9, "sun", (.5, .33), .8)], **MILO("zoo", 940)),
    S("paper_blue", MAPC, "Where is she going? Many mama turtles swim all the way back to the beach where they hatched, to lay their eggs!", part=3, tag="back to the beach",
      pcam=MAPP, cam2=W(MAPC, .94), pcam2=W(MAPP, .95), props=[MAP()],
      fx=[("to", 0.0, "#{p}mp-t", {"x": -60, "y": 60, "duration": .01}, ""), *MAPGO("w:back", MAPEND, 1.2), PULSE("w:hatched,", "#{p}mp-t", 1.25, 2)],
      words=[("w:beach", "BEACH!", .72, .26, 1.0, "sun", (.7, .3), .9)]),
    S("paper_pink", Q20(NESTC), "Hmm. Where does a mama sea turtle lay her eggs? On the beach, or in a tree?", part=3, q=True, tag="question 3c: beach or tree", pause=3.2,
      pcam=W(NESTP, 1.06), cam2=W(Q20(NESTC), 1.05), pcam2=W(NESTP, 1.1), actors=NESTA, props=[NEST()], fx=[NOD(0.3), ("signs", "w:beach,", ["BEACH", "TREE"], 0, "wait:2.0")]),
    S("paper_pink", NESTC, "On the beach! In a nest, in the soft sand.", part=3, tag="on the beach", pcam=NESTP, cam2=W(NESTC, .96), pcam2=W(NESTP, 1.03), actors=NESTA, props=[NEST()],
      fx=[DIG("w:nest,", 2), PULSE("w:sand.", "#{p}ns-eggs", 1.08, 2, "50% 100%"), HAPPY("w:beach!")],
      words=[("w:beach!", "SAND!", .66, .24, 1.0, "sun", (.5, .3), .9)]),
    S("kelp", KB, "Say it with me. Sea turtles swim far!", part=3, q=True, tag="say it: they swim far", pcam=KBP, cam2=W(KB, .96), pcam2=W(KBP, .97),
      fx=[*PADDLE("w:Sea", 3), NOD("w:far!")],
      words=[("w:Say", "SAY IT!", .5, .24, 1.1, "sun", (.5, .3), .9)]),
    S("kelp", Q20(KQ), "Quick check! Do sea turtles swim far, or just a tiny bit?", part=3, q=True, tag="question 3d", pause=3.2, pcam=KQP, cam2=W(Q20(KQ), 1.1), pcam2=W(KQP, 1.06),
      fx=[NOD(0.3), *PADDLE(1.0, 2), ("signs", "w:far,", ["FAR", "TINY BIT"], 0, "wait:2.0")]),
    S("deep", DGO, "Far, far away! Hooray for Tula, the long distance swimmer!", part=3, tag="hooray for Tula", pcam=TV(560), cam2=W(DGO, .94), pcam2=TV(1080),
      fx=[FLAP(0.2, 3), GLIDE(0.2, 520, 4.4), HAPPY("w:Hooray")],
      words=[("w:distance", "HOORAY!", .5, .24, 1.2, "sun", (.5, .3), 1.0)]),
    # ---------------------------------------------------------------- QUIZ
    S("zoo_eve", (960, 560, 1860), "Flippers like wings, back flippers steer, and a long, long trip! Now it is quiz time!", part=4, tag="quiz time", pcam=(960, 560, 1800),
      words=[("w:quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:quiz", "milo", 2)]),
    S("kelp", Q20(KQ), "Tula's front flippers flap like what? Wings, or wheels?", part=4, q=True, tag="quiz 1", pause=3.2, pcam=KQP, cam2=W(Q20(KQ), 1.1),
      fx=[FLAP(0.3, 2), ("signs", "w:Wings,", ["WINGS", "WHEELS"], 0, "wait:2.0")]),
    S("kelp", KF, "Wings! Flap, flap!", part=4, tag="quiz 1: wings", pcam=KFP, cam2=W(KF, .96),
      fx=[FLAP("w:Wings!", 3)], words=[("w:Wings!", "WINGS!", .8, .2, .9, "sun", (.5, .3), .9)]),
    S("reef", Q20(RQ), "Which flippers help her steer? The front ones, or the back ones?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=RQP, cam2=W(Q20(RQ), 1.1),
      fx=[STEER(0.3, 2), ("signs", "w:front", ["FRONT", "BACK"], 1, "wait:2.0")]),
    S("kelp", KR, "The back ones! Steer, steer!", part=4, tag="quiz 2: back", pcam=KRP, cam2=W(KR, .96),
      fx=[STEER("w:back", 3)], words=[("w:back", "BACK!", .8, .2, .9, "sun", (.5, .3), .9)]),
    S("paper_blue", Q20(MAPC), "Do sea turtles swim near, or far, far away?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=W(MAPP, 1.08), cam2=W(Q20(MAPC), 1.05),
      props=[MAP()], fx=[PULSE(0.5, "#{p}mp-t", 1.25, 2), ("signs", "w:near,", ["NEAR", "FAR"], 1, "wait:2.0")]),
    S("paper_blue", MAPC, "Far, far away! All across the sea!", part=4, tag="quiz 3: far", pcam=MAPP, cam2=W(MAPC, .96), props=[MAP()],
      fx=[*MAPGO("w:Far,", MAPWAY, .7)], words=[("w:Far,", "FAR!", .5, .2, 1.1, "sun", (.5, .3), .9)]),
    # ---------------------------------------------------------------- RECAP + GOODBYE + LIKE AND SUBSCRIBE
    S("paper", (960, 600, 1900), "Front flippers flap like wings, back flippers steer, and sea turtles swim far. Now you know how!", part=4, tag="recap",
      pcam=(960, 700, 2500), cam2=(960, 620, 1700),
      actors=[("t1", "turtle", 420, 800, .55), ("t2", "turtle", 900, 800, .55, True)],
      props=[MAP(.4, nm="rm", x=1470, y=700, px=960, py=1150, ps=.3)],
      fx=[FLAP("w:Front", 3, "t1"), STEER("w:back", 3, "t2"), PULSE("w:far.", "#{p}rm", 1.08, 2)],
      words=[("w:Front", "1", .2, .3, 1.0, "sun", (.18, .2), .9), ("w:back", "2", .47, .3, 1.0, "sun", (.18, .5), .9), ("w:far.", "3", .8, .3, 1.0, "sun", (.18, .78), .9)]),
    S("kelp", KB, "Thank you, Tula! See you next time, in the big blue sea!", part=4, tag="goodbye friends", pcam=KBP, cam2=W(KB, .96),
      fx=[NOD("w:Tula!"), FLAP("w:See", 2), HAPPY(0.02)],
      words=[("w:See", "SEE YOU!", .5, .24, 1.0, "sun", (.5, .3), .9)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, part=4, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .2, .72, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

# Shorts: the first frame shows the part's mystery, large, with the question band; a close camera, then a plain cut into the part's first shot
SHORTS = [
    {"id": "zc_ep40_short1", "title": "Can a Sea Turtle Fly Under Water?", "band": ("FLY UNDER", "WATER?"), "thumb_text": "FLAP!", "part": 1,
     "extra_first": [S("kelp", KF, "Can a sea turtle fly, under the water? Watch Tula's flippers!", part=1, q=True, tag="hook: fly?",
                       pcam=KFP, pcam2=W(KFP, .94), cam2=W(KF, .92), fx=[FLAP("w:fly,", 2), FLAP("w:Watch", 2)],
                       words=[("w:fly,", "?", .82, .2, 1.4, "sun", (.5, .3), 1.5)])]},
    {"id": "zc_ep40_short2", "title": "How Does a Sea Turtle Turn?", "band": ("HOW DOES IT", "TURN?"), "thumb_text": "THIS WAY!", "part": 2,
     "extra_first": [S("kelp", KR, "How does a sea turtle turn? Look at Tula's back flippers!", part=2, q=True, tag="hook: turn?",
                       pcam=KRP, pcam2=W(KRP, .94), cam2=W(KR, .92), fx=[STEER("w:turn?", 2), STEER("w:back", 2)],
                       words=[("w:turn?", "?", .82, .2, 1.4, "sun", (.5, .3), 1.5)])]},
    {"id": "zc_ep40_short3", "title": "How Far Do Sea Turtles Swim?", "band": ("HOW FAR DO", "THEY SWIM?"), "thumb_text": "BIG TRIP!", "part": 3,
     "extra_first": [S("deep", DGO, "How far can a sea turtle swim? Follow Tula!", part=3, q=True, tag="hook: how far?",
                       pcam=TV(560), pcam2=TV(980), cam2=W(DGO, .96), fx=[*PADDLE(0.2, 5), GLIDE(0.2, 420, 3.2)],
                       words=[("w:swim?", "?", .5, .24, 1.8, "sun", (.5, .3), 1.5)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep40": {"place": "deep", "cam": (960, 600, 1300),          # Tula big in the blue water, front flipper out like a wing
                "actors": [("turtle", 900, 860, 1.25, False, 'gsap.set("#P-ff",{rotation:-75,svgOrigin:"100 -120"});')], "props": [],
                "words": [("FLAP, FLAP!", 960, 170, 170, "sun")]},
    "zc_ep40_short1": {"place": "kelp", "cam": (960, 700, 1100), "actors": [("turtle", 900, 860, .85, False, 'gsap.set("#P-ff",{rotation:-75,svgOrigin:"100 -120"});')], "props": [], "words": [("FLAP!", 540, 1640, 200, "sun")]},
    "zc_ep40_short2": {"place": "reef", "cam": (960, 700, 1150), "actors": [("turtle", 910, 860, .82, False, 'gsap.set("#P-bf",{rotation:30,svgOrigin:"-140 -120"});')], "props": [(A16.arrow, 1090, 480, .4)], "words": [("THIS WAY!", 540, 1640, 180, "sun")]},
    "zc_ep40_short3": {"place": "paper_blue", "cam": (960, 640, 1150), "actors": [("turtle", 930, 940, .7, False, "")], "props": [(A12.sea_map, 960, 470, .4)], "words": [("BIG TRIP!", 540, 1640, 180, "sun")]},
}
