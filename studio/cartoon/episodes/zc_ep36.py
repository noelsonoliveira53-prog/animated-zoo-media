"""zc_ep36: "Whose Nose Is This? Guess With Milo" - the fifth Guess With Milo episode (2D, docs/CARTOON_RUN.md "Guess With Milo", "VIRAL
PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE"), a cartoon fact lesson with the 3D music-and-sync process ("beat"). Cold open on the
promise and the nose DOING its thing (IMPROVE Dec 7): one long grey trunk curling out from behind a big rock and sniffing: "Whose nose is this?
Look! A long grey nose is peeking out from behind the rock!", the first answer signs inside the first 15 s. Milo says his name and "Guess With
Milo" once, after the hook; the main intro right after the hook and again as the last shots, both entering on a cut (IMPROVE Dec 7); no iris wipe
in the lesson's own shots (IMPROVE Dec 6); Milo's like-and-subscribe goodbye right before the closing intro. Three parts, each cut whole into one
Short, each opening on its own nose (the animal hidden) with two answer signs and thinking time BEFORE the animal is shown:
1. elephant (Tumble): a trunk is a nose and a top lip together; two nostrils at the end; he breathes and smells with it; it grabs food,
2. camel (Sandy): long, thin, slit-like nostrils; she can close them to keep the blowing sand out, and open them again; long eyelashes keep the
   blowing sand out of her eyes,
3. polar bear (Poppy): a black nose and a very strong sense of smell; she sniffs the wind; she can smell food far, far away, and under the snow.
Quiz with the three noses, recap, goodbye (no "Bye-bye"), the like-and-subscribe line, the intro.

FACTS, read at the source on Dec 8 2026, about 1:40-1:50 PM ET (pages read by the session's page reader, quoted verbatim, each under 125
characters):
 [SDZ-E] San Diego Zoo Wildlife Alliance, Elephant (animals.sandiegozoo.org/animals/elephant): "An elephant's trunk serves as both an upper lip
   and a nose.";  "has two nostrils at the end that suck air up the long nasal passages";  "Elephants also use their trunk like we use our
   hands: to grab, hold, pick up, reach, touch, pull, push, and throw."
 [SDZL-E] SDZWA Library, African elephant fact sheet, Characteristics: "Fusion of nose and upper lip";  "70% of air inhaled through the trunk";
   functions "Smelling", "Getting food and water";  "Excellent sense of smell".
 [BF] Born Free, Why do elephants have trunks: "Their trunk is an extended nose fused with the top lip.";  "Elephants use their trunks for many
   reasons, including breathing, drinking, feeding grabbing, smelling and trumpeting.";  "Elephants use their trunks to pick up and reach for food
   before placing it in their mouth."
 [IFAW] IFAW, Animals with big noses: "An elephant's nose, or trunk, is a fusion of its upper lip and nose";  "pick up objects as small as a single
   blade of grass".
 [SDZL-C] SDZWA Library, Camels fact sheet, Characteristics: "Slit-like - can be closed to protect against blowing sand.";  "Long eyelashes and ear
   hairs form a barrier against blowing sand."
 [NHM] Natural History Museum London, How do camels survive in deserts?: "Camels can also stop sand and dirt from getting in their noses by fully
   closing their nostrils."
 [NGK-C] National Geographic Kids, Bactrian camel: "Their nostrils close to block sand";  "two rows of long eyelashes protect their eyes from blowing
   sand and ice".
 [DEN] Denver Zoo, Bactrian camel: "Their nostrils can close to provide protection from blowing sand."
 [SW] SeaWorld, Polar bear senses: "A polar bear's sense of smell is acute";  "A polar bear can most likely smell a seal from more than 1 km (0.6
   mi.) away and 1 m (3 ft.) under the snow."
 [CBZ] Columbus Zoo, Polar bear: "While polar bears possess a very strong sense of smell";  "Their skin, nose, and lips are black."
 [TOR] Toronto Zoo, Polar bear: "Bears use their keen sense of smell to detect seal breathing holes.";  "These can be up to a kilometer away and
   covered by a layer of snow and ice.";  "with a black rhinarium (nose pad)".
 [UA] University of Alberta, How polar bears find their prey: "they follow their nose using the power of wind."
 Said as: an elephant's trunk is its nose and its top lip, together [SDZ-E, SDZL-E, BF, IFAW]; two nostrils at the end of the trunk [SDZ-E]; he
 breathes through his trunk [SDZ-E, SDZL-E, BF]; he smells with his trunk [SDZL-E, BF]; the trunk can grab food (a leaf) and bring it to his
 mouth [SDZ-E, BF, IFAW]; a camel's nostrils are long and thin [SDZL-C "slit-like"]; a camel can close its nostrils to keep the sand out [SDZL-C,
 NHM, NGK-C, DEN], when the wind blows sand [SDZL-C, DEN "blowing sand"]; long eyelashes keep the blowing sand out of her eyes [SDZL-C, NGK-C];
 a polar bear has a black nose [CBZ, TOR] and a very strong sense of smell [CBZ, SW, TOR]; she sniffs the wind and follows her nose [UA]; she can
 smell food far, far away [SW, TOR] and even under the snow [SW, TOR].
 Read but NOT said: seals and hunting (not for ages 2-6: said as "food"), distances in numbers, the snorkel, trumpeting, drinking (shown in
 zc_ep02, the live trunk lesson), the camel's ear hairs, "nostrils open again so she can breathe" is said as the reverse of closing (NHM: "fully
 closing"), not as its own fact.
 Kid safety: nobody hunts, is hurt, lost, scared or stuck; the sand only blows past; Poppy finds "food" without any animal shown. Copy-me moves:
 breathe in through your nose, swing your arm like a trunk, scrunch up your nose, blink, sniff the air. Tumble is a boy, Sandy and Poppy girls.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3, kit
import art_zc_ep12 as A12        # dune_mound, snow_bank (read only)
import art_zc_ep27 as A27        # nose (the polar bear muzzle card, read only)
import art_zc_ep08 as A08        # nose_waves (read only)
import art_zc_ep36 as A          # boulder, trunkpeek, sniff, smell, lipnose, eyecard
from kit import Kit, prop, W
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption band
    (as zc_ep35: no word left of fx .3 above fy .3; words between fy .2 and .78, placed from the LAST camera of a push-in)."""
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
        out.append(tuple(w))
    return _kit.S(place, cam, say, words=out, **kw)


EP = {"id": "zc_ep36", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "title": "Whose Nose Is This? Guess With Milo", "thumb_text": "SNIFF!", "series": "Guess With Milo",
      "description": ("Whose nose is this? A long grey nose is peeking out from behind a rock! Play Guess With Milo: look at three mystery noses, say "
                      "your guess, and meet the animal! A gentle guessing game for ages 2-6 with Milo the bluebird, with answer signs, thinking "
                      "time, moves to copy and a quiz at the end.\n"
                      "Kids learn that an elephant's trunk is its nose and top lip together, with two nostrils at the end to breathe and smell, and "
                      "that it can grab food; that a camel can close its long, thin nostrils to keep the blowing sand out, and its long eyelashes "
                      "keep sand out of its eyes; and that a polar bear has a black nose and a very strong sense of smell, so it can smell food far, "
                      "far away and even under the snow.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nSan Diego Zoo Wildlife Alliance (Elephant; Library fact sheets: African elephant, Camels); Born "
                      "Free (Why do elephants have trunks?); IFAW (Animals with big noses); Natural History Museum, London (How do camels survive in "
                      "deserts?); National Geographic Kids (Bactrian camel); Denver Zoo (Bactrian camel); SeaWorld (Polar bear senses); Columbus "
                      "Zoo (Polar bear); Toronto Zoo (Polar bear); University of Alberta (How polar bears find their prey)."),
      "tags": ["whose nose is this", "guess with milo", "guess the animal", "animal noses for kids", "elephant trunk", "camel nose",
               "polar bear nose", "animal facts for kids", "learning videos for toddlers", "preschool", "Milo the bluebird", "The Animated Zoo"]}

# ------------------------------------------------------------------ stages
TX, TY, TS = 700, 936, .6               # Tumble on the savanna (head about 892, 678; trunk tip about 1030, 854)
SX, SY, SS = 900, 935, .54              # Sandy in the windy dunes (head about 1105, 562)
BX, BY, BS = 960, 930, 1.0              # Poppy in the Arctic (head about 1200, 630)
STAGES = {
    "savanna": [("tumble", "tumble", TX, TY, TS)],
    "wind": [("sandy", "calf", SX, SY, SS)],
    "arctic": [("bear", "bear", BX, BY, BS)],
    "zoo": [("milo", "milo", 960, 940, 1.1)], "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))
Q20 = lambda c: W(c, 1.2)                                   # a question's slow pull-out (20%)


def PULSE(at, sel, k=1.2, n=1, o="50% 50%"): return ("to", at, sel, {"scale": k, "transformOrigin": o, "duration": .2, "yoyo": True, "repeat": 2 * n - 1}, "a picture pulses")
def SHOW(at, sel, what="it shows"): return ("to", at, sel, {"opacity": 1, "duration": .25}, what)
def HIDE(at, sel, what="it goes"): return ("to", at, sel, {"opacity": 0, "duration": .3}, what)
def NOD(at, who): return ("nod", at, who)
def DRIFTX(at, sel, dx=80, d=8.0): return ("to", at, sel, {"x": f"+={dx}", "duration": d, "ease": "none"}, "it drifts")
def CURL(at, sel="#{p}tp-cu", n=3):              # the clue trunk curls and uncurls
    return ("fromto", at, sel, {"rotation": 4, "svgOrigin": "-40 0"}, {"rotation": -10, "svgOrigin": "-40 0", "duration": .5, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "the trunk curls")
def TIPS(at, sel="#{p}tp-tip", n=2): return ("to", at, sel, {"scale": 1.15, "transformOrigin": "50% 50%", "duration": .18, "yoyo": True, "repeat": 2 * n - 1}, "the trunk tip sniffs")
def AIR(at, sel, n=2):                           # sniff lines flow in
    return ("fromto", at, sel, {"x": -60, "opacity": 0}, {"x": 0, "opacity": 1, "duration": .5, "repeat": 2 * n - 1, "ease": "power1.out"}, "air goes in, sniff")
def WAVY(at, sel, d=6.0): return ("to", at, sel, {"y": "-=26", "duration": .6, "yoyo": True, "repeat": int(d / .6) | 1, "ease": "sine.inOut"}, "the smell lines wave")
def TSNIFF(at, who="tumble", n=2):               # Tumble lifts his trunk a little and sniffs
    return ("to", at, f"#{{p}}{who}-trunk", {"rotation": -38, "svgOrigin": "392 -430", "duration": .35, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{who} sniffs with his trunk")
def TOOT(at, who="tumble"): return ("to", at, f"#{{p}}{who}-trunk", {"rotation": -100, "svgOrigin": "392 -430", "duration": .3, "yoyo": True, "repeat": 1, "ease": "power2.out"}, f"{who} lifts his trunk")
def TFLAP(at, who="tumble", n=2): return ("to", at, f"#{{p}}{who}-ear", {"rotation": -22, "svgOrigin": "250 -590", "duration": .17, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{who} flaps an ear")
def SHUT(at, sel="#{p}nz-nl,#{p}nz-nr", d=.25): return ("to", at, sel, {"scaleY": .12, "transformOrigin": "50% 50%", "duration": d}, "the nostrils close")
def OPEN(at, sel="#{p}nz-nl,#{p}nz-nr", d=.25): return ("to", at, sel, {"scaleY": 1, "transformOrigin": "50% 50%", "duration": d}, "the nostrils open")
def BLOW(at, sel="#{p}pf_w", dx=700, d=6.0): return ("fromto", at, sel, {"x": -dx // 2}, {"x": f"+={dx}", "duration": d, "ease": "none"}, "the wind blows sand")
def SNOSE(at, who="sandy", k=.15): return ("to", at, f"#{{p}}{who}-nose", {"scaleY": k, "transformOrigin": "50% 50%", "duration": .2}, f"{who}'s nostril closes" if k < 1 else f"{who}'s nostril opens")
def BSNIFF(at, who="bear", n=2):                 # Poppy lifts her head and sniffs
    return ("to", at, f"#{{p}}{who}-neck", {"rotation": -12, "svgOrigin": "150 -330", "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{who} lifts her nose and sniffs")
def BLINK(at, who="sandy"): return ("blinkslow", at, who)


# ------------------------------------------------------------------ props
ROCK = lambda: prop("rk", A.boulder, TX + 60, TY + 24, 1.0, p=(TX + 60, TY + 24, 1.0))
TRUNK = lambda x=TX + 470, y=760, s=.85, nm="tp": prop(nm, A.trunkpeek, x, y, s, p=(x, y, s))
DUNE = lambda: prop("du", lambda q: A12.dune_mound(q, 1500, 700), SX + 100, SY + 60, 1.0, p=(SX + 100, SY + 60, 1.0))
CNOSE = lambda x=SX + 100, y=390, s=.5, nm="nz": prop(nm, A.cnose, x, y, s, p=(x, y, s))
PUFF = lambda nm="pf", x=960, y=420, s=.8: prop(nm, art.sand_puffs, x, y, s, p=(x, y + 80, s))
WIND = lambda nm="wd", x=520, y=380, s=1.2: prop(nm, art3.wind, x, y, s, p=(x + 200, y + 60, s))
BANK = lambda: prop("bk", lambda q: A12.snow_bank(q, 1600, 600), BX + 40, BY + 60, 1.0, p=(BX + 40, BY + 60, 1.0))
BNOSE = lambda x=BX + 80, y=420, s=.5, nm="bn": prop(nm, A27.nose, x, y, s, p=(x, y, s))
SNIFF = lambda nm, x, y, s=.6, hid=False, fl=False: prop(nm, lambda q: A.sniff(q, flip=fl), x, y, s, hid, p=(x, y, s))
_BN = (BX + 390, BY - 300)                                  # Poppy's nose tip (rig head 240, -300; nose about 80 in front)
SMELL = lambda nm, x, y, s=.8, hid=False: prop(nm, A.smell, x, y, s, hid, p=(x, y, s))
_TIP = P("savanna", "tumble", "tip"); _BH = P("arctic", "bear", "head")

# cameras (16:9: (x, y, width); 9:16: (x, y, height))
CLUE = (960, 640, 1500); CLUEP = (1120, 640, 1500)            # the rock with the trunk
TB = C("savanna", "tumble", "all", 1200, 40, -60); TBP = WV("savanna", ["tumble"], floor=.72, top=.44, pad=.1)
TH = C("savanna", "tumble", "head", 820, 40, -60); THP = V("savanna", "tumble", "head", 1250, 40, 40)
TT = C("savanna", "tumble", "tip", 760, -60, -120); TTP = V("savanna", "tumble", "tip", 1100, -80, -100)
DCLUE = (1000, 540, 1500); DCLUEP = (1000, 560, 1500)         # the dune with the camel nose
SB = C("wind", "sandy", "all", 1200, 20, -40); SBP = WV("wind", ["sandy"], floor=.72, top=.44, pad=.1)
SH = C("wind", "sandy", "head", 760, -40, 20); SHP = V("wind", "sandy", "head", 1150, -60, 80)
BCLUE = (1000, 600, 1500); BCLUEP = (1040, 600, 1500)         # the snow bank with the black nose
BB = C("arctic", "bear", "all", 1300, 20, -60); BBP = WV("arctic", ["bear"], floor=.72, top=.44, pad=.1)
BHC = C("arctic", "bear", "head", 800, -40, -40); BHCP = V("arctic", "bear", "head", 1200, -60, -40)
BRD = (960, 600, 1800); BRDP = (960, 640, 1900)                # a picture board

SHOTS = [
    # ---------------------------------------------------------------- HOOK (cold open on the promise: a long grey trunk curling out from behind a rock, sniffing)
    S("savanna", CLUE, "Whose nose is this? Look! A long grey nose is peeking out from behind the rock!", q=True, tag="hook: the trunk", pcam=CLUEP, cam2=W(CLUE, .94), pcam2=W(CLUEP, .95),
      hide=["tumble"], props=[TRUNK(), ROCK(), SNIFF("sa", TX + 730, 540, .6, fl=True)],
      fx=[CURL(0.1, n=5), TIPS("w:Look!", n=3), AIR(0.3, "#{p}sa", 4), DRIFTX(0.1, "#{p}tp_w", 60, 7)],
      words=[("w:nose:1", "?", .8, .24, 1.6, "sun", (.75, .3), 1.3)]),
    S("savanna", Q20(CLUE), "Is it a long nose, or a short nose? What do you think?", q=True, tag="hook: long or short?", pause=3.2, pcam=W(CLUEP, 1.05), cam2=W(Q20(CLUE), 1.2), pcam2=W(CLUEP, 1.2),
      hide=["tumble"], props=[TRUNK(), ROCK()], fx=[CURL(0.1, n=8), TIPS("w:long", n=2), ("signs", "w:long", ["LONG", "SHORT"], 0, "wait:2.0")]),
    S("zoo_eve", say="Long! I'm Milo the bluebird. Let's play Guess With Milo!", q=True, tag="hook: Milo", fx=[("hop", "w:Long!", "milo"), ("hop", "w:Guess", "milo")],
      words=[("w:Guess", "GUESS!", .8, .2, 1.0, "sun", (.5, .33), .9)], **MILO("zoo_eve", 900)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # IMPROVE Dec 7: both intros enter on a cut
    S("paper_blue", BRD, "Three noses, and three mystery animals! Look closely, and say your guess.", q=True, tag="three noses", pcam=BRDP,
      props=[prop("q1", A.trunkpeek, 300, 640, .8, p=(800, 560, .7)), prop("q2", A.cnose, 1000, 560, .5, p=(1000, 840, .4)), prop("q3", A27.nose, 1580, 560, .5, p=(1000, 1160, .42))],
      fx=[CURL("w:Three", "#{p}q1-cu", 2), SHUT("w:mystery", "#{p}q2-nl,#{p}q2-nr"), OPEN("w:Look", "#{p}q2-nl,#{p}q2-nr"), PULSE("w:closely,", "#{p}q3", 1.1)],
      words=[("w:guess.", "GUESS!", .5, .74, 1.0, "sun", (.5, .74), .9)]),
    # ---------------------------------------------------------------- PART 1: the elephant (Tumble)
    S("savanna", CLUE, "Here is the first nose. It is long and grey, and it curls up at the end. Sniff, sniff!", part=1, q=True, tag="nose 1", pcam=CLUEP, cam2=W(CLUE, .94), pcam2=W(CLUEP, .95),
      hide=["tumble"], props=[TRUNK(), ROCK(), SNIFF("sb", TX + 730, 540, .6, True, True)],
      fx=[CURL("w:curls", n=2), TIPS("w:Sniff,", n=2), SHOW("w:Sniff,", "#{p}sb_w", "sniff lines show"), AIR("w:Sniff,", "#{p}sb", 2), DRIFTX(0.1, "#{p}tp_w", 50, 8)],
      words=[("w:long", "LONG!", .34, .3, .9, "sun", (.5, .3), .8), ("w:curls", "CURLY!", .72, .26, .9, "sun", (.5, .62), .8)]),
    S("savanna", Q20(CLUE), "Is it the elephant? Or is it the zebra?", part=1, q=True, tag="question 1a", pause=3.2, pcam=CLUEP, cam2=W(Q20(CLUE), 1.2), pcam2=W(CLUEP, 1.15),
      hide=["tumble"], props=[TRUNK(), ROCK()], fx=[CURL(0.1, n=7), ("signs", "w:elephant?", ["ELEPHANT", "ZEBRA"], 0, "wait:2.0")]),
    S("savanna", TB, "It is the elephant! Hello, Tumble!", part=1, tag="it is Tumble", pause=1.2, pcam=TBP, cam2=W(TB, 1.04), pcam2=W(TBP, 1.04),
      props=[ROCK()], fx=[HIDE("w:It", "#{p}rk", "the rock moves away: it is Tumble"), TOOT("w:Hello,"), ("face", 0.05, "tumble", "happy"), NOD("w:Tumble!", "tumble")],
      words=[("w:elephant!", "ELEPHANT!", .5, .22, 1.0, "sun", (.5, .3), .9)]),
    S("savanna", TH, "Here is the fun fact. Tumble's trunk is his nose!", part=1, tag="the trunk is his nose", pcam=THP, cam2=W(TH, .92), pcam2=W(THP, .94),
      fx=[TSNIFF("w:trunk", n=2), ("face", 0.05, "tumble", "happy")], words=[("w:nose!", "NOSE!", .3, .28, 1.0, "sun", (.5, .3), .9)]),
    S("paper_pink", BRD, "A trunk is a nose, and a top lip, together!", part=1, tag="board: nose and lip", pcam=(960, 640, 1700),
      props=[prop("ln", A.lipnose, 960, 620, 1.3, p=(960, 700, 1.0))],
      fx=[PULSE("w:nose,", "#{p}ln-n", 1.12), PULSE("w:lip,", "#{p}ln-l", 1.12),
          ("to", "w:together!", "#{p}ln-n", {"x": 150, "duration": .5, "ease": "back.out(1.6)"}, "the two cards come together"), ("to", "w:together!", "#{p}ln-l", {"x": -150, "duration": .5, "ease": "back.out(1.6)"}, "")],
      words=[("w:nose,", "NOSE", .3, .3, 1.0, "sun", (.3, .42), .8), ("w:lip,", "LIP", .7, .3, 1.0, "sun", (.7, .42), .8), ("w:together!", "TOGETHER!", .5, .76, 1.0, "pill", (.5, .7), .8)]),
    S("savanna", Q20(TB), "Hmm. Where are Tumble's nostrils? On his trunk, or on his ears?", part=1, q=True, tag="question 1b", pause=3.2, pcam=TBP, cam2=W(Q20(TB), 1.2), pcam2=W(TBP, 1.15),
      fx=[TFLAP("w:ears?", n=2), TSNIFF("w:trunk,", n=1), ("signs", "w:trunk,", ["TRUNK", "EARS"], 0, "wait:2.0")]),
    S("savanna", TT, "On his trunk! Two nostrils, at the very end. He breathes in, and out!", part=1, tag="breathe in and out", pcam=TTP, cam2=W(TT, .9), pcam2=W(TTP, .92),
      props=[SNIFF("sc", _TIP[0] + 30, _TIP[1] + 10, .55, True, True)],
      fx=[PULSE("w:Two", "#{p}tumble-trunk", 1.04, 2), SHOW("w:in,", "#{p}sc_w", "air goes in"), AIR("w:in,", "#{p}sc", 1), HIDE("w:out!", "#{p}sc_w", "air goes out")],
      words=[("w:Two", "TWO!", .74, .3, 1.0, "sun", (.5, .3), .9)]),
    S("zoo", say="Breathe in through your nose, like Tumble. In, and out!", part=1, q=True, tag="breathe like Tumble", pause=2.8,
      fx=[("hop", "w:Breathe", "milo"), ("to", "w:In,", "#{p}milo", {"scale": 1.08, "transformOrigin": "50% 100%", "duration": .8, "yoyo": True, "repeat": 3}, "Milo breathes in and out"), ("hop", "wait:1.2", "milo")],
      words=[("w:In,", "IN!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo", 940)),
    S("savanna", Q20(TB), "Hmm. Can Tumble smell with his trunk? Yes, or no?", part=1, q=True, tag="question 1c", pause=3.2, pcam=TBP, cam2=W(Q20(TB), 1.2), pcam2=W(TBP, 1.15),
      props=[prop("fr", art2.fruit, TX + 560, TY - 10, .9, p=(TX + 400, TY + 30, .6)), SMELL("sm1", TX + 560, TY - 150, .7)],
      fx=[WAVY(0.1, "#{p}sm1", 9), TSNIFF("w:smell", n=2), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("savanna", W(TB, .92), "Yes! Sniff, sniff! Tumble smells a yummy fruit.", part=1, tag="smells a fruit", pcam=TBP, cam2=W(TB, .86), pcam2=W(TBP, .92),
      props=[prop("fr", art2.fruit, TX + 470, TY - 10, .8, p=(TX + 340, TY - 30, .5)), SMELL("sm2", TX + 470, TY - 140, .65)],
      fx=[WAVY(0.1, "#{p}sm2", 6), TSNIFF("w:Sniff,:1", n=2), ("face", "w:yummy", "tumble", "happy"), PULSE("w:fruit.", "#{p}fr", 1.15)],
      words=[("w:Yes!", "YES!", .3, .3, 1.0, "sun", (.5, .3), .9), ("w:yummy", "YUMMY!", .76, .5, .9, "pill", (.5, .4), .8)]),
    S("savanna", W(TB, .86), "His trunk can grab food, too. He picks up a leaf, and munch!", part=1, tag="grab a leaf", pcam=TBP, cam2=W(TB, .8), pcam2=W(TBP, .9),
      props=[prop("lf", art3.leaf, _TIP[0] - 30, _TIP[1] + 40, .4, p=(_TIP[0] - 110, _TIP[1] + 40, .3))],
      fx=[PULSE("w:grab", "#{p}lf", 1.2), TOOT("w:picks"), HIDE("w:munch!", "#{p}lf", "the leaf goes into his mouth"), ("face", "w:munch!", "tumble", "happy")],
      words=[("w:grab", "GRAB!", .3, .28, 1.0, "sun", (.5, .3), .9), ("w:munch!", "MUNCH!", .7, .26, 1.0, "pill", (.5, .42), .85)]),
    S("savanna", (TX + 260, 760, 1300), "Let's count the leaves. One, two, three! Yum, yum, yum!", part=1, q=True, tag="count the leaves", pcam=(TX + 300, 700, 1500), cam2=(TX + 260, 760, 1220), pcam2=(TX + 300, 700, 1420),
      props=[prop(f"l{k}", art3.leaf, TX + 250 + k * 210, TY + 10, .42, p=(TX + 230 + k * 150, TY + 10, .36)) for k in range(3)],
      fx=[PULSE("w:One,", "#{p}l0", 1.4), PULSE("w:two,", "#{p}l1", 1.4), PULSE("w:three!", "#{p}l2", 1.4), TSNIFF("w:Yum,:1", n=3),
          HIDE("w:Yum,:1", "#{p}l0"), HIDE("w:Yum,:2", "#{p}l1"), HIDE("w:yum!", "#{p}l2"), ("face", "w:Yum,:1", "tumble", "happy")],
      words=[("w:One,", "1", .56, .6, 1.0, "sun", (.25, .32), .9), ("w:two,", "2", .72, .6, 1.0, "sun", (.5, .32), .9), ("w:three!", "3", .88, .6, 1.0, "sun", (.75, .32), .9)]),
    S("zoo_eve", say="Make a long trunk with your arm. Swing, swing!", part=1, q=True, tag="swing your trunk", pause=2.8,
      fx=[("hop", "w:Make", "milo"), ("to", "w:Swing,", "#{p}milo", {"rotation": 10, "svgOrigin": "0 0", "duration": .4, "yoyo": True, "repeat": 5}, "Milo swings"), ("hop", "wait:1.2", "milo")],
      words=[("w:Swing,", "SWING!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 940)),
    S("savanna", W(TH, 1.08), "Say it with me. A trunk is a nose, and a lip!", part=1, q=True, tag="say it: nose and lip", pcam=W(THP, 1.04), cam2=W(TH, 1.0), pcam2=W(THP, 1.0),
      fx=[TSNIFF("w:trunk", n=1), ("face", 0.05, "tumble", "happy"), NOD("w:lip!", "tumble")], words=[("w:Say", "SAY IT!", .34, .28, 1.1, "sun", (.5, .32), .9)]),
    S("savanna", Q20(TB), "Quick check! What is an elephant's trunk? A nose, or a tail?", part=1, q=True, tag="question 1d", pause=3.2, pcam=TBP, cam2=W(Q20(TB), 1.2), pcam2=W(TBP, 1.15),
      fx=[TSNIFF("w:trunk?", n=2), ("to", "w:tail?", "#{p}tumble-tail", {"rotation": 14, "svgOrigin": "-268 -390", "duration": .3, "yoyo": True, "repeat": 3}, "his tail swishes"),
          ("signs", "w:nose,", ["NOSE", "TAIL"], 0, "wait:2.0")]),
    S("savanna", TB, "A nose! Great job, friends! Toot!", part=1, tag="great job 1", pcam=TBP, cam2=W(TB, .94), pcam2=W(TBP, .95),
      fx=[TOOT("w:Toot!"), ("face", 0.02, "tumble", "happy"), TFLAP("w:Great", n=2)], words=[("w:Great", "GREAT!", .6, .24, 1.2, "sun", (.5, .32), 1.0)]),
    # ---------------------------------------------------------------- PART 2: the camel (Sandy)
    S("wind", DCLUE, "Here is the second nose. It peeks over the sand. Look at the long, thin nostrils!", part=2, q=True, tag="nose 2", pcam=DCLUEP, cam2=W(DCLUE, .94), pcam2=W(DCLUEP, .95),
      hide=["sandy"], props=[CNOSE(), DUNE()], fx=[PULSE("w:nostrils!", "#{p}nz-nl", 1.2), PULSE("w:nostrils!", "#{p}nz-nr", 1.2), DRIFTX(0.1, "#{p}nz_w", 40, 9)],
      words=[("w:thin", "THIN!", .8, .3, 1.0, "sun", (.5, .62), .9)]),
    S("wind", W(DCLUE, 1.06), "Whoosh! Blowing sand! And the nose closes!", part=2, tag="the nose closes", pcam=W(DCLUEP, 1.04), cam2=W(DCLUE, .98), pcam2=W(DCLUEP, .98),
      hide=["sandy"], props=[CNOSE(), DUNE(), PUFF(), WIND()], fx=[BLOW(0.1), DRIFTX(0.1, "#{p}wd_w", 500, 5), SHUT("w:closes!")],
      words=[("w:Whoosh!", "WHOOSH!", .34, .26, 1.0, "sun", (.5, .56), .9), ("w:closes!", "CLOSED!", .74, .3, 1.0, "pill", (.5, .66), .85)]),
    S("wind", Q20(DCLUE), "Is it the camel? Or is it the monkey?", part=2, q=True, tag="question 2a", pause=3.2, pcam=DCLUEP, cam2=W(Q20(DCLUE), 1.2), pcam2=W(DCLUEP, 1.15),
      hide=["sandy"], props=[CNOSE(), DUNE(), PUFF()], fx=[BLOW(0.1, d=9.0), SHUT(0.05, d=.01), OPEN("w:camel?"), SHUT("w:monkey?"), ("signs", "w:camel?", ["CAMEL", "MONKEY"], 0, "wait:2.0")]),
    S("wind", SB, "It is the camel! Hello, Sandy!", part=2, tag="it is Sandy", pause=1.2, pcam=SBP, cam2=W(SB, 1.04), pcam2=W(SBP, 1.04),
      props=[DUNE()], fx=[HIDE("w:It", "#{p}du", "the dune moves away: it is Sandy"), ("face", 0.05, "sandy", "happy"), NOD("w:Sandy!", "sandy")],
      words=[("w:camel!", "CAMEL!", .5, .22, 1.1, "sun", (.5, .3), .9)]),
    S("paper_pink", BRD, "Here is the fun fact. A camel can close its nostrils, to keep the sand out!", part=2, tag="board: close the nostrils", pcam=(960, 640, 1700),
      props=[prop("nz", A.cnose, 960, 640, .85, p=(960, 700, .75)), prop("pf", art.sand_puffs, 960, 420, .7, p=(960, 500, .6))],
      fx=[BLOW(0.1, d=8.0), SHUT("w:close"), PULSE("w:out!", "#{p}nz", 1.06)],
      words=[("w:close", "CLOSE!", .5, .22, 1.0, "sun", (.5, .3), .9)]),
    S("paper_pink", W(BRD, .9), "Open. Closed! Open. Closed! No sand gets in.", part=2, tag="board: open, closed", pcam=(960, 640, 1550), cam2=W(BRD, .86),
      props=[prop("nz", A.cnose, 960, 640, .85, p=(960, 700, .75))],
      fx=[OPEN("w:Open.:1"), SHUT("w:Closed!:1"), OPEN("w:Open.:2"), SHUT("w:Closed!:2"), PULSE("w:sand", "#{p}nz", 1.06)],
      words=[("w:Open.:1", "OPEN", .3, .3, 1.0, "sun", (.3, .3), .8), ("w:Closed!:1", "CLOSED!", .7, .3, 1.0, "pill", (.7, .3), .8)]),
    S("zoo", say="Scrunch up your nose, like Sandy. Scrunch, scrunch!", part=2, q=True, tag="scrunch your nose", pause=2.8,
      fx=[("hop", "w:Scrunch:1", "milo"), ("hop", "w:Scrunch,", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Scrunch,", "SCRUNCH!", .78, .3, .9, "sun", (.5, .33), .8)], **MILO("zoo", 940)),
    S("wind", Q20(SB), "Hmm. When does Sandy close her nose? When it is windy, or when she eats?", part=2, q=True, tag="question 2b", pause=3.2, pcam=SBP, cam2=W(Q20(SB), 1.2), pcam2=W(SBP, 1.15),
      props=[PUFF("pq", 1100, 380, .7)], fx=[BLOW(0.1, "#{p}pq_w", 600, 10.0), NOD("w:close", "sandy"), ("signs", "w:windy,", ["WINDY", "EATING"], 0, "wait:2.0")]),
    S("wind", SH, "When it is windy! Whoosh! Her nose closes tight.", part=2, tag="windy: close", pcam=SHP, cam2=W(SH, .92), pcam2=W(SHP, .94),
      props=[PUFF("pw", 1100, 520, .7), WIND("ww", 760, 470, 1.0)], fx=[BLOW(0.1, "#{p}pw_w", 600, 6.0), DRIFTX(0.1, "#{p}ww_w", 400, 4), SNOSE("w:closes"), BLINK("w:Whoosh!")],
      words=[("w:Whoosh!", "WHOOSH!", .34, .28, 1.0, "sun", (.5, .3), .9)]),
    S("wind", SB, "The wind stops. Her nose opens. Ahh!", part=2, tag="the wind stops", pcam=SBP, cam2=W(SB, .94), pcam2=W(SBP, .95),
      fx=[SNOSE(0.02, k=.15), SNOSE("w:opens", k=1), ("face", "w:Ahh!", "sandy", "happy"), NOD("w:Ahh!", "sandy"),
          ("to", "w:wind", "#{p}sandy_w", {"x": "+=120", "duration": 2.0, "ease": "sine.inOut"}, "Sandy steps along")],
      words=[("w:opens", "OPEN!", .3, .3, 1.0, "sun", (.5, .3), .9)]),
    S("wind", Q20(SH), "Hmm. What keeps the sand out of her eyes? Long eyelashes, or a hat?", part=2, q=True, tag="question 2c", pause=3.2, pcam=SHP, cam2=W(Q20(SH), 1.2), pcam2=W(SHP, 1.15),
      props=[PUFF("pe", 1100, 420, .6)], fx=[BLOW(0.1, "#{p}pe_w", 500, 10.0), BLINK("w:eyes?"), ("signs", "w:eyelashes,", ["LASHES", "HAT"], 0, "wait:2.0")]),
    S("paper_blue", BRD, "Long eyelashes! They keep the blowing sand out of her eyes. Blink!", part=2, tag="board: long eyelashes", pcam=(960, 640, 1700),
      props=[prop("ec", A.eyecard, 960, 620, 1.3, p=(960, 700, 1.1)), prop("pf", art.sand_puffs, 960, 420, .7, p=(960, 500, .6))],
      fx=[BLOW(0.1, d=8.0), PULSE("w:eyelashes!", "#{p}ec", 1.1), SHOW("w:Blink!", "#{p}ece-lid", "the eye blinks"), HIDE("wait:0.4", "#{p}ece-lid", "")],
      words=[("w:eyelashes!", "LASHES!", .5, .22, 1.0, "sun", (.5, .3), .9)]),
    S("zoo_eve", say="Blink your eyes, like Sandy. Blink, blink, blink!", part=2, q=True, tag="blink like Sandy", pause=2.8,
      fx=[("hop", "w:Blink:1", "milo"), ("hop", "w:blink,", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Blink,:1", "BLINK!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 940)),
    S("wind", W(SH, 1.08), "Say it with me. A camel can close its nose!", part=2, q=True, tag="say it: close its nose", pcam=W(SHP, 1.04), cam2=W(SH, 1.0), pcam2=W(SHP, 1.0),
      fx=[SNOSE("w:close", k=.15), SNOSE("w:nose!", k=1), ("face", 0.05, "sandy", "happy")], words=[("w:Say", "SAY IT!", .34, .28, 1.1, "sun", (.5, .32), .9)]),
    S("wind", Q20(SB), "Quick check! Can a camel close its nose? Yes, or no?", part=2, q=True, tag="question 2d", pause=3.2, pcam=SBP, cam2=W(Q20(SB), 1.2), pcam2=W(SBP, 1.15),
      props=[PUFF("pd", 1100, 380, .7)], fx=[BLOW(0.1, "#{p}pd_w", 600, 10.0), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("wind", SB, "Yes! Super, friends!", part=2, tag="super 2", pcam=SBP, cam2=W(SB, .94), pcam2=W(SBP, .95),
      fx=[("face", 0.02, "sandy", "happy"), NOD("w:Super,", "sandy"), SNOSE("w:Yes!", k=.15), SNOSE("w:friends!", k=1)],
      words=[("w:Super,", "SUPER!", .62, .24, 1.2, "sun", (.5, .32), 1.0)]),
    # ---------------------------------------------------------------- PART 3: the polar bear (Poppy)
    S("arctic", BCLUE, "Here is the third nose. It is big and black, and it peeks over the snow. Sniff, sniff!", part=3, q=True, tag="nose 3", pcam=BCLUEP, cam2=W(BCLUE, .94), pcam2=W(BCLUEP, .95),
      hide=["bear"], props=[BNOSE(), BANK(), SNIFF("sd", BX - 60, 420, .6, True)],
      fx=[PULSE("w:black,", "#{p}bn", 1.1), SHOW("w:Sniff,", "#{p}sd_w", "sniff lines show"), AIR("w:Sniff,", "#{p}sd", 2), PULSE("w:Sniff,", "#{p}bn", 1.08, 2), DRIFTX(0.1, "#{p}bn_w", 40, 9)],
      words=[("w:black,", "BLACK!", .8, .3, 1.0, "sun", (.5, .62), .9)]),
    S("arctic", Q20(BCLUE), "Is it the zebra? Or is it the polar bear?", part=3, q=True, tag="question 3a", pause=3.2, pcam=BCLUEP, cam2=W(Q20(BCLUE), 1.2), pcam2=W(BCLUEP, 1.15),
      hide=["bear"], props=[BNOSE(), BANK()], fx=[PULSE(0.3, "#{p}bn", 1.08, 4), ("signs", "w:zebra?", ["ZEBRA", "POLAR BEAR"], 1, "wait:2.0")]),
    S("arctic", BB, "It is the polar bear! Hello, Poppy!", part=3, tag="it is Poppy", pause=1.2, pcam=BBP, cam2=W(BB, 1.04), pcam2=W(BBP, 1.04),
      props=[BANK()], fx=[HIDE("w:It", "#{p}bk", "the snow bank goes: it is Poppy"), ("face", 0.05, "bear", "happy"), NOD("w:Poppy!", "bear")],
      words=[("w:polar", "POLAR BEAR!", .5, .22, .9, "sun", (.5, .3), .8)]),
    S("arctic", BHC, "Here is the fun fact. A polar bear has a black nose, and a very strong sense of smell!", part=3, tag="a super nose", pcam=BHCP, cam2=W(BHC, .92), pcam2=W(BHCP, .94),
      props=[SMELL("se", _BH[0] + 260, _BH[1] + 40, .7, True)], fx=[("face", 0.05, "bear", "happy"), SHOW("w:smell!", "#{p}se_w", "smell lines show"), WAVY("w:smell!", "#{p}se", 3), BSNIFF("w:strong", n=2)],
      words=[("w:black", "BLACK NOSE!", .3, .28, .9, "sun", (.5, .3), .8)]),
    S("arctic", W(BHC, .9), "Look at her nose. It is black, like a shiny button. Boop!", part=3, tag="a black nose", pcam=W(BHCP, .92), cam2=W(BHC, .82), pcam2=W(BHCP, .86),
      fx=[("face", 0.05, "bear", "happy"), PULSE("w:black,", "#{p}bear-neck", 1.03), NOD("w:Boop!", "bear")],
      words=[("w:Boop!", "BOOP!", .3, .28, 1.1, "sun", (.5, .3), .9)]),
    S("arctic", W(BB, .94), "Sniff, sniff! Poppy sniffs the wind, and follows her nose.", part=3, tag="sniffs the wind", pcam=BBP, cam2=W(BB, 1.0), pcam2=W(BBP, 1.0),
      props=[prop("wa", art3.wind, BX + 380, 380, 1.0, p=(BX + 200, 420, .9)), SNIFF("sf", _BN[0], _BN[1], .55, fl=True)],
      fx=[DRIFTX(0.1, "#{p}wa_w", -260, 6), AIR(0.2, "#{p}sf", 3), HIDE("w:follows", "#{p}sf_w", "the sniff lines go"), BSNIFF("w:Sniff,:1", n=3), ("to", "w:follows", "#{p}bear_w", {"x": "+=140", "duration": 2.0, "ease": "sine.inOut"}, "Poppy walks after the smell")],
      words=[("w:wind,", "WIND!", .34, .3, 1.0, "sun", (.5, .3), .9)]),
    S("arctic", Q20(BB), "Hmm. Can Poppy smell food far, far away? Yes, or no?", part=3, q=True, tag="question 3b", pause=3.2, pcam=BBP, cam2=W(Q20(BB), 1.2), pcam2=W(BBP, 1.15),
      fx=[BSNIFF("w:smell", n=2), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("arctic", (960, 600, 1920), "Yes! Far, far away, across the snow. Poppy can smell it!", part=3, tag="far far away", pcam=(1100, 560, 2300), cam2=(960, 590, 1990), pcam2=(1100, 560, 2380),
      move={"bear": (560, BY, .8)}, props=[SMELL("sg", 1640, 760, .7)],
      fx=[WAVY(0.1, "#{p}sg", 7), ("walk", "w:Far,", "bear", 300, 3.0), BSNIFF("w:smell", n=2)],
      words=[("w:Far,", "FAR, FAR!", .62, .3, 1.0, "sun", (.5, .3), .9)]),
    S("zoo", say="Sniff the air, like Poppy. Sniff, sniff!", part=3, q=True, tag="sniff like Poppy", pause=2.8,
      fx=[("hop", "w:Sniff:1", "milo"), ("hop", "w:Sniff,", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Sniff,", "SNIFF!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo", 940)),
    S("arctic", Q20(BB), "Hmm. Can she smell food under the snow? Yes, or no?", part=3, q=True, tag="question 3c", pause=3.2, pcam=BBP, cam2=W(Q20(BB), 1.2), pcam2=W(BBP, 1.15),
      props=[prop("mn", lambda q: A.snowdome(q, 420, 160), BX + 400, BY + 30, 1.0, p=(BX + 300, BY + 30, .8))], fx=[BSNIFF("w:smell", n=2), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("arctic", W(BB, .94), "Yes! Even under the snow. Sniff, sniff! Here it is!", part=3, tag="under the snow", pcam=BBP, cam2=W(BB, .9), pcam2=W(BBP, .92),
      props=[prop("mn", lambda q: A.snowdome(q, 420, 160), BX + 400, BY + 30, 1.0, p=(BX + 300, BY + 30, .8)), prop("sh", A.smell, BX + 400, BY - 80, .6, True, p=(BX + 300, BY - 70, .5))],
      fx=[SHOW("w:under", "#{p}sh_w", "smell lines rise from the snow"), WAVY("w:under", "#{p}sh", 5), BSNIFF("w:Sniff,:1", n=2), ("face", "w:Here", "bear", "happy"), NOD("w:Here", "bear")],
      words=[("w:under", "UNDER THE SNOW!", .5, .24, .8, "sun", (.5, .3), .7)]),
    S("arctic", BHC, "Let's count Poppy's sniffs. One, two, three!", part=3, q=True, tag="count the sniffs", pcam=BHCP, cam2=W(BHC, .94), pcam2=W(BHCP, .95),
      props=[SNIFF("sk", _BN[0], _BN[1], .55, True, True)],
      fx=[SHOW("w:One,", "#{p}sk_w", "sniff lines"), BSNIFF("w:One,", n=1), BSNIFF("w:two,", n=1), BSNIFF("w:three!", n=1), AIR("w:One,", "#{p}sk", 3)],
      words=[("w:One,", "1", .3, .22, 1.0, "sun", (.25, .3), .9), ("w:two,", "2", .39, .22, 1.0, "sun", (.5, .3), .9), ("w:three!", "3", .48, .22, 1.0, "sun", (.75, .3), .9)]),
    S("arctic", W(BHC, 1.08), "Say it with me. A polar bear has a super nose!", part=3, q=True, tag="say it: a super nose", pcam=W(BHCP, 1.04), cam2=W(BHC, 1.0), pcam2=W(BHCP, 1.0),
      fx=[BSNIFF("w:super", n=1), ("face", 0.05, "bear", "happy")], words=[("w:Say", "SAY IT!", .34, .28, 1.1, "sun", (.5, .32), .9)]),
    S("arctic", Q20(BB), "Quick check! What color is a polar bear's nose? Black, or pink?", part=3, q=True, tag="question 3d", pause=3.2, pcam=BBP, cam2=W(Q20(BB), 1.2), pcam2=W(BBP, 1.15),
      fx=[BSNIFF("w:nose?", n=2), ("signs", "w:Black,", ["BLACK", "PINK"], 0, "wait:2.0")]),
    S("arctic", BB, "Black! A big black nose. You remembered! Hooray!", part=3, tag="you remembered", pcam=BBP, cam2=W(BB, .94), pcam2=W(BBP, .95),
      fx=[("face", 0.02, "bear", "happy"), NOD("w:remembered!", "bear"), BSNIFF("w:Hooray!", n=1)], words=[("w:remembered!", "YES!", .5, .22, 1.3, "sun", (.5, .3), 1.0)]),
    # ---------------------------------------------------------------- QUIZ
    S("zoo_eve", WIDE, "A trunk, a nose that closes, and a super sniffer! Now it is quiz time!", part=4, tag="quiz time", cam2=(960, 560, 1860), pcam=(960, 560, 1800),
      words=[("w:quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:quiz", "milo", 2)]),
    S("paper", (960, 560, 1500), "Whose nose is a long trunk? The elephant, or the bear?", part=4, q=True, tag="quiz 1", pause=3.2, pcam=(960, 500, 2000), cam2=(960, 560, 1800),
      props=[prop("k1", A.trunkpeek, 820, 700, .9, p=(800, 600, .8))], fx=[CURL(0.1, "#{p}k1-cu", 7), DRIFTX(0.1, "#{p}k1_w", 200, 9), ("signs", "w:elephant,", ["ELEPHANT", "BEAR"], 0, "wait:2.0")]),
    S("savanna", TB, "The elephant! Toot!", part=4, tag="quiz 1: the elephant", pcam=TBP, cam2=W(TB, .94), fx=[TOOT("w:Toot!"), ("face", 0.05, "tumble", "happy")],
      words=[("w:elephant!", "ELEPHANT!", .5, .22, 1.1, "sun", (.5, .3), 1.0)]),
    S("paper", (960, 560, 1500), "Whose nose can close to keep out the sand? The camel, or the elephant?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=(960, 500, 2000), cam2=(960, 560, 1800),
      props=[prop("k2", A.cnose, 960, 660, .7, p=(960, 620, .6)), prop("pf", art.sand_puffs, 960, 420, .7, p=(960, 400, .6))],
      fx=[BLOW(0.1, d=10.0), SHUT("w:close", "#{p}k2-nl,#{p}k2-nr"), OPEN("w:camel,", "#{p}k2-nl,#{p}k2-nr"), SHUT("w:elephant?", "#{p}k2-nl,#{p}k2-nr"), ("signs", "w:camel,", ["CAMEL", "ELEPHANT"], 0, "wait:2.0")]),
    S("wind", SB, "The camel! Close it tight!", part=4, tag="quiz 2: the camel", pcam=SBP, cam2=W(SB, .94), fx=[SNOSE("w:Close", k=.15), ("face", 0.05, "sandy", "happy"), NOD("w:camel!", "sandy")],
      words=[("w:camel!", "CAMEL!", .6, .24, 1.1, "sun", (.5, .3), 1.0)]),
    S("paper", (960, 560, 1500), "Whose nose smells food under the snow? The polar bear, or the camel?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=(960, 500, 2000), cam2=(960, 560, 1800),
      props=[prop("k3", A27.nose, 900, 660, .7, p=(960, 620, .6)), SMELL("sq", 1300, 560, .8)], fx=[WAVY(0.1, "#{p}sq", 9), DRIFTX(0.1, "#{p}k3_w", 160, 9), ("signs", "w:polar", ["POLAR BEAR", "CAMEL"], 0, "wait:2.0")]),
    S("arctic", BB, "The polar bear! Sniff, sniff!", part=4, tag="quiz 3: the polar bear", pcam=BBP, cam2=W(BB, .94), fx=[BSNIFF("w:Sniff,:1", n=2), ("face", 0.05, "bear", "happy")],
      words=[("w:polar", "POLAR BEAR!", .5, .22, .9, "sun", (.5, .3), .8)]),
    # ---------------------------------------------------------------- RECAP + GOODBYE + LIKE AND SUBSCRIBE
    S("paper", (960, 600, 1900), "A trunk to sniff and grab, a nose that closes, and a super sniffer. You guessed all three noses!", part=4, tag="recap",
      pcam=(960, 700, 2500), cam2=(960, 610, 1980),
      actors=[("rt", "tumble", 230, 930, .5), ("rs", "calf", 800, 930, .48), ("rb", "bear", 1420, 930, .72)],
      fx=[TSNIFF("w:sniff", "rt", 1), PULSE("w:closes,", "#{p}rs_w", 1.06), PULSE("w:sniffer.", "#{p}rb_w", 1.06), ("face", "w:guessed", "rt", "happy"), ("face", "w:guessed", "rs", "happy"), ("face", "w:guessed", "rb", "happy")],
      words=[("w:trunk", "1", .2, .3, 1.0, "sun", (.18, .2), .9), ("w:closes,", "2", .5, .3, 1.0, "sun", (.18, .5), .9), ("w:sniffer.", "3", .82, .3, 1.0, "sun", (.18, .78), .9)]),
    S("zoo", (960, 600, 1920), "Thank you, Tumble, Sandy and Poppy! Next time, guess with me again!", part=4, tag="goodbye friends", pcam=(960, 640, 2400), cam2=(960, 590, 1990),
      hide=["milo"], actors=[("gt", "tumble", 420, 935, .55), ("gs", "calf", 1000, 935, .5), ("gb", "bear", 1500, 935, .72)],
      fx=[TOOT("w:Tumble,", "gt"), NOD("w:Sandy", "gs"), NOD("w:Poppy!", "gb"), ("face", 0.02, "gt", "happy"), ("face", 0.02, "gs", "happy"), ("face", 0.02, "gb", "happy")],
      words=[("w:Next", "SEE YOU!", .5, .24, 1.0, "sun", (.5, .3), .9)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, part=4, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .2, .72, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

# Shorts: the first frame shows the mystery nose itself, large, with the question band; a plain cut into the part
SHORTS = [
    {"id": "zc_ep36_short1", "title": "Whose Long Nose Is This? Guess With Milo", "band": ("WHOSE LONG", "NOSE?"), "thumb_text": "TRUNK!", "part": 1,
     "extra_first": [S("savanna", (1250, 640, 1000), "A long nose is peeking out from behind the rock! Can you guess whose?", part=1, q=True, tag="hook: whose long nose?", pcam=(1330, 640, 1100), pcam2=(1330, 640, 1040), cam2=(1250, 640, 940),
                       hide=["tumble"], props=[TRUNK(), ROCK()], fx=[CURL(0.1, n=5), TIPS(0.8, n=3)],
                       words=[("w:whose?", "?", .8, .24, 1.8, "sun", (.75, .3), 1.5)])]},
    {"id": "zc_ep36_short2", "title": "Whose Nose Closes in the Sand? Guess With Milo", "band": ("WHOSE NOSE", "CLOSES?"), "thumb_text": "WHOOSH!", "part": 2,
     "extra_first": [S("wind", (1000, 450, 1000), "A nose closes in the blowing sand! Can you guess whose?", part=2, q=True, tag="hook: whose nose closes?", pcam=(1000, 500, 1100), pcam2=(1000, 500, 1040), cam2=(1000, 450, 940),
                       hide=["sandy"], props=[CNOSE(), DUNE(), PUFF(), WIND()], fx=[BLOW(0.1), DRIFTX(0.1, "#{p}wd_w", 500, 5), SHUT("w:closes"), OPEN("w:guess")],
                       words=[("w:whose?", "?", .8, .24, 1.8, "sun", (.75, .3), 1.5)])]},
    {"id": "zc_ep36_short3", "title": "Whose Black Nose Is in the Snow? Guess With Milo", "band": ("WHOSE BLACK", "NOSE?"), "thumb_text": "SNIFF SNIFF!", "part": 3,
     "extra_first": [S("arctic", (1040, 500, 1000), "A black nose is sniffing over the snow! Can you guess whose?", part=3, q=True, tag="hook: whose black nose?", pcam=(1040, 540, 1100), pcam2=(1040, 540, 1040), cam2=(1040, 500, 940),
                       hide=["bear"], props=[BNOSE(), BANK(), SNIFF("sz", BX - 60, 420, .6)], fx=[AIR(0.1, "#{p}sz", 4), PULSE(0.4, "#{p}bn", 1.08, 3)],
                       words=[("w:whose?", "?", .8, .24, 1.8, "sun", (.75, .3), 1.5)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep36": {"place": "savanna", "cam": (1150, 720, 1150), "props": [(A.trunkpeek, TX + 480, 820, 1.0), (A.boulder, TX + 60, TY + 24, 1.0)],
                "actors": [("milo", 1590, 880, .66, True, "")], "words": [("SNIFF!", 560, 210, 200, "sun")]},
    "zc_ep36_short1": {"place": "savanna", "cam": (1300, 700, 1100), "props": [(A.trunkpeek, TX + 480, 820, 1.0), (A.boulder, TX + 60, TY + 24, 1.0)], "words": [("TRUNK!", 540, 1640, 190, "sun")]},
    "zc_ep36_short2": {"place": "wind", "cam": (1000, 560, 1000), "props": [(A.cnose, SX + 100, 420, .7), (lambda q: A12.dune_mound(q, 1500, 700), SX + 100, SY + 60, 1.0)], "words": [("WHOOSH!", 540, 1640, 190, "sun")]},
    "zc_ep36_short3": {"place": "arctic", "cam": (1040, 560, 1000), "props": [(A27.nose, BX + 80, 390, .7), (lambda q: A12.snow_bank(q, 1600, 600), BX + 40, BY + 60, 1.0)], "words": [("SNIFF SNIFF!", 540, 1640, 150, "sun")]},
}
