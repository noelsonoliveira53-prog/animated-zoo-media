"""zc_ep39: "Why Do Sheep Stay Together?" - a cartoon fact lesson (2D, Farm week: Clover the lamb and her flock, Mama, Woolly, Daisy and Bramble;
docs/CARTOON_RUN.md "VIRAL PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE", "A fact lesson and its three Shorts"), with the 3D
music-and-sync process ("beat"). Cold open on the promise: Clover stands alone in the big green field, then the whole flock trots over to her:
"Why do sheep always stay together? Look! Here comes the whole flock, ...", answer signs inside the first 20 s. Milo says his name once after the
hook; the main intro right after the hook and again as the last four shots, both entering on a cut; no iris in the lesson's own shots; Milo's
like-and-subscribe goodbye right before the closing intro, the goodbye before it without "Bye-bye". Three parts, each cut whole into one Short:
1. safe together: sheep are flock animals; they feel safe when they are together; they like to see their friends while they eat grass,
2. follow the leader: sheep follow each other; when one sheep walks, the others follow; often one leads and the flock follows (a follow-me game),
3. calling and remembering: a sheep away from its flock calls with a high baa, and trots back; sheep remember their friends' faces for a long time.
Quiz with three questions, recap, goodbye, the like-and-subscribe line, the intro.

FACTS, read at the source on Dec 10 2026, about 1:55 PM ET (pages read by the session's page reader after a web search returned the URLs; quoted
verbatim, each under 125 characters):
 [S101] Sheep 101, Sheep behavior (sheep101.info/201/behavior.html, last updated Apr 19 2021, loaded fully): "Sheep are best known for their strong
   flocking (herding) and following instinct.";  "There is safety in numbers.";  "When one sheep moves, the rest will follow, even if it does not seem
   to be a good idea.";  "A sheep will become highly-agitated if it is separated from the rest of the flock.";  "In a grazing situation, they need
   to see other sheep."
 [MVM]  Merck Veterinary Manual, Social behavior of sheep (full review Jun 2025, loaded fully): "Sheep are gregarious and have strong herd
   instincts.";  "sheep perform a high-pitched bleat when isolated from their flock and during acute stress."
 [WAP]  World Animal Protection, Sheep facts (Jun 6 2025, loaded fully): "Sheep have flocking instincts, meaning they feel safer when gathered
   together.";  "They also tend to follow each other";  "They can recognise, differentiate, and remember both sheep and human faces."
 [NSA]  National Sheep Association, Sheep welfare (nationalsheep.org.uk/sheep-welfare, loaded fully): "Sheep are highly social animals and find it
   stressful to be isolated from their flock";  "Sheep will follow a leader, or flee in unison";  "like to see other sheep while grazing, rather
   than being solitary";  "can remember about 50 individuals for years";  "huddle together in groups to conserve heat".
 Said as: sheep are flock animals [S101, MVM, WAP]; they feel safe when they are together / safety in numbers [WAP, S101]; sheep like to see their
 friends while they eat grass [S101, NSA]; on a chilly day sheep huddle close together to stay warm [NSA]; when one sheep walks, the others follow [S101, WAP]; often one sheep leads and the flock follows the
 leader [NSA]; sheep do not like to be away from their flock [S101, NSA, WAP] (said gently: no "upset", nobody lost); a sheep away from its flock
 calls with a high baa [MVM]; sheep remember their friends' faces for a long, long time [WAP, NSA].
 Read but NOT said: predators, fleeing, "threatened", stress and agitation as words (kid safety: no fear), the number 50, human faces, grazing
 spread-out (MVM says flocks spread out while grazing: the lesson says only that they like to SEE their friends). Clover walking back to the flock
 after her call is the story's action, not a sourced fact. Kids RSPCA page: redirected to a general page, not read, nothing taken from it.
 Kid safety: nobody is hurt, lost, scared or stuck; Clover walks a little way off to munch a flower, calls, and trots back happily (she can see her
 flock the whole time). Copy-me moves on the spot: a big hug, follow Milo (flap, hop), a high little baa, wave to a friend. Clover is a girl,
 Mama, Daisy girls, Woolly and Bramble boys (zc_ep21). Spelling "color", "favorite" (IMPROVE Dec 8).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit
import art_za_ep16 as A16     # lamb / sheep kinds, meadow, tuft, arrow, hay (read only)
from kit import Kit, prop, W
import kit as _kit
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE


def S(place, cam, say="", **kw):
    """kit.S, with the words written for the tighter of the two cameras and kept clear of the watermark corner, the frame top and the caption band
    (as zc_ep38: no word left of fx .3 above fy .3; words between fy .2 and .78, placed from the LAST camera of a push-in)."""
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


EP = {"id": "zc_ep39", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "title": "Why Do Sheep Stay Together?", "thumb_text": "SAFE HERE!", "series": "Animal Facts with Milo",
      "description": ("Why do sheep stay together? Look! The whole flock trots over the hill to little Clover the lamb! Find out three reasons "
                      "sheep stay together with Milo the bluebird: a gentle farm animal lesson for ages 2-6, with answer signs, thinking time, "
                      "a follow-the-leader game and a quiz at the end.\n"
                      "Kids learn that sheep are flock animals that feel safe together and like to see their friends while they eat grass; that "
                      "sheep follow each other, so when one sheep walks the others follow the leader; and that a sheep away from its flock calls "
                      "with a high baa, and that sheep remember their friends' faces for a long, long time.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nSheep 101 (Sheep behavior); Merck Veterinary Manual (Social behavior of sheep); World Animal "
                      "Protection (Sheep facts); National Sheep Association (Sheep welfare)."),
      "tags": ["why do sheep stay together", "flock of sheep", "sheep facts for kids", "follow the leader", "lamb for kids", "farm animals for kids",
               "animal facts for kids", "learning videos for toddlers", "preschool", "Milo the bluebird", "The Animated Zoo"]}

# ------------------------------------------------------------------ stages
# boxes (rig units -260..330 wide, 470 tall): at s a sheep reaches 260*s left / 330*s right of its feet (mirrored: 330*s left / 260*s right)
CL = lambda x, y, s=.46, f=False: ("clover", "lamb", x, y, s, f)
MA = lambda x, y, s=.6, f=False: ("mama", "sheep_mama", x, y, s, f)
WO = lambda x, y, s=.52, f=False: ("woolly", "sheep_woolly", x, y, s, f)
DA = lambda x, y, s=.52, f=False: ("daisy", "sheep_daisy", x, y, s, f)
BR = lambda x, y, s=.52, f=False: ("bramble", "sheep_bramble", x, y, s, f)
FLOCK = ["woolly", "daisy", "bramble", "mama"]
STAGES = {
    # the meadow: Clover at the left looking right, the flock beside her looking left at her (nobody inside another)
    "meadow": [CL(330, 945), WO(720, 930, f=True), DA(1060, 940, f=True), BR(1430, 935, f=True), MA(1775, 935, f=True)],
    # the farm: the flock walks in a line to the right, Mama in front
    "farm": [CL(230, 945), BR(560, 940), DA(890, 940), WO(1220, 935), MA(1580, 935)],
    "zoo": [("milo", "milo", 960, 940, 1.1)], "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    "paper": [], "paper_blue": [], "paper_pink": [],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (1000, 660, 1920)
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))
Q20 = lambda c: W(c, 1.2)                                   # a question's slow pull-out (20%)


def PULSE(at, sel, k=1.2, n=1, o="50% 50%"): return ("to", at, sel, {"scale": k, "transformOrigin": o, "duration": .2, "yoyo": True, "repeat": 2 * n - 1}, "a picture pulses")
def SHOW(at, sel, what="it shows"): return ("to", at, sel, {"opacity": 1, "duration": .25}, what)
def HIDE(at, sel, what="it goes"): return ("to", at, sel, {"opacity": 0, "duration": .3}, what)
def BAA(at, who="clover"):          # the mouth opens for a call (the voice is the narrator's: no sound effect on top)
    return ("to", at, f"#{{p}}{who}-jaw", {"opacity": 1, "duration": .1, "yoyo": True, "repeat": 1, "repeatDelay": .45}, f"{who} calls")
def LIFT(at, who="clover", n=1):     # the head lifts
    return ("to", at, f"#{{p}}{who}-neck", {"rotation": -8, "svgOrigin": "150 -290", "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{who} lifts her head")
def MUNCH(at, who="clover", d=1.4):  # the head dips to the grass and comes up again
    return ("to", at, f"#{{p}}{who}-neck", {"rotation": 22, "svgOrigin": "150 -290", "duration": .4, "yoyo": True, "repeat": 1, "repeatDelay": d, "ease": "sine.inOut"}, f"{who} munches the grass")
def EARS(at, who="clover", n=2):
    return ("to", at, f"#{{p}}{who}-ear", {"rotation": -16, "svgOrigin": "160 -340", "duration": .2, "yoyo": True, "repeat": 2 * n - 1}, f"{who} flicks an ear")
def BOUNCE(at, who="clover", n=2): return ("to", at, f"#{{p}}{who}", {"y": "-=22", "duration": .16, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{who} bounces")
def NODS(at, whos=FLOCK): return [("nod", at, w) for w in whos]
def TROT(at, dx, d, whos): return [("walk", at, w, dx, d) for w in whos]


# ------------------------------------------------------------------ cameras (16:9: (x, y, width); 9:16: (x, y, height))
HOOK = (760, 720, 1500); HOOKP = V("meadow", "clover", "body", 1250, 120, -40)          # Clover in the big field; the flock trots in from the right
FL = (1030, 700, 1920); FLP = WV("meadow", ["clover", "woolly", "daisy"], floor=.72, top=.46, pad=.02)   # the meadow flock
FLR = WV("meadow", ["woolly", "daisy", "bramble", "mama"], floor=.72, top=.46, pad=.05)
FL5P = WV("meadow", ["clover", "woolly", "daisy", "bramble", "mama"], floor=.72, top=.46, pad=.02)     # 9:16: the whole flock, small, nobody cut
FLQ = (1030, 660, 2050); FLQP = WV("meadow", ["clover", "woolly", "daisy"], floor=.72, top=.5, pad=.02)  # questions: room for the signs on top
CW = C("meadow", "clover", "head", 900, 160, 30); CWP = V("meadow", "clover", "head", 1200, 60, 60)      # Clover and Woolly close
FIVE = ["clover", "bramble", "daisy", "woolly", "mama"]
FA = (900, 700, 1920); FAP = WV("farm", FIVE, floor=.72, top=.46, pad=.02)       # the farm line (9:16: the whole line, small, nobody cut)
START = [CL(130, 945), BR(430, 940), DA(740, 940), WO(1050, 935), MA(1380, 935)]; FAS = WV("farm", FIVE, stage=START, floor=.72, top=.46, pad=.02)
LAST = [CL(170, 945), BR(470, 940), DA(790, 940), WO(1110, 935), MA(1460, 935)]; FAE = WV("farm", FIVE, stage=[CL(290, 945), BR(590, 940), DA(910, 940), WO(1230, 935), MA(1580, 935)], floor=.72, top=.46, pad=.02)
FAQ = (900, 660, 2050); FAQP = WV("farm", FIVE, floor=.72, top=.5, pad=.02)
FM = (1660, 800, 1000); FMP = (1640, 840, 1150)             # Mama at the front of the line
BRD = (960, 600, 1800); BRDP = (960, 640, 1900)                                                          # a picture board

# part 3: Clover a little way off at the left, the flock bunched on the right
AWAY = {"clover": (260, 945, .46), "woolly": (990, 930, .52), "daisy": (1305, 940, .52), "bramble": (1625, 935, .52), "mama": (1960, 935, .6)}
AW = (1080, 690, 2160); AWP = V("meadow", "clover", "body", 1250, 80, -40, stage=[CL(260, 945)])
TU = lambda x=520, y=950, s=.8, hid=False: prop("tu", A16.tuft, x, y, s, hid, p=(x, y, s))
ARR = lambda x, y, s=1.0, hid=True, nm="ar": prop(nm, A16.arrow, x, y, s, hid, p=(x, y, s))
# the faces board: four friends on paper (actors on a board, as zc_ep21's recap)
FACES = [("woolly", "sheep_woolly", 760, 620, .5, False), ("daisy", "sheep_daisy", 760, 900, .5, False),
         ("bramble", "sheep_bramble", 1160, 620, .5, True), ("mama", "sheep_mama", 1160, 900, .55, True)]
FCP = (960, 600, 1450); FCQ = (960, 520, 2000)       # Short 3 render 1: the NO sign sat on the two top heads at h 1650                                                                                    # 9:16 on the faces grid


SHOTS = [
    # ---------------------------------------------------------------- HOOK (cold open on the promise: Clover alone in the field, then the whole flock trots over to her)
    S("meadow", HOOK, "Why do sheep always stay together? Look! Here comes the whole flock, trot, trot, trot, all the way to Clover!", q=True, tag="hook: here comes the flock",
      pcam=HOOKP, cam2=W(HOOK, 1.12), pcam2=W(HOOKP, 1.12),
      move={"woolly": (1820, 930, .52), "daisy": (2160, 940, .52), "bramble": (2490, 935, .52), "mama": (2830, 935, .6)},
      fx=[LIFT(0.3), EARS(1.0), *TROT("w:Here", -1100, 3.6, FLOCK), ("face", "w:Clover!", "clover", "happy"), BOUNCE("w:Clover!", n=2)],
      words=[("w:together?", "?", .62, .4, 1.6, "sun", (.5, .3), 1.3)]),
    S("meadow", FLQ, "Do sheep like to be with friends, or all alone? What do you think?", q=True, tag="hook: friends or alone?", pause=3.2, pcam=FLQP, cam2=Q20(FLQ), pcam2=W(FLQP, 1.08),
      fx=[*NODS(0.3, ["woolly", "daisy"]), BOUNCE(0.6), ("signs", "w:friends,", ["FRIENDS", "ALONE"], 0, "wait:2.0")]),
    S("zoo_eve", say="With friends! I'm Milo the bluebird. Let's find out why!", q=True, tag="hook: Milo", fx=[("hop", "w:With", "milo"), ("hop", "w:why!", "milo")],
      words=[("w:why!", "WHY?", .8, .2, 1.0, "sun", (.5, .33), .9)], **MILO("zoo_eve", 900)),
    *[dict(_s, trans="cut") if _k == 0 else _s for _k, _s in enumerate(intro_shots())],      # both intros enter on a cut (IMPROVE Dec 7)
    S("meadow", FL, "Meet Clover the lamb, and her flock: Mama, Woolly, Daisy and Bramble! Sheep stay together for three big reasons. Let's find them!", q=True,
      tag="meet the flock", pcam=FLP, cam2=W(FL, .96), pcam2=W(FLP, .97),
      fx=[("nod", "w:Clover", "clover"), ("nod", "w:Mama,", "mama"), ("nod", "w:Woolly,", "woolly"), ("nod", "w:Daisy", "daisy"), ("nod", "w:Bramble!", "bramble"),
          BOUNCE("w:three", n=3)],
      words=[("w:three", "1, 2, 3!", .5, .24, 1.0, "sun", (.5, .3), .9)]),
    # ---------------------------------------------------------------- PART 1: safe together
    S("meadow", FL, "Here is the first reason. Sheep are flock animals. They feel safe when they are together.", part=1, q=True, tag="reason 1: safe together", pcam=FLP, cam2=W(FL, .94), pcam2=FL5P,      # 9:16: from three out to the whole flock (Short 1 render 1 lost pace_check here: 13.2 s)
      fx=[*NODS("w:flock", ["woolly", "daisy", "bramble"]), ("face", "w:safe", "clover", "happy"), BOUNCE("w:together.", n=2)],
      words=[("w:safe", "SAFE!", .5, .24, 1.0, "sun", (.5, .3), .9)]),
    S("meadow", Q20(FLQ), "Hmm. Does a sheep feel safe with its friends, or all by itself? What do you think?", part=1, q=True, tag="question 1a: friends or by itself", pause=3.2,
      pcam=FLQP, cam2=W(Q20(FLQ), 1.1), pcam2=W(FLQP, 1.06), fx=[EARS(0.3), ("nod", 0.8, "woolly"), ("signs", "w:friends,", ["FRIENDS", "ALONE"], 0, "wait:2.0")]),
    S("meadow", CW, "With its friends! There is safety in numbers. Together, the flock feels safe and happy.", hide=["daisy", "bramble", "mama"], part=1, tag="safety in numbers", pcam=CWP, cam2=W(CW, .92), pcam2=W(CWP, .94),
      fx=[("face", 0.05, "clover", "happy"), ("nod", "w:friends!", "woolly"), BOUNCE("w:happy.", n=2), ("nod", "w:safe", "clover")],
      words=[("w:happy.", "HAPPY!", .5, .22, 1.0, "sun", (.5, .3), .9)]),
    S("meadow", W(FL, .96), "Let's count the sheep in Clover's flock. One, two, three, four, five!", part=1, q=True, tag="count the flock", pcam=FL5P, cam2=W(FL, .92), pcam2=W(FL5P, 1.02),
      fx=[("nod", "w:One,", "clover"), ("nod", "w:two,", "woolly"), ("nod", "w:three,", "daisy"), ("nod", "w:four,", "bramble"), ("nod", "w:five!", "mama")],
      words=[("w:One,", "1", .2, .4, .9, "sun", (.14, .58), .7), ("w:two,", "2", .37, .4, .9, "sun", (.32, .58), .7), ("w:three,", "3", .53, .4, .9, "sun", (.5, .58), .7),
             ("w:four,", "4", .7, .4, .9, "sun", (.68, .58), .7), ("w:five!", "5", .86, .4, .9, "sun", (.86, .52), .7)]),
    S("meadow", CW, "Munch, munch! When Clover eats grass, she likes to see her friends nearby.", hide=["daisy", "bramble", "mama"], part=1, tag="munching near friends", pcam=CWP, cam2=W(CW, .94), pcam2=W(CWP, .95),
      props=[TU(560, 955, .7)], fx=[MUNCH(0.2, d=1.2), MUNCH("w:eats", d=.8), LIFT("w:see"), ("nod", "w:friends", "woolly")],
      words=[("w:Munch,:1", "MUNCH!", .62, .24, 1.0, "sun", (.5, .3), .9)]),
    S("meadow", Q20(CW), "Hmm. When sheep eat grass, do they like to see other sheep? Yes, or no?", hide=["daisy", "bramble", "mama"], part=1, q=True, tag="question 1b: see other sheep", pause=3.2,
      pcam=W(CWP, 1.08), cam2=W(Q20(CW), 1.1), pcam2=W(CWP, 1.14), props=[TU(560, 955, .7)], fx=[MUNCH(0.2, d=.8), EARS(1.6), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("meadow", W(FL, .96), "Yes! Clover looks up, and there they are. Her flock is right beside her!", part=1, tag="there they are", pcam=FLP, cam2=W(FL, .92), pcam2=W(FLP, .95),
      props=[TU(560, 955, .7)], fx=[LIFT("w:looks"), *NODS("w:there", ["woolly", "daisy", "bramble", "mama"]), BOUNCE("w:beside", n=2)],
      words=[("w:Yes!", "YES!", .5, .24, 1.1, "sun", (.5, .3), .9)]),
    S("zoo", say="Give yourself a big hug, like a cozy flock all together. Hug!", part=1, q=True, tag="give yourself a hug", pause=2.8,
      fx=[("hop", "w:Give", "milo"), ("to", "w:hug,", "#{p}milo", {"scaleX": 1.1, "scaleY": .92, "svgOrigin": "0 0", "duration": .3, "yoyo": True, "repeat": 3}, "Milo hugs himself"), ("hop", "wait:1.2", "milo")],
      words=[("w:Hug!", "HUG!", .8, .3, .9, "sun", (.5, .33), .8)], **MILO("zoo", 940)),
    S("meadow", CW, "Clover and Woolly snuggle up close. Snug as can be!", hide=["daisy", "bramble", "mama"], part=1, tag="Clover and Woolly snuggle", pcam=CWP, cam2=W(CW, .94), pcam2=W(CWP, .95),
      move={"clover": (430, 945, .46)}, fx=[("walk", "w:snuggle", "clover", 55, .8), ("face", "w:Snug", "clover", "happy"), ("nod", "w:Snug", "woolly"), BOUNCE("w:be!", n=2)],
      words=[("w:Snug", "SNUG!", .5, .22, 1.0, "sun", (.5, .3), .9)]),
    S("meadow", FL, "Brr! On a chilly day, sheep huddle close together, to stay warm.", part=1, tag="huddle to stay warm", pcam=FLR, pcam2=W(FLR, 1.03), cam2=W(FL, .94),
      move={"woolly": (800, 930, .52), "daisy": (1100, 940, .52), "bramble": (1420, 935, .52), "mama": (1740, 935, .6)},
      fx=[*TROT("w:huddle", -40, .8, ["daisy", "bramble", "mama"]), ("walk", "w:huddle", "woolly", -30, .8), BOUNCE("w:warm.", "daisy", 2), ("nod", "w:warm.", "bramble")],
      words=[("w:warm.", "WARM!", .5, .24, 1.0, "sun", (.5, .3), .9)]),
    S("meadow", W(FL, .96), "Daisy and Bramble munch the grass, side by side. Munch, munch!", part=1, tag="Daisy and Bramble munch", pcam=FLR, cam2=W(FL, .92), pcam2=W(FLR, 1.02),
      fx=[MUNCH("w:munch:1", "daisy", 1.0), MUNCH("w:side", "bramble", 1.0), MUNCH("w:munch:3", "daisy", .6)],
      words=[("w:munch:2", "MUNCH!", .62, .24, 1.0, "sun", (.5, .3), .9)]),
    S("meadow", FL, "Say it with me. Together is safe!", part=1, q=True, tag="say it: together is safe", pcam=FLP, cam2=W(FL, .96), pcam2=W(FLP, .97),
      fx=[*NODS("w:Together", ["woolly", "daisy", "bramble", "mama"]), BOUNCE("w:safe!", n=2)],
      words=[("w:Say", "SAY IT!", .5, .24, 1.1, "sun", (.5, .3), .9)]),
    S("meadow", Q20(FLQ), "Quick check! Where does a sheep feel safe? In its flock, or all alone?", part=1, q=True, tag="question 1c", pause=3.2, pcam=FLQP, cam2=W(Q20(FLQ), 1.1), pcam2=W(FLQP, 1.06),
      fx=[("nod", 0.3, "daisy"), EARS(1.0), ("signs", "w:flock,", ["FLOCK", "ALONE"], 0, "wait:2.0")]),
    S("meadow", FL, "In its flock! Great job, friends!", part=1, tag="great job 1", pcam=FLP, cam2=W(FL, .94), pcam2=W(FLP, .96),
      fx=[BOUNCE("w:flock!", n=2), *NODS("w:Great", ["woolly", "daisy", "bramble", "mama"])],
      words=[("w:Great", "GREAT!", .5, .24, 1.0, "sun", (.5, .3), 1.0)]),
    # ---------------------------------------------------------------- PART 2: follow the leader
    S("farm", FA, "Here is the second reason. Sheep follow each other. When one sheep walks, the others follow!", part=2, q=True, tag="reason 2: they follow", pcam=FAS, cam2=W(FA, .94), pcam2=FAP,
      move={"mama": (1380, 935, .6), "woolly": (1050, 935, .52), "daisy": (740, 940, .52), "bramble": (430, 940, .52), "clover": (130, 945, .46)},
      fx=[("walk", "w:walks,", "mama", 200, 1.6), *TROT("w:others", 170, 1.6, ["woolly", "daisy", "bramble", "clover"])],
      words=[("w:follow!", "FOLLOW!", .5, .24, 1.0, "sun", (.5, .3), .9)]),
    S("farm", Q20(FAQ), "Hmm. Mama walks to the barn. What will the flock do? Follow her, or stay?", part=2, q=True, tag="question 2a: follow or stay", pause=3.2,
      pcam=FAQP, cam2=W(Q20(FAQ), 1.1), pcam2=W(FAQP, 1.06), fx=[("nod", 0.3, "mama"), EARS(1.0, "woolly"), ("signs", "w:Follow", ["FOLLOW", "STAY"], 0, "wait:2.0")]),
    S("farm", FA, "Follow her! Mama walks, and Woolly follows, and Daisy follows, and Bramble follows, and Clover follows too!", part=2, tag="the flock follows Mama",
      pcam=FAS, cam2=W(FA, .96), pcam2=FAP,
      move={"mama": (1380, 935, .6), "woolly": (1050, 935, .52), "daisy": (740, 940, .52), "bramble": (430, 940, .52), "clover": (130, 945, .46)},
      fx=[("walk", "w:walks,", "mama", 200, 1.4), ("walk", "w:Woolly", "woolly", 170, 1.4), ("walk", "w:Daisy", "daisy", 170, 1.4), ("walk", "w:Bramble", "bramble", 170, 1.4),
          ("walk", "w:Clover", "clover", 160, 1.4)],
      words=[("w:too!", "TROT, TROT!", .5, .24, .9, "sun", (.5, .3), .8)]),
    S("farm", FM, "Often one sheep leads the way. Here, Mama is the leader, and the flock follows the leader!", hide=["daisy", "bramble", "clover", "woolly"], part=2, tag="Mama leads the way", pcam=FMP, cam2=W(FM, .92), pcam2=W(FMP, .94),
      props=[ARR(1840, 760, .8)], fx=[("nod", "w:leads", "mama"), SHOW("w:way.", "#{p}ar_w", "an arrow shows the way"), PULSE("w:leader,", "#{p}ar", 1.15, 2), BOUNCE("w:follows", "mama")],
      words=[("w:leader,", "LEADER!", .5, .22, 1.0, "sun", (.5, .3), .9)]),
    S("zoo_eve", say="Let's play follow the leader! Milo is the leader. Flap your wings, like me. Flap, flap!", part=2, q=True, tag="follow Milo: flap", pause=2.4,
      fx=[("hop", "w:play", "milo"), ("to", "w:Flap,:1", "#{p}milo", {"rotation": 8, "svgOrigin": "0 0", "duration": .2, "yoyo": True, "repeat": 7}, "Milo flaps"), ("hop", "wait:1.0", "milo")],
      words=[("w:Flap,:1", "FLAP!", .8, .3, .9, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    S("zoo", say="Now hop, like me. Hop, hop, hop!", part=2, q=True, tag="follow Milo: hop", pause=2.4,
      fx=[("hop", "w:Hop,:1", "milo"), ("hop", "w:Hop,:2", "milo"), ("hop", "w:hop!", "milo"), ("hop", "wait:1.0", "milo", 2)],
      words=[("w:Hop,:1", "HOP!", .8, .3, .9, "sun", (.5, .33), .8)], **MILO("zoo", 940)),
    S("zoo_eve", say="Now turn around, like me. Turn, turn, turn!", part=2, q=True, tag="follow Milo: turn", pause=2.4,
      fx=[("hop", "w:Now", "milo"), ("to", "w:Turn,:1", "#{p}milo", {"scaleX": -1, "svgOrigin": "0 0", "duration": .3, "yoyo": True, "repeat": 3}, "Milo turns around"), ("hop", "wait:1.0", "milo")],
      words=[("w:Turn,:1", "TURN!", .8, .3, .9, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    S("farm", (520, 740, 1300), "Clover plays follow the leader too. She follows Bramble. Step, step, step!", part=2, tag="Clover follows Bramble",
      pcam=WV("farm", ["clover", "bramble"], floor=.72, top=.46, pad=.1), cam2=(560, 740, 1240), pcam2=WV("farm", ["clover", "bramble"], stage=[CL(320, 945), BR(640, 940)], floor=.72, top=.46, pad=.1), hide=["mama", "woolly", "daisy"],
      move={"bramble": (520, 940, .52), "clover": (200, 945, .46)},
      fx=[("walk", "w:follows", "bramble", 120, 1.0), ("walk", "w:Step,:1", "clover", 120, 1.6), ("face", 0.05, "clover", "happy")],
      words=[("w:Step,:1", "STEP!", .62, .26, 1.0, "sun", (.5, .3), .9)]),
    S("farm", Q20(FAQ), "Hmm. Who is in front, leading the line? Mama, or Clover?", part=2, q=True, tag="question 2b: who leads", pause=3.2,
      pcam=FAQP, cam2=W(Q20(FAQ), 1.1), fx=[("nod", 0.3, "mama"), BOUNCE(1.0), ("signs", "w:Mama,", ["MAMA", "CLOVER"], 0, "wait:2.0")]),
    S("farm", FM, "Mama! She is in front, and the flock follows her.", hide=["daisy", "bramble", "clover", "woolly"], part=2, tag="Mama is in front", pcam=FMP, cam2=W(FM, .94), pcam2=W(FMP, .95),
      fx=[("nod", "w:Mama!", "mama"), BOUNCE("w:front,", "mama"), ("nod", "w:follows", "woolly")],
      words=[("w:Mama!", "MAMA!", .5, .22, 1.0, "sun", (.5, .3), .9)]),
    S("farm", FA, "Say it with me. Sheep follow the leader!", part=2, q=True, tag="say it: follow the leader", pcam=FAP, cam2=W(FA, .96), pcam2=W(FAP, .97),
      fx=[*NODS("w:Sheep", ["mama", "woolly", "daisy", "bramble", "clover"])],
      words=[("w:Say", "SAY IT!", .5, .24, 1.1, "sun", (.5, .3), .9)]),
    S("farm", Q20(FAQ), "Quick check! When one sheep walks away, what do the others do? Follow, or sleep?", part=2, q=True, tag="question 2c", pause=3.2,
      pcam=FAQP, cam2=W(Q20(FAQ), 1.1), pcam2=W(FAQP, 1.06), fx=[("nod", 0.3, "woolly"), EARS(1.0, "daisy"), ("signs", "w:Follow,", ["FOLLOW", "SLEEP"], 0, "wait:2.0")]),
    S("farm", FA, "They follow! Super, friends!", part=2, tag="super 2", pcam=WV("farm", FIVE, stage=LAST, floor=.72, top=.46, pad=.02), cam2=W(FA, .94), pcam2=FAE,
      move={"mama": (1460, 935, .6), "woolly": (1110, 935, .52), "daisy": (790, 940, .52), "bramble": (470, 940, .52), "clover": (170, 945, .46)},
      fx=[*TROT("w:follow!", 120, 1.0, ["mama", "woolly", "daisy", "bramble", "clover"]), BOUNCE("w:Super,", "clover", 2)],
      words=[("w:Super,", "SUPER!", .5, .24, 1.2, "sun", (.5, .3), .9)]),
    # ---------------------------------------------------------------- PART 3: calling and remembering
    S("meadow", AW, "Here is the third reason. Sheep do not like to be away from their flock. Look! Clover walks over to munch a pink flower.", part=3, q=True,
      tag="reason 3: a little way off", pcam=AWP, cam2=W(AW, .96), pcam2=W(AWP, .96), move={**AWAY, "clover": (380, 945, .46)}, props=[TU(170, 955, .8)],
      fx=[("to", "w:walks", "#{p}clover", {"scaleX": -1, "transformOrigin": "50% 100%", "duration": .2}, "Clover turns around"), ("walk", "w:walks", "clover", -100, 1.2),
          MUNCH("w:munch", d=1.0)],
      words=[("w:away", "AWAY?", .5, .24, 1.0, "sun", (.5, .3), .9)]),
    S("meadow", AW, "Clover looks up. Her friends are over there! So she calls, with a high baa. Baa!", part=3, tag="Clover calls baa", pcam=AWP, cam2=W(AW, .94), pcam2=W(AWP, .95),
      move=AWAY, props=[TU(170, 955, .8)], fx=[LIFT("w:looks"), EARS("w:friends"), LIFT("w:calls,"), BAA("w:baa."), BAA("w:Baa!")],
      words=[("w:Baa!", "BAA!", .3, .3, 1.2, "sun", (.5, .3), 1.0)]),
    S("meadow", Q20(AW), "Hmm. What does Clover do now? Go back to her flock, or stay far away?", part=3, q=True, tag="question 3a: back or away", pause=3.2,
      pcam=W(AWP, 1.06), cam2=W(Q20(AW), 1.06), pcam2=W(AWP, 1.12), move=AWAY, props=[TU(170, 955, .8)], fx=[EARS(0.3), ("nod", 1.0, "woolly"), ("signs", "w:back", ["BACK", "AWAY"], 0, "wait:2.0")]),
    S("meadow", AW, "Back to her flock! Trot, trot, trot. Now Clover is happy again, with all her friends.", part=3, tag="Clover trots back", pcam=WV("meadow", ["clover", "woolly", "daisy", "bramble", "mama"], stage=[CL(450, 945), WO(990, 930, f=True), DA(1305, 940, f=True), BR(1625, 935, f=True), MA(1960, 935, .6, f=True)], floor=.72, top=.46, pad=.02), cam2=W(AW, .96),
      pcam2=WV("meadow", ["clover", "woolly", "daisy", "bramble", "mama"], stage=[CL(650, 945), WO(990, 930, f=True), DA(1305, 940, f=True), BR(1625, 935, f=True), MA(1960, 935, .6, f=True)], floor=.72, top=.46, pad=.02),
      move=AWAY, props=[TU(170, 955, .8)], fx=[("walk", "w:Trot,:1", "clover", 390, 2.2), ("face", "w:happy", "clover", "happy"), *NODS("w:happy", ["woolly", "daisy"]), BOUNCE("w:again.", n=2)],
      words=[("w:happy", "HAPPY!", .5, .24, 1.0, "sun", (.5, .42), .9)]),
    S("zoo", say="Say a high little baa, like Clover. Baa!", part=3, q=True, tag="say a high baa", pause=2.6,
      fx=[("hop", "w:Say", "milo"), ("hop", "w:Baa!", "milo"), ("hop", "wait:1.0", "milo")],
      words=[("w:Baa!", "BAA!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo", 940)),
    S("paper_blue", BRD, "And here is a surprise. Sheep can remember the faces of their friends!", part=3, q=True, tag="they remember faces", pcam=FCP, cam2=W(BRD, .96), pcam2=W(FCP, 1.03),
      actors=FACES, fx=[("nod", "w:surprise.", "woolly"), ("nod", "w:remember", "daisy"), ("nod", "w:faces", "bramble"), ("nod", "w:friends!", "mama")],
      words=[("w:faces", "FACES!", .5, .2, 1.0, "sun", (.5, .3), .9)]),
    S("paper_blue", Q20(BRD), "Hmm. Can a sheep remember its friends' faces? Yes, or no?", part=3, q=True, tag="question 3b: remember faces", pause=3.2, pcam=FCQ, pcam2=W(FCQ, 1.04), cam2=W(Q20(BRD), 1.1),
      actors=FACES, fx=[("nod", 0.4, "daisy"), ("nod", 1.4, "bramble"), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("paper_blue", BRD, "Yes! Sheep remember lots of friends' faces, for a long, long time.", part=3, tag="for a long time", pcam=FCP, cam2=W(BRD, .94), pcam2=W(FCP, 1.03),
      actors=FACES, fx=[*NODS("w:remember", ["woolly", "daisy", "bramble", "mama"]), BOUNCE("w:long,", "daisy"), BOUNCE("w:time.", "woolly")],
      words=[("w:Yes!", "YES!", .5, .2, 1.1, "sun", (.5, .3), .9)]),
    S("meadow", W(FL, .96), "Point to Daisy! She has a flower in her wool. Can you find her?", part=3, q=True, tag="point to Daisy", pause=2.6, pcam=FLP, cam2=W(FL, .92), pcam2=W(FLP, .95),
      fx=[("nod", "wait:0.8", "daisy"), BOUNCE("wait:1.2", "daisy", 2)],
      words=[("w:Daisy!", "DAISY?", .5, .24, 1.0, "sun", (.5, .3), .9)]),
    S("zoo_eve", say="Wave hello to a friend, like this. Hello, friend!", part=3, q=True, tag="wave to a friend", pause=2.6,
      fx=[("hop", "w:Wave", "milo"), ("to", "w:like", "#{p}milo", {"rotation": 8, "svgOrigin": "0 0", "duration": .25, "yoyo": True, "repeat": 5}, "Milo waves"), ("hop", "wait:1.0", "milo")],
      words=[("w:Hello,", "HELLO!", .8, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 940)),
    S("meadow", CW, "Say it with me. I know my friends!", hide=["daisy", "bramble", "mama"], part=3, q=True, tag="say it: I know my friends", pcam=CWP, cam2=W(CW, .96), pcam2=W(CWP, .97),
      fx=[("nod", "w:know", "clover"), ("nod", "w:friends!", "woolly"), BOUNCE("w:friends!", n=2)],
      words=[("w:Say", "SAY IT!", .5, .22, 1.1, "sun", (.5, .3), .9)]),
    S("meadow", Q20(AW), "Quick check! When a sheep is away from its flock, what does it say? Baa, or moo?", part=3, q=True, tag="question 3c", pause=3.2,
      pcam=W(AWP, 1.06), cam2=W(Q20(AW), 1.06), pcam2=W(AWP, 1.12), move=AWAY, props=[TU(170, 955, .8)], fx=[LIFT(0.4), ("signs", "w:Baa,", ["BAA", "MOO"], 0, "wait:2.0")]),
    S("meadow", FL, "Baa! You remembered! Hooray for Clover and her flock!", part=3, tag="you remembered", pcam=FLP, cam2=W(FL, .94), pcam2=W(FLP, .95),
      fx=[BAA("w:Baa!"), BOUNCE("w:Hooray", n=2), *NODS("w:flock!", ["woolly", "daisy", "bramble", "mama"])],
      words=[("w:remembered!", "YES!", .5, .24, 1.3, "sun", (.5, .3), 1.0)]),
    # ---------------------------------------------------------------- QUIZ
    S("zoo_eve", (960, 560, 1860), "Safe together, follow the leader, and a high baa! Now it is quiz time!", part=4, tag="quiz time", pcam=(960, 560, 1800),
      words=[("w:quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:quiz", "milo", 2)]),
    S("meadow", Q20(FLQ), "Do sheep feel safe in a flock, or all alone?", part=4, q=True, tag="quiz 1", pause=3.2, pcam=FLQP, cam2=W(Q20(FLQ), 1.1),
      fx=[("nod", 0.3, "woolly"), ("signs", "w:flock,", ["FLOCK", "ALONE"], 0, "wait:2.0")]),
    S("meadow", FL, "In a flock! Safe together!", part=4, tag="quiz 1: flock", pcam=FLP, cam2=W(FL, .96),
      fx=[*NODS("w:flock!", ["woolly", "daisy", "bramble", "mama"]), BOUNCE("w:Safe", n=2)], words=[("w:flock!", "FLOCK!", .5, .24, 1.0, "sun", (.5, .3), .9)]),
    S("farm", Q20(FAQ), "When Mama walks, what does the flock do? Follow her, or run away?", part=4, q=True, tag="quiz 2", pause=3.2, pcam=FAQP, cam2=W(Q20(FAQ), 1.1),
      fx=[("nod", 0.3, "mama"), ("signs", "w:Follow", ["FOLLOW", "RUN"], 0, "wait:2.0")]),
    S("farm", FA, "They follow her! Trot, trot!", part=4, tag="quiz 2: follow", pcam=WV("farm", FIVE, stage=LAST, floor=.72, top=.46, pad=.02), cam2=W(FA, .96), pcam2=FAE,
      move={"mama": (1460, 935, .6), "woolly": (1110, 935, .52), "daisy": (790, 940, .52), "bramble": (470, 940, .52), "clover": (170, 945, .46)},
      fx=[*TROT("w:follow", 120, 1.2, ["mama", "woolly", "daisy", "bramble", "clover"])], words=[("w:follow", "FOLLOW!", .5, .24, 1.0, "sun", (.5, .3), .9)]),
    S("paper_blue", Q20(BRD), "Can sheep remember their friends' faces? Yes, or no?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=FCQ, pcam2=W(FCQ, 1.04), cam2=W(Q20(BRD), 1.1),
      actors=FACES, fx=[("nod", 0.4, "mama"), ("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("paper_blue", BRD, "Yes! For a long, long time!", part=4, tag="quiz 3: yes", pcam=FCP, cam2=W(BRD, .96),
      actors=FACES, fx=[*NODS("w:Yes!", ["woolly", "daisy", "bramble", "mama"])], words=[("w:Yes!", "YES!", .5, .2, 1.1, "sun", (.5, .3), .9)]),
    # ---------------------------------------------------------------- RECAP + GOODBYE + LIKE AND SUBSCRIBE
    S("paper", (960, 600, 1900), "Sheep feel safe together, they follow the leader, and they call baa to their flock. Now you know why!", part=4, tag="recap",
      pcam=(960, 700, 2500), cam2=(960, 620, 1700),
      actors=[("woolly", "sheep_woolly", 380, 780, .4, False), ("clover", "lamb", 640, 790, .34, True),
              ("daisy", "sheep_daisy", 860, 790, .38, False), ("mama", "sheep_mama", 1100, 790, .42, False),
              ("bramble", "sheep_bramble", 1600, 790, .42, True)],
      props=[ARR(1310, 700, .5, nm="r2")],
      fx=[*NODS("w:safe", ["woolly", "clover"]), SHOW("w:follow", "#{p}r2_w", "the arrow comes in"), ("nod", "w:leader,", "mama"), ("nod", "w:leader,", "daisy"),
          ("nod", "w:baa", "bramble"), BAA("w:baa", "bramble")],
      words=[("w:safe", "1", .26, .3, 1.0, "sun", (.18, .2), .9), ("w:leader,", "2", .557, .3, 1.0, "sun", (.18, .5), .9), ("w:baa", "3", .83, .3, 1.0, "sun", (.18, .78), .9)]),
    S("meadow", FL, "Thank you, Clover, and thank you, flock! See you next time on the farm!", part=4, tag="goodbye friends", pcam=FLP, cam2=W(FL, .96),
      fx=[("nod", "w:Clover,", "clover"), *NODS("w:flock!", ["woolly", "daisy", "bramble", "mama"]), BOUNCE("w:See", n=2), ("face", 0.02, "clover", "happy")],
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
    {"id": "zc_ep39_short1", "title": "Why Do Sheep Like Their Flock?", "band": ("DO SHEEP FEEL", "SAFE?"), "thumb_text": "BEST FRIENDS!", "part": 1,
     "extra_first": [S("meadow", CW, "Why do sheep like to be in a flock? Look how close they stay!", hide=["daisy", "bramble", "mama"], part=1, q=True, tag="hook: why a flock?",
                       pcam=CWP, pcam2=W(CWP, .94), cam2=W(CW, .92), fx=[("face", 0.05, "clover", "happy"), ("nod", "w:flock?", "woolly"), BOUNCE("w:close", n=2)],
                       words=[("w:flock?", "?", .5, .24, 1.8, "sun", (.5, .3), 1.5)])]},
    {"id": "zc_ep39_short2", "title": "Do Sheep Follow the Leader?", "band": ("DO SHEEP", "FOLLOW?"), "thumb_text": "THIS WAY!", "part": 2,
     "extra_first": [S("farm", FM, "Do sheep follow the leader? Watch Mama walk!", hide=["daisy", "bramble", "clover", "woolly"], part=2, q=True, tag="hook: follow?",
                       pcam=FMP, pcam2=W(FMP, .94), cam2=W(FM, .9), fx=[("nod", "w:leader?", "mama"), ("walk", "w:walk!", "mama", 80, .8)],
                       words=[("w:leader?", "?", .5, .22, 1.8, "sun", (.5, .3), 1.5)])]},
    {"id": "zc_ep39_short3", "title": "Can Sheep Remember Faces?", "band": ("CAN SHEEP", "REMEMBER?"), "thumb_text": "I KNOW YOU!", "part": 3,
     "extra_first": [S("meadow", CW, "Can a sheep remember its friends? Listen to Clover call!", hide=["daisy", "bramble", "mama"], part=3, q=True, tag="hook: remember?",
                       pcam=CWP, pcam2=W(CWP, .94), cam2=W(CW, .92), fx=[LIFT("w:Listen"), BAA("w:call!"), ("nod", "w:friends?", "woolly")],
                       words=[("w:friends?", "?", .5, .22, 1.8, "sun", (.5, .3), 1.5)])]},
]

TA = lambda acts: [(a[1], a[2], a[3], a[4], a[5] if len(a) > 5 else False) for a in acts]      # thumb.py wants (kind, x, y, scale, flip)
# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep39": {"place": "meadow", "cam": (960, 700, 1500),       # the flock bunched around little Clover (back row first, Clover in front)
                "actors": [("sheep_mama", 960, 860, .72, False), ("sheep_woolly", 600, 900, .66, False), ("sheep_bramble", 1330, 900, .66, True),
                           ("sheep_daisy", 760, 990, .62, False), ("lamb", 1110, 1010, .58, True)], "props": [],
                "words": [("SAFE HERE!", 960, 170, 170, "sun")]},
    "zc_ep39_short1": {"place": "meadow", "cam": (915, 740, 1400),
                       "actors": [("sheep_woolly", 1120, 920, .62, True), ("lamb", 700, 960, .56, False)], "props": [], "words": [("BEST FRIENDS!", 540, 1640, 150, "sun")]},
    "zc_ep39_short2": {"place": "farm", "cam": (1480, 800, 1300), "actors": [("sheep_mama", 1400, 935, .62, False)], "props": [(A16.arrow, 1700, 760, .5)], "words": [("THIS WAY!", 540, 1640, 180, "sun")]},
    "zc_ep39_short3": {"place": "paper_blue", "cam": (960, 760, 1300), "actors": TA(FACES), "props": [], "words": [("I KNOW YOU!", 540, 1640, 170, "sun")]},
}
