"""zc_ep37: "Why Do Giraffes Have Such Long Necks?" - a cartoon fact lesson (2D, Savanna week: Gigi the giraffe and Tumble the baby elephant;
docs/CARTOON_RUN.md "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE", "A fact lesson and its three Shorts"), with the 3D
music-and-sync process ("beat"). Cold open on the promise and the animal DOING the title's thing (IMPROVE Dec 7): Gigi's long neck goes all the
way up to the top of the tall acacia and she munches the leaves there: "Why does a giraffe have such a long, long neck? Look! It goes all the
way up to the top of the tree!", answer signs inside the first 15 s. Milo says his name once after the hook; the main intro right after the hook
and again as the last four shots, both entering on a cut (IMPROVE Dec 7); no iris in the lesson's own shots; Milo's like-and-subscribe goodbye
right before the closing intro, the goodbye before it without "Bye-bye". Three parts, each cut whole into one Short:
1. high leaves: giraffes are the tallest animals on land; the long neck reaches leaves high in the trees that most animals can't reach (Tumble
   can't); acacia leaves are their favourite,
2. seven bones: a giraffe's neck has seven bones, the same number as yours; each of its bones is much longer than ours,
3. the tongue and seeing far: a long, dark blue and purple tongue pulls the leaves off the branches; up high, the long neck lets her see far away.
Quiz with three questions, recap, goodbye, the like-and-subscribe line, the intro.

FACTS, read at the source on Dec 9 2026, about 2:10-2:15 AM ET (pages read by the session's page reader, all loaded fully; quoted verbatim, each
under 125 characters):
 [PZ]   Perth Zoo, Giraffe (perthzoo.wa.gov.au/animal/giraffe): "The Giraffe is the tallest land animal on earth";  "a long neck that contains
   only seven vertebrae (just like humans!)";  "Because of their long necks they are able to eat the leaves from taller trees";  "such as acacia and wild
   apricot";  "They have a long, strong tongue which is used to pull leaves from branches and is about 45 cm long."
 [AZ]   Auckland Zoo, Giraffe (aucklandzoo.co.nz/animals/giraffe): "which surprisingly has just seven vertebrae - the same as a human neck!";
   "Their long necks also help giraffe to reach the highest leaves to feed on.";  "A giraffe's tongue is up to 45cm long and is blue/black in
   colour.";  "With their long necks, giraffe can see potential predators up to 1km away and warn the others."
 [BZ]   Bristol Zoo, 7 amazing facts about giraffes (bristolzoo.org.uk/news/7-amazing-facts-about-giraffes): "giraffes are the world's tallest
   mammals and living land animals";  "they have the same number of vertebrae in their neck as humans";  "They use their long necks to reach the
   leaves and buds in the treetops";  "their favourite food is the acacia tree";  "A giraffe's tongue is typically dark purple, blue, or black
   towards the front";  "to pull down leaves growing way up high".
 [LAZ]  Los Angeles Zoo, Masai giraffe (lazoo.org): "Like humans, giraffes have seven neck vertebrae, although each neck bone may be over 10 inches
   long.";  "enable them to eat leaves, flowers, and twigs that most animals cannot reach";  "Giraffes' prehensile tongues measure about 18 inches
   long";  "A giraffe's tongue is shades of purple, blue, and black".
 [TZ]   Taronga Zoo, Giraffe (taronga.org.au): "Giraffes have the same number of vertebrae as humans (7) but their bones are much longer than ours.";
   "Giraffes eat shoots and leaves, mainly from acacia trees.";  "Giraffes have great eyesight and can see clearly up to 2km away."
 [SDZL] SDZWA Library, Giraffe fact sheet, Characteristics and Diet: "Each of these vertebra is greatly elongated";  "Long prehensile tongue";
   "Acacia spp. are favored in all locations.";  "Browsers: eat leaves and young shoots."
 [PBS]  PBS Nature, Giraffe fact sheet: "is the tallest living land animal";  "Acacia trees host their favorite leaves."
 [ZSL]  ZSL Whipsnade Zoo, Giraffe: "Giraffes have the same number of bones in the neck as we do - seven."
 Said as: giraffes are the tallest animals on land [PZ, BZ, PBS]; the long neck reaches the leaves high up in the trees [PZ, AZ, BZ], where most
 animals can't reach [LAZ]; their favourite leaves grow on the acacia tree [BZ, PBS, TZ, SDZL]; a giraffe's neck has seven bones [PZ, AZ, BZ, LAZ,
 TZ, ZSL], the same number as yours [PZ, AZ, BZ, LAZ, TZ, ZSL]; each of its bones is much longer than ours [TZ, LAZ, SDZL]; a long tongue [PZ, AZ,
 LAZ], dark blue and purple [AZ, BZ, LAZ], that grabs the leaves and pulls them off [PZ, BZ, SDZL/LAZ "prehensile"]; the long neck lets her see
 far, far away [AZ, TZ].
 Read but NOT said: numbers (heights, 45-53 cm or 18 inches of tongue, 10 inches or 30 cm per bone, 1-2 km of sight: the pages differ and the
 numbers mean little at ages 2-6), predators and warning the others (not for this age), the sunscreen idea for the tongue's colour (PBS says
 "believed"), the elephant also feeding high (SDZL), lips.
 Kid safety: nobody is hurt, lost, scared or stuck; Tumble can't reach the leaves and that is fine (Gigi can, and he eats the low ones). Copy-me
 moves on the spot: stretch your neck up tall, touch your neck gently, stick out your tongue, hand over your eyes and look far away.
 Gigi is a girl, Tumble a boy. Spelling "color", "favorite" (IMPROVE Dec 8).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, art3, kit
import art_zc_ep11            # registers the giraffe rig (kit points too)
import art_za_ep21 as A21     # the tall acacia, the water hole, the leaves, the tongue, the zebra herd (read only)
import art_zc_ep37 as A       # neckbones, kidneck, lookline, tongue_l
from kit import Kit, prop, W
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption band
    (as zc_ep36: no word left of fx .3 above fy .3; words between fy .2 and .78, placed from the LAST camera of a push-in)."""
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


EP = {"id": "zc_ep37", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "title": "Why Do Giraffes Have Such Long Necks?", "thumb_text": "SO TALL!",
      "description": ("Why do giraffes have such long necks? Look! Gigi the giraffe's neck goes all the way up to the top of the tree! Find out three "
                      "secrets of a giraffe's long neck with Milo the bluebird and Tumble the baby elephant: a gentle animal lesson for ages 2-6, "
                      "with answer signs, thinking time, moves to copy and a quiz at the end.\n"
                      "Kids learn that giraffes are the tallest animals on land and their long necks reach leaves high up in the trees, where "
                      "most animals can't reach, and that their favorite leaves grow on the acacia tree; that a giraffe's neck has seven bones, "
                      "the same number as ours, but each one is much longer; and that a giraffe has a long, dark blue and purple tongue to pull "
                      "the leaves off the branches, and can see far, far away from up high.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nPerth Zoo (Giraffe); Auckland Zoo (Giraffe); Bristol Zoo (7 amazing facts about giraffes); Los "
                      "Angeles Zoo (Masai giraffe); Taronga Zoo (Giraffe); San Diego Zoo Wildlife Alliance Library (Giraffe fact sheet); PBS Nature "
                      "(Giraffe fact sheet); ZSL Whipsnade Zoo (Giraffe)."),
      "tags": ["why do giraffes have long necks", "giraffe for kids", "giraffe facts for kids", "giraffe neck", "giraffe tongue", "tallest animal",
               "savanna animals for kids", "animal facts for kids", "learning videos for toddlers", "preschool", "Milo the bluebird", "The Animated Zoo"]}

# ------------------------------------------------------------------ stages
GND = 930
GS = .62
GX = 1500                                   # Gigi at the acacia (facing left; the tree trunk behind her rump, not between her legs): head about (1271, 304), mouth about (1227, 341)
VX = 800                                    # Gigi on the open savanna (facing right): head about (1029, 304), mouth about (1073, 341)
STAGES = {
    "acacia": [("tumble", "tumble", 520, GND, .55), ("gigi", "giraffe", GX, GND, GS, True)],
    "savanna": [("gigi", "giraffe", VX, GND, GS), ("tumble", "tumble", 1500, 935, .5, True)],
    "waterhole": [("tumble", "tumble", 420, 925, .55), ("gigi", "giraffe", 1600, 920, .6, True)],
    "zoo": [("milo", "milo", 960, 940, 1.1)], "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    "paper": [], "paper_blue": [], "paper_pink": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))
Q20 = lambda c: W(c, 1.2)                                   # a question's slow pull-out (20%)

_AM = (GX - 440 * GS, GND - 950 * GS)                        # Gigi's mouth at the acacia
_VM = (VX + 440 * GS, GND - 950 * GS)                        # Gigi's mouth on the savanna
_VE = (VX + 352 * GS, GND - 1026 * GS)                       # Gigi's eye on the savanna


def PULSE(at, sel, k=1.2, n=1, o="50% 50%"): return ("to", at, sel, {"scale": k, "transformOrigin": o, "duration": .2, "yoyo": True, "repeat": 2 * n - 1}, "a picture pulses")
def SHOW(at, sel, what="it shows"): return ("to", at, sel, {"opacity": 1, "duration": .25}, what)
def HIDE(at, sel, what="it goes"): return ("to", at, sel, {"opacity": 0, "duration": .3}, what)
def NOD(at, who): return ("nod", at, who)
def MUNCH(at, who="gigi", n=6): return ("to", at, "#{p}%s-jaw" % who, {"opacity": 1, "y": 9, "duration": .19, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "%s munches" % who)
def NECK(at, who="gigi", deg=-8, d=.6, n=1):    # Gigi stretches her neck up (-) or bends it down (+), and back
    return ("to", at, "#{p}%s-neck" % who, {"rotation": deg, "svgOrigin": "150 -540", "duration": d, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "%s moves her long neck" % who)
def SHAKE(at, sel, n=5): return ("to", at, sel, {"y": 8, "duration": .2, "yoyo": True, "repeat": 2 * n - 1}, "the leaves shake")
def REACH(at, who="tumble", n=2):             # Tumble lifts his trunk up as high as it goes
    return ("to", at, "#{p}%s-trunk" % who, {"rotation": -100, "svgOrigin": "392 -430", "duration": .45, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, "Tumble stretches his trunk up")
def TIPTOE(at, who="tumble", n=2): return ("to", at, "#{p}%s" % who, {"y": "-=22", "duration": .4, "yoyo": True, "repeat": 2 * n - 1}, "Tumble stands on his tiptoes")
def TFLAP(at, who="tumble", n=2): return ("to", at, f"#{{p}}{who}-ear", {"rotation": -22, "svgOrigin": "250 -590", "duration": .17, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{who} flaps an ear")
def DRIFTX(at, sel, dx=80, d=8.0): return ("to", at, sel, {"x": f"+={dx}", "duration": d, "ease": "none"}, "it drifts")


# ------------------------------------------------------------------ props
LEAVES_A = lambda nm="lv", hid=False: prop(nm, A21.leaves, 820, 352, .6, hid, p=(820, 352, .6))                 # the high branch at Gigi's mouth (acacia)
TONGUE_A = lambda nm="tg", hid=True: prop(nm, A.tongue_l, _AM[0] - 4, _AM[1] - 2, 1.0, hid, p=(_AM[0] - 4, _AM[1] - 2, 1.0))
LEAVES_V = lambda nm="lw", hid=False: prop(nm, lambda q: f'<g id="{q}"><g transform="scale(-1 1)">{A21.leaves(q + "-in")}</g></g>', 1500, 355, .6, hid, p=(1500, 355, .6))
TONGUE_V = lambda nm="tv", hid=True: prop(nm, A.tongue_r, _VM[0] + 4, _VM[1] - 2, 1.0, hid, p=(_VM[0] + 4, _VM[1] - 2, 1.0))
HERD = lambda nm="hd", x=1640, y=800, s=.26: prop(nm, A21.herdline, x, y, s, p=(x - 120, y, s))
NB = (760, 1000, .9)
NBC = (800, 900, .85)                       # the counting shot: the card higher, so the bottom numbers stay apart                        # the neck-bones card alone on a board
NBP = (880, 1180, .75)

# cameras (16:9: (x, y, width); 9:16: (x, y, height))
HOOK = (1200, 540, 1420); HOOKP = (1250, 560, 1500)                                   # Gigi's neck up to the top of the acacia
GH = C("acacia", "gigi", "head", 860, -120, 80); GHP = V("acacia", "gigi", "head", 1250, -100, 120)       # Gigi's head and the high leaves
GA = (1150, 560, 1560); GAP = WV("acacia", ["gigi"], floor=.74, top=.42, pad=.06)     # Gigi whole at the acacia
TR = (760, 600, 1400); TRP = (800, 560, 1900)                                          # Tumble under the high leaves
VB = (VX + 300, 560, 1500); VBP = WV("savanna", ["gigi"], floor=.74, top=.42, pad=.06)  # Gigi whole on the savanna
VH = C("savanna", "gigi", "head", 860, -80, -20); VHP = V("savanna", "gigi", "head", 1250, -60, 120)        # Gigi's head on the savanna
BRD = (960, 600, 1800); BRDP = (960, 640, 1900)                                        # a picture board


def NUMS(card, cam, pcam, sizes=1.0, first="w:One,"):
    """The seven counting words beside the seven bones of a neckbones card: 1 .. 7, each left of its bone, in both views."""
    x, y, s = card; out = []
    for k in range(7):
        bx = -90 + 240 * (k + .5) / 7; by = -20 - 620 * (k + .5) / 7
        X, Y = x + (bx - 210) * s, y + by * s
        fx = .5 + (X - cam[0]) / cam[2]; fy = .5 + (Y - cam[1]) / (cam[2] * 9 / 16)
        out.append((fx, fy))
    return out


SHOTS = [
    # ---------------------------------------------------------------- HOOK (cold open on the promise: Gigi's long neck up to the treetop, munching)
    S("acacia", HOOK, "Why does a giraffe have such a long, long neck? Look! It goes all the way up to the top of the tree!", q=True, tag="hook: the long neck",
      pcam=HOOKP, cam2=W(HOOK, .92), pcam2=W(HOOKP, .94), hide=["tumble"], props=[LEAVES_A()],
      fx=[MUNCH(0.1, n=10), NECK("w:Look!", deg=-6, d=.8), SHAKE(0.3, "#{p}lv", 8)],
      words=[("w:neck?", "?", .3, .58, 1.6, "sun", (.3, .3), 1.3)]),
    S("acacia", Q20(HOOK), "Is her neck long, or short? What do you think?", q=True, tag="hook: long or short?", pause=3.2, pcam=W(HOOKP, 1.05), cam2=W(Q20(HOOK), 1.2), pcam2=W(HOOKP, 1.2),
      hide=["tumble"], props=[LEAVES_A()], fx=[MUNCH(0.1, n=12), SHAKE(0.3, "#{p}lv", 10), ("signs", "w:long,", ["LONG", "SHORT"], 0, "wait:2.0")]),
    S("zoo_eve", say="Long! I'm Milo the bluebird. Let's find out why!", q=True, tag="hook: Milo", fx=[("hop", "w:Long!", "milo"), ("hop", "w:why!", "milo")],
      words=[("w:why!", "WHY?", .8, .2, 1.0, "sun", (.5, .33), .9)], **MILO("zoo_eve", 900)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # IMPROVE Dec 7: both intros enter on a cut
    S("paper_blue", BRD, "Meet Gigi the giraffe! Her long neck has three big secrets. Let's find them!", q=True, tag="meet Gigi", pcam=BRDP,
      actors=[("gigi", "giraffe", 760, 980, .62, False)], fx=[NECK("w:Meet", deg=-6), MUNCH("w:secrets.", n=4), NOD("w:find", "gigi")],
      words=[("w:three", "1, 2, 3!", .74, .3, 1.0, "sun", (.5, .3), .9)]),
    # ---------------------------------------------------------------- PART 1: the high leaves
    S("acacia", GA, "Here is the first secret. Gigi is very, very tall. Way up high, she munches the leaves!", part=1, q=True, tag="secret 1: so tall", pcam=GAP, cam2=W(GA, .94), pcam2=W(GAP, .96),
      hide=["tumble"], props=[LEAVES_A()], fx=[NECK("w:tall.", deg=-6, d=.7), MUNCH("w:munches", n=6), SHAKE("w:munches", "#{p}lv", 5)],
      words=[("w:tall.", "TALL!", .4, .3, 1.0, "sun", (.3, .3), .9)]),
    S("paper_blue", (960, 580, 1600), "Who is taller? Gigi the giraffe, or Tumble the elephant?", part=1, q=True, tag="question 1a", pause=3.2, pcam=(960, 620, 2100), cam2=(960, 580, 1700), pcam2=(960, 620, 2180),
      actors=[("gigi", "giraffe", 1320, 970, .52, True), ("tumble", "tumble", 600, 970, .58)],
      fx=[NECK("w:Gigi", deg=-5), TFLAP("w:Tumble", n=2), ("signs", "w:Gigi", ["GIRAFFE", "ELEPHANT"], 0, "wait:2.0")]),
    S("paper_blue", (960, 580, 1600), "Gigi! Giraffes are the tallest animals on land!", part=1, tag="the tallest on land", pcam=(960, 620, 2100), cam2=(960, 580, 1540), pcam2=(960, 620, 2060),
      actors=[("gigi", "giraffe", 1320, 970, .52, True), ("tumble", "tumble", 600, 970, .58)],
      fx=[NOD("w:Gigi!", "gigi"), NECK("w:tallest", deg=-7, d=.5), ("face", 0.05, "tumble", "wow"), ("face", 0.05, "gigi", "happy")],
      words=[("w:tallest", "TALLEST!", .38, .26, 1.0, "sun", (.34, .3), .85)]),
    S("acacia", GH, "Her long neck reaches the leaves high up in the tree, where most animals can't reach.", part=1, tag="the neck reaches high leaves", pcam=GHP, cam2=W(GH, .92), pcam2=W(GHP, .94),
      hide=["tumble"], props=[LEAVES_A()], fx=[MUNCH("w:reaches", n=8), SHAKE("w:leaves", "#{p}lv", 6), ("face", 0.05, "gigi", "happy")],
      words=[("w:high", "HIGH UP!", .36, .7, 1.0, "sun", (.4, .33), .85)]),
    S("acacia", Q20(GA), "Hmm. Where are Gigi's favorite leaves? Up high, or down low?", part=1, q=True, tag="question 1x: up high or down low", pause=3.2, pcam=GAP, cam2=W(Q20(GA), 1.15), pcam2=W(GAP, 1.08),
      hide=["tumble"], props=[LEAVES_A()], fx=[MUNCH(0.2, n=8), SHAKE(0.3, "#{p}lv", 8), ("signs", "w:Up", ["UP HIGH", "DOWN LOW"], 0, "wait:2.0")]),
    S("acacia", W(GH, .94), "Up high! Way up at the top of the tree. Let's count her bites. One, two, three!", part=1, q=True, tag="count the bites", pcam=W(GHP, .96), cam2=W(GH, .88), pcam2=W(GHP, .92),
      hide=["tumble"], props=[LEAVES_A()], fx=[MUNCH("w:One,", n=1), MUNCH("w:two,", n=1), MUNCH("w:three!", n=1), SHAKE("w:One,", "#{p}lv", 6), ("face", 0.05, "gigi", "happy")],
      words=[("w:One,", "1", .3, .74, 1.0, "sun", (.15, .62), .9), ("w:two,", "2", .42, .74, 1.0, "sun", (.3, .62), .9), ("w:three!", "3", .54, .74, 1.0, "sun", (.45, .62), .9)]),
    S("acacia", WIDE, "Tumble looks up, up, up! Gigi is as tall as the tree!", part=1, tag="Tumble looks up", pcam=(1000, 640, 2600), cam2=W(WIDE, .96), pcam2=(1000, 640, 2540),
      props=[LEAVES_A()], fx=[("trunk", "w:up,:1", "tumble", -60, .5), ("face", "w:up,:1", "tumble", "wow"), ("trunk", "w:Gigi", "tumble", 0, .5), MUNCH("w:Gigi", n=5)],
      words=[("w:up,:1", "UP, UP!", .3, .4, .9, "sun", (.3, .3), .8)]),
    S("acacia", Q20(TR), "Hmm. Can Tumble reach the high leaves? Yes, or no?", part=1, q=True, tag="question 1b", pause=3.2, pcam=TRP, cam2=W(Q20(TR), 1.2), pcam2=W(TRP, 1.12),
      hide=["gigi"], props=[LEAVES_A()], fx=[REACH("w:reach", n=2), TIPTOE("w:reach", n=2), ("signs", "w:Yes,", ["YES", "NO"], 1, "wait:2.0")]),
    S("acacia", WIDE, "No! They are too high for Tumble. But Gigi can reach them. Munch, munch!", part=1, tag="too high for Tumble", pcam=(1000, 640, 2600), cam2=W(WIDE, .96), pcam2=(1000, 640, 2540),
      props=[LEAVES_A()], fx=[REACH("w:high", n=2), TIPTOE("w:high", n=1), ("face", "w:But", "tumble", "wow"), MUNCH("w:Munch,:1", n=6), SHAKE("w:Munch,:1", "#{p}lv", 5)],
      words=[("w:high", "TOO HIGH!", .3, .4, .9, "sun", (.32, .44), .7), ("w:Munch,:1", "MUNCH!", .45, .2, .9, "pill", (.7, .34), .7)]),
    S("zoo", say="Stretch your neck up tall, like Gigi. Stretch, stretch!", part=1, q=True, tag="stretch up tall", pause=2.8,
      fx=[("hop", "w:Stretch:1", "milo"), ("to", "w:Stretch,", "#{p}milo", {"scaleY": 1.12, "transformOrigin": "50% 100%", "duration": .5, "yoyo": True, "repeat": 3}, "Milo stretches up"), ("hop", "wait:1.2", "milo")],
      words=[("w:Stretch,", "STRETCH!", .8, .3, .9, "sun", (.5, .33), .8)], **MILO("zoo", 940)),
    S("acacia", W(GH, 1.06), "Her favorite leaves grow on the acacia tree. Yum, yum!", part=1, tag="acacia leaves", pcam=W(GHP, 1.04), cam2=W(GH, .98), pcam2=W(GHP, .98),
      hide=["tumble"], props=[LEAVES_A()], fx=[MUNCH("w:favorite", n=7), PULSE("w:acacia", "#{p}lv", 1.08), ("face", 0.05, "gigi", "happy")],
      words=[("w:acacia", "ACACIA!", .36, .7, 1.0, "sun", (.35, .36), .85)]),
    S("acacia", GA, "Say it with me. A long neck reaches the high leaves!", part=1, q=True, tag="say it: high leaves", pcam=GAP, cam2=W(GA, .96), pcam2=W(GAP, .97),
      hide=["tumble"], props=[LEAVES_A()], fx=[NECK("w:long", deg=-6), MUNCH("w:reaches", n=4), ("face", 0.05, "gigi", "happy")],
      words=[("w:Say", "SAY IT!", .4, .3, 1.1, "sun", (.3, .3), .9)]),
    S("savanna", Q20(VB), "Quick check! Who is the tallest animal on land? The giraffe, or the zebra?", part=1, q=True, tag="question 1c", pause=3.2, pcam=VBP, cam2=W(Q20(VB), 1.2), pcam2=W(VBP, 1.1),
      hide=["tumble"], fx=[NECK("w:tallest", deg=-6), ("signs", "w:giraffe,", ["GIRAFFE", "ZEBRA"], 0, "wait:2.0")]),
    S("savanna", VB, "The giraffe! Great job, friends!", part=1, tag="great job 1", pcam=VBP, cam2=W(VB, .94), pcam2=W(VBP, .96),
      hide=["tumble"], fx=[NOD("w:giraffe!", "gigi"), ("face", 0.02, "gigi", "happy")], words=[("w:Great", "GREAT!", .72, .26, 1.2, "sun", (.66, .3), 1.0)]),
    # ---------------------------------------------------------------- PART 2: seven bones
    S("savanna", VH, "Here is the second secret. How many bones are in Gigi's long neck?", part=2, q=True, tag="secret 2: bones", pcam=VHP, cam2=W(VH, .92), pcam2=W(VHP, .94),
      hide=["tumble"], fx=[NECK("w:bones", deg=10, d=.7), ("face", 0.05, "gigi", "happy")],
      words=[("w:many", "HOW MANY?", .25, .72, .85, "sun", (.5, .3), .85)]),
    S("paper_pink", Q20(BRD), "Lots and lots, or just seven? What do you think?", part=2, q=True, tag="question 2a", pause=3.2, pcam=BRDP, cam2=W(Q20(BRD), 1.15), pcam2=W(BRDP, 1.1),
      props=[prop("nb", A.neckbones, *NB, p=NBP)], fx=[PULSE("w:Lots", "#{p}nb", 1.04), ("signs", "w:Lots", ["LOTS", "SEVEN"], 1, "wait:2.0")]),
    S("paper_pink", BRD, "Just seven! Let's count them. One, two, three, four, five, six, seven!", part=2, q=True, tag="count seven bones", pcam=BRDP, cam2=W(BRD, .96), pcam2=W(BRDP, .97),
      props=[prop("nb", A.neckbones, *NBC, p=NBP)],
      fx=[PULSE(w, f"#{{p}}nb-b{k}", 1.3) for k, w in enumerate(["w:One,", "w:two,", "w:three,", "w:four,", "w:five,", "w:six,", "w:seven!:2"])],
      words=[(w, str(k + 1), *xy, .7, "sun", (.15 + .116 * k, .36), .55) for k, (w, xy) in
             enumerate(zip(["w:One,", "w:two,", "w:three,", "w:four,", "w:five,", "w:six,", "w:seven!:2"], NUMS(NBC, W(BRD, .96), BRDP)))]),
    S("paper_pink", BRD, "And guess what? Your neck has seven bones too! The same as a giraffe!", part=2, tag="the same as yours", pcam=BRDP, cam2=W(BRD, .96), pcam2=W(BRDP, .97),
      props=[prop("nb", A.neckbones, 680, 1040, .85, p=(780, 1060, .62)), prop("kn", A.kidneck, 1360, 1000, .9, p=(1190, 1060, .5))],
      fx=[PULSE("w:Your", "#{p}kn", 1.08), *[PULSE("w:seven", f"#{{p}}kn-k{k}", 1.4) for k in range(7)], PULSE("w:same", "#{p}nb", 1.05), PULSE("w:same", "#{p}kn", 1.05)],
      words=[("w:same", "SAME!", .62, .24, 1.1, "sun", (.5, .3), .9)]),
    S("zoo", say="Touch your neck, gently, like this. Seven little bones are in there!", part=2, q=True, tag="touch your neck", pause=2.8,
      fx=[("hop", "w:Touch", "milo"), ("to", "w:Seven", "#{p}milo", {"rotation": 6, "svgOrigin": "0 0", "duration": .4, "yoyo": True, "repeat": 3}, "Milo nods"), ("hop", "wait:1.2", "milo")],
      words=[("w:Seven", "7!", .8, .3, 1.1, "sun", (.5, .33), .9)], **MILO("zoo", 940)),
    S("paper_pink", Q20(BRD), "Hmm. Whose neck bones are longer? The giraffe's, or yours?", part=2, q=True, tag="question 2b", pause=3.2, pcam=BRDP, cam2=W(Q20(BRD), 1.15), pcam2=W(BRDP, 1.1),
      props=[prop("nb", A.neckbones, 680, 1040, .85, p=(780, 1060, .62)), prop("kn", A.kidneck, 1360, 1000, .9, p=(1190, 1060, .5))],
      fx=[PULSE("w:giraffe's,", "#{p}nb", 1.05), PULSE("w:yours?", "#{p}kn", 1.05), ("signs", "w:giraffe's,", ["GIRAFFE", "MINE"], 0, "wait:2.0")]),
    S("paper_pink", BRD, "The giraffe's! Each bone is long, long, long. That makes a long neck!", part=2, tag="long bones, long neck", pcam=BRDP, cam2=W(BRD, .96), pcam2=W(BRDP, .97),
      props=[prop("nb", A.neckbones, 680, 1040, .85, p=(780, 1060, .62)), prop("kn", A.kidneck, 1360, 1000, .9, p=(1190, 1060, .5))],
      fx=[PULSE("w:long,:1", "#{p}nb-b1", 1.3), PULSE("w:long,:2", "#{p}nb-b3", 1.3), PULSE("w:long.", "#{p}nb-b5", 1.3), PULSE("w:makes", "#{p}nb", 1.06)],
      words=[("w:long,:1", "LONG!", .62, .24, 1.0, "sun", (.5, .3), .85)]),
    S("zoo_eve", say="Let's count to seven, with your fingers! One, two, three, four, five, six, seven!", part=2, q=True, tag="count on your fingers", pause=1.6,
      fx=[("hop", w, "milo") for w in ("w:One,", "w:three,", "w:five,", "w:seven!:2")],
      words=[("w:seven!:2", "7!", .8, .3, 1.1, "sun", (.5, .33), .9)], **MILO("zoo_eve", 940)),
    S("savanna", WIDE, "Tumble's neck is short. Gigi's neck is long, long, long!", part=2, tag="short neck, long neck", pcam=(1150, 560, 2000), cam2=W(WIDE, .96), pcam2=(1150, 560, 1960),
      fx=[TFLAP("w:short.", n=2), NECK("w:long,:1", deg=-6, d=.5, n=2), ("face", 0.05, "gigi", "happy"), ("face", 0.05, "tumble", "happy")],
      words=[("w:short.", "SHORT!", .78, .4, .9, "sun", (.72, .52), .7), ("w:long,:1", "LONG!", .42, .22, .9, "sun", (.3, .36), .7)]),
    S("savanna", Q20(VB), "Hmm. Can Gigi bend her long neck? Yes, or no?", part=2, q=True, tag="question 2x: bend", pause=3.2, pcam=VBP, cam2=W(Q20(VB), 1.15), pcam2=W(VBP, 1.08),
      hide=["tumble"], fx=[NECK("w:bend", deg=6), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("savanna", VB, "Yes! Gigi bends her long neck down, and up. Hello, Gigi!", part=2, tag="bend down and up", pcam=VBP, cam2=W(VB, .94), pcam2=W(VBP, .96),
      hide=["tumble"], fx=[("to", "w:bends", "#{p}gigi-neck", {"rotation": 34, "svgOrigin": "150 -540", "duration": .8, "ease": "sine.inOut"}, "Gigi bends her neck down"),
                           ("to", "w:up.", "#{p}gigi-neck", {"rotation": 0, "svgOrigin": "150 -540", "duration": .8, "ease": "sine.inOut"}, "and up"), NOD("w:Hello,", "gigi"), ("face", 0.05, "gigi", "happy")],
      words=[("w:Hello,", "HELLO!", .72, .26, 1.0, "sun", (.66, .3), .9)]),
    S("savanna", W(VH, 1.06), "Say it with me. Seven bones, just like me!", part=2, q=True, tag="say it: seven bones", pcam=W(VHP, 1.04), cam2=W(VH, .98), pcam2=W(VHP, .98),
      hide=["tumble"], fx=[NOD("w:Seven", "gigi"), ("face", 0.05, "gigi", "happy")], words=[("w:Say", "SAY IT!", .3, .62, 1.1, "sun", (.5, .3), .9)]),
    S("paper", Q20(BRD), "Quick check! How many bones are in a giraffe's neck? Seven, or one hundred?", part=2, q=True, tag="question 2c", pause=3.2, pcam=(960, 820, 1600), cam2=W(Q20(BRD), 1.15), pcam2=W(BRDP, 1.12),
      props=[prop("nb", A.neckbones, *NB, p=NBP)], fx=[PULSE("w:bones", "#{p}nb", 1.04), ("signs", "w:Seven,", ["SEVEN", "100"], 0, "wait:2.0")]),
    S("paper", BRD, "Seven! Super, friends! You counted them all!", part=2, tag="super 2", pcam=BRDP, cam2=W(BRD, .96), pcam2=(960, 820, 1600),      # 9:16: a clear push-in (zc_ep37 Short 2 render 1 lost pace_check: 11.2 s on one cream board)
      props=[prop("nb", A.neckbones, *NB, p=NBP)], fx=[PULSE("w:Seven!", "#{p}nb", 1.06), PULSE("w:Super,", "#{p}nb-b6", 1.3)],
      words=[("w:Super,", "SUPER!", .75, .55, 1.2, "sun", (.3, .45), .9)]),
    # ---------------------------------------------------------------- PART 3: the tongue and seeing far
    S("savanna", VH, "Here is the third secret. Look what comes out of Gigi's mouth. A long, long tongue!", part=3, q=True, tag="secret 3: the tongue", pcam=VHP, cam2=W(VH, .9), pcam2=W(VHP, .8),      # 9:16: a clear push-in (Short 3 render 1 lost pace_check: 10.2 s)
      hide=["tumble"], props=[LEAVES_V(), TONGUE_V()], fx=[("show", "w:tongue!", "tv"), MUNCH("w:mouth.", n=3), SHAKE("w:tongue!", "#{p}lw", 5)],
      words=[("w:tongue!", "TONGUE!", .3, .62, 1.0, "sun", (.7, .6), .6)]),
    S("savanna", Q20(VH), "Hmm. What color is her tongue? Pink, or dark blue?", part=3, q=True, tag="question 3a", pause=3.2, pcam=VHP, cam2=W(Q20(VH), 1.15), pcam2=W(VHP, 1.1),
      hide=["tumble"], props=[LEAVES_V(), TONGUE_V(hid=False)], fx=[SHAKE(0.2, "#{p}lw", 8), ("signs", "w:Pink,", ["PINK", "DARK BLUE"], 1, "wait:2.0")]),
    S("savanna", W(VH, .92), "Dark blue and purple! She grabs the leaves with it, and pulls them off. Munch!", part=3, tag="grab and pull the leaves", pcam=W(VHP, .94), cam2=W(VH, .86), pcam2=W(VHP, .9),
      hide=["tumble"], props=[LEAVES_V(), TONGUE_V(hid=False)],
      fx=[PULSE("w:Dark", "#{p}tv", 1.2), SHAKE("w:grabs", "#{p}lw", 4), ("to", "w:pulls", "#{p}tv", {"rotation": 14, "transformOrigin": "0% 100%", "duration": .3, "yoyo": True, "repeat": 3}, "she pulls the leaves"),
          HIDE("w:Munch!", "#{p}tv_w", "the tongue goes in"), MUNCH("w:Munch!", n=4)],
      words=[("w:Dark", "DARK BLUE!", .3, .62, .9, "sun", (.5, .3), .8)]),
    S("acacia", W(GH, .94), "Let's count the leaves she grabs. One, two, three! Munch, munch, munch!", part=3, q=True, tag="count the leaves", pcam=W(GHP, .96), cam2=W(GH, .88), pcam2=W(GHP, .92),
      hide=["tumble"], props=[LEAVES_A(), TONGUE_A(hid=False)], fx=[PULSE("w:One,", "#{p}tg", 1.25), PULSE("w:two,", "#{p}tg", 1.25), PULSE("w:three!", "#{p}tg", 1.25), SHAKE("w:One,", "#{p}lv", 6),
                                                   HIDE("w:Munch,:1", "#{p}tg_w", "the tongue goes in"), MUNCH("w:Munch,:1", n=5)],
      words=[("w:One,", "1", .3, .74, 1.0, "sun", (.15, .62), .9), ("w:two,", "2", .42, .74, 1.0, "sun", (.3, .62), .9), ("w:three!", "3", .54, .74, 1.0, "sun", (.45, .62), .9)]),
    S("acacia", WIDE, "Tumble watches Gigi munch. Wow! What a long tongue, Gigi!", part=3, tag="Tumble watches", pcam=(1000, 640, 2600), cam2=W(WIDE, .96), pcam2=(1000, 640, 2540),
      props=[LEAVES_A(), TONGUE_A(hid=False)], fx=[MUNCH(0.2, n=6), SHAKE(0.3, "#{p}lv", 6), ("face", "w:Wow!", "tumble", "wow"), TFLAP("w:tongue,", n=2), PULSE("w:long", "#{p}tg", 1.3)],
      words=[("w:Wow!", "WOW!", .3, .4, 1.0, "sun", (.3, .3), .9)]),
    S("zoo_eve", say="Can you stick out your tongue, like Gigi? Ahh!", part=3, q=True, tag="stick out your tongue", pause=2.8,
      fx=[("hop", "w:stick", "milo"), ("hop", "w:Ahh!", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Ahh!", "AHH!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 940)),
    S("savanna", Q20(VB), "Hmm. From way up high, can Gigi see far away? Yes, or no?", part=3, q=True, tag="question 3b", pause=3.2, pcam=VBP, cam2=W(Q20(VB), 1.2), pcam2=W(VBP, 1.1),
      hide=["tumble"], fx=[NECK("w:high,", deg=-6), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("savanna", (1100, 560, 1920), "Yes! Her long neck lifts her eyes up high, so she can see far, far away, across the savanna!", part=3, tag="she can see far", pcam=(1000, 560, 2300), cam2=(1100, 560, 1990), pcam2=(1000, 560, 2380),
      move={"gigi": (560, GND, GS)}, hide=["tumble"], props=[HERD("hd", 1660, 800, .26), prop("ll", lambda q: A.lookline(q, 820, 400), 560 + 352 * GS + 40, GND - 1026 * GS, 1.0, True, p=(560 + 352 * GS + 40, GND - 1026 * GS, .8))],
      fx=[NECK("w:lifts", deg=-6, d=.7), SHOW("w:far,:1", "#{p}ll_w", "she looks far away"), PULSE("w:away!", "#{p}hd", 1.15)],
      words=[("w:far,:1", "FAR, FAR!", .55, .55, 1.0, "sun", (.5, .3), .9)]),
    S("savanna", (1640, 740, 1000), "She can see the zebras, way over there. Hello, zebras!", part=3, tag="the far zebras", pcam=(1640, 700, 1300), cam2=(1650, 750, 920), pcam2=(1650, 700, 1220),
      move={"gigi": (560, GND, GS)}, hide=["tumble"], props=[prop("hd", A21.herdline, 1660, 800, .45, p=(1660, 800, .45))],
      fx=[DRIFTX(0.1, "#{p}hd_w", 60, 5), PULSE("w:zebras,", "#{p}hd", 1.12), PULSE("w:Hello,", "#{p}hd", 1.12)],
      words=[("w:zebras,", "ZEBRAS!", .5, .26, 1.0, "sun", (.5, .3), .9)]),
    S("savanna", VB, "Gigi looks this way, and that way. Look, look!", part=3, tag="she looks this way and that", pcam=VBP, cam2=W(VB, .94), pcam2=W(VBP, .96),
      hide=["tumble"], fx=[("to", "w:this", "#{p}gigi-neck", {"rotation": -10, "svgOrigin": "150 -540", "duration": .6, "ease": "sine.inOut"}, "Gigi looks up and far"),
                           ("to", "w:that", "#{p}gigi-neck", {"rotation": 8, "svgOrigin": "150 -540", "duration": .6, "ease": "sine.inOut"}, "and the other way"),
                           ("to", "w:Look,:1", "#{p}gigi-neck", {"rotation": 0, "svgOrigin": "150 -540", "duration": .6, "ease": "sine.inOut"}, ""), ("face", 0.05, "gigi", "happy")],
      words=[("w:Look,:1", "LOOK!", .72, .26, 1.0, "sun", (.66, .3), .9)]),
    S("zoo", say="Put your hand over your eyes, and look far away. What can you see?", part=3, q=True, tag="look far away", pause=2.8,
      fx=[("hop", "w:Put", "milo"), ("to", "w:look", "#{p}milo", {"rotation": -8, "svgOrigin": "0 0", "duration": .5, "yoyo": True, "repeat": 3}, "Milo looks far away"), ("hop", "wait:1.2", "milo")],
      words=[("w:look", "LOOK!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo", 940)),
    S("savanna", W(VH, 1.06), "Say it with me. Up high, I can see far!", part=3, q=True, tag="say it: see far", pcam=W(VHP, 1.04), cam2=W(VH, .98), pcam2=W(VHP, .98),
      hide=["tumble"], fx=[NECK("w:high,", deg=-6), ("face", 0.05, "gigi", "happy")], words=[("w:Say", "SAY IT!", .3, .62, 1.1, "sun", (.5, .3), .9)]),
    S("acacia", Q20(GH), "Quick check! What does Gigi grab leaves with? Her tongue, or her tail?", part=3, q=True, tag="question 3c", pause=3.2, pcam=GHP, cam2=W(Q20(GH), 1.15), pcam2=W(GHP, 1.1),
      hide=["tumble"], props=[LEAVES_A()], fx=[MUNCH(0.2, n=8), SHAKE(0.3, "#{p}lv", 8), ("signs", "w:tongue,", ["TONGUE", "TAIL"], 0, "wait:2.0")]),
    S("acacia", GH, "Her tongue! You remembered! Hooray for Gigi!", part=3, tag="you remembered", pcam=GHP, cam2=W(GH, .94), pcam2=W(GHP, .95),
      hide=["tumble"], props=[LEAVES_A(), TONGUE_A()], fx=[("show", "w:tongue!", "tg"), SHAKE("w:tongue!", "#{p}lv", 4), ("face", 0.02, "gigi", "happy"), NOD("w:Hooray!", "gigi")],
      words=[("w:remembered!", "YES!", .3, .7, 1.3, "sun", (.5, .3), 1.0)]),
    # ---------------------------------------------------------------- QUIZ
    S("zoo_eve", WIDE, "High leaves, seven bones, and a long blue tongue! Now it is quiz time!", part=4, tag="quiz time", cam2=(960, 560, 1860), pcam=(960, 560, 1800),
      words=[("w:quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:quiz", "milo", 2)]),
    S("paper", (960, 580, 1600), "Who is the tallest animal on land? The giraffe, or the elephant?", part=4, q=True, tag="quiz 1", pause=3.2, pcam=(960, 620, 2100), cam2=(960, 580, 1800),
      actors=[("gigi", "giraffe", 1320, 970, .52, True), ("tumble", "tumble", 600, 970, .58)], fx=[NECK(0.3, deg=-5, n=2), ("signs", "w:giraffe,", ["GIRAFFE", "ELEPHANT"], 0, "wait:2.0")]),
    S("savanna", VB, "The giraffe! So tall!", part=4, tag="quiz 1: the giraffe", pcam=VBP, cam2=W(VB, .94), hide=["tumble"], fx=[NECK("w:tall!", deg=-7), ("face", 0.05, "gigi", "happy")],
      words=[("w:giraffe!", "GIRAFFE!", .72, .26, 1.0, "sun", (.66, .3), .9)]),
    S("paper", Q20(BRD), "How many bones are in a giraffe's neck? Seven, or two?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=BRDP, cam2=W(Q20(BRD), 1.15),
      props=[prop("nb", A.neckbones, *NB, p=NBP)], fx=[PULSE("w:bones", "#{p}nb", 1.04), ("signs", "w:Seven,", ["SEVEN", "TWO"], 0, "wait:2.0")]),
    S("paper_pink", BRD, "Seven! Just like you!", part=4, tag="quiz 2: seven", pcam=BRDP, cam2=W(BRD, .96),
      props=[prop("nb", A.neckbones, 680, 1040, .85, p=(780, 1060, .62)), prop("kn", A.kidneck, 1360, 1000, .9, p=(1190, 1060, .5))],
      fx=[PULSE("w:Seven!", "#{p}nb", 1.06), PULSE("w:you!", "#{p}kn", 1.08)], words=[("w:Seven!", "7!", .62, .24, 1.3, "sun", (.5, .3), 1.0)]),
    S("waterhole", (1200, 560, 1700), "Why does a giraffe have a long neck? To reach high leaves, or to swim?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=(1350, 560, 2000), cam2=(1200, 560, 1900),
      hide=["tumble"], fx=[NECK(0.3, deg=-6, n=2), ("signs", "w:reach", ["LEAVES", "SWIM"], 0, "wait:2.0")]),
    S("acacia", GA, "To reach the high leaves! Munch, munch!", part=4, tag="quiz 3: the high leaves", pcam=GAP, cam2=W(GA, .94), hide=["tumble"], props=[LEAVES_A()],
      fx=[MUNCH("w:reach", n=6), SHAKE("w:Munch,:1", "#{p}lv", 4)], words=[("w:Munch,:1", "MUNCH!", .4, .3, 1.0, "sun", (.3, .3), .9)]),
    # ---------------------------------------------------------------- RECAP + GOODBYE + LIKE AND SUBSCRIBE
    S("paper", (960, 600, 1900), "A long neck for the high leaves, seven long bones, and a long tongue to grab. Now you know why!", part=4, tag="recap", pcam=(960, 700, 2500), cam2=(960, 610, 1980),
      actors=[("rg", "giraffe", 1560, 1000, .55, True)],
      props=[prop("r1", A21.leaves, 100, 520, .75, p=(560, 150, .6)), prop("r2", A.neckbones, 760, 980, .8, p=(900, 1050, .65)), prop("r3", A.tongue_l, 1560 - 440 * .55, 1000 - 950 * .55, .92, p=(1560 - 440 * .55, 1000 - 950 * .55, .92))],
      fx=[PULSE("w:leaves,", "#{p}r1", 1.1), PULSE("w:bones,", "#{p}r2", 1.06), PULSE("w:tongue", "#{p}r3", 1.15), ("face", 0.05, "rg", "happy")],
      words=[("w:leaves,", "1", .2, .66, 1.0, "sun", (.18, .2), .9), ("w:bones,", "2", .5, .74, 1.0, "sun", (.18, .5), .9), ("w:tongue", "3", .92, .26, 1.0, "sun", (.18, .78), .9)]),
    S("savanna", (1060, 560, 1920), "Thank you, Gigi and Tumble! See you next time on the savanna!", part=4, tag="goodbye friends", pcam=(1120, 600, 2300), cam2=(1060, 560, 1990),
      move={"tumble": (1450, 935, .55, True)}, fx=[NOD("w:Gigi", "gigi"), ("trunk", "w:Tumble!", "tumble", -90, .4), ("face", 0.02, "gigi", "happy"), ("face", 0.02, "tumble", "happy")],
      words=[("w:See", "SEE YOU!", .72, .24, 1.0, "sun", (.5, .3), .9)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, part=4, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .2, .72, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # the main intro again as the last shots, entering on a cut
]
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

# Shorts: the first frame shows the part's mystery, large, with the question band; a close camera, then a plain cut into the part's first shot
SHORTS = [
    {"id": "zc_ep37_short1", "title": "Who Is the Tallest Animal on Land?", "band": ("WHO IS THE", "TALLEST?"), "thumb_text": "WAY UP!", "part": 1,
     "extra_first": [S("acacia", (1260, 380, 900), "Who is the tallest animal on land? Look! Her neck goes all the way up to the treetop!", part=1, q=True, tag="hook: the tallest",
                       pcam=(1250, 560, 1300), pcam2=(1250, 560, 1240), cam2=(1260, 380, 840), hide=["tumble"], props=[LEAVES_A()],
                       fx=[MUNCH(0.1, n=10), SHAKE(0.3, "#{p}lv", 8), NECK("w:Look!", deg=-6)],
                       words=[("w:land?", "?", .3, .6, 1.8, "sun", (.75, .3), 1.5)])]},
    {"id": "zc_ep37_short2", "title": "How Many Bones Are in a Giraffe's Neck?", "band": ("HOW MANY", "BONES?"), "thumb_text": "SEVEN!", "part": 2,
     "extra_first": [S("paper_pink", (1000, 560, 1100), "How many bones are in a giraffe's long, long neck? Can you guess?", part=2, q=True, tag="hook: how many bones",
                       pcam=(960, 860, 1500), pcam2=(960, 860, 1440), cam2=(1000, 560, 1040), props=[prop("nb", A.neckbones, *NB, p=NBP)],
                       fx=[PULSE("w:bones", "#{p}nb", 1.05), *[PULSE(f"w:neck?", f"#{{p}}nb-b{k}", 1.3) for k in range(7)]],
                       words=[("w:guess?", "?", .8, .3, 1.8, "sun", (.25, .4), 1.5)])]},
    {"id": "zc_ep37_short3", "title": "What Color Is a Giraffe's Tongue?", "band": ("WHAT COLOR", "TONGUE?"), "thumb_text": "BLUE?!", "part": 3,
     "extra_first": [S("savanna", (_VM[0] + 60, _VM[1] + 10, 700), "Look! A long, long tongue grabs the leaves! What color is it?", part=3, q=True, tag="hook: the tongue",
                       pcam=(_VM[0] + 60, _VM[1] + 120, 1100), pcam2=(_VM[0] + 60, _VM[1] + 120, 1040), cam2=(_VM[0] + 60, _VM[1] + 10, 650), hide=["tumble"],
                       props=[LEAVES_V(), TONGUE_V(hid=False)], fx=[SHAKE(0.2, "#{p}lw", 8), PULSE("w:tongue", "#{p}tv", 1.2)],
                       words=[("w:it?", "?", .3, .3, 1.8, "sun", (.75, .3), 1.5)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep37": {"place": "acacia", "cam": (1180, 540, 1300), "props": [(A21.leaves, 820, 352, .6)],
                "actors": [("giraffe", GX, GND, GS, True, ""), ("milo", 700, 560, .6, False, "")], "words": [("SO TALL!", 500, 760, 200, "sun")]},
    "zc_ep37_short1": {"place": "acacia", "cam": (1300, 580, 1400), "props": [(A21.leaves, 820, 352, .6)], "actors": [("giraffe", GX, GND, GS, True, "")],
                       "words": [("WAY UP!", 540, 1640, 190, "sun")]},
    "zc_ep37_short2": {"place": "paper_pink", "cam": (960, 860, 1500), "props": [(A.neckbones, *NBP)], "words": [("SEVEN!", 540, 1640, 190, "sun")]},
    "zc_ep37_short3": {"place": "savanna", "cam": (_VM[0] + 60, _VM[1] + 120, 1100), "props": [(lambda q: f'<g id="{q}"><g transform="scale(-1 1)">{A21.leaves(q + "-in")}</g></g>', 1500, 355, .6), (A.tongue_r, _VM[0] + 4, _VM[1] - 2, 1.0)],
                       "actors": [("giraffe", VX, GND, GS, False, "")], "words": [("BLUE?!", 540, 1640, 190, "sun")]},
}
