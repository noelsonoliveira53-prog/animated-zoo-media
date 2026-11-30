"""zc_ep21: "How Does a Lamb Find Its Mama?" - Farm week, fact lesson (2D, docs/CARTOON_RUN.md "A fact lesson and its three Shorts", "VIRAL
PACKAGING", "MAIN INTRO", "GOODBYE: LIKE AND SUBSCRIBE"), with the 3D music-and-sync process ("beat"). Cold open on the animal's sound (the shape of
the channel's best video, IMPROVE 2026-11-28/29): "Baa! How does a lamb find its mama?" over a meadow full of sheep. Clover is never lost: she plays
"find Mama" in the meadow and Mama is always close by. Milo says his name after the hook; the main intro right after the hook and again as the last
shots; Milo's like-and-subscribe goodbye right before the closing intro. Three parts ("Clover's three clever ways"), each cut whole into one Short:
1. the voice: a lamb calls "baa" and Mama calls back; each sheep's baa has its own sound; mamas and lambs can know each other just by their calls;
   a lamb just two days old already knows its mama's baa,
2. the smell: up close Mama sniffs her lamb; when a lamb is born Mama licks it clean and sniffs it; in just a few hours she learns her own lamb's
   smell; up close she checks with her nose,
3. the flock: a group of sheep is a flock and sheep like to stay close together; a mama sheep is a ewe, a baby sheep is a lamb; from far away they
   look for each other and call.
Quiz, recap, goodbye to Clover and Mama (no "Bye-bye"), the like-and-subscribe line, the intro.

FACTS, read at the source on Nov 30 2026, about 2:05-2:20 AM ET (pages read by the session's page reader; quotes are exact, and capped at 125
characters, so long sentences are quoted as exact fragments):
 [FYM] Frontiers for Young Minds, "BAA, BAA: Can Sheep Talk to Each Other?" (kids.frontiersin.org/articles/10.3389/frym.2022.703514, read):
   "Studies show that sheep really can recognize each other's voices and communicate vocally."
   "Sheep can do this because each sheep's bleat has its own vocal signature."
   "In one study, 48-h-old lambs had to choose between the bleat of their mother"
 [SJ] Searby & Jouventin 2003, "Mother-lamb acoustic recognition in sheep: a frequency coding", Proc R Soc B (PMC1691449, abstract read):
   "Our results show that ewes and their lambs can recognize each other based solely on their calls."
   "Whereas identification at the udder is only olfactory"   "distance recognition is performed through visual and acoustic cues"
 [SEBE] Sebe et al. 2011, "How and when do lambs recognize the bleats of their mothers?", Bioacoustics (bioacoustics.info, abstract read):
   "An indication of vocal discrimination was already present at 24 hr and at 48 hr lambs spent significantly more time near their mother."
 [OI] Wikipedia, Olfactory imprinting in sheep (read): "After giving birth, the ewe will lick her lambs clean of fluid and membranes."
   "a large part of which involves licking and sniffing"   "ewes having just given birth imprint onto their lambs on the basis of olfactory cues."
   "quickly memorize the smell of her offspring"   "within 2 to 4 hours, but complete selectivity can take around 24 hours to develop."
 [FW] Farmer's Weekly SA, "Help ewes bond with lambs" (read): "Smell is the primary mechanism that sheep use to recognise their young"
   "This odour is highly attractive to ewes, but only for the first two hours after birth."   "Within this time frame ewes memorise their offspring's scent."
 [WS] Wikipedia, Sheep (first 40,000 characters read verbatim): "An adult female is referred to as a ewe"   "and a young sheep as a lamb."
   "A group of sheep is called a flock."   "Sheep are flock animals and strongly gregarious"   "All sheep have a tendency to congregate close to other members of a flock"
 Not readable today (nothing taken from them): HAL hal-01129599 (access denied), Britannica "sheep" (permission error).
 Said as: a lamb calls "baa" and Mama calls back [SJ, FYM]; every sheep's baa has its own sound, like your voice [FYM "its own vocal signature"];
 mamas and lambs can know each other just by their calls [SJ]; Mama knows Clover's voice and Clover knows Mama's [SJ, FYM]; a lamb just two days old
 already knows its mama's baa [SEBE 48 hr, FYM 48-h-old]; up close Mama sniffs her lamb / checks with her nose [SJ "at the udder is only olfactory",
 FW, OI]; when a lamb is born Mama licks it clean and sniffs it [OI]; in just a few hours Mama learns her own lamb's smell [OI 2-4 hours, FW first two
 hours]; a group of sheep is a flock [WS]; sheep like to stay close together [WS]; a mama sheep is a ewe, a baby sheep is a lamb [WS]; from far away
 they look for each other and call [SJ "visual and acoustic cues"].
 Read but NOT said: the exact hours; low "rumble" calls; drinking milk (only a summary line of WS, not verbatim); recognizing faces (WS summary only);
 numbers of lambs; anything about lambs getting lost.
 Kid safety: copy-me moves are saying baa, cupping a hand behind your ear, wiggling your nose and sniffing, hugging yourself, huddling up small, looking
 left and right. Nobody is hurt, lost, crying or trapped: Clover plays "find Mama" in the meadow and Mama is always in sight or close by.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import art, art2, kit
import art_za_ep16 as A16     # lamb / sheep kinds (Clover, Mama, Woolly, Daisy, Bramble), meadow, meadow_gold, barn
import art_za_ep20 as A20     # bigsun (the board's two days)
import art_zc_ep21 as A       # calls_*, smell, clock, heart, ear, nose
from kit import Kit, S, prop, W
from intro import INTRO_STAGES, intro_shots, SUBSCRIBE_LINE

EP = {"id": "zc_ep21", "nest": True, "beat": True, "voice": "af_heart", "speed": 0.8, "gap": 0.42, "music": 0.5, "lead_in": 0.3, "tail": 1.0,
      "title": "How Does a Lamb Find Its Mama?", "thumb_text": "BAA?", "series": "Animal Facts with Milo",
      "description": ("How does a lamb find its mama? Find Clover the lamb's three clever ways with Milo the bluebird! A gentle farm animal lesson for "
                      "ages 2-6 with questions to answer, sheep to count, moves to copy and a quiz at the end.\n"
                      "Kids learn that a lamb and its mama know each other's voices, because every sheep's baa has its own sound; that up close a mama "
                      "sheep sniffs her lamb, because she learns her own lamb's smell just a few hours after it is born; and that sheep like to stay close "
                      "together in a flock, where a mama sheep is called a ewe and a baby sheep is called a lamb.\n\n"
                      "The Animated Zoo makes gentle, colorful videos for little learners. New videos every day! Made with care for ages 2-6. "
                      "Every fact is checked against trusted sources and every script is reviewed for kid safety before publishing.\n\n"
                      "WHERE THE FACTS COME FROM\nFrontiers for Young Minds (Can Sheep Talk to Each Other?); Searby and Jouventin, Proceedings of the Royal "
                      "Society B (mother-lamb acoustic recognition in sheep); Sebe and others, Bioacoustics (how lambs recognize the bleats of their "
                      "mothers); Farmer's Weekly (helping ewes bond with lambs); Wikipedia (Sheep; Olfactory imprinting in sheep)."),
      "tags": ["how does a lamb find its mama", "lamb facts for kids", "sheep facts for kids", "baby lamb", "mama sheep", "ewe and lamb", "flock of sheep",
               "farm animals for kids", "animal sounds for kids", "animal facts for kids", "learning videos for toddlers", "preschool",
               "Milo the bluebird", "The Animated Zoo"]}

CL = lambda x, y, s=.52, f=False: ("clover", "lamb", x, y, s, f)
MA = lambda x, y, s=.74, f=False: ("mama", "sheep_mama", x, y, s, f)
WO = lambda x, y, s=.6, f=False: ("woolly", "sheep_woolly", x, y, s, f)
DA = lambda x, y, s=.6, f=False: ("daisy", "sheep_daisy", x, y, s, f)
MI = lambda x, y, s=.6: ("milo", "milo", x, y, s, False, True)
# boxes (rig units -260..330 wide, 470 tall): at .52 Clover is 135 left / 172 right of her feet; at .6 a sheep 156 / 198; at .74 Mama 192 / 244 (mirrored: 244 / 192)
STAGES = {
    "meadow": [CL(270, 945), WO(660, 925), DA(1060, 940, f=True), MA(1520, 935, f=True)],     # the flock: nobody inside another
    "farm": [CL(520, 935), MA(1010, 935, f=True), MI(300, 500)],                              # Clover and Mama close together, nose to nose
    "barn": [CL(820, 940, .46), MA(1240, 935, f=True)],
    "meadow_gold": [CL(500, 945), MA(1420, 935, f=True)],                                    # far apart in the low sun
    "zoo": [("milo", "milo", 960, 940, 1.1)],
    "zoo_eve": [("milo", "milo", 960, 940, 1.0)],
    **INTRO_STAGES,
}
K = Kit(STAGES); P, C, V, WV = K.P, K.C, K.V, K.WV
WIDE = (960, 540, 1920)
MILO = lambda place, w=760: dict(cam=C(place, "milo", "body", w), pcam=V(place, "milo", "body", 1100, 0, -90))


def PULSE(at, sel, k=1.2, n=1, o="50% 50%"): return ("to", at, sel, {"scale": k, "transformOrigin": o, "duration": .2, "yoyo": True, "repeat": 2 * n - 1}, "a picture pulses")
def SHOW(at, sel, what="it shows"): return ("to", at, sel, {"opacity": 1, "duration": .25}, what)
def HIDE(at, sel, what="it goes"): return ("to", at, sel, {"opacity": 0, "duration": .25}, what)
def BAA(at, who="clover"):          # the mouth opens for a call (the voice is the narrator's: no sound effect on top)
    return ("to", at, f"#{{p}}{who}-jaw", {"opacity": 1, "duration": .1, "yoyo": True, "repeat": 1, "repeatDelay": .45}, f"{who} calls")
def LIFT(at, who="clover", n=1):     # the head lifts to call
    return ("to", at, f"#{{p}}{who}-neck", {"rotation": -8, "svgOrigin": "150 -290", "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{who} lifts her head")
def SNIFF(at, who="mama", n=2):      # the head dips and bobs: sniffing
    return ("to", at, f"#{{p}}{who}-neck", {"rotation": 12, "svgOrigin": "150 -290", "duration": .3, "yoyo": True, "repeat": 2 * n - 1, "ease": "sine.inOut"}, f"{who} sniffs")
def EARS(at, who="clover", n=2):     # the ear flicks: listening
    return ("to", at, f"#{{p}}{who}-ear", {"rotation": -16, "svgOrigin": "160 -340", "duration": .2, "yoyo": True, "repeat": 2 * n - 1}, f"{who} listens")


# ------------------------------------------------------------------ cameras
CW = C("meadow", "clover", "head", 880, 120, 10); CWP = V("meadow", "clover", "head", 1300, 80, 60)                 # Clover's face in the meadow
MW = C("meadow", "mama", "head", 980, -110, 20); MWP = V("meadow", "mama", "head", 1400, -80, 60)                   # Mama's face in the meadow
FL = (920, 640, 1900); FLP = WV("meadow", ["clover", "woolly"], floor=.72, top=.46, pad=.08)                        # the flock
FLR = WV("meadow", ["daisy", "mama"], floor=.72, top=.46, pad=.08)
FL4P = WV("meadow", ["clover", "woolly", "daisy", "mama"], floor=.72, top=.46, pad=.03)       # 9:16: the whole flock (small, but nobody cut)
WDP = WV("meadow", ["woolly", "daisy"], floor=.72, top=.46, pad=.06)
FT = (790, 720, 1160); FTP = WV("farm", ["clover", "mama"], floor=.72, top=.46, pad=.12)
FTPC = WV("farm", ["clover", "mama"], floor=.66, top=.42, pad=.05)      # 9:16 close on the two: feet well above the caption                            # Clover and Mama together
FC = C("farm", "clover", "head", 760, 110, 10); FCP = V("farm", "clover", "head", 1100, 60, 60)
FM = C("farm", "mama", "head", 820, -110, 20); FMP = V("farm", "mama", "head", 1200, -60, 60)
BN = (1030, 700, 1100); BNP = WV("barn", ["clover", "mama"], floor=.72, top=.46, pad=.12)
GW = WIDE; GWP = WV("meadow_gold", ["clover", "mama"], floor=.72, top=.46, pad=.03)
GC = C("meadow_gold", "clover", "head", 880, 120, 10); GCP = V("meadow_gold", "clover", "head", 1300, 80, 60)
GM = C("meadow_gold", "mama", "head", 980, -110, 20); GMP = V("meadow_gold", "mama", "head", 1400, -80, 60)

# the calls at the mouths (mouth = PT (290, -292) x scale; Mama faces left)
def CALL(place, who, col, hidden=True, s=None, up=False):     # up: the arcs sit on top of the head and open upward (clear of a neighbour)
    a = K.actor(place, who); x, y, sc, f = a[2], a[3], a[4], len(a) > 5 and a[5]
    mx, my = round(x + (-1 if f else 1) * 315 * sc), round(y - 300 * sc)
    if up: mx, my = round(x + (-1 if f else 1) * 222 * sc), round(y - 480 * sc)
    fn = getattr(A, f"calls_{col}" + ("_up" if up else "_l" if f else ""))
    return prop(f"{who}call", fn, mx, my, s or round(sc * .9, 2), hidden)


SMELL = lambda place="farm", hidden=True: prop("sm", A.smell, *{"farm": (736, 700), "barn": (990, 680)}[place], .45, hidden)
BOARD_VOICES = [("bw", "sheep_woolly", 540, 880, .42, False), ("bd", "sheep_daisy", 900, 880, .42, False), ("bc", "lamb", 1270, 880, .36, False)]
VOICE_CALLS = lambda: [prop("vw", A.calls_blue, 672, 754, .42, p=(672, 754, .42)), prop("vd", A.calls_gold, 1032, 754, .42, p=(1032, 754, .42)),
                       prop("vc", A.calls_pink, 1384, 772, .36, p=(1384, 772, .36))]
BOARD_NAMES = [("bm", "sheep_mama", 760, 880, .62, False), ("bl", "lamb", 1220, 880, .44, False)]
EAR = lambda: prop("ear", A.ear, 960, 620, .9, p=(960, 680, .62))
CLOCK = lambda: prop("ck", A.clock, 960, 620, 1.0, p=(960, 680, .62))
NOSE = lambda: prop("ns", A.nose, 960, 640, 1.0, p=(960, 700, .62))
SUNS = lambda: [prop("s1", A20.bigsun, 700, 620, .9, p=(800, 600, .5)), prop("s2", A20.bigsun, 1220, 620, .9, p=(1120, 600, .5))]
RECAP = lambda: [prop("ra", A.calls_pink, 330, 640, 1.3, p=(860, 520, .6)), prop("rn", A.nose, 960, 660, .75, p=(960, 690, .42))]
RECAP_FLOCK = [("rf1", "sheep_woolly", 1450, 800, .34, False), ("rf2", "sheep_daisy", 1640, 810, .34, True), ("rf3", "lamb", 1545, 860, .28, False)]

SHOTS = [
    # ---------------------------------------------------------------- HOOK (cold open on the sound and the question: a meadow full of sheep)
    S("meadow", FL, "Baa! How does a lamb find its mama? Look at all these sheep!", q=True, tag="hook: baa, so many sheep", pcam=FLP, cam2=W(FL, .94),
      props=[CALL("meadow", "clover", "pink")], fx=[BAA(0.35), LIFT(0.2), SHOW(0.3, "#{p}clovercall_w", "Clover's call"), PULSE("w:sheep!", "#{p}woolly", 1.04, 1, "50% 100%")],
      words=[("w:Baa!", "BAA!", .14, .2, 1.1, "sun", (.3, .3), 1.0), ("e:mama?", "?", .62, .2, 1.6, "sun", (.75, .3), 1.2)]),
    S("meadow", CW, "This is Clover the lamb. She is playing a game: find Mama!", tag="hook: Clover plays", hide=["woolly", "daisy", "mama"], pcam=CWP, cam2=W(CW, 1.06),
      fx=[("face", 0.02, "clover", "happy"), ("hop", "w:game", "clover"), EARS("w:Mama!")], words=[("w:Mama!", "FIND MAMA!", .7, .22, .9, "sun", (.5, .3), .8)]),
    S("farm", say="I'm Milo the bluebird. Let's find out how Clover finds her mama!", q=True, tag="hook: Milo", hide=["clover", "mama"], fx=[("hop", "w:mama!", "milo")],
      words=[("w:mama!", "MAMA!", .8, .45, 1.0, "sun", (.5, .33), .9)], **dict(cam=C("farm", "milo", "body", 900), pcam=V("farm", "milo", "body", 1100, 0, -90))),
    *intro_shots(),
    S("farm", W(FT, 1.08), "Clover has three clever ways. Let's find them, one by one!", q=True, tag="three ways", trans="iris", hide=["milo"], pcam=W(FTP, 1.06), cam2=W(FT, 1.16),
      fx=[("nod", "w:three", "clover"), ("nod", "w:one:1", "mama")],
      words=[("w:three", "1", .25, .2, 1.1, "sun", (.3, .3), 1.0), ("w:ways.", "2", .5, .2, 1.1, "sun", (.5, .3), 1.0), ("w:one:1", "3", .75, .2, 1.1, "sun", (.7, .3), 1.0)]),
    # ---------------------------------------------------------------- PART 1: the voice
    S("meadow", CW, "Clever way number one! How does Clover call her mama?", part=1, q=True, tag="way 1", hide=["woolly", "daisy", "mama"], pcam=CWP, pcam2=W(CWP, .92), cam2=W(CW, 1.05),
      fx=[EARS(0.4)], words=[("w:one!", "1", .72, .2, 1.4, "sun", (.3, .3), 1.2), ("e:mama?", "?", .86, .4, 1.8, "sun", (.75, .32), 1.2)]),
    S("meadow", W(CW, 1.25), "Does she say baa? Or moo?", part=1, q=True, tag="question 1a", pause=3.2, hide=["woolly", "daisy", "mama"], pcam=W(CWP, 1.1), pcam2=W(CWP, 1.0), cam2=W(CW, 1.15),
      fx=[("signs", "w:baa?", ["BAA", "MOO"], 0, "wait:2.0")]),
    S("meadow", FL, "Baa! Clover calls, baa! And Mama calls back, baa!", part=1, tag="Clover calls, Mama answers", pcam=FL4P, cam2=W(FL, .95),
      props=[CALL("meadow", "clover", "pink"), CALL("meadow", "mama", "blue", up=True)],
      fx=[BAA("w:calls,"), LIFT("w:calls,"), SHOW("w:calls,", "#{p}clovercall_w", "Clover's call"), BAA("w:back,", "mama"), LIFT("w:back,", "mama"), SHOW("w:back,", "#{p}mamacall_w", "Mama's call")],
      words=[("w:calls,", "BAA!", .14, .2, 1.0, "sun", (.3, .3), .9), ("w:back,", "BAA!", .82, .14, 1.0, "sun", (.7, .3), .9)]),
    S("paper", (960, 640, 1700), "Every sheep's baa has its own sound. Just like your voice!", part=1, tag="board: own sound", pcam=(930, 740, 1850), cam2=(960, 660, 1600),
      actors=BOARD_VOICES, props=VOICE_CALLS(), fx=[PULSE("w:Every", "#{p}vw", 1.15, 1, "0% 50%"), PULSE("w:baa", "#{p}vd", 1.15, 1, "0% 50%"), PULSE("w:own", "#{p}vc", 1.15, 1, "0% 50%")],
      words=[("w:own", "ITS OWN SOUND!", .5, .14, .85, "sun", (.5, .3), .6)]),
    S("meadow", W(FL, .96), "Woolly says baa. Daisy says baa. And they all sound a little different!", part=1, tag="the flock's baas", pcam=WDP, cam2=W(FL, .9),
      props=[CALL("meadow", "woolly", "blue", up=True), CALL("meadow", "daisy", "gold", up=True)],
      fx=[BAA("w:Woolly", "woolly"), SHOW("w:Woolly", "#{p}woollycall_w", "Woolly's call"), BAA("w:Daisy", "daisy"), SHOW("w:Daisy", "#{p}daisycall_w", "Daisy's call"), ("nod", "w:different!", "mama")],
      words=[("w:different!", "DIFFERENT!", .5, .14, 1.0, "sun", (.5, .28), .85)]),
    S("zoo", say="Can you call, like a little lamb? Baa! Baa!", part=1, q=True, tag="say baa", pause=3.0, fx=[("hop", "w:call,", "milo"), ("hop", "w:Baa!:1", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Baa!:1", "BAA! BAA!", .82, .3, .9, "sun", (.5, .33), .8), ("wait:0.4", "YOUR TURN!", .82, .5, .7, "pill", (.5, .5), .7)], **MILO("zoo", 940)),
    S("meadow", MW, "Mama knows Clover's voice. And Clover knows Mama's voice!", part=1, tag="they know each other's voices", hide=["woolly", "daisy", "clover"], pcam=MWP, cam2=W(MW, .94),
      fx=[("nod", "w:knows:1", "mama"), ("nod", "w:knows:2", "mama")], words=[("w:voice.", "VOICE!", .26, .22, 1.0, "sun", (.5, .3), .85)]),
    S("meadow", FL, "Listen! Mama calls, baa! Which sheep is Mama? Point to her!", part=1, q=True, tag="point to Mama", pause=3.0, pcam=FL4P, cam2=W(FL, .92),
      props=[CALL("meadow", "mama", "green", up=True)], fx=[BAA("w:calls,", "mama"), LIFT("w:calls,", "mama"), SHOW("w:calls,", "#{p}mamacall_w", "Mama's call"), EARS("w:Which")],
      words=[("w:Point", "POINT!", .5, .14, 1.1, "sun", (.5, .28), .9)]),
    S("meadow", MW, "There she is! Mama, with the little bell!", part=1, tag="there is Mama", hide=["woolly", "daisy", "clover"], pcam=W(MWP, .9), cam2=W(MW, 1.06),
      fx=[("nod", "w:There", "mama"), PULSE("w:bell!", "#{p}mama-neck", 1.04, 2)], words=[("w:bell!", "THE BELL!", .26, .22, 1.0, "sun", (.5, .3), .85)]),
    S("paper_blue", (960, 600, 1700), "Hmm. Can sheep know each other just by listening? Yes, or no?", part=1, q=True, tag="question 1b", pause=3.2, pcam=(960, 700, 1460), pcam2=(960, 700, 1520), cam2=(960, 610, 1640),
      props=[EAR()], fx=[("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("paper_blue", (960, 640, 1250), "Yes! Mamas and lambs can know each other, just by their calls.", part=1, tag="board: just by calls", pcam=(960, 700, 1150), cam2=(960, 640, 1180),
      props=[EAR()], fx=[PULSE("w:calls.", "#{p}ear-hand", 1.08, 2)], words=[("w:Yes!", "YES!", .2, .2, 1.2, "sun", (.5, .3), 1.0)]),
    S("paper", (960, 620, 1700), "A lamb that is just two days old already knows its mama's baa! One day, two days!", part=1, q=True, tag="board: two days old", pcam=(960, 700, 1400), cam2=(960, 630, 1600),
      props=SUNS(), fx=[PULSE("w:One", "#{p}s1", 1.12, 1), PULSE("w:two:2", "#{p}s2", 1.12, 1)],
      words=[("w:One", "1", .36, .18, 1.1, "sun", (.37, .26), 1.0), ("w:two:2", "2", .64, .18, 1.1, "sun", (.63, .26), 1.0)]),
    S("zoo_eve", say="Cup your hand behind your ear, and listen!", part=1, q=True, tag="cup your ear", pause=2.6, fx=[("hop", "w:ear,", "milo"), ("hop", "w:listen!", "milo")],
      words=[("w:listen!", "LISTEN!", .82, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo_eve", 940)),
    S("meadow", W(CW, .9), "Say it with me. Clover knows Mama's voice!", part=1, q=True, tag="say it: voice", hide=["woolly", "daisy", "mama"], pcam=W(CWP, .88), cam2=W(CW, .98),
      fx=[("nod", "w:voice!", "clover")], words=[("w:Say", "SAY IT!", .72, .22, 1.1, "sun", (.5, .3), .9)]),
    S("meadow", W(FL, .98), "Quick check! Does every sheep's baa sound the same? Yes, or no?", part=1, q=True, tag="question 1c", pause=3.2, pcam=FL4P, pcam2=W(FL4P, 1.04), cam2=W(FL, .9),
      fx=[("signs", "w:Yes,", ["YES", "NO"], 1, "wait:2.0")]),
    S("farm", FC, "No! Each baa is different. Great job, friends!", part=1, tag="great job 1", hide=["milo", "mama"], pcam=FCP, cam2=W(FC, 1.06),
      fx=[("face", 0.02, "clover", "happy"), ("hop", "w:Great", "clover")], words=[("w:Great", "GREAT!", .74, .22, 1.2, "sun", (.5, .3), 1.0)]),
    # ---------------------------------------------------------------- PART 2: the smell
    S("farm", FT, "Clever way number two! What does Mama do when Clover comes close?", part=2, q=True, tag="way 2", trans="iris", hide=["milo"], pcam=FTP, pcam2=W(FTP, .92), cam2=W(FT, .95),
      fx=[("walk", "w:close?", "clover", 40, .8)], words=[("w:two!", "2", .2, .2, 1.4, "sun", (.3, .3), 1.2), ("e:close?", "?", .86, .2, 1.8, "sun", (.75, .32), 1.2)]),
    S("farm", W(FT, 1.12), "Does she sniff her? Or sing to her?", part=2, q=True, tag="question 2a", pause=3.2, hide=["milo"], pcam=W(FTP, 1.1), pcam2=W(FTP, 1.0), cam2=W(FT, 1.05),
      fx=[("signs", "w:sniff", ["SNIFF", "SING"], 0, "wait:2.0")]),
    S("farm", (760, 680, 900), "She sniffs her! Sniff, sniff. Mama knows Clover's smell.", part=2, tag="Mama sniffs Clover", hide=["milo"], pcam=FTPC, cam2=(760, 680, 840),
      props=[SMELL()], fx=[SNIFF("w:sniffs", "mama", 3), SHOW("w:Sniff,", "#{p}sm_w", "smell lines"), PULSE("w:smell.", "#{p}sm", 1.1, 2, "50% 100%")],
      words=[("w:Sniff,", "SNIFF, SNIFF!", .5, .14, .85, "sun", (.5, .28), .7)]),
    S("farm", FT, "Let's count Mama's sniffs! One, two, three!", part=2, q=True, tag="count the sniffs", hide=["milo"], pcam=W(FTP, 1.22), cam2=W(FT, .92),
      fx=[SNIFF("w:One,", "mama", 1), SNIFF("w:two,", "mama", 1), SNIFF("w:three!", "mama", 1)],
      words=[("w:One,", "1", .3, .2, 1.1, "sun", (.3, .3), 1.0), ("w:two,", "2", .5, .2, 1.1, "sun", (.5, .3), 1.0), ("w:three!", "3", .7, .2, 1.1, "sun", (.7, .3), 1.0)]),
    S("barn", BN, "When a lamb is born, Mama licks it clean, and sniffs it.", part=2, tag="barn: licks and sniffs", pcam=BNP, cam2=W(BN, .94),
      props=[SMELL("barn")], fx=[SNIFF("w:licks", "mama", 2), SNIFF("w:sniffs", "mama", 2), SHOW("w:sniffs", "#{p}sm_w", "smell lines")],
      words=[("w:clean,", "CLEAN!", .24, .2, 1.0, "sun", (.5, .3), .85)]),
    S("paper_pink", (960, 620, 1600), "In just a few hours, Mama learns her own lamb's smell!", part=2, tag="board: a few hours", pcam=(960, 700, 1400), cam2=(960, 630, 1500),
      props=[CLOCK()], fx=[("to", "w:hours,", "#{p}ck-hands", {"rotation": 360, "svgOrigin": "0 0", "duration": 1.6, "ease": "sine.inOut"}, "the clock's hands go round"), PULSE("w:smell!", "#{p}ck", 1.06, 1)],
      words=[("w:hours,", "A FEW HOURS!", .5, .14, .85, "sun", (.5, .3), .65)]),
    S("paper_pink", (960, 640, 1150), "Hmm. Does Mama learn her lamb's smell when it is brand new, or when it is all grown up?", part=2, q=True, tag="question 2d", pause=3.2, pcam=(960, 720, 1150), pcam2=(960, 720, 1210), cam2=(960, 650, 1100),
      props=[CLOCK()], fx=[("signs", "w:new,", ["NEW", "GROWN UP"], 0, "wait:2.0")]),
    S("barn", W(BN, .9), "Brand new! Mama remembers her own lamb's smell, right from the start.", part=2, tag="barn: from the start", pcam=BNP, pcam2=W(BNP, 1.06), cam2=W(BN, .84),
      props=[SMELL("barn", hidden=False)], fx=[SNIFF("w:remembers", "mama", 2), ("nod", "w:start.", "clover")], words=[("w:new!", "BRAND NEW!", .3, .2, .85, "sun", (.5, .3), .85)]),
    S("zoo", say="Wiggle your nose, and sniff, like Mama! Sniff, sniff!", part=2, q=True, tag="sniff like Mama", pause=3.0, fx=[("hop", "w:nose,", "milo"), ("hop", "w:Sniff,", "milo"), ("hop", "wait:1.2", "milo")],
      words=[("w:Sniff,", "SNIFF!", .82, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo", 1300)),
    S("paper", (960, 620, 1700), "Hmm. Up close, does Mama check with her nose, or her ears?", part=2, q=True, tag="question 2b", pause=3.2, pcam=(960, 720, 1460), pcam2=(960, 720, 1520), cam2=(960, 630, 1640),
      props=[NOSE()], fx=[("signs", "w:nose,", ["NOSE", "EARS"], 0, "wait:2.0")]),
    S("paper", (960, 660, 1200), "Her nose! Up close, Mama sniffs to be sure it is her lamb.", part=2, tag="board: her nose", pcam=(960, 720, 1100), cam2=(960, 660, 1120),
      props=[NOSE()], fx=[PULSE("w:nose!", "#{p}ns", 1.08, 2), PULSE("w:sniffs", "#{p}ns-in", 1.15, 2, "50% 100%")], words=[("w:nose!", "NOSE!", .5, .14, 1.2, "sun", (.5, .28), 1.0)]),
    S("farm", FM, "Sniff, sniff. Yes! It is Clover!", part=2, tag="it is Clover", hide=["milo", "clover"], pcam=FMP, cam2=W(FM, 1.06),
      fx=[SNIFF("w:Sniff,", "mama", 2), ("nod", "w:Yes!", "mama")], words=[("w:Yes!", "IT IS CLOVER!", .28, .22, .85, "sun", (.5, .3), .7)]),
    S("zoo_eve", say="Give yourself a big, cosy hug, like a happy lamb!", part=2, q=True, tag="hug yourself", pause=2.6, fx=[("hop", "w:hug,", "milo"), ("hop", "w:lamb!", "milo")],
      words=[("w:hug,", "HUG!", .82, .3, 1.1, "sun", (.5, .33), .9)], **MILO("zoo_eve", 1300)),
    S("farm", W(FT, .9), "Say it with me. Mama sniffs her lamb!", part=2, q=True, tag="say it: sniffs", hide=["milo"], pcam=FTPC, pcam2=W(FTPC, 1.05), cam2=W(FT, .96),
      props=[SMELL(hidden=False)], fx=[SNIFF("w:sniffs", "mama", 2)], words=[("w:Say", "SAY IT!", .2, .2, 1.1, "sun", (.5, .3), .9)]),
    S("barn", W(BN, 1.1), "Quick check! Does Mama know Clover's smell? Yes, or no?", part=2, q=True, tag="question 2c", pause=3.2, pcam=W(BNP, 1.1), pcam2=W(BNP, 1.0), cam2=W(BN, 1.02),
      fx=[("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("farm", FM, "Yes! Super!", part=2, tag="super", hide=["milo", "clover"], pcam=W(FMP, .86), cam2=W(FM), fx=[("nod", "w:Super!", "mama")],
      words=[("w:Super!", "SUPER!", .28, .22, 1.3, "sun", (.5, .3), 1.0)]),
    # ---------------------------------------------------------------- PART 3: the flock, names, and calls from far away
    S("meadow", FL, "Clever way number three! What is a group of sheep called?", part=3, q=True, tag="way 3", trans="iris", pcam=FL4P, pcam2=W(FL4P, 1.04), cam2=W(FL, .95),
      fx=[("nod", "w:group", "woolly"), ("nod", "w:sheep", "daisy")], words=[("w:three!", "3", .14, .2, 1.4, "sun", (.3, .3), 1.2), ("e:called?", "?", .5, .16, 1.6, "sun", (.75, .32), 1.2)]),
    S("meadow", W(FL, .9), "A flock? Or a team?", part=3, q=True, tag="question 3a", pause=3.2, pcam=FL4P, pcam2=W(FL4P, 1.05), cam2=W(FL, .84),
      fx=[("signs", "w:flock?", ["FLOCK", "TEAM"], 0, "wait:2.0")]),
    S("meadow", W(FL, 1.0), "A flock! Sheep like to stay close together, in a flock.", part=3, tag="a flock stays together", pcam=FL4P, pcam2=W(FL4P, 1.05), cam2=W(FL, 1.05),
      fx=[("walk", "w:close", "clover", 50, 1.2), ("walk", "w:close", "mama", -50, 1.2), ("nod", "w:flock.", "daisy")], words=[("w:flock!", "FLOCK!", .5, .14, 1.2, "sun", (.5, .28), 1.0)]),
    S("zoo", say="Huddle up small, like sheep in a flock! Squeeze!", part=3, q=True, tag="huddle up", pause=2.6, fx=[("hop", "w:Huddle", "milo"), ("hop", "w:Squeeze!", "milo")],
      words=[("w:Squeeze!", "SQUEEZE!", .82, .3, 1.0, "sun", (.5, .33), .85)], **MILO("zoo", 940)),
    S("paper_blue", (990, 640, 1600), "A mama sheep is called a ewe. A baby sheep is called a lamb.", part=3, tag="board: ewe and lamb", pcam=(990, 720, 1560), cam2=(990, 650, 1500),
      actors=BOARD_NAMES, fx=[("nod", "w:ewe.", "bm"), ("nod", "w:lamb.", "bl")],
      words=[("w:ewe.", "EWE", .3, .2, 1.1, "sun", (.3, .3), .8), ("w:lamb.", "LAMB", .66, .2, 1.1, "sun", (.74, .3), .8)]),
    S("paper_blue", (990, 600, 1800), "Hmm. Is a mama sheep called a ewe, or a cow?", part=3, q=True, tag="question 3b", pause=3.2, pcam=(990, 720, 1460), pcam2=(990, 720, 1530), cam2=(990, 620, 1720),
      actors=BOARD_NAMES, fx=[("signs", "w:ewe,", ["EWE", "COW"], 0, "wait:2.0")]),
    S("paper_blue", (990, 660, 1250), "A ewe! Ewe sounds just like you!", part=3, tag="board: a ewe", pcam=(990, 720, 1560), cam2=(990, 660, 1180),
      actors=BOARD_NAMES, fx=[("nod", "w:ewe!", "bm"), ("nod", "w:you!", "bm")], words=[("w:ewe!", "EWE!", .3, .2, 1.2, "sun", (.3, .3), .9)]),
    S("meadow_gold", W(GW, .92), "Hmm. When they are far apart, do Clover and Mama look and call? Or go to sleep?", part=3, q=True, tag="question 3d", pause=3.2, pcam=GWP, pcam2=W(GWP, 1.04), cam2=W(GW, .86),
      fx=[EARS(0.5), ("signs", "w:look", ["LOOK, CALL", "SLEEP"], 0, "wait:2.0")]),
    S("meadow_gold", GW, "Look and call! From far away, Clover and Mama look for each other, and call!", part=3, tag="far away: look and call", pcam=GWP, pcam2=W(GWP, 1.05), cam2=W(GW, .94),
      props=[CALL("meadow_gold", "clover", "pink"), CALL("meadow_gold", "mama", "blue")],
      fx=[EARS(0.4), BAA("w:call!"), LIFT("w:call!"), SHOW("w:call!", "#{p}clovercall_w", "Clover's call"), BAA("w:look", "mama"), SHOW("w:look", "#{p}mamacall_w", "Mama's call")],
      words=[("w:far", "FAR AWAY!", .5, .2, 1.0, "sun", (.5, .28), .85)]),
    S("meadow_gold", GC, "Clover looks, and listens, and runs to Mama!", part=3, tag="Clover runs to Mama", hide=["mama"], pcam=GCP, cam2=W(GC, 1.08),
      fx=[EARS("w:listens,"), ("face", 0.02, "clover", "happy"), ("walk", "w:runs", "clover", 260, 1.2)], words=[("w:listens,", "LISTEN!", .72, .2, 1.0, "sun", (.5, .3), .85)]),
    S("farm", W(FT, 1.02), "Now Clover is close to Mama again. Hooray!", part=3, tag="close again", hide=["milo"], pcam=W(FTP, 1.02), cam2=W(FT, .94),
      fx=[("face", 0.02, "clover", "happy"), ("hop", "w:Hooray!", "clover"), ("nod", "w:close", "mama")], words=[("w:Hooray!", "HOORAY!", .5, .2, 1.2, "sun", (.5, .3), 1.0)]),
    S("meadow", W(FL, 1.02), "Let's count the sheep in this flock! One, two, three, four!", part=3, q=True, tag="count the flock", pcam=FL4P, cam2=W(FL, .95),
      fx=[("hop", "w:One,", "clover"), ("nod", "w:two,", "woolly"), ("nod", "w:three,", "daisy"), ("nod", "w:four!", "mama")],
      words=[("w:One,", "1", .14, .2, 1.1, "sun", (.2, .3), 1.0), ("w:two,", "2", .36, .2, 1.1, "sun", (.4, .3), 1.0), ("w:three,", "3", .58, .2, 1.1, "sun", (.6, .3), 1.0),
             ("w:four!", "4", .8, .2, 1.1, "sun", (.8, .3), 1.0)]),
    S("zoo", say="Now say it with the flock. Baa, baa, baa!", part=3, q=True, tag="baa with the flock", pause=2.4, fx=[("hop", "w:Baa,:1", "milo"), ("hop", "w:baa!", "milo")],
      words=[("w:Baa,:1", "BAA, BAA!", .82, .3, .9, "sun", (.5, .33), .8)], **MILO("zoo", 1300)),
    S("zoo_eve", say="Look left, look right, and call. Baa! Baa!", part=3, q=True, tag="look left and right", pause=2.4, fx=[("hop", "w:left,", "milo"), ("hop", "w:Baa!:1", "milo")],
      words=[("w:Baa!:1", "BAA!", .82, .3, 1.1, "sun", (.5, .33), .9)], **MILO("zoo_eve", 940)),
    S("meadow", CW, "Say it with me. A baby sheep is a lamb!", part=3, q=True, tag="say it: lamb", hide=["woolly", "daisy", "mama"], pcam=CWP, cam2=W(CW, 1.06),
      fx=[("nod", "w:lamb!", "clover")], words=[("w:Say", "SAY IT!", .72, .22, 1.1, "sun", (.5, .3), .9)]),
    S("farm", W(FT, 1.1), "Quick check! Do sheep like to stay together? Yes, or no?", part=3, q=True, tag="question 3c", pause=3.2, hide=["milo"], pcam=W(FTP, 1.12), pcam2=W(FTP, 1.02), cam2=W(FT, 1.02),
      fx=[("signs", "w:Yes,", ["YES", "NO"], 0, "wait:2.0")]),
    S("farm", FC, "Yes! You remembered!", part=3, tag="you remembered", hide=["milo", "mama"], pcam=W(FCP, .9), cam2=W(FC, 1.04),
      fx=[("face", 0.02, "clover", "happy"), ("hop", "w:Yes!", "clover")], words=[("w:Yes!", "YES!", .74, .22, 1.3, "sun", (.5, .3), 1.0)]),
    # ---------------------------------------------------------------- QUIZ
    S("zoo_eve", WIDE, "Three clever ways! Now it is quiz time!", part=4, trans="iris", tag="quiz time", cam2=(960, 560, 1860), pcam=(960, 560, 1800),
      words=[("w:quiz", "QUIZ TIME!", .5, .3, 1.3, "sun", (.5, .33))], fx=[("hop", "w:quiz", "milo", 2)]),
    S("meadow", W(CW, 1.25), "How does Clover call her mama? Baa, or moo?", part=4, q=True, tag="quiz 1", pause=3.2, hide=["woolly", "daisy", "mama"], pcam=W(CWP, 1.1), cam2=W(CW, 1.15),
      fx=[("signs", "w:Baa,", ["BAA", "MOO"], 0, "wait:2.0")]),
    S("meadow", CW, "Baa!", part=4, tag="quiz 1: baa", hide=["woolly", "daisy", "mama"], pcam=CWP, cam2=W(CW, 1.04), props=[CALL("meadow", "clover", "pink")],
      fx=[BAA("w:Baa!"), LIFT("w:Baa!"), SHOW("w:Baa!", "#{p}clovercall_w", "Clover's call")], words=[("w:Baa!", "BAA!", .74, .22, 1.3, "sun", (.5, .3), 1.0)]),
    S("farm", W(FT, 1.1), "Up close, how does Mama know Clover? By her smell, or her hat?", part=4, q=True, tag="quiz 2", pause=3.2, hide=["milo"], pcam=W(FTP, 1.1), cam2=W(FT, 1.02),
      fx=[("signs", "w:smell,", ["SMELL", "HAT"], 0, "wait:2.0")]),
    S("farm", (760, 680, 900), "By her smell! Sniff, sniff!", part=4, tag="quiz 2: smell", hide=["milo"], pcam=FTPC, cam2=(760, 680, 860), props=[SMELL()],
      fx=[SNIFF("w:smell!", "mama", 2), SHOW("w:smell!", "#{p}sm_w", "smell lines")], words=[("w:Sniff,", "SNIFF!", .5, .14, 1.1, "sun", (.5, .28), .9)]),
    S("meadow", W(FL, .9), "What is a group of sheep called? A flock, or a puppy?", part=4, q=True, tag="quiz 3", pause=3.2, pcam=FL4P, cam2=W(FL, .84),
      fx=[("signs", "w:flock,", ["FLOCK", "PUPPY"], 0, "wait:2.0")]),
    S("meadow", W(FL, 1.0), "A flock!", part=4, tag="quiz 3: flock", pcam=W(FL4P, 1.02), cam2=W(FL, 1.04),
      fx=[("hop", "w:flock!", "clover"), ("nod", "w:flock!", "woolly"), ("nod", "w:flock!", "daisy"), ("nod", "w:flock!", "mama")], words=[("w:flock!", "YES!", .5, .14, 1.3, "sun", (.5, .28), 1.0)]),
    # ---------------------------------------------------------------- RECAP + GOODBYE + LIKE AND SUBSCRIBE
    S("paper", (960, 620, 1800), "Clover knows Mama's voice, Mama knows Clover's smell, and sheep stay close in a flock. You found all three clever ways!", part=4, trans="iris", tag="recap",
      pcam=(960, 700, 2000), cam2=(960, 630, 1900), props=RECAP(), actors=RECAP_FLOCK,
      fx=[PULSE("w:voice,", "#{p}ra", 1.12, 1, "0% 50%"), PULSE("w:smell,", "#{p}rn", 1.08, 1), ("nod", "w:flock.", "rf1"), ("nod", "w:flock.", "rf2"), ("hop", "w:flock.", "rf3")],
      words=[("w:voice,", "1", .2, .2, 1.1, "sun", (.25, .3), 1.0), ("w:smell,", "2", .5, .2, 1.1, "sun", (.5, .3), 1.0), ("w:flock.", "3", .8, .2, 1.1, "sun", (.75, .3), 1.0)]),
    S("zoo_eve", say="Say baa. Sniff, sniff. And huddle up, like a flock!", part=4, q=True, tag="all three moves", pause=1.6,
      fx=[("hop", "w:baa.", "milo"), ("hop", "w:Sniff,", "milo"), ("hop", "w:huddle", "milo")],
      words=[("w:huddle", "HUDDLE!", .82, .3, .9, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    S("farm", W(FT, 1.04), "Thank you, Clover and Mama! Have a happy day on the farm!", part=4, tag="goodbye clover", hide=["milo"], pcam=W(FTP, 1.04), cam2=W(FT, 1.1),
      fx=[("nod", "w:Thank", "clover"), ("nod", "w:Mama!", "mama"), ("hop", "w:happy", "clover")], words=[("w:happy", "HAPPY DAY!", .5, .2, 1.0, "sun", (.5, .3), .85)]),
    S("zoo_eve", say=SUBSCRIBE_LINE, part=4, tag="goodbye: like and subscribe", fx=[("hop", "w:Thank", "milo"), ("hop", "w:subscribe,", "milo")],
      words=[("w:Thank", "THANK YOU!", .8, .18, .9, "sun", (.5, .33), .8)], **MILO("zoo_eve", 940)),
    *intro_shots(),      # the main intro again as the last shots (owner, Nov 20 4:50 PM: at the beginning and at the end of every new long video)
]
for _s in SHOTS:        # a picture board never drifts closer: it only pulls out a little (16:9 and 9:16)
    if _s["place"].startswith("paper") and _s["pcam"] and not _s["pcam2"]: _s["pcam2"] = W(_s["pcam"], 1.04)
    if _s["place"].startswith("paper") and not _s["cam2"]: _s["cam2"] = W(_s["cam"], 1.04)

SHORTS = [
    {"id": "zc_ep21_short1", "title": "Do Sheep Know Each Other's Voices?", "band": ("KNOW MAMA'S", "VOICE?"), "thumb_text": "LISTEN!", "part": 1,
     "extra_first": [S("meadow", W(CW, .9), "Do sheep know each other's voices?", part=1, q=True, tag="hook: voices?", hide=["woolly", "daisy", "mama"], pcam=(CWP[0], CWP[1], round(CWP[2] * .8)),
                       pcam2=(CWP[0], CWP[1], round(CWP[2] * .9)), cam2=W(CW, .98), props=[CALL("meadow", "clover", "pink")],
                       fx=[BAA("w:know"), LIFT("w:know"), SHOW("w:know", "#{p}clovercall_w", "Clover's call"), EARS("w:voices?")], words=[("e:voices?", "?", .86, .3, 1.8, "sun", (.8, .3), 1.0)])]},
    {"id": "zc_ep21_short2", "title": "How Does a Mama Sheep Know Her Lamb?", "band": ("HOW DOES MAMA", "KNOW?"), "thumb_text": "SNIFF!", "part": 2,
     "extra_first": [S("farm", (760, 680, 900), "How does a mama sheep know her lamb?", part=2, q=True, tag="hook: how does Mama know?", hide=["milo"], pcam=FTPC, pcam2=W(FTPC, 1.06), cam2=(760, 680, 840),
                       fx=[SNIFF("w:mama", "mama", 2), ("nod", "w:lamb?", "clover")], words=[("e:lamb?", "?", .86, .2, 1.8, "sun", (.75, .3), 1.1)])]},
    {"id": "zc_ep21_short3", "title": "What Is a Group of Sheep Called?", "band": ("GROUP OF", "SHEEP?"), "thumb_text": "FLOCK!", "part": 3,
     "extra_first": [S("meadow", W(FL, .94), "What is a group of sheep called?", part=3, q=True, tag="hook: a group?", pcam=FL4P, pcam2=W(FL4P, 1.05), cam2=W(FL, .88),
                       fx=[("nod", "w:group", "daisy"), ("nod", "w:sheep", "mama")], words=[("e:called?", "?", .5, .16, 1.6, "sun", (.75, .3), 1.1)])]},
]

# thumbnails (thumb.py): one big object, 1-2 words, none of the title's words, no watermark
THUMBS = {
    "zc_ep21": {"place": "meadow", "cam": (640, 700, 1150), "actors": [("lamb", 420, 950, .75, False, ""), ("sheep_mama", 1060, 930, .5, True, "")],
                "props": [(A.calls_pink, 650, 700, .62)], "words": [("BAA?", 900, 190, 190, "sun")]},
    "zc_ep21_short1": {"place": "meadow", "cam": (960, 640, 1300), "props": [(A.ear, 960, 640, 1.0), (A.calls_pink, 600, 640, 1.0)], "words": [("LISTEN!", 540, 1600, 210, "sun")]},
    "zc_ep21_short2": {"place": "farm", "cam": (790, 690, 1500), "actors": [("lamb", 520, 935, .52, False, ""), ("sheep_mama", 1010, 935, .74, True, "")],
                       "props": [(A.smell, 736, 700, .45)], "words": [("SNIFF!", 540, 1600, 230, "sun")]},
    "zc_ep21_short3": {"place": "meadow", "cam": (900, 700, 1700), "actors": [("lamb", 520, 950, .42, False, ""), ("sheep_woolly", 800, 935, .5, False, ""), ("sheep_daisy", 1150, 940, .5, True, "")],
                       "words": [("FLOCK!", 540, 1600, 230, "sun")]},
}
